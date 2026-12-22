"""Settings of the Kitzur Tzitzat Novel Tzvi reader, used by build_site.py and make_scans.py."""

SHORT = "Sasportas, Kitzur Tzitzat Novel Tzvi"
TITLE_HE = "קצור ציצת נובל צבי"
TITLE_HTML = "Jacob Sasportas, <i>Kitzur Tzitzat Novel Tzvi</i>"
SUBTITLE = "The Withered Flower of the Gazelle (abridged, 1665–1668): letters and reports against Shabbetai Tzvi, with an English translation"
EDITION = "Odessa 1867"
SCAN_NAME = "the HathiTrust scan (Harvard copy)"
NOTES_HEAD = "Jacob Emden's notes (Altona 1757)"
REST = ""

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
    8: ("The Vision of Abraham and the Venice–Constantinople correspondence",
        "The pseudepigraphic Vision of Abraham attributed to Abraham Yakhini, Venice's inquiry to Constantinople, and the coded mercantile reply of six Constantinople rabbis (leaves 13a–14a)",
        ["p030+3", "p031", "p032-4"]),
    9: ("Letters to Venice and Prague, Rabbi Simeon's reply, and Solomon Ḥai Saraval's report",
        "Sasportas's epistle to Venice questioning the Constantinople letter, his warnings to Vienna and Prague, Rabbi Simeon of Prague's reply, and Solomon Ḥai Saraval's Venice dispatch (leaves 14a–16a)",
        ["p032+4", "p033", "p034", "p035", "p036-1"]),
    10: ("Epistle to the rabbis of Smyrna (Aaron Lapapa and Solomon Algazi)",
        "Sasportas's two-edition epistle to Smyrna refuting unfulfilled messianic signs, the Constantinople riddle letter, the abolition of Tisha B'Av, Nantua's claims, and the Vision of Abraham (leaves 16a–18b)",
        ["p036+1", "p037", "p038", "p039", "p040", "p041-1"]),
    11: ("Correspondence with Rabbi Raphael Supino of Livorno",
        "Sasportas's ironic probing letter to Raphael Supino (3 Adar II 5426) and Supino's Sabbatean reply from Livorno reporting prophesies and urging delay until 5430 (leaves 18b–20b)",
        ["p041+1", "p042", "p043", "p044", "p045-1"]),
    12: ("Imprisonment at Gallipoli, the Polish scholars' visit, and Sasportas's dream",
        "Shabbetai Tzvi's arrest in Constantinople, transfer to Gallipoli, the visit of the Taz's son and R. Leib, his letter to the Taz with a serpent flourish, and Sasportas's dream-question (leaves 20b–21b)",
        ["p045+1", "p046", "p047-3"]),
    13: ("Sasportas questions Raphael Supino about the evidence",
        "The intercepted reply, the testimony of the Egyptian sages, and Maimonides’ tests for the Messiah (leaves 21b–23a)",
        ["p047+3", "p048", "p049", "p050-1"]),
    14: ("Sasportas on the arrest and the signs of redemption",
        "The reply to Raphael Supino continues with the fast of Tevet, the voyage to Constantinople, public penance, prophecy and the star Saturn (leaves 23a–25b)",
        ["p050+1", "p051", "p052", "p053", "p054", "p055-2"]),
    15: ("Sasportas concludes his reply to Supino",
        "The lion on the arm, the women prophets, the sages of Smyrna and the danger of losing faith in redemption (leaves 25b–27b)",
        ["p055+2", "p056", "p057", "p058", "p059-2"]),
    16: ("An inquiry from Constantinople and a petition from Amsterdam",
        "The rabbis ask Abraham Amigo to investigate Nathan. The Keter Torah academy asks Shabbetai Tzvi whether to set out (leaves 27b–29a)",
        ["p059+2", "p060", "p061", "p062-3"]),
    17: ("The Ninth of Av proclaimed a festival",
        "The decree sent to Sofia, the quarrel over the fast and Shalom ben Joseph’s report from Jerusalem (leaves 29a–31a)",
        ["p062+3", "p063", "p064", "p065", "p066-2"]),
    18: ("Joseph Halevi reports the conversion of Shabbetai Tzvi",
        "Halevi’s letter from Livorno on his sermons, the rumored ban, the Polish visitor to Gallipoli and the Sultan’s court at Adrianople (leaves 31a–32b)",
        ["p066+2", "p067", "p068", "p069-1"]),
    19: ("Sasportas replies to Joshua Nantua",
        "The Polish visitor, the believers’ explanations for the conversion and a reply signed by Isaac son of Raphael Minano (leaves 32b–34a)",
        ["p069+1", "p070", "p071", "p072-4"]),
    20: ("Joseph Halevi replies to Nantua",
        "The fast turned into a feast, the donkey on the ladder and the prophets of Gaza (scans 72–74)",
        ["p072+4", "p073", "p074"]),
    21: ("The crown of fire and the cost of belief",
        "Halevi questions two prophets, tests the prediction of a royal marriage and reckons the losses (scans 75–77)",
        ["p075", "p076", "p077-1"]),
    22: ("Whose martyrs will be avenged?",
        "Halevi on the Maghreb, the resurrection, stories by the fire and Shabbetai’s new name (scans 77–78)",
        ["p077+1", "p078-2"]),
    23: ("The Egyptian rabbis ask Amsterdam to enforce the ban",
        "Four men named, their writings sought out and five signatures from Egypt (scans 78–79)",
        ["p078+2", "p079-2"]),
    24: ("Who ordered the fast?",
        "Nathan’s flight, a withheld decree and Shabbetai’s account of the altered book at Adrianople (scans 79–81)",
        ["p079+2", "p080", "p081-1"]),
    25: ("We all went astray",
        "Smyrna retracts its support, encloses the Constantinople letter and orders Tire to fast (scans 81–82)",
        ["p081+1", "p082-3"]),
    26: ("The fast in North Africa and the blessing in Amsterdam",
        "Who kept the Ninth of Av? A dispute over the weekly priestly blessing and two cantors who changed the tense of redemption (scans 82–84)",
        ["p082+3", "p083", "p084-2"]),
    27: ("Five explanations for the conversion",
        "Joseph Halevi reports from Livorno on the rival accounts and how his colleagues obtained his signature (scans 84–85)",
        ["p084+2", "p085-2"]),
    28: ("The ship from Smyrna reaches Livorno",
        "Joseph Halevi defends the priestly blessing and confronts Isaac Nahar with news of the conversion (scans 85–87)",
        ["p085+2", "p086", "p087-1"]),
    29: ("Seven clean days for a drop of ink",
        "Sasportas replies to Joseph Halevi on illness, belief and the framing of the question about the priestly blessing (scans 87–89)",
        ["p087+1", "p088", "p089-4"]),
    30: ("Nathan of Gaza and the river of Rome",
        "From Salonika to Corfu and Venice, a copied letter and Nathan’s Aramaic account of his mission to Rome (scans 89–91)",
        ["p089+4", "p090", "p091-2"]),
    31: ("The judges of Constantinople write to Venice",
        "The ban on spreading Nathan’s claims, a Venetian court’s certification and two brothers divided over the Messiah (scans 91–92)",
        ["p091+2", "p092-6"]),
    32: ("The prophet who saw Elijah",
        "Shabbetai Raphael, a young disciple of Nathan, is tested in Frankfurt and Amsterdam and calls on Sasportas in Hamburg (scans 92–93)",
        ["p092+6", "p093-1"]),
    33: ("Sasportas writes to the communities of the Maghreb",
        "The epistle against the abolition of the Ninth of Av opens with a lament and examines Nathan’s first letter (scans 93–95)",
        ["p093+1", "p094", "p095-3"]),
    34: ("Good within and bad without",
        "Sasportas answers the claim that the Messiah had to convert, and the testimony of a disciple in Livorno (scans 95–97)",
        ["p095+3", "p096", "p097-1"]),
    35: ("The physician of Tripoli",
        "Sasportas takes apart Cardozo’s argument that all Israel must first be forced converts (scans 97–99)",
        ["p097+1", "p098", "p099-1"]),
    36: ("Can the Ninth of Av be abolished?",
        "Shabbetai Tzvi’s deeds from Smyrna to Adrianople, and what the Talmud allowed Rabbi Judah the Prince (scans 99–100)",
        ["p099+1", "p100-2"]),
    37: ("If the flame has caught the cedars",
        "Sasportas calls on Marrakesh, Fez, Tetuan, Salé and their neighbors, community by community (scans 100–102)",
        ["p100+2", "p101", "p102-1"]),
    38: ("The end of the epistle to the Maghreb",
        "Nathan the wanderer, Shabbetai Raphael’s cures and lawsuit, and a warning not to force the end (scans 102–103)",
        ["p102+1", "p103-3"]),
    39: ("Four camps in Salé",
        "Aaron ha-Sab‘uni reports from Morocco, letters vanish on the way to Amsterdam, and Meldola closes his abridgement (scans 103–106)",
        ["p103+3", "p104", "p105", "p106-2"]),
    40: ("Jacob Emden on the book Ḥemdat Yamim",
        "Two passages from Emden’s prayer book, the story of the teacher from Lithuania, and the publisher’s last word (scans 106–107)",
        ["p106+2", "p107"]),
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
    "status_label": f"Complete · the whole Odessa 1867 print, {max(PARTS)} parts",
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
    "doi": "10.5281/zenodo.25419212",
    "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"},
}
