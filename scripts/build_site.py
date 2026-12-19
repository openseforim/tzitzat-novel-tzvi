"""Build the Kitzur Tzitzat Novel Tzvi reader: docs/part-NN.html, docs/index.html, docs/background.html, docs/work.json.

  py -3.13 -I scripts/build_site.py

Hebrew: checked pages data/he/pNNN.txt, line for line as printed, with marks:
  '@ 1b'     the printed leaf or page label (first line)
  '# text'   a heading, one unit each ('#+ text' joins multi-line headings)
  blank line a paragraph break (paragraphs run on across pages)
  '---'      footnote rule (if present): lines after it are page footnotes, each starting 'N)'
English: data/en/part-NN.en.txt, one block per Hebrew unit, blank lines between; optional data/en/part-NN.fn.en.txt;
⚠n uncertain, explained in data/en/part-NN.notes.json."""
import html
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402
from oskit import cite, oslib  # noqa: E402

DOCS = ROOT / "docs"
e = html.escape
TOK = re.compile(r"\{page:(p\d{3})\}")

PARTS = C.PARTS
CALLS = {}
PRINTED = {}

HEAD = oslib.HEAD
read_blocks, split_spec, italics = oslib.read_blocks, oslib.split_spec, oslib.italics
seg_hash, seg_split = oslib.seg_hash, oslib.seg_split


def seg_rows(num):
    return oslib.seg_rows(ROOT, num)


def page_label(stem):
    return oslib.page_label(stem, PRINTED)


def fmt_he(text, stem_for_calls):
    return oslib.fmt_he(text, TOK, page_label, C.scan_url, C.SCAN_NAME)


def toc_html():
    link = ('<p class="about-link"><a href="letters.html">Letters &amp; correspondents index →</a></p>\n'
            if (ROOT / "data" / "index" / "letters.json").exists() else "")
    return link + oslib.toc_parts(PARTS, C.REST)


def letters_page():
    if not (ROOT / "data" / "index" / "letters.json").exists():
        return
    import letters_index as li
    li.build(ROOT, DOCS, C)


def index_page(counts):
    oslib.index_page(ROOT, DOCS, C, toc_html())


def background_page():
    oslib.background_page(ROOT, DOCS, C)


def work_json():
    oslib.work_json(DOCS, C.WORK)


def vision_note(num, row):
    if (num, row) not in ((8, 2), (19, 7)):
        return ""
    other = ('<a href="part-19.html#u7">the reply to Nantua (Part 19, §7)</a>' if num == 8
             else '<a href="part-08.html#u2">the fuller Vision (Part 8, §§2–4)</a>')
    return f"""<details id="vision" class="notes">
<summary>Compare the two tellings of the Vision of Abraham</summary>
<p>Compare {other}. The reply quotes in fragments, repeatedly marking omissions with
<bdi lang="he">כו׳</bdi> (“etc.”). It skips the birth announcement and most of the vision of the mountain.
Its most pointed reversals come after the quotation.</p>
<p><b>One year or forty?</b> <a href="part-08.html#u2">Part 8, §2</a> gives Abraham forty years in seclusion
(<bdi lang="he">מ׳ שנה</bdi>). <a href="part-19.html#u7">Part 19, §7</a> gives him one
(<bdi lang="he">שנה א׳</bdi>). An earlier quotation already has one year
(<a href="part-05.html#u3">Part 5, §3</a>), so the shorter period need not be a joke at Abraham’s expense.
That quotation also gives a cubit and a half where Parts 8 and 19 give a cubit and a span.</p>
<p><b>Power or sect?</b> In <a href="part-08.html#u3">Part 8, §3</a> the creatures “come forth”
(<bdi lang="he">ויצאו</bdi>). The second name in Leviticus 11:30, <bdi lang="he">הכח</bdi>, can also be
read as “the power.” The vision has just promised to show the man’s power and soon repeats
<bdi lang="he">כח האיש הזה</bdi>. In the reply the pair “come” (<bdi lang="he">ויבאו</bdi>), and
“the sect” may take the place of “the power.” See <a href="part-19.html#n16">Part 19, note 16</a>.
The change from <bdi lang="he">קרנוס</bdi> to <bdi lang="he">קורנס</bdi> leaves the hammer in his hand in both tellings.</p>
<p><b>Whose children?</b> Part 8 calls the leaders and sages “children of Lilith” (§3).
In a separate passage about Isaac, the “children of harlotry” who join him to trip him up are
children of <em>Naamah</em> (<a href="part-08.html#u4">§4</a>). The reply combines the two phrases,
drops the attempt to lead him astray and makes association itself incriminating.
“From the side of Lilith” becomes “from his own side” (<bdi lang="he">מסטרא דלילית … מסיטרא דיליה</bdi>).
Compare the explicit reversal in <a href="part-10.html#u10">Part 10, §10</a> and the discussion of
Lilith in <a href="part-19.html#u6">Part 19, §6</a>.</p>
<p><b>Fulfillment by reversal.</b> The prediction that he would give himself to sanctify the Name
becomes a charge that he gave himself to profane it. Then the writer says the prophet accidentally
hit the truth. Throwing a stone at the idol Markulis is itself its customary worship
(<a href="https://www.sefaria.org/Sanhedrin.64a">Sanhedrin 64a</a>).
The verb <bdi lang="he">החטיא</bdi> (“miss”) works equally well with the stone’s target and with the truth.</p>
<p><b>Attribution.</b> Compare <a href="part-08.html#u5">the accusation and denial in Part 8</a>
with <a href="part-19.html#fn-1">Emden’s marginal gloss in Part 19</a>. The story that Abraham Yakhini
erased a passage and substituted this one belongs to the gloss. For a manuscript catalogued with
Nathan’s commentary, see <a href="https://www.nli.org.il/he/discover/manuscripts/hebrew-manuscripts/itempage?docId=PNX_MANUSCRIPTS990000597300205171&amp;scope=PNX_MANUSCRIPTS&amp;vid=MANUSCRIPTS">NYPL Ms. Heb. 185, fol. 86a onward</a>.
Its catalogue incipit spells out “forty years.”</p>
</details>"""


def parse_pages(stems):
    """Units (('h'|'p', text)) and footnotes ((page stem, seq_str, text)) of a run of checked pages."""
    units, notes, para = [], [], []
    call = re.compile(r"(?:^|(?<=[א-ת\u0591-\u05C7׳״'\"“”„),.:;?!\]]))\s?(\d{1,2})\)")
    seq = 0
    pending = {}
    cur = None
    CALLS.clear()
    for spec in stems:
        stem, mode, kth = split_spec(spec)
        local = {}
        raw_lines = (ROOT / "data" / "he" / f"{stem}.txt").read_text(encoding="utf-8").splitlines()
        if raw_lines and raw_lines[0].startswith("@"):
            PRINTED[stem] = raw_lines[0][1:].strip()
            raw_lines = raw_lines[1:]
        body, fn = raw_lines, []
        if "---" in [l.strip() for l in raw_lines]:
            k = [l.strip() for l in raw_lines].index("---")
            body, fn = raw_lines[:k], raw_lines[k + 1:]
        if mode:
            breaks = [i for i, l in enumerate(body) if not l.strip() and any(x.strip() for x in body[:i])]
            cut = breaks[kth - 1] if kth else 0
            body = body[:cut] if mode == "-" else body[cut:]
            if mode == "+":
                cur = None
        first = True
        for l in body:
            s = l.strip()

            def _num(m):
                nonlocal seq
                orig = m.group(1)
                if orig in local:
                    return f"⟦{local[orig]}⟧"
                seq += 1
                local[orig] = seq
                pending[orig] = seq
                CALLS[(stem, orig)] = seq
                return f"⟦{seq}⟧"

            s = call.sub(_num, s)
            lead = re.match(r"⟦\d+⟧\s*", s)
            if lead and para:
                para[-1] += lead.group(0).strip()
                s = s[lead.end():]
            if first and s:
                s = f"{{page:{stem}}} " + s
                first = False
            if not s:
                if para:
                    units.append(("p", " ".join(para)))
                    para = []
            elif s.startswith("#+") and units and units[-1][0] == "h" and not para:
                units[-1] = ("h", units[-1][1] + " " + s[2:].strip())
            elif s.lstrip("{}page:0123456789 ").startswith("#"):
                if para:
                    units.append(("p", " ".join(para)))
                    para = []
                tok = re.match(r"(\{page:[^}]+\}\s*)?#\s*(.*)", s)
                units.append(("h", (tok.group(1) or "") + tok.group(2)))
            else:
                para.append(s)

        for l in fn:
            s = l.strip()
            m = re.match(r"^(\d{1,2})[\)\]]\s*(.*)", s)
            if m:
                orig = m.group(1)
                if orig in local:
                    nseq = local[orig]
                    pending.pop(orig, None)
                    cur = [stem, str(nseq), m.group(2)]
                    notes.append(cur)
                elif orig in pending:
                    nseq = pending.pop(orig)
                    cur = [stem, str(nseq), m.group(2)]
                    notes.append(cur)
                else:
                    if mode:
                        cur = None
                        continue
                    sys.exit(f"{stem}: footnote {orig} has no call in the text")
            elif cur and s:
                cur[2] += " " + s
    if para:
        units.append(("p", " ".join(para)))
    return units, notes


def fmt_en(text, before=""):
    """English: italics, citations as Sefaria links, [translator's references], footnote calls, ⚠ marks."""
    text = cite.link_outside_osv(italics(e(text, quote=False)), before)
    text = re.sub(r"\[([^\]]+)\]", r'<span class="ref">[\1]</span>', text)
    text = re.sub(r"\{(\d{1,3})\}", r'<sup class="fn" id="fnref-\1"><a href="#fn-\1">\1</a></sup>', text)
    return re.sub(r"\s*⚠(\d+)", r' <a class="warn" href="#n\1" id="r\1" title="uncertain rendering">⚠\1</a>', text)


def part_page(num):
    title, subtitle, stems = PARTS[num]
    units, notes = parse_pages(stems)
    en = read_blocks(ROOT / "data" / "en" / f"part-{num:02d}.en.txt")
    fn_path = ROOT / "data" / "en" / f"part-{num:02d}.fn.en.txt"
    fn_en = read_blocks(fn_path) if fn_path.exists() else []
    warn = json.loads((ROOT / "data" / "en" / f"part-{num:02d}.notes.json").read_text(encoding="utf-8"))
    if len(units) != len(en) or len(notes) != len(fn_en):
        sys.exit(f"part {num}: Hebrew {len(units)} units / {len(notes)} footnotes, English {len(en)} / {len(fn_en)}")
    for stem in dict.fromkeys(split_spec(s)[0] for s in stems):
        if not (DOCS / "scans" / f"{stem}.jpg").exists():
            sys.exit(f"part {num}: no page image docs/scans/{stem}.jpg; run scripts/make_scans.py")
    rows, cur = [], None
    segs = seg_rows(num)
    for i, ((kind, h), x) in enumerate(zip(units, en), 1):
        cls = "row head" if kind == "h" else "row"
        starts = [m.group(1) for m in TOK.finditer(h)]
        pg = ([cur] if cur and not h.startswith("{page:") else []) + starts
        cur = starts[-1] if starts else cur
        nums = [page_label(p) for p in pg]
        lab = f"row {i}, " + (f"p. {nums[0]}" if len(nums) == 1 else f"pp. {nums[0]}–{nums[-1]}")
        sg = segs.get(f"u{i}")
        if sg and (sg["he"] != seg_hash(h) or sg["en"] != seg_hash(x)):
            print(f"part {num}: row u{i} changed since it was aligned; shown as one paragraph")
            sg = None
        if sg:
            hp, ep = seg_split(h, sg["he_cuts"]), seg_split(x, sg["en_cuts"])
            he_html = " ".join(f'<span class="s" data-s="{k}">{fmt_he(s, None)}</span>' for k, s in enumerate(hp, 1))
            en_html = " ".join(f'<span class="s" data-s="{k}">{fmt_en(s, " ".join(ep[:k - 1]))}</span>'
                               for k, s in enumerate(ep, 1))
            cls += " segd"
        else:
            he_html, en_html = fmt_he(h, None), fmt_en(x)
        rows.append(f'<div class="{cls}" id="u{i}" data-label="{lab}"><a class="ln" href="#u{i}">{i}</a>'
                    f'<p class="en">{en_html}</p><p class="he" lang="he" dir="rtl">{he_html}</p></div>')
        if note := vision_note(num, i):
            rows.append(note)
    fnrows = []
    for (stem, n, h), x in zip(notes, fn_en):
        x = re.sub(r"^\d+\)\s*", "", x)
        fnrows.append(
            f'<div class="row fnrow" id="fn-{n}" data-label="note {n} (p. {page_label(stem)})">'
            f'<a class="ln back" href="#fnref-{n}" title="Back to the text">{n}<span aria-hidden="true"> ↩</span></a>'
            f'<p class="en">{fmt_en(x)} <a class="fnback" href="#fnref-{n}">↩ back to the text</a></p>'
            f'<p class="he" lang="he" dir="rtl">{e(h, quote=False)} <span class="fnpage">(p. {page_label(stem)})</span></p></div>'
        )
    marks = set(re.findall(r"⚠(\d+)", " ".join(en + fn_en)))
    if marks - set(warn):
        sys.exit(f"part {num}: notes missing for ⚠{sorted(marks - set(warn))}")
    warn_rows = "\n".join(
        f'<li id="n{k}"><a href="#r{k}">⚠{k}</a> <span lang="he" dir="rtl" class="he-inline">{e(v["he"])}</span>'
        f' — {cite.link(italics(e(v["note"], quote=False)))}</li>'
        for k, v in warn.items()
    )
    pages = ", ".join(page_label(s) for s in dict.fromkeys(split_spec(x)[0] for x in stems))
    page = HEAD.format(title=f"{e(title)} — {C.SHORT}") + f"""<header class="chapter">
<nav class="crumb" aria-label="Parts"><span><a href="index.html">All parts</a> · Part {num}</span></nav>
<p class="title-he" lang="he" dir="rtl">{C.TITLE_HE}</p>
<h1>{e(title)}</h1>
<p class="sub">{e(subtitle)}</p>
<details class="about"><summary>About this text</summary>
<p class="meta">Leaves/pages {pages} ({C.EDITION}). One row is one printed heading or paragraph. Boxes marked "p. N"
in the Hebrew show where a scan page begins; they link to {C.SCAN_NAME}, and the <b>Scan</b> button at the top shows
the page beside the text. Jacob Emden's 1757 marginal notes appear as numbered notes below the text. References in
<span class="ref">[gray brackets]</span> are the translator's.
<a class="warn" href="#notes">⚠</a> marks an uncertain rendering or reading. The Hebrew (printed in Rashi script) was
checked against the scan line by line; spelling and abbreviations are as printed.</p>
</details>
</header>
<main class="prose">
{chr(10).join(rows)}
{(chr(10) + '<h2 class="fnhead">' + C.NOTES_HEAD + '</h2>' + chr(10) + chr(10).join(fnrows)) if fnrows else ""}
</main>
<footer id="notes">
{('<h2>Uncertain renderings</h2>' + chr(10) + '<ul class="notes">' + chr(10) + warn_rows + chr(10) + '</ul>') if warn_rows else ''}
<nav class="crumb foot" aria-label="Parts"><span><a href="index.html">All parts</a></span></nav>
</footer>
</body>
</html>
"""
    (DOCS / f"part-{num:02d}.html").write_text(page, encoding="utf-8")
    print(f"wrote docs/part-{num:02d}.html: {len(units)} units, {len(notes)} footnotes")
    return len(units)


def main():
    DOCS.mkdir(exist_ok=True)
    counts = {k: part_page(k) for k in sorted(PARTS)}
    index_page(counts)
    background_page()
    letters_page()
    work_json()


if __name__ == "__main__":
    main()
    oslib.postbuild(C.WORK["slug"], DOCS)
