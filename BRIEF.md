# Brief: Proofreading and translating *Kitzur Tzitzat Novel Tzvi* (Odessa 1867)

You are working on the Open Seforim reader for Jacob Sasportas, *Kitzur Tzitzat Novel Tzvi* (Odessa: M. A. Belinson, 1867; based on Jacob Emden's 1757 edition of David Meldola's 1737 abridgement of Sasportas's dossier from 1665–1668).

Repository: `C:\Users\ezrab\Ezra Brandt\Claude\judaica\tzitzat-novel-tzvi` (`REPO`).
Shared corpora: `C:\Users\ezrab\Ezra Brandt\Claude\judaica\corpora\sefaria\`.
Corpus search tool: `py -3.13 -I "C:\Users\ezrab\Ezra Brandt\Claude\judaica\tools\corpus_find.py" "<phrase>" [--in Tanakh|Bavli|...] [--loose]`.
Bible reference checker: `py -3.13 -m oskit.verses check <file>`.

Use `py -3.13 -I` for Python (never `python`). Do **not** run `git` or `scripts/build_site.py` from a translation unit subagent.

---

## 1. Proofread the Hebrew (`data/he/pNNN.txt`)

- **Draft:** `REPO\data\he_raw\pNNN.txt` (Kraken PP-OCRv6 medium on Rashi script).
- **Source of truth:** enlarged horizontal strips `REPO\data\work\pilot\crops\pNNN_*.png` (and later `data/work/<batch>/crops/`). Inspect every strip with `read_file`. The image always decides.
- **Line 1 (`@ <label>`):** Write `@ 1b` for `p007`, `@ 2a` for `p008`, `@ 2b` for `p009`, `@ 3a` for `p010`, `@ 3b` for `p011`, etc. (folio + `a`/`b` up to where the print switches to page numbers).
- **Drop non-body elements:**
  - Running heads (`ציצת נובל צבי`, `קצור ציצת נובל צבי`, leaf letters `ב`, `ג`, or Arabic page numbers at the top).
  - Bottom catchwords (e.g., `והמבצר`, `לפי`, `(זה`, `לצאת`). Verify at the foot of each page image that the catchword is dropped and not repeated at the top of the next page.
  - Handwritten library shelfmarks (`Heb...`) and library ownership stamps (`HARVARD UNIVERSITY LIBRARY ...`). If a stamp covers printed text (as on `p007` lines 28–29), read whatever letters remain visible around the stamp, reconstruct any hidden characters only if certain from context/Scripture, and mark the place with `⚠n` in the English + a factual note in `part-NN.notes.json`.
- **Paragraphs & Headings:**
  - Keep one file line per printed line. Do not join lines.
  - Insert a blank line wherever a new paragraph starts (marked by bold square opening words, indentation, or a centered short ending line before it).
  - Put a blank line at the top of `pNNN.txt` (right after `@ <label>`) ONLY if the page begins a new paragraph; otherwise no blank line after `@ <label>`.
  - Centered headings or section titles (e.g., `אלה דברי יעב"ץ`, `נאום המלבה"ד`, letter headers): prefix with `# ` (and `# ` + `#+ ` if a heading spans two printed lines), with a blank line before and after.
  - Decorative printer rules (`---` or ornament dividers between Emden's introduction and the Odessa publisher's note on `p007`) are omitted; use a blank line and `# ` heading instead.
- **Typography & spelling:**
  - Preserve printed spelling, Hebrew abbreviations (`זצ"ל`, `עכ"ל`, `י"ל`, `לפ"ק`, `ע"כ`, `ג"כ`, `שר"י`, `ל"ה`), punctuation (`:` and `.` as printed), and parentheses `( ... )` as printed.
  - Common Rashi-script OCR errors to watch for: `ת`/`ח`, `ב`/`כ`, `ד`/`ר`, `ס`/`ם`, `צ`/`ל`, `ו`/`ז`/`ן`, `ע`/`צ`, `ש`/`מ`, ligature `אל` read as `ל` or `מ`.
  - Keep edition misprints as printed in `data/he/`; note them in `part-NN.notes.json` and translate the intended sense (or mark with `⚠`).

---

## 2. Translate into English (`data/en/part-NN.en.txt` and `data/en/part-NN.notes.json`)

- **Alignment:** One English paragraph block (separated by blank lines) per Hebrew unit (`# ` heading or paragraph) that **begins** in that part's page specs (`p011-1` = lines before the 1st blank line on `p011`). Count Hebrew units and English blocks so they match 1:1.
- **Style:** Plain, accurate, readable modern English close to the Hebrew—preserve first-person voice (Emden, Meldola, Sasportas, the Odessa publisher), no silent omissions, no padding or modern editorializing inside prose.
- **Medieval/early-modern peoples, lands, and eras (`AGENTS.md`):**
  - `ישמעאלים` → "Muslims" (religion/rule) or "Arabs" (people/language).
  - `תוגר` / `המלך התוגר` → "the Ottoman Sultan" / "the Turks" (keep concise and accurate to 1665–66 context; can gloss `[lit. Togarmah]` once if helpful).
  - `אדום` → "Christians" / "Christian lands" (unless biblical Edom).
  - `לשון הקודש` → "Hebrew" (not "the holy tongue").
  - `כותבי הדורות` / `סופרי הדורות` → "the chronographers".
- **Jewish dates (`AGENTS.md`):**
  - Every date or year in a Jewish era gets its common-era equivalent in `[square brackets]`, including chronograms and abbreviated years:
    - Creation era (`AM`): `CE = AM - 3761 / - 3760` (`5426 [1665/6]`, `5497 [1736/7]`, `5627 [1866/7]`).
    - Specific Hebrew month + day + year: compute exact CE date (`22 Kislev 5426` = `[30 November 1665]`; verify exact calendar conversion in Python!).
- **Quotations (`עכ"ל`, `ע"כ`, `עד כאן`):**
  - If the quotation is inside quotation marks, omit `"thus far his words"`. Use `"thus far his words"` (or `"thus far [his words]"`) only when there are no quotation marks.
- **Citations & references:**
  - Verify all explicit and implicit biblical, Talmudic, Midrashic, and Zoharic quotes against `corpora\sefaria\` using `corpus_find.py` and `oskit.verses`.
  - Add verified biblical/rabbinic references in `[gray brackets]` using Sefaria English names (e.g., `[Eccl 2:13]`, `[Isa 62:1]`, `[Zohar I, 184b]`, `[Sanhedrin 97a]`). Note: `oskit.cite` automatically turns standard references in text into Sefaria links.
- **Book titles & names:**
  - Italicize book titles with `*...*` (e.g., `*Tzitzat Novel Tzvi*`, `*Torat ha-Kena'ot*`, `*Zohar*`). Do not italicize biblical books or Talmud tractate names.
  - Consistent English names: Jacob Sasportas (`יעקב ששפורטש`), Abraham Sasportas (`אברהם ששפורטש`), Jacob Emden / Ya'avetz (`יעב"ץ`), David Meldola (`דוד ... מילדולה`), Raphael Meldola (`רפאל מילדולה`), Shabbetai Tzvi (`שבתי צבי`), Nathan of Gaza (`נתן העזתי`), Raphael Joseph [Chelebi] (`רפאל יוסף`), Meir Grünspan (`מאיר גרינשפאן`), Abraham Joshua Heschel Barsky (`אברהם יהושע העשיל בארסקי`), Menaḥem Naḥum (`מנחם נחום`).
- **Uncertain readings & notes (`⚠n`):**
  - Number `⚠1`, `⚠2`, ... **fresh from 1 inside each part** (wait—check `build_site.py`: `id="n{k}"`, `id="r{k}"` are per-HTML-page! Yes, number `⚠1`, `⚠2`, ... uniquely **per part** across the whole `part-NN.en.txt`, starting at `⚠1`, matching keys `"1"`, `"2"`, ... in `data/en/part-NN.notes.json`, each `{"he": "...", "note": "..."}`).
  - Also create an empty `data/en/part-NN.fn.en.txt` if there are no printed footnotes on the page.
- **Never use copyrighted Tishby (1954) or Dweck (2019) text or notes.**

---

## 3. Two-column Emden marginal notes, recurring terms, and Wave 1 folios

- **Two-column Emden marginal notes (`p018`, `p019`, and later flagged pages in `data/work/layout_scan.txt`):**
  Jacob Emden's 1757 marginal notes (`הערות יעב"ץ`) are set in a narrow left column alongside Sasportas's main text (right column). Proofread using the dedicated column crops (`p018_main.png` / `p018_emden.png`, `p019_main.png` / `p019_emden.png`):
  1. Read Sasportas's main-column lines in order (above, beside, and below the 2-column zone) — never merge Emden's narrow column into Sasportas's lines.
  2. Place `1)` right after the Hebrew word/sentence in Sasportas's text that Emden's note glosses (or at the best anchor if no marker is printed).
  3. At the bottom of `data/he/pNNN.txt`, add a line `---`, then `1) <Emden's note lines>` (one line per printed line).
  4. In `data/en/part-NN.en.txt`, place `{1}` at the matching English anchor; in `data/en/part-NN.fn.en.txt`, translate the note beginning `1) ...` (consecutive numbering per page in Hebrew; `build_site.py` numbers notes sequentially across the part).
- **Recurring Rashi-script terms & abbreviations:**
  - `שר"י` → "may his name rot" (or "the wicked one"; keep concise)
  - `לפ"ק` → "of the minor era" (omit redundant phrase if bracketed CE year already clarifies `[1665/6]`, or translate cleanly)
  - `מלבה"ד` → "the publisher" (*ha-mevi le-veit ha-defus*)
  - `ס"ט` → Sephardi signature formula (*sofo tov* / *Sephardi tahor* — omit or gloss once; e.g., keep as "S.T." or omit after name with note if helpful)
  - `כ"ת` / `מעכ"ת` → "Your Honor" / "Your Excellency"
  - `תוגר` / `המלך התוגר` → "the Turks" / "the Ottoman Sultan"
  - `כנאפי"גי` → *kapıcı* (Ottoman gatekeeper/guard)
  - Watch out for `איזמיר` (Smyrna/Izmir; OCR often reads `אחמיר`/`איחמיר`), `חברון` (Hebron; check `אברון` on scan), `קושטאנטינא` (Constantinople), `ליוורנו` (Livorno).
- **Folio labels (`@ <label>`) for Wave 1 (`p012`–`p030`):**
  `p012`=`4a`, `p013`=`4b`, `p014`=`5a`, `p015`=`5b`, `p016`=`6a`, `p017`=`6b`, `p018`=`7a`, `p019`=`7b`, `p020`=`8a`, `p021`=`8b`, `p022`=`9a`, `p023`=`9b`, `p024`=`10a`, `p025`=`10b`, `p026`=`11a`, `p027`=`11b`, `p028`=`12a`, `p029`=`12b`, `p030`=`13a` (verify every recto folio letter on the scan!).
- **Folio labels (`@ <label>`) for Wave 2 (`p031`–`p047`):**
  Odessa 1867 prints Hebrew folio letters on rectos (even `pNNN`) and Arabic page numbers (`2 × leaf`) on versos (odd `pNNN`). Wave 2 folios: `p031`=`13b` (prints `62` misprint for `26`), `p032`=`14a` (`יד`), `p033`=`14b`, `p034`=`15a` (`טו`), `p035`=`15b`, `p036`=`16a` (`טז`), `p037`=`16b`, `p038`=`17a` (`יז`), `p039`=`17b`, `p040`=`18a` (`יח`), `p041`=`18b` (`36`), `p042`=`19a` (`יט`), `p043`=`19b` (`38`), `p044`=`20a` (`כ`), `p045`=`20b`, `p046`=`21a` (`כא`), `p047`=`21b` (`42`).
- **Wave 2 two-column note (`p047`):**
  On `p047` lines 26–30 (verso outer margin = **LEFT** column, `p047_emden.png`; Sasportas's main text = **RIGHT** column, `p047_main.png`), Jacob Emden adds a 5-line gloss (`שקל המחבר קלות כחמורות... מן הקל מביא אל החמור :`). Anchor `1)` in Sasportas's sentence, place `---` + `1) <Emden note lines>` at the bottom of `data/he/p047.txt`, `{1}` in `part-12.en.txt`, and `1) ...` in `part-12.fn.en.txt`.
- **Folio labels (`@ <label>`) for Wave 3 (`p048`–`p066`):**
  `p048`=`22a`, `p049`=`22b`, `p050`=`23a`, `p051`=`23b`, `p052`=`24a`, `p053`=`24b`, `p054`=`25a`, `p055`=`25b`, `p056`=`26a`, `p057`=`26b`, `p058`=`27a`, `p059`=`27b`, `p060`=`28a`, `p061`=`28b`, `p062`=`29a`, `p063`=`29b`, `p064`=`30a`, `p065`=`30b`, `p066`=`31a`.
- **Wave 3 two-column Emden notes (ALL on the LEFT column; Sasportas on RIGHT):**
  - `p049`–`p050` (cross-page, Part 13): place `1)` anchor on `p049` L35, `---` + `1) <p049 Emden lines>` at bottom of `p049.txt`, and `---` + `<p050 Emden lines>` (**no** `1)` prefix!) at bottom of `p050.txt` so `build_site.py` joins them as `{1}`.
  - `p055` (Part 14): 21-line Emden note on L14–33 (`---` + `1) <lines>`).
  - `p057` (Part 15): 7-line Emden note on L1–7 (`---` + `1) <lines>`).
  - `p062` (Part 17, file owned by Part 16): 7-line Emden note on L34–40 beside Shabbetai Tzvi's letter to Sofia (`---` + `1) <lines>`).
- **Citation brackets:** Never combine a Tanakh ref and a Talmud/Mishnah ref (or multiple Talmud refs) inside a single `[...; ...]` bracket; keep separate brackets (e.g., `[Mal 2:16] [Gittin 90b]`) so `oskit.cite.link_outside_osv` links every citation.

---

## 4. Required editorial pass for every installment

Review all three items below alongside the scans, including both sides of a shared page. The person integrating the part checks the resulting HTML and both indexes before publication.

### Typography and lettered notes

- Inspect each line for switches from Rashi to square type, changes of size and dots above letters. Distinguish ordinary paragraph openings from meaningful emphasis. Record the scan, line, exact letters or phrase, and any uncertainty. Attribute typography to the Odessa printing unless another witness establishes an earlier origin.
- Keep the checked Hebrew plain. In `scripts/editorial.py` use `MARKS` for date words or quotations and `ACROSTICS` for individual initials. Mark only the contributing letters. The reader renders these in bold, adding italics and an underline for acrostic initials.
- **Always explain every meaningful typographic distinction in a lettered translator’s note**, including repeated occurrences. A short link to the fuller explanation is fine. Use `data/en/part-NN.tn.json` with a letter key, 1-based `row`, unique English `after` phrase within a single aligned segment, and `html`. Explain the reading, biblical source or calculation and link the scan or parallel where helpful. Distinguish an uncertain interpretation from the visible print. A warning note alone does not replace this note.
- Check that initials spell the proposed name and that the marked letters give the stated date. Compare עם נושע on scans 34 and 35 (נושע = 426). In תזכ״ה the ה can represent the millennium. For the sustained reuse of Job see [issue 2](https://github.com/openseforim/tzitzat-novel-tzvi/issues/2).
- The build requires a lettered note in each marked paragraph. Manually confirm that it covers every marked phrase and that the badge, note and return link work.

### Correspondence and document boundaries

- Update `data/index/letters.json` for each new document or report. Preserve existing L numbers. Include sorting key, Hebrew and civil dates with uncertainties, sender, recipient, origin, destination, kind, short summary, part and a working paragraph link.
- Compare the opening, signature, closing formula and return to narrative. Add confirmed complete paragraph ranges to `RANGES` in `scripts/editorial.py` as (first part, first row, last part, last row). Revisit documents that began in a previous installment. For an incomplete text, embedded excerpt or mid-paragraph transition, record what is known in the index without implying a false boundary.
- Check the opening and closing labels against the Hebrew, including nested quotations. Follow links both ways between the text and `letters.html`.

### Translation terminology

Transliterate and italicize chapter names throughout the translation and notes, e.g. *Ve’ellu Megalleḥin* and *Ellu Hen Ha-Lokin*. Keep numbered chapter references in English.

Use *Ra‘aya Meheimna* for רעיא מהימנא. Render kabbalistic קליפה as “husk” and קליפות as “husks”.

### People and allegiances

- Update `data/index/people.json` for new figures and new evidence about existing figures. Check variant names before adding an entry. Include English and Hebrew names, position, a concise evidence statement and supporting [part, row] pairs.
- Use Support, Opposition, Caution or inquiry, or Disputed or unclear. Identify whose judgment is being reported. A disputed signature alone does not establish allegiance. Describe changes over time, particularly before and after the conversion, and retain links to both stages.
- Verify the evidence links on `names.html` and test English and Hebrew search. Check all three features after rebuilding. Confirm that the text and sentence alignment survive the changes and that published pages and downloads contain the corrected readings.

### Chronograms, gematria and wordplay

- Review every installment for dates embedded in words, numerical arguments, acrostics and notarikon, bilingual or polemical puns, and deliberate recastings of quotations. Also review unmarked language, signatures, marginal material and repetitions in quoted letters. Exclude ordinary abbreviations and unaltered citations. Record a negative review in the handoff if there are no additions.
- Add each occurrence to `data/index/wordplay.json` alongside the lettered note, citation, typography and correspondence work. Reuse the stable English `id` and gloss for the same device across letters. Copy a row of the appropriate kind. Supply the exact Odessa excerpt, part, row, scan, local note anchor if present, speaker of the quoted words, position in context, print signal and interpretive confidence separately. Use Other for mixed or ambiguous positions. Check the original image, including the correct side of a page break. Keep the explanation intelligible by itself when filtered.
- Verify the source and give its label and Sefaria path for a popup. Explain the alteration or second meaning. Keep type evidence specific to the edition. Always explain significant typography in a lettered note. Include scholarly parallels with direct links when available and distinguish proposed readings from explicit statements.
- For numerical entries supply `calc` (Hebrew terms separated by | for equal sums), `value` and, for dates, full Hebrew `year`. Explain omissions, final forms, thousands, expansions or extra units. For a mismatch calculate the transmitted spelling and state the proposed or claimed total separately. For initials end the English gloss with the extracted Hebrew name. Preserve the print even where a calculation suggests a correction.
- Run `scripts/build_site.py`. It generates `wordplay.html` and `wordplay.csv`, checks row and scan text, anchors, sums, initials and coverage of MARKS and ACROSTICS. Check grouped links, filters, the CSV and a source popup after deployment. Include index counts and unresolved readings in the handoff.

### Resume after Part 31
Part 32 starts at `p092+6`, וכמו שג״כ בא נביא אחד, the report of Shabbetai Raphael. The last two blocks of p092 are transcribed and unpublished. Check them against the scan again as the second runs into p093. L47 is reported indirectly, L48 is Nathan’s circular, L49 the Constantinople reply and L50 the Venetian certification. The two glosses in Part 30 are numbered locally on each Hebrew page.
