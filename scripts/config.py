"""Settings of the Kitzur Tzitzat Novel Tzvi reader, used by build_site.py and make_scans.py."""

SHORT = "Sasportas, Kitzur Tzitzat Novel Tzvi"
TITLE_HE = "קצור ציצת נובל צבי"
TITLE_HTML = "Jacob Sasportas, <i>Kitzur Tzitzat Novel Tzvi</i>"
SUBTITLE = "The Withered Flower of the Gazelle (abridged, 1665–1668): letters and reports against Shabbetai Tzvi, with an English translation"
EDITION = "Odessa 1867"
SCAN_NAME = "the HathiTrust scan (Harvard copy)"
NOTES_HEAD = "Jacob Emden's notes (Altona 1757)"
REST = "Leaves 13a–p. 104 (the Vision of Abraham, further letters and replies of 1666–1668, and Jacob Emden's closing excerpts)"

HATHI_ID = "hvd.hwmqgn"
HATHI_CATALOG = "https://catalog.hathitrust.org/Record/011562861"


def scan_url(stem):
    """Link to the corresponding HathiTrust page (PDF page == seq)."""
    seq = int(stem[1:])
    return f"https://babel.hathitrust.org/cgi/pt?id={HATHI_ID}&seq={seq}"


# Page files follow the extracted PDF pages (p006 = title page, p007 = leaf 1b, p008 = leaf 2a, ...).
# 'p011-1' = the page up to its 1st blank-line paragraph break; 'p011+1' = from it.
PARTS = {
    1: ("Jacob Emden's introduction and the 1867 publisher's note",
        "Jacob Emden's preface to his 1757 edition (Elleh Divrei Ya'avetz) and the Odessa publisher's colophon (leaf 1b)",
        ["p007"]),
    2: ("David Meldola's preface and the outbreak of 1665–1666",
        "How Meldola abridged Sasportas's manuscript in 1737, the first reports from Gaza and Smyrna in Kislev 5426 [1665], and Sasportas's early warnings (leaves 2a–3b)",
        ["p008", "p009", "p010", "p011-1"]),
    3: ("First dispatches, Nathan of Gaza, and the Hamburg controversy",
        "Nathan's letters from Gaza, miracle reports, Sasportas's warnings to Amsterdam and Jerusalem, Isaac Nahar's letter, and the royal blessing instituted in Hamburg (leaves 3b–5b)",
        ["p011+1", "p012", "p013", "p014", "p015-4"]),
    4: ("Letters from the Land of Israel and Sasportas's treatise to Joseph Halevi (part 1)",
        "Reports from Shalom ben Joseph and Meir Rofe, Nathan of Gaza's letter to Amsterdam, and Sasportas's halakhic critique of unverified prophecy (leaves 5b–8b)",
        ["p015+4", "p016", "p017", "p018", "p019", "p020", "p021-2"]),
    5: ("Sasportas's treatise to Joseph Halevi (part 2)",
        "Spontaneous prophecy among women and children, the abolition of fasts, North African news, and refuting Nathan of Gaza's gematriot and Joshua Nantua (leaves 8b–10b)",
        ["p021+2", "p022", "p023", "p024", "p025-1"]),
    6: ("Letter to Rabbi Samuel Aboab in Venice",
        "Sasportas's epistle of 3 Adar II 5426 [10 March 1666] to Samuel Aboab analyzing the Sabbatean claims and rabbinic rules of prophecy (leaves 10b–12a)",
        ["p025+1", "p026", "p027", "p028-1"]),
    7: ("Rabbi Samuel Aboab's reply and Rabbi Joshua Nantua's letter from Alexandria",
        "Aboab's response from Devar Shmuel urging quiet caution, followed by Joshua Nantua's letter from Alexandria to Livorno defending Shabbetai Tzvi (leaves 12a–13a)",
        ["p028+1", "p029", "p030-3"]),
}

ABOUT = """Rabbi Jacob Sasportas (c. 1610–1698), born in Oran and serving as rabbi in Hamburg, London, Amsterdam,
and Livorno, kept a contemporary dossier of the Sabbatean crisis as it swept the Jewish world in 1665–1668. His
<i>Tzitzat Novel Tzvi</i> preserves incoming letters and reports from Gaza, Smyrna, Constantinople, Amsterdam, Hamburg,
and Italy alongside his own replies opposing Shabbetai Tzvi and Nathan of Gaza. In 1737 David Meldola abridged the
manuscript in Amsterdam as <i>Kitzur Tzitzat Novel Tzvi</i>; Jacob Emden republished it with his own introduction and
notes (Altona 1757), and M. A. Belinson reprinted that abridgement at Odessa in 1867. No complete English translation
is known."""

INDEX_BODY = """<h2>The Hebrew text</h2>
<ul>
<li><b>Base text:</b> <i>Kitzur Tzitzat Novel Tzvi</i>, Odessa: M. A. Belinson, 1867 (5627), based on Jacob Emden's
1757 edition of David Meldola's 1737 abridgement (public domain). Scan:
<a href="https://catalog.hathitrust.org/Record/011562861">HathiTrust hvd.hwmqgn</a> (Harvard University Library,
Widener Heb 13938.991.10). The body text is set in Rashi script.</li>
<li><b>OCR:</b> Kraken with the PP-OCRv6 medium model, checked line by line against enlarged strips of the Odessa 1867
scan. Printed spelling, abbreviations, and punctuation are preserved; catchwords and running heads are omitted.</li>
<li><b>Not used as a source:</b> Isaiah Tishby's complete edition from the manuscript (Jerusalem: Bialik Institute, 1954)
is in copyright and is not reproduced or translated here.</li>
</ul>

<h2>Method</h2>
<ul>
<li><b>Rows.</b> One row corresponds to one printed heading or paragraph. Leaf labels (<code>p. 1b</code>, <code>p. 2a</code>,
etc.) mark where each scan page begins and open the scan panel.</li>
<li><b>English.</b> Close to the Hebrew and plain. Biblical and rabbinic references are given in
<span class="ref">[gray brackets]</span> and verified against the Sefaria corpus; Jewish-era dates include the
common-era equivalent in brackets.</li>
<li><b>Uncertain renderings and readings</b> (including words obscured by library stamps or print defects) carry the mark
⚠ and a note at the end of the page.</li>
<li><b>Translator.</b> Translated with AI assistance, directed and reviewed by Ezra Brand.</li>
</ul>

<h2>Studies and translations</h2>
<ul>
<li>Yaacob Dweck, <i>Dissident Rabbi: The Life of Jacob Sasportas</i> (Princeton University Press, 2019): includes
extensive translated excerpts in English (in copyright; not used here).</li>
</ul>"""

WORK = {
    "schema": 1,
    "slug": "tzitzat-novel-tzvi",
    "order": 29,
    "kind": "translation",
    "title": "Jacob Sasportas, *Kitzur Tzitzat Novel Tzvi*",
    "short_title": "*Kitzur Tzitzat Novel Tzvi*",
    "title_he": TITLE_HE,
    "author": "Jacob Sasportas (c. 1610–1698)",
    "source_lang": "Hebrew",
    "status_label": "In progress · Parts 1–7 (prefaces, outbreak of 1665–66, prophet-testing treatise, and Aboab correspondence)",
    "start": "part-01.html",
    "start_label": "Jacob Emden's introduction",
    "summary": "The letters and reports kept by Rabbi Jacob Sasportas against the Sabbatean movement in 1665–1668 (the 1737 abridgement, Odessa 1867), with an English translation.",
    "base_edition": {
        "label": "Odessa: M. A. Belinson, 1867; HathiTrust hvd.hwmqgn (Harvard copy)",
        "scan_url": "https://babel.hathitrust.org/cgi/pt?id=hvd.hwmqgn",
        "scan_rights": {"name": "public domain"},
    },
    "method": "Paragraph-aligned Hebrew and English; Hebrew from Kraken OCR checked line by line against the Odessa 1867 scan.",
    "cite": "Jacob Sasportas, *Kitzur Tzitzat Novel Tzvi*, Hebrew text (Odessa 1867) with English translation, ed. Ezra Brand. Open Seforim",
    "url": "https://openseforim.org/tzitzat-novel-tzvi/",
    "repo": "https://github.com/openseforim/tzitzat-novel-tzvi",
    "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"},
}
