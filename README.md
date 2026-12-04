# Vipassana: Pāli → English + Russian (Anki deck)

[![download](https://img.shields.io/badge/download-vipassana--pali--anki--ru.apkg-b5523b)](https://github.com/odinokov/vipassana-pali-anki-ru/releases/latest/download/vipassana-pali-anki-ru.apkg) [![license CC0-1.0](https://img.shields.io/badge/license-CC0--1.0-lightgrey)](LICENSE)

288 cards with Pāli terms of vipassana (the tradition of S. N. Goenka and Theravāda in general). Each card gives the translation and a short explanation in English and in Russian, and shows where the term stands in the hierarchy of the teaching.

Русская версия этого описания — ниже, в разделе [Русский](#русский).

## Example card

**Front:** *páññā* — па́ння (the Pāli term and its Cyrillic reading, stress marked)

**Back:**

> **Translation:** wisdom · мудрость, понимание
>
> **Explanation (English):** Understanding of reality through direct experience: impermanence (anicca), suffering (dukkha) and non-self (anattā). In the Goenka tradition it is developed by the practice of Vipassana. Wisdom from hearing and reflection (see tisso paññā) is only a step toward it.
>
> **Explanation (Russian):** Понимание реальности на собственном опыте: непостоянство (anicca), страдание (dukkha), безличность (anattā). Развивается в випа́ссане.
>
> **Place in the system:**
> - Foundations → *tisikkhā* (three trainings / три тренировки) → *paññā*
> - Wholesome qualities → *bodhipakkhiyā dhammā* → *pañcindriya* (five faculties / пять способностей) → *paññā*
> - Wholesome qualities → *bodhipakkhiyā dhammā* → *pañcabala* (five strengths / пять сил) → *paññā*
> - Wholesome qualities → *dasa pāramiyo* (ten good mental qualities / десять совершенств) → *paññā*
>
> **Includes:** *sammā-diṭṭhi* — right understanding (right view) / правильное воззрение; *sammā-saṅkappa* — right thought (right intention) / правильное намерение; *tisso paññā* — three kinds of wisdom / три вида мудрости
>
> **See also:** *vipassanā* — insight / прозрение, видение как есть; *tilakkhaṇa* — three characteristics / три характеристики; *amoha* — absence of delusion / незаблуждение; *dhamma-vicaya* — investigation of Dhamma / исследование дха́мм
>
> **Opposite:** *moha* — delusion (confusion) / заблуждение

"Place in the system" is on every card. "Includes", "See also" and "Opposite" appear only where there is something to show. The listed items link nothing: they are plain text that names other cards of the deck.

## Install

1. Download [`vipassana-pali-anki-ru.apkg`](https://github.com/odinokov/vipassana-pali-anki-ru/releases/latest/download/vipassana-pali-anki-ru.apkg) from the latest release.
2. Open it in Anki on a computer: double-click the file, or use File → Import.
3. The deck "Vipassana: Pāli → English + Russian" appears in the deck list, with nine subdecks.
4. To get it on your phone, sync with AnkiWeb.

The deck will also be published on AnkiWeb.

## Structure

One deck, nine subdecks:

| Subdeck | Cards |
|---|---:|
| 1 Foundations | 40 |
| 2 Teaching | 55 |
| 3 Mind and matter | 18 |
| 4 Practice | 27 |
| 5 Defilements | 30 |
| 6 Wholesome qualities | 36 |
| 7 Insight | 51 |
| 8 Course and tradition | 12 |
| 9 Sources | 19 |
| **Total** | **288** |

A card sits in the subdeck of one of its branches. Inside a subdeck, a general concept comes before a specific one.

Tags follow the hierarchy, for example `Vipassana_EN_RU::1_Foundations::tisikkha::panna`, so you can open any branch in the card browser.

One card type: "Pāli → English + Russian". Fields: Term, Reading, Reading Cyrillic, Translation EN, Translation RU, Explanation EN, Explanation RU, Ontology (shown as "Place in the system"), Includes, Related (shown as "See also"), Opposite. The deck has no audio and no images.

## Conventions

- The English translation line leads with the term used in the books of the tradition itself, when there is one. A bracket after it gives the literal meaning or another rendering; "lit." introduces a word-for-word reading of the Pāli parts. The Russian lines bracket a literal meaning, a synonym or a short clarification in the same way.
- Single words are given, as a rule, in the dictionary form. Phrases and words from formulas stand in the nominative, as in the suttas (*ariyo aṭṭhaṅgiko maggo*, *svākkhāto*). Exceptions: four established names in the dictionary form (*yoniso manasikāra*, *khaṇika samādhi*, *upacāra samādhi*, *appanā samādhi*) and sutta titles (*Kālāma Sutta*).
- The Pāli term on the front carries an acute accent over the stressed vowel. The accent only marks stress and is not part of the Pāli spelling. Stress follows the classical rule of Pāli; four compounds follow the established reading: *adukkhamasukhā*, *ānāpānasati*, *Dhammapada*, *aṭṭhakathā*.
- The Cyrillic reading shows no vowel length and no doubled *jj* or *yy* (*avijjā*, *opaneyyiko*); other doubled consonants are shown. "Бу́дда" and "санса́ра" use the familiar Russian spelling.
- Where a term appears in several lists, "Place in the system" shows all of them.

The full text of the conventions is in the deck description inside Anki.

## Sources and caveats

- References to the Pāli canon use DN, MN, SN, AN, Dhp and Snp (Sutta-nipāta) with SuttaCentral numbering. Other texts are named in full (Itivuttaka, Visuddhimagga). The cards of subdeck 9 Sources show how each is cited.
- Not every name comes from the suttas. Some come from the commentaries and the Abhidhamma. The main interpretations from the commentaries, the Abhidhamma, the Visuddhimagga and the Goenka tradition are marked on the cards.
- The 16 insight knowledges follow the common scheme (after the Visuddhimagga). In *Progress of Insight*, Mahasi Sayadaw counts *vuṭṭhānagāminī-vipassanā* as a separate item, so his numbers from the 12th on are one higher.
- The English renderings and their sources are recorded in [`glossary/`](glossary/): for each card, which book or dictionary page supports the rendering. The source list is `glossary/sources.yaml`. The glossary is a record; the build does not read it. English style rules are in [`STYLE.md`](STYLE.md).
- The deck was prepared with AI (Claude). Sutta references were checked against SuttaCentral and spellings against the Digital Pāli Dictionary.
- The cards are a study aid, not a substitute for the texts, a teacher or a course.

## Corrections

Found a mistake or an inaccuracy? Write to [GitHub Issues](https://github.com/odinokov/vipassana-pali-anki-ru/issues).

## License

CC0 1.0 (public domain dedication). It covers the cards and the build code. The text is in [`LICENSE`](LICENSE).

## Build

The cards are plain-text YAML files in `dict/`, one per subdeck. The other parts of the deck (note type, templates, styling, description) are in `deck/`. You need Python 3.10 or newer and PyYAML:

```
pip install pyyaml
python3 build.py --out vipassana-pali-anki-ru.apkg
```

Without `--out`, the file is `vipassana-pali-en-ru.apkg` next to `build.py`. With `--now SECONDS` (seconds since the epoch) the build time is fixed, so the same time gives the same package. If the source has a problem, nothing is written and the message names the file and the entry.

---

## Русский

### Что это

Колода Anki «Vipassana: Pāli → English + Russian»: 288 карточек с палийскими терминами випассаны (традиция С. Н. Гоенки и тхеравада в целом). На лицевой стороне — термин на пали и чтение кириллицей, оба с ударением. На обороте — перевод и пояснение на английском и русском языках и место термина в иерархии учения; где есть что показать — также «Includes», «See also» и «Opposite» (названия этих блоков на карточке английские). Девять подколод, пример карточки — выше.

### Установка

1. Скачайте [`vipassana-pali-anki-ru.apkg`](https://github.com/odinokov/vipassana-pali-anki-ru/releases/latest/download/vipassana-pali-anki-ru.apkg) из последнего релиза.
2. Откройте файл в Anki на компьютере: двойной щелчок или «Файл → Импорт».
3. Колода появится в списке колод. Чтобы получить её на телефоне, выполните синхронизацию с AnkiWeb.

Колода будет также доступна на AnkiWeb.

### Условности и источники

Ссылки на палийский канон: DN, MN, SN, AN, Dhp, Snp, нумерация по SuttaCentral. Основные толкования из комментариев, Абхидхаммы, Visuddhimagga и традиции Гоенки помечены в карточках. Полный текст условностей — в описании колоды внутри Anki. Колода подготовлена с помощью ИИ (Claude); ссылки на сутты сверены с SuttaCentral, написание терминов — с Digital Pāli Dictionary.

### Исправления

Нашли ошибку или неточность — напишите в [GitHub Issues](https://github.com/odinokov/vipassana-pali-anki-ru/issues).

### Лицензия

CC0 1.0 (передача в общественное достояние). Лицензия распространяется на карточки и код сборки; текст — в файле [`LICENSE`](LICENSE).

### Сборка

Нужны Python 3.10 или новее и PyYAML: `pip install pyyaml`, затем `python3 build.py --out vipassana-pali-anki-ru.apkg`.
