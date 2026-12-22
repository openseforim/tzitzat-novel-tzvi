# Brief: *Kitzur Tzitzat Novel Tzvi* (Odessa 1867)

The book is complete (Part 40 ends on `p107`, 22-Dec-2026). This brief is for corrections, and a model for a similar work.
Jacob Sasportas's dossier of 1665–1670, abridged by David Meldola (1737), edited with notes by Jacob Emden (1757), reprinted
by M. A. Belinson (Odessa 1867).

**Read first:** `openseforim-kit/docs/TRANSLATION-RULES.md` (style, names of peoples, dates, references, `⚠` notes: the same for
every reader). Here stands only what is special to this work.

Never use the text or notes of Tishby (1954) or Dweck (2019): in copyright. An agent that works on one part does not run `git` or the
full build. Python: `py -3.13 -I`.

## Hebrew (`data/he/pNNN.txt`)

- Draft: `data/he_raw/pNNN.txt`. Read against strips of the scan (`scripts/crops.py <folder> pNNN`); the image decides. Rashi script:
  look twice at ת/ח, ב/כ, ד/ר, ס/ם, צ/ל, ו/ז/ן, ע/צ, ש/מ and the ligature אל. Final mem and samekh are nearly alike.
- First line `@ <leaf>`: `p007` = `1b`, `p008` = `2a`, and so on (even files are the a-side) to `p107` = `52b`.
- One file line for each printed line. A blank line where a new paragraph starts (square opening word that hangs out, after a short
  centred line); at the top of a page only if the page begins a paragraph. A square word inside a paragraph is only a
  sentence opening. Headings: `# `, a second line `#+ `.
- **Emden's side notes** stand in a narrow left column (`p018`, `p019`, `p047`, `p049`–`p050`, `p055`, `p057`, `p062`, `p096`–`p098`). Read each
  column by itself (`oskit.pagework cut`). His lines go to the foot after `---`, as `1) …`; the call `1)` stands after the
  words he explains. A note that runs on to the next page continues there after `---` without a number. English: `{1}` in the
  text, `1) …` in `part-NN.fn.en.txt`.
- Two parts on one page: page specs in `scripts/config.py` (`p011-1` = up to the first blank-line break, `p011+1` = from it).

## English: names and terms of this work

| Hebrew | English |
|---|---|
| שר"י, ימ"ש | "may his name rot", "may his name be blotted out" |
| תוגר, המלך התוגר | "the Turks", "the Ottoman Sultan" |
| כ"ת, מעכ"ת | "Your Honor", "Your Excellency" |
| מלבה"ד | "the publisher" |
| ס"ט (after a signature) | *S.T.* |
| לפ"ק | "by the minor reckoning"; left out when the year in brackets makes it clear |
| אנשי המעמד; השררה | "the men of the *Ma‘amad*"; "the government" |
| כנאפי"גי | *kapıcı* |
| רעיא מהימנא; קליפה | *Ra‘aya Meheimna*; "husk" |

Jacob Sasportas, Abraham Sasportas, Jacob Emden (Ya'avetz), David Meldola, Shabbetai Tzvi, Nathan of Gaza, Raphael Joseph, Shabbetai
Raphael, Cardozo of Tripoli, Jacob Ibn Sa‘dun, Aaron ha-Sab‘uni, Meir Grünspan. Smyrna, Constantinople, Livorno, Salé, Marrakesh, Fez,
Tetuan, Meknes, Tadla. All names: `data/index/people.json`.

## Typography of the print

- Look for square type, larger letters and dots above letters inside the Rashi text. What is not an opening has a meaning: mark only the
  letters concerned in `scripts/editorial.py` (`MARKS` for date words and quotations, `ACROSTICS` for initials), and explain
  **each** place in a lettered note (`part-NN.tn.json`: `row`, `after`, `html`). The build stops when a marked paragraph has no note.
- Count: do the initials spell the name, do the marked letters give the year? (עם נושע = 426; in תזכ״ה the ה can be the
  millennium.) The reuse of Job: [issue 2](https://github.com/openseforim/tzitzat-novel-tzvi/issues/2).
- It is the Odessa print's typography, unless another witness shows that it is older.

## The two indexes

- `data/index/letters.json`: one entry for each document or reported letter; the L numbers never change. A complete document whose
  limits are paragraph breaks also stands in `RANGES` (`editorial.py`): first part, row, last part, row. Do not mark a limit
  that falls inside a paragraph.
- `data/index/people.json`: name, Hebrew, position, one sentence of evidence, [part, row] pairs. Support, Opposition, Caution or
  inquiry, Support followed by opposition, Disputed or unclear. Say whose judgement it is; a signature that is disputed
  proves nothing.

## Chronograms, gematria and wordplay (`data/index/wordplay.json`)

- One entry for each occurrence: dates inside words, numerical arguments, acrostics, puns, and quotations that are changed on purpose; also
  unmarked ones. Not ordinary abbreviations or unchanged citations. The same device in several letters keeps one `id` and `gloss`.
- Copy an entry of the same kind. Exact words of the print (`he`), part, row, scan (the right side of a page break), the note (`tn-a`, `n3`
  or ""), speaker of the words, position (Support, Opposition, Other), print signal, confidence. The explanation must be clear by
  itself. Source: label and Sefaria path.
- Numbers: `calc` (Hebrew terms, `|` between equal sums), `value`, and for a date the full `year`. Say what is left out or added. A sum that
  does not come out: calculate the printed spelling, and give the claimed total apart. Acrostics: the gloss ends with the name.
- The build makes `wordplay.html` and `wordplay.csv` and stops when a text, scan, note or sum is wrong, or when a place of `MARKS` or
  `ACROSTICS` has no entry.

## After a correction

1. `py -3.13 -I -m oskit.pagework check . NN` (from this folder).
2. The build says which rows "changed since aligned": align them again (`scripts/seg_align.py`, commands at its head).
3. `py -3.13 -I scripts/build_site.py`; look at the page, the lettered notes, `letters.html`, `names.html` and `wordplay.html`.
