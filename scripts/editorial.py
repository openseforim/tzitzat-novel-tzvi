"""Editorial features specific to the Odessa reader. Keep annotations out of aligned text."""
import json
from html import escape
from pathlib import Path
from oskit import oslib

INDEX = Path(__file__).resolve().parents[1] / "data" / "index"
# Brackets select the exact letters to emphasize within a unique phrase.
MARKS = {
    (38, 4): 'בני אדם [כז"ב] בני איש',
    (31, 5): "שנת ונקדשתי [בתוך] בני ישראל",
    (29, 9): "שנת בכה [תבכה]",
    (2, 2): "בשנת [שלומים] לריב",
    (2, 7): 'לשנת [תזכ"ה] ליצירה',
    (3, 10): "הנני [מושיע] שנה",
    (5, 3): "בכה [תבכה]",
    (6, 5): "בשנת [שלומים]",
    (7, 8): "ישראל [נושע] בה",
    (8, 6): "משנת [והיתה] לה",
    (9, 4): "עם [נושע]",
    (9, 7): "עם [נושע]",
    (10, 10): "בשנת י[שלומים]",
    (11, 1): "צדיק [מושיע]",
    (13, 3): "[כי ברן יחד]",
    (14, 7): "[השים משטרו בארץ]",
    (15, 5): "[אשר שם ערבה ביתו]",
    (15, 8): "[התתן לסוס] הנראה בחלום או בהקיץ . [גבורות]",
    (16, 7): 'שנת [שלו"מים]',
    (16, 3): "ובשנת [והיתה]",
    (19, 8): "בכה [תבכה]",
    (22, 3): '[תור"קו] כמנין [שבת"י]',
    (25, 5): "בשנת [המשביע] בטוב",
    (25, 6): 'ובשנת [ושמו"עה] טובה',
    (23, 3): "שנת [תזכה] בשפטך",
    (12, 8): "שנת [ת כה] בשפטיך",
    (18, 5): "בשנת [תזכה] ליצירה",
}
ACROSTICS = {
    "צדיק באמונתו יחיה": [(5, 3), (7, 6), (8, 3), (10, 10), (21, 1)],
    "שלמים ברוב תפארה ישר צדיק באמונה ישרה": [(8, 8), (10, 7)],
}


def emphasize(key, text, notes):
    patterns = [MARKS[key]] if key in MARKS else []
    if key == (14, 2):
        patterns.extend(["[ויסך בדלתים ים]", "[המימיך צוית בקר]"])
    if key == (14, 3):
        patterns.extend(["[וימנע מרשעים אורם וזרוע רמה תשבר]", "[הבאת עד נבכי ים]",
                         "[אם בחקר תהום]", "[התהלכת] להעביר"])
    for words, locations in ACROSTICS.items():
        if key in locations:
            patterns.append(" ".join(f"[{w[0]}]{w[1:]}" for w in words.split()))
    if patterns and not any(note["row"] == key[1] for note in notes.values()):
        raise ValueError(f"Add a lettered note explaining the print at {key}")
    for marked in patterns:
        plain = marked.replace("[", "").replace("]", "")
        if text.count(plain) != 1:
            raise ValueError(f"Check Odessa emphasis at {key}: {plain}")
        css = "odessa initial" if plain in ACROSTICS else "odessa"
        text = text.replace(plain, marked.replace("[", f'<b class="{css}">').replace("]", "</b>"))
    return text


# Only complete documents with boundaries at paragraph breaks.
RANGES = {
    "L51": (33, 2, 38, 4),
    "L48": (30, 7, 30, 7), "L49": (31, 1, 31, 5), "L50": (31, 7, 31, 8),
    "L45": (27, 1, 28, 5), "L46": (29, 1, 29, 9),
    "L41": (25, 3, 25, 6), "L42": (25, 5, 25, 5),
    "L02": (4, 2, 4, 3), "L12": (3, 15, 3, 15), "L13": (3, 9, 3, 10),
    "L15": (7, 2, 7, 2), "L16": (7, 4, 7, 8), "L17": (4, 6, 5, 3),
    "L18": (8, 2, 8, 4), "L19": (8, 6, 8, 6), "L20": (8, 8, 8, 8),
    "L21": (9, 2, 9, 4), "L24": (9, 7, 9, 7), "L25": (9, 9, 9, 9),
    "L26": (10, 2, 10, 10),
    "L33": (16, 5, 16, 7), "L34": (17, 3, 17, 3), "L37": (19, 3, 19, 8),
    "L38": (20, 2, 22, 3), "L39": (23, 1, 23, 3), "L40": (24, 3, 24, 4),
}
LETTERS = {x["id"]: x for x in json.loads((INDEX / "letters.json").read_text(encoding="utf8"))}
STYLE = """<style>
.doc-edge{font: .85rem/1.5 system-ui,sans-serif;color:var(--muted);padding:.5rem 0;overflow-wrap:anywhere}
.doc-open{border-top:1px solid var(--rule);margin-top:1.5rem}
.doc-close{border-bottom:1px solid var(--rule);margin-bottom:1.5rem;text-align:right}
.he b.odessa{font-weight:800}
.he b.odessa.initial{font-style:italic;text-decoration:underline;text-underline-offset:.14em;
  text-decoration-thickness:.08em;text-decoration-skip-ink:none}
main sup.fn.tn{line-height:0;vertical-align:.45em;font-size:1em}
main sup.fn.tn a,.tnotes li>a:first-child{font:600 .82rem/1 system-ui,sans-serif!important;
  font-style:normal!important;color:var(--os-accent,#7a4b12)!important;
  background:color-mix(in srgb,var(--os-accent,#7a4b12) 13%,transparent);
  border-radius:.35em;padding:.12em .32em;margin:0 .1em;text-decoration:none!important;letter-spacing:.01em}
main sup.fn.tn a:is(:hover,:focus-visible),main sup.fn.tn:target a,.tnotes li>a:first-child:is(:hover,:focus-visible){
  background:color-mix(in srgb,var(--os-accent,#7a4b12) 28%,transparent)}
.tnotes li:target{border-inline-start:3px solid var(--os-accent,#7a4b12);padding-inline-start:.65em}
.tnotes li>p:first-of-type{display:inline}
.tnotes li,main sup.fn.tn{scroll-margin-top:6rem}
</style>"""


def boundary(part, row, start):
    for code, (p, a, q, b) in RANGES.items():
        if (part, row) != ((p, a) if start else (q, b)):
            continue
        x = LETTERS[code]
        label = f'<a href="letters.html#{code}">{code}</a>'
        if start:
            title = {"L18": "Vision of Abraham", "L20": "Constantinople rabbis to Venice · signatures disputed",
                     "L37": "Reply to Joshua Nantua · signed Isaac Minano"}.get(code)
            title = title or x["sender"] + " → " + x["recipient"]
            return f'<div class="doc-edge doc-open">{label} · {escape(title)}</div>'
        return f'<div class="doc-edge doc-close">End of {label}</div>'
    return ""


def names_page(docs, config):
    people = json.loads((INDEX / "people.json").read_text(encoding="utf8"))
    groups = {}
    for name, hebrew, stance, evidence, refs in sorted(people):
        links = []
        for part, row in refs:
            path = f"part-{part:02}.html"
            if f'id="u{row}"' not in (docs / path).read_text(encoding="utf8"):
                raise ValueError(f"Missing evidence for {name}")
            links.append(f'<a href="{path}#u{row}">{part} §{row}</a>')
        groups.setdefault(stance, []).append(
            f'<li><b>{escape(name)}</b> · <bdi lang="he">{escape(hebrew)}</bdi><br>'
            f'{escape(evidence)} <small>{" · ".join(links)}</small></li>')
    nav, sections = [], []
    for i, stance in enumerate(("Support", "Opposition", "Caution or inquiry", "Disputed or unclear", "Support followed by opposition")):
        if stance not in groups:
            continue
        nav.append(f'<a href="#group{i}">{stance} ({len(groups[stance])})</a>')
        sections.append(f'<section id="group{i}"><h2>{stance}</h2><ul>{"".join(groups[stance])}</ul></section>')
    page = oslib.HEAD.format(title=f"People — {config.SHORT}") + f"""
<header class="chapter"><nav class="crumb"><span><a href="index.html">All parts</a> ·
<a href="letters.html">Letters &amp; correspondents</a> · <a href="wordplay.html">Wordplay</a></span></nav><h1>People in the correspondence</h1>
<p class="sub">Selected figures in Parts 1–{max(config.PARTS)} · 1665–70</p></header>
<article style="max-width:48rem;margin:auto;padding:1rem;line-height:1.65">
<p>How did people respond to Shabbetai Tzvi’s claims? Each entry describes the position taken or
reported in the passages cited. A name on a disputed letter alone cannot establish allegiance.
The links give the part and paragraph. Spellings vary across letters.</p>
<nav>{" · ".join(nav)}</nav>
<p><label>Find a name or phrase <input type="search" id="find-person" dir="auto"></label></p>
<p role="status" id="matches">{len(people)} people</p>
{"".join(sections)}</article>
<script>
document.getElementById("find-person").oninput = function () {{
  const fold = s => s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase();
  const q = fold(this.value.trim());
  let count = 0;
  document.querySelectorAll("article section").forEach(section => {{
    let found = false;
    section.querySelectorAll("li").forEach(item => {{
      item.hidden = !fold(item.textContent).includes(q);
      if (!item.hidden) {{ count++; found = true; }}
    }});
    section.hidden = !found;
  }});
  document.getElementById("matches").textContent = count + (count === 1 ? " person" : " people");
}};
</script></body></html>"""
    (docs / "names.html").write_text(page, encoding="utf8")
