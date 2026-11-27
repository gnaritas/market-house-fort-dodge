#!/usr/bin/env python3
"""Vision battery for Market House (Fort Dodge, IA) new-site sign-off (t_d3705cb9).
Fork of marisols-bakery-cafe/run_battery.py (rind/shibuya lineage) — OpenRouter
gemini-2.5-flash, threaded, forced VERDICT line. Shots are dsf-1 native widths
(1280 desktop / 390 mobile) from render_sweep.py — no resample."""
import base64, json, os, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(HERE, 'shots')

env = {}
for line in open(os.path.expanduser('~/.hermes/.env')):
    line = line.strip()
    if line and '=' in line and not line.startswith('#'):
        k, v = line.split('=', 1); env[k.strip()] = v.strip().strip('"\'')
KEY = env.get('OPENROUTER_API_KEY') or env.get('OPENROUTER_KEY')
if not KEY:
    print('NO OPENROUTER KEY'); sys.exit(2)

Q = ("This is a full-page {kind} screenshot of a retail & experience shop website in Fort Dodge, Iowa "
     "(design: flat editorial 'market signage' look — espresso-dark hero band with a marigold rule along its "
     "bottom edge and a gold rule at the very top of the page, warm cream body sections, a dark 'story' band "
     "capped by gold rules top and bottom, a terracotta-clay CTA band, ALL-CAPS letter-spaced geometric-sans "
     "headlines over Georgia serif body text, small monospace eyebrow labels, sharp zero-rounded-corner "
     "rectangles everywhere (flat is intentional, do not flag missing rounded corners), feature cards with "
     "colored top rules (terracotta/gold/sage/dark) each carrying a small line-icon mark (charm bar heart "
     "chain, candle, perfume bottle, hat, tote, gift box, workshop building, class chalkboard, embroidered "
     "shirt — intentional shop marks), an arched storefront window illustration with a hanging gold charm "
     "chain, a lit candle jar and a green thread spool in the hero (intentional art), a gold heart-charm "
     "arch brand mark in the header (intentional), dashed-border 'hours on Facebook' chip in the hero "
     "(intentional), number-badge step lists, dark footer with gold top rule, three colored buttons in the "
     "hero (terracotta filled + two outlined-on-dark — intentional)). "
     "List every visual or layout defect: misaligned columns/grids, text overflowing or clipped, uneven "
     "margins/spacing, overlapping elements, stretched/cropped images or iframes, broken nav/footer, "
     "inconsistent widths, garbled characters or stray glyphs, unreadable contrast. Do NOT flag: map tiles "
     "that are blank/grey or loading (sweep artifact), the arched-window hero illustration (intentional "
     "art), the heart-charm brand mark and card icon marks (intentional), the dashed hours chip "
     "(intentional), flat sharp corners (intentional), ALL-CAPS headlines and wide letter-spacing on "
     "monospace eyebrow labels (intentional style), buttons that fit their text tightly, normal "
     "line-wrapping in header nav or footer, the © year, responsive single-column stacking on mobile, "
     "textarea resize handles, the colored card top-rules (intentional). Answer with ONE line only: "
     "'VERDICT: CLEAN' or 'VERDICT: MAP-BLANK' or 'VERDICT: DEFECTS - <list>'.")

def ask(name, path, kind):
    data = base64.b64encode(open(path, 'rb').read()).decode()
    body = {
        'model': 'google/gemini-2.5-flash',
        'temperature': 0.2,
        'messages': [{'role': 'user', 'content': [
            {'type': 'text', 'text': Q.format(kind=kind)},
            {'type': 'image_url', 'image_url': {'url': 'data:image/png;base64,' + data}},
        ]}],
        'max_tokens': 400,
    }
    req = urllib.request.Request('https://openrouter.ai/api/v1/chat/completions',
                                 data=json.dumps(body).encode(),
                                 headers={'Authorization': 'Bearer ' + KEY,
                                          'Content-Type': 'application/json'})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                j = json.load(r)
            txt = j['choices'][0]['message']['content'].strip()
            return name, txt
        except Exception as e:
            if attempt == 2:
                return name, 'ERROR ' + repr(e)[:120]

jobs = []
for f in sorted(os.listdir(SHOTS)):
    if f.endswith('_mobile.png'):
        jobs.append((f, os.path.join(SHOTS, f), 'mobile (390px wide)'))
    elif f.endswith('_desktop.png'):
        jobs.append((f, os.path.join(SHOTS, f), 'desktop (1280px wide)'))
jobs.append(('og.png', os.path.join(HERE, 'public', 'og.png'),
             'desktop 1200x630 social share card — espresso-dark card with gold top/bottom bars, ALL-CAPS sans headline with a gold third line, serif body copy, a gold flat label block, arched shop-window illustration with charm chain, candle and spool on the right; judge text fit, no clipping, readable contrast'))

results = {}
with ThreadPoolExecutor(max_workers=5) as ex:
    for name, txt in ex.map(lambda a: ask(*a), jobs):
        results[name] = txt
        print('%-36s %s' % (name, (txt or '')[:220]))
open(os.path.join(SHOTS, 'vision-results.json'), 'w').write(json.dumps(results, indent=1))
print('wrote vision-results.json (%d shots)' % len(results))
