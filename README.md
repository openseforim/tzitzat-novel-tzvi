# Jacob Sasportas, *Kitzur Tzitzat Novel Tzvi*: Hebrew and English

Rabbi Jacob Sasportas (c. 1610–1698) kept a contemporary dossier of letters, reports, and polemical replies during the Sabbatean crisis of 1665–1668. In 1737 David ben Raphael Meldola abridged Sasportas's manuscript in Amsterdam as *Kitzur Tzitzat Novel Tzvi*; Jacob Emden (Ya'avetz) re-edited and annotated it in Altona in 1757, and M. A. Belinson reprinted that edition at Odessa in 1867. No complete English translation is known. This repository holds the Rashi-script Hebrew text checked line by line against the Odessa 1867 scan, a paragraph-aligned English translation, and the reader build scripts.

<!-- top block: made by openseforim-kit/scripts/readme_top_block.py; edit work.json, not these lines -->
**[Read it at openseforim.org/tzitzat-novel-tzvi](https://openseforim.org/tzitzat-novel-tzvi/)**

- **Status:** In progress · Parts 1–12 (prefaces, outbreak of 1665–66, Venice/Prague/Smyrna/Livorno correspondence, and Gallipoli reports)
- **Cite:** Jacob Sasportas, *Kitzur Tzitzat Novel Tzvi*, Hebrew text (Odessa 1867) with English translation, ed. Ezra Brand. Open Seforim, <https://openseforim.org/tzitzat-novel-tzvi/>.
- **Found a mistake?** [Open an issue](https://github.com/openseforim/tzitzat-novel-tzvi/issues) on this repository.
<!-- end of top block -->

## Status

| Part | Section | Pages (Odessa 1867) | Status |
|---|---|---|---|
| 1 | Jacob Emden's introduction and the 1867 publisher's note | `p007` (leaf 1b) | Published (16-Dec-2026): 3 units, 21 sentence pairs, 1,244 En words, 6 `⚠` notes |
| 2 | David Meldola's preface and the outbreak of 1665–1666 | `p008`–`p011-1` (leaves 2a–3b) | Published (16-Dec-2026): 14 units, 59 sentence pairs, 3,561 En words, 6 `⚠` notes |
| 3 | First dispatches, Nathan of Gaza, and the Hamburg controversy | `p011+1`–`p015-4` (leaves 3b–5b) | Published (16-Dec-2026): 15 units, 112 sentence pairs, 5,859 En words, 8 `⚠` notes |
| 4 | Letters from the Land of Israel and Sasportas's treatise to Joseph Halevi (part 1) | `p015+4`–`p021-2` (leaves 5b–8b) | Published (16-Dec-2026): 25 units, 124 sentence pairs, 7,099 En words, 2 Emden notes, 15 `⚠` notes |
| 5 | Sasportas's treatise to Joseph Halevi (part 2) | `p021+2`–`p025-1` (leaves 8b–10b) | Published (16-Dec-2026): 3 units, 75 sentence pairs, 4,712 En words, 10 `⚠` notes |
| 6 | Letter to Rabbi Samuel Aboab in Venice | `p025+1`–`p028-1` (leaves 10b–12a) | Published (16-Dec-2026): 5 units, 64 sentence pairs, 4,177 En words, 7 `⚠` notes |
| 7 | Rabbi Samuel Aboab's reply and Rabbi Joshua Nantua's letter from Alexandria | `p028+1`–`p030-3` (leaves 12a–13a) | Published (16-Dec-2026): 8 units, 59 sentence pairs, 3,392 En words, 11 `⚠` notes |
| 8 | The Vision of Abraham and the Venice–Constantinople correspondence | `p030+3`–`p032-4` (leaves 13a–14a) | Published (17-Dec-2026): 9 units, 46 sentence pairs, 2,756 En words, 10 `⚠` notes |
| 9 | Letters to Venice and Prague, Rabbi Simeon's reply, and Solomon Ḥai Saraval's report | `p032+4`–`p036-1` (leaves 14a–16a) | Published (17-Dec-2026): 11 units, 66 sentence pairs, 4,385 En words, 12 `⚠` notes |
| 10 | Epistle to the rabbis of Smyrna (Aaron Lapapa and Solomon Algazi) | `p036+1`–`p041-1` (leaves 16a–18b) | Published (17-Dec-2026): 10 units, 111 sentence pairs, 7,402 En words, 14 `⚠` notes |
| 11 | Correspondence with Rabbi Raphael Supino of Livorno | `p041+1`–`p045-1` (leaves 18b–20b) | Published (17-Dec-2026): 5 units, 84 sentence pairs, 4,958 En words, 18 `⚠` notes |
| 12 | Imprisonment at Gallipoli, the Polish scholars' visit, and Sasportas's dream | `p045+1`–`p047-3` (leaves 20b–21b) | Published (17-Dec-2026): 8 units, 59 sentence pairs, 3,419 En words, 1 Emden note, 9 `⚠` notes |

Total published: 12 parts (`p007`–`p047-3`, leaves 1b–21b), 116 units, 880 sentence pairs, 52,964 English words, 3 Jacob Emden notes, 126 `⚠` notes, and 30 documents in [the Letters & Correspondents index](https://openseforim.org/tzitzat-novel-tzvi/letters.html).

Not translated yet: `p047+3`–`p107` (leaves 21b–p. 104: Sasportas's extended reply to Raphael Supino, further letters and replies of 1666–1668, and Jacob Emden's closing excerpts).

## Sources

- **Base text:** *Kitzur Tzitzat Novel Tzvi*, Odessa: M. A. Belinson, 1867 (5627), based on Jacob Emden's 1757 edition of David Meldola's 1737 abridgement (public domain). Scan: [HathiTrust 011562861 / hvd.hwmqgn](https://catalog.hathitrust.org/Record/011562861) (Harvard University Library, Widener Heb 13938.991.10; 111 PDF pages, `p006`–`p107` content).
- **Not used as a source:** Isaiah Tishby's complete critical edition from manuscript (Jerusalem: Mosad Bialik, 1954) and Yaacob Dweck's *Dissident Rabbi* (Princeton, 2019) are in copyright and are not used for text or notes.
- See [RESEARCH.md](RESEARCH.md) for the full source survey and [GPT-SEARCH-PROMPT.md](GPT-SEARCH-PROMPT.md) for open bibliographic checks.

## Method

- **OCR:** Kraken with the PP-OCRv6 medium model (Kaggle batch 3): 102 page files (`data/he_raw/p006.txt`–`p107.txt`).
- **Checking:** Proofread line by line against enlarged strips of the Odessa 1867 scan (`data/he/pNNN.txt`); spelling, abbreviations, and punctuation are preserved as printed; running heads and catchwords are omitted.
- **English:** Paragraph-aligned (`data/en/part-NN.en.txt`), close to the Hebrew. Biblical, Talmudic, Midrashic, and Zoharic references are verified against Sefaria texts on disk; uncertain readings and print defects carry `⚠` notes (`data/en/part-NN.notes.json`).
- **Features:** Sentences view (`data/seg/part-NN.seg.json`) pairing sentences across long paragraphs, Jacob Emden's 1757 two-column marginal notes extracted as numbered footnotes below each part, and a chronological **Letters & Correspondents Index** (`docs/letters.html`, `data/index/letters.json`, `scripts/letters_index.py`).

## Licence

Texts and translation: [CC BY-SA 4.0](LICENSE).

## For developers

The pages are built by GitHub Actions on every push and once a day (`.github/workflows/build.yml`, with the shared build kit [openseforim/kit](https://github.com/openseforim/kit)); `docs/*.html` and `docs/work.json` are not committed. To preview locally: `py -3.13 scripts/build_site.py` (needs the kit: `py -3.13 -m pip install -e ../openseforim-kit`).
