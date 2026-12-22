# -*- coding: utf-8 -*-
"""
Build the rice husk chopping board vertical site.
WARM editorial theme. Single source of truth for DOMAIN / brand / contact / IMAGES.

CHANGE-ONCE:
  DOMAIN   - final domain
  IMAGES   - photo slots. To swap a photo: either overwrite the file at the
             mapped path (same filename), or change the value here and re-run.
Run: python build_site.py
"""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))

# ===== CHANGE-ONCE CONSTANTS =====
DOMAIN = "ricehuskchoppingboard.com"          # <-- final domain goes here
WWW = "https://www." + DOMAIN + "/"
BRAND = "Kaixin"
BRAND_SUB = "RICE HUSK CHOPPING BOARDS"
COMPANY = "Shenyang Kaixin Technology Co., Ltd."
WA = "https://wa.me/8615940240352"
WA_NUMBER = "+86 159 4024 0352"
EMAIL = "alina@kaixinkeji.cn"
ADDRESS = ("Room 1709, Building B20, No.858-20 Shangshengou Village, "
           "Hunnan District, Shenyang City, Liaoning Province, P.R.China")
WEB3FORMS_KEY = "ceeee624-45c7-4edd-93eb-5f4cee63b54a"
# ================================

# ===== CENTRAL IMAGE SLOTS =====
# Every photo on the site resolves through this map. Two ways to swap:
#   1) overwrite the mapped file on disk with your own photo (same filename)
#   2) change the mapped filename here and re-run this script
# Values are relative to the site root (no leading slash).
IMAGES = {
    "hero":         "assets/img/warm/hero.jpg",            # full-bleed homepage hero
    "story":        "assets/img/warm/story-board.jpg",     # arched story image
    "story_home":   "assets/img/warm/story-board-269.jpg", # homepage story: user-supplied 269.png (local crop, no English title)
    "prep_tomato":  "assets/img/warm/prep-tomato.png",     # chopping scene, tomato
    "prep_cucumber":"assets/img/warm/prep-cucumber.png",   # chopping scene, cucumber
    "prep_close":   "assets/img/warm/prep-close.png",      # close prep scene
    "prep_pink":    "assets/img/warm/prep-pink.png",       # pink board scene
    "prep_purple":  "assets/img/warm/prep-purple.png",     # purple board scene
    "grip":         "assets/img/warm/feature-grip.png",    # anti-slip grip feature
    "moulded":      "assets/img/warm/feature-moulded.png", # one-piece moulded feature
    "texture":      "assets/img/warm/feature-texture.png", # honeycomb texture feature
    "care":         "assets/img/warm/feature-care.png",    # care / dishwasher feature
    "dishwasher":   "assets/img/warm/dishwasher-249.jpg",  # dishwasher-safe care band: user-supplied 249.png (local crop, no English title)
    "rinse":        "assets/img/warm/rinse-clean.jpg",     # quick-rinse care band: user-supplied Hea8a147...png (local crop, no English/icons)
    "hang":         "assets/img/warm/hang-199.jpg",        # hanging-hole storage band: user-supplied 199.png (local crop, no English title)
    "texture_close":"assets/img/warm/texture-closeup.png", # texture close-up
    "feature_round":     "assets/img/warm/feature-round.jpg",     # rounded corners + groove edge
    "feature_hole":      "assets/img/warm/feature-hole.jpg",      # hanging hole detail
    "feature_honeycomb": "assets/img/warm/feature-honeycomb.jpg", # honeycomb surface detail
    "material":     "assets/img/warm/material.jpg",        # rice husk material (PNG->JPEG web optimisation, no visual change)
    "factory_machines": "assets/img/warm/factory-machines.png", # factory production machines (no text)
    "custom_dimensions": "assets/img/warm/custom-dimensions.jpg", # custom-grid size chart
    "custom_factory":    "assets/img/warm/custom-factory.jpg",    # custom-grid factory shot
    "colours7":     "assets/img/warm/colours-7.png",       # four colour range (wide)
    "colours4":     "assets/img/warm/colours-4.jpg",       # four colour range (PNG->JPEG web optimisation, no visual change)
    "colours_home": "assets/img/warm/colours-snow-red.jpg", # homepage colours split: user-supplied real photo (local crop)
    "colours_gold": "assets/img/warm/colours-snow-gold.jpg", # real photo: single warm-tone board
    "colours_sage": "assets/img/warm/colours-snow-sage.jpg", # real photo: two green-tone boards
    "lifestyle1":   "assets/img/warm/lifestyle-sushi.jpg", # lifestyle scene
    "lifestyle2":   "assets/img/warm/lifestyle-sandwich.jpg",
    "oem":          "assets/img/warm/oem.png",             # OEM / customisation
    "custom_prep":  "assets/img/warm/custom-everyday-prep.png",  # customisation page: everyday prep (147.png, with slogan)
    "custom_clean": "assets/img/warm/custom-easy-clean.png",     # customisation page: easy to clean (42.png, with slogan)
    # product-card thumbnails (dedicated slots so swaps don't affect other sections)
    "card_natural": "assets/img/warm/cards/card-natural.jpg",
    "card_colour":  "assets/img/warm/cards/card-colour.jpg",
    "card_ring":    "assets/img/warm/cards/card-ring.jpg",
    "card_dots":    "assets/img/warm/cards/card-dots.jpg",
}
LOGO = "assets/img/logo/logo.png"

WA_PRESET_NATURAL = ("https://wa.me/8615940240352?text=Hi%2C%20I%27m%20interested%20in%20the%20"
    "natural%20rice%20husk%20chopping%20board.%20Could%20you%20send%20me%20the%20spec%20sheet%2C%20"
    "MOQ%20and%20sample%20photos%3F")
WA_PRESET_COLOUR = ("https://wa.me/8615940240352?text=Hi%2C%20I%27m%20looking%20at%20the%20"
    "coloured%20rice%20husk%20chopping%20boards%20with%20custom%20Pantone%20colours.%20"
    "What%20is%20the%20MOQ%20and%20the%20sample%20lead%20time%3F")
WA_PRESET_WHOLESALE = ("https://wa.me/8615940240352?text=Hi%2C%20I%27m%20sourcing%20rice%20husk%20"
    "chopping%20boards%20for%20the%20UK%20market.%20Could%20you%20send%20your%20price%20list%20"
    "and%20carton%20details%3F")

def org_schema():
    return {
        "@context": "https://schema.org", "@type": "Organization",
        "name": COMPANY, "url": WWW,
        "logo": WWW + LOGO,
        "description": "Specialist manufacturer of rice husk chopping boards. Natural, coloured and anti-slip boards with custom Pantone colours and OEM packaging.",
        "address": {"@type": "PostalAddress",
            "streetAddress": "Room 1709, Building B20, No.858-20 Shangshengou Village, Hunnan District",
            "addressLocality": "Shenyang", "addressRegion": "Liaoning", "addressCountry": "CN"},
        "contactPoint": {"@type": "ContactPoint", "telephone": "+86-159-4024-0352",
            "contactType": "sales", "availableLanguage": ["English", "Chinese"]}
    }

def web_schema(name, url, desc):
    return {"@context": "https://schema.org", "@type": "WebPage",
            "name": name, "url": url, "description": desc,
            "publisher": org_schema()}

def article_schema(name, url, desc, date="2026-11-18"):
    return {"@context": "https://schema.org", "@type": "Article",
            "headline": name, "url": url, "description": desc,
            "datePublished": date, "dateModified": date,
            "publisher": org_schema()}

def breadcrumb(crumbs):
    items = []
    for i, (name, path) in enumerate(crumbs, 1):
        items.append({"@type": "ListItem", "position": i, "name": name,
                      "item": WWW + path if path else WWW})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}

def product_schema(name, desc, url, images, props):
    """B2B: no offers / price / aggregateRating / sku (per project plan)."""
    return {
        "@context": "https://schema.org", "@type": "Product",
        "name": name, "description": desc, "url": url,
        "image": [WWW + i for i in images],
        "material": "Rice husk fibre + food-grade starch binder",
        "brand": {"@type": "Brand", "name": BRAND},
        "manufacturer": org_schema(),
        "countryOfOrigin": {"@type": "Country", "name": "China"},
        "additionalProperty": props
    }

def prop(name, value):
    return {"@type": "PropertyValue", "name": name, "value": value}

# ===== SHARED TEMPLATE =====
TEMPLATE = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>__TITLE__</title>
<meta name="description" content="__DESC__">
<meta name="keywords" content="__KW__">
<meta property="og:title" content="__TITLE__">
<meta property="og:description" content="__DESC__">
<meta property="og:type" content="website">
<meta property="og:url" content="__CANON__">
<meta property="og:image" content="__OGIMG__">
<link rel="canonical" href="__CANON__">
<link rel="icon" href="__D__favicon-32x32.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="__D__assets/css/style.css">
<script type="application/ld+json">
__SCHEMA__
</script>
</head>
<body>
__HEADER__
__BODY__
__FOOTER__
<a class="wa-float" href="__WA__" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">
<svg viewBox="0 0 24 24"><path d="M12.04 2C6.5 2 2.1 6.4 2.1 11.95c0 1.75.46 3.46 1.33 4.96L2 22l5.24-1.37a9.94 9.94 0 0 0 4.8 1.22h.01c5.54 0 10.05-4.4 10.05-9.95C22.1 6.4 17.59 2 12.04 2zm0 18.16a8.3 8.3 0 0 1-4.23-1.16l-.3-.18-3.11.81.83-3.03-.2-.31a8.28 8.28 0 0 1-1.28-4.42c0-4.58 3.73-8.3 8.32-8.3 2.22 0 4.31.87 5.88 2.44a8.25 8.25 0 0 1 2.44 5.87c0 4.58-3.73 8.28-8.34 8.28zm4.55-6.2c-.25-.13-1.48-.73-1.71-.81-.23-.08-.39-.13-.56.13-.17.25-.64.81-.78.98-.14.17-.29.19-.53.06-.25-.13-1.05-.39-2-1.24-.74-1.22-1.66-1.36-1.9-.14-.24-.15-.52-.01-.71.12-.18.53-.62.65-.83.12-.22.08-.4.02-.53-.06-.13-.56-1.34-.76-1.84-.2-.48-.4-.42-.56-.43h-.48c-.17 0-.44.06-.67.32-.23.25-.88.87-.88 2.12s.9 2.46 1.03 2.63c.13.17 1.77 2.7 4.29 3.79.6.26 1.06.41 1.43.53.6.19 1.14.16 1.57.1.48-.07 1.48-.6 1.69-1.19.21-.58.21-1.08.15-1.19-.06-.1-.23-.16-.48-.29z"/></svg>
</a>
<script src="__D__assets/js/main.js"></script>
</body>
</html>
"""

def build(title, desc, kw, canon_path, schema, body, depth=0, og_slot="hero"):
    d = "../" if depth else ""
    out = (TEMPLATE
        .replace("__TITLE__", title)
        .replace("__DESC__", desc)
        .replace("__KW__", kw)
        .replace("__CANON__", WWW + canon_path)
        .replace("__OGIMG__", WWW + IMAGES[og_slot])
        .replace("__SCHEMA__", json.dumps(schema, ensure_ascii=False, indent=2))
        .replace("__HEADER__", HEADER(d))
        .replace("__BODY__", body)
        .replace("__FOOTER__", FOOTER(d))
        .replace("__D__", d)
        .replace("__WA__", WA))
    # resolve image slots -> depth-aware paths
    for k, v in IMAGES.items():
        out = out.replace("{{IMG:%s}}" % k, d + v)
    return out

def HEADER(d):
    return """<nav class="nav">
  <a class="brand" href="__D__index.html"><span class="leaf"></span>KAIXIN<small>__SUB__</small></a>
  <div class="navlinks">
    <a href="__D__index.html">Home</a>
    <a href="__D__index.html#boards">The Board</a>
    <a href="__D__index.html#colours">Colours</a>
    <a href="__D__index.html#guides">Buying Guides</a>
    <a href="__D__blog/index.html">Blog</a>
    <a href="__D__customisation.html">Customisation</a>
    <a href="__D__factory.html">Factory</a>
  </div>
  <div class="nav-cta"><a href="__D__contact.html">Send Inquiry</a></div>
  <button class="menu-toggle" aria-label="menu" onclick="this.parentNode.classList.toggle('open')">&#9776;</button>
  <div class="mobile-menu">
    <a href="__D__index.html">Home</a>
    <a href="__D__index.html#boards">The Board</a>
    <a href="__D__index.html#colours">Colours</a>
    <a href="__D__index.html#guides">Buying Guides</a>
    <a href="__D__blog/index.html">Blog</a>
    <a href="__D__customisation.html">Customisation</a>
    <a href="__D__factory.html">Factory</a>
    <a href="__D__contact.html">Send Inquiry</a>
  </div>
</nav>""".replace("__D__", d).replace("__SUB__", BRAND_SUB)

def FOOTER(d):
    y = """<footer>
  <div class="container foot-grid">
    <div class="foot-brand"><span class="brand"><span class="leaf"></span>KAIXIN</span>
      <p>__COMPANY__ &mdash; a specialist manufacturer of rice husk chopping boards. Natural, coloured and anti-slip boards for retail brands and kitchenware distributors worldwide.</p></div>
    <div><h4>Boards</h4>
      <a href="__D__products/natural-rice-husk-chopping-board.html">Natural Board</a>
      <a href="__D__products/coloured-rice-husk-chopping-board.html">Coloured / Pantone</a>
      <a href="__D__products/silicone-ring-chopping-board.html">Silicone Ring</a>
      <a href="__D__products/silicone-dots-chopping-board.html">Anti-Slip Dots</a>
    </div>
    <div><h4>Company</h4>
      <a href="__D__customisation.html">Customisation</a>
      <a href="__D__factory.html">Factory &amp; Capacity</a>
      <a href="__D__index.html#guides">Buying Guides</a>
      <a href="__D__blog/index.html">Blog</a>
      <a href="__D__contact.html">Contact</a>
    </div>
    <div><h4>Get in Touch</h4>
      <div class="info-item"><span class="ic">&#128205;</span><div><b>Address</b><span>__ADDRESS__</span></div></div>
      <div class="info-item"><span class="ic">&#128172;</span><div><b>WhatsApp</b><a href="__WA__" target="_blank" rel="noopener">__WAN__</a></div></div>
      <div class="info-item"><span class="ic">&#9993;</span><div><b>Email</b><a href="mailto:__EMAIL__">__EMAIL__</a></div></div>
    </div>
  </div>
  <div class="container foot-bottom"><span>&copy; 2016&ndash;2026 __COMPANY__. All rights reserved.</span><span>Specialist Rice Husk Chopping Board Manufacturer</span></div>
</footer>"""
    return (y.replace("__D__", d).replace("__COMPANY__", COMPANY)
             .replace("__ADDRESS__", ADDRESS).replace("__WA__", WA)
             .replace("__WAN__", WA_NUMBER).replace("__EMAIL__", EMAIL))

def cta(header, text, buttons, d=""):
    """buttons = list of (label, href, style-class). Local hrefs get depth prefix."""
    bs = ""
    for label, href, cls in buttons:
        if href.startswith("./"):
            href = href[2:]  # same-directory link: no depth prefix
        elif not href.startswith(("http", "mailto:", "#")):
            href = d + href
        bs += '<a class="%s" href="%s">%s</a> ' % (cls, href, label)
    return """<section class="cta-band"><div class="container"><h2>%s</h2><p>%s</p><div class="hero-btns">%s</div></div></section>""" % (header, text, bs)

def finalcta(header, text, btn_label, btn_href, d=""):
    if not btn_href.startswith(("http", "mailto:", "#")):
        btn_href = d + btn_href
    return """<section class="finalcta"><div class="container"><h2>%s</h2><p>%s</p><a class="btn light" href="%s">%s</a></div></section>""" % (header, text, btn_href, btn_label)

PAGES = []

# ============ 1. HOME ============
home_body = """
<header class="hero">
  <img class="hero-bg" src="{{IMG:hero}}" alt="Rice husk chopping board with fresh ingredients in a warm kitchen">
  <div class="hero-shade"></div>
  <div class="hero-inner">
    <span class="eyebrow">Colour-Coded Rice Husk Boards &middot; For UK Kitchens</span>
    <h1>Colour-coded prep,<br>made <span class="warm">natural.</span></h1>
    <p>Build a kitchen that works in colour. Our coloured rice husk chopping boards can be made to your Pantone reference, in a soft palette that suits modern foodservice and retail ranges. BPA-free, plastic-free and reusable &mdash; with SGS-tested food-contact material.</p>
    <div class="hero-btns">
      <a class="btn light" href="products/coloured-rice-husk-chopping-board.html">Explore Coloured Boards</a>
      <a class="btn ghost on-dark" href="contact.html">Send an Inquiry</a>
    </div>
    <div class="hero-stats">
      <div><b>2016</b><span>Established</span></div>
      <div><b>5,000 m&sup2;</b><span>Own Facility</span></div>
      <div><b>20+</b><span>Moulding Presses</span></div>
      <div><b>500 pcs</b><span>MOQ per Colour / Size</span></div>
    </div>
  </div>
</header>

<section class="story" id="boards">
  <div class="story-txt">
    <div class="kicker">A Board With a Story</div>
    <h2>The heart of a <em>home kitchen.</em></h2>
    <p>Every meal begins on a board. Ours is shaped from rice husk fibre &mdash; the humble outer shell of the rice grain &mdash; blended with a food-grade starch binder for a surface that's warm to the touch, kind to your blades, and quietly kind to the planet.</p>
    <p>The soft honeycomb texture grips as you chop, the raised groove keeps juices where they belong, and the gentle colours settle beautifully into any kitchen.</p>
    <div class="sig">Designed for the everyday moments that matter.</div>
  </div>
  <div class="story-img"><img src="{{IMG:story_home}}" alt="Rice husk chopping board with fresh vegetables on a kitchen worktop"></div>
</section>

<section class="promise">
  <div><div class="num">BPA</div><div class="lbl">Free &amp; Plastic Free</div></div>
  <div><div class="num">120&deg;C</div><div class="lbl">Dishwasher Safe</div></div>
  <div><div class="num">15+</div><div class="lbl">Years of Craft</div></div>
  <div><div class="num">OEM</div><div class="lbl">Colour &middot; Size &middot; Logo</div></div>
</section>

<section class="sec" id="range" style="background:var(--white)"><div class="container">
  <div class="sec-head"><div class="kicker">The Range</div><h2>One material,<br><em>colour-coded four ways.</em></h2>
  <p class="sec-sub">Coloured boards lead the range &mdash; made to your Pantone reference for colour-coded kitchens and own-label lines. Natural, silicone-ring and anti-slip dots boards are pressed from the same rice husk fibre, so the whole family stays consistent.</p></div>
  <div class="cards">
    <a class="card" href="products/coloured-rice-husk-chopping-board.html"><div class="thumb"><span class="badge">Featured Range</span><img src="{{IMG:card_colour}}" alt="Coloured rice husk chopping boards in a soft palette" loading="lazy"></div><div class="body"><h3>Coloured / Pantone Board</h3><p>Made to your Pantone reference, three sizes, juice groove and hanging hole. Built for colour-coded kitchens and own-label ranges.</p><span class="more">View details &rarr;</span></div></a>
    <a class="card" href="products/natural-rice-husk-chopping-board.html"><div class="thumb"><span class="badge">Natural Tone</span><img src="{{IMG:card_natural}}" alt="Natural rice husk chopping board with fresh orange" loading="lazy"></div><div class="body"><h3>Natural Rice Husk Board</h3><p>Two sizes, natural husk colour, a dense knife-friendly surface. The everyday board for retail and foodservice.</p><span class="more">View details &rarr;</span></div></a>
    <a class="card" href="products/silicone-ring-chopping-board.html"><div class="thumb"><span class="badge">Anti-Slip Ring</span><img src="{{IMG:card_ring}}" alt="Continuous non-slip silicone ring on the board underside" loading="lazy"></div><div class="body"><h3>Silicone Ring Board</h3><p>A continuous silicone ring on the underside grips the worktop for stable, controlled cutting.</p><span class="more">View details &rarr;</span></div></a>
    <a class="card" href="products/silicone-dots-chopping-board.html"><div class="thumb"><span class="badge">Anti-Slip Dots</span><img src="{{IMG:card_dots}}" alt="Four corner anti-slip silicone inserts on the board underside" loading="lazy"></div><div class="body"><h3>Anti-Slip Dots Board</h3><p>Four curved silicone bars at the back corners &mdash; a stable base that stays put on the worktop.</p><span class="more">View details &rarr;</span></div></a>
  </div>
</div></section>

<section class="colours" id="colours">
  <div class="cap"><div class="kicker" style="color:var(--terra-d)">Colour-Coded Kitchens</div>
    <h2>A soft palette,<br>made <em>your</em> way.</h2>
    <p>Warm terracotta, deep red, soft sage and natural husk tones &mdash; pick from our palette, or have boards made to your Pantone reference for a colour-coded kitchen. Colours are checked under controlled light so every board in one order stays consistent. As rice husk is a natural material, tone can vary a little between batches.</p>
    <a class="btn" href="customisation.html" style="margin-top:22px">Explore Colours</a>
  </div>
  <div class="pic"><img src="{{IMG:colours_home}}" alt="Coloured rice husk chopping boards in warm and red tones" loading="lazy"></div>
</section>

<section class="band"><div class="band-img"><img src="{{IMG:rinse}}" alt="Rinsing a rice husk chopping board under running water" loading="lazy"></div>
  <div class="band-txt"><div class="kicker">Easy to Clean</div>
    <h3>A quick rinse.<br>Nothing clings.</h3>
    <p>Rice husk fibre presses into a dense, non-porous surface, so leftovers lift away under running water. No soaking, no scrubbing, no special oils &mdash; just a clean board ready for the next job.</p>
    <ul><li>Rinses clean in seconds</li><li>No seasoning or special oils needed</li><li>Raised groove keeps juices off the worktop</li></ul>
  </div></section>

<section class="band right tint"><div class="band-img"><img src="{{IMG:dishwasher}}" alt="Rice husk chopping board placed in a dishwasher rack" loading="lazy"></div>
  <div class="band-txt"><div class="kicker">Easy to Care For</div>
    <h3>Into the dishwasher.<br>Out ready for tomorrow.</h3>
    <p>Busy kitchens need boards that keep up. Our rice husk boards are dishwasher safe up to 120&deg;C, so a quick cycle is all it takes &mdash; no special oils, no fussy hand wash, no warping.</p>
    <ul><li>Dishwasher safe up to 120&deg;C</li><li>Non-porous surface resists stains and odours</li><li>Dries quickly and stays flat</li></ul>
  </div></section>

<section class="band"><div class="band-img"><img src="{{IMG:hang}}" alt="Rice husk chopping board hanging from a kitchen hook" loading="lazy"></div>
  <div class="band-txt"><div class="kicker">Easy to Store</div>
    <h3>Hang it up.<br>Let it dry.</h3>
    <p>The integrated hanging hole fits a standard kitchen hook, so the board lives on the wall instead of taking over the worktop. It dries flat and stays within reach between meals.</p>
    <ul><li>Fits standard kitchen hooks</li><li>Dries flat and keeps its shape</li><li>Slim profile stores neatly</li></ul>
  </div></section>

<section class="quote"><div class="mark">&ldquo;</div>
  <q>Simple, warm, and made to be used every single day &mdash; a board that feels at home in the heart of the kitchen.</q>
  <div class="by">The KAIXIN Promise</div></section>

<section class="sec" id="material" style="background:var(--white)"><div class="container split">
  <div class="media"><img src="{{IMG:material}}" alt="Close-up of rice husk fibre material" loading="lazy"></div>
  <div><div class="kicker">From Rice Husk, Not Plastic</div><h2>Good material,<br><em>honestly made.</em></h2>
    <p>Rice husk is the protective outer layer of the rice grain &mdash; an agricultural by-product once burned or discarded after harvest. We clean and mill it, blend it with a food-grade starch binder, and mould it under heat and pressure into a dense, reusable board.</p>
    <ul class="checklist"><li><span class="ck">&#10003;</span><span>Plant-based: rice husk fibre plus food-grade starch binder</span></li><li><span class="ck">&#10003;</span><span>Naturally BPA-free, plastic-free and melamine-free</span></li><li><span class="ck">&#10003;</span><span>SGS-tested for food contact</span></li><li><span class="ck">&#10003;</span><span>Reuses farm residue instead of virgin plastic or timber</span></li></ul>
    <a class="btn" href="guides/rice-husk-vs-bamboo-vs-wood-vs-plastic.html">Compare the Materials</a>
  </div></div></section>

<section class="sec" id="guides" style="background:var(--cream2)"><div class="container">
  <div class="sec-head"><div class="kicker">Buying Guides</div><h2>Decide with <em>confidence.</em></h2></div>
  <div class="cards">
    <a class="card" href="guides/rice-husk-vs-bamboo-vs-wood-vs-plastic.html"><div class="thumb"><img src="{{IMG:feature_round}}" alt="Rounded corners and raised juice groove on a rice husk board" loading="lazy"></div><div class="body"><h3>Rice Husk vs Bamboo vs Wood vs Plastic</h3><p>How the four materials compare on hygiene, knife wear, care and end of life.</p><span class="more">Read the guide &rarr;</span></div></a>
    <a class="card" href="guides/chopping-board-vs-cutting-board.html"><div class="thumb"><img src="{{IMG:feature_hole}}" alt="Integrated hanging hole on a rice husk chopping board" loading="lazy"></div><div class="body"><h3>Chopping Board vs Cutting Board</h3><p>Why the words matter for UK, Australian and New Zealand listings.</p><span class="more">Read the guide &rarr;</span></div></a>
    <a class="card" href="factory.html"><div class="thumb"><img src="{{IMG:feature_honeycomb}}" alt="Manufacturing presses on our factory floor" loading="lazy"></div><div class="body"><h3>Inside Our Factory</h3><p>5,000 m&sup2;, 50+ staff and 20+ presses. See how a board is made.</p><span class="more">Visit the plant &rarr;</span></div></a>
  </div>
</div></section>

<section class="custom"><div class="container"><h2>Yours, down to the detail.</h2>
  <div class="sub">Custom colour &middot; Custom size &middot; Your logo &mdash; made for your brand</div>
  <div class="custom-grid">
    <div class="c"><img src="{{IMG:colours4}}" alt="Custom colour options" loading="lazy"><div class="t">Custom Colours</div></div>
    <div class="c"><img src="{{IMG:custom_dimensions}}" alt="Two rice husk board sizes with dimensions" loading="lazy"><div class="t">Custom Sizes</div></div>
    <div class="c"><img src="{{IMG:custom_factory}}" alt="Moulding presses on our production floor" loading="lazy"><div class="t">OEM / ODM</div></div>
  </div>
  <a class="btn" href="customisation.html">Talk to Us About Your Range</a>
</div></section>
""" + finalcta("Let's make something<br>warm together.",
    "Tell us your market, your colours and your brand &mdash; we'll take it from there.",
    "Send Your Inquiry", "contact.html")

PAGES.append(("index.html",
    "Coloured Rice Husk Chopping Boards | Pantone Colour-Coded | Kaixin",
    "Coloured rice husk chopping boards made to your Pantone reference for colour-coded kitchens. Soft palette, three sizes, juice groove and custom OEM packaging. Natural and anti-slip boards too. MOQ 500 pcs. SGS-tested, BPA-free.",
    "coloured rice husk chopping board, colour coded chopping boards, Pantone chopping board, coloured chopping board UK, rice husk chopping board wholesale, custom colour board OEM",
    "index.html",
    [org_schema(), web_schema("Coloured Rice Husk Chopping Boards & Pantone Colour Matching", WWW, "Specialist manufacturer of coloured and functional rice husk chopping boards for UK retail brands, foodservice and kitchenware distributors.")],
    home_body, 0, "hero"))

# ===== PRODUCT PAGE HELPER =====
def product_head(title, en, lead, hero_slot, tags, spec_rows, why, cta_wa, thumb_slots):
    d = "../"
    taghtml = "".join('<span>%s</span>' % t for t in tags)
    rows = "".join('<tr><th>%s</th><td>%s</td></tr>' % (k, v) for k, v in spec_rows)
    thumbs = ""
    for i, (slot, alt) in enumerate(thumb_slots):
        thumbs += '<img class="%s" src="{{IMG:%s}}" alt="%s" onclick="swapImg(this)" loading="lazy">' % ("active" if i == 0 else "", slot, alt)
    return """<section class="detail-sec"><div class="container">
    <div class="breadcrumb"><a href="%sindex.html">Home</a> &nbsp;/&nbsp; <a href="%sindex.html#boards">Boards</a> &nbsp;/&nbsp; %s</div>
    <div class="detail">
      <div class="gallery">
        <div class="main-img"><img src="{{IMG:%s}}" alt="%s" id="main-product-img" loading="lazy"></div>
        <div class="thumbs">%s</div>
      </div>
      <div class="detail-info">
        <h1>%s</h1>
        <p class="en">%s</p>
        <p class="lead">%s</p>
        <div class="tags">%s</div>
        <table class="spec-table">%s</table>
        <h3 style="color:var(--ink);margin-bottom:6px;font-size:18px">Why Buyers Choose This Board</h3>
        <ul class="checklist">%s</ul>
        <div class="detail-cta">
          <a class="btn" href="%scontact.html">Send Inquiry</a>
          <a class="btn ghost" href="%s" target="_blank" rel="noopener">Ask on WhatsApp</a>
        </div>
      </div>
    </div>
  </div></section>""" % (d, d, title, hero_slot, title, thumbs, title, en, lead, taghtml, rows, why, d, cta_wa)

GALLERY_JS = """<script>
function swapImg(thumb){var m=document.getElementById('main-product-img');if(m&&thumb.src){
m.src=thumb.src;m.alt=thumb.alt;document.querySelectorAll('.gallery .thumbs img').forEach(function(t){t.classList.remove('active');});thumb.classList.add('active');}}
</script>"""

# ---------- 2. NATURAL ----------
nat_body = product_head("Natural Rice Husk Chopping Board", "The everyday plant-fibre board",
    "A durable cutting board pressed from rice husk fibre and a food-grade starch binder. Its hard, fine-grained surface stands up to daily prep far better than ordinary timber, while the natural material stays odourless and easy to clean. Two sizes cover everything from a quick chop to a family roast.",
    "story",
    ["&#127807; Rice Husk Fibre", "&#128737; BPA Free", "&#128296; Knife Friendly", "&#10003; SGS Tested", "&#127979; OEM/ODM"],
    [("Material", "Rice husk fibre + 20% food-grade starch binder"),
     ("Sizes", "400 &times; 280 &times; 8.5 mm (40 &times; 28 cm) &nbsp;|&nbsp; 300 &times; 230 &times; 8.5 mm (30 &times; 23 cm)"),
     ("Weight", "1,400 g &nbsp;|&nbsp; 850 g"),
     ("Colour", "Natural rice-husk colour (custom colours available)"),
     ("Thickness", "8.5 mm standard; other thicknesses available on request"),
     ("Packaging", "Custom single-item box or kraft carton available"),
     ("Feature", "Knife-scratch resistant, non-porous, easy to clean"),
     ("Certification", "SGS-tested food-contact material; LFGB / REACH statements available")],
    "<li><span class=\"ck\">&#10003;</span><span>Two practical sizes for prep and serving</span></li>"
    "<li><span class=\"ck\">&#10003;</span><span>Dense, non-porous surface that resists deep knife marks</span></li>"
    "<li><span class=\"ck\">&#10003;</span><span>Odourless and simple to clean &mdash; hand washing, or a standard dishwasher cycle</span></li>"
    "<li><span class=\"ck\">&#10003;</span><span>No glue and no harmful additives; SGS-tested food-contact material</span></li>"
    "<li><span class=\"ck\">&#10003;</span><span>Natural husk colour, or switch to custom Pantone colours for a range</span></li>",
    WA_PRESET_NATURAL,
    [("story", "Natural board, main view"), ("prep_close", "Natural board in use"),
     ("texture_close", "Natural board surface detail"), ("lifestyle1", "Board lifestyle view")])

nat_body += """
<section class="sec" style="background:var(--white)"><div class="container">
  <div class="sec-head"><div class="kicker">Built for Daily Prep</div><h2>A board that earns<br>its place in the <em>kitchen.</em></h2>
  <p class="sec-sub">Natural does not mean basic. This board is engineered around the two things a daily board must do: stay pleasant to cut on, and stay clean.</p></div>
  <div class="split"><div><div class="kicker">Surface</div><h3>Dense, fine-grained and knife-friendly</h3>
    <p>Moulded under high temperature and pressure, the rice husk fibre forms a dense, consistent surface. It resists the deep scoring that wood takes and the grooves that soften plastic boards over time, so it stays smoother through repeated prep. The material is firm under the knife without being harsh on the blade edge.</p></div>
    <div class="media"><img src="{{IMG:texture_close}}" alt="Dense rice husk board surface" loading="lazy"></div></div>
  <div class="split"><div class="media"><img src="{{IMG:prep_tomato}}" alt="Rice husk chopping board in daily kitchen use" loading="lazy"></div>
    <div><div class="kicker">Hygiene</div><h3>Non-porous, odourless, easy to clean</h3>
    <p>The pressed surface does not soak up juices or hold on to smells the way an end-grain wooden board can. Clean it with hand washing, or a standard dishwasher cycle. For colour-coded kitchens, the same board is also available in custom Pantone colours &mdash; see the coloured range.</p>
    <a class="btn ghost" href="coloured-rice-husk-chopping-board.html" style="margin-top:10px">See Coloured Boards</a></div></div>
</div></section>

<section class="sec" style="background:var(--cream2)"><div class="container split">
  <div class="media"><img src="{{IMG:oem}}" alt="Kraft retail packaging for rice husk chopping boards" loading="lazy"></div>
  <div><div class="kicker">For Retail &amp; Own Label</div><h2>Ship it under<br><em>your brand.</em></h2>
  <p>This board is supplied to private-label brands and distributors, not just to kitchens. Add your logo by moulding or printing, choose a kraft box with your artwork and barcode, and pick the carton quantities that fit your fulfilment. Coloured samples take 2&ndash;3 weeks, and we welcome third-party inspection before shipment.</p>
  <ul class="checklist"><li><span class="ck">&#10003;</span><span>Logo moulding or printing from 1,000 pcs</span></li><li><span class="ck">&#10003;</span><span>Custom kraft box, insert and artwork</span></li><li><span class="ck">&#10003;</span><span>Mixed cartons across the two sizes on request</span></li></ul>
  <a class="btn" href="../contact.html">Ask for the spec sheet &amp; carton details</a></div>
</div></section>
""" + cta("Need a coloured or anti-slip version?",
    "The natural board shares its material with our Pantone-coloured, silicone-ring and anti-slip-dot boards. Build a full range on one platform.",
    [("Explore the Coloured Board", "./coloured-rice-husk-chopping-board.html", "btn"),
     ("Send Inquiry", "contact.html", "btn ghost")], d="../") + GALLERY_JS

PAGES.append(("products/natural-rice-husk-chopping-board.html",
    "Natural Rice Husk Chopping Board | Two Sizes | Kaixin",
    "Natural rice husk chopping board in 40 x 28 cm and 30 x 23 cm. Dense, knife-friendly, BPA-free and SGS-tested. Custom logo and packaging. MOQ from 500 pcs.",
    "natural rice husk chopping board, rice husk cutting board 40x28, BPA free chopping board, eco cutting board wholesale, rice husk board manufacturer",
    "products/natural-rice-husk-chopping-board.html",
    [product_schema("Natural Rice Husk Chopping Board",
        "Durable cutting board made from rice husk fibre and food-grade starch binder. Two sizes, natural colour, dense knife-friendly surface.",
        WWW + "products/natural-rice-husk-chopping-board.html",
        [IMAGES["story"], IMAGES["texture_close"], IMAGES["material"]],
        [prop("Material", "Rice husk fibre + 20% food-grade starch binder"),
         prop("Sizes", "400 x 280 x 8.5 mm | 300 x 230 x 8.5 mm"),
         prop("Weight", "1400 g | 850 g"),
         prop("Colour", "Natural rice-husk colour; custom colours available"),
         prop("Certification", "SGS-tested food-contact material")]),
     breadcrumb([("Home","index.html"),("Boards","index.html#boards"),("Natural Rice Husk Chopping Board","products/natural-rice-husk-chopping-board.html")])],
    nat_body, 1, "story"))

# ---------- 3. COLOURED / PANTONE ----------
col_body = product_head("Coloured Rice Husk Chopping Board", "Custom Pantone colour &middot; the flagship board",
    "A coloured cutting board series made from rice husk fibre and matched to your Pantone colour. Three sizes, a juice groove, a hanging hole and a non-slip silicone ring come as standard, with a dense surface that resists knife marks. Built for colour-coded kitchens and own-label ranges.",
    "colours4",
    ["&#127912; Pantone Custom", "&#128167; Juice Groove", "&#128737; Silicone Ring", "&#10003; SGS Tested", "&#127979; OEM/ODM"],
    [("Material", "Rice husk fibre + food-grade starch binder"),
     ("Sizes", "Large 460 &times; 340 &times; 8.5 mm (46 &times; 34 cm) &nbsp;|&nbsp; Medium 400 &times; 280 &times; 8.5 mm (40 &times; 28 cm) &nbsp;|&nbsp; Small 300 &times; 230 &times; 8.5 mm (30 &times; 23 cm)"),
     ("Colour", "Custom Pantone colour matching &mdash; any shade, any combination"),
     ("MOQ", "500 pcs per colour per size (minimum 2 colours per order)"),
     ("Standard Features", "Juice groove &middot; non-slip silicone ring &middot; hanging hole &middot; high-density surface"),
     ("Packaging", "Kraft paper box with custom logo and artwork (OEM)"),
     ("Sample Lead Time", "Coloured samples in 2&ndash;3 weeks"),
     ("Certification", "SGS-tested food-contact material; LFGB / REACH statements available")],
    "<li><span class=\"ck\">&#10003;</span><span>Boards made to your Pantone reference for your brand or colour-coding scheme</span></li>"
    "<li><span class=\"ck\">&#10003;</span><span>Juice groove and hanging hole as standard</span></li>"
    "<li><span class=\"ck\">&#10003;</span><span>Non-slip silicone ring on the back for stable cutting</span></li>"
    "<li><span class=\"ck\">&#10003;</span><span>High-density surface resists knife scratches</span></li>"
    "<li><span class=\"ck\">&#10003;</span><span>Three sizes, kraft box with custom logo and artwork</span></li>"
    "<li><span class=\"ck\">&#10003;</span><span>SGS-tested, BPA-free, plastic- and melamine-free</span></li>",
    WA_PRESET_COLOUR,
    [("colours4", "Colour range"), ("colours7", "Four colour options"),
     ("prep_pink", "Coloured board in use"), ("grip", "Silicone ring detail"),
     ("prep_purple", "Purple board scene")])

col_body += """
<section class="sec" style="background:var(--white)"><div class="container">
  <div class="sec-head"><div class="kicker">Design Details</div><h2>Four details buyers<br>ask for, <em>fitted as standard.</em></h2></div>
  <div class="split"><div class="media"><img src="{{IMG:prep_tomato}}" alt="Juice groove on a coloured rice husk board" loading="lazy"></div>
    <div><div class="kicker">Juice Groove</div><h3>Keeps the worktop clean</h3>
    <p>A perimeter groove catches juices from meat, fruit and vegetables so they do not run across the counter. It is a detail that matters in a busy kitchen and a strong selling point on a retail box.</p></div></div>
  <div class="split"><div><div class="kicker">Stability</div><h3>Non-slip silicone ring on the back</h3>
    <p>A precision-fitted silicone ring on the underside grips the worktop and stops the board sliding during use. If you instead prefer four corner silicone bars, that is a separate anti-slip-dot board &mdash; see the range below.</p></div>
    <div class="media"><img src="{{IMG:grip}}" alt="Non-slip silicone ring on the underside" loading="lazy"></div></div>
  <div class="split"><div class="media"><img src="{{IMG:colours7}}" alt="Range of Pantone-matched coloured boards" loading="lazy"></div>
    <div><div class="kicker">Colour</div><h3>Consistent colour within your order</h3>
    <p>Send us a Pantone reference and we will work to that shade across the sizes in your order. Colours are checked under controlled light so that every board in one order is consistent. Rice husk is a natural material, so tone can vary slightly from batch to batch &mdash; we cannot guarantee an exact match to a Pantone chip or to an earlier sample. MOQ is 500 pcs per colour per size, with a minimum of two colours per order.</p></div></div>
</div></section>

<section class="sec" style="background:var(--cream2)"><div class="container split">
  <div class="media"><img src="{{IMG:prep_close}}" alt="Colour-coded rice husk boards in use" loading="lazy"></div>
  <div><div class="kicker">Colour-Coded Kitchens</div><h2>Built for HACCP-style <em>systems.</em></h2>
  <p>Colour-coded boards are a common control in HACCP-based food-safety systems, separating raw meat, cooked food, vegetables and allergens. Because we work to Pantone references and pack to your artwork, we can supply a set that fits the colour scheme your customers already use in the UK, Australia or New Zealand.</p>
  <ul class="checklist"><li><span class="ck">&#10003;</span><span>Pantone reference used across sizes within one order</span></li><li><span class="ck">&#10003;</span><span>Minimum two colours per order; 500 pcs per colour per size</span></li><li><span class="ck">&#10003;</span><span>Custom kraft box with your logo, barcode and design</span></li><li><span class="ck">&#10003;</span><span>Logo moulding or printing from 1,000 pcs</span></li></ul>
  <a class="btn" href="../guides/rice-husk-vs-bamboo-vs-wood-vs-plastic.html">Read the Material Comparison</a></div>
</div></section>
""" + cta("Ready to build your coloured range?",
    "Send us your Pantone references, sizes and quantity. We will reply with the spec sheet, MOQ and sample photos.",
    [("Send Inquiry", "contact.html", "btn"),
     ("Ask on WhatsApp", WA_PRESET_COLOUR, "btn ghost")], d="../") + GALLERY_JS

PAGES.append(("products/coloured-rice-husk-chopping-board.html",
    "Coloured Rice Husk Chopping Board | Custom Pantone | Kaixin",
    "Coloured rice husk chopping board with custom Pantone colour matching. Three sizes, juice groove, non-slip silicone ring and hanging hole. SGS-tested, BPA-free. MOQ 500 pcs per colour per size.",
    "coloured rice husk chopping board, custom Pantone chopping board, colour coded chopping board UK, coloured cutting board wholesale, private label chopping board",
    "products/coloured-rice-husk-chopping-board.html",
    [product_schema("Coloured Rice Husk Chopping Board",
        "Coloured rice husk chopping board with custom Pantone colour matching. Three sizes, juice groove, non-slip silicone ring, hanging hole and high-density surface.",
        WWW + "products/coloured-rice-husk-chopping-board.html",
        [IMAGES["colours4"], IMAGES["colours7"], IMAGES["grip"], IMAGES["prep_pink"]],
        [prop("Material", "Rice husk fibre + food-grade starch binder"),
         prop("Sizes", "460 x 340 x 8.5 mm | 400 x 280 x 8.5 mm | 300 x 230 x 8.5 mm"),
         prop("Colour", "Custom Pantone colour matching"),
         prop("MOQ", "500 pcs per colour per size (minimum 2 colours per order)"),
         prop("Key Features", "Juice groove, non-slip silicone ring, hanging hole, high-density surface"),
         prop("Packaging", "Kraft paper box with custom logo and artwork"),
         prop("Certification", "SGS-tested food-contact material")]),
     breadcrumb([("Home","index.html"),("Boards","index.html#boards"),("Coloured Rice Husk Chopping Board","products/coloured-rice-husk-chopping-board.html")])],
    col_body, 1, "colours4"))

# ---------- 4. SILICONE RING ----------
ring_body = product_head("Rice Husk Chopping Board with Silicone Ring", "Stable anti-slip base &middot; continuous ring",
    "A rice husk board with a continuous silicone ring moulded into the underside. The ring grips the worktop around the full perimeter so the board stays put during forceful cutting. Available in natural colour or made to your Pantone reference, with juice groove and hanging hole as standard.",
    "grip",
    ["&#128737; Silicone Ring", "&#127912; Optional Pantone", "&#128167; Juice Groove", "&#10003; SGS Tested", "&#127979; OEM/ODM"],
    [("Material", "Rice husk fibre + food-grade starch binder"),
     ("Grip Type", "Continuous anti-slip silicone ring on the underside"),
     ("Sizes", "460 &times; 340 &times; 8.5 mm &nbsp;|&nbsp; 400 &times; 280 &times; 8.5 mm &nbsp;|&nbsp; 300 &times; 230 &times; 8.5 mm"),
     ("Colour", "Natural rice-husk colour or custom Pantone matching"),
     ("MOQ", "500 pcs per colour per size (minimum 2 colours per order)"),
     ("Standard Features", "Juice groove &middot; hanging hole &middot; high-density surface"),
     ("Packaging", "Kraft paper box with custom logo and artwork (OEM)"),
     ("Certification", "SGS-tested food-contact material; LFGB / REACH statements available")],
    "<li><span class=\"ck\">&#10003;</span><span>A continuous silicone ring grips the worktop along the whole perimeter</span></li>"
    "<li><span class=\"ck\">&#10003;</span><span>Stops the board sliding when cutting with force</span></li>"
    "<li><span class=\"ck\">&#10003;</span><span>Available in natural colour or custom Pantone shades</span></li>"
    "<li><span class=\"ck\">&#10003;</span><span>Juice groove and hanging hole as standard</span></li>"
    "<li><span class=\"ck\">&#10003;</span><span>Dense, knife-friendly, SGS-tested food-contact material</span></li>",
    WA_PRESET_COLOUR,
    [("grip", "Silicone ring on the underside"), ("prep_tomato", "Board in use"),
     ("moulded", "One-piece moulded design"), ("texture", "Honeycomb surface texture")])

ring_body += """
<section class="sec" style="background:var(--white)"><div class="container">
  <div class="sec-head"><div class="kicker">Stable Anti-Slip Base</div><h2>A ring that holds<br>the whole board <em>still.</em></h2>
  <p class="sec-sub">Unlike corner pads, a continuous ring resists movement along every edge &mdash; useful for boards that see firm, repeated cutting.</p></div>
  <div class="split"><div class="media"><img src="{{IMG:grip}}" alt="Close-up of the continuous silicone ring on the board's underside" loading="lazy"></div>
    <div><div class="kicker">The Grip</div><h3>Continuous contact, less sliding</h3>
    <p>The silicone ring sits slightly proud of the board's underside, creating friction against the worktop along the full perimeter. That keeps the board from creeping or rotating as you cut, which matters both in a commercial kitchen and on a domestic worktop. The ring is fitted during moulding, so it is a permanent part of the board rather than a loose add-on.</p></div></div>
  <div class="split"><div><div class="kicker">Ring or dots?</div><h3>Choose the grip that fits your range</h3>
    <p>Both boards use the same rice husk body and the same sizes. The ring version offers continuous perimeter grip; the anti-slip-dot version uses four short curved silicone bars at the back corners. If you are unsure which to list, we can send photos and samples of both so your team can compare them directly.</p>
    <a class="btn ghost" href="silicone-dots-chopping-board.html" style="margin-top:10px">Compare Anti-Slip Dots</a></div>
    <div class="media"><img src="{{IMG:prep_cucumber}}" alt="Rice husk chopping board in a kitchen setting" loading="lazy"></div></div>
</div></section>
""" + cta("Interested in the silicone ring board?",
    "Tell us the sizes, colours and quantity. We will send the spec sheet, MOQ and sample photos.",
    [("Send Inquiry", "contact.html", "btn"),
     ("Ask on WhatsApp", WA_PRESET_COLOUR, "btn ghost")], d="../") + GALLERY_JS

PAGES.append(("products/silicone-ring-chopping-board.html",
    "Rice Husk Chopping Board with Silicone Ring | Kaixin",
    "Rice husk chopping board with a continuous non-slip silicone ring on the underside. Three sizes, natural or Pantone colour, juice groove and hanging hole. SGS-tested food-contact material.",
    "rice husk chopping board silicone ring, non slip rice husk cutting board, anti slip chopping board wholesale, silicone ring cutting board manufacturer",
    "products/silicone-ring-chopping-board.html",
    [product_schema("Rice Husk Chopping Board with Silicone Ring",
        "Rice husk chopping board with a continuous non-slip silicone ring on the underside, juice groove and hanging hole.",
        WWW + "products/silicone-ring-chopping-board.html",
        [IMAGES["grip"], IMAGES["prep_tomato"], IMAGES["moulded"]],
        [prop("Material", "Rice husk fibre + food-grade starch binder"),
         prop("Grip Type", "Continuous anti-slip silicone ring on the underside"),
         prop("Sizes", "460 x 340 x 8.5 mm | 400 x 280 x 8.5 mm | 300 x 230 x 8.5 mm"),
         prop("Colour", "Natural rice-husk colour or custom Pantone matching"),
         prop("MOQ", "500 pcs per colour per size (minimum 2 colours per order)"),
         prop("Certification", "SGS-tested food-contact material")]),
     breadcrumb([("Home","index.html"),("Boards","index.html#boards"),("Silicone Ring Board","products/silicone-ring-chopping-board.html")])],
    ring_body, 1, "grip"))

# ---------- 5. SILICONE DOTS ----------
dots_body = product_head("Anti-Slip Silicone Dots Chopping Board", "Stable anti-slip base &middot; four corner silicone bars",
    "A rice husk board with four short, curved anti-slip silicone bars at the back corners. The bars hold the board steady on the worktop without sticking to it, and sit at the corners so the centre of the board stays clear. Available in natural colour or made to your Pantone reference.",
    "moulded",
    ["&#128737; Anti-Slip Dots", "&#127912; Optional Pantone", "&#10003; SGS Tested", "&#127979; OEM/ODM"],
    [("Material", "Rice husk fibre + food-grade starch binder"),
     ("Grip Type", "Four curved anti-slip silicone bars at the back corners"),
     ("Sizes", "460 &times; 340 &times; 8.5 mm &nbsp;|&nbsp; 400 &times; 280 &times; 8.5 mm &nbsp;|&nbsp; 300 &times; 230 &times; 8.5 mm"),
     ("Colour", "Natural rice-husk colour or custom Pantone matching"),
     ("MOQ", "500 pcs per colour per size (minimum 2 colours per order)"),
     ("Certification", "SGS-tested food-contact material; LFGB / REACH statements available")],
    "<li><span class=\"ck\">&#10003;</span><span>Four short curved anti-slip silicone bars at the back corners</span></li>"
    "<li><span class=\"ck\">&#10003;</span><span>Stops the board slipping without sticking to the tabletop</span></li>"
    "<li><span class=\"ck\">&#10003;</span><span>Back antiskid silicone bars keep contact points clean</span></li>"
    "<li><span class=\"ck\">&#10003;</span><span>Available in natural colour or custom Pantone shades</span></li>"
    "<li><span class=\"ck\">&#10003;</span><span>SGS-tested, BPA-free rice husk body</span></li>",
    WA_PRESET_COLOUR,
    [("moulded", "Board with anti-slip backing detail"), ("grip", "Grip detail"),
     ("material", "Rice husk fibre material"), ("texture", "Board surface texture")])

dots_body += """
<section class="sec" style="background:var(--white)"><div class="container">
  <div class="sec-head"><div class="kicker">Stable Anti-Slip Base</div><h2>Four contact points,<br>one <em>steady board.</em></h2>
  <p class="sec-sub">The anti-slip-dot board uses short curved silicone bars at each back corner rather than a full ring. It is a popular option when a buyer wants a clear board underside with grip only where it is needed.</p></div>
  <div class="split"><div><div class="kicker">The Design</div><h3>Back antiskid silicone bars</h3>
    <p>Four curved silicone bars are fitted at the back corners of the board. They prevent slipping during prep and stop the board from sticking to the tabletop when you lift it, while leaving the central underside clear. The bars are a permanent part of the board, fitted during production, and can be supplied in a contrasting colour such as green if you want the grip detail to stand out.</p></div>
    <div class="media"><img src="{{IMG:moulded}}" alt="Underside detail of the rice husk board with corner silicone bars" loading="lazy"></div></div>
  <div class="split"><div class="media"><img src="{{IMG:material}}" alt="Close-up of rice husk fibre material" loading="lazy"></div>
    <div><div class="kicker">The Body</div><h3>The same trusted rice husk board</h3>
    <p>Underneath the grip detail is the same dense rice husk fibre board used across the range: knife-friendly, non-porous, odourless and simple to clean with hand washing, or a standard dishwasher cycle. The material is BPA-free, plastic-free and melamine-free, and is SGS-tested for food contact.</p></div></div>
</div></section>
""" + cta("Ring or dots? Let us send both.",
    "Both grip styles share the same board and sizes. Ask us for photos and samples of each so you can decide which belongs in your range.",
    [("Ask for Sample Photos", "contact.html", "btn"),
     ("Silicone Ring Board", "./silicone-ring-chopping-board.html", "btn ghost")], d="../") + GALLERY_JS

PAGES.append(("products/silicone-dots-chopping-board.html",
    "Anti-Slip Silicone Dots Rice Husk Chopping Board | Kaixin",
    "Rice husk chopping board with four curved anti-slip silicone bars at the back corners. Stable anti-slip base, natural or Pantone colour, SGS-tested food-contact material. MOQ from 500 pcs.",
    "anti slip rice husk chopping board, silicone dots chopping board, back antiskid silicone bar board, non slip cutting board wholesale, rice husk board manufacturer",
    "products/silicone-dots-chopping-board.html",
    [product_schema("Anti-Slip Silicone Dots Chopping Board",
        "Rice husk chopping board with four curved anti-slip silicone bars at the back corners for a stable, non-slip base.",
        WWW + "products/silicone-dots-chopping-board.html",
        [IMAGES["moulded"], IMAGES["grip"], IMAGES["material"]],
        [prop("Material", "Rice husk fibre + food-grade starch binder"),
         prop("Grip Type", "Four curved anti-slip silicone bars at the back corners"),
         prop("Sizes", "460 x 340 x 8.5 mm | 400 x 280 x 8.5 mm | 300 x 230 x 8.5 mm"),
         prop("Colour", "Natural rice-husk colour or custom Pantone matching"),
         prop("MOQ", "500 pcs per colour per size (minimum 2 colours per order)"),
         prop("Certification", "SGS-tested food-contact material")]),
     breadcrumb([("Home","index.html"),("Boards","index.html#boards"),("Anti-Slip Dots Board","products/silicone-dots-chopping-board.html")])],
    dots_body, 1, "moulded"))

# ---------- 6. GUIDE: MATERIAL COMPARISON ----------
mat_body = """<section class="page-head"><div class="container">
  <div class="breadcrumb"><a href="../index.html">Home</a> &nbsp;/&nbsp; <a href="../index.html#guides">Buying Guides</a> &nbsp;/&nbsp; Material Comparison</div>
  <div class="sec-head left"><div class="kicker">Buying Guide</div>
  <h1>Rice Husk vs Bamboo vs Wood vs Plastic</h1>
  <p class="sec-sub">A practical comparison for importers and brand buyers. No marketing &mdash; just how the four materials behave in real kitchens, what they cost you in care and returns, and where a rice husk board makes commercial sense.</p></div>
</div></section>

<section class="sec" style="background:var(--white)"><div class="container">
  <div class="compare-wrap"><table class="spec-table">
    <tr><th>Factor</th><th>Rice Husk</th><th>Bamboo</th><th>Wood</th><th>Plastic</th></tr>
    <tr><td>Source</td><td>Rice husk, an agricultural by-product, plus a food-grade starch binder</td><td>Fast-growing grass</td><td>Hardwood or softwood timber</td><td>Virgin or recycled petro-based polymer</td></tr>
    <tr><td>Food-contact testing</td><td>SGS-tested; LFGB and REACH statements available</td><td>Varies by supplier and finish</td><td>Varies by supplier and finish</td><td>Varies; check for BPA and phthalates</td></tr>
    <tr><td>Knife surface</td><td>Dense, fine-grained; resists deep marks without dulling blades quickly</td><td>Firm; can be harsh on edges</td><td>Gentle on edges; deep scoring over time</td><td>Soft; grooves form quickly and can harbour residue</td></tr>
    <tr><td>Water &amp; odour</td><td>Non-porous, odourless, does not soak up juices</td><td>Absorbs some moisture if seams open</td><td>Porous; can hold odours and moisture</td><td>Non-porous but scratch grooves trap residue</td></tr>
    <tr><td>Cleaning</td><td>Hand washing, or a standard dishwasher cycle</td><td>Hand wash recommended by most makers</td><td>Hand wash recommended</td><td>Usually dishwasher safe</td></tr>
    <tr><td>Colour options</td><td>Pantone reference used within one order</td><td>Natural tone; stains with use</td><td>Natural tone only</td><td>Wide colour range</td></tr>
    <tr><td>End of life</td><td>Plant-based; reuses farm residue</td><td>Plant-based</td><td>Plant-based</td><td>Fossil-derived; recycling varies</td></tr>
    <tr><td>Best for</td><td>Own-label and colour-coded ranges, retail and foodservice</td><td>Eco-positioned natural boards</td><td>Premium natural / butcher blocks</td><td>Low-cost, high-heavy-duty use</td></tr>
  </table></div>

  <div class="prose">
  <h2>How to read this table</h2>
  <p>The right board depends on the channel you sell into and the claim you want to make on the box.</p>

  <div class="split"><div><h3>1. Hygiene is about the surface, not just the material</h3>
  <p>A board can be made from a "natural" material and still be porous enough to hold moisture and smells. Rice husk boards are pressed into a dense, non-porous surface that does not soak up juices the way an end-grain wooden board can, and they are odourless in use. Plastic starts non-porous too, but once deep knife grooves form they are hard to clean fully. That is why surface hardness and cleanability matter more than the headline material.</p></div>
  <div class="media"><img src="{{IMG:texture_close}}" alt="Dense rice husk board surface" loading="lazy"></div></div>

  <div class="split"><div class="media"><img src="{{IMG:material}}" alt="Rice husk fibre particles in the board material" loading="lazy"></div>
  <div><h3>2. Knife feel and wear affect repeat orders</h3>
  <p>For a retail brand, the customer's first impression is how the board feels to cut on. Bamboo is firm and can be tough on knife edges. Wood feels good but scores deeply. Plastic is gentle but grooves quickly. Rice husk sits in a useful middle ground: firm and fine-grained, resistant to deep marking, and not unusually harsh on edges. Fewer deep marks also mean the board still looks good after months of use &mdash; which reduces complaints and returns.</p></div></div>

  <div class="split"><div><h3>3. Colour is a commercial advantage</h3>
  <p>Colour-coded chopping boards are a common control in HACCP-based food-safety systems, separating raw meat, cooked food, vegetables and allergens. Wood and bamboo are limited to natural tones that stain with use. Plastic can be coloured, but it is a petro-based material. A rice husk board can be made to a Pantone shade, so a brand can build a recognisable colour-coded set. Colour is kept consistent within each order; because rice husk is a natural material, tone may vary slightly between batches and cannot be guaranteed identical to a Pantone chip or an earlier sample.</p></div>
  <div class="media"><img src="{{IMG:colours7}}" alt="Colour-coded rice husk boards in Pantone shades" loading="lazy"></div></div>

  <div class="note"><h3 style="margin-top:0">Where rice husk fits &mdash; and where it does not</h3>
  <p style="margin-bottom:0">Rice husk is a strong choice if you are building an own-label or colour-coded range, want a plant-based material with food-contact test reports, and need a board that looks good over time. If your customer needs a heavy butcher's block, a traditional wooden board is still the right answer. If the brief is simply the cheapest board per unit, plastic wins on price. We would rather say that plainly than sell a board into the wrong channel.</p></div>
  </div>
</div></section>
""" + cta("Compare the boards for yourself",
    "We can send spec sheets and sample photos for the natural, coloured and anti-slip boards so your team can judge them side by side.",
    [("Send Inquiry", "contact.html", "btn"),
     ("Ask on WhatsApp", WA_PRESET_WHOLESALE, "btn ghost")], d="../")

PAGES.append(("guides/rice-husk-vs-bamboo-vs-wood-vs-plastic.html",
    "Rice Husk vs Bamboo vs Wood vs Plastic Chopping Boards | Kaixin",
    "A practical comparison of rice husk, bamboo, wood and plastic chopping boards: hygiene, knife wear, cleaning, colour options and end of life, for retail and foodservice buyers.",
    "rice husk vs bamboo chopping board, rice husk vs wood cutting board, bamboo vs plastic chopping board, best eco chopping board material, chopping board material comparison",
    "guides/rice-husk-vs-bamboo-vs-wood-vs-plastic.html",
    [article_schema("Rice Husk vs Bamboo vs Wood vs Plastic Chopping Boards",
        WWW + "guides/rice-husk-vs-bamboo-vs-wood-vs-plastic.html",
        "A practical comparison of four chopping board materials for retail and foodservice buyers."),
     breadcrumb([("Home","index.html"),("Buying Guides","index.html#guides"),("Material Comparison","guides/rice-husk-vs-bamboo-vs-wood-vs-plastic.html")])],
    mat_body, 1, "material"))

# ---------- 7. GUIDE: CHOPPING vs CUTTING ----------
term_body = """<section class="page-head"><div class="container">
  <div class="breadcrumb"><a href="../index.html">Home</a> &nbsp;/&nbsp; <a href="../index.html#guides">Buying Guides</a> &nbsp;/&nbsp; Chopping vs Cutting Board</div>
  <div class="sec-head left"><div class="kicker">Buying Guide</div>
  <h1>Chopping Board vs Cutting Board</h1>
  <p class="sec-sub">If you sell into the UK, Australia or New Zealand, the word on your listing matters. Here is what each term means, where each market uses it, and how to title a rice husk board so buyers can actually find it.</p></div>
</div></section>

<section class="sec" style="background:var(--white)"><div class="container prose">
  <div class="split"><div><h2 style="margin-top:0">Short answer: same job, different words</h2>
  <p>A chopping board and a cutting board are the same basic kitchen tool: a flat, durable surface used to prepare food with a knife. There is no functional difference in the product itself. The difference is regional vocabulary, and it is worth getting right because it decides which search term your customer types &mdash; and how Google groups your page with theirs.</p>
  <ul class="checklist"><li><span class="ck">&#10003;</span><span><b>Chopping board</b> is the everyday term in the UK, Australia and New Zealand</span></li><li><span class="ck">&#10003;</span><span><b>Cutting board</b> is the more common term in the United States and Canada</span></li><li><span class="ck">&#10003;</span><span>Search results for the two terms overlap heavily &mdash; Google treats them as closely related</span></li></ul></div>
  <div class="media"><img src="{{IMG:lifestyle2}}" alt="Rice husk board being used for food prep" loading="lazy"></div></div>

  <h2>Why the word matters for a UK, AU or NZ listing</h2>
  <div class="compare-wrap"><table class="spec-table">
    <tr><th>Market</th><th>Preferred term</th><th>Practical implication</th></tr>
    <tr><td>United Kingdom</td><td>Chopping board</td><td>Use "chopping board" in the title; "cutting board" reads American</td></tr>
    <tr><td>Australia</td><td>Chopping board</td><td>Lead with "chopping board"; measurements in cm feel natural</td></tr>
    <tr><td>New Zealand</td><td>Chopping board</td><td>Same as Australia; "chopping board" fits local catalogue language</td></tr>
    <tr><td>United States / Canada</td><td>Cutting board</td><td>Lead with "cutting board" if you also sell into North America</td></tr>
  </table></div>

  <div class="split"><div class="media"><img src="{{IMG:colours4}}" alt="Three sizes of rice husk chopping board" loading="lazy"></div>
  <div><h3>Title for the market, not for both at once</h3>
  <p>Because the two terms are closely related in search, you do not need two near-identical pages &mdash; that risks duplicate content. Pick the term your main market uses, use the other naturally in the body once or twice, and keep the spelling local too. In the UK, Australia and New Zealand that means <b>colour</b> and <b>fibre</b>, not the American "color" and "fiber", and dimensions shown in centimetres alongside millimetres. A title like "Rice Husk Chopping Board, 40 &times; 28 cm" reads naturally to a British or Australian buyer.</p></div></div>

  <div class="note"><h3 style="margin-top:0">A note on spelling across your range</h3>
  <p style="margin-bottom:0">Keep spelling consistent across the whole listing: colour, fibre, centre, organise, catalogue. Mixed British and American spelling on one page looks careless to buyers and dilutes the local signal. We write all of our UK/AU/NZ product copy in British English by default.</p></div>

  <h3>Which board should you put behind the listing?</h3>
  <p>Whichever word you choose, the board underneath has to hold up. Our natural and coloured rice husk boards are SGS-tested for food contact, BPA-free and available in sizes that suit both prep and serving. Ask for the spec sheet, MOQ and sample photos to see which fits your range.</p>
</div></section>
""" + cta("Selling into the UK, Australia or New Zealand?",
    "We write product copy and pack boards for these markets. Ask for the spec sheet, MOQ and sample photos.",
    [("Send Inquiry", "contact.html", "btn"),
     ("Ask on WhatsApp", WA_PRESET_WHOLESALE, "btn ghost")], d="../")

PAGES.append(("guides/chopping-board-vs-cutting-board.html",
    "Chopping Board vs Cutting Board: What's the Difference? | Kaixin",
    "Chopping board or cutting board? The difference is regional: UK, Australia and New Zealand say chopping board; the US says cutting board. How to title a rice husk board for each market.",
    "chopping board vs cutting board, chopping board or cutting board UK, cutting board American term, chopping board Australia, rice husk chopping board",
    "guides/chopping-board-vs-cutting-board.html",
    [article_schema("Chopping Board vs Cutting Board: What's the Difference?",
        WWW + "guides/chopping-board-vs-cutting-board.html",
        "The difference between chopping board and cutting board is regional vocabulary, explained for UK, AU and NZ buyers."),
     breadcrumb([("Home","index.html"),("Buying Guides","index.html#guides"),("Chopping vs Cutting Board","guides/chopping-board-vs-cutting-board.html")])],
    term_body, 1, "lifestyle2"))

# ---------- 8. CUSTOMISATION ----------
custom_body = """<section class="page-head"><div class="container">
  <div class="breadcrumb"><a href="index.html">Home</a> &nbsp;/&nbsp; Customisation</div>
  <div class="sec-head left"><div class="kicker">OEM / ODM</div>
  <h1>Make the board <em>yours.</em></h1>
  <p class="sec-sub">We are an OEM manufacturer first. Colour, logo, packaging and shape are all things we change for private-label brands, Amazon sellers and kitchenware distributors. Here is what can be customised and the realistic minimums and lead times.</p></div>
</div></section>

<section class="sec" style="background:var(--white)"><div class="container prose" style="max-width:none">
  <div class="split"><div class="media"><img src="{{IMG:colours4}}" alt="Rice husk boards in custom Pantone colours" loading="lazy"></div>
    <div><div class="kicker">01 &middot; Colour</div><h2>Pantone colour matching</h2>
    <p>Send a Pantone reference and we will work to that shade across the sizes in your order. Colours are checked under controlled light so that every board in one order is consistent. Rice husk is a natural material, so tone can vary slightly from batch to batch &mdash; we cannot guarantee an exact match to a Pantone chip, your first sample or a previous order. This is the basis of a colour-coded set for HACCP-style kitchens, and a way to give a retail range its own look.</p>
    <ul class="checklist"><li><span class="ck">&#10003;</span><span>Pantone reference used within one order</span></li><li><span class="ck">&#10003;</span><span>MOQ 500 pcs per colour per size</span></li><li><span class="ck">&#10003;</span><span>Minimum two colours per order</span></li><li><span class="ck">&#10003;</span><span>Coloured samples in 2&ndash;3 weeks</span></li></ul></div></div>

  <div class="split"><div><div class="kicker">02 &middot; Logo</div><h2>Your logo, moulded or printed</h2>
    <p>We can mould your logo into the board during pressing, or print it on the surface. Moulding gives a permanent mark that cannot rub off; printing allows finer detail and multi-colour artwork. Which one suits depends on your design and the look you want on shelf.</p>
    <ul class="checklist"><li><span class="ck">&#10003;</span><span>Logo moulding from 1,000 pcs</span></li><li><span class="ck">&#10003;</span><span>Logo printing from 1,000 pcs</span></li><li><span class="ck">&#10003;</span><span>We can advise on a suitable method for your artwork</span></li></ul></div>
    <div class="media"><img src="{{IMG:custom_prep}}" alt="Reusable rice husk cutting board for everyday meal prep" loading="lazy"></div></div>

  <div class="split"><div class="media"><img src="{{IMG:custom_clean}}" alt="Rice husk chopping board rinsed clean under running water" loading="lazy"></div>
    <div><div class="kicker">03 &middot; Packaging</div><h2>Retail-ready kraft packaging</h2>
    <p>Ship in a plain kraft box or a fully customised carton with your logo, artwork, barcode and care instructions. We can supply single-item boxes, inserts and master cartons laid out to fit your fulfilment and shelf plan.</p>
    <ul class="checklist"><li><span class="ck">&#10003;</span><span>Custom kraft box, insert and artwork</span></li><li><span class="ck">&#10003;</span><span>Your barcode and product information</span></li><li><span class="ck">&#10003;</span><span>Master cartons packed to your quantities</span></li></ul></div></div>

  <div class="split"><div><div class="kicker">04 &middot; Shape &amp; Size</div><h2>Custom size, thickness and shape</h2>
    <p>Need a different footprint, a thicker board or a non-standard shape? We can develop custom sizes, thicknesses and shapes around a mould. This is a longer conversation than a colour change because tooling is involved &mdash; tell us what you have in mind and we will explain what is feasible and what it requires.</p>
    <ul class="checklist"><li><span class="ck">&#10003;</span><span>Standard thickness 8.5 mm; other thicknesses available on request</span></li><li><span class="ck">&#10003;</span><span>Custom sizes and shapes developed around a mould</span></li><li><span class="ck">&#10003;</span><span>Ask us for feasible ranges &mdash; we will not quote numbers we cannot hold</span></li></ul></div>
    <div class="media"><img src="{{IMG:care}}" alt="Three standard board sizes" loading="lazy"></div></div>
</div></section>

<section class="sec" style="background:var(--cream2)"><div class="container">
  <div class="sec-head"><div class="kicker">How It Works</div><h2>From idea to <em>shipment.</em></h2></div>
  <div class="cards">
    <div class="card"><div class="body"><h3>1. Tell us the brief</h3><p>Sizes, Pantone colours, logo, packaging and target quantity. A spec sheet and photos go out from us.</p></div></div>
    <div class="card"><div class="body"><h3>2. Approve samples</h3><p>Coloured samples in 2&ndash;3 weeks so you can check colour, feel and print before committing.</p></div></div>
    <div class="card"><div class="body"><h3>3. Produce and inspect</h3><p>We make the order and welcome third-party inspection before shipment.</p></div></div>
  </div>
</div></section>
""" + finalcta("Start a custom project.",
    "Send us your colour references, logo and packaging idea. We will reply with what is feasible, the MOQ and sample photos.",
    "Send Inquiry", "contact.html")

PAGES.append(("customisation.html",
    "Custom Chopping Boards: Pantone, Logos, Packaging &amp; Shapes | Kaixin",
    "Customise rice husk chopping boards: Pantone colour matching from 500 pcs, logo moulding or printing from 1,000 pcs, custom kraft packaging and custom size, thickness and shape.",
    "custom chopping board manufacturer, Pantone chopping board, private label rice husk board, logo chopping board OEM, custom cutting board packaging",
    "customisation.html",
    [web_schema("Custom Chopping Boards: Pantone, Logos, Packaging & Shapes", WWW + "customisation.html", "OEM/ODM customisation for rice husk chopping boards: colour, logo, packaging and shape."),
     breadcrumb([("Home","index.html"),("Customisation","customisation.html")])],
    custom_body, 0, "oem"))

# ---------- 9. FACTORY ----------
factory_body = """<section class="page-head"><div class="container">
  <div class="breadcrumb"><a href="index.html">Home</a> &nbsp;/&nbsp; Factory</div>
  <div class="sec-head left"><div class="kicker">Our Plant</div>
  <h1>Inside the <em>factory.</em></h1>
  <p class="sec-sub">We make the boards in our own facility in Shenyang. Here is what we can show a buyer &mdash; and what we can put in writing.</p></div>
</div></section>

<section class="sec" style="background:var(--white)"><div class="container">
  <div class="promise" style="border-radius:20px;margin-bottom:56px;padding:44px 6%">
    <div><div class="num">5,000 m&sup2;</div><div class="lbl">Modern Facility</div></div>
    <div><div class="num">50+</div><div class="lbl">Staff</div></div>
    <div><div class="num">20+</div><div class="lbl">Moulding Presses</div></div>
    <div><div class="num">2016</div><div class="lbl">Established</div></div>
  </div>

  <div class="split"><div><h2 style="margin-top:0">From rice husk to finished board</h2>
  <p>Raw rice husk is cleaned and milled, then blended with a food-grade starch binder as the natural binding agent. The mixture is moulded under high temperature and pressure into a dense board &mdash; with no glue and no harmful chemical additives. Colour, logo and juice groove are built into the process rather than added afterwards.</p>
  <ul class="checklist"><li><span class="ck">&#10003;</span><span>In-house moulding presses give us control over lead time and consistency</span></li><li><span class="ck">&#10003;</span><span>Dense, consistent surface from batch to batch</span></li><li><span class="ck">&#10003;</span><span>Colour checked under controlled light within each order</span></li></ul></div>
  <div class="media"><img src="{{IMG:factory_machines}}" alt="In-house moulding presses and production line" loading="lazy"></div></div>

  <div class="prose note"><h3 style="margin-top:0">What we can prove</h3>
  <p style="margin-bottom:14px">Boards are SGS-tested for food contact. LFGB and REACH statements and other documentation are available on request &mdash; ask for the exact report list when you inquire. We state what the reports say and do not claim certifications we do not hold.</p>
  <ul class="checklist" style="margin-bottom:0"><li><span class="ck">&#10003;</span><span>SGS food-contact test reports</span></li><li><span class="ck">&#10003;</span><span>LFGB and REACH statements available on request</span></li><li><span class="ck">&#10003;</span><span>BPA-free, plastic-free and melamine-free material</span></li><li><span class="ck">&#10003;</span><span>Third-party inspection welcome before shipment</span></li></ul></div>

  <div class="prose"><h2>Lead times &amp; inspection</h2>
  <p>The numbers buyers usually ask about, stated plainly.</p>
  <div class="compare-wrap"><table class="spec-table">
    <tr><th>Item</th><th>Our position</th></tr>
    <tr><td>Coloured samples</td><td>2&ndash;3 weeks</td></tr>
    <tr><td>Logo moulding / printing</td><td>From 1,000 pcs</td></tr>
    <tr><td>Pantone colour boards</td><td>500 pcs per colour per size; minimum two colours per order</td></tr>
    <tr><td>Third-party inspection</td><td>Welcome before shipment</td></tr>
    <tr><td>Factory visits</td><td>By arrangement &mdash; ask us to coordinate a time</td></tr>
  </table></div></div>
</div></section>
""" + finalcta("Want to see the factory or the reports?",
    "Ask us for the spec sheet, the available test reports and sample photos. We will tell you exactly what we can document.",
    "Send Inquiry", "contact.html")

PAGES.append(("factory.html",
    "Chopping Board Factory: 5,000 m&sup2; Plant, 20+ Presses | Kaixin",
    "Our 5,000 m2 rice husk chopping board factory in Shenyang: 50+ staff, 20+ moulding presses, SGS food-contact testing, LFGB and REACH statements, and third-party inspection welcome.",
    "rice husk chopping board factory, chopping board manufacturer China, OEM cutting board factory, SGS tested chopping board manufacturer, Kaixin factory",
    "factory.html",
    [web_schema("Chopping Board Factory", WWW + "factory.html", "Our 5,000 m2 rice husk chopping board factory in Shenyang with 50+ staff and 20+ moulding presses."),
     breadcrumb([("Home","index.html"),("Factory","factory.html")])],
    factory_body, 0, "moulded"))

# ---------- 10. CONTACT ----------
contact_body = """<section class="sec" style="padding-top:40px"><div class="container contact-wrap">
  <div class="form-card">
    <h3>Product Inquiry</h3>
    <p class="sub">Tell us what you need. Send the form and we will reply with the spec sheet, MOQ and sample photos &mdash; no obligation.</p>
    <div class="form-ok" id="form-ok">&#9989; Thanks! Your inquiry has been sent. We will reply within 24 hours.</div>
    <form id="inquiry-form">
      <input type="hidden" name="access_key" value="__KEY__">
      <input type="checkbox" name="botcheck" style="display:none" tabindex="-1" autocomplete="off">
      <div class="row2">
        <div class="field"><label>Name / Company *</label><input name="name" type="text" placeholder="Your name and company" required></div>
        <div class="field"><label>Product of Interest</label>
          <select name="product"><option value="">Select a board</option>
            <option>Natural Rice Husk Chopping Board</option><option>Coloured / Pantone Chopping Board</option>
            <option>Silicone Ring Chopping Board</option><option>Anti-Slip Dots Chopping Board</option>
            <option>Custom size / shape / packaging</option><option>Not sure yet</option></select></div>
      </div>
      <div class="row2">
        <div class="field"><label>Email or WhatsApp number *</label><input name="contact" type="text" placeholder="you@company.com or +..." required></div>
        <div class="field"><label>Market</label>
          <select name="market"><option value="">Select a market</option>
            <option>United Kingdom</option><option>Australia</option><option>New Zealand</option>
            <option>United States</option><option>Canada</option><option>Europe</option>
            <option>Other / not sure yet</option></select></div>
      </div>
      <div class="field"><label>Message *</label><textarea name="message" placeholder="Tell us the sizes, colours, quantity and packaging you have in mind." required></textarea></div>
      <button class="btn" type="submit" style="width:100%">Send Inquiry</button>
      <div class="note">&#128161; Your inquiry goes straight to our team at <b>alina@kaixinkeji.cn</b>. No online payment, no cart &mdash; we reply with details and sample photos.</div>
    </form>
  </div>
  <div class="contact-aside">
    <h1>Talk to us.</h1>
    <p style="color:var(--ink2);margin:14px 0 26px">Prefer to write first? Message us on WhatsApp and we will send the spec sheet, MOQ and sample photos straight away. We communicate in writing and do not schedule calls.</p>
    <div class="info-item"><span class="ic">&#128172;</span><div><b>WhatsApp</b><a href="__WA__" target="_blank" rel="noopener">__WAN__</a></div></div>
    <div class="info-item"><span class="ic">&#9993;</span><div><b>Email</b><a href="mailto:__EMAIL__">__EMAIL__</a></div></div>
    <div class="info-item"><span class="ic">&#128205;</span><div><b>Address</b><span>__ADDRESS__</span></div></div>
    <p style="color:var(--ink2);margin-top:26px;font-size:13px"><b>Note:</b> We are a B2B manufacturer. This site is a catalogue and inquiry point &mdash; there is no online checkout and no published price list. Tell us your requirements and we will come back to you.</p>
  </div>
</div></section>
""".replace("__KEY__", WEB3FORMS_KEY).replace("__WA__", WA).replace("__WAN__", WA_NUMBER).replace("__EMAIL__", EMAIL).replace("__ADDRESS__", ADDRESS)

PAGES.append(("contact.html",
    "Contact Kaixin | Rice Husk Chopping Board Inquiry",
    "Contact Shenyang Kaixin for rice husk chopping boards. Send an inquiry for the spec sheet, MOQ and sample photos. WhatsApp and email available. B2B only.",
    "rice husk chopping board inquiry, chopping board manufacturer contact, wholesale chopping board inquiry, OEM cutting board supplier",
    "contact.html",
    [web_schema("Contact Kaixin - Rice Husk Chopping Board Inquiry", WWW + "contact.html", "Send an inquiry for rice husk chopping board spec sheets, MOQ and sample photos."),
     breadcrumb([("Home","index.html"),("Contact","contact.html")])],
    contact_body, 0, "story"))


# ============ BLOG ============
# Product-knowledge articles, British English, cm units, B2B retail/foodservice buyers.
# Do NOT copy main-site blog text (project rule: no duplicate content across the two sites).

blog_index_body = """<section class="page-head"><div class="container">
  <div class="breadcrumb"><a href="index.html">Home</a> &nbsp;/&nbsp; Blog</div>
  <div class="sec-head left"><div class="kicker">Blog</div>
  <h1>Notes from the workshop.</h1>
  <p class="sec-sub">Practical reading on rice husk chopping boards &mdash; care, sizing and food-safety practice for retail brands, distributors and food businesses in the UK, Australia and New Zealand.</p></div>
</div></section>

<section class="sec" style="background:var(--white)"><div class="container">
  <div class="grid cards3">
    <a class="card" href="caring-for-rice-husk-chopping-board.html"><div class="thumb"><img src="{{IMG:care}}" alt="Rice husk chopping board being rinsed clean" loading="lazy"></div><div class="body"><div class="kicker">Care &amp; Cleaning</div><h3>How to Look After a Rice Husk Chopping Board</h3><p>Daily washing, a standard dishwasher cycle, and the few habits that keep a board flat and fresh.</p><span class="card-more">Read the article &rarr;</span></div></a>
    <a class="card" href="choosing-chopping-board-size.html"><div class="thumb"><img src="{{IMG:custom_dimensions}}" alt="Rice husk chopping boards in different sizes" loading="lazy"></div><div class="body"><div class="kicker">Sizing</div><h3>Choosing the Right Chopping Board Size</h3><p>How to match board dimensions to kitchen tasks, packaging and shelf space, with sizes in cm.</p><span class="card-more">Read the article &rarr;</span></div></a>
    <a class="card" href="colour-coded-boards-haccp.html"><div class="thumb"><img src="{{IMG:colours7}}" alt="Colour-coded rice husk chopping boards" loading="lazy"></div><div class="body"><div class="kicker">Food Safety</div><h3>Colour-Coded Boards in a HACCP Kitchen</h3><p>Why colour coding works, how to set up a practical system, and what buyers should check before ordering.</p><span class="card-more">Read the article &rarr;</span></div></a>
    <a class="card" href="building-a-coloured-board-range.html"><div class="thumb"><img src="{{IMG:colours_home}}" alt="Coloured rice husk chopping boards in warm red tones" loading="lazy"></div><div class="body"><div class="kicker">Colour &amp; Range</div><h3>Building a Coloured Chopping Board Range</h3><p>How to plan a colour palette across sizes, what to confirm on Pantone matching, and how to keep a range consistent.</p><span class="card-more">Read the article &rarr;</span></div></a>
    <a class="card" href="what-is-a-rice-husk-chopping-board.html"><div class="thumb"><img src="{{IMG:hero}}" alt="Rice husk chopping board on a kitchen worktop" loading="lazy"></div><div class="body"><div class="kicker">Materials</div><h3>What Is a Rice Husk Chopping Board?</h3><p>What the board is made from, how it is pressed, and the four board types to choose between.</p><span class="card-more">Read the article &rarr;</span></div></a>
  </div>
  <div class="note" style="margin-top:26px"><h3 style="margin-top:0">Buying for resale?</h3>
  <p style="margin-bottom:0">Alongside these notes, we can send the spec sheet, MOQ and sample photos for the natural, coloured and anti-slip boards. <a href="../contact.html">Send an inquiry</a> and we will reply in writing.</p></div>
</div></section>
""" + cta("Want the specs behind the boards?",
    "Ask for the spec sheet, MOQ and sample photos &mdash; we will send them by email so your team can review them in writing.",
    [("Send Inquiry", "contact.html", "btn"),
     ("Ask on WhatsApp", WA_PRESET_WHOLESALE, "btn ghost")], d="../")

PAGES.append(("blog/index.html",
    "Blog | Rice Husk Chopping Board Notes | Kaixin",
    "Practical articles on rice husk chopping boards: what the board is made from, care and cleaning, choosing sizes in cm, colour-coded boards for HACCP kitchens, and planning a coloured board range. For UK, AU and NZ buyers.",
    "rice husk chopping board blog, what is a rice husk chopping board, how to clean rice husk board, chopping board sizes cm, colour coded chopping boards HACCP, coloured chopping board range",
    "blog/index.html",
    [web_schema("Blog - Rice Husk Chopping Board Notes", WWW + "blog/index.html", "Practical articles on rice husk chopping boards for retail and foodservice buyers."),
     breadcrumb([("Home","index.html"),("Blog","blog/index.html")])],
    blog_index_body, 1, "care"))

# ---------- BLOG 1: CARE & CLEANING ----------
care_body = """<section class="page-head"><div class="container">
  <div class="breadcrumb"><a href="../index.html">Home</a> &nbsp;/&nbsp; <a href="index.html">Blog</a> &nbsp;/&nbsp; Care &amp; Cleaning</div>
  <div class="sec-head left"><div class="kicker">Care &amp; Cleaning</div>
  <h1>How to Look After a Rice Husk Chopping Board</h1>
  <p class="sec-sub">A short, practical routine for daily washing, deeper cleaning and storage &mdash; written for kitchens that use boards every day and for retailers advising their own customers.</p></div>
</div></section>

<section class="sec" style="background:var(--white)"><div class="container prose">
  <div class="split"><div><h2 style="margin-top:0">Daily care is simple</h2>
  <p>A rice husk board needs no special treatment. After use, rinse it under warm water with a little mild washing-up liquid and a soft cloth or sponge. The dense surface does not hold on to moisture the way an end-grain wooden board can, so a quick wash and a dry with a clean towel is normally enough.</p>
  <ul class="checklist"><li><span class="ck">&#10003;</span><span>Wash with warm water and mild washing-up liquid after each session</span></li><li><span class="ck">&#10003;</span><span>Dry upright or lay flat in a well-ventilated spot</span></li><li><span class="ck">&#10003;</span><span>For a deeper clean, a standard dishwasher cycle is acceptable</span></li></ul></div>
  <div class="media"><img src="../assets/img/warm/blog-easy-clean-221.jpg" alt="Chopping board being wiped clean with a soft cloth and mild soap" loading="lazy"></div></div>

  <h2>Habits that keep a board in good shape</h2>
  <p>A few small steps make a visible difference over months of use. Avoid leaving a board standing in standing water, and keep it away from direct heat sources such as a hob or a hot oven tray. Use a separate board for raw meat and ready-to-eat food, even when both boards are the same material &mdash; colour coding makes that easy to enforce.</p>
  <div class="note"><h3 style="margin-top:0">On odours and stains</h3>
  <p style="margin-bottom:0">For strong-smelling ingredients, wash promptly and dry thoroughly. If a board picks up a smell, leave it to air in a dry place between uses. Avoid harsh bleach solutions, which can affect the surface finish.</p></div>

  <h3>What to tell your customers</h3>
  <p>If you sell these boards, the care message is easy to pass on: wash, dry, store flat or upright, and use a standard dishwasher cycle when convenient. We can send care-sheet wording and the spec sheet together so your listing and packaging stay consistent. <a href="../contact.html">Ask for both</a>.</p>
</div></section>
""" + cta("Need care-sheet wording for your listing?",
    "Ask for the spec sheet and sample photos, and we will include the care wording we use for UK, AU and NZ customers.",
    [("Send Inquiry", "contact.html", "btn"),
     ("Ask on WhatsApp", WA_PRESET_WHOLESALE, "btn ghost")], d="../")

PAGES.append(("blog/caring-for-rice-husk-chopping-board.html",
    "How to Look After a Rice Husk Chopping Board | Kaixin",
    "How to wash, dry and store a rice husk chopping board, including dishwasher guidance and practical care tips for kitchens and retailers.",
    "how to clean rice husk chopping board, rice husk board care, is rice husk board dishwasher safe, chopping board maintenance",
    "blog/caring-for-rice-husk-chopping-board.html",
    [article_schema("How to Look After a Rice Husk Chopping Board",
        WWW + "blog/caring-for-rice-husk-chopping-board.html",
        "Daily care, deeper cleaning and storage guidance for rice husk chopping boards.", date="2026-12-04"),
     breadcrumb([("Home","index.html"),("Blog","blog/index.html"),("Care & Cleaning","blog/caring-for-rice-husk-chopping-board.html")])],
    care_body, 1, "care"))

# ---------- BLOG 2: SIZING ----------
size_body = """<section class="page-head"><div class="container">
  <div class="breadcrumb"><a href="../index.html">Home</a> &nbsp;/&nbsp; <a href="index.html">Blog</a> &nbsp;/&nbsp; Sizing</div>
  <div class="sec-head left"><div class="kicker">Sizing</div>
  <h1>Choosing the Right Chopping Board Size</h1>
  <p class="sec-sub">Board size is a practical decision, not a styling one. Here is how to think about prep space, storage and shelf footprint &mdash; with dimensions in cm for UK, Australian and New Zealand buyers.</p></div>
</div></section>

<section class="sec" style="background:var(--white)"><div class="container prose">
  <div class="split"><div><h2 style="margin-top:0">Start with the task</h2>
  <p>A board that is too small means ingredients end up on the worktop. One that is too large is awkward to lift, wash and store. Match the board to what it will actually do: a large board for family prep and carving, a mid-size board for everyday chopping, and a compact board for small kitchens, lunchboxes or serving.</p>
  <ul class="checklist"><li><span class="ck">&#10003;</span><span>Large boards suit batch prep, carving and shared kitchens</span></li><li><span class="ck">&#10003;</span><span>Mid-size boards cover everyday household use</span></li><li><span class="ck">&#10003;</span><span>Compact boards fit small worktops, caravans and serving duties</span></li></ul></div>
  <div class="media"><img src="../assets/img/warm/colours-4.jpg" alt="Rice husk chopping boards in several sizes" loading="lazy"></div></div>

  <h2>A useful starting set in cm</h2>
  <div class="compare-wrap"><table class="spec-table">
    <tr><th>Size</th><th>Dimensions</th><th>Typical use</th></tr>
    <tr><td>Large</td><td>46 &times; 34 cm</td><td>Family prep, carving, buffet and serving</td></tr>
    <tr><td>Medium</td><td>40 &times; 28 cm</td><td>Everyday chopping for two to four people</td></tr>
    <tr><td>Small</td><td>30 &times; 23 cm</td><td>Small kitchens, sandwiches, children's lunches</td></tr>
  </table></div>
  <p>These are the sizes we most often supply in the coloured range. Standard thickness is 8.5 mm, and other sizes and thicknesses can be made to order for brand customers &mdash; ask us for the current range before you fix a listing.</p>

  <div class="split"><div class="media"><img src="../assets/img/warm/custom-dimensions.jpg" alt="Custom size options for rice husk chopping boards" loading="lazy"></div>
  <div><h3>Think about the shelf and the carton</h3>
  <p>For retail buyers, board size drives the packaging size, the carton count and the shelf footprint. A set of two or three nested sizes often sells better than a single large board, because it answers more kitchens with one SKU. If you are building a range, decide the carton and shelf constraints first, then work back to the board dimensions.</p></div></div>

  <div class="note"><h3 style="margin-top:0">Custom sizes</h3>
  <p style="margin-bottom:0">Custom sizes, thicknesses and shapes are available for OEM orders. Send us the dimensions you have in mind and we will confirm what is practical for the moulding tools.</p></div>
</div></section>
""" + cta("Planning a board range?",
    "Ask for the spec sheet, MOQ and sample photos so you can compare sizes before you commit to a listing.",
    [("Send Inquiry", "contact.html", "btn"),
     ("Ask on WhatsApp", WA_PRESET_WHOLESALE, "btn ghost")], d="../")

PAGES.append(("blog/choosing-chopping-board-size.html",
    "Choosing the Right Chopping Board Size (cm) | Kaixin",
    "How to choose rice husk chopping board sizes for home and retail, with common dimensions in cm, guidance on thickness and notes on custom sizes.",
    "chopping board sizes cm, what size chopping board, rice husk board dimensions, custom chopping board size OEM",
    "blog/choosing-chopping-board-size.html",
    [article_schema("Choosing the Right Chopping Board Size",
        WWW + "blog/choosing-chopping-board-size.html",
        "A practical guide to chopping board sizes in cm for kitchens and retail ranges.", date="2026-12-04"),
     breadcrumb([("Home","index.html"),("Blog","blog/index.html"),("Sizing","blog/choosing-chopping-board-size.html")])],
    size_body, 1, "custom_dimensions"))

# ---------- BLOG 3: HACCP COLOUR CODING ----------
haccp_body = """<section class="page-head"><div class="container">
  <div class="breadcrumb"><a href="../index.html">Home</a> &nbsp;/&nbsp; <a href="index.html">Blog</a> &nbsp;/&nbsp; Food Safety</div>
  <div class="sec-head left"><div class="kicker">Food Safety</div>
  <h1>Colour-Coded Boards in a HACCP Kitchen</h1>
  <p class="sec-sub">Colour coding is a simple control that helps separate raw meat, cooked food, vegetables and allergens. Here is how to set it up, and what to check when you buy boards for a food business.</p></div>
</div></section>

<section class="sec" style="background:var(--white)"><div class="container prose">
  <div class="split"><div><h2 style="margin-top:0">Why colour coding works</h2>
  <p>In a busy kitchen, a written rule is easy to forget and hard to check. A colour makes the rule visible: the board itself tells the user which task it belongs to. Colour-coded boards are a common control in HACCP-based food-safety systems, reducing the chance of raw and ready-to-eat food crossing paths.</p>
  <ul class="checklist"><li><span class="ck">&#10003;</span><span>Give each food group a fixed colour and train the whole team on it</span></li><li><span class="ck">&#10003;</span><span>Store boards so the colour stays visible at the point of use</span></li><li><span class="ck">&#10003;</span><span>Keep spare boards of each colour so a worn board can be swapped out</span></li></ul></div>
  <div class="media"><img src="../assets/img/warm/blog-colour-range.png" alt="Colour-coded rice husk chopping boards" loading="lazy"></div></div>

  <h2>A practical colour plan</h2>
  <div class="compare-wrap"><table class="spec-table">
    <tr><th>Task</th><th>Suggested colour</th><th>Note</th></tr>
    <tr><td>Raw meat and poultry</td><td>Red</td><td>Keep strictly separate from ready-to-eat foods</td></tr>
    <tr><td>Cooked food</td><td>Blue</td><td>Use only after cooking has finished</td></tr>
    <tr><td>Fruit and vegetables</td><td>Green</td><td>Includes salad preparation</td></tr>
    <tr><td>Allergen preparation</td><td>Purple</td><td>Dedicated board where allergen control is required</td></tr>
  </table></div>
  <p>The exact colours are a site decision &mdash; what matters is that the scheme is documented, understood and followed consistently. Confirm the colours required in your own food-safety plan before placing an order.</p>

  <div class="split"><div class="media"><img src="../assets/img/warm/feature-moulded.png" alt="Moulded rice husk chopping board with a dense surface" loading="lazy"></div>
  <div><h3>What to check before ordering</h3>
  <p>For a colour-coded set, ask whether the colour runs through the board or is only a surface finish, and whether the same colour can be supplied across different sizes. Ask how colours are checked within an order, and request sample boards so your team can see them under your own kitchen lighting. Rice husk is a natural material, so tone can vary slightly between batches; we work to your colour reference within each order and will be honest about what can be held.</p></div></div>

  <div class="note"><h3 style="margin-top:0">Food-contact documentation</h3>
  <p style="margin-bottom:0">Our boards are SGS-tested for food contact. If your tender asks for specific reports or statements, tell us which ones and we will send the documents we hold. We state what the reports say and do not claim certifications we do not have.</p></div>
</div></section>
""" + cta("Setting up a colour-coded range?",
    "Ask for the spec sheet and sample photos so your team can check the colours and sizes that fit your HACCP plan.",
    [("Send Inquiry", "contact.html", "btn"),
     ("Ask on WhatsApp", WA_PRESET_WHOLESALE, "btn ghost")], d="../")

PAGES.append(("blog/colour-coded-boards-haccp.html",
    "Colour-Coded Chopping Boards in a HACCP Kitchen | Kaixin",
    "How colour-coded chopping boards support HACCP food-safety systems: a practical colour plan and what to check when buying boards for commercial kitchens.",
    "colour coded chopping boards HACCP, HACCP chopping board colours, colour coding food prep boards UK, commercial kitchen chopping boards",
    "blog/colour-coded-boards-haccp.html",
    [article_schema("Colour-Coded Boards in a HACCP Kitchen",
        WWW + "blog/colour-coded-boards-haccp.html",
        "A practical colour-coding plan for commercial kitchens and what to check when buying boards.", date="2026-12-04"),
     breadcrumb([("Home","index.html"),("Blog","blog/index.html"),("Food Safety","blog/colour-coded-boards-haccp.html")])],
    haccp_body, 1, "colours7"))

# ---------- BLOG 4: BUILDING A COLOURED RANGE ----------
range_body = """<section class="page-head"><div class="container">
  <div class="breadcrumb"><a href="../index.html">Home</a> &nbsp;/&nbsp; <a href="index.html">Blog</a> &nbsp;/&nbsp; Colour &amp; Range</div>
  <div class="sec-head left"><div class="kicker">Colour &amp; Range</div>
  <h1>Building a Coloured Chopping Board Range</h1>
  <p class="sec-sub">A colour palette is easier to plan on paper than on a shelf. Here is how retail buyers and distributors put a coloured board range together, and what to confirm with the manufacturer before placing an order.</p></div>
</div></section>

<section class="sec" style="background:var(--white)"><div class="container prose">
  <div class="split"><div><h2 style="margin-top:0">Start with the range, not the single board</h2>
  <p>A coloured board sells as part of a set. Customers notice the palette first, then check the sizes and the price. If you are building a line for retail or foodservice, decide how many colours the range will carry and which sizes each colour needs before you ask for samples. A small, coherent palette is easier to merchandise than a wide one with uneven stock.</p>
  <ul class="checklist"><li><span class="ck">&#10003;</span><span>Choose a core palette, then add seasonal or own-label colours around it</span></li><li><span class="ck">&#10003;</span><span>Keep the same size set available in each colour so the range stays easy to order</span></li><li><span class="ck">&#10003;</span><span>Check the colours together under the lighting your customers will see them in</span></li></ul></div>
  <div class="media"><img src="../assets/img/warm/colours-snow-sage.jpg" alt="Two green-tone rice husk chopping boards photographed outdoors" loading="lazy"></div></div>

  <h2>A palette that works across a kitchen</h2>
  <p>Neutral and mid tones tend to sit comfortably next to each other on a shelf and in a kitchen. Warm amber, terracotta and a soft green give you contrast without making the range look busy. The exact shades are your decision; the table below is a starting point for discussion, not a fixed scheme.</p>
  <div class="compare-wrap"><table class="spec-table">
    <tr><th>Role in the range</th><th>Example tone</th><th>Why it is useful</th></tr>
    <tr><td>Core neutral</td><td>Natural husk / warm amber</td><td>An easy entry colour that sits with most kitchen styles</td></tr>
    <tr><td>Accent</td><td>Terracotta / deep red</td><td>Adds warmth and reads clearly as a distinct SKU</td></tr>
    <tr><td>Cool contrast</td><td>Sage / muted green</td><td>Balances the warm tones and suits colour-coded prep</td></tr>
    <tr><td>Own-label</td><td>Customer Pantone reference</td><td>Lets a brand match its packaging or house colour</td></tr>
  </table></div>

  <div class="split"><div class="media"><img src="../assets/img/warm/colours-snow-gold.jpg" alt="A warm amber rice husk chopping board photographed outdoors" loading="lazy"></div>
  <div><h3>How colour matching actually works</h3>
  <p>For an own-label range, send a Pantone reference and the manufacturer will work to that shade across the sizes in your order. Colours are checked under controlled light so boards within one order stay consistent. Rice husk is a natural material, so tone can vary a little between batches: an exact match to a Pantone chip, or to an earlier sample, cannot be guaranteed. If a shade is critical for your brand, agree the tolerance in writing before production starts.</p></div></div>

  <h2>Practical checks before you order</h2>
  <p>Colour decisions affect minimum quantities, lead time and how the range is packed. Confirm these points early so the plan you approve is the plan that can be made.</p>
  <ul class="checklist"><li><span class="ck">&#10003;</span><span>Minimum order quantity is 500 pcs per colour per size, with a minimum of two colours per order</span></li><li><span class="ck">&#10003;</span><span>Ask to see sample boards under your own showroom or kitchen lighting</span></li><li><span class="ck">&#10003;</span><span>Confirm whether the colour runs through the board or is a surface finish</span></li><li><span class="ck">&#10003;</span><span>Agree carton counts and shelf footprint for each colour and size</span></li></ul>

  <div class="note"><h3 style="margin-top:0">Documentation</h3>
  <p style="margin-bottom:0">Our boards are SGS-tested for food contact. If your listing or tender asks for specific reports or statements, tell us which ones and we will send the documents we hold. We describe what the reports say and do not claim certifications we do not have.</p></div>
</div></section>
""" + cta("Planning a coloured range?",
    "Ask for the spec sheet, MOQ and sample photos so your team can compare colours and sizes before you place an order.",
    [("Send Inquiry", "contact.html", "btn"),
     ("Ask on WhatsApp", WA_PRESET_WHOLESALE, "btn ghost")], d="../")

PAGES.append(("blog/building-a-coloured-board-range.html",
    "Building a Coloured Chopping Board Range | Kaixin",
    "How to plan a coloured chopping board range: choosing a palette, matching Pantone colours across sizes, and the checks to make before ordering for retail or foodservice.",
    "coloured chopping board range, Pantone chopping board colours, colour palette chopping boards, wholesale coloured chopping boards UK",
    "blog/building-a-coloured-board-range.html",
    [article_schema("Building a Coloured Chopping Board Range",
        WWW + "blog/building-a-coloured-board-range.html",
        "Planning a coloured board range: palette, Pantone matching and pre-order checks.", date="2026-12-14"),
     breadcrumb([("Home","index.html"),("Blog","blog/index.html"),("Colour & Range","blog/building-a-coloured-board-range.html")])],
    range_body, 1, "colours_home"))

# ---------- BLOG 5: WHAT IS A RICE HUSK CHOPPING BOARD ----------
intro_body = """<section class="page-head"><div class="container">
  <div class="breadcrumb"><a href="../index.html">Home</a> &nbsp;/&nbsp; <a href="index.html">Blog</a> &nbsp;/&nbsp; Materials</div>
  <div class="sec-head left"><div class="kicker">Materials</div>
  <h1>What Is a Rice Husk Chopping Board?</h1>
  <p class="sec-sub">Rice husk is the outer shell removed during rice milling. Here is what that shell becomes as a chopping board, how the board is made, and what buyers should check before adding one to a range.</p></div>
</div></section>

<section class="sec" style="background:var(--white)"><div class="container prose">
  <div class="split"><div><h2 style="margin-top:0">A board made from a milling by-product</h2>
  <p>Rice husk is the dry, protective layer around a grain of rice. It is separated from the grain during milling and, in many producing regions, was historically treated as waste. A rice husk chopping board is made by cleaning that husk, combining it with a food-grade starch binder, and pressing the mixture under heat into a solid board. The result is a rigid, plant-based board intended for everyday food preparation.</p>
  <p>Because the husk is a natural material, each board carries a slightly different tone and fleck pattern. That variation is part of the product, not a fault. It also means a board cannot be expected to match a Pantone chip or an earlier sample exactly; if a shade matters to your brand, agree the tolerance in writing before production.</p></div>
  <div class="media"><img src="../assets/img/warm/material.jpg" alt="Close view of rice husk fibre used to make the board" loading="lazy"></div></div>

  <h2>What goes into the board</h2>
  <p>The formulation is deliberately simple. Buyers who need to describe a product to retailers or caterers often want the component list in plain terms before they ask for test reports.</p>
  <div class="compare-wrap"><table class="spec-table">
    <tr><th>Element</th><th>What it is</th><th>Why it is there</th></tr>
    <tr><td>Rice husk</td><td>Cleaned, ground husk from rice milling</td><td>The main body of the board; gives structure and a natural look</td></tr>
    <tr><td>Starch binder</td><td>Food-grade starch-based binder</td><td>Holds the fibre together during pressing</td></tr>
    <tr><td>Heat and pressure</td><td>Moulding process</td><td>Forms a dense, stable board that holds its shape in use</td></tr>
    <tr><td>Finish</td><td>Smoothed surface and rounded edges</td><td>A board that is comfortable to chop on and easy to wipe clean</td></tr>
  </table></div>
  <p>The boards are BPA-free and made without a plastic resin binder. They are intended for repeated use, not as a single-use or disposable item.</p>

  <div class="split"><div class="media"><img src="../assets/img/warm/feature-moulded.png" alt="Moulded edge and surface of a rice husk chopping board" loading="lazy"></div>
  <div><h3>How the board behaves in daily use</h3>
  <p>A pressed rice husk board is firm under the knife without being so hard that it dulls blades quickly. It does not absorb water in the way an untreated wooden board can, so it wipes clean after prep and can go through a standard dishwasher cycle. For a commercial kitchen, the practical points are usually knife feel, cleaning time and whether the board stays flat after repeated washing.</p>
  <p>As with any natural-fibre board, avoid leaving it standing in water or in direct heat for long periods. Normal washing and drying is enough for routine care; the fuller instructions are in our <a href="caring-for-rice-husk-chopping-board.html">care and cleaning guide</a>.</p></div></div>

  <h2>The board types available</h2>
  <p>Once the material is understood, the choice is usually about format and colour rather than a different recipe. These are the four board types in this range, each with a dedicated spec sheet and photo set.</p>
  <ul class="checklist">
    <li><span class="ck">&#10003;</span><span><a href="../products/natural-rice-husk-chopping-board.html">Natural rice husk board</a> &mdash; the original tone, for brands that want a plain plant-based board</span></li>
    <li><span class="ck">&#10003;</span><span><a href="../products/coloured-rice-husk-chopping-board.html">Coloured rice husk board</a> &mdash; made to a Pantone reference for own-label and colour-coded sets</span></li>
    <li><span class="ck">&#10003;</span><span><a href="../products/silicone-ring-chopping-board.html">Silicone ring board</a> &mdash; adds a gripping ring for boards used on busy worktops</span></li>
    <li><span class="ck">&#10003;</span><span><a href="../products/silicone-dots-chopping-board.html">Anti-slip dots board</a> &mdash; discreet dots under the board to reduce movement during prep</span></li>
  </ul>
  <p>Sizes are listed in cm across the product pages, and custom dimensions can be discussed for larger programmes. The <a href="choosing-chopping-board-size.html">size guide</a> explains how to match dimensions to kitchen tasks and shelf space.</p>

  <div class="note"><h3 style="margin-top:0">Documents and claims</h3>
  <p style="margin-bottom:0">Our boards are SGS-tested for food contact. If your listing or tender needs specific reports, tell us which ones and we will send the documents we hold. We describe what the reports say and do not claim certifications we do not have. For a side-by-side look at other materials, see the <a href="../guides/rice-husk-vs-bamboo-vs-wood-vs-plastic.html">material comparison guide</a>.</p></div>
</div></section>
""" + cta("Want the spec sheet?",
    "Ask for the spec sheet, MOQ and sample photos for the board types above &mdash; we will send them by email so your team can review them in writing.",
    [("Send Inquiry", "contact.html", "btn"),
     ("Ask on WhatsApp", WA_PRESET_NATURAL, "btn ghost")], d="../")

PAGES.append(("blog/what-is-a-rice-husk-chopping-board.html",
    "What Is a Rice Husk Chopping Board? | Kaixin",
    "What a rice husk chopping board is made from and how it is pressed: husk fibre, starch binder and finish, plus the four board types and the checks buyers should make before ordering.",
    "what is a rice husk chopping board, rice husk board material, rice husk fibre board, how rice husk boards are made, rice husk chopping board UK",
    "blog/what-is-a-rice-husk-chopping-board.html",
    [article_schema("What Is a Rice Husk Chopping Board?",
        WWW + "blog/what-is-a-rice-husk-chopping-board.html",
        "The material, making process and board types behind a rice husk chopping board.", date="2026-12-22"),
     breadcrumb([("Home","index.html"),("Blog","blog/index.html"),("Materials","blog/what-is-a-rice-husk-chopping-board.html")])],
    intro_body, 1, "material"))

# ================= WRITE ALL FILES =================
def w(path, content):
    full = os.path.join(ROOT, path)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    return full

for path, title, desc, kw, canon, schema, body, depth, og in PAGES:
    w(path, build(title, desc, kw, canon, schema, body, depth, og))

# CNAME (placeholder domain - pushed only after domain is bought)
w("CNAME", "www." + DOMAIN + "\n")
# .nojekyll
w(".nojekyll", "")
# robots.txt
w("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: " + WWW + "sitemap.xml\n")
# sitemap.xml
prio = {"index.html":("weekly","1.0"),"contact.html":("weekly","0.8"),
        "customisation.html":("weekly","0.8"),"factory.html":("weekly","0.8")}
urls=[]
for path,*_ in PAGES:
    cf,pr=prio.get(path,("monthly","0.7"))
    urls.append('  <url><loc>%s%s</loc><changefreq>%s</changefreq><priority>%s</priority><lastmod>2026-12-22</lastmod></url>'%(WWW,path,cf,pr))
w("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"\n".join(urls)+"\n</urlset>\n")
# llms.txt
llms="""# __COMPANY__ - Rice Husk Chopping Boards

> A specialist manufacturer of rice husk chopping boards, based in Shenyang, China.
> Natural, coloured and anti-slip boards for retail brands and kitchenware distributors
> worldwide. B2B only: no online checkout and no published
> price list. Contact: __EMAIL__ | WhatsApp __WAN__.

## Boards
- [Natural Rice Husk Chopping Board](__WWW__products/natural-rice-husk-chopping-board.html): two sizes, natural colour, dense knife-friendly surface.
- [Coloured / Pantone Chopping Board](__WWW__products/coloured-rice-husk-chopping-board.html): any Pantone colour, three sizes, juice groove, silicone ring and hanging hole.
- [Silicone Ring Chopping Board](__WWW__products/silicone-ring-chopping-board.html): continuous anti-slip silicone ring on the underside.
- [Anti-Slip Dots Chopping Board](__WWW__products/silicone-dots-chopping-board.html): four curved anti-slip silicone bars at the back corners.

## Guides
- [Rice Husk vs Bamboo vs Wood vs Plastic](__WWW__guides/rice-husk-vs-bamboo-vs-wood-vs-plastic.html): material comparison for buyers.
- [Chopping Board vs Cutting Board](__WWW__guides/chopping-board-vs-cutting-board.html): regional wording for UK, AU and NZ listings.

## Blog
- [Blog index](__WWW__blog/index.html): materials, care and cleaning, sizing in cm, colour-coded boards for HACCP kitchens, and planning a coloured board range.
- [How to Look After a Rice Husk Chopping Board](__WWW__blog/caring-for-rice-husk-chopping-board.html): washing, drying and storage guidance.
- [Choosing the Right Chopping Board Size](__WWW__blog/choosing-chopping-board-size.html): common sizes in cm and custom options.
- [Colour-Coded Boards in a HACCP Kitchen](__WWW__blog/colour-coded-boards-haccp.html): colour plan and buying checks.
- [Building a Coloured Chopping Board Range](__WWW__blog/building-a-coloured-board-range.html): palette planning, Pantone matching and pre-order checks.
- [What Is a Rice Husk Chopping Board?](__WWW__blog/what-is-a-rice-husk-chopping-board.html): material, making process and the four board types.

## Company
- [Customisation](__WWW__customisation.html): Pantone colour, logo, packaging and custom shape. MOQ from 500 pcs.
- [Factory](__WWW__factory.html): 5,000 m2 plant, 50+ staff, 20+ presses, SGS food-contact testing.
- [Contact](__WWW__contact.html): inquiry form, WhatsApp and email.
""".replace("__COMPANY__",COMPANY).replace("__EMAIL__",EMAIL).replace("__WAN__",WA_NUMBER).replace("__WWW__",WWW)
w("llms.txt",llms)

print("Built %d pages:"%len(PAGES))
for p in PAGES: print("  -",p[0])
print("Plus: CNAME, .nojekyll, robots.txt, sitemap.xml (%d URLs), llms.txt"%len(PAGES))
print("DOMAIN =",DOMAIN)
