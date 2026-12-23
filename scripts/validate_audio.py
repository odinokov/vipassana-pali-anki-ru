#!/usr/bin/env python3
"""Checks audio/ against dict/ and the manifest. Exit 1 on a problem.   python scripts/validate_audio.py [--release]"""
import argparse
import subprocess
import sys

import generate_audio as gen             # the rule for a current clip; does not load the voice
import numpy as np


def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-"], capture_output=True, check=True)
    if raw.stderr:
        raise ValueError(raw.stderr.decode()[:80])
    return np.frombuffer(raw.stdout, "<f4")


def db(v):
    return 20 * np.log10(v + 1e-9)


def problems(name, key, entry, release):
    """what is wrong with the clip of one card"""
    x = decode(gen.AUDIO / name)
    s, syll = len(x) / 22050, sum(ch in "aeiou" for ch in gen.build.strip_marks(key["term"].lower()))
    why = gen.stale(name, key, entry)
    checks = ((not why, why),
              (0.08 <= s / syll <= 0.60, f"{s:.2f} s for {syll} vowels"),
              (np.abs(x).max() < 0.99, "clipped"),
              (-23 <= db(np.sqrt(np.mean(x ** 2))) <= -18, "loudness off target"),
              (db(np.sqrt(np.mean(x[:200] ** 2))) < -35, "starts inside a sound"),
              (not release or entry.get("heard"), "nobody has listened to it"))
    return [f"{key['term']}: {why}" for ok, why in checks if not ok]


def main():
    ap = argparse.ArgumentParser(allow_abbrev=False)
    ap.add_argument("--release", action="store_true", help="also fail on a card nobody has listened to")
    release = ap.parse_args().release
    m, cards = gen.read_cards()
    gen.build.read_audio(m)                    # missing, shared and unused files stop here
    mf = gen.read_manifest()
    bad = [line for name, key in cards for line in problems(name, key, mf.get(name, {}), release)]
    print("\n".join(bad) or f"{len(cards)} files ok")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
