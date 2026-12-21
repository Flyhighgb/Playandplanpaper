"""Build playandplanpaper.com v2: free printable makers.

Run from the repo root:  python3 _build/v2/site.py
Writes static pages into the repo root (Cloudflare Pages serves it as-is).
"""
import datetime as dt
import html
import json
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))

import hunts_data as HD  # noqa: E402
from data import BINGO, CHORES, GENERIC_CHORES, MONTHS  # noqa: E402
from guides import GUIDES as _G  # noqa: E402
from guides_hunts import HUNT_GUIDES  # noqa: E402
from guides_seasonal import SEASONAL_GUIDES  # noqa: E402
from guides_xmas import XMAS_GUIDES  # noqa: E402
from guides_xmas2 import XMAS_GUIDES2  # noqa: E402

SITE = "https://playandplanpaper.com"
NAME = "Play & Plan Paper"
TODAY = dt.date.today().isoformat()
VER = "1"
e = lambda s: html.escape(str(s), quote=True)  # noqa: E731
PAGES = []  # (path, priority) for the sitemap

# ------------------------------------------------------------------ UK dates (mirrors app.js)


def easter(y):
    a, b, c = y % 19, y // 100, y % 100
    d, ee = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l_ = (32 + 2 * ee + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l_) // 451
    mo = (h + l_ - 7 * m + 114) // 31
    da = (h + l_ - 7 * m + 114) % 31 + 1
    return dt.date(y, mo, da)


def nth(y, m, wd, n):
    """wd: 0=Mon..6=Sun; n=-1 for last."""
    if n > 0:
        d = dt.date(y, m, 1)
        while d.weekday() != wd:
            d += dt.timedelta(1)
        return d + dt.timedelta(7 * (n - 1))
    d = (dt.date(y + (m == 12), m % 12 + 1, 1)) - dt.timedelta(1)
    while d.weekday() != wd:
        d -= dt.timedelta(1)
    return d


def holidays(y, region="ew"):
    out = {}
    fixed = [(dt.date(y, 1, 1), "New Year's Day")]
    if region == "sco":
        fixed.append((dt.date(y, 1, 2), "2nd January"))
    if region == "ni":
        fixed += [(dt.date(y, 3, 17), "St Patrick's Day"), (dt.date(y, 7, 12), "Battle of the Boyne")]
    if region == "sco":
        fixed.append((dt.date(y, 11, 30), "St Andrew's Day"))
    fixed += [(dt.date(y, 12, 25), "Christmas Day"), (dt.date(y, 12, 26), "Boxing Day")]
    es = easter(y)
    out[es - dt.timedelta(2)] = "Good Friday"
    if region != "sco":
        out[es + dt.timedelta(1)] = "Easter Monday"
    out[nth(y, 5, 0, 1)] = "Early May bank holiday"
    out[nth(y, 5, 0, -1)] = "Spring bank holiday"
    out[nth(y, 8, 0, 1) if region == "sco" else nth(y, 8, 0, -1)] = "Summer bank holiday"
    for d, n in fixed:
        if d.weekday() < 5:
            out[d] = n
    for d, n in fixed:
        if d.weekday() >= 5:
            while d.weekday() >= 5 or d in out:
                d += dt.timedelta(1)
            out[d] = n + " (substitute day)"
    return dict(sorted(out.items()))


def special(y):
    es = easter(y)
    s = {}

    def put(d, t):
        s[d] = s[d] + " · " + t if d in s else t
    put(dt.date(y, 1, 25), "Burns Night"); put(dt.date(y, 2, 14), "Valentine's Day"); put(es - dt.timedelta(47), "Pancake Day")
    put(dt.date(y, 3, 1), "St David's Day"); put(es - dt.timedelta(21), "Mother's Day"); put(dt.date(y, 3, 17), "St Patrick's Day")
    put(nth(y, 3, 6, -1), "Clocks go forward"); put(dt.date(y, 4, 1), "April Fools' Day"); put(es, "Easter Sunday"); put(dt.date(y, 4, 23), "St George's Day")
    put(nth(y, 6, 6, 3), "Father's Day"); put(dt.date(y, 10, 31), "Halloween"); put(nth(y, 10, 6, -1), "Clocks go back"); put(dt.date(y, 11, 5), "Bonfire Night")
    put(nth(y, 11, 6, 2), "Remembrance Sunday"); put(dt.date(y, 11, 30), "St Andrew's Day"); put(dt.date(y, 12, 24), "Christmas Eve"); put(dt.date(y, 12, 31), "New Year's Eve")
    return s


def month_sheet(y, m):
    """Server-rendered A4 landscape month calendar (same markup as app.js)."""
    hol, spec = holidays(y, "ew"), special(y)
    first = dt.date(y, m, 1)
    lead = first.weekday()
    days = ((dt.date(y + (m == 12), m % 12 + 1, 1)) - first).days
    weeks = -(-(lead + days) // 7)
    h = [f'<div class="sheet-wrap"><div class="sheet land"><div class="cal-head"><span class="m">{MONTHS[m-1]}</span><span class="y">{y}</span></div>',
         f'<div class="cal" style="grid-template-rows:auto repeat({weeks},1fr)">']
    for n in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]:
        h.append(f'<div class="dow">{n}</div>')
    for i in range(weeks * 7):
        d = first + dt.timedelta(i - lead)
        inm = d.month == m
        cls = "d" + ("" if inm else " out") + (" wk" if d.weekday() >= 5 else "")
        h.append(f'<div class="{cls}"><b>{d.day}</b>')
        if inm:
            if d in hol:
                h.append(f'<i class="bh">{e(hol[d])}</i>')
            if d in spec:
                h.append(f"<i>{e(spec[d])}</i>")
        h.append("</div>")
    h.append('</div><div class="s-foot"><span>Bank holidays: England &amp; Wales</span><span>playandplanpaper.com</span></div></div></div>')
    return "".join(h)


def year_sheet(y):
    hol = holidays(y, "ew")
    h = [f'<div class="sheet-wrap"><div class="sheet land"><div class="cal-head"><span class="m">{y}</span><span class="y">Year planner</span></div><div class="yr">']
    for m in range(1, 13):
        first = dt.date(y, m, 1)
        lead = first.weekday()
        days = ((dt.date(y + (m == 12), m % 12 + 1, 1)) - first).days
        h.append(f'<div class="mini"><h4>{MONTHS[m-1]}</h4><table><tr>' + "".join(f"<th>{c}</th>" for c in "MTWTFSS") + "</tr><tr>" + "<td></td>" * lead)
        for d in range(1, days + 1):
            dd = dt.date(y, m, d)
            c = (["bh"] if dd in hol else []) + (["wk"] if dd.weekday() >= 5 else [])
            title = f' title="{e(hol[dd])}"' if dd in hol else ""
            h.append(f'<td class="{" ".join(c)}"{title}>{d}</td>')
            if (lead + d) % 7 == 0 and d < days:
                h.append("</tr><tr>")
        h.append("</tr></table></div>")
    h.append('</div><div class="s-foot"><span>Highlighted: UK bank holidays (England &amp; Wales)</span><span>playandplanpaper.com</span></div></div></div>')
    return "".join(h)


# ------------------------------------------------------------------ layout

NAV = [("calendar", "Calendars", "/calendar-maker/"), ("bingo", "Bingo cards", "/bingo-card-generator/"),
       ("chart", "Chore charts", "/chore-chart-maker/"), ("hunt", "Treasure hunts", "/treasure-hunt-generator/"),
       ("quiz", "Quiz sheets", "/quiz-answer-sheet-maker/"), ("ideas", "Ideas", "/ideas/")]

LOGO = ('<svg width="30" height="30" viewBox="0 0 30 30" aria-hidden="true"><rect x="5" y="2" width="20" height="26" rx="1.5" fill="#fff" stroke="#1B2A6B" stroke-width="2"/>'
        '<path d="M9 9h12M9 13h12M9 17h8" stroke="#AEBCD6" stroke-width="1.6"/><path d="M8 21.5h14" stroke="#FFE45C" stroke-width="5"/><path d="M9 21.5h9" stroke="#1B2A6B" stroke-width="1.8"/></svg>')


def org_schema():
    return {"@context": "https://schema.org", "@type": "Organization", "name": NAME, "url": SITE + "/", "logo": SITE + "/favicon.png",
            "description": "Free printable makers for UK families, teachers and party hosts: calendars, bingo cards, chore charts, treasure hunts and quiz sheets."}


def crumbs(items):
    parts = ['<a href="/">Home</a>'] + [f'<a href="{p}">{e(n)}</a>' if p else e(n) for n, p in items]
    schema = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement":
              [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}] +
              [{"@type": "ListItem", "position": i + 2, "name": n, **({"item": SITE + p} if p else {})} for i, (n, p) in enumerate(items)]}
    return f'<nav class="crumbs wrap" aria-label="Breadcrumb">{" › ".join(parts)}</nav>', schema


def faq_html(faqs, schema):
    if not faqs:
        return ""
    schema.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faqs]})
    return '<div class="faq">' + "".join(f"<details><summary>{e(q)}</summary><p>{a}</p></details>" for q, a in faqs) + "</div>"


def page(path, title, meta, body, schema=(), nav=None, prio=0.6, og_type="website", noindex=False):
    full = title if len(title) + len(NAME) + 3 > 66 else f"{title} | {NAME}"
    nav_html = "".join(f'<a href="{u}"{" aria-current=\"page\"" if k == nav else ""}>{n}</a>' for k, n, u in NAV)
    sc = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schema)
    canon = SITE + path
    doc = f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(meta)}">
<link rel="canonical" href="{canon}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<meta property="og:type" content="{og_type}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(meta)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE}/og.png"><meta property="og:site_name" content="{NAME}"><meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1B2A6B">
<link rel="icon" href="/favicon.png"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preload" href="/fonts/schibsted.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={VER}">
{sc}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap"><a class="brand" href="/">{LOGO}Play &amp; Plan Paper</a><nav class="nav" aria-label="Main">{nav_html}</nav></div></header>
<main id="main">
{body}
</main>
{FOOTER}
<script src="/assets/app.js?v={VER}" defer></script>
</body>
</html>
"""
    out = ROOT / path.strip("/") / "index.html" if path != "/404.html" else ROOT / "404.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc)
    if not noindex:
        PAGES.append((path, prio))


FOOTER = """<footer class="foot"><div class="wrap">
<div class="about"><a class="brand" href="/" style="color:#fff">Play &amp; Plan Paper</a><p style="margin-top:.6rem;max-width:34ch">Free printable makers for home, school and parties. Fill it in, print it on A4, use it today. No sign-up.</p></div>
<div><h3>Make</h3><ul><li><a href="/calendar-maker/">Calendar maker</a></li><li><a href="/bingo-card-generator/">Bingo card generator</a></li><li><a href="/chore-chart-maker/">Chore chart maker</a></li><li><a href="/reward-chart-maker/">Reward chart maker</a></li><li><a href="/treasure-hunt-generator/">Treasure hunt generator</a></li><li><a href="/quiz-answer-sheet-maker/">Quiz answer sheets</a></li></ul></div>
<div><h3>Print today</h3><ul><li><a href="/printable-calendar-2027/">2027 calendar</a></li><li><a href="/printable-calendar-2027/january/">January 2027 calendar</a></li><li><a href="/bingo-card-generator/90-ball-bingo-tickets/">90-ball bingo tickets</a></li><li><a href="/bingo-card-generator/road-trip/">Car bingo</a></li><li><a href="/ideas/burns-night-games/">Burns Night quiz</a></li></ul></div>
<div><h3>About</h3><ul><li><a href="/about/">About us</a></li><li><a href="/ideas/">All ideas and guides</a></li><li><a href="/privacy/">Privacy</a></li></ul></div>
<p class="base">© """ + str(dt.date.today().year) + """ Play &amp; Plan Paper, Manchester. Everything here is free to print for home, school and community use.</p>
</div></footer>"""


def tool_shell(form_html, tool, lede_h1, lede_p, crumbs_html, stage_id="stage", extra_data=None, fitmax=1):
    shuffle = '<button type="button" class="btn btn-sm" data-shuffle>Shuffle</button>' if tool in ("bingo", "hunt") else ""
    data = f'<script type="application/json" id="tool-data">{json.dumps(extra_data, ensure_ascii=False)}</script>' if extra_data else ""
    return f"""{crumbs_html}
<header class="page-head wrap"><h1>{lede_h1}</h1><p>{lede_p}</p></header>
<section class="tool" aria-label="Maker">
  <form class="panel" data-tool="{tool}" data-stage="{stage_id}">{form_html}
    <button type="button" class="btn btn-print" data-print>Print or save as PDF</button>
    <p class="tip">Printing tip: choose A4, scale 100% and turn off headers and footers.</p>
  </form>
  <div class="stage" id="{stage_id}" data-fit="{fitmax}">
    <div class="stage-bar"><span class="count">Preview</span><span>{shuffle}</span></div>
    <div class="sheets" aria-live="polite"></div>
  </div>
</section>
<div class="printbar"><span>Your printable is ready</span><button type="button" class="btn btn-print btn-sm" data-print>Print</button></div>
{data}"""


def sel(name, opts, val):
    return f'<select name="{name}" id="f-{name}">' + "".join(
        f'<option value="{e(v)}"{" selected" if str(v) == str(val) else ""}>{e(t)}</option>' for v, t in opts) + "</select>"


def seg(name, opts, val, label):
    return (f'<div class="field"><span class="lab">{label}</span><div class="seg" role="radiogroup" aria-label="{label}">' +
            "".join(f'<label><input type="radio" name="{name}" value="{v}"{" checked" if v == val else ""}>{t}</label>' for v, t in opts) + "</div></div>")


def app_schema(name, path, desc):
    return {"@context": "https://schema.org", "@type": "WebApplication", "name": name, "url": SITE + path, "applicationCategory": "UtilitiesApplication",
            "operatingSystem": "Any (web browser)", "description": desc, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "GBP"},
            "publisher": {"@type": "Organization", "name": NAME}}


def how(steps):
    return "<h2>How to use it</h2><ol>" + "".join(f"<li>{s}</li>" for s in steps) + "</ol>"


def lower(copy_html, faqs, schema, pills="", guides=()):
    g = ""
    if guides:
        g = '<h2>Free ideas to go with it</h2><ul>' + "".join(f'<li><a href="/ideas/{s}/">{e(GBY[s]["title"])}</a></li>' for s in guides if s in GBY) + "</ul>"
    return f"""<section class="sec"><div class="wrap copy">{copy_html}{pills}{g}<h2>Questions</h2>{faq_html(faqs, schema)}</div></section>"""


# ------------------------------------------------------------------ guides (kept, restyled, products swapped for tools)

GUIDES = SEASONAL_GUIDES + XMAS_GUIDES2 + XMAS_GUIDES + _G + HUNT_GUIDES
GBY = {g["slug"]: g for g in GUIDES}


def guide_tool(slug):
    s = slug
    if "burns" in s:
        return ("/bingo-card-generator/burns-night/", "Make Burns Night bingo cards", "Free bingo cards for your Burns Supper, every card different.")
    if "easter" in s:
        return ("/treasure-hunt-generator/easter/", "Make your own Easter egg hunt", "Pick your hiding places and print ready-made clue cards plus a setup sheet.")
    if "birthday" in s:
        return ("/treasure-hunt-generator/birthday/", "Make a birthday treasure hunt", "Tick the hiding places in your home and print the clue cards in a minute.")
    if any(k in s for k in ("treasure", "scavenger", "hunt", "riddle")):
        return ("/treasure-hunt-generator/", "Make your own treasure hunt", "Choose an age and your hiding places, and print the clue cards plus a setup sheet.")
    if "quiz" in s:
        return ("/quiz-answer-sheet-maker/", "Print quiz answer sheets", "Team answer sheets and a scoreboard for any number of rounds, free.")
    if "secret-santa" in s or "office" in s:
        return ("/bingo-card-generator/christmas/", "Make Christmas bingo for the office", "Up to 60 different cards for the team, with a calling sheet.")
    return ("/bingo-card-generator/christmas/", "Make Christmas bingo cards", "Every card different, for 4 people or 40. Free to print on A4.")


def cta(t):
    u, h, p = t
    return f'<div class="toolcta"><b>{e(h)}</b><p>{e(p)}</p><a class="btn btn-print btn-sm" href="{u}">Open the free maker</a></div>'


def build_guides():
    for g in GUIDES:
        t = guide_tool(g["slug"])
        body_html = re.sub(r'<div class="inline-prod">.*?</div></div>', lambda m: cta(t), g["html"], flags=re.S)
        body_html = re.sub(r'href="/p/[^"]*"', f'href="{t[0]}"', body_html)
        body_html = body_html.replace('href="/treasure-hunts/"', 'href="/treasure-hunt-generator/"').replace('href="/christmas-games/"', 'href="/ideas/"')
        cr, cs = crumbs([("Ideas", "/ideas/"), (g["title"], None)])
        schema = [cs, {"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["meta"],
                       "datePublished": g["date"], "dateModified": g["date"], "author": {"@type": "Organization", "name": NAME},
                       "publisher": {"@type": "Organization", "name": NAME, "logo": {"@type": "ImageObject", "url": SITE + "/favicon.png"}},
                       "mainEntityOfPage": SITE + f"/ideas/{g['slug']}/"}]
        toc = "".join(f'<a href="#{i}">{e(l)}</a>' for i, l in g["toc"])
        date = dt.date.fromisoformat(g["date"]).strftime("%-d %B %Y")
        body = f"""{cr}
<div class="wrap article">
  <article class="prose">
    <h1 style="font-size:clamp(2rem,4.4vw,3rem)">{e(g['title'])}</h1>
    <p class="meta">By {NAME}. Updated {date}. {g['mins']} minute read.</p>
    <p class="answer"><b>Quick answer:</b> {g['answer']}</p>
    {body_html}
    <h2 id="faq">Questions</h2>{faq_html(g['faq'], schema)}
  </article>
  <aside class="side">{cta(t)}<nav aria-label="In this guide"><b>In this guide</b>{toc}</nav></aside>
</div>"""
        page(f"/ideas/{g['slug']}/", g["seo_title"], g["meta"], body, schema, nav="ideas", prio=0.7, og_type="article")
    # index
    cats = {}
    for g in GUIDES:
        cats.setdefault(g["cat"], []).append(g)
    lists = "".join(f'<h2 style="margin:2.2rem 0 .6rem">{e(c)}</h2><ul class="guide-list">' + "".join(
        f'<li><a href="/ideas/{g["slug"]}/">{e(g["title"])}</a><span>{e(g["teaser"])}</span></li>' for g in gs) + "</ul>" for c, gs in cats.items())
    cr, cs = crumbs([("Ideas", None)])
    page("/ideas/", "Party Game Ideas, Quiz Questions & Treasure Hunt Clues",
         "Free guides with game ideas, quiz questions and answers, treasure hunt clues and riddles for families, classrooms and parties.",
         f'{cr}<header class="page-head wrap"><h1>Ideas and guides</h1><p>Free game ideas, quiz questions with answers, and treasure hunt clues you can use straight from your phone.</p></header><section class="wrap" style="padding-bottom:4rem">{lists}</section>',
         [cs], nav="ideas", prio=0.7)


# ------------------------------------------------------------------ calendar


def calendar_form(y=2027, m="0"):
    years = [(v, v) for v in range(2026, 2031)]
    months = [("all", "All 12 months"), ("year", "Year at a glance")] + [(i, n) for i, n in enumerate(MONTHS)]
    return f"""
<div class="field"><label for="f-year">Year</label>{sel('year', years, y)}</div>
<div class="field"><label for="f-month">Month</label>{sel('month', months, m)}</div>
{seg('start', [('mon', 'Monday'), ('sun', 'Sunday')], 'mon', 'Week starts on')}
{seg('orient', [('land', 'Landscape'), ('port', 'Portrait')], 'land', 'Page')}
<div class="field"><label for="f-region">Bank holidays</label>{sel('region', [('ew', 'England and Wales'), ('sco', 'Scotland'), ('ni', 'Northern Ireland'), ('none', 'Don’t show')], 'ew')}</div>
<label class="check"><input type="checkbox" name="special" checked> Show special days (Pancake Day, Mother’s Day, clocks change…)</label>
<div class="field"><label for="f-events">Your own dates</label><textarea name="events" id="f-events" placeholder="25/01 Gran's birthday&#10;14/02/2027 Date night&#10;03/05 Bank holiday BBQ"></textarea><small>One per line: day/month then the label. Saved on this device only.</small></div>
<div class="field"><label for="f-title">Title (optional)</label><input type="text" name="title" id="f-title" placeholder="The Smith family"></div>"""


def build_calendar():
    cr, cs = crumbs([("Calendar maker", None)])
    schema = [cs, app_schema("Printable calendar maker", "/calendar-maker/", "Make a free printable calendar for any month or year with UK bank holidays and your own dates.")]
    body = tool_shell(calendar_form(), "calendar", "Printable calendar maker",
                      "Make a calendar for any month or year with UK bank holidays already on it. Add birthdays and plans, then print on A4.", cr)
    copy = how(["Choose the year and a month, all 12 months, or a year-at-a-glance page.",
                "Pick Monday or Sunday as the first day, and your part of the UK for bank holidays.",
                "Type your own dates, one per line, like <i>25/01 Gran's birthday</i>.",
                "Press Print, choose A4 and scale 100%. To keep a copy, choose Save as PDF."])
    copy += '<h2>Ready-made calendars</h2><div class="pills">' + "".join(f'<a href="/printable-calendar-2027/{n.lower()}/">{n} 2027</a>' for n in MONTHS) + '<a href="/printable-calendar-2027/">2027 year planner</a><a href="/printable-calendar-2028/">2028</a></div>'
    faqs = [("Does the calendar include UK bank holidays?", "Yes. Choose England and Wales, Scotland or Northern Ireland and the bank holidays for that year appear automatically, including substitute days."),
            ("Can I start the week on Monday?", "Yes. Monday is the default; switch to Sunday if you prefer."),
            ("Can I print a whole year?", "Yes. Choose All 12 months for one page per month, or Year at a glance for the whole year on one A4 page."),
            ("Is it free?", "Yes, free with no sign-up. Print as many as you like for home, school or work."),
            ("Do you keep my dates?", "No. Your dates are saved only in your own browser, so they're there next time you visit on the same device.")]
    page("/calendar-maker/", "Printable Calendar Maker UK: Free, With Bank Holidays",
         "Free printable calendar maker with UK bank holidays. Any month or year, Monday start, add birthdays and events, print on A4 or save as PDF.",
         body + lower(copy, faqs, schema), schema, nav="calendar", prio=0.9)

    # 2027 year + months
    for y in (2027, 2028):
        hol = holidays(y)
        rows = "".join(f"<tr><td>{d.strftime('%A %-d %B')}</td><td>{e(n)}</td></tr>" for d, n in hol.items())
        hs = holidays(y, "sco")
        hn = holidays(y, "ni")
        extra_s = [f"{d.strftime('%-d %B')} ({n})" for d, n in hs.items() if d not in hol]
        extra_n = [f"{d.strftime('%-d %B')} ({n})" for d, n in hn.items() if d not in hol]
        cr, cs = crumbs([("Calendar maker", "/calendar-maker/"), (f"{y} calendar", None)])
        schema = [cs]
        months_pills = "".join(f'<a href="/printable-calendar-{y}/{n.lower()}/">{n}</a>' for n in MONTHS) if y == 2027 else ""
        body = f"""{cr}
<header class="page-head wrap"><h1>Printable {y} calendar (UK)</h1><p>A free {y} year planner on one A4 page, with UK bank holidays highlighted. Print it now, or make your own version with birthdays and events in the <a href="/calendar-maker/?y={y}&amp;m=year">calendar maker</a>.</p></header>
<section class="tool" style="grid-template-columns:1fr"><div class="stage" data-fit="1"><div class="stage-bar"><span class="count">A4 landscape, 1 page</span><span style="display:flex;gap:.6rem;flex-wrap:wrap"><a class="btn btn-sm" href="/calendar-maker/?y={y}&amp;m=year">Customise</a><button class="btn btn-print btn-sm" type="button" data-print>Print or save as PDF</button></span></div><div class="sheets">{year_sheet(y)}</div></div></section>
<section class="sec"><div class="wrap copy">
<h2>{y} by month</h2>{'<div class="pills">' + months_pills + '</div>' if months_pills else '<p>Use the <a href="/calendar-maker/?y=' + str(y) + '&amp;m=all">calendar maker</a> to print each month of ' + str(y) + ' with bank holidays.</p>'}
<h2>UK bank holidays {y}: England and Wales</h2>
<div class="tbl-wrap"><table class="holidays"><tr><th>Date</th><th>Bank holiday</th></tr>{rows}</table></div>
<p><b>Scotland</b> also has {', '.join(extra_s)}, and does not have Easter Monday. Its summer bank holiday is on the first Monday of August.</p>
<p><b>Northern Ireland</b> also has {', '.join(extra_n)}.</p>
<p>Bank holidays are set each year and can change. Check <a href="https://www.gov.uk/bank-holidays" rel="noopener">GOV.UK</a> before booking anything important.</p>
<h2>Questions</h2>{faq_html([(f"How many bank holidays are there in {y}?", f"England and Wales have {len(hol)}, Scotland has {len(hs)} and Northern Ireland has {len(hn)}, including substitute days."), (f"When is Easter {y}?", f"Easter Sunday is {easter(y).strftime('%-d %B %Y')}. Good Friday is {(easter(y)-dt.timedelta(2)).strftime('%-d %B')} and Easter Monday is {(easter(y)+dt.timedelta(1)).strftime('%-d %B')}."), ("Can I add my own dates?", f'Yes. Open the <a href="/calendar-maker/?y={y}&amp;m=all">calendar maker</a>, type your dates and print.')], schema)}
</div></section>"""
        page(f"/printable-calendar-{y}/", f"Printable {y} Calendar UK (Free A4, Bank Holidays)",
             f"Free printable {y} calendar for the UK on one A4 page, with bank holidays highlighted. Plus a list of {y} bank holidays for England, Wales, Scotland and NI.",
             body, schema, nav="calendar", prio=0.9 if y == 2027 else 0.7)

    y = 2027
    hol, spec = holidays(y), special(y)
    for m in range(1, 13):
        name = MONTHS[m - 1]
        slug = name.lower()
        mh = [(d, n) for d, n in hol.items() if d.month == m]
        ms = [(d, n) for d, n in spec.items() if d.month == m]
        prev_m = MONTHS[m - 2] if m > 1 else None
        next_m = MONTHS[m] if m < 12 else None
        cr, cs = crumbs([("Calendar maker", "/calendar-maker/"), ("2027 calendar", "/printable-calendar-2027/"), (name, None)])
        schema = [cs]
        days_txt = ""
        if mh:
            days_txt += "<p><b>Bank holidays:</b> " + "; ".join(f"{n} on {d.strftime('%A %-d %B')}" for d, n in mh) + ".</p>"
        else:
            days_txt += f"<p>There are no bank holidays in England and Wales in {name} 2027.</p>"
        if ms:
            days_txt += "<p><b>Special days:</b> " + "; ".join(f"{n} on {d.strftime('%A %-d %B')}" for d, n in ms) + ".</p>"
        first = dt.date(y, m, 1)
        nav = '<div class="pills">' + "".join(f'<a href="/printable-calendar-2027/{n.lower()}/"{" aria-current=\"page\"" if n == name else ""}>{n[:3]}</a>' for n in MONTHS) + "</div>"
        faqs = [(f"What day does {name} 2027 start on?", f"{name} 2027 starts on a {first.strftime('%A')} and has {((dt.date(y + (m == 12), m % 12 + 1, 1)) - first).days} days."),
                (f"Are there bank holidays in {name} 2027?", re.sub(r"<[^>]+>", "", days_txt.split("</p>")[0])),
                ("Can I add my own events?", f'Yes. Open the <a href="/calendar-maker/?y=2027&amp;m={m-1}">calendar maker</a> to add birthdays and plans, or switch to a Sunday start or Scottish bank holidays.')]
        body = f"""{cr}
<header class="page-head wrap"><h1>{name} 2027 calendar printable</h1><p>A free {name} 2027 calendar on A4 landscape with big boxes to write in, UK bank holidays and special days marked. Monday start.</p></header>
<section class="tool" style="grid-template-columns:1fr"><div class="stage" data-fit="1"><div class="stage-bar"><span class="count">A4 landscape, 1 page</span><span style="display:flex;gap:.6rem;flex-wrap:wrap"><a class="btn btn-sm" href="/calendar-maker/?y=2027&amp;m={m-1}">Add your own dates</a><button class="btn btn-print btn-sm" type="button" data-print>Print or save as PDF</button></span></div><div class="sheets">{month_sheet(y, m)}</div></div></section>
<section class="sec"><div class="wrap copy">
<h2>{name} 2027 at a glance</h2>{days_txt}
<p>{f'Previous: <a href="/printable-calendar-2027/{prev_m.lower()}/">{prev_m} 2027</a>. ' if prev_m else ''}{f'Next: <a href="/printable-calendar-2027/{next_m.lower()}/">{next_m} 2027</a>. ' if next_m else ''}Whole year: <a href="/printable-calendar-2027/">2027 calendar</a>.</p>
{nav}
<h2>Questions</h2>{faq_html(faqs, schema)}
</div></section>"""
        page(f"/printable-calendar-2027/{slug}/", f"{name} 2027 Calendar Printable UK (Free A4)",
             f"Free printable {name} 2027 calendar, A4 landscape with UK bank holidays and special days marked. Monday start, big boxes, print or save as PDF.",
             body, schema, nav="calendar", prio=0.8)


# ------------------------------------------------------------------ bingo


def bingo_form(theme="christmas", mode="words"):
    t = BINGO.get(theme)
    words = "\n".join(w.strip() for w in t["words"].split(",")) if t else ""
    title = f"{t['name']} bingo" if t else "Bingo"
    opts = [(k, v["name"]) for k, v in BINGO.items()]
    return f"""
{seg('mode', [('words', 'Word cards'), ('90', 'Numbers 1–90')], mode, 'Type of bingo')}
<div class="field" data-mode="words"><label for="f-theme">Start from a theme</label>{sel('theme', opts, theme)}</div>
<div class="field" data-mode="words"><label for="f-words">Words</label><textarea name="words" id="f-words" style="min-height:12rem">{e(words)}</textarea><small>One per line. Edit, add or delete anything.</small></div>
<div class="field" data-mode="words 90"><label for="f-title">Title</label><input type="text" name="title" id="f-title" value="{e(title if mode == 'words' else '90-ball bingo')}"></div>
<div data-mode="words">{seg('size', [('3', '3x3'), ('4', '4x4'), ('5', '5x5')], '5', 'Grid size')}</div>
<div class="field"><label for="f-count">How many cards</label><input type="number" name="count" id="f-count" min="1" max="60" value="{6 if mode == '90' else 10}"><small data-mode="90">Six tickets fit on each A4 page.</small></div>
<div data-mode="words">{seg('per', [('1', '1 per page'), ('2', '2 per page')], '1', 'Layout')}</div>
<label class="check" data-mode="words"><input type="checkbox" name="free" checked> Free space in the middle</label>
<label class="check" data-mode="words"><input type="checkbox" name="letters"> B-I-N-G-O letters across the top (5x5)</label>
<label class="check" data-mode="words"><input type="checkbox" name="calls" checked> Add calling cards to cut out</label>"""


def bingo_themes_json():
    return {"themes": {k: {"words": [w.strip() for w in v["words"].split(",")], "title": f"{v['name']} bingo"} for k, v in BINGO.items()}}


def build_bingo():
    data = bingo_themes_json()
    pills_all = '<h2>Bingo themes</h2><div class="pills">' + "".join(f'<a href="/bingo-card-generator/{k}/">{e(v["name"])}</a>' for k, v in BINGO.items()) + '<a href="/bingo-card-generator/90-ball-bingo-tickets/">90-ball tickets</a></div>'
    steps = ["Pick a theme or type your own words, one per line.", "Choose the grid size and how many cards you need. Every card comes out different.",
             "Tick calling cards if you want a sheet of words to cut up and draw from a hat.", "Press Print on A4, or Save as PDF to share or print later."]
    cr, cs = crumbs([("Bingo card generator", None)])
    schema = [cs, app_schema("Bingo card generator", "/bingo-card-generator/", "Make free printable bingo cards with your own words or themes, every card different.")]
    faqs = [("Is every bingo card different?", "Yes. Each card is shuffled separately, so no two players have the same card."),
            ("How many words do I need?", "At least 24 for a 5x5 card with a free space, 16 for 4x4 and 8 for 3x3 with a free space. More words make the cards more different."),
            ("Can I make picture bingo?", "Not yet. Word cards work for readers; for little ones, use the 3x3 grid and read the words aloud."),
            ("Can I print 90-ball bingo tickets?", 'Yes. Choose Numbers 1–90 for UK-style tickets, six to a page, with a caller\'s board. See <a href="/bingo-card-generator/90-ball-bingo-tickets/">90-ball bingo tickets</a>.'),
            ("Is it free?", "Yes, completely free with no sign-up.")]
    body = tool_shell(bingo_form("christmas"), "bingo", "Bingo card generator",
                      "Make up to 60 different bingo cards with your own words or a ready-made theme, plus calling cards. Free to print on A4.", cr, extra_data=data)
    page("/bingo-card-generator/", "Free Bingo Card Generator: Printable, Custom Words",
         "Free bingo card generator: type your own words or pick a theme, make up to 60 different cards, print on A4. Baby shower, Christmas, classroom and more.",
         body + lower(how(steps) + pills_all, faqs, schema), schema, nav="bingo", prio=0.9)
    rel = {"christmas": ["christmas-games-for-large-groups", "printable-christmas-games-for-adults"], "burns-night": ["burns-night-games"],
           "easter": ["easter-egg-hunt-clues"], "birthday": ["birthday-treasure-hunt-clues"], "road-trip": ["indoor-scavenger-hunt-for-kids"],
           "new-years-eve": ["boxing-day-games"]}
    for k, t in BINGO.items():
        cr, cs = crumbs([("Bingo card generator", "/bingo-card-generator/"), (t["name"], None)])
        schema = [cs, app_schema(t["h1"].capitalize(), f"/bingo-card-generator/{k}/", t["meta"])]
        body = tool_shell(bingo_form(k), "bingo", t["h1"].capitalize(), t["intro"], cr, extra_data=data)
        page(f"/bingo-card-generator/{k}/", t["title"], t["meta"],
             body + lower(how(steps) + pills_all.replace(f'href="/bingo-card-generator/{k}/"', f'href="/bingo-card-generator/{k}/" aria-current="page"'),
                          t["faq"] + faqs[:2], schema, guides=rel.get(k, ())), schema, nav="bingo", prio=0.8)
    # 90-ball
    cr, cs = crumbs([("Bingo card generator", "/bingo-card-generator/"), ("90-ball bingo tickets", None)])
    schema = [cs, app_schema("90-ball bingo ticket generator", "/bingo-card-generator/90-ball-bingo-tickets/", "Print UK 90-ball bingo tickets with a caller's board.")]
    body = tool_shell(bingo_form("christmas", mode="90"), "bingo", "Printable 90-ball bingo tickets",
                      "Print UK-style 90-ball bingo tickets: three rows of nine, five numbers on each row, six tickets to an A4 page. A caller's board is included.", cr, extra_data=data)
    faqs90 = [("How does 90-ball bingo work?", "Each ticket has 15 numbers in three rows. Players cross off numbers as they're called. Prizes usually go for one line, two lines and a full house."),
              ("Are the tickets valid?", "Yes. Every ticket has five numbers on each row, at least one number in each column, and numbers in the right column ranges (1–9, 10–19 up to 80–90)."),
              ("How many tickets can I print?", "Up to 60 at a time, six per page, plus a caller's board numbered 1 to 90.")]
    page("/bingo-card-generator/90-ball-bingo-tickets/", "Printable 90-Ball Bingo Tickets (Free, UK Style)",
         "Free printable 90-ball bingo tickets: UK style, 15 numbers per ticket, six tickets per A4 page, with a caller's board 1 to 90. Fresh numbers every time.",
         body + lower(how(["Choose how many tickets you need.", "Press Shuffle for a fresh set of numbers.", "Print on A4 and cut along the edges.", "Use the caller's board to cross off numbers as you call them."]) + pills_all, faqs90, schema),
         schema, nav="bingo", prio=0.8)


# ------------------------------------------------------------------ chore / reward charts


def chart_form(mode="chore", tasks=None):
    tasks = tasks or GENERIC_CHORES
    return f"""
{seg('mode', [('chore', 'Chore chart'), ('reward', 'Reward chart')], mode, 'Chart type')}
<div class="field"><label for="f-names">Child's name</label><input type="text" name="names" id="f-names" placeholder="Ava, Leo"><small>Add more names separated by commas for one chart each.</small></div>
<div class="field" data-mode="chore"><label for="f-tasks">Jobs</label><textarea name="tasks" id="f-tasks">{e(chr(10).join(tasks))}</textarea><small>One per line, up to 14.</small></div>
<div data-mode="chore">{seg('days', [('7', 'Mon to Sun'), ('5', 'Mon to Fri')], '7', 'Days')}</div>
<div class="field" data-mode="reward"><label for="f-stars">Stars to collect</label>{sel('stars', [(10, '10'), (15, '15'), (20, '20'), (30, '30')], 20)}</div>
<div class="field" data-mode="reward"><label for="f-goaltext">Working on</label><input type="text" name="goaltext" id="f-goaltext" placeholder="Staying in my own bed all night"></div>
<div class="field"><label for="f-reward">Reward</label><input type="text" name="reward" id="f-reward" placeholder="Trip to the park"></div>"""


def build_charts():
    steps = ["Type your child's name. Add more names with commas for one chart each.", "Edit the jobs, or start from the list for your child's age below.",
             "Choose the days and add a reward if you use one.", "Print on A4. Slip it into a plastic wallet and use a dry-wipe pen to reuse it every week."]
    ages = '<h2>Chore lists by age</h2><div class="pills">' + "".join(f'<a href="/chore-chart-maker/age-{k}/">Ages {k.replace("-", " to ")}</a>' for k in CHORES) + '<a href="/reward-chart-maker/">Reward chart</a></div>'
    faqs = [("What chores can children do?", "From 3, tidying toys and putting clothes in the wash; from 5, making the bed and laying the table; from 7, emptying the dishwasher and packing a school bag; from 10, laundry and simple meals."),
            ("Can I make charts for more than one child?", "Yes. Type the names separated by commas and you'll get one chart per child."),
            ("Can I reuse the chart?", "Yes. Put it in a plastic wallet and tick with a dry-wipe pen, or print a fresh one each week."),
            ("Is it free?", "Yes, free with no sign-up.")]
    cr, cs = crumbs([("Chore chart maker", None)])
    schema = [cs, app_schema("Chore chart maker", "/chore-chart-maker/", "Make free printable chore charts for kids with their names and jobs.")]
    page("/chore-chart-maker/", "Free Printable Chore Chart Maker for Kids (UK)",
         "Make a free printable chore chart for kids: add names and jobs, choose the days, print on A4. Ideas by age from 3 to 12, plus reward charts.",
         tool_shell(chart_form(), "chart", "Chore chart maker", "Add your child's name and jobs, and print a weekly chore chart on A4. Make one for each child in seconds.", cr)
         + lower(how(steps) + ages, faqs, schema), schema, nav="chart", prio=0.9)
    cr, cs = crumbs([("Chore chart maker", "/chore-chart-maker/"), ("Reward chart", None)])
    schema = [cs, app_schema("Reward chart maker", "/reward-chart-maker/", "Make free printable reward and sticker charts for kids.")]
    rfaq = [("How many stars should a reward chart have?", "10 for young children or a short goal, 20 to 30 for older children or bigger rewards. Small, quick wins keep children interested."),
            ("What can a reward chart help with?", "Common goals are staying in bed, potty training, reading every night, brushing teeth or getting ready for school on time."),
            ("Is it free?", "Yes, free with no sign-up.")]
    page("/reward-chart-maker/", "Free Printable Reward Chart Maker (Sticker Chart)",
         "Make a free printable reward chart: your child's name, their goal, 10 to 30 stars and the reward. Print on A4 for stickers or ticks.",
         tool_shell(chart_form("reward"), "chart", "Reward chart maker", "A sticker chart with your child's name, the goal they're working on and the reward at the end. Choose 10 to 30 stars.", cr)
         + lower(how(["Type your child's name and what they're working on.", "Choose how many stars to collect and the reward.", "Print on A4 and stick it somewhere they'll see it.", "Add a sticker or colour in a star each time."]) + ages, rfaq, schema),
         schema, nav="chart", prio=0.8)
    for k, c in CHORES.items():
        cr, cs = crumbs([("Chore chart maker", "/chore-chart-maker/"), (f"Ages {k.replace('-', ' to ')}", None)])
        schema = [cs]
        lst = "<h2>Chores for " + c["label"] + "</h2><ul>" + "".join(f"<li>{e(x)}</li>" for x in c["chores"]) + "</ul>"
        page(f"/chore-chart-maker/age-{k}/", c["title"], c["meta"],
             tool_shell(chart_form(tasks=c["chores"][:8]), "chart", f"Chore chart for {c['label']}", c["intro"], cr)
             + lower(lst + how(steps) + ages, faqs[:3], schema), schema, nav="chart", prio=0.7)


# ------------------------------------------------------------------ treasure hunt


def hunt_sets():
    return {"sets": {
        "rhymes": {"label": "Rhyming clues, ages 4 to 8", "pick": 10, "items": [{"place": f"{p} ({r.lower()})", "clue": c} for r, p, c in HD.HOUSE_CLUES]},
        "birthday": {"label": "Birthday hunt for kids", "pick": 10, "items": [{"place": p, "clue": c} for p, c in HD.BIRTHDAY_KIDS]},
        "birthday-adults": {"label": "Birthday hunt for adults", "pick": 10, "items": [{"place": p, "clue": c} for p, c in HD.BIRTHDAY_ADULTS]},
        "easter-indoor": {"label": "Easter egg hunt, indoors", "pick": 10, "items": [{"place": p, "clue": c} for p, c in HD.EASTER_INDOOR]},
        "easter-garden": {"label": "Easter egg hunt, garden", "pick": 10, "items": [{"place": p, "clue": c} for p, c in HD.EASTER_GARDEN]},
        "riddles": {"label": "Riddles, ages 9 to adult", "pick": 10, "items": [{"place": a, "clue": q} for _, q, a in HD.HARD_RIDDLES]},
    }}


def hunt_form(s="rhymes"):
    sets = hunt_sets()["sets"]
    return f"""
<div class="field"><label for="f-set">Type of hunt</label>{sel('set', [(k, v['label']) for k, v in sets.items()], s)}</div>
<div class="field"><span class="lab">Hiding places</span><div class="checks" id="places"></div><small>Untick places you don't have. Cards are made for the ones ticked.</small></div>
{seg('order', [('list', 'In this order'), ('shuffle', 'Mixed up')], 'list', 'Clue order')}
<div class="field"><label for="f-name">Player's name (optional)</label><input type="text" name="name" id="f-name" placeholder="Maya"></div>
<div class="field"><label for="f-prize">The treasure</label><input type="text" name="prize" id="f-prize" placeholder="the birthday present"></div>"""


def build_hunt():
    data = hunt_sets()
    steps = ["Choose the type of hunt: rhymes for little ones, riddles for older kids and adults, or a birthday or Easter trail.",
             "Untick any hiding places you don't have.", "Print. The first page tells you where to hide each card, so you don't have to work it out.",
             "Hide the cards, put the treasure at the last place, and hand over card 1."]
    faqs = [("How does the treasure hunt generator work?", "Each clue card describes the next hiding place. The setup sheet tells you exactly where to hide each card, so the trail always works."),
            ("How many clues should a treasure hunt have?", "8 to 12 clues takes 15 to 30 minutes. Use fewer for under-5s."),
            ("Can I use it outside?", "Yes. Choose the Easter garden hunt for outdoor places."),
            ("Is it free?", "Yes, free with no sign-up.")]
    variants = [("/treasure-hunt-generator/", "rhymes", "Treasure hunt generator", "Free Treasure Hunt Generator: Printable Clue Cards",
                 "Make a free printable treasure hunt in a minute: pick your hiding places and print rhyming clue cards plus a setup sheet. Ages 4 to adult.",
                 "Tick the hiding places in your home and print a ready-made clue trail, with a setup sheet that tells you where to hide every card.", ["treasure-hunt-clues-for-kids", "treasure-hunt-riddles-for-teens-and-adults", "indoor-scavenger-hunt-for-kids"]),
                ("/treasure-hunt-generator/birthday/", "birthday", "Birthday treasure hunt generator", "Birthday Treasure Hunt Clues Printable (Free Generator)",
                 "Free printable birthday treasure hunt: clue cards that lead to the present, with a setup sheet. Versions for kids and adults. Print on A4.",
                 "A birthday clue trail that ends at the present. Choose the kids' or adults' version, tick your hiding places and print.", ["birthday-treasure-hunt-clues"]),
                ("/treasure-hunt-generator/easter/", "easter-indoor", "Easter egg hunt generator", "Easter Egg Hunt Clues Printable (Free Generator)",
                 "Free printable Easter egg hunt clues for indoors or the garden, with a setup sheet. Pick your hiding places, print on A4, hide and hunt.",
                 "Rhyming Easter egg hunt clues for indoors or the garden. Tick your hiding places and print the cards with a setup sheet.", ["easter-egg-hunt-clues"])]
    for path, s, h1, title, meta, lede, gl in variants:
        cr, cs = crumbs([("Treasure hunt generator", "/treasure-hunt-generator/")] + ([(h1.replace(" generator", ""), None)] if path != "/treasure-hunt-generator/" else []))
        if path == "/treasure-hunt-generator/":
            cr, cs = crumbs([("Treasure hunt generator", None)])
        schema = [cs, app_schema(h1, path, meta)]
        pills = '<h2>Other hunts</h2><div class="pills"><a href="/treasure-hunt-generator/">Any day</a><a href="/treasure-hunt-generator/birthday/">Birthday</a><a href="/treasure-hunt-generator/easter/">Easter</a></div>'
        page(path, title, meta, tool_shell(hunt_form(s), "hunt", h1, lede, cr, extra_data=data) + lower(how(steps) + pills, faqs, schema, guides=gl),
             schema, nav="hunt", prio=0.9 if path == "/treasure-hunt-generator/" else 0.8)


# ------------------------------------------------------------------ quiz sheets


def build_quiz():
    form = f"""
<div class="field"><label for="f-title">Quiz name</label><input type="text" name="title" id="f-title" value="Quiz night"></div>
<div class="field"><label for="f-rounds">Rounds</label><input type="number" name="rounds" id="f-rounds" min="1" max="12" value="6"></div>
<div class="field"><label for="f-q">Questions per round</label><input type="number" name="q" id="f-q" min="3" max="25" value="10"></div>
<div class="field"><label for="f-names">Round names (optional)</label><textarea name="names" id="f-names" placeholder="General knowledge&#10;Music&#10;Film and TV&#10;Picture round&#10;Sport&#10;Christmas"></textarea><small>One per line, in order.</small></div>
<label class="check"><input type="checkbox" name="score" checked> Add a scoreboard for the quizmaster</label>
<div class="field"><label for="f-teams">Teams on the scoreboard</label><input type="number" name="teams" id="f-teams" min="4" max="16" value="8"></div>"""
    cr, cs = crumbs([("Quiz answer sheets", None)])
    meta = "Free printable quiz answer sheets for pub quizzes, school and family quiz nights. Choose rounds and questions, add round names, print with a scoreboard."
    schema = [cs, app_schema("Quiz answer sheet maker", "/quiz-answer-sheet-maker/", meta)]
    faqs = [("How many rounds should a quiz have?", "Six to eight rounds of ten questions fills about two hours with breaks. A family quiz works well with four rounds."),
            ("How many teams can I fit on the scoreboard?", "Up to 16 teams. Pages switch to landscape when there are more than six rounds."),
            ("Where can I find questions?", 'Try our <a href="/ideas/christmas-quiz-questions-and-answers/">Christmas quiz questions</a> or the <a href="/ideas/burns-night-games/">Burns Night quiz</a>.'),
            ("Is it free?", "Yes, free with no sign-up.")]
    page("/quiz-answer-sheet-maker/", "Printable Quiz Answer Sheets: Free Template Maker",
         meta, tool_shell(form, "quiz", "Quiz answer sheet maker", "Answer sheets for each team and a scoreboard for the quizmaster. Set the rounds and questions, add round names and print on A4.", cr)
         + lower(how(["Name your quiz and set the number of rounds and questions.", "Add round names if you have them.", "Print one set of answer sheets per team, plus the scoreboard.", "Collect sheets after each round, mark them and fill in the scoreboard."]),
                 faqs, schema, guides=["christmas-quiz-questions-and-answers", "burns-night-games"]), schema, nav="quiz", prio=0.8)


# ------------------------------------------------------------------ home, about, privacy, 404


def build_home():
    demo = {k: {"title": f"{BINGO[k]['name']} bingo", "words": [w.strip() for w in BINGO[k]["words"].split(",")]} for k in ("baby-shower", "christmas", "road-trip", "burns-night", "hen-party")}
    chips = "".join(f'<button type="button" class="chip" data-k="{k}" aria-pressed="{"true" if i == 0 else "false"}">{e(BINGO[k]["name"])}</button>' for i, k in enumerate(demo))
    tools = [
        ("/calendar-maker/", "Calendar maker", "Any month or year, with UK bank holidays and your own dates.", [("/printable-calendar-2027/january/", "January 2027"), ("/printable-calendar-2027/", "2027 year planner"), ("/printable-calendar-2027/february/", "February 2027")]),
        ("/bingo-card-generator/", "Bingo card generator", "Up to 60 different cards from your own words or a theme.", [("/bingo-card-generator/baby-shower/", "Baby shower"), ("/bingo-card-generator/road-trip/", "Car bingo"), ("/bingo-card-generator/90-ball-bingo-tickets/", "90-ball tickets"), ("/bingo-card-generator/sight-words/", "Sight words")]),
        ("/chore-chart-maker/", "Chore and reward charts", "Your child's name, their jobs and a reward, one chart each.", [("/chore-chart-maker/age-5-6/", "Ages 5 and 6"), ("/chore-chart-maker/age-7-9/", "Ages 7 to 9"), ("/reward-chart-maker/", "Reward chart")]),
        ("/treasure-hunt-generator/", "Treasure hunt generator", "Tick your hiding places, print the clue cards and a setup sheet.", [("/treasure-hunt-generator/birthday/", "Birthday hunt"), ("/treasure-hunt-generator/easter/", "Easter egg hunt"), ("/ideas/treasure-hunt-riddles-for-teens-and-adults/", "Riddles for adults")]),
        ("/quiz-answer-sheet-maker/", "Quiz answer sheets", "Team answer sheets and a scoreboard for any quiz night.", [("/ideas/christmas-quiz-questions-and-answers/", "Christmas quiz questions"), ("/ideas/burns-night-games/", "Burns Night quiz")]),
    ]
    rows = "".join(f'<li><h3><a href="{u}">{e(n)}</a></h3><p class="what">{e(w)}</p><p class="also">{"".join(f"<a href={chr(34)}{a}{chr(34)}>{e(t)}</a>" for a, t in also)}</p><a class="btn btn-sm open" href="{u}">Open</a></li>' for u, n, w, also in tools)
    picks = ["burns-night-games", "easter-egg-hunt-clues", "treasure-hunt-riddles-for-teens-and-adults", "birthday-treasure-hunt-clues", "indoor-scavenger-hunt-for-kids", "christmas-quiz-questions-and-answers"]
    gl = "".join(f'<li><a href="/ideas/{s}/">{e(GBY[s]["title"])}</a><span>{e(GBY[s]["teaser"])}</span></li>' for s in picks)
    schema = [org_schema(), {"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": SITE + "/"}]
    faqs = [("Is everything free?", "Yes. Every maker is free with no sign-up, and you can print as many copies as you need for home, school or community use."),
            ("What paper size are the printables?", "A4. In the print window choose A4, scale 100% and turn off headers and footers."),
            ("Can I save a printable as a PDF?", "Yes. Press Print and choose Save as PDF as the printer, on a computer, iPhone or Android."),
            ("Do you store what I type?", "No. Everything is made in your browser. Calendar dates are remembered only on your own device.")]
    body = f"""
<section class="hero"><div class="wrap">
  <div>
    <h1>Free printable makers for calendars, bingo cards, chore charts and treasure hunts</h1>
    <p class="lede">Type your own words, names or dates, see the page as it will print, and print it on A4. No sign-up, nothing to download.</p>
    <div class="acts"><a class="btn btn-print" href="/calendar-maker/">Make a calendar</a><a class="btn" href="/bingo-card-generator/">Make bingo cards</a></div>
  </div>
  <div class="hero-demo">
    <div class="row" id="demo-chips" aria-label="Try a bingo theme">{chips}</div>
    <div class="stage" id="demo" data-fit=".62" style="padding:0;background:none;width:100%"><div class="sheets"></div></div>
    <div class="row"><button class="btn btn-sm" type="button" id="demo-shuffle">Shuffle this card</button><a class="btn btn-sm btn-print" id="demo-go" href="/bingo-card-generator/baby-shower/">Make 60 like this</a></div>
  </div>
</div></section>
<script type="application/json" id="demo-data">{json.dumps(demo, ensure_ascii=False)}</script>
<section class="wrap contents">
  <h2>What you can make</h2>
  <p class="sub">Five makers, each with ready-made versions for the occasions people print for most.</p>
  <ol class="toc-list">{rows}</ol>
</section>
<section class="sec desk"><div class="wrap">
  <div class="cols">
    <div class="note"><h3>See it before you print</h3><p>The preview is the real A4 page, so what you see is exactly what comes out of the printer.</p></div>
    <div class="note"><h3>Made for the UK</h3><p>A4 paper, Monday-start weeks, UK bank holidays and UK spelling throughout.</p></div>
    <div class="note"><h3>Private by design</h3><p>Everything is made in your browser. There are no accounts and nothing you type is sent to us.</p></div>
  </div>
</div></section>
<section class="sec"><div class="wrap">
  <div class="sec-head"><h2>Popular ideas right now</h2><a class="btn btn-sm" href="/ideas/">All ideas</a></div>
  <ul class="guide-list">{gl}</ul>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap copy"><h2>Questions</h2>{faq_html(faqs, schema)}</div></section>"""
    page("/", "Free Printable Calendar, Bingo Card & Chore Chart Makers (UK)",
         "Free printable makers: a UK calendar with bank holidays, bingo card generator, chore and reward charts, treasure hunt clues and quiz answer sheets. Print on A4.",
         body, schema, prio=1.0)


def build_static():
    cr, cs = crumbs([("About", None)])
    page("/about/", "About Play & Plan Paper", "Play & Plan Paper is a small Manchester site making free printable makers for UK families, teachers and party hosts.",
         f"""{cr}<header class="page-head wrap"><h1>About Play &amp; Plan Paper</h1><p>We make free printable makers for the things families, teachers and party hosts print most: calendars, bingo cards, chore charts, treasure hunts and quiz sheets.</p></header>
<section class="sec" style="padding-top:1rem"><div class="wrap copy">
<p>Play &amp; Plan Paper is a small site run from Manchester. Every maker shows you the real A4 page as you type, so there are no surprises at the printer. Everything is free, with no sign-up, and works on a phone, tablet or computer.</p>
<h2>What we make</h2><ul><li><a href="/calendar-maker/">Calendar maker</a> with UK bank holidays, plus ready-made <a href="/printable-calendar-2027/">2027 calendars</a></li><li><a href="/bingo-card-generator/">Bingo card generator</a> with themes for <a href="/bingo-card-generator/baby-shower/">baby showers</a>, <a href="/bingo-card-generator/christmas/">Christmas</a>, <a href="/bingo-card-generator/sight-words/">reading practice</a> and more</li><li><a href="/chore-chart-maker/">Chore charts</a> and <a href="/reward-chart-maker/">reward charts</a></li><li><a href="/treasure-hunt-generator/">Treasure hunt generator</a> for birthdays, Easter and rainy days</li><li><a href="/quiz-answer-sheet-maker/">Quiz answer sheets</a> and scoreboards</li></ul>
<h2>Free guides</h2><p>Our <a href="/ideas/">ideas section</a> has quiz questions with answers, treasure hunt clues and riddles, and party game ideas.</p>
<h2>Contact</h2><p>Spotted a mistake or have an idea for a new maker? Email <a href="mailto:hello@playandplanpaper.com">hello@playandplanpaper.com</a>.</p>
</div></section>""", [cs, org_schema()], prio=0.4)
    cr, cs = crumbs([("Privacy", None)])
    page("/privacy/", "Privacy", "How Play & Plan Paper handles your data: no accounts, nothing you type leaves your browser.",
         f"""{cr}<header class="page-head wrap"><h1>Privacy</h1><p>Short version: we don't collect what you type.</p></header>
<section class="sec" style="padding-top:1rem"><div class="wrap copy">
<p>Every maker on this site runs in your web browser. The words, names and dates you type are not sent to us or anyone else.</p>
<p>The calendar maker and ticklists remember your entries using your browser's local storage, on your device only. Clear your browser data to remove them.</p>
<p>Our host, Cloudflare, keeps standard server logs to run and protect the site. We don't use advertising cookies. If that changes, this page will be updated first.</p>
<p>Questions: <a href="mailto:hello@playandplanpaper.com">hello@playandplanpaper.com</a>.</p>
</div></section>""", [cs], prio=0.2)
    page("/404.html", "Page not found", "This page doesn't exist.",
         """<header class="page-head wrap" style="padding-block:4rem"><h1>That page isn't here</h1><p>It may have moved when we rebuilt the site. Try one of the makers instead.</p>
<div class="pills" style="margin-top:1.4rem"><a href="/calendar-maker/">Calendar maker</a><a href="/bingo-card-generator/">Bingo cards</a><a href="/chore-chart-maker/">Chore charts</a><a href="/treasure-hunt-generator/">Treasure hunts</a><a href="/quiz-answer-sheet-maker/">Quiz sheets</a><a href="/ideas/">Ideas</a></div></header>""",
         noindex=True)


# ------------------------------------------------------------------ redirects, sitemap, robots, llms

REDIRECTS = {
    "christmas-bingo": "/bingo-card-generator/christmas/", "baby-shower-games": "/bingo-card-generator/baby-shower/",
    "bridal-shower-games": "/bingo-card-generator/bridal-shower/", "hen-party-games": "/bingo-card-generator/hen-party/",
    "stag-do-games": "/bingo-card-generator/", "valentines-games": "/bingo-card-generator/valentines/", "kids-valentine-cards": "/bingo-card-generator/valentines/",
    "couples-game-bundle": "/bingo-card-generator/valentines/", "date-night-murder-mystery": "/bingo-card-generator/valentines/",
    "new-years-eve-games": "/bingo-card-generator/new-years-eve/", "nye-time-capsule": "/bingo-card-generator/new-years-eve/",
    "birthday-party-games": "/bingo-card-generator/birthday/", "retirement-party-games": "/bingo-card-generator/retirement/",
    "burns-night-party-pack": "/ideas/burns-night-games/", "easter-egg-hunt": "/treasure-hunt-generator/easter/",
    "kids-birthday-treasure-hunt": "/treasure-hunt-generator/birthday/", "escape-room-kids": "/treasure-hunt-generator/",
    "christmas-scavenger-hunt": "/ideas/christmas-scavenger-hunt-clues-for-kids/", "christmas-escape-room": "https://christmasescaperoom.co.uk/",
    "2027-planner": "/printable-calendar-2027/", "2027-illustrated-calendar": "/printable-calendar-2027/", "christmas-planner": "/calendar-maker/",
    "chore-reward-charts": "/chore-chart-maker/", "adhd-cleaning-planner": "/chore-chart-maker/", "family-organiser-bundle": "/chore-chart-maker/",
    "adhd-planner": "/calendar-maker/", "budget-planner": "/calendar-maker/", "uk-budget-spreadsheet": "/calendar-maker/",
    "christmas-family-quiz": "/ideas/christmas-quiz-questions-and-answers/", "christmas-guess-the-price": "/quiz-answer-sheet-maker/",
    "christmas-dinner-table": "/ideas/christmas-dinner-table-games/", "office-christmas-party": "/ideas/office-christmas-party-games/",
    "secret-santa-kit": "/ideas/secret-santa-questions-for-coworkers/", "gift-exchange-dice-game": "/ideas/left-right-christmas-game/",
    "christmas-eve-box-kit": "/ideas/what-to-put-in-a-christmas-eve-box/", "kids-christmas-activities": "/ideas/christmas-games-for-kids/",
    "kids-christmas-bundle": "/ideas/christmas-games-for-kids/", "letter-to-santa": "/ideas/christmas-games-for-kids/",
    "advent-activity-calendar": "/ideas/christmas-games-for-kids/", "classroom-christmas": "/bingo-card-generator/christmas/",
    "football-party-games": "/bingo-card-generator/", "thanksgiving-games-bundle": "/bingo-card-generator/",
    "winter-activity-pack-for-kids": "/ideas/indoor-scavenger-hunt-for-kids/", "large-print-activity-book": "/bingo-card-generator/",
    "kids-wedding-activity-pack": "/bingo-card-generator/", "all-about-my-mum": "/reward-chart-maker/",
}


def build_meta():
    r = ["# Old shop pages to their closest free maker or guide (301)"]
    r += [f"/p/{k}{sl} {v} 301" for k, v in REDIRECTS.items() for sl in ("/", "")]
    r += ["/p/* /bingo-card-generator/ 301", "/christmas-games/ /ideas/ 301", "/christmas-games/* /ideas/ 301",
          "/party-games/ /bingo-card-generator/ 301", "/party-games/* /bingo-card-generator/ 301", "/planners/ /calendar-maker/ 301",
          "/planners/* /calendar-maker/ 301", "/treasure-hunts/ /treasure-hunt-generator/ 301", "/treasure-hunts/* /treasure-hunt-generator/ 301",
          "/style.css /assets/site.css 301", "/site.js /assets/app.js 301"]
    (ROOT / "_redirects").write_text("\n".join(r) + "\n")
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p, pr in PAGES:
        sm.append(f"<url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr:.1f}</priority></url>")
    sm.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /_build/\n\nSitemap: {SITE}/sitemap.xml\n")
    llm = [f"# {NAME}", "", "> Free printable makers for UK families, teachers and party hosts. Everything prints on A4, runs in the browser and needs no sign-up.", "", "## Makers"]
    llm += [f"- [{n}]({SITE}{u}): {d}" for u, n, d in [("/calendar-maker/", "Calendar maker", "printable calendars for any month or year with UK bank holidays and custom dates"),
            ("/bingo-card-generator/", "Bingo card generator", "up to 60 unique word bingo cards from custom words or themes, plus UK 90-ball tickets"),
            ("/chore-chart-maker/", "Chore chart maker", "weekly chore charts with children's names and jobs, lists by age"),
            ("/reward-chart-maker/", "Reward chart maker", "sticker charts with 10 to 30 stars and a reward"),
            ("/treasure-hunt-generator/", "Treasure hunt generator", "clue cards and a setup sheet for kids', adults', birthday and Easter hunts"),
            ("/quiz-answer-sheet-maker/", "Quiz answer sheets", "team answer sheets and a scoreboard for quiz nights")]]
    llm += ["", "## Ready to print", f"- [2027 calendar UK]({SITE}/printable-calendar-2027/): year planner and 2027 bank holidays"]
    llm += [f"- [{m} 2027 calendar]({SITE}/printable-calendar-2027/{m.lower()}/)" for m in MONTHS]
    llm += ["", "## Guides"] + [f"- [{g['title']}]({SITE}/ideas/{g['slug']}/): {g['meta']}" for g in GUIDES]
    (ROOT / "llms.txt").write_text("\n".join(llm) + "\n")


def clean_old():
    for d in ("p", "christmas-games", "party-games", "planners", "treasure-hunts"):
        shutil.rmtree(ROOT / d, ignore_errors=True)
    for f in ("style.css", "site.js"):
        (ROOT / f).unlink(missing_ok=True)


def assets():
    (ROOT / "assets").mkdir(exist_ok=True)
    shutil.copy(HERE / "site.css", ROOT / "assets/site.css")
    shutil.copy(HERE / "app.js", ROOT / "assets/app.js")
    src = HERE / "schibsted.woff2"
    if src.exists():
        shutil.copy(src, ROOT / "fonts/schibsted.woff2")


if __name__ == "__main__":
    clean_old()
    assets()
    build_home()
    build_calendar()
    build_bingo()
    build_charts()
    build_hunt()
    build_quiz()
    build_guides()
    build_static()
    build_meta()
    print(f"Built {len(PAGES)} indexable pages")
