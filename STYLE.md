# English style guide and glossary rules

This guide governs the English text of the cards and the sourced glossary in `glossary/`.
The glossary is the citation record of every English claim. It is not a build input.

## Fixed rules

- American spelling. Merriam-Webster is the reference. The local check flags common British forms
  (for example `colour`, `behaviour`, `centre`, `judgement`, `analyse`, `realise`, `practise`, `towards`).
- Cite suttas with these abbreviations only: DN, MN, SN, AN, Dhp, Snp.
  Use SuttaCentral numbering: `MN 10`, `SN 56.11`, `Dhp 277`, `Snp 1.8`.
- Write every other text in full: `Visuddhimagga, ch. 21`, `Udāna`, `Jātaka`.
- Call satta visuddhiyo and tividho saddhammo commentary schemes. Never call these numbered terms sutta wording.
  The seven names and their order are sutta wording (MN 24, the chariot relay); the numbered scheme `satta visuddhiyo` is commentary (Visuddhimagga).
- Write Pāli words exactly as the headword: NFC, `ṃ`, all diacritics, hyphens as in the headword.
- Put no stress marks in English text. Put no Cyrillic in English text or in the glossary.
- English text is plain text. It has no HTML and it is not passed through `wrap()`.
- A compound uses the rendering of each of its core words for its parts (see Core words), unless the note says why not.

## Translation line

The translation line is `en`. It is built from the two fields `tradition` and `literal`.
The tradition term is the English term the tradition's own books use.
The literal rendering is the plain meaning, in our own words. It is own wording of the DPD meaning or of the meanings of its parts; a `for: literal` item cites that DPD entry and is not changed otherwise. When `tradition` is null, `en` equals `literal`.

| Case | Form of `en` |
|---|---|
| The tradition term is a literal rendering | `tradition` |
| The tradition term differs in wording from the literal one | `tradition (literal)` |
| The literal part is a gloss of the Pāli parts | `tradition (lit. “literal”)` |
| The tradition has no English term | `literal` (and `tradition: null`) |
| A source contradicts the Russian card | empty, with `status: conflict` |

- At most 72 characters. Lines over 40 characters are marked for review.
- Lower case, except proper names and titles.
- Put a bracket whenever the two renderings differ in wording (see Decisions). Use `lit.` for a word-for-word gloss. A difference only in articles, word order or number is not a difference in wording.
- `tradition` may hold several senses separated by `; `. Each sense has at most 5 words and is printed on a cited page.
- A support book (`vri-ledi-manuals`, `vri-ubakhin-journal`) may supply `tradition`. Where its word would mislead a learner or clash with a core word or a sister card,
  the card gets own wording instead (`tradition: null`, `en` = `literal`), the page is cited `for: sense` where it prints the whole Pāli term, and the printed English goes to the `note`.
- A word that a lead source prints for two terms may stay on both cards (craving: taṇhā and rāga; aversion: dosa and byāpāda; mind: citta and mano; the two chant lines).
  Where a second printed sense belongs to a sister card, keep one sense and the DPD bracket (lobha: greed; samatha: calm).
- A series keeps one pattern. Own-wording ñāṇa rows read `knowledge of X`; the four right efforts read `effort of X`; the element brackets read `element of cohesion / heat / motion`;
  the visuddhi rows keep `purification through`, because `by` would repeat a printed run (see No copying).

## Explanation

The explanation is `explanation` in the `en:` block of `dict/`, the English half of a card. Each rule below is stated once.
A local check covers the form of most rules (see Checks). It does not judge meaning: the wording rules and the support of a claim by its page are the reviewer's check.

Size and voice:
- 1 to 3 sentences, at most 350 characters. Only the limit of 350 is checked. The aim is near the Russian length (subdeck 1: English median 166, Russian median 127, Russian 52 to 298).
- Plain statements. No second person (`you`, `your`). A source is cited, never quoted (see No copying).
- No quotation marks of any kind (straight, curly, low or angle marks, a grave accent, a prime). A full stop in an abbreviation (`p.`, `ch.`, `s.v.`) or in an ellipsis does not end a sentence.

Basis and references:
- Each claim is the claim of the Russian card, or a fact with a source item in `facts:` of the glossary entry.
- A claim about the tradition (“In the Goenka tradition ...”, “On a Vipassana course ...”) always has a source item, even when the Russian card has the claim.
- A fact is `{claim, sources}`. The claim is own wording of at most 12 words. Each source is `{src, loc, for: fact}`, with `pdf` for a book page.
  The form of a fact is checked mechanically. The check proves that the locator exists, not that the page supports the claim; the reviewer checks the support.
  A DPD fact source needs the card term in that DPD row.
- A source that contradicts the Russian card holds back only its card (see Conflicts).
- A reference has the form `DN 33`, `Dhp 190–192`, with the six abbreviations of Fixed rules; other texts are written in full (`Khuddakapāṭha 2`).
  Write `MN 44`: the abbreviation in capitals, a space, the number. A bare `MN`, a lower-case `mn 44` and a glued form (`Vism14`) are wrong, and so is an abbreviation outside the six (`Vism 14`, `Iti 44`, `D 33`).
  A range uses an en dash (`Dhp 277–279`), as the Russian cards do, and is compared by its exact text: a hyphen range does not match an en-dash one.
  Each reference is in the Russian explanation of the card or in one of its source items; `SN 56` matches `SN 56.11`, and a range in a source covers its numbers.
  The local check covers only the six abbreviations against the card. Each reference written in full is compared with the Russian card by hand; the Russian chapter abbreviation becomes `ch.` (`Visuddhimagga, ch. 9`).
- Write own wording. No run of 6 or more words may repeat a local page, a DPD meaning or a saved SuttaCentral text (see No copying).

Named terms:
- A named term is a Pāli term that the deck's list of named terms asks an explanation to name. A Should term (required) must be named; if it is missing, the check fails. A Could term (optional) is named where it fits; if it is missing, the check only reports it.
  The Buddha card names tathāgata (Should). The paṭipatti card names pūjā (Could); its wording is
  “this practice, rather than ritual worship (pūjā), is the right way to honor the Buddha”. The later cards have their own list.
- The Russian half of a named-term change is edited directly in the `ru:` block of `dict/` when the deck's author decides the change; build.py and the checks of the built package enforce the rules of the Russian text.
  The English change does not wait for the Russian half; the final review before a release does.

Schemes:
- tividho saddhammo and satta visuddhiyo are called commentary schemes. The explanation says `commentary`.
  The tividho saddhammo explanation cites DPD s.v. saddhammaṭṭhiti. The commentary names adhigama as the third member; the card's paṭivedha is a variant name, not a conflict.

Markup:
- Plain text. The build escapes it and never passes it through `wrap()`. No HTML. Pāli words are not italic. A later build step may italicize known Pāli forms with no change of data.
- A list item is the Pāli term, an em dash, then `<span class='en'>` with the full English translation line, then `<span class='ru'>` with the Russian line.
  The dash is the markup of the build, spaced as in the Russian deck. The dash rule for prose (see Decisions) does not apply to it.
  A tree node holds the same two spans in its bracket. A free opposite shows its `gloss`, which equals the glossary `glosses` line.
- The en span is left out while the target card has no English. Display and CSS are set in the card templates.

Words and forms:
- A Pāli form follows the same card's Russian explanation when it has the form. Otherwise it is the DPD lemma without its number.
  It has the Pāli spelling of Fixed rules and no stress mark. A form that is no headword part, no glossary term and no DPD lemma is reported.
  A form of the Russian card and an English plural such as satipaṭṭhānas are reported this way and are allowed.
- A term has the rendering of its glossary line: dosa is hatred in kusala and akusala, and aversion in sammā-samādhi; dhammā is mental contents in sammā-sati.
  The plural sense on the Dhamma card (phenomena, objects of mind) is the claim of the Russian card and stays.
- Capitals: Noble Eightfold Path and Vipassana (the technique) are capitalized, as the books print them.
  The capitals rule of Decisions governs English renderings and the translation line. A Pāli form keeps its lemma case (nibbāna, tathāgata, vipassanā).
- The apostrophe is straight, inside or after a word (Buddha's, one's). A curly apostrophe fails. A leading or stand-alone apostrophe is not allowed.
  Curly double marks stand only in a translation line, in `lit. “…”`, and in the `en` span that repeats that line in a list item or tree node.
- A counted Pāli term takes the English plural `-s`: the four jhānas, the four satipaṭṭhānas.
  A Pāli form in a bracket, or named as a Pāli word, keeps its own form (dhammā, bhikkhave).
- Abstention and act: the English names the abstention outside the bracket and the bracket names the act: abstaining from lying (musāvāda).
  So a bracket is never read as the abstention itself. The bracket after the English word `abstention` glosses that word and names no act: the five rules of abstention (veramaṇī).
  This exception is the author's own wording.
  The third precept reads complete abstention from sexual activity (abrahmacariyā). A long compound may keep the ellipsis of the Russian card (nacca-gīta…).
  For this last bracket the abstention-and-act rule wins over the Pāli-form rule; the same change was proposed for the Russian card, (abrahmacariyā veramaṇī) → (abrahmacariyā), through the change described above.
- A path factor explanation ends with “It belongs to the sīla / samādhi / paññā group of the path (MN 44).” (the group that fits), and MN 44 is one of its source items.
  The grouping is canonical; the words “In the Goenka tradition” would narrow it.

## Locators

- Book: `p. 45` or `ch. 3, p. 45`. The edition is in `sources.yaml`.
  `p.` is the printed page. The field `pdf` keeps the PDF page, so a check can find the page.
- A book without printed numbers: `pdf p. 7`.
- Web page (vri-mahasati, vridhamma-goodwill, vridhamma-tipitaka): the section heading as printed, `sec. <Pāli heading>`, or the endnote number, `n. 21`. Never a converter number.
- Dictionary (DPD): `s.v. <headword>`, with the entry number when the headword has several. The release is in `sources.yaml`.
- Canon: `DN 22`, `SN 56.11`. A Dhp verse keeps its number (`Dhp 277`); the check maps it to its SuttaCentral range.
- A page that prints only the English (no Pāli) must really render this term; the reviewer checks it.
- A page that prints only a short form of the term (a part of the Pāli) does not support the card. English printed without any Pāli stays allowed.
- `printed_as` on a source item is the spelling of the WHOLE term that the book prints, when it differs from the headword: the same letters with other hyphens or spaces, an inflected form, or at most a quarter of the letters off. Never a part of the term and never another headword. The page must print it.
- Every source item has `src`, `loc`, `for`. `for: tradition`: the `tradition` English itself is printed on the cited page (a whole word match; a plural `s` is allowed).
  The check also accepts British for American spelling, a hyphen for a space and other quote marks; the glossary itself writes American spelling and spaces. `for: literal`: a dictionary rendering. `for: sense`: the page prints the Pāli term and discusses it; use it when `tradition` is null.

## Source precedence

1. Sutta terms: the Mahāsatipaṭṭhāna Sutta edition of the Vipassana Research Institute (`vri-mahasati`).
2. Practice terms: Hart, The Art of Living (`hart-aol`).
3. Goenka, The Discourse Summaries (`goenka-ds`) is a check on the first two.
4. The Digital Pāḷi Dictionary (`dpd`) is the reference for meaning and spelling.
5. SuttaCentral is the reference for sutta references.

If two sources give two renderings and no rule decides, set `status: choice`. The entry then has `options` A and B; the top level repeats A.
The deck's author picks one before the glossary is final. No `choice` may remain in the final glossary.

## No copying

- Write renderings, locators and the bibliography only. Put no quotation in the glossary.
- Copy rule: a book's rendering of one Pāli term up to 5 words counts as a term; cite it, never quote it.
  A longer rendering gets own wording: `tradition: null`, `en` = `literal`, the page cited `for: sense` where the Pāli is printed.
- In `note`, `literal` and the bracket of `en`, no run of 6 or more words may repeat any page of any local book or any DPD text, cited or not.
  A local check covers the cited pages; a wider scan covers all of them and must report no real hit.
- Use no definition text from DPD or SuttaCentral. Use no sentence from any book.
- A single term that equals a source's term is a term, not a copy (“Triple Gem”, “wrong view”).
- A fact about the tradition needs a glossary source. A rendering with no source is not allowed.

## Conflicts with the Russian card

- A conflict means a source states something that cannot be true together with the Russian card:
  another meaning, another referent, a wrong sutta number.
- A different wording, or a narrower or wider synonym, is not a conflict.
- On a conflict: `status: conflict`, an empty `en`, and a row in the conflict list.
  The deck's author decides whether the Russian text changes; the fix is then made directly in the `ru:` block of `dict/`.
- A conflict holds back only its own card.

## Core words

A core word is a headword that is a whole part of another headword (for example `dhamma` in `dhamma-guṇa`).
Each core word has one rendering for use inside compounds (`in_compounds`).
Per-compound English is allowed: `in_compounds` may be a map with `default` and `per_compound`,
and each per-compound rendering has its own source item.
A core word's row shows `tradition` alone in `en`: it is the part rendering used in compounds, so no bracket is needed even when `literal` differs.
The `en` of a core word's row is the card; `in_compounds` is the part. They may differ (sacca: the card is truthfulness, the compounds use truth).
A local check reports a compound whose `en` lacks the rendering of a core part. It is a report, not a failure.

## Decisions

Each choice below is settled. Rejected options are listed where they were weighed.

- Bracket in the translation line: a bracket whenever the general rendering differs in wording from the tradition term.
  `lit.` marks a word-for-word gloss.
- Literal marker: `(lit. “name and form”)`.
- Quotation marks: curly double marks, with the period and the comma inside, as in American usage.
  The local check accepts straight and curly marks in `en`.
  Later rules: see Explanation.
- Dash: an unspaced em dash, as in Chicago style. It governs English prose; the dash in list items is the markup of the build.
- Pāli plural in English text: an English `-s` where the tradition's books use it (saṅkhāras, kalāpas).
  Later rules: see Explanation (the four jhānas; the four satipaṭṭhānas and the general rule).
- Capitals: Buddha, Dhamma (the teaching), Saṅgha and Nibbāna are capitalized as in the headwords.
  The translation line is lower case except proper names and titles, as in the Russian lines.
  Scope for Pāli forms in an explanation: see Explanation, Capitals.
- Explanation size and voice. Rejected: 300 and 500 characters. Rule: see Explanation.
- English markup. Rejected: italic at build time now; a marker in the data. Rule: see Explanation.
- List items and tree nodes. Rejected: the tradition term only; both spans always, with English hidden by CSS. Rule: see Explanation.
- Apostrophe. Rejected: curly everywhere; no apostrophe at all. Rule: see Explanation.
- Abstention and act. Rejected: the earlier precept wordings. Rule: see Explanation.
- Pāli forms in an explanation. Rejected: the DPD lemma always. Rule: see Explanation.
- Term renderings in an explanation. Rejected: aversion everywhere; objects of mind for dhammā in sammā-sati. Rule: see Explanation.
- Capitals in an explanation (`hart-aol` p. 128; `goenka-ds` p. 86). Rejected: lower case. Rule: see Explanation.
- Path factor clause. Rejected: the Goenka qualifier; a clause with no source. Rule: see Explanation.
- Basis and facts. Rule: see Explanation.
- Commentary scheme source. Rejected: naming adhigama in the text; the sentence without a source. Rule: see Explanation.
- Russian half of a named-term change: piloted on the Buddha card. Rejected: batching all named-term changes until every subdeck has English; English only. Rule: see Explanation.

## Checks

The maintainer checks the text with local tools; no tool is part of the build. They check the text form (NFC, no Cyrillic, no stress marks, no dotted m U+1E41, no HTML, no newline, tab, double space, outer space or odd space character),
American spelling, the form of the translation line and its equality with the glossary line, copied runs of 6 or more words, quotation marks, the form of references,
Pāli forms (a word with Pāli letters must be a headword part, a glossary term or a DPD lemma, otherwise it is reported), fact items (each is exactly `claim` and `sources`, the claim has at most 12 words, each source has `src`, `loc` and `for: fact`, a book page has `pdf`),
the length of an explanation, the files of the glossary and their order, the sources, titles and glosses, and the status of each entry.
Each card has a translation and an explanation, and each free opposite has its gloss; a card with a recorded conflict may have no explanation, which is reported.
A fact source is reported when the cited page prints none of the card term, its renderings, the named terms or a listed Pāli form.
A locator check opens the local copy of a source. It accepts a different case, missing diacritics, a plural `s` on the page, a hyphen split at a line end and a paragraph break inside the string.
This file is checked for text form and American spelling too; code spans and fenced blocks are skipped for spelling, so a British spelling may stand only there.

The checks do not judge meaning. The reviewer reads the wording rules and the support of each claim by its cited page, and decides each report that a check leaves open.
A rendering whose status is `choice` fails the check of the finished glossary, and so does a cited source that is not local.
