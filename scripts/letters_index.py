"""Chronological Letters & Correspondents index for Kitzur Tzitzat Novel Tzvi (docs/letters.html)."""
import json
import sys
from html import escape as e
from pathlib import Path

from oskit import oslib

STYLE = """<style>
.letters-wrap { max-width: 1080px; margin: 0 auto 3rem; padding: 0 1rem; }
.letters-table { width: 100%; border-collapse: collapse; font: .93rem/1.5 system-ui, -apple-system, sans-serif; margin: 1rem 0 2rem; }
.letters-table th, .letters-table td { text-align: left; vertical-align: top; padding: .55rem .65rem; border-bottom: 1px solid var(--rule); }
.letters-table th { font-weight: 600; border-bottom: 2px solid var(--rule); white-space: nowrap; }
.letters-table tr:target { background: var(--hl); }
.date-he { display: block; color: var(--muted); font-size: .84rem; direction: rtl; text-align: left; }
.route { color: var(--muted); font-size: .86rem; }
.kind { display: inline-block; font-size: .78rem; color: var(--muted); border: 1px solid var(--rule); border-radius: 3px; padding: 0 .35rem; margin-left: .25rem; }
ul.corr { list-style: none; padding: 0; margin: .5rem 0 2rem; }
ul.corr li { padding: .4rem 0; border-bottom: 1px solid var(--rule); }
@media (max-width: 720px) {
  .letters-table thead { display: none; }
  .letters-table tr { display: block; padding: .6rem 0; border-bottom: 1px solid var(--rule); }
  .letters-table td { display: block; border: 0; padding: .15rem 0; }
}
</style>"""


def build(root: Path, docs: Path, C):
    src = root / "data" / "index" / "letters.json"
    if not src.exists():
        return
    entries = sorted(json.loads(src.read_text(encoding="utf-8")), key=lambda x: x["sort_key"])
    from editorial import RANGES
    rows = []
    by_sender = {}
    for x in entries:
        by_sender.setdefault(x["sender"], []).append(x)
        date_cell = f'<strong>{e(x["date_ce"])}</strong>'
        if x.get("date_he"):
            date_cell += f'<span class="date-he" lang="he" dir="rtl">{e(x["date_he"])}</span>'
        who = f'<b>{e(x["sender"])}</b> → {e(x["recipient"])}'
        if x.get("kind"):
            who += f' <span class="kind">{e(x["kind"])}</span>'
        route = f'<span class="route">{e(x["origin"])} → {e(x["destination"])}</span>'
        part_lbl = f'Part {x["part"]}'
        code = x["id"]
        text_link = f'<a href="{e(x["row"])}">{part_lbl}</a>'
        if code in RANGES:
            p, a, q, b = RANGES[code]
            text_link = f'<a href="part-{p:02}.html#u{a}">{p} §{a}</a>'
            if (p, a) != (q, b):
                text_link += f' – <a href="part-{q:02}.html#u{b}">{q} §{b}</a>'
        rows.append(
            f'<tr id="{e(x["id"])}">'
            f'<td><small>{code}</small><br>{date_cell}</td>'
            f'<td>{who}<br>{route}</td>'
            f'<td>{e(x["summary"])}</td>'
            f'<td>{text_link}</td>'
            f'</tr>'
        )
    corr_items = []
    for sender, items in sorted(by_sender.items()):
        links = ", ".join(f'<a href="#{e(it["id"])}">{e(it["date_ce"])} (Part {it["part"]})</a>' for it in items)
        corr_items.append(f'<li><b>{e(sender)}</b> ({len(items)}): {links}</li>')

    page = oslib.HEAD.format(title=f"Letters & correspondents — {C.SHORT}") + f"""<header class="chapter">
<nav class="crumb" aria-label="Parts"><span><a href="index.html">All parts</a> · Letters &amp; correspondents · <a href="names.html">People</a> · <a href="wordplay.html">Wordplay</a></span></nav>
<p class="title-he" lang="he" dir="rtl">{C.TITLE_HE}</p>
<h1>Letters &amp; correspondents</h1>
<p class="sub">Chronological index of letters, dispatches, and replies across Parts 1–{max(C.PARTS)} (1665–1670)</p>
<details class="about"><summary>About this index</summary>
<p class="meta">{len(entries)} dated and embedded documents indexed across Parts 1–{max(C.PARTS)}. Dates follow the
Jewish calendar. Paragraph ranges link to the first and last paragraphs of selected complete documents. Other links lead to a report, introduction or passage containing the document.</p>
</details>
{STYLE}
</header>
<article class="letters-wrap">
<h2>Chronological dossier</h2>
<table class="letters-table">
<thead><tr><th>Date</th><th>Correspondents &amp; route</th><th>Summary</th><th>Text</th></tr></thead>
<tbody>
{chr(10).join(rows)}
</tbody>
</table>
<h2>By sender</h2>
<ul class="corr">
{chr(10).join(corr_items)}
</ul>
</article>
<footer><nav class="crumb foot" aria-label="Parts"><span><a href="index.html">All parts</a></span></nav></footer>
</body>
</html>
"""
    (docs / "letters.html").write_text(page, encoding="utf-8")
    print(f"wrote docs/letters.html: {len(entries)} documents")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ROOT = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(ROOT / "scripts"))
    import config as C
    build(ROOT, ROOT / "docs", C)
