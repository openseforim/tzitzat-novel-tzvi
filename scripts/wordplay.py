"""Build the reader's concordance from reviewed occurrences."""
import csv
import json
import re
from collections import defaultdict
from html import escape as esc

from oskit import oslib
from editorial import ACROSTICS, INDEX, MARKS

VALUES = dict(zip("אבגדהוזחטיכלמנסעפצקרשתךםןףץ",
                  [1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400,20,40,50,80,90]))


def total(s):
    return sum(VALUES.get(c, 0) for c in s)


def plain(s):
    return ''.join(c for c in s if c in VALUES)


def validate(rows, docs, parts, parse):
    texts = {}
    links = {}
    scans = {}
    covered = defaultdict(str)
    for p, (_, _, stems, *_) in parts.items():
        links[p] = set(re.findall(r'id="([^"]+)"', (docs / f'part-{p:02}.html').read_text('utf8')))
        for r, unit in enumerate(parse(stems)[0], 1):
            texts[p, r] = plain(re.sub(r'{page:[^}]+}', '', unit[1]))
    for x in rows:
        p, r = key = x['part'], x['row']
        he = plain(x['he'])
        if not he or he not in texts[key] or not re.fullmatch('[a-z0-9-]+', x['id']):
            raise ValueError((key, x['he']))
        if f'u{r}' not in links[p] or (x['note'] and x['note'] not in links[p]):
            raise ValueError((key, x['note']))
        if not (docs / f"scans/p{x['scan']:03}.jpg").is_file():
            raise ValueError(x)
        scan = x['scan']
        if scan not in scans:
            scans[scan] = plain((INDEX.parent / f'he/p{scan:03}.txt').read_text('utf8'))
        if he not in scans[scan]:
            raise ValueError(('Check scan', key, scan, he))
        if x.get('calc'):
            if any(total(s) != x['value'] for s in x['calc'].split('|')):
                raise ValueError(x)
            # 5400: a date by "the minor of the minor reckoning" leaves out the hundreds too
            if x.get('year') and (x['year'] - x['value'] not in (5000, 5400) or x['calc'] not in he):
                raise ValueError(x)
        if x['kind'] == 'Acrostics' and ''.join(plain(w)[0] for w in x['he'].split()) != plain(x['gloss']).translate(str.maketrans('ךםןףץ', 'כמנפצ')):
            raise ValueError(x)
        covered[key] += ' ' + he
    for key, pattern in MARKS.items():
        for span in re.findall(r'\[(.*?)\]', pattern):
            if plain(span) not in covered[key]:
                raise ValueError(('Unindexed type', key, span))
    for phrase, locations in ACROSTICS.items():
        for key in locations:
            if plain(phrase) not in covered[key]:
                raise ValueError(('Unindexed initials', key, phrase))


def display(x):
    hebrew = esc(x['he'])
    if x['kind'] == 'Acrostics':
        hebrew = ' '.join(f'<mark>{w[0]}</mark>{w[1:]}' for w in hebrew.split())
    if x['kind'] == 'Chronograms':
        start = int(x['he'] == 'ישלומים')
        end = -1 if x['id'] == 'tizkeh' else len(hebrew)
        hebrew = hebrew[:start] + '<mark>' + hebrew[start:end] + '</mark>' + hebrew[end:]
    out = f'<bdi lang="he" dir="rtl" class="sample">{hebrew}</bdi>'
    for term in x.get('calc', '').split('|'):
        if term:
            terms = ' + '.join(str(VALUES[c]) for c in plain(term))
            out += f'<div class="sum"><bdi dir="rtl">{term}</bdi> = {terms} = <strong>{total(term)}</strong></div>'
    if 'year' in x:
        y = x['year']
        out += f'<b>{y} AM · {y-3761}–{y-3760}</b>'
    if x['source']:
        out += f' <a class="ref" href="https://www.sefaria.org/{esc(x["sefaria"])}">{esc(x["source"])}</a>'
    return out


def occurrence(x):
    page = f'part-{x["part"]:02}.html'
    links = f'<a href="{page}#u{x["row"]}">Part {x["part"]} §{x["row"]}</a>'
    if x['note']:
        links += f' · <a href="{page}#{x["note"]}">Note {x["note"].removeprefix("tn-").removeprefix("n")}</a>'
    links += f' · <a href="scans/p{x["scan"]:03}.jpg">Scan {x["scan"]}</a>'
    attrs = ' '.join(f'data-{k}="{esc(str(x.get(k,"")))}"' for k in FILTERS)
    return f"""<div class="hit" {attrs}>
    {display(x)}
    <p>{esc(x['explanation'])}</p>
    <div class="meta">{esc(x['speaker'])} · {x['stance']} · {x['signal']} · {x['confidence']}</div>
    <div>{links}</div></div>"""


FILTERS = dict(kind='Categories', speaker='Voices', stance='Positions', signal='Print signals',
               confidence='Confidence levels', year='Hebrew years')


def build(docs, config, parse):
    rows = json.loads((INDEX / 'wordplay.json').read_text('utf8'))
    validate(rows, docs, config.PARTS, parse)
    rows.sort(key=lambda x: (x['part'], x['row']))
    groups = defaultdict(list)
    with (docs / 'wordplay.csv').open('w', encoding='utf-8-sig', newline='') as stream:
        fields = list(dict.fromkeys(k for x in rows for k in x))
        writer = csv.DictWriter(stream, fields + ['passage', 'facsimile'])
        writer.writeheader()
        for x in rows:
            groups[x['id']].append(x)
            base = 'https://openseforim.org/tzitzat-novel-tzvi/'
            writer.writerow(dict(x, passage=f"{base}part-{x['part']:02}.html#u{x['row']}",
                                 facsimile=f"{base}scans/p{x['scan']:03}.jpg"))
    filters = ''
    for field, label in FILTERS.items():
        options = sorted({str(x[field]) for x in rows if x.get(field)})
        filters += f'<select aria-label="{label}" name="{field}"><option value="">All {label.lower()}</option>'
        filters += ''.join(f'<option>{esc(o)}</option>' for o in options) + '</select>'
    cards = []
    for slug, hits in groups.items():
        title = esc(hits[0]['gloss'])
        cards.append(f'<article id="{slug}"><small>{hits[0]["kind"]}</small>'
                     f'<h2><a href="#{slug}">{title}</a></h2>'
                     + ''.join(map(occurrence, hits)) + '</article>')
    template = (INDEX.parents[1] / 'scripts' / 'wordplay.html').read_text('utf8')
    page = oslib.HEAD.format(title=f"Chronograms, Gematria &amp; Wordplay — {config.SHORT}")
    page += (template.replace('@last', str(max(config.PARTS))).replace('@filters', filters)
             .replace('@count', f'{len(rows)} occurrences in {len(cards)} entries')
             .replace('@cards', '\n'.join(cards)))
    (docs / 'wordplay.html').write_text(page, encoding='utf8')
    print(f'Wordplay: {len(rows)} occurrences in {len(cards)} entries')
