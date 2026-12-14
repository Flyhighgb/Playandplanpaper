#!/usr/bin/env python3
"""Builds the static playandplanpaper.com site into the repository root.

Run:  python3 _build/build.py
Edit products in _build/products.json, guides in _build/guides.py, styles in _build/base.css.
"""
import json, html, os, re, shutil, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
B = ROOT / "_build"
SITE = "https://playandplanpaper.com"
SHOP = "https://playandplanpaper.etsy.com/"
PINTEREST = "https://www.pinterest.com/playandplanpaper/"
TIKTOK = "https://www.tiktok.com/@play.plan.paper.p"
INDEXNOW_KEY = "385b15db360207311c2e9e67f6a3d7b3"
TODAY = datetime.date.today().isoformat()

PRODUCTS = json.loads((B / "products.json").read_text())
BY = {p["slug"]: p for p in PRODUCTS}
from guides import GUIDES as _G  # noqa: E402
from guides_xmas import XMAS_GUIDES  # noqa: E402
from guides_xmas2 import XMAS_GUIDES2  # noqa: E402
from guides_hunts import HUNT_GUIDES, HUB_FAQ as HUNT_FAQ  # noqa: E402
from guides_seasonal import SEASONAL_GUIDES  # noqa: E402
from finder_data import FINDER, OCCASIONS, AUDIENCES, SIZES  # noqa: E402
import hunts_data as HD  # noqa: E402
from product_seo import P as SEO  # noqa: E402
GUIDES = SEASONAL_GUIDES + XMAS_GUIDES2 + XMAS_GUIDES + _G + HUNT_GUIDES
BYG = {g["slug"]: g for g in GUIDES}

e = html.escape


def img_count(slug):
    n = 0
    while (ROOT / "img" / "p" / f"{slug}-{n + 1}.jpg").exists():
        n += 1
    return n


HUBS = {
    "christmas": dict(path="christmas-games", nav="Christmas", h1="Printable Christmas Games",
        title="Printable Christmas Games for Family, Kids & Adults",
        lede="Party games, family quizzes, bingo, charades and scavenger hunts you can print at home tonight. Every pack works for mixed ages and comes in A4 and US Letter.",
        meta="Printable Christmas games for family, kids and adults: party games, quiz, bingo and scavenger hunts. Instant download, A4 and US Letter, print at home tonight.",
        chips=[("all", "All"), ("adults", "For adults"), ("family", "Family"), ("kids", "Kids"), ("office", "Office party"), ("bundle", "Bundles")]),
    "party": dict(path="party-games", nav="Party games", h1="Printable Party Games",
        title="Printable Party Games: Burns Night, Valentine's & Hen Dos",
        lede="Games for every party after Christmas: a New Year's Eve time capsule, Burns Night, date nights for two, a family escape room, Valentine's and Galentine's, birthdays, retirements, Easter, baby showers, bridal showers, hen dos and a kids' wedding activity pack.",
        meta="Printable party games for New Year's Eve, Burns Night, Valentine's, birthdays, retirements, Easter, baby showers, bridal showers and hen parties. Instant download in A4 and US Letter."),
    "planners": dict(path="planners", nav="Planners", h1="Printable Planners & Organisers",
        title="Printable Planners UK: 2027 Planner, Budget & ADHD",
        lede="Calm, simple pages that make home life easier: a large print activity book for seniors, a UK budget spreadsheet for Google Sheets and Excel, an undated budget planner, an ADHD-friendly planner, chore charts for kids, a Christmas planner and a drone pilot logbook.",
        meta="Printable planners and organisers: UK budget spreadsheet, undated budget planner, ADHD-friendly planner, chore and reward charts, Christmas planner and drone pilot logbook."),
}

CSS_VER = "6"
_d = datetime.date.today()
STRIP = ('<strong>Christmas games</strong> ready to print tonight' if (_d.month == 12 and _d.day <= 25)
         else '<a href="/treasure-hunts/" style="color:inherit"><strong>Treasure hunt ideas</strong> for every age</a>')


def head(title, desc, path, og_img="img/og.jpg", og_type="website", schema=None):
    url = f"{SITE}/{path}"
    s = ""
    for block in (schema or []):
        s += f'<script type="application/ld+json">{json.dumps(block, ensure_ascii=False)}</script>\n'
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>document.documentElement.classList.add("js")</script>
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:site_name" content="Play &amp; Plan Paper">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{og_img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2F5D50">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preload" href="/fonts/Fraunces.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/Nunito.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v={CSS_VER}">
{s}<script>(function(w,d,e,u,f,l,n){{w[f]=w[f]||function(){{(w[f].q=w[f].q||[]).push(arguments);}},l=d.createElement(e),l.async=1,l.src=u,n=d.getElementsByTagName(e)[0],n.parentNode.insertBefore(l,n);}})(window,document,'script','https://assets.mailerlite.com/js/universal.js','ml');ml('account','2775036');</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="top-strip"><div class="wrap"><strong>Instant download</strong> · print at home in A4 or US Letter · {STRIP}</div></div>
<header class="site-h">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Play and Plan Paper home"><img src="/img/mark.png" alt="" width="40" height="40"><span class="wm">Play &amp; Plan<small>PAPER</small></span></a>
    <nav class="mainnav" aria-label="Main">
      <a href="/christmas-games/">Christmas</a><a href="/party-games/">Party games</a><a href="/planners/">Planners</a><a href="/treasure-hunts/">Treasure hunts</a><a href="/ideas/">Ideas</a><a href="/about/">About</a>
    </nav>
    <a class="btn btn-etsy btn-sm" href="{SHOP}" rel="noopener">Shop on Etsy</a>
  </div>
</header>
<main id="main">
"""


FOOT = f"""</main>
<section class="signup" aria-labelledby="signup-h">
  <div class="wrap signup-in">
    <div class="signup-copy"><p class="kicker">Free printable</p><h2 id="signup-h">Get a free Christmas Emoji Game</h2><p>24 emoji puzzles to print tonight, plus new games before each holiday. No spam, unsubscribe anytime.</p></div>
    <div class="signup-form"><div class="ml-embedded" data-form="AeThT6"></div></div>
  </div>
</section>
<footer class="site-f">
  <div class="wrap">
    <div class="stack" style="gap:.6rem"><a class="brand" href="/"><img src="/img/mark.png" alt="" width="40" height="40" loading="lazy"><span class="wm" style="color:var(--on-band)">Play &amp; Plan<small style="color:var(--honey)">PAPER</small></span></a><p>Printable games and planners, designed in Manchester, England.</p><span class="mail">hello@playandplanpaper.com</span></div>
    <div><h4>Shop</h4><a href="/christmas-games/">Christmas games</a><a href="/party-games/">Party games</a><a href="/planners/">Planners</a><a href="{SHOP}">All on Etsy</a></div>
    <div><h4>Ideas</h4><a href="/ideas/printable-christmas-games-for-adults/">Christmas games for adults</a><a href="/ideas/christmas-games-for-kids/">Christmas games for kids</a><a href="/ideas/christmas-games-for-large-groups/">Games for large groups</a><a href="/treasure-hunts/">Treasure hunt ideas</a><a href="/ideas/easter-egg-hunt-clues/">Easter egg hunt clues</a><a href="/ideas/">All guides</a><a href="/about/">About us</a></div>
    <div><h4>Follow</h4><a href="{PINTEREST}" rel="noopener">Pinterest</a><a href="{TIKTOK}" rel="noopener">TikTok</a><a href="{SHOP}" rel="noopener">Etsy shop</a></div>
    <p class="legal">© {datetime.date.today().year} Play &amp; Plan Paper. Printables are for personal use. Orders, payments and downloads are handled securely by Etsy.</p>
  </div>
</footer>
<script src="/site.js?v={CSS_VER}" defer></script>
</body>
</html>
"""


def crumbs(items):
    """items: list of (name, path or None)."""
    parts = ['<a href="/">Home</a>']
    for name, path in items:
        parts.append(f'<a href="/{path}">{e(name)}</a>' if path else e(name))
    schema = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}] + [
        {"@type": "ListItem", "position": i + 2, "name": n, **({"item": f"{SITE}/{p}"} if p else {})}
        for i, (n, p) in enumerate(items)]}
    return f'<p class="crumbs">{" › ".join(parts)}</p>', schema


def card(p, tag=None):
    tag = tag or p.get("tag")
    t = f'<span class="tag">{e(tag)}</span>' if tag else ""
    return (f'<article class="card" data-f="{" ".join(p.get("filters", []))}"><div class="ph">'
            f'<a href="/p/{p["slug"]}/" tabindex="-1" aria-hidden="true"><img src="/img/t/{p["slug"]}-1.webp" alt="{e(p["name"])} printable" loading="lazy" decoding="async" width="480" height="480"></a>{t}</div>'
            f'<div class="bd"><h3><a href="/p/{p["slug"]}/">{e(p["name"])}</a></h3><p class="meta">{e(p["short"])}</p>'
            f'<div class="row"><span class="price-note">Instant download</span><a class="buy" href="/p/{p["slug"]}/">View →</a></div></div></article>')


def faq_block(items, schema_list):
    schema_list.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]})
    return '<div class="faq">' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in items) + "</div>"


KEEP_UPPER = {"UK", "US", "EU", "PDF", "A4", "A5", "ADHD", "FAA", "NYE", "XMAS"}


def desc_html(text):
    out, ul = [], False
    for line in text.splitlines():
        s = line.strip()
        if not s:
            if ul:
                out.append("</ul>"); ul = False
            continue
        if s.startswith("•") or s.startswith("- "):
            if not ul:
                out.append("<ul>"); ul = True
            out.append(f"<li>{e(s[1:].strip())}</li>")
            continue
        if ul:
            out.append("</ul>"); ul = False
        letters = re.sub(r"[^A-Za-z]", "", s)
        if letters and sum(c.isupper() for c in letters) / len(letters) > 0.6 and len(s) < 70:
            clean = re.sub(r"^[^A-Za-z0-9]+", "", s).strip()
            words = clean.lower().split()
            words = [w.upper() if w.strip("()&,:").upper() in KEEP_UPPER else w for w in words]
            text = " ".join(words).replace("pdfs", "PDFs")
            out.append(f"<h3>{e(text[:1].upper() + text[1:])}</h3>")
        else:
            out.append(f"<p>{e(s)}</p>")
    if ul:
        out.append("</ul>")
    return "\n".join(out)


def write(path, content):
    f = ROOT / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content)


ORG = {"@context": "https://schema.org", "@type": "Organization", "name": "Play & Plan Paper", "url": SITE + "/",
       "logo": f"{SITE}/img/mark.png", "sameAs": [SHOP, PINTEREST, TIKTOK]}
SITE_SCHEMA = {"@context": "https://schema.org", "@type": "WebSite", "name": "Play & Plan Paper", "url": SITE + "/"}

HOME_FAQ = [
    ("How do I get my printable?", "Every product is sold through our Etsy shop. Right after checkout Etsy gives you a download link and emails it to you. Open the PDF and print."),
    ("Will it print on my home printer?", "Yes. Every pack comes in A4 and US Letter, with an ink-saver version that uses far less colour ink."),
    ("Can I print more than one copy?", "Yes, as many as your own household, party or classroom needs."),
    ("Do you post anything?", "No. Everything is a digital download, so there is no waiting and no postage."),
]
XMAS_FAQ = [
    ("What are good printable Christmas games for adults?", "Who's Most Likely To, Christmas charades, Would You Rather and the Left Right gift game all work with no setup. The Christmas Party Games pack has 12 games like these."),
    ("Which Christmas games work for all ages?", "Bingo, charades and the scavenger hunt work from about age 5 to 95."),
    ("Can I play on Christmas Day if I buy on Christmas Eve?", "Yes. Downloads are instant, so you can buy, print and play the same day."),
    ("Do the games come in A4 and US Letter?", "Yes. Every pack includes A4 and US Letter PDFs, each in full colour and ink-saver versions."),
]


def build_home():
    schema = [ORG, SITE_SCHEMA]
    best = ["ultimate-christmas-games-bundle", "christmas-party-games", "christmas-family-quiz", "christmas-bingo",
            "christmas-emoji-games", "christmas-escape-room", "secret-santa-kit", "christmas-guess-the-price"]
    tags = {"ultimate-christmas-games-bundle": "Best value", "christmas-party-games": "Bestseller"}
    body = f"""
<section class="hero">
  <div class="wrap">
    <div class="copy">
      <p class="hand-kicker">Buy at 6, playing by 7</p>
      <h1>Printable party games &amp; planners <em class="scribble">for real-life families<svg viewBox="0 0 300 18" preserveAspectRatio="none" aria-hidden="true"><path d="M4 12 C 60 4, 120 16, 180 8 S 270 6, 296 10"/></svg></em></h1>
      <p class="lede">Christmas games, family quizzes, party packs and calm, simple planners. Download the PDF, print it at home and get the party going tonight.</p>
      <div class="ctas"><a class="btn btn-pri" href="/christmas-games/">Shop Christmas games</a><a class="btn btn-sec" href="/ideas/printable-christmas-games-for-adults/">Get game ideas</a></div>
      <ul class="facts"><li>Instant PDF download</li><li>A4 + US Letter</li><li>Colour + ink-saver</li><li>UK &amp; US spellings</li></ul>
    </div>
    <div class="fan" aria-hidden="true">
      <figure class="f1"><img src="/img/p/christmas-family-quiz-1.jpg" alt="" width="900" height="900"></figure>
      <figure class="f2"><img src="/img/p/christmas-bingo-1.jpg" alt="" width="900" height="900"></figure>
      <figure class="f3"><img src="/img/p/ultimate-christmas-games-bundle-1.jpg" alt="" width="900" height="900"></figure>
      <div class="scrawl">30+ games<br>in one download!</div>
    </div>
  </div>
</section>
<div class="ribbon"><div class="wrap"><span><span class="num" id="days">–</span> days until Christmas</span><span>Nothing to post, nothing to wait for.</span><a href="/p/ultimate-christmas-games-bundle/">See the Ultimate Bundle →</a></div></div>
{finder_section()}
<section style="padding-bottom:0">
  <div class="wrap">
    <div class="sec-head"><div class="stack"><p class="eyebrow">Most loved this season</p><h2>Christmas favourites</h2></div><a class="btn btn-sec btn-sm" href="/christmas-games/">See all Christmas →</a></div>
    <div class="grid">{"".join(card(BY[s], tags.get(s)) for s in best)}</div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="sec-head"><div class="stack"><p class="eyebrow">Shop by occasion</p><h2>What are you planning?</h2></div><p>Find games and planners for every part of the year.</p></div>
    <div class="occ">
      <a href="/christmas-games/"><b>Christmas games</b><span>Quizzes, bingo, charades, hunts</span><span class="when">Now – 25 Dec</span></a>
      <a href="/p/new-years-eve-games/"><b>New Year's Eve</b><span>Games for the countdown</span><span class="when">31 Dec</span></a>
      <a href="/p/burns-night-party-pack/"><b>Burns Night</b><span>Toasts, quiz, Scots bingo, menu</span><span class="when">25 Jan</span></a>
      <a href="/p/valentines-games/"><b>Valentine's &amp; Galentine's</b><span>Couples quiz, party games</span><span class="when">14 Feb</span></a>
      <a href="/p/secret-santa-kit/"><b>Secret Santa</b><span>Questionnaires, name draw, swap games</span><span class="when">Now – Dec</span></a>
      <a href="/p/christmas-eve-box-kit/"><b>Christmas Eve box</b><span>Magic key, labels, tickets</span><span class="when">24 Dec</span></a>
      <a href="/p/date-night-murder-mystery/"><b>Date night for two</b><span>Murder mystery and couples games</span><span class="when">14 Feb</span></a>
      <a href="/p/christmas-escape-room/"><b>Christmas escape room</b><span>Save Santa's sleigh, ages 6+</span><span class="when">Now – 25 Dec</span></a>
      <a href="/p/escape-room-kids/"><b>Family escape room</b><span>Puzzles for ages 8+</span><span class="when">All year</span></a>
      <a href="/p/birthday-party-games/"><b>Birthdays &amp; retirements</b><span>Quizzes, bingo, would you rather</span><span class="when">All year</span></a>
      <a href="/party-games/"><b>Showers &amp; hen dos</b><span>Baby shower, bridal shower, hen party</span><span class="when">All year</span></a>
      <a href="/planners/"><b>Planners</b><span>ADHD cleaning, UK budget spreadsheet, chore charts</span><span class="when">New year, new plan</span></a>
    </div>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap">
    <div class="sec-head"><div class="stack"><p class="eyebrow">Just added</p><h2>New in the shop</h2></div><p>A Christmas cookie swap kit, an ugly jumper party, a giant word search, a New Year time capsule and the 2027 calendar and planner.</p></div>
    <div class="grid grid-3">{"".join(card(BY[s]) for s in ["christmas-cookie-exchange-kit", "ugly-christmas-sweater-party-kit", "giant-christmas-word-search", "nye-time-capsule", "2027-illustrated-calendar", "2027-planner"])}</div>
  </div>
</section>
<section class="band">
  <div class="wrap">
    <div class="sec-head"><div class="stack"><p class="eyebrow" style="color:var(--honey)">How it works</p><h2>From basket to game night in three steps</h2></div></div>
    <ol class="steps">
      <li><h3>Buy on Etsy</h3><p>Checkout is safe and simple through our Etsy shop.</p></li>
      <li><h3>Download the PDF</h3><p>Pick A4 or US Letter, full colour or ink-saver. It arrives in seconds.</p></li>
      <li><h3>Print and play</h3><p>A home printer is fine. Print as many copies as your family needs.</p></li>
    </ol>
    <div class="inuse"><img src="/img/inuse.jpg" alt="Printed Christmas party game sheets on a wooden table with a coffee mug and pencil" width="1200" height="900" loading="lazy"></div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="freebie">
      <div class="stack">
        <p class="eyebrow">New printables every week</p>
        <h2>Follow along for new games and ideas</h2>
        <p style="color:var(--muted)">We share new packs, game ideas and seasonal printables on Pinterest and TikTok first.</p>
      </div>
      <div class="ctas"><a class="btn btn-pri" href="{PINTEREST}" rel="noopener">Follow on Pinterest</a><a class="btn btn-sec" href="{TIKTOK}" rel="noopener">Watch on TikTok</a></div>
    </div>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap">
    <div class="sec-head"><div class="stack"><p class="eyebrow">Ideas &amp; guides</p><h2>Party ideas from the blog</h2></div><a class="btn btn-sec btn-sm" href="/ideas/">All ideas →</a></div>
    <div class="posts">{"".join(post_card(g) for g in GUIDES[:6])}</div>
  </div>
</section>
<section class="band" style="padding-block:2.5rem">
  <div class="wrap about">
    <img src="/img/mark.png" alt="" width="72" height="72" loading="lazy">
    <div class="stack">
      <h2 style="font-size:var(--step-2)">Designed in Manchester for busy hosts</h2>
      <p>Play &amp; Plan Paper makes printables that do the hard part of hosting for you. Every game is laid out to print cleanly on a home printer, every pack comes in A4 and US Letter, and there is always an ink-saver version. If something isn't right, message us and we'll fix it.</p>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="sec-head"><div class="stack"><p class="eyebrow">Questions</p><h2>Good to know</h2></div></div>
    {faq_block(HOME_FAQ, schema)}
  </div>
</section>
"""
    write("index.html", head("Play & Plan Paper | Printable Party Games & Planners",
        "Printable Christmas games, party games and simple planners. Instant download in A4 and US Letter, colour and ink-saver. Print at home tonight.",
        "", schema=schema) + body + FOOT)


def finder_section():
    rows = []
    for slug, (occ, aud, lo, hi) in FINDER.items():
        if slug in BY:
            p = BY[slug]
            rows.append({"s": slug, "n": p["name"], "short": p["short"], "occ": occ.split(), "aud": aud.split(), "min": lo, "max": hi})
    data = json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")

    def q(name, title, opts):
        chips = "".join(f'<label><input type="radio" name="{name}" value="{v}"><span>{e(l)}</span></label>' for v, l in opts)
        return f'<fieldset><legend><span class="qn">{title[0]}</span>{e(title[1:])}</legend><div class="opts">{chips}</div></fieldset>'
    return f"""<section class="finder-sec" aria-labelledby="finder-h">
  <div class="wrap finder-wrap">
    <div class="finder-card">
      <p class="hand-kicker">Not sure where to start?</p>
      <h2 id="finder-h">Find the right game in three taps</h2>
      <p class="finder-step" id="finder-step" aria-live="polite">Question 1 of 3</p>
      <form id="finder">
        {q("occ", "1What's the occasion?", OCCASIONS)}
        {q("aud", "2Who's playing?", AUDIENCES)}
        {q("size", "3How many of you?", [(f"{lo}-{hi}", l) for _, l, lo, hi in SIZES])}
      </form>
    </div>
    <div class="finder-res"><div id="finder-out" class="picks" aria-live="polite"><p class="finder-wait"><span class="hand">Your matches will land here</span>Answer the three questions and we'll pick the three packs that suit your group best.</p></div></div>
  </div>
  <script type="application/json" id="finder-data">{data}</script>
</section>"""


def trail_section():
    data = {"kids": [[p, c, r] for r, p, c in HD.HOUSE_CLUES], "ein": [[p, c] for p, c in HD.EASTER_INDOOR],
            "eout": [[p, c] for p, c in HD.EASTER_GARDEN], "bday": [[p, c] for p, c in HD.BIRTHDAY_KIDS],
            "adults": [[a, (t + ": " + c) if t != "Riddle" else c] for t, c, a in HD.HARD_RIDDLES]}
    js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    types = [("kids", "Kids at home"), ("ein", "Easter, indoors"), ("eout", "Easter, garden"), ("bday", "Birthday present"), ("adults", "Teens & adults")]
    rooms = ["Kitchen", "Living room", "Hall", "Bathroom", "Bedroom", "Anywhere"]
    return f"""<section class="trail-sec" aria-labelledby="trail-h">
  <div class="wrap">
    <div class="trail-grid">
      <form id="trail" class="trail-ctl">
        <p class="hand-kicker">Try it now</p>
        <h2 id="trail-h">Build a treasure hunt in 30 seconds</h2>
        <p>Choose the kind of hunt and how many clues. We'll put the clues in order and tell you exactly where to hide each one.</p>
        <fieldset><legend>Kind of hunt</legend><div class="opts">{"".join(f'<label><input type="radio" name="type" value="{v}"{" checked" if v == "kids" else ""}><span>{l}</span></label>' for v, l in types)}</div></fieldset>
        <fieldset id="trail-rooms"><legend>Rooms you can use</legend><div class="opts">{"".join(f'<label><input type="checkbox" name="room" value="{r}" checked><span>{r}</span></label>' for r in rooms)}</div></fieldset>
        <label class="rng">Number of clues: <b id="trail-nv">8</b><input type="range" id="trail-n" name="n" min="4" max="12" value="8"></label>
        <label class="txt">What's the treasure?<input type="text" name="prize" maxlength="60" placeholder="A box of chocolate coins"></label>
        <div class="trail-btns"><button type="button" class="btn btn-sec btn-sm" id="trail-shuffle">Shuffle the clues</button><button type="button" class="btn btn-pri btn-sm" id="trail-print">Print the trail</button></div>
      </form>
      <div class="trail-paper">
        <p class="trail-head"><span class="hand">Your trail</span><span id="trail-sum"></span></p>
        <div id="trail-out" aria-live="polite"></div>
        <p class="trail-tip">Hide the clues backwards, starting with the treasure, so none get missed.</p>
      </div>
    </div>
  </div>
  <script type="application/json" id="trail-data">{js}</script>
</section>"""


def post_card(g):
    return (f'<a class="post" href="/ideas/{g["slug"]}/"><div class="ph"><img src="/img/t/{g["image"][:-4]}.webp" alt="" loading="lazy" decoding="async" width="480" height="480"></div>'
            f'<span class="cat">{e(g["cat"])}</span><h3>{e(g["title"])}</h3><p>{e(g["teaser"])}</p></a>')


HUB_INTRO = {
    "christmas": [
        "Printable Christmas games are the easiest way to get a mixed group playing together. Nobody needs to buy a board game, learn rules or set anything up. You print, cut and play, and the same pack works for a family of four on Christmas Day or thirty people at the office party.",
        "Every pack comes in A4 with UK spellings and US Letter with US spellings, and each has an ink-saver version. Downloads are instant, so you can buy on Christmas Eve and play the same night.",
        "Not sure where to start? Bingo and the emoji games work for the widest age range. The Christmas Family Quiz suits an evening, and the Party Games pack is best for grown-ups. Use the table below or read our free guides: <a href=\"/ideas/printable-christmas-games-for-adults/\">Christmas games for adults</a>, <a href=\"/ideas/christmas-games-for-kids/\">Christmas games for kids</a> and <a href=\"/ideas/christmas-games-for-large-groups/\">games for large groups</a>.",
    ],
    "party": [
        "Party games for every occasion after Christmas: Burns Night on 25 January, Valentine's and Galentine's in February, Mother's Day, Easter egg hunts, birthdays, baby showers, hen and stag dos, retirements and weddings.",
        "Each pack is written so that guests who don't know each other still join in, and every dare can be skipped. They're instant downloads in A4 and US Letter. Where a word differs, like Mum and Mom or stag do and bachelor party, each edition uses its own.",
        "Hosting a Burns Supper? Start with our free <a href=\"/ideas/burns-night-games/\">Burns Night games and 20-question quiz</a>. Planning a hunt? See our free <a href=\"/ideas/easter-egg-hunt-clues/\">Easter egg hunt clues</a>, <a href=\"/ideas/birthday-treasure-hunt-clues/\">birthday treasure hunt clues</a> and <a href=\"/treasure-hunts/\">treasure hunt ideas</a>.",
    ],
    "planners": [
        "Planners and organisers that are calm to look at and easy to keep using: a dated 2027 planner and illustrated wall calendar with UK bank holidays, budget tools in pounds, ADHD-friendly planning and cleaning pages, chore charts for kids, and a large print activity book for older adults.",
        "Most pages are undated, so you can skip a week without wasting paper and print them again next year. The UK Budget Spreadsheet works in Google Sheets, Excel and Apple Numbers; everything else prints in A4 and US Letter.",
    ],
}

HUB_FAQ = {
    "party": [
        ("What party games work when guests don't know each other?", "Icebreakers such as Find the Guest Who, Would You Rather and bingo get strangers talking. Most of our party packs start with one."),
        ("What games can you play at a Burns Night supper?", "A Burns Night quiz, Speak Scots! word game and Burns Night bingo. The Burns Night Party Pack also has the running order and toasts."),
        ("Are the hen and stag do games embarrassing?", "No. They're fun and friendly, and anyone can pass on a dare."),
        ("Do the packs come in A4?", "Yes. Every pack includes A4 (UK spellings) and US Letter (US spellings)."),
    ],
    "planners": [
        ("Do the 2027 planner and calendar include UK bank holidays?", "Yes. The UK A4 editions start on Monday and show bank holidays for England & Wales, Scotland and Northern Ireland."),
        ("Are the planners dated?", "Only the 2027 planner and calendar. The budget, ADHD, chore and Christmas planners are undated, so you can reuse them."),
        ("Does the UK budget spreadsheet work on a phone?", "Yes. Open it in Google Sheets on a phone, tablet or computer."),
        ("Is the large print activity book suitable for care homes?", "Yes. It was made for home, care homes and day centres, with big print, no timers and no wrong answers."),
    ],
}


def build_hub(key):
    h = HUBS[key]
    items = [p for p in PRODUCTS if p["cat"] == key]
    cr, cs = crumbs([(h["h1"], None)])
    schema = [cs, {"@context": "https://schema.org", "@type": "ItemList", "name": h["h1"], "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": f"{SITE}/p/{p['slug']}/", "name": p["name"]} for i, p in enumerate(items)]}]
    chips = ""
    if h.get("chips"):
        chips = '<div class="chips" role="group" aria-label="Filter">' + "".join(
            f'<button type="button" aria-pressed="{"true" if v == "all" else "false"}" data-f="{v}">{e(l)}</button>' for v, l in h["chips"]) + "</div>"
    extra = ""
    if key == "christmas":
        extra = f"""
<section>
  <div class="wrap">
    <div class="sec-head"><div class="stack"><p class="eyebrow">Not sure which to pick?</p><h2>Find the right Christmas pack</h2></div></div>
    <div class="tbl-wrap"><table>
      <thead><tr><th>If you're hosting…</th><th>Best pack</th><th>Group size</th><th>Time to play</th></tr></thead>
      <tbody>
        <tr><td>A big family Christmas Day</td><td><a href="/p/ultimate-christmas-games-bundle/"><b>Ultimate Christmas Games Bundle</b></a></td><td>4–30</td><td>All afternoon</td></tr>
        <tr><td>A grown-ups' party</td><td><a href="/p/christmas-party-games/"><b>Christmas Party Games</b></a></td><td>6–20</td><td>1–2 hours</td></tr>
        <tr><td>A quiz night</td><td><a href="/p/christmas-family-quiz/"><b>Christmas Family Quiz</b></a></td><td>4–30</td><td>45–90 min</td></tr>
        <tr><td>A quiet night with the kids</td><td><a href="/p/kids-christmas-bundle/"><b>Kids' Christmas Fun Bundle</b></a></td><td>1–6</td><td>30–60 min</td></tr>
        <tr><td>The work Christmas do</td><td><a href="/p/office-christmas-party/"><b>Office Christmas Party Pack</b></a></td><td>8–40</td><td>1 hour</td></tr>
        <tr><td>A class at school</td><td><a href="/p/classroom-christmas/"><b>Classroom Christmas Pack</b></a></td><td>Up to 30</td><td>One lesson</td></tr>
      </tbody>
    </table></div>
  </div>
</section>
<section style="padding-top:0"><div class="wrap"><div class="sec-head"><div class="stack"><p class="eyebrow">Questions</p><h2>Christmas games FAQ</h2></div></div>{faq_block(XMAS_FAQ, schema)}</div></section>"""
    intro = "".join(f"<p>{t}</p>" for t in HUB_INTRO.get(key, []))
    intro = f'<section style="padding-top:1rem"><div class="wrap"><div class="desc">{intro}</div></div></section>' if intro else ""
    if key in HUB_FAQ:
        extra += f'<section style="padding-top:0"><div class="wrap"><div class="sec-head"><div class="stack"><p class="eyebrow">Questions</p><h2>{e(h["nav"])} FAQ</h2></div></div>{faq_block(HUB_FAQ[key], schema)}</div></section>'
    body = f"""
<div class="wrap">
  {cr}
  <div class="hub-head"><h1>{e(h["h1"])}</h1><p>{e(h["lede"])}</p></div>
  {chips}
  <div class="grid" id="hub-grid">{"".join(card(p) for p in items)}</div>
</div>
{intro}
{extra}
<section><div class="wrap"><p class="assure">All products are sold and delivered through our <a href="{SHOP}">Etsy shop</a>.</p></div></section>
"""
    write(f'{h["path"]}/index.html', head(h["title"] + " | Play & Plan Paper", h["meta"], h["path"] + "/", schema=schema) + body + FOOT)


def related(p):
    same = [x for x in PRODUCTS if x["cat"] == p["cat"] and x["slug"] != p["slug"]]
    return same[:4]


MORE = {"christmas": "More Christmas games", "party": "More party games", "planners": "More planners"}


def product_title(p):
    seo = SEO.get(p["slug"])
    if seo:
        t = seo["title"]
        return t + " | Play & Plan Paper" if len(t) + 19 <= 65 else t
    n = p["name"]
    t = f"{n} Printable | Instant PDF Download"
    if len(t) > 62:
        t = f"{n} Printable | Play & Plan Paper"
    if len(t) > 62:
        t = f"{n} | Printable PDF"
    return t


BOILER = ("instant digital download", "nothing is posted", "nothing will be posted", "a4 and us letter sizes included",
          "print at home or at a print shop", "colours may look slightly", "designed by play & plan paper",
          "personal use only", "for personal use only", "print as many copies as you need", "please don't share",
          "a4 and us letter pdfs, each in", "4 pdf files:", "this is a digital download", "© play & plan paper")
DROP_HEAD = {"WHAT YOU GET", "GOOD TO KNOW", "PERSONAL USE ONLY", "FILES", "PLEASE NOTE"}


def clean_desc(text):
    """Etsy description minus the first line and the shop boilerplate, so the page isn't a copy of the listing."""
    lines = text.split("\n", 1)[1].splitlines() if "\n" in text else []
    out = []
    for line in lines:
        low = line.strip().lower()
        if any(b in low for b in BOILER):
            continue
        out.append(line)
    # drop headings left with nothing under them
    res, i = [], 0
    while i < len(out):
        s_ = out[i].strip()
        head = s_.strip("★✈📥⌨📊🇬🇧🇺🇸 ").upper()
        if head in DROP_HEAD or (s_ and s_.isupper() and len(s_) < 40):
            j = i + 1
            while j < len(out) and not out[j].strip():
                j += 1
            nxt = out[j].strip() if j < len(out) else ""
            if not nxt or (nxt.isupper() and len(nxt) < 40):
                i = j
                continue
        res.append(out[i])
        i += 1
    return "\n".join(res).strip()


GENERIC_FAQ = [
    ("How do I get the files?", "Buy on Etsy and the download link appears straight after checkout, and is emailed to you. Nothing is posted."),
    ("Will it print on my home printer?", "Yes. Print at 100% / actual size on A4 or US Letter. There's an ink-saver version that uses much less colour ink."),
]
def bundle_nudge(p):
    if p["cat"] != "christmas" or "bundle" in p.get("filters", []):
        return ""
    if p["slug"] not in BUNDLE_PARTS:
        return ""
    b = BY["ultimate-christmas-games-bundle"]
    return (f'<a class="nudge" href="/p/{b["slug"]}/"><img src="/img/t/{b["slug"]}-1.webp" alt="" width="72" height="72" loading="lazy">'
            f'<span><b>Hosting more than one game?</b> This pack is also in the Ultimate Christmas Games Bundle: six packs, 30+ games, for much less than buying them one by one. <u>See the bundle →</u></span></a>')


BUNDLE_PARTS = {"christmas-party-games", "christmas-family-quiz", "christmas-bingo", "christmas-scavenger-hunt",
                "office-christmas-party", "christmas-dinner-table"}


def build_product(p):
    hub = HUBS[p["cat"]]
    seo = SEO.get(p["slug"], {})
    cr, cs = crumbs([(hub["h1"], hub["path"] + "/"), (p["name"], None)])
    n = img_count(p["slug"])
    imgs = [f"/img/p/{p['slug']}-{i + 1}.jpg" for i in range(n)]
    first_para = next((l.strip() for l in p["description"].splitlines() if l.strip()), "")
    if seo.get("meta"):
        meta = seo["meta"]
    else:
        meta = (first_para[:150].rsplit(" ", 1)[0] + "…") if len(first_para) > 155 else first_para
    lede = seo.get("answer", first_para)
    thumbs = "".join(
        f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-src="{src}" aria-label="Photo {i + 1}"><img src="{src}" alt="{e(p['name'])} printable, page {i + 1}" loading="lazy"></button>'
        for i, src in enumerate(imgs)) if n > 1 else ""
    facts = "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in seo.get("facts", []))
    schema = [cs]
    sections = ""
    if seo.get("best"):
        sections += f'<h2>Perfect for</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in seo["best"])}</ul>'
    if seo.get("how"):
        sections += f'<h2>How to use it</h2><ol>{"".join(f"<li>{e(x)}</li>" for x in seo["how"])}</ol>'
    inside = clean_desc(p["description"])
    if inside:
        sections += f'<h2>What\'s inside</h2>{desc_html(inside)}'
    faqs = list(seo.get("faq", [])) + GENERIC_FAQ
    sections += f'<h2 id="faq">{e(p["name"])} FAQ</h2>{faq_block(faqs, schema)}'
    gl = [g for g in (BYG.get(s_) for s_ in seo.get("guides", [])) if g]
    if gl:
        sections += '<h2>Free ideas to go with it</h2><ul>' + "".join(
            f'<li><a href="/ideas/{g["slug"]}/">{e(g["title"])}</a></li>' for g in gl) + "</ul>"
    sections += f'<p>Browse all <a href="/{hub["path"]}/">{e(hub["h1"].lower())}</a> or our <a href="/ideas/">party ideas and guides</a>.</p>'
    body = f"""
<div class="wrap">
  {cr}
  <div class="pdp">
    <div class="gallery">
      <div class="main"><img id="pdp-main" src="{imgs[0]}" alt="{e(p['name'])} printable, cover page" width="900" height="900"></div>
      <div class="thumbs">{thumbs}</div>
    </div>
    <div class="buybox">
      <p class="eyebrow">{e(hub['nav'])} · {e(p.get('kind', 'printable PDF'))}</p>
      <h1>{e(p['name'])}</h1>
      <p class="lede-sm">{e(lede)}</p>
      <a class="btn btn-pri" href="{p['etsy']}" rel="noopener">See price &amp; buy on Etsy</a>
      <dl class="spec">{facts}<dt>Format</dt><dd>{e(p.get("format", "Digital download"))}</dd><dt>Sizes</dt><dd>{e(p.get("sizes", "A4 and US Letter"))}</dd><dt>Delivery</dt><dd>Instant, straight after checkout</dd></dl>
      <p class="assure">{e(p.get("assure", "Secure checkout through Etsy. Print as many copies as you need for your own household."))}</p>
      {bundle_nudge(p)}
    </div>
  </div>
  <div class="desc">{sections}</div>
</div>
<section>
  <div class="wrap">
    <div class="sec-head"><div class="stack"><p class="eyebrow">You might also like</p><h2>{e(MORE[p['cat']])}</h2></div><a class="btn btn-sec btn-sm" href="/{hub['path']}/">See all →</a></div>
    <div class="grid">{"".join(card(x) for x in related(p))}</div>
  </div>
</section>
<div class="buybar"><div class="wrap"><span><b>{e(p['name'])}</b><small>Instant download</small></span><a class="btn btn-pri btn-sm" href="{p['etsy']}" rel="noopener">Buy on Etsy</a></div></div>
"""
    write(f"p/{p['slug']}/index.html",
          head(product_title(p), meta, f"p/{p['slug']}/", og_img=imgs[0][1:], og_type="product", schema=schema) + body + FOOT)


def build_guides():
    cr, cs = crumbs([("Ideas", None)])
    body = f"""
<div class="wrap">
  {cr}
  <div class="hub-head"><h1>Party ideas &amp; guides</h1><p>Game ideas, hosting tips and planning help, tested at real family parties.</p></div>
  <div class="posts" style="padding-bottom:3rem">{"".join(post_card(g) for g in GUIDES)}</div>
</div>"""
    write("ideas/index.html", head("Party Ideas & Printable Game Guides | Play & Plan Paper",
        "Christmas game ideas, party hosting tips and printable planning guides from Play & Plan Paper.", "ideas/", schema=[cs]) + body + FOOT)
    for g in GUIDES:
        cr, cs = crumbs([("Ideas", "ideas/"), (g["title"], None)])
        schema = [cs, {"@context": "https://schema.org", "@type": "Article", "headline": g["title"],
                       "image": f"{SITE}/img/p/{g['image']}", "datePublished": g["date"], "dateModified": g["date"],
                       "author": {"@type": "Organization", "name": "Play & Plan Paper", "url": SITE + "/"}}]
        toc = "".join(f'<a href="#{sid}">{e(t)}</a>' for sid, t in g["toc"])
        body = f"""
<div class="wrap">
  {cr}
  <div class="article">
    <article class="prose">
      <h1>{e(g['title'])}</h1>
      <p class="by">By Play &amp; Plan Paper · Updated {datetime.date.fromisoformat(g['date']).strftime('%-d %B %Y')} · {g['mins']} min read</p>
      <div class="answer"><b>Quick answer:</b> {e(g['answer'])}</div>
      <details class="toc-m"><summary>In this guide</summary>{toc}<a href="#faq">FAQ</a></details>
      {g['html']}
      <h2 id="faq">FAQ</h2>
      {faq_block(g['faq'], schema)}
    </article>
    <aside class="toc" aria-label="In this guide"><span class="hand">In this guide</span>{toc}<a href="#faq">FAQ</a></aside>
  </div>
</div>"""
        write(f"ideas/{g['slug']}/index.html",
              head(g["seo_title"], g["meta"], f"ideas/{g['slug']}/", og_img="img/p/" + g["image"], og_type="article", schema=schema) + body + FOOT)


def build_hunts_hub():
    cr, cs = crumbs([("Treasure hunts", None)])
    schema = [cs, {"@context": "https://schema.org", "@type": "ItemList", "name": "Treasure hunt and scavenger hunt guides", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": f"{SITE}/ideas/{g['slug']}/", "name": g["title"]} for i, g in enumerate(HUNT_GUIDES)]}]
    packs = ["easter-egg-hunt", "kids-birthday-treasure-hunt", "christmas-scavenger-hunt", "escape-room-kids", "christmas-escape-room", "winter-activity-pack-for-kids"]
    body = f"""
<div class="wrap">
  {cr}
  <div class="hub-head"><h1>Treasure hunt &amp; scavenger hunt ideas</h1><p>Rhyming clues, riddles and things-to-find lists for every age, from toddlers to grown-ups. Each guide has the answers and a set-up plan, so you can run a hunt in 10 minutes.</p></div>
</div>
{trail_section()}
<section style="padding-top:0">
  <div class="wrap">
    <div class="sec-head"><div class="stack"><p class="eyebrow">Guides</p><h2>Clues, riddles and lists</h2></div></div>
    <div class="posts">{"".join(post_card(g) for g in HUNT_GUIDES)}</div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="sec-head"><div class="stack"><p class="eyebrow">Which hunt?</p><h2>Pick a hunt by age and occasion</h2></div></div>
    <div class="tbl-wrap"><table>
      <thead><tr><th>Who's hunting</th><th>Best idea</th><th>Time</th></tr></thead>
      <tbody>
        <tr><td>Toddlers, ages 2 to 4</td><td><a href="/ideas/indoor-scavenger-hunt-for-kids/">Indoor scavenger hunt</a> (colours and shapes)</td><td>10 min</td></tr>
        <tr><td>Kids, ages 4 to 10</td><td><a href="/ideas/treasure-hunt-clues-for-kids/">Rhyming treasure hunt clues</a></td><td>15 to 25 min</td></tr>
        <tr><td>Easter Sunday</td><td><a href="/ideas/easter-egg-hunt-clues/">Easter egg hunt clues</a> (indoor or garden)</td><td>20 min</td></tr>
        <tr><td>A birthday</td><td><a href="/ideas/birthday-treasure-hunt-clues/">Birthday clues that lead to the present</a></td><td>15 min</td></tr>
        <tr><td>A walk or a park</td><td><a href="/ideas/nature-scavenger-hunt/">Nature scavenger hunt</a> for the season</td><td>30 to 60 min</td></tr>
        <tr><td>Teens and adults</td><td><a href="/ideas/treasure-hunt-riddles-for-teens-and-adults/">Hard riddles, anagrams and codes</a></td><td>20 to 40 min</td></tr>
      </tbody>
    </table></div>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap">
    <div class="sec-head"><div class="stack"><p class="eyebrow">Ready to print</p><h2>Printable hunts and puzzle packs</h2></div><a class="btn btn-sec btn-sm" href="{SHOP}">All on Etsy →</a></div>
    <div class="grid">{"".join(card(BY[s]) for s in packs if s in BY)}</div>
  </div>
</section>
<section style="padding-top:0"><div class="wrap"><div class="sec-head"><div class="stack"><p class="eyebrow">Questions</p><h2>Treasure hunt FAQ</h2></div></div>{faq_block(HUNT_FAQ, schema)}</div></section>
"""
    write("treasure-hunts/index.html", head("Treasure Hunt Clues, Riddles & Scavenger Hunt Ideas | Play & Plan Paper",
        "Treasure hunt and scavenger hunt ideas for every age: rhyming clues for kids, Easter egg hunt clues, birthday hunts, nature lists and hard riddles for adults, all with answers.",
        "treasure-hunts/", og_img="img/p/easter-egg-hunt-1.jpg", schema=schema) + body + FOOT)


def build_about():
    cr, cs = crumbs([("About", None)])
    body = f"""
<div class="wrap" style="padding-bottom:3rem">
  {cr}
  <div class="prose" style="padding-top:1rem">
    <h1>About Play &amp; Plan Paper</h1>
    <p>Play &amp; Plan Paper is a small printables shop based in Manchester, England. We make party games and planners that you can buy, download and print in minutes, so the fun part of hosting starts sooner.</p>
    <h2>What makes our printables different</h2>
    <ul><li>Every pack comes in A4 and US Letter, with UK spellings in the A4 edition and US spellings in the Letter edition.</li><li>There is an ink-saver version of every page, because colour ink is expensive.</li><li>Games are written to work for mixed ages, so nobody sits out.</li><li>Pages are checked by hand before they go in the shop.</li></ul>
    <h2>What we make</h2>
    <ul><li><a href="/christmas-games/">Printable Christmas games</a>: quizzes, bingo, escape rooms, Secret Santa kits and party games for family, kids and the office.</li><li><a href="/party-games/">Party games for the rest of the year</a>: Burns Night, Valentine's and Galentine's, Mother's Day, Easter, birthdays, showers, hen and stag dos.</li><li><a href="/planners/">Planners and organisers</a>: a 2027 planner and calendar with UK bank holidays, budget tools in pounds, ADHD-friendly planners and chore charts.</li><li><a href="/treasure-hunts/">Treasure hunts</a>: free clues and riddles for every age, plus printable hunts.</li></ul>
    <h2>Free guides</h2>
    <p>We also write free, no-sign-up guides with game ideas and answers, such as <a href="/ideas/christmas-quiz-questions-and-answers/">40 Christmas quiz questions and answers</a>, <a href="/ideas/easter-egg-hunt-clues/">Easter egg hunt clues</a> and <a href="/ideas/treasure-hunt-riddles-for-teens-and-adults/">treasure hunt riddles for teens and adults</a>. See <a href="/ideas/">all guides</a>.</p>
    <h2>How to buy</h2>
    <p>All our printables are sold through our <a href="{SHOP}">Etsy shop</a>, which handles payment and delivers your download straight away.</p>
    <h2>Get in touch</h2>
    <p>Questions, a problem with a file, or an idea for a game you'd like us to make? Message us on Etsy or email <span class="mail-inline">hello@playandplanpaper.com</span>.</p>
  </div>
</div>"""
    write("about/index.html", head("About Play & Plan Paper | Printable Games & Planners",
        "Play & Plan Paper is a small Manchester shop making printable party games, Christmas games and planners in A4 and US Letter, with ink-saver versions.", "about/", schema=[cs]) + body + FOOT)


def build_404():
    body = """<div class="wrap" style="padding-block:4rem"><div class="prose"><h1>That page has wandered off</h1><p>It may have moved. Try the <a href="/christmas-games/">Christmas games</a>, <a href="/party-games/">party games</a> or <a href="/planners/">planners</a>, or go back to the <a href="/">home page</a>.</p></div></div>"""
    write("404.html", head("Page not found | Play & Plan Paper", "This page could not be found.", "404.html").replace('<link rel="canonical"', '<meta name="robots" content="noindex">\n<link rel="canonical"') + body + FOOT)


def build_seo_files():
    urls = [(u, TODAY) for u in ["", "christmas-games/", "party-games/", "planners/", "treasure-hunts/", "ideas/", "about/"] + [f"p/{p['slug']}/" for p in PRODUCTS]] + [(f"ideas/{g['slug']}/", g["date"]) for g in GUIDES]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{SITE}/{u}</loc><lastmod>{d}</lastmod></url>\n" for u, d in urls) + "</urlset>\n"
    write("sitemap.xml", xml)
    write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /_build/\n\nSitemap: {SITE}/sitemap.xml\n")
    write("_headers", "/img/*\n  Cache-Control: public, max-age=2592000\n/style.css\n  Cache-Control: public, max-age=604800\n/site.js\n  Cache-Control: public, max-age=604800\n/_build/*\n  X-Robots-Tag: noindex\n")
    write(f"{INDEXNOW_KEY}.txt", INDEXNOW_KEY + "\n")
    lines = ["# Play & Plan Paper", "",
             "> Printable party games and planners from a small shop in Manchester, England. Every product is an instant PDF download in A4 and US Letter, with full-colour and ink-saver versions, sold through our Etsy shop.", "",
             "Key facts:",
             "- Shop: " + SHOP + " (Etsy handles payment and the instant download; nothing is posted)",
             "- Sizes: A4 (UK spellings) and US Letter (US spellings); ink-saver version of every page",
             "- Licence: personal use, print as many copies as your own household, party or classroom needs",
             "- Best value Christmas pack: Ultimate Christmas Games Bundle (30+ games): " + SITE + "/p/ultimate-christmas-games-bundle/", "",
             "## Guides (free game ideas, answers and printable tips)"]
    lines += [f"- [{g['title']}]({SITE}/ideas/{g['slug']}/): {g['answer']}" for g in GUIDES]
    for k, h in HUBS.items():
        lines += ["", f"## {h['h1']}", f"{h['lede']}", f"- [See all: {h['h1']}]({SITE}/{h['path']}/)"]
        lines += [f"- [{p['name']}]({SITE}/p/{p['slug']}/): {p['short']}" for p in PRODUCTS if p["cat"] == k]
    lines += ["", "## Treasure hunts and scavenger hunts", f"- [Treasure hunt and scavenger hunt ideas]({SITE}/treasure-hunts/): clues, riddles and lists for every age"]
    lines += ["", "## About", f"- [About Play & Plan Paper]({SITE}/about/)", "- Contact: hello@playandplanpaper.com", ""]
    write("llms.txt", "\n".join(lines))
    write("_redirects", "/shop " + SHOP + " 302\n/etsy " + SHOP + " 302\n/pinterest " + PINTEREST + " 302\n/tiktok " + TIKTOK + " 302\n")


def make_thumbs():
    from PIL import Image
    out = ROOT / "img" / "t"
    out.mkdir(exist_ok=True)
    srcs = set((ROOT / "img" / "p").glob("*-1.jpg")) | set((ROOT / "img" / "p").glob("ideas-*.jpg")) | {ROOT / "img" / "p" / g["image"] for g in GUIDES}
    for src in sorted(srcs):
        dst = out / (src.stem + ".webp")
        if dst.exists() and dst.stat().st_mtime >= src.stat().st_mtime:
            continue
        Image.open(src).convert("RGB").resize((480, 480), Image.LANCZOS).save(dst, "WEBP", quality=80, method=6)


def build_assets():
    css = (B / "base.css").read_text() + (B / "extra.css").read_text()
    write("style.css", css)
    shutil.copy(B / "site.js", ROOT / "site.js")


if __name__ == "__main__":
    build_assets()
    build_home()
    for k in HUBS:
        build_hub(k)
    make_thumbs()
    for p in PRODUCTS:
        build_product(p)
    build_guides()
    build_hunts_hub()
    build_about()
    build_404()
    build_seo_files()
    print("Built", 7 + len(PRODUCTS) + len(GUIDES), "pages")
