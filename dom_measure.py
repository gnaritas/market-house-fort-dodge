#!/usr/bin/env python3
"""Hard DOM numbers for the vision-flagged classes (clip/overflow/alignment), desktop 1280 + mobile 390."""
import sys, json
from playwright.sync_api import sync_playwright

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
O = "https://market-house-fort-dodge-demo.up.railway.app"
PAGES = ["/", "/experiences", "/hat-tote-customization-fort-dodge-ia", "/contact", "/privacy", "/workshop-rentals-fort-dodge-ia"]

PROBE = """() => {
  const R = [];
  const vw = document.documentElement.clientWidth;
  // 1. every text-bearing element whose right edge exceeds viewport OR whose scrollWidth > clientWidth (true clipping)
  const clipped = [];
  for (const el of document.querySelectorAll('h1,h2,h3,p,a,li,span,em,strong,small,label,td,th')) {
    const cs = getComputedStyle(el);
    if ((cs.overflow==='hidden'||cs.overflowX==='hidden'||cs.textOverflow==='ellipsis') && el.scrollWidth > el.clientWidth + 1)
      clipped.push({tag: el.tagName, txt: (el.textContent||'').slice(0,40), sw: el.scrollWidth, cw: el.clientWidth});
    const r = el.getBoundingClientRect();
    if (r.width > 0 && (r.right > vw + 1 || r.left < -1))
      clipped.push({tag: el.tagName, txt: (el.textContent||'').slice(0,40), right: Math.round(r.right), left: Math.round(r.left), vw});
  }
  // 2. header nav: check each .links a is inside a line box (crumb/nav "clipping" claims)
  const navLinks = [...document.querySelectorAll('.links a')].map(a => { const r = a.getBoundingClientRect(); return {t: a.textContent.trim().slice(0,14), l: Math.round(r.left), r: Math.round(r.right), top: Math.round(r.top)}; });
  const headerRect = (() => { const h = document.querySelector('.site'); return h ? {l: Math.round(h.getBoundingClientRect().left), r: Math.round(h.getBoundingClientRect().right), w: Math.round(h.getBoundingClientRect().width)} : null; })();
  // 3. textarea resize + focus styles present?
  const ta = document.querySelector('textarea');
  const taCs = ta ? getComputedStyle(ta).resize : null;
  // 4. .how / .facts paragraphs: any line boxes overlapping (negative line gap) = real line collision?
  let lineOverlaps = [];
  function lineCheck(sel) {
    for (const p of document.querySelectorAll(sel + ' p, ' + sel + ' li')) {
      const range = document.createRange();
      range.selectNodeContents(p);
      const rects = [...range.getClientRects()].filter(r => r.height > 4);
      for (let i = 1; i < rects.length; i++) {
        const gap = rects[i].top - rects[i-1].bottom;
        if (gap < -0.5) lineOverlaps.push({sel, txt: p.textContent.slice(0,30), gap: +gap.toFixed(1)});
      }
      // ragged-right (justified?) check
      if (rects.length > 1) {
        const widths = rects.map(r => Math.round(r.width));
        const cs = getComputedStyle(p);
        if (cs.textAlign === 'justify') lineOverlaps.push({sel, note: 'justify', w: widths.join('/')});
      }
    }
  }
  lineCheck('.how'); lineCheck('.facts'); lineCheck('main p');
  // 5. step ol: dashed ::after alignment — measure li left padding vs marker
  const ol = document.querySelector('.how ol');
  const olInfo = ol ? [...ol.querySelectorAll('li')].slice(0,4).map(li => {const cs=getComputedStyle(li); return {padL: cs.paddingLeft, bL: cs.borderLeftWidth, bC: cs.borderLeftColor, ml: cs.marginLeft};}) : [];
  // 6. cards grid rows: gap uniform?
  const grid = document.querySelector('.grid');
  const gridInfo = grid ? {gap: getComputedStyle(grid).gap, cols: getComputedStyle(grid).gridTemplateColumns.split(' ').length, rows: grid.querySelectorAll('.card').length} : null;
  // 7. CTA band buttons widths
  const ctaBtns = [...document.querySelectorAll('.cta-band a')].map(a => {const r=a.getBoundingClientRect(); return {t: a.textContent.trim(), w: Math.round(r.width)};});
  // 8. footer columns: left offsets
  const footCols = [...document.querySelectorAll('footer .col')].map(c => ({t: c.textContent.trim().slice(0,20), l: Math.round(c.getBoundingClientRect().left)}));
  // 9. h1 right edge vs container (desktop clip claim on hat-tote)
  const h1 = document.querySelector('main h1');
  const h1Info = h1 ? {right: Math.round(h1.getBoundingClientRect().right), vw: Math.round(h1.getBoundingClientRect().width), txt: h1.textContent.trim().slice(0,40)} : null;
  return {vw, clipped, navLinks, headerRect, taResize: taCs, lineOverlaps: lineOverlaps.slice(0,6), olInfo, gridInfo, ctaBtns, footCols, h1Info};
}"""

def main():
    out = {}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, headless=True)
        for vp, w in (("desktop", 1280), ("mobile", 390)):
            for path in PAGES:
                pg = b.new_page(viewport={"width": w, "height": 900}, device_scale_factor=1)
                pg.goto(O + path, wait_until="networkidle", timeout=45000)
                pg.wait_for_timeout(400)
                out[f"{vp}:{path}"] = pg.evaluate(PROBE)
                pg.close()
        b.close()
    # condensed print
    for k, v in out.items():
        flags = []
        if v["clipped"]: flags.append("CLIPPED:" + json.dumps(v["clipped"][:4]))
        if v["lineOverlaps"]: flags.append("LINES:" + json.dumps(v["lineOverlaps"][:4]))
        print(k, "| vw", v["vw"], "| ta", v["taResize"], "|", " || ".join(flags) if flags else "clean")
        if k == "mobile:/":
            print("   nav:", json.dumps(v["navLinks"]))
            print("   cta:", json.dumps(v["ctaBtns"]), "| grid:", json.dumps(v["gridInfo"]))
        if k == "mobile:/workshop-rentals-fort-dodge-ia":
            print("   foot:", json.dumps(v["footCols"]))
    json.dump(out, open("dom-measure.json", "w"), indent=1)

if __name__ == "__main__":
    main()
