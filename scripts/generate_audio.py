#!/usr/bin/env python3
"""audio/*.mp3 and audio/manifest.json from dict/*.yaml.

    python scripts/generate_audio.py                     record what is new or changed
    python scripts/generate_audio.py --only TERM ...     another take of these cards
    python scripts/generate_audio.py --accept TERM ...   mark as listened to (all: every card); records nothing
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

import numpy as np
import onnx
import yaml
from piper_tts import PiperVoice, SynthesisConfig
from piper_tts.patch_voice_with_alignment import add_alignment_output

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "scripts" / "pali_tts")]
import build  # noqa: E402  (the deck's own loader and audio_name())
import pali_ipa  # noqa: E402

AUDIO, MODELS = ROOT / "audio", ROOT / "models"
VOICE = "hi_IN-pratham-medium"
LEAD = "ʌbʰɪnʌndˈʊntɪ, "                        # "abhinandunti," is read first, then cut away
CFG = dict(length_scale=1.15 / 0.875, noise_scale=0.3, noise_w_scale=0.5)
RECIPE = 1                                      # raise it when a step below changes: every file is made again
IPA_VOWEL = re.compile(r"[ʌəaeoiuɪʊ]ː?")


def stressed_vowel(part):
    """which vowel (0, 1, ...) carries the acute in one word part of the Reading field"""
    n = -1
    for ch in unicodedata.normalize("NFD", part.lower()):
        if ch == "\u0301":
            return n
        n += ch in "aeiou"
    raise ValueError(f"no stress mark in {part!r}")


def card_ipa(term, reading):
    """upstream's sounds, the card's stress"""
    words = []
    for t, r in zip(re.split("[ -]", term), re.split("[ -]", reading), strict=True):
        w = pali_ipa.normalize(t)
        if "".join(pali_ipa.TOKEN.findall(w)) != w:
            raise ValueError(f"{term!r}: a letter the rules do not know")
        ipa = pali_ipa.word_ipa(w, stress=False, full_a=True)
        at = list(IPA_VOWEL.finditer(ipa))[stressed_vowel(r)].start()
        words.append(ipa[:at] + "ˈ" + ipa[at:])
    return pali_ipa.tune(" ".join(words))


def load_voice():
    """the voice with its phoneme durations as a second output (made once)"""
    src, dst = MODELS / f"{VOICE}.onnx", MODELS / f"{VOICE}.align.onnx"
    if not dst.exists():
        model = onnx.load(src)
        add_alignment_output(model)
        tmp = dst.with_suffix(".tmp")           # an interrupted save must not leave a model that looks whole
        try:
            onnx.save(model, tmp)
            os.replace(tmp, dst)
        finally:
            tmp.unlink(missing_ok=True)
    return PiperVoice.load(dst, config_path=f"{src}.json")


def speak(voice, ipa):
    unknown = set(ipa) - set(voice.config.phoneme_id_map)
    if unknown:
        raise ValueError(f"the voice has no {unknown}")
    sr = voice.config.sample_rate
    x, dur = voice.phoneme_ids_to_audio(voice.phonemes_to_ids(list(LEAD + ipa + ".")), SynthesisConfig(**CFG),
                                        include_alignments=True)
    word = int(dur[:2 + 2 * len(LEAD)].sum())   # ids are ^ _ (phoneme _)* $

    def level(i):
        return float(np.mean(x[max(i - 110, 0):i + 110] ** 2))

    return x[min(range(word - int(.12 * sr), word + 1, 55), key=level):], sr    # cut at the quietest point before the word


def finish(x, sr):
    """trim, fade, one loudness: -20 dBFS RMS, peaks at most -1.5 dBFS"""
    e = np.array([np.sqrt(np.mean(x[i:i + 220] ** 2)) for i in range(0, len(x) - 220, 220)])
    on = np.where(e > e.max() * 0.01)[0]
    x = x[max(on[0] * 220 - int(.05 * sr), 0):(on[-1] + 1) * 220 + int(.15 * sr)].copy()
    f = int(.008 * sr)
    x[:f] *= np.linspace(0, 1, f)
    x[-f:] *= np.linspace(1, 0, f)
    return x * min(10 ** (-20 / 20) / np.sqrt(np.mean(x ** 2)), 10 ** (-1.5 / 20) / np.abs(x).max())


def write_mp3(x, sr, path):
    tmp = path.with_suffix(".tmp")              # an interrupted write leaves the old file
    try:
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-",
                        "-map_metadata", "-1", "-id3v2_version", "0", "-fflags", "+bitexact", "-flags:a", "+bitexact",
                        "-c:a", "libmp3lame", "-b:a", "96k", "-ar", "22050", "-ac", "1", "-f", "mp3", str(tmp)],
                       input=x.astype("<f4").tobytes(), check=True)
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_manifest(path, entries):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(entries, ensure_ascii=False, indent=1) + "\n", "utf-8")
    os.replace(tmp, path)


def read_manifest():
    path = AUDIO / "manifest.json"
    return json.loads(path.read_text("utf-8")) if path.exists() else {}


def card_key(c, ipa):
    """what a take is made from, as its manifest entry keeps it"""
    return {"nid": c.nid, "term": c.term, "reading": c.reading_en, "ipa": ipa, "recipe": RECIPE}


def read_cards(words=()):
    """the deck and, in study order, (file name, card_key) of each card with today's IPA; words: headwords to check"""
    m = build.load_source(0)[0]
    path = AUDIO / "overrides.yaml"                 # {headword: IPA} for a word that no take gets right
    fixes = (yaml.safe_load(path.read_text("utf-8")) or {}) if path.exists() else {}
    unknown = (set(words) | set(fixes)) - {c.term for c in m.cards.values()}
    if unknown:
        sys.exit(f"no such headword: {sorted(unknown)}")
    cards = [m.cards[k] for k in m.order]
    return m, [(build.audio_name(c.term), card_key(c, fixes.get(c.term) or card_ipa(c.term, c.reading_en))) for c in cards]


def stale(name, key, entry):
    """why the clip of a card is not current, or None"""
    path = AUDIO / name
    if not path.exists():
        return "no recording"
    if entry.get("sha256") != sha256(path):
        return "the file differs from the manifest"
    changed = [x for x, v in key.items() if entry.get(x) != v]
    return f"changed since this take: {', '.join(changed)}" if changed else None


def accept(cards, words):
    """mark as heard; changes nothing if one of the named clips is not current"""
    old = read_manifest()
    picked = [(name, key) for name, key in cards if words & {key["term"], "all"}]
    bad = [f"{key['term']}: {why}" for name, key in picked if (why := stale(name, key, old.get(name, {})))]
    if bad:
        sys.exit("\n".join(["nothing marked; first record these (run without --accept) and listen:", *bad]))
    write_manifest(AUDIO / "manifest.json", old | {name: old[name] | {"heard": True} for name, _ in picked})
    print(f"{len(picked)} marked as heard")


def take(voice, name, key):
    """record one card; its manifest entry"""
    x, sr = speak(voice, key["ipa"])
    x = finish(x, sr)
    write_mp3(x, sr, AUDIO / name)
    return key | {"seconds": round(len(x) / sr, 2), "sha256": sha256(AUDIO / name), "heard": False}


def record(cards, only):
    """record what is not current and the words in only; delete the files that no card uses"""
    AUDIO.mkdir(exist_ok=True)
    mf = AUDIO / "manifest.json"
    old, voice, new, made = read_manifest(), None, {}, 0
    for name, key in cards:
        entry = old.get(name, {})
        if key["term"] in only or stale(name, key, entry):
            voice = voice or load_voice()
            entry = take(voice, name, key)
            made += 1
        new[name] = entry
        write_manifest(mf, old | new)
    for p in AUDIO.glob("*.mp3"):
        if p.name not in new:
            p.unlink()
    write_manifest(mf, new)
    print(f"{made} recorded, {len(new) - made} kept, {len(new)} files")


def main():
    ap = argparse.ArgumentParser()
    one = ap.add_mutually_exclusive_group()          # nobody can have heard a take made in the same run
    one.add_argument("--only", nargs="+", default=[], metavar="TERM", help="headwords to record again")
    one.add_argument("--accept", nargs="+", default=[], metavar="TERM", help="mark as listened to; all: every card")
    args = ap.parse_args()
    only, words = set(args.only), set(args.accept)
    cards = read_cards(only | words - {"all"})[1]
    if words:
        accept(cards, words)
    else:
        record(cards, only)


if __name__ == "__main__":
    main()
