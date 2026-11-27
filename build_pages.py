#!/usr/bin/env python3
"""build_pages.py — Market House (Fort Dodge, IA) demo host pages (t_d3705cb9).
Facts ONLY from the card's verified-facts list (OpeningsBuzz story 2026-11-26,
shop's Facebook page 61594287232432, Google Maps pid ChIJX31gq2928ocR7lmb7ob3ujU).
Hours are NOT hard-coded (owner posts them on Facebook). No phone number published —
every CTA is directions / email / form."""
import json, os, shutil, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(HERE, "public")
ORIGIN = "https://market-house-fort-dodge-demo.up.railway.app"
EMAIL = "info@fdmarkethouse.com"
FB = "https://www.facebook.com/p/Market-House-61594287232432"
MAPQ = "https://www.google.com/maps/search/?api=1&query=" + "320%20S%2025th%20St%2C%20Fort%20Dodge%2C%20IA%2050501"
DIRS = "https://www.google.com/maps/dir/?api=1&destination=" + "320%20S%2025th%20St%2C%20Fort%20Dodge%2C%20IA%2050501"
MAPURL = "https://www.google.com/maps?q=" + "320+S+25th+St%2C+Fort+Dodge%2C+IA+50501" + "&output=embed"
BUILT = "<!-- BUILT-2026-11-26 -->"
RQ = "&#8217;"  # right rsquo like the family specimen

def ldj(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"

ENTITY = {
    "@context": "https://schema.org", "@type": "Store",
    "additionalType": "https://en.wikipedia.org/wiki/Craft_store",
    "name": "Market House",
    "description": ("Retail & experience shop in Fort Dodge, Iowa — charm bar & permanent "
                    "jewelry, candle making, custom perfume, custom hat & tote customization, "
                    "embroidered apparel, personalized gifts, classes and workshops, and The "
                    "Workshop rentable party room. Opened November 20, 2026."),
    "url": ORIGIN + "/",
    "image": ORIGIN + "/og.png",
    "email": EMAIL,
    "address": {"@type": "PostalAddress", "streetAddress": "320 S 25th St",
                "addressLocality": "Fort Dodge", "addressRegion": "IA",
                "postalCode": "50501", "addressCountry": "US"},
    "geo": {"@type": "GeoCoordinates", "latitude": 42.5025589, "longitude": -94.1638641},
    "hasMap": "https://www.google.com/maps/search/?api=1&query=ChIJX31gq2928ocR7lmb7ob3ujU",
    "sameAs": [FB],
    "owner": [{"@type": "Person", "name": "Heather Vandi"}, {"@type": "Person", "name": "Morgan Fitzgerald"}],
    "@id": ORIGIN + "/#store",
}

# ---------- shared marks ----------
MARK = ('<svg class="mark" viewBox="0 0 100 100" aria-hidden="true">'
        '<rect x="4" y="4" width="92" height="92" rx="16" fill="#241A14" stroke="#E3A017" stroke-width="5"/>'
        '<path d="M26 76V46a24 24 0 0 1 48 0v30" fill="none" stroke="#F7F1E6" stroke-width="6" stroke-linecap="round"/>'
        '<path d="M50 34v14" stroke="#E3A017" stroke-width="4" stroke-linecap="round"/>'
        '<path d="M50 45c-3.4-4.8-6.4-7.2-6.4-10.6a6.4 6.4 0 0 1 12.8 0c0 3.4-3 5.8-6.4 10.6Z" fill="#E3A017" transform="rotate(180 50 39)"/>'
        '<path d="M26 76h48" stroke="#F7F1E6" stroke-width="6" stroke-linecap="round"/></svg>')

STARS = ""  # no rating line (no verified reviews)

def hero_art():
    """Arched shopfront window with a charm chain, a poured candle and a thread spool."""
    return (
        '<div class="heroart"><svg viewBox="0 0 470 540" role="img" aria-label="Illustration: an arched shop window with a hanging charm chain, a lit candle and a spool of thread">'
        '<path d="M60 470V210a175 175 0 0 1 350 0v260" fill="none" stroke="#F7F1E6" stroke-width="9" stroke-linecap="round"/>'
        '<path d="M96 470V222a139 139 0 0 1 278 0v248" fill="rgba(247,241,230,.06)" stroke="rgba(247,241,230,.35)" stroke-width="3"/>'
        '<path d="M235 96v374" stroke="rgba(247,241,230,.28)" stroke-width="3"/>'
        '<path d="M60 470h350" stroke="#E3A017" stroke-width="9" stroke-linecap="round"/>'
        # hanging charm chain swag
        '<path d="M110 150 Q235 235 360 150" fill="none" stroke="#E3A017" stroke-width="4.5" stroke-linecap="round"/>'
        # rings on the chain
        '<circle cx="148" cy="171" r="7" fill="none" stroke="#F7F1E6" stroke-width="3"/>'
        '<circle cx="322" cy="171" r="7" fill="none" stroke="#F7F1E6" stroke-width="3"/>'
        # charms: heart, disc, star, drop, moon
        '<g stroke="#F7F1E6" stroke-width="3" stroke-linecap="round">'
        '<line x1="148" y1="178" x2="148" y2="196"/><line x1="322" y1="178" x2="322" y2="196"/></g>'
        '<path d="M148 226c-9-12.8-16.8-19.2-16.8-28.2a16.8 16.8 0 0 1 33.6 0c0 9-7.8 15.4-16.8 28.2Z" fill="#E3A017"/>'
        '<circle cx="235" cy="240" r="16" fill="#B4552D"/>'
        '<path d="M235 212 241 228 258 228 244 238 249 255 235 245 221 255 226 238 212 228 229 228Z" fill="#61805A"/>'
        '<circle cx="322" cy="214" r="14" fill="none" stroke="#F7F1E6" stroke-width="3"/>'
        '<path d="M322 232c-7.6 10.6-11.4 16-11.4 22.4a11.4 11.4 0 0 0 22.8 0c0-6.4-3.8-11.8-11.4-22.4Z" fill="#F7F1E6"/>'
        '<circle cx="235" cy="206" r="5" fill="none" stroke="#F7F1E6" stroke-width="3"/>'
        # candle jar, lower left of sill
        '<g><rect x="108" y="404" width="74" height="66" rx="9" fill="rgba(247,241,230,.92)"/>'
        '<rect x="108" y="404" width="74" height="18" rx="6" fill="#E3A017"/>'
        '<line x1="145" y1="392" x2="145" y2="404" stroke="#F7F1E6" stroke-width="4" stroke-linecap="round"/>'
        '<path d="M145 372c-7 8.5-10.5 13.5-10.5 18a10.5 10.5 0 0 0 21 0c0-4.5-3.5-9.5-10.5-18Z" fill="#E3A017"/>'
        '<path d="M145 383c-3 3.8-4.6 6-4.6 8a4.6 4.6 0 0 0 9.2 0c0-2-1.6-4.2-4.6-8Z" fill="#FBF7EF"/></g>'
        # thread spool, lower right
        '<g><path d="M296 404h58v66h-58Z" fill="#61805A"/>'
        '<path d="M292 398h66v12h-66Z M292 464h66v12h-66Z" fill="#F7F1E6"/>'
        '<path d="M300 420h50 M300 434h50 M300 448h50" stroke="#241A14" stroke-width="3"/>'
        '<line x1="354" y1="410" x2="398" y2="392" stroke="#E3A017" stroke-width="3.4" stroke-linecap="round"/></g>'
        # sparkles
        '<g fill="#E3A017"><path d="M92 120l3.4 8 8 3.4-8 3.4-3.4 8-3.4-8-8-3.4 8-3.4Z"/>'
        '<path d="M388 96l2.6 6.2 6.2 2.6-6.2 2.6-2.6 6.2-2.6-6.2-6.2-2.6 6.2-2.6Z" fill="#F7F1E6"/></g>'
        '<circle cx="424" cy="240" r="5" fill="#B4552D"/>'
        '<circle cx="62" cy="252" r="5" fill="#61805A"/>'
        '</svg></div>')

def card_icon(kind):
    """Small line icons for feature cards (intentional shop marks)."""
    if kind == "charm":
        return ('<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M14 24Q50 52 86 24" fill="none" stroke="#B4552D" stroke-width="5" stroke-linecap="round"/>'
                '<path d="M50 66c-10-14-18.6-21-18.6-30.7A18.6 18.6 0 0 1 68.6 35c0 9.7-8.6 16.7-18.6 30.7Z" fill="#E3A017"/>'
                '<circle cx="50" cy="82" r="8" fill="none" stroke="#61805A" stroke-width="5"/></svg>')
    if kind == "candle":
        return ('<svg viewBox="0 0 100 100" aria-hidden="true"><rect x="28" y="44" width="44" height="44" rx="6" fill="#E3A017"/>'
                '<line x1="50" y1="34" x2="50" y2="44" stroke="#33241A" stroke-width="4" stroke-linecap="round"/>'
                '<path d="M50 12c-8 9.6-12 15.2-12 20.4a12 12 0 0 0 24 0c0-5.2-4-10.8-12-20.4Z" fill="#B4552D"/>'
                '<path d="M50 26c-3.4 4.2-5.2 6.6-5.2 8.8a5.2 5.2 0 0 0 10.4 0c0-2.2-1.8-4.6-5.2-8.8Z" fill="#FBF7EF"/></svg>')
    if kind == "perfume":
        return ('<svg viewBox="0 0 100 100" aria-hidden="true"><rect x="32" y="42" width="36" height="44" rx="6" fill="#61805A"/>'
                '<rect x="42" y="24" width="16" height="12" fill="#33241A"/>'
                '<path d="M38 14h24l-4 8h-16Z" fill="#E3A017"/>'
                '<circle cx="22" cy="34" r="4" fill="#B4552D"/><circle cx="78" cy="26" r="4" fill="#E3A017"/>'
                '<circle cx="80" cy="44" r="3" fill="#B4552D"/></svg>')
    if kind == "hat":
        return ('<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M24 60a26 26 0 0 1 52 0" fill="#B4552D"/>'
                '<ellipse cx="50" cy="64" rx="38" ry="10" fill="#E3A017"/>'
                '<path d="M36 56q14-14 28 0" fill="none" stroke="#FBF7EF" stroke-width="4" stroke-linecap="round"/>'
                '<circle cx="72" cy="34" r="4" fill="#8C4A63"/></svg>')
    if kind == "tote":
        return ('<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M26 40h48l6 46H20Z" fill="#E3A017"/>'
                '<path d="M36 40a14 14 0 0 1 28 0" fill="none" stroke="#33241A" stroke-width="5" stroke-linecap="round"/>'
                '<path d="M38 62q12 10 24 0" fill="none" stroke="#33241A" stroke-width="4" stroke-linecap="round"/></svg>')
    if kind == "gift":
        return ('<svg viewBox="0 0 100 100" aria-hidden="true"><rect x="24" y="42" width="52" height="38" fill="#61805A"/>'
                '<rect x="20" y="34" width="60" height="12" fill="#B4552D"/>'
                '<path d="M50 34v46" stroke="#FBF7EF" stroke-width="4"/>'
                '<path d="M50 26c-10-12-20-6-12 4h12c8-10-2-16-12-4Zm0 0c10-12 20-6 12 4H50" fill="none" stroke="#E3A017" stroke-width="5" stroke-linecap="round"/></svg>')
    if kind == "workshop":
        return ('<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M14 46 50 22l36 24" fill="none" stroke="#E3A017" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
                '<rect x="24" y="46" width="52" height="34" fill="#61805A"/>'
                '<rect x="42" y="58" width="16" height="22" fill="#FBF7EF"/>'
                '<path d="M18 30h64" stroke="#B4552D" stroke-width="4" stroke-linecap="round"/>'
                '<path d="M34 22l4 8 M66 22l-4 8" stroke="#F7F1E6" stroke-width="4" stroke-linecap="round"/></svg>')
    if kind == "class":
        return ('<svg viewBox="0 0 100 100" aria-hidden="true"><rect x="18" y="26" width="64" height="42" rx="4" fill="#33241A" stroke="#E3A017" stroke-width="4"/>'
                '<path d="M30 40h30 M30 52h22" stroke="#F7F1E6" stroke-width="4" stroke-linecap="round"/>'
                '<path d="M50 68v10 M34 84h32" stroke="#E3A017" stroke-width="5" stroke-linecap="round"/>'
                '<circle cx="76" cy="72" r="8" fill="#8C4A63"/></svg>')
    if kind == "shirt":
        return ('<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M36 24l14 8 14-8 16 12-8 12-4-3v33H32V45l-4 3-8-12Z" fill="#B4552D"/>'
                '<path d="M40 52q10 8 20 0" fill="none" stroke="#FBF7EF" stroke-width="4" stroke-linecap="round"/></svg>')
    return ""

def head(title, desc, slug, ld_blocks=(), with_og=True):
    og = ""
    if with_og:
        og = (f'<meta property="og:title" content="{title}">\n'
              f'<meta property="og:description" content="{desc}">\n'
              f'<meta property="og:url" content="{ORIGIN}{slug}">\n'
              f'<meta property="og:image" content="{ORIGIN}/og.png">\n'
              f'<meta property="og:type" content="website">\n'
              f'<meta name="twitter:card" content="summary_large_image">\n')
    ld = "\n".join(ldj(b) for b in ld_blocks)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
{BUILT}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{ORIGIN}{slug}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
{og}{ld}
<link rel="stylesheet" href="/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""

def header(cur):
    def li(href, label):
        cur_attr = ' aria-current="page"' if href == cur else ""
        cur_attr2 = cur_attr
        return f'<li><a href="{href}"{cur_attr2}>{label}</a></li>'
    return (
        '<header class="top"><div class="wrap">'
        f'<a class="brand" href="/">{MARK}<span class="word">Market House<small>S 25th St · Fort Dodge, Iowa</small></span></a>'
        '<nav class="main" aria-label="Main"><ul>'
        + li("/experiences", "Experiences") + li("/workshop-rentals-fort-dodge-ia", "The Workshop")
        + li("/personalized-gifts-fort-dodge-ia", "Gifts") + li("/classes-fort-dodge-ia", "Classes")
        + li("/contact", "Contact")
        + '</ul></nav>'
        f'<a class="btn cta-top" href="{DIRS}">Get directions</a>'
        '</div></header>')

def crumbs(items):
    lis = []
    n = len(items)
    for i, (href, name) in enumerate(items):
        if i == n - 1:
            lis.append(f'<li aria-current="page">{name}</li>')
        else:
            lis.append(f'<li><a href="{href}">{name}</a></li>')
    return ('<nav class="crumbs" aria-label="Breadcrumb"><div class="wrap"><ol>' + "".join(lis) + "</ol></div></nav>")

FOOT = (
    '<footer class="site"><div class="wrap"><div class="footgrid">'
    '<div class="footline"><div class="fname">Market House</div>'
    '<address>320 S 25th Street<br>Fort Dodge, IA 50501</address>'
    f'<p class="fmail"><a href="mailto:{EMAIL}">{EMAIL}</a></p>'
    f'<p class="fsocial"><a href="{FB}" rel="noopener">Find us on Facebook</a> — hours for the week go up there.</p>'
    '</div>'
    '<nav aria-label="Pages"><ul>'
    '<li><a href="/experiences">Experiences</a></li>'
    '<li><a href="/charm-bar-permanent-jewelry-fort-dodge-ia">Charm bar &amp; permanent jewelry</a></li>'
    '<li><a href="/candle-making-fort-dodge-ia">Candle making</a></li>'
    '<li><a href="/custom-perfume-fort-dodge-ia">Custom perfume</a></li>'
    '</ul></nav>'
    '<nav aria-label="More"><ul>'
    '<li><a href="/hat-tote-customization-fort-dodge-ia">Hats &amp; totes</a></li>'
    '<li><a href="/embroidered-apparel-fort-dodge-ia">Embroidered apparel</a></li>'
    '<li><a href="/workshop-rentals-fort-dodge-ia">The Workshop</a></li>'
    '<li><a href="/contact">Contact</a></li>'
    '</ul></nav>'
    '</div>'
    '<div class="copyline">&copy; 2026 Market House &middot; S 25th Street &middot; Fort Dodge, Iowa &middot; Opened November 20, 2026 &middot; <a href="/privacy">Privacy</a></div>'
    '</div></footer>')

def band_cta(h2, p, extra_links=""):
    return (f'<section class="band"><div class="wrap"><div class="bandmid">'
             f'<h2>{h2}</h2><p>{p}</p>'
             f'<div class="heract"><a class="btn big" href="{DIRS}">Get directions</a>'
             f'<a class="btn big ghostink" href="mailto:{EMAIL}">Email us</a>{extra_links}</div>'
             '</div></div></section>')

def bc_ld(path, name):
    name = name.replace("&amp;", "&")
    items = [{"@type": "ListItem", "position": 1, "name": "Market House", "item": ORIGIN + "/"}]
    if path != "/":
        items.append({"@type": "ListItem", "position": 2, "name": name, "item": ORIGIN + path})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}

def service_ld(path, name, stype, desc):
    name = name.replace("&amp;", "&")
    stype = stype.replace("&amp;", "&")
    return {"@context": "https://schema.org", "@type": "Service",
            "name": name, "serviceType": stype, "description": desc,
            "url": ORIGIN + path,
            "areaServed": {"@type": "City", "name": "Fort Dodge", "addressRegion": "IA"},
            "provider": {"@id": ORIGIN + "/#store", "name": "Market House"}}

def page(slug, title, desc, body, ld_blocks=(), with_og=True):
    body = body.replace("</header>", '</header>\n<main id="main">', 1)
    return head(title, desc, slug, ld_blocks, with_og) + body + "\n</main>\n" + FOOT + "\n</body>\n</html>\n"

# ============================================================ HOME
home_ld = [ENTITY, bc_ld("/", "Market House")]
cur = '<div class="cur">Just opened &middot; November 20, 2026 &middot; next door to Perfect Fitz</div>'
home_hero = (
    '<section class="hero"><div class="wrap"><div class="herotext">'
    '<p class="kick">S 25th St &middot; Fort Dodge, Iowa &middot; Retail &amp; experience shop</p>'
    '<h1>Shop it.<br>Make it.<br><span class="goldline">Take it home.</span></h1>'
    '<p class="herosub">Market House is a made-and-customized shop on S 25th Street. Build your own '
    'jewelry at the charm bar, pour a candle, blend a perfume, put your design on a hat, a tote or '
    'a hoodie, grab a personalized gift — then book The Workshop for your next party. Opened '
    'Friday, November 20, one door down from Perfect Fitz.</p>'
    f'<div class="hourschip"><a href="{FB}" rel="noopener">This week&rsquo;s hours go up on our Facebook page &mdash; check there before you head over.</a></div>'
    '<div class="heract"><a class="btn big" href="/experiences">See everything we make</a>'
    f'<a class="btn big ghostink" href="{DIRS}">Get directions</a>'
    f'<a class="btn big ghostink" href="mailto:{EMAIL}">Email us</a></div>'
    + cur +
    '</div>' + hero_art() + '</div></section>')

home_cards = (
    '<section class="block"><div class="wrap">'
    '<p class="kick">What&rsquo;s inside</p><h2>Nine ways to make something yours.</h2>'
    '<p class="lede">Every corner of the shop is set up for making, customizing, or gifting. Pick a '
    'corner — each one has its own page:</p>'
    '<div class="grid4">'
    '<a class="mcard c1" href="/charm-bar-permanent-jewelry-fort-dodge-ia">' + card_icon("charm") +
    '<h3>Charm bar &amp; permanent jewelry</h3><p>Build a piece at the charm bar, or get permanent '
    'jewelry — a clasp-free chain finished on you in the shop.</p><span class="go">Details &rarr;</span></a>'
    '<a class="mcard c2" href="/candle-making-fort-dodge-ia">' + card_icon("candle") +
    '<h3>Candle making</h3><p>Pick your scent, pour it yourself, and take the candle home.'
    '</p><span class="go">Details &rarr;</span></a>'
    '<a class="mcard c3" href="/custom-perfume-fort-dodge-ia">' + card_icon("perfume") +
    '<h3>Custom perfume</h3><p>Blend a scent that belongs to you — nobody else walks around in it.'
    '</p><span class="go">Details &rarr;</span></a>'
    '<a class="mcard c4" href="/hat-tote-customization-fort-dodge-ia">' + card_icon("hat") +
    '<h3>Hats, totes &amp; embroidered apparel</h3><p>Bring your idea; we customize the hat, the tote, '
    'or the garment.</p><span class="go">Details &rarr;</span></a>'
    '</div>'
    '<div class="grid4 second">'
    '<a class="mcard c2" href="/embroidered-apparel-fort-dodge-ia">' + card_icon("shirt") +
    '<h3>Embroidered apparel</h3><p>Beautiful embroidered custom apparel — exactly the phrase the '
    'shop put on its own page, and yes, we can do yours.</p><span class="go">Details &rarr;</span></a>'
    '<a class="mcard c1" href="/personalized-gifts-fort-dodge-ia">' + card_icon("gift") +
    '<h3>Personalized gifts</h3><p>Gifts made personal, right there in the shop. The holiday shelf is '
    'stocked.</p><span class="go">Details &rarr;</span></a>'
    '<a class="mcard c3" href="/workshop-rentals-fort-dodge-ia">' + card_icon("workshop") +
    '<h3>The Workshop</h3><p>A rentable party room — with a kitchen. Birthdays, craft nights, any '
    'group that wants the space to itself.</p><span class="go">Details &rarr;</span></a>'
    '<a class="mcard c4" href="/classes-fort-dodge-ia">' + card_icon("class") +
    '<h3>Classes &amp; workshops</h3><p>Class nights and group bookings, hosted in the shop.</p>'
    '<span class="go">Details &rarr;</span></a>'
    '</div>'
    '<div class="blockact"><a class="btn" href="/experiences">All experiences</a>'
    f'<a class="btn ghost-line" href="{DIRS}">Get directions</a></div>'
    '</div></section>')

home_gift = (
    '<section class="block alt"><div class="wrap"><div class="giftgrid">'
    '<div><p class="kick">For the gift list</p><h2>Get them something they made — or something you made for them.</h2>'
    '<p class="lede">A charm bracelet built at the bar. A candle poured by hand. A perfume nobody else '
    'is wearing. A tote with exactly the right joke on it. At Market House the gift is the making, and '
    'it opened just in time for the holidays.</p>'
    '<div class="blockact"><a class="btn" href="/personalized-gifts-fort-dodge-ia">Personalized gifts</a>'
    '<a class="btn ghost-line" href="/classes-fort-dodge-ia">Book a class</a></div></div>'
    '<figure class="pullquote"><blockquote>&ldquo;Come &amp; create memories + beautiful products that '
    'you&rsquo;ll enjoy using as much as making!&rdquo;<span class="who">— how the shop introduced itself, '
    'on Market House&rsquo;s page on Facebook</span></blockquote></figure>'
    '</div></div></section>')

home_story = (
    '<section class="story"><div class="wrap"><div class="storygrid">'
    '<div class="storytext"><p class="kick">Who&rsquo;s behind it</p>'
    '<h2>Two neighbors, one block, a whole house of making.</h2>'
    '<p>Market House belongs to Heather Vandi and Morgan Fitzgerald — the pair behind Perfect Fitz, '
    'the boutique one door down at 318 S 25th Street. After years of running the shop next door, they '
    'opened Market House on Friday, November 20, 2026, filling 320 S 25th Street with jewelry, candles, '
    'scent, custom apparel, gifts, classes — and The Workshop, a rentable party room.</p>'
    '<p class="src">Sources: Market House&rsquo;s page on Facebook, the shop&rsquo;s Google Maps listing, '
    'and the opening announcement shared from Perfect Fitz&rsquo;s page. Details change — the shop&rsquo;s '
    'Facebook page is the live word.</p></div>'
    '<div class="chipcards">'
    '<div class="chipcard"><div class="bigt">Find the shop</div><div class="sm">320 S 25th Street, Fort Dodge, IA 50501 — '
    f'next door to Perfect Fitz. <a href="{DIRS}">Directions</a></div></div>'
    '<div class="chipcard"><div class="bigt">Rent The Workshop</div><div class="sm">Our rentable party room has a kitchen. '
    f'<a href="mailto:{EMAIL}?subject=Workshop%20rental">Email for dates</a> or see <a href="/workshop-rentals-fort-dodge-ia">The Workshop page</a>.</div></div>'
    '<div class="chipcard"><div class="bigt">Hours</div><div class="sm">The week&rsquo;s hours (holidays included) '
    f'are posted <a href="{FB}" rel="noopener">on Facebook</a> — always check the page before you drive over.</div></div>'
    '</div></div></div></section>')

home_map = (
    '<section class="block"><div class="wrap">'
    '<p class="kick">Come by</p><h2>We&rsquo;re the new storefront on S 25th.</h2>'
    '<div class="mapgrid">'
    '<div class="mapcell"><iframe src="' + MAPURL + '" title="Map: Market House at 320 S 25th St, Fort Dodge, Iowa" loading="eager" allowfullscreen referrerpolicy="no-referrer-when-downgrade"></iframe></div>'
    '<div class="infocards">'
    '<div class="infocard"><h3>Address</h3><address>320 S 25th Street<br>Fort Dodge, IA 50501</address>'
    f'<p><a href="{DIRS}">Open in Google Maps</a> &middot; Google lists us as a craft store.</p></div>'
    '<div class="infocard"><h3>Email us</h3><p class="bigline"><a href="mailto:' + EMAIL + '">' + EMAIL + '</a></p>'
    '<p>Questions, Workshop dates, class bookings, custom orders — email lands with the shop.</p></div>'
    '<div class="infocard"><h3>Hours &amp; what&rsquo;s on</h3><p>Open hours and upcoming events are posted on '
    f'<a href="{FB}" rel="noopener">the shop&rsquo;s Facebook page</a>, week to week.</p></div>'
    '</div></div></div></section>')

pages = {}
pages["/"] = page("/", "Market House — Retail, Making &amp; Events on S 25th St, Fort Dodge, Iowa",
                  "New in Fort Dodge: a retail &amp; experience shop — charm bar &amp; permanent jewelry, candle making, custom perfume, custom hats, totes &amp; embroidered apparel, personalized gifts, classes, and The Workshop rentable party room. Opened November 20, 2026.",
                  header("/") + home_hero + home_cards + home_gift + home_story + home_map, home_ld)

# ============================================================ EXPERIENCES HUB
hub_cards = [
    ("charm-bar-permanent-jewelry-fort-dodge-ia", "charm", "Charm bar &amp; permanent jewelry",
     "Pick charms at the bar and build a piece, or get permanent jewelry — a clasp-free chain fit and finished on you in the shop.", "c1"),
    ("candle-making-fort-dodge-ia", "candle", "Candle making",
     "Choose a scent, pour it yourself, and take home the candle you made — wick trimmed and ready to light.", "c2"),
    ("custom-perfume-fort-dodge-ia", "perfume", "Custom perfume",
     "Blend your own scent from the perfume bar — top, heart and base notes, mixed to you and bottled to take home.", "c3"),
    ("hat-tote-customization-fort-dodge-ia", "tote", "Hat &amp; tote customization",
     "Bring the idea; we put it on a hat or a tote while you&rsquo;re there. Birthdays, teams, reunions, inside jokes.", "c4"),
    ("embroidered-apparel-fort-dodge-ia", "shirt", "Embroidered apparel",
     "Beautiful embroidered custom apparel — the shop&rsquo;s own words — made for people, families and groups.", "c1"),
    ("personalized-gifts-fort-dodge-ia", "gift", "Personalized gifts",
     "Gifts made personal on the spot, plus candles, jewelry and scent straight off the shelf.", "c2"),
    ("workshop-rentals-fort-dodge-ia", "workshop", "The Workshop",
     "A rentable party room with a kitchen — book it for a birthday, a craft night, or a group party of any kind.", "c3"),
    ("classes-fort-dodge-ia", "class", "Classes &amp; workshops",
     "Class nights and group bookings run at the shop — dates go up on Facebook. Bring your own group anytime.", "c4"),
]
hubgrid = '<div class="hubgrid">'
for href, icon, h3, p, cls in hub_cards:
    hubgrid += (f'<a class="hubcard {cls}" href="/{href}"><div class="hc-icon">' + card_icon(icon) + "</div>"
                f'<h3>{h3}</h3><p>{p}</p><span class="go">Details &rarr;</span></a>')
hubgrid += "</div>"

hub_body = (
    '<section class="pageband"><div class="wrap">'
    '<p class="kick">Experiences &amp; customizations</p>'
    '<h1>Everything you can make at Market House.</h1>'
    '<p class="bandsub">Eight ways to walk out holding something you built — a charm piece, a poured '
    'candle, a custom scent, a hat with your take on it, apparel with your words embroidered on it, '
    'a gift that has someone&rsquo;s name on it — or a booked party in The Workshop.</p>'
    '<div class="heract"><a class="btn big" href="mailto:{0}">Ask about availability</a>'
    '<a class="btn big ghostink" href="{1}">Get directions</a></div>'
    '</div></section>').format(EMAIL, DIRS)
hub_body += ('<section class="block"><div class="wrap">' + hubgrid +
             '<div class="blockact"><a class="btn" href="/contact">Ask us anything</a>'
             '<a class="btn ghost-line" href="' + FB + '" rel="noopener">See what&rsquo;s on this week</a></div></div></section>')
hub_ld = [bc_ld("/experiences", "Experiences"),
          {"@context": "https://schema.org", "@type": "ItemList",
           "itemListElement": [{"@type": "ListItem", "position": i + 1,
                                "item": {"@type": "Service", "name": h3.replace("&amp;", "&"),
                                          "url": ORIGIN + "/" + href}}
                               for i, (_, _, h3, _, _) in enumerate(hub_cards)]}]
pages["/experiences"] = page("/experiences", "Experiences &amp; Customizations — Market House, Fort Dodge, Iowa",
                             "Charm bar &amp; permanent jewelry, candle making, custom perfume, hat &amp; tote customization, embroidered apparel, personalized gifts and The Workshop rental — every making experience at Market House in Fort Dodge, Iowa.",
                             header("/experiences") + crumbs([("/", "Market House"), ("/experiences", "Experiences")]) + hub_body, hub_ld)

# ============================================================ SERVICE PAGES
def svc(path, title, desc, h1, bandsub, cards, steps, g2k, cross, stype, sname):
    body = ('<section class="pageband"><div class="wrap">'
            '<p class="kick">{kick}</p><h1>{h1}</h1><p class="bandsub">{bandsub}</p>'
            '<div class="heract"><a class="btn big" href="mailto:{em}?subject={subj}">Email us</a>'
            '<a class="btn big ghostink" href="{dirs}">Get directions</a></div>'
            '</div></section>').format(kick=h1.split(" — ")[0].upper() and "Market House · Fort Dodge",
                                        h1=h1, bandsub=bandsub, em=EMAIL,
                                        subj=h1.replace("&amp;", "").replace(" ", "%20")[:40], dirs=DIRS)
    body += '<section class="block"><div class="wrap"><div class="grid4">'
    for (icon, ch3, cp, cls) in cards:
        body += ('<div class="mcard ' + cls + '">' + card_icon(icon) + "<h3>" + ch3 + "</h3><p>" + cp + "</p></div>")
    body += "</div>"
    body += '<div class="svcfoot"><div class="stepbox"><h3>How it goes</h3><ol class="steps">'
    for s in steps:
        body += "<li>" + s + "</li>"
    body += "</ol></div>"
    body += ('<div class="infocard g2k"><h3>Good to know</h3><p>' + g2k + '</p>'
             '<p class="mini">Prices depend on what you&rsquo;re making — email <a href="mailto:{0}">{0}</a> or ask at the shop and you&rsquo;ll get numbers before you commit.</p></div>'
             ).format(EMAIL)
    body += "</div></div></section>"
    body += '<section class="block alt"><div class="wrap"><p class="kick">Keep going</p><h2>While you&rsquo;re at it</h2><div class="xgrid">'
    for (href, xh3, xp) in cross:
        body += ('<a class="xcard" href="/' + href + '"><h3>' + xh3 + "</h3><p>" + xp + '</p><span class="go">&rarr;</span></a>')
    body += "</div></div></section>"
    body += band_cta("Come see the shop.", "It&rsquo;s open — this week&rsquo;s hours are on Facebook, and the email inbox is answered.")
    ld = [service_ld(path, sname, stype, desc.replace("&amp;", "&").replace("&rsquo;", "'").replace("&mdash;", "-")),
          bc_ld(path, h1.split(" — ")[0])]
    return page(path, title, desc, header(path) + crumbs([("/", "Market House"), (path, h1.split(" — ")[0])]) + body, ld)

pages["/charm-bar-permanent-jewelry-fort-dodge-ia"] = svc(
    "/charm-bar-permanent-jewelry-fort-dodge-ia",
    "Charm Bar &amp; Permanent Jewelry — Market House, Fort Dodge, Iowa",
    "Build your own charm piece at the Market House charm bar, or wear permanent jewelry — a clasp-free chain fit and finished on you. In Fort Dodge, Iowa, at 320 S 25th St.",
    "Charm bar &amp; permanent jewelry",
    "The corner everyone stops at first. Pick your base, wander the charm bar, and leave wearing something you designed yourself — or boxed for someone who&rsquo;s getting it.",
    [("charm", "Build it at the bar", "Choose your base and add charms as you browse the bar. It&rsquo;s your piece, not a case of pre-made.", "c1"),
     ("charm", "Permanent jewelry", "A clasp-free chain fit to you and finished on the spot — put it on and forget about taking it off.", "c2"),
     ("charm", "Make it with someone", "Two people, two pieces, one bar. A birthday, a girls&rsquo; day out, or just a Thursday.", "c3")],
    ["Pick your base at the bar.", "Browse and choose your charms — the bar is the fun part.",
     "We finish it on you in the shop (permanent) or box it up.", "Walk out wearing it, or give it away."],
    "Bring the person whose name is going on the gift — building the piece together is half the present. Permanent jewelry goes on you in the shop, so plan that visit before travel days.",
    [("workshop-rentals-fort-dodge-ia", "Book The Workshop", "Making jewelry together, then the whole party room to yourself."),
     ("personalized-gifts-fort-dodge-ia", "Personalized gifts", "Not a jewelry person? Plenty more that gets personalized."),
     ("candle-making-fort-dodge-ia", "Candle making", "Second stop on the same trip — pour a candle at the next table.")],
    "Permanent jewelry &amp; charm bar", "Charm bar &amp; permanent jewelry at Market House")

pages["/candle-making-fort-dodge-ia"] = svc(
    "/candle-making-fort-dodge-ia",
    "Candle Making — Market House, Fort Dodge, Iowa",
    "Make-and-take candle making at Market House in Fort Dodge: pick a scent, pour your own candle, and take it home. Candles from the shop are on the shelves too.",
    "Candle making",
    "Candles are one of the shop&rsquo;s fall specialties — and you don&rsquo;t just buy them here, you make them. Choose a scent, pour it, and the candle you leave with is the one you made.",
    [("candle", "Pick your scent", "Fragrances are chosen right in the shop — go single note or blend your own mix.", "c1"),
     ("candle", "Pour it yourself", "Melt, pour, wick. Nobody else&rsquo;s hands touch your candle.", "c2"),
     ("candle", "Already poured", "Shop-made candles are on the shelves too — grab-and-go gifts for the list.", "c3")],
    ["Choose your scent at the shop.", "Pour the candle yourself at the making station.",
     "We help with wicks and finishing.", "Take it home — it&rsquo;s ready to light."],
    "Candle making is a hands-in experience: expect a little wax on your fingers and a finished product in your hands. Perfect for parties where everyone makes one to take home.",
    [("custom-perfume-fort-dodge-ia", "Custom perfume", "Same scent instinct, worn instead of burned."),
     ("classes-fort-dodge-ia", "Classes &amp; workshops", "Class nights and group bookings, hosted in the shop."),
     ("workshop-rentals-fort-dodge-ia", "The Workshop", "Pour every guest&rsquo;s candle in a room that&rsquo;s booked for you.")],
    "Candle making", "Candle making at Market House")

pages["/custom-perfume-fort-dodge-ia"] = svc(
    "/custom-perfume-fort-dodge-ia",
    "Custom Perfume — Market House, Fort Dodge, Iowa",
    "Blend your own custom perfume at Market House in Fort Dodge: pick top, heart and base notes, mix a scent that's yours, and take the bottle home.",
    "Custom perfume",
    "Custom perfume is one of the shop&rsquo;s fall specialties. Sit down at the bar, work through the scent notes, and walk out with a bottle that smells like nobody else&rsquo;s.",
    [("perfume", "Meet the notes", "Top, heart, base — you&rsquo;ll smell your way through the options, no expertise needed.", "c2"),
     ("perfume", "Blend to you", "Test, tweak, test again until the strip smells like the one you keep reaching for.", "c1"),
     ("perfume", "Bottle it", "Your scent, bottled and ready to wear — or boxed for someone whose taste you know.", "c3")],
    ["Spray and sniff your way through the notes.", "Blend a shortlist of combinations.",
     "Pick the winner; we bottle it.", "Take it home (or box it for a gift)."],
    "Bring a friend whose nose you trust — a second opinion speeds things up. And write the blend down: when you find your scent, you&rsquo;ll want to reorder it.",
    [("charm-bar-permanent-jewelry-fort-dodge-ia", "Charm bar &amp; jewelry", "The signature look to match the signature scent."),
     ("personalized-gifts-fort-dodge-ia", "Personalized gifts", "Know someone&rsquo;s taste? Bottle it for them."),
     ("hat-tote-customization-fort-dodge-ia", "Hat &amp; tote customization", "The scent goes with the hat with your name on it.")],
    "Custom perfume blending", "Custom perfume at Market House")

pages["/hat-tote-customization-fort-dodge-ia"] = svc(
    "/hat-tote-customization-fort-dodge-ia",
    "Hat &amp; Tote Customization — Market House, Fort Dodge, Iowa",
    "Customize a hat or tote at Market House in Fort Dodge — bring your idea and the shop puts it on while you're there. Great for birthdays, teams and reunions.",
    "Hat &amp; tote customization",
    "Hats and totes are on the shop&rsquo;s specialty list for a reason: you bring the idea, the shop customizes it, and you leave with the only one of its kind.",
    [("hat", "Grab a hat", "Ball caps and more — the shop&rsquo;s fall specialties include hats.", "c1"),
     ("tote", "Grab a tote", "Everyday totes, customized with whatever belongs on them.", "c2"),
     ("gift", "Groups welcome", "Birthdays, team reunions, bachelorette parties — same design, everybody&rsquo;s size of funny.", "c4")],
    ["Bring your idea (a word, a date, an inside joke works best).", "Choose your hat or tote at the shop.",
     "We customize it with you there.", "Wear it out the same day it&rsquo;s made."],
    "Short and personal beats complicated: a name, a number, a one-line joke customizes cleanest. Have a big group? Email ahead so the shop knows the count.",
    [("embroidered-apparel-fort-dodge-ia", "Embroidered apparel", "The same idea, done in thread on a hoodie."),
     ("classes-fort-dodge-ia", "Classes &amp; workshops", "Make it a group night — the room can be yours."),
     ("workshop-rentals-fort-dodge-ia", "The Workshop", "Customize, then party, in one booked space.")],
    "Hat &amp; tote customization", "Hat &amp; tote customization at Market House")

pages["/embroidered-apparel-fort-dodge-ia"] = svc(
    "/embroidered-apparel-fort-dodge-ia",
    "Embroidered Apparel — Market House, Fort Dodge, Iowa",
    "Beautiful embroidered custom apparel at Market House in Fort Dodge — designs stitched for people, families and groups on S 25th Street.",
    "Embroidered apparel",
    "&ldquo;Beautiful embroidered custom apparel&rdquo; is exactly what the shop promised when it opened. Here&rsquo;s the page for it: your design, in thread, on a garment you actually wear.",
    [("shirt", "Your words in thread", "Names, dates, team marks, one-liners — embroidery holds up better than print anyway.", "c2"),
     ("shirt", "For families and groups", "Matching sets for the big holidays, reunions and team photos.", "c1"),
     ("shirt", "It&rsquo;s on the shelves", "Custom embroidered pieces are part of what&rsquo;s already in the shop.", "c4")],
    ["Tell us the words and where you want them.", "Pick your garment at the shop.",
     "We set up the design with you.", "We stitch it — come back to an embroidered piece of clothing."],
    "Embroidery likes clean, simple designs: short words, bold letters. Email the idea before you come in if you&rsquo;re deciding for a whole group.",
    [("personalized-gifts-fort-dodge-ia", "Personalized gifts", "The apparel page for the people on your list."),
     ("hat-tote-customization-fort-dodge-ia", "Hat &amp; tote customization", "Thread on the hoodie, patch energy on the hat."),
     ("workshop-rentals-fort-dodge-ia", "The Workshop", "Announce the matching hoodies at your own party.")],
    "Custom embroidered apparel", "Embroidered apparel at Market House")

pages["/personalized-gifts-fort-dodge-ia"] = svc(
    "/personalized-gifts-fort-dodge-ia",
    "Personalized Gifts — Market House, Fort Dodge, Iowa",
    "Personalized gifts at Market House in Fort Dodge — gifts made or customized in the shop, plus candles, jewelry, scent and apparel off the shelf. Opened for the holidays.",
    "Personalized gifts",
    "The shop opened on November 20 for a reason: the gift season. Personalized gifts are a specialty — and everything made in the shop makes the best kind of wrapped thing.",
    [("gift", "Made by the gift-giver", "A poured candle or built charm bracelet beats another candle that nobody lights.", "c1"),
     ("gift", "Made for the recipient", "Their name, their joke, their scent — customized in the shop while you wait.", "c2"),
     ("gift", "Made while you shop", "Shelf items too: candles, jewelry, perfume, embroidered pieces, ready now.", "c3")],
    ["Decide the person, not the present.", "Come in — make it here or have it personalized in front of you.",
     "Box it up at the shop.", "Deliver it. They already know it meant something."],
    "One rule for the busy weeks: email the shop before you come with your name list, and the personalized pieces will be moving before you park.",
    [("charm-bar-permanent-jewelry-fort-dodge-ia", "Charm bar &amp; jewelry", "The gift they build themselves — hardest to forget."),
     ("custom-perfume-fort-dodge-ia", "Custom perfume", "For the person who owns one signature scent."),
     ("classes-fort-dodge-ia", "Classes &amp; workshops", "Gift an evening: a class night at the shop.")],
    "Personalized gifts", "Personalized gifts at Market House")

pages["/workshop-rentals-fort-dodge-ia"] = svc(
    "/workshop-rentals-fort-dodge-ia",
    "The Workshop — Rentable Party Room &amp; Event Space — Market House, Fort Dodge, Iowa",
    "The Workshop at Market House in Fort Dodge is a rentable party room with a kitchen — book it for birthdays, craft nights, showers and group parties.",
    "The Workshop",
    "&ldquo;The Workshop is a rentalable party room!&rdquo; — that&rsquo;s the shop&rsquo;s own announcement. It has a kitchen, it books out, and it&rsquo;s sitting right on S 25th Street waiting for your party.",
    [("workshop", "Birthdays &amp; parties", "The room, the making station, the party — one place, one booking.", "c3"),
     ("workshop", "Craft parties", "Everyone at the party makes something — jewelry, candles, hats — and takes it home.", "c1"),
     ("workshop", "Groups of any kind", "Showers, team nights, book clubs with opinions — the space flexes.", "c2")],
    ["Email us the date and the head count.", "We set the room for your group.",
     "Bring the food — the kitchen&rsquo;s there, and the room&rsquo;s yours.", "Everyone leaves holding something they made."],
    "The Workshop is booked out on popular weekend dates — two to three weeks of notice is the smart move, and holiday-season dates go first. Holiday hours and open evenings are posted on the shop&rsquo;s Facebook page.",
    [("classes-fort-dodge-ia", "Classes &amp; workshops", "Not a party? Book a class night instead."),
     ("hat-tote-customization-fort-dodge-ia", "Hat &amp; tote customization", "Party favors that aren&rsquo;t plastic."),
     ("charm-bar-permanent-jewelry-fort-dodge-ia", "Charm bar &amp; jewelry", "The making station your guests will line up for.")],
    "Event space rental", "The Workshop at Market House")

pages["/classes-fort-dodge-ia"] = svc(
    "/classes-fort-dodge-ia",
    "Classes &amp; Workshops — Market House, Fort Dodge, Iowa",
    "Classes and workshops at Market House in Fort Dodge — class nights, seasonal offerings and group bookings, hosted in the shop and in The Workshop.",
    "Classes &amp; workshops",
    "Classes and workshops are part of what Market House is for. Upcoming class dates go up on the shop&rsquo;s Facebook page — and any group can book its own session anytime.",
    [("class", "Class nights", "Scheduled sessions at the shop — dates and times are posted on Facebook.", "c4"),
     ("class", "Seasonal specialties", "The fall/winter bar is candles, hats, jewelry and perfume — classes follow the season.", "c2"),
     ("class", "Book your own group", "Friends, coworkers, a club: email the count and a date, and the class is yours.", "c1")],
    ["Watch the shop&rsquo;s Facebook for posted class dates.", "Or email us straight away with your group and a date.",
     "We confirm what&rsquo;s doable and what it costs.", "Come make something."],
    "Classes sell their seats the way parties book their rooms — early. If a posted date is the one, don&rsquo;t sit on it. Groups of kids, teens or grown-ups all work; tell us who&rsquo;s coming.",
    [("workshop-rentals-fort-dodge-ia", "The Workshop", "The same making, in a room booked just for you."),
     ("candle-making-fort-dodge-ia", "Candle making", "What a lot of these classes are about."),
     ("custom-perfume-fort-dodge-ia", "Custom perfume", "Or scent, worn instead of burned.")],
    "Classes &amp; workshops", "Classes and workshops at Market House")

# ============================================================ CONTACT
faq = [
    ("Where exactly is Market House?",
     "At 320 S 25th Street in Fort Dodge, Iowa (50501) — the new storefront one door down from Perfect Fitz, the boutique next to us. <a href=\"" + DIRS + "\">Directions</a> and <a href=\"" + FB + "\" rel=\"noopener\">Facebook</a>."),
    ("When are you open?",
     "Hours go up on the shop&rsquo;s <a href=\"" + FB + "\" rel=\"noopener\">Facebook page</a> each week — holiday hours included. We post them there so you always get the current word before you drive over."),
    ("How do I book The Workshop?",
     "Email <a href=\"mailto:" + EMAIL + "\">" + EMAIL + "</a> with your date and rough head count — The Workshop is our rentable party room, kitchen included. Popular weekend dates book a few weeks out, and holiday dates go first."),
    ("What do the experiences cost?",
     "It depends on what you&rsquo;re making — jewelry, candles, perfume, customized hats, totes and apparel all price differently. Email <a href=\"mailto:" + EMAIL + "\">" + EMAIL + "</a> or ask at the shop and you&rsquo;ll get real numbers before you decide."),
    ("Can I just show up?",
     "The shop is open during its posted hours and you&rsquo;re welcome to browse and shop anything on the shelves. For making experiences and custom work, a quick email first saves everyone a wait."),
]
faq_html = "".join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)
import re as _re
def _plain(s):
    s = _re.sub(r"<[^>]+>", "", s)
    for ent, ch in (("&rsquo;", "\u2019"), ("&mdash;", "\u2014"), ("&amp;", "&"), ("&ldquo;", "\u201c"), ("&rdquo;", "\u201d")):
        s = s.replace(ent, ch)
    return s
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}}
                         for q, a in faq]}

contact_body = (
    '<section class="pageband"><div class="wrap">'
    '<p class="kick">Contact</p><h1>Talk to the shop.</h1>'
    '<p class="bandsub">Email is fastest and it goes straight to Market House. Fill out the form and '
    'it lands in the same place. For this week&rsquo;s hours, check the shop&rsquo;s Facebook page.</p>'
    '</div></section>'
    '<section class="block"><div class="wrap"><div class="formgrid">'
    '<form class="cform" method="post" action="/contact">'
    '<label for="f-name">Name <span class="req">*</span></label>'
    '<input id="f-name" name="name" type="text" autocomplete="name" required>'
    '<label for="f-email">Email <span class="req">*</span></label>'
    '<input id="f-email" name="email" type="email" autocomplete="email" required>'
    '<label for="f-phone">Phone (optional — if you&rsquo;d rather talk)</label>'
    '<input id="f-phone" name="phone" type="tel" autocomplete="tel">'
    '<label for="f-message">What&rsquo;s up? <span class="req">*</span></label>'
    '<textarea id="f-message" name="message" required placeholder="Workshop date + head count, a class you&rsquo;re eyeing, a custom order&hellip;"></textarea>'
    '<button class="btn big" type="submit">Send it</button>'
    '</form>'
    '<div class="sidecards">'
    '<div class="infocard"><h3>Email</h3><p class="bigline"><a href="mailto:' + EMAIL + '">' + EMAIL + '</a></p>'
    '<p>The shop&rsquo;s own inbox — published on our Facebook page.</p></div>'
    '<div class="infocard"><h3>Walk in</h3><address>320 S 25th Street<br>Fort Dodge, IA 50501</address>'
    '<p><a href="' + DIRS + '">Get directions</a> — next door to Perfect Fitz.</p></div>'
    '<div class="infocard"><h3>Hours live on Facebook</h3><p>Open hours, holiday hours and upcoming '
    f'class dates are posted on <a href="{FB}" rel="noopener">the shop&rsquo;s Facebook page</a>.</p></div>'
    '<div class="mapcell small"><iframe src="' + MAPURL + '" title="Map: Market House, 320 S 25th St, Fort Dodge, Iowa" loading="eager" allowfullscreen referrerpolicy="no-referrer-when-downgrade"></iframe></div>'
    '</div></div></div></section>'
    '<section class="block alt"><div class="wrap"><div class="prose">'
    '<p class="kick">Common questions</p><h2>Asked a lot, answered plainly.</h2>' + faq_html +
    '<p class="mini">Anything this page gets wrong because something changed at the shop — the Facebook page wins, and an email telling us fixes the site.</p>'
    '</div></div></section>')
contact_ld = [faq_ld, bc_ld("/contact", "Contact")]
pages["/contact"] = page("/contact", "Contact Market House — Email, Directions &amp; Hours, Fort Dodge, Iowa",
                         "Contact Market House in Fort Dodge: email info@fdmarkethouse.com, walk in at 320 S 25th St (next door to Perfect Fitz), or use the form. Hours are posted on the shop's Facebook page.",
                         header("/contact") + crumbs([("/", "Market House"), ("/contact", "Contact")]) + contact_body, contact_ld)

# ============================================================ PRIVACY
privacy_body = (
    '<section class="pageband"><div class="wrap">'
    '<p class="kick">Privacy</p><h1>Small shop, small footprint.</h1>'
    '<p class="bandsub">No ad trackers, no cookies, no third-party scripts — this site runs on plain pages '
    'and a contact form. Here is exactly what it does.</p></div></section>'
    '<section class="block"><div class="wrap"><div class="prose">'
    '<h2>What we collect</h2>'
    '<p>The contact form asks for your name, email, an optional phone number, and your message. That '
    'information is sent straight to the shop&rsquo;s inbox so the right people can answer you. Nothing '
    'is sold, rented, or forwarded to anyone else.</p>'
    '<h2>Server logs</h2>'
    '<p>The web server that runs this site keeps basic visit logs — page addresses, rough browser type, '
    'and timestamps — used only to understand which pages get read and to keep the site running well. '
    'Logs roll off on their own.</p>'
    '<h2>Cookies</h2>'
    '<p>This site sets no cookies of its own and runs no third-party analytics or advertising scripts. '
    'The map on the contact page is a Google Maps embed; while you&rsquo;re looking at the map, Google may '
    'use its own cookies under Google&rsquo;s own privacy policy.</p>'
    '<h2>Your choices</h2>'
    '<p>Email <a href="mailto:' + EMAIL + '">' + EMAIL + '</a> any time to ask what we hold about you or to ask us '
    'to delete it — if you wrote to us through the form, we&rsquo;ll clear it out.</p>'
    '<h2>Changes</h2>'
    '<p>If this page changes, the new version lives at this address, and this line holds the latest '
    'date: last updated November 26, 2026.</p>'
    '</div></div></section>')
pages["/privacy"] = page("/privacy", "Privacy Policy — Market House, Fort Dodge, Iowa",
                         "Privacy for the Market House site in Fort Dodge: no cookies, no ad trackers, a contact form that goes to the shop's inbox, and basic server logs.",
                         header("/privacy") + crumbs([("/", "Market House"), ("/privacy", "Privacy")]) + privacy_body,
                         [bc_ld("/privacy", "Privacy")])

# ============================================================ 404 + THANKS (utility)
utility404 = (
    '<section class="pageband"><div class="wrap"><p class="kick">404</p>'
    '<h1>That page isn&rsquo;t here.</h1>'
    '<p class="bandsub">The shop is still at 320 S 25th Street — this link just went missing.</p>'
    '<div class="heract"><a class="btn big" href="/">Home</a>'
    '<a class="btn big ghostink" href="/experiences">Experiences</a>'
    '<a class="btn big ghostink" href="/contact">Contact</a></div></div></section>')
pages["/404"] = page("/404", "Page not found — Market House, Fort Dodge, Iowa",
                     "This page isn't on the Market House site — start from the home page or see the experiences hub.",
                     header("/404") + utility404, ())

thanks_body = (
    '<section class="pageband"><div class="wrap"><p class="kick">Message sent</p>'
    '<h1>Your note is in the shop&rsquo;s inbox.</h1>'
    '<p class="bandsub">We&rsquo;ll get back to you soon. For anything time-sensitive — like a Workshop '
    'date — email <a href="mailto:' + EMAIL + '">' + EMAIL + '</a> any time too.</p>'
    '<div class="heract"><a class="btn big" href="/">Back to the shop</a>'
    '<a class="btn big ghostink" href="/experiences">Browse experiences</a></div></div></section>')
pages["/thanks"] = page("/thanks", "Message sent — Market House, Fort Dodge, Iowa",
                        "Thanks for reaching out — your message is on its way to Market House in Fort Dodge.",
                        header("/thanks") + thanks_body, (), with_og=False)
# thanks/404 still carry OG per gate (utility exempt but harmless) — keep simple: set with_og default kept for 404.

# ============================================================ WRITE
os.makedirs(PUBLIC, exist_ok=True)
for p, html in pages.items():
    fname = "index.html" if p == "/" else p[1:] + ".html"
    open(os.path.join(PUBLIC, fname), "w", encoding="utf-8").write(html)

order = ["/", "/experiences", "/charm-bar-permanent-jewelry-fort-dodge-ia",
         "/candle-making-fort-dodge-ia", "/custom-perfume-fort-dodge-ia",
         "/hat-tote-customization-fort-dodge-ia", "/embroidered-apparel-fort-dodge-ia",
         "/personalized-gifts-fort-dodge-ia", "/workshop-rentals-fort-dodge-ia",
         "/classes-fort-dodge-ia", "/contact", "/privacy"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for pp in order:
    loc = ORIGIN + ("/" if pp == "/" else pp)
    sm += "<url><loc>" + loc + "</loc><lastmod>2026-11-26</lastmod></url>\n"
sm += "</urlset>\n"
open(os.path.join(PUBLIC, "sitemap.xml"), "w", encoding="utf-8").write(sm)
open(os.path.join(PUBLIC, "robots.txt"), "w", encoding="utf-8").write(
    "User-agent: *\nDisallow: /thanks\nDisallow: /404\n\nSitemap: " + ORIGIN + "/sitemap.xml\n")

# canonical open-pixel asset (S3 funnel gate t_1b46c7ae)
src_pixel = "/Users/rleon/sites/marisols-bakery-cafe/public/pixel.gif"
if os.path.exists(src_pixel):
    shutil.copy(src_pixel, os.path.join(PUBLIC, "pixel.gif"))
want = "693d949d8c3fdc7fd4ace7c340b5f177a9f0c5be7bafee8bc93a7d88b7523d75"
h = hashlib.sha256(open(os.path.join(PUBLIC, "pixel.gif"), "rb").read()).hexdigest()
assert h == want, "pixel.gif bytes wrong: " + h

n = len([f for f in os.listdir(PUBLIC) if f.endswith(".html")])
print(f"wrote {n} html pages + sitemap + robots + pixel to {PUBLIC}")
