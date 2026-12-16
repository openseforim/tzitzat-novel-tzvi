# Jacob Sasportas, *Kitzur Tzitzat Novel Tzvi*: Hebrew and English

Rabbi Jacob Sasportas (c. 1610–1698) kept a contemporary dossier of letters, reports, and polemical replies during the Sabbatean crisis of 1665–1668. In 1737 David ben Raphael Meldola abridged Sasportas's manuscript in Amsterdam as *Kitzur Tzitzat Novel Tzvi*; Jacob Emden (Ya'avetz) re-edited and annotated it in Altona in 1757, and M. A. Belinson reprinted that edition at Odessa in 1867. No complete English translation is known. This repository holds the Rashi-script Hebrew text checked line by line against the Odessa 1867 scan, a paragraph-aligned English translation, and the reader build scripts.

<!-- top block: made by openseforim-kit/scripts/readme_top_block.py; edit work.json, not these lines -->
**[Read it at openseforim.org/tzitzat-novel-tzvi](https://openseforim.org/tzitzat-novel-tzvi/)**

- **Status:** In progress · Parts 1–2 (Emden's introduction, Meldola's preface, and the 1665–1666 opening summary)
- **Cite:** Jacob Sasportas, *Kitzur Tzitzat Novel Tzvi*, Hebrew text (Odessa 1867) with English translation, ed. Ezra Brand. Open Seforim, <https://openseforim.org/tzitzat-novel-tzvi/>.
- **Found a mistake?** [Open an issue](https://github.com/openseforim/tzitzat-novel-tzvi/issues) on this repository.
<!-- end of top block -->

## Status

| Part | Section | Pages (Odessa 1867) | Status |
|---|---|---|---|
| 1 | Jacob Emden's introduction and the 1867 publisher's note | `p007` (leaf 1b) | Published (pilot, 16-Dec-2026): 3 units, 6 `⚠` notes, 56 verified citations |
| 2 | David Meldola's preface and the outbreak of 1665–1666 | `p008`–`p011-1` (leaves 2a–3b) | Published (pilot, 16-Dec-2026): 14 units, 6 `⚠` notes, 50 verified citations |

Not translated yet: `p011+1`–`p107` (leaves 3b–p. 104: the letters, reports, and replies of 1665–1668, plus Jacob Emden's closing appendices).

## Sources

- **Base text:** *Kitzur Tzitzat Novel Tzvi*, Odessa: M. A. Belinson, 1867 (5627), based on Jacob Emden's 1757 edition of David Meldola's 1737 abridgement (public domain). Scan: [HathiTrust 011562861 / hvd.hwmqgn](https://catalog.hathitrust.org/Record/011562861) (Harvard University Library, Widener Heb 13938.991.10; 111 PDF pages, `p006`–`p107` content).
- **Not used as a source:** Isaiah Tishby's complete critical edition from manuscript (Jerusalem: Mosad Bialik, 1954) and Yaacob Dweck's *Dissident Rabbi* (Princeton, 2019) are in copyright and are not used for text or notes.
- See [RESEARCH.md](RESEARCH.md) for the full source survey and [GPT-SEARCH-PROMPT.md](GPT-SEARCH-PROMPT.md) for open bibliographic checks.

## Method

- **OCR:** Kraken with the PP-OCRv6 medium model (Kaggle batch 3): 102 page files (`data/he_raw/p006.txt`–`p107.txt`).
- **Checking:** Proofread line by line against enlarged strips of the Odessa 1867 scan (`data/he/pNNN.txt`); spelling, abbreviations, and punctuation are preserved as printed; running heads and catchwords are omitted.
- **English:** Paragraph-aligned (`data/en/part-NN.en.txt`), close to the Hebrew. Biblical, Talmudic, Midrashic, and Zoharic references are verified against Sefaria texts on disk; uncertain readings and print defects carry `⚠` notes (`data/en/part-NN.notes.json`).
- **Planned features:** A chronological **Letters & Correspondents Index** (`letters.html`) indexing every dated letter/document (`date`, `sender`, `recipient`, `origin → destination`, `summary`, row link) as Parts 3+ are translated (see `BRIEF.md`).

## Licence

Texts and translation: [CC BY-SA 4.0](LICENSE).

## For developers

The pages are built by GitHub Actions on every push and once a day (`.github/workflows/build.yml`, with the shared build kit [openseforim/kit](https://github.com/openseforim/kit)); `docs/*.html` and `docs/work.json` are not committed. To preview locally: `py -3.13 scripts/build_site.py` (needs the kit: `py -3.13 -m pip install -e ../openseforim-kit`).
