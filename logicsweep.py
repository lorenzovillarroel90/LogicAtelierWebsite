"""Generate LogicSweep's product, worked example, support and privacy pages."""

import json
import shutil
from html import escape
from pathlib import Path

SLUG = "logicsweep"
MEDIA = Path(__file__).parent / "media" / SLUG
THEME = {"accent": "#73ECFF", "companion": "#BCABFF", "wash": "#E8F9FC", "ink": "#092E41"}
ART = ("Classic", "Daily", "Dungeon")
STYLES = """
.sweep-hero {background:radial-gradient(ellipse at 75% 20%,#176878,transparent 58%),linear-gradient(145deg,#082039,#142144 65%,#402f62)}
.sweep-hero .app-hero-grid {min-height:0;padding-block:clamp(2rem,7vw,6rem)}
.sweep-hero h1 {font-size:clamp(2.4rem,8vw,5.75rem);letter-spacing:-.06em}
.sweep-example {justify-self:center;max-width:25rem;width:100%;padding:1.5rem;border-radius:2rem;
  background:linear-gradient(148deg,#ffffff32,#ffffff08);border:1px solid #ffffff50;box-shadow:0 25px 55px #03163040}
.sweep-example h2 {font-size:clamp(1.4rem,3vw,2rem);text-wrap:balance}
.sweep-grid {display:grid;grid-template-columns:repeat(3,1fr);gap:4px;padding:5px;border-radius:18px;
  background:#102f47;margin:1.1rem auto;max-width:17rem;box-shadow:0 6px 24px #03163050}
.sweep-grid span {display:grid;place-items:center;aspect-ratio:1;border-radius:13px;
  background:linear-gradient(140deg,#fff,#cdf4fc);color:#1442b8;font-size:2rem;font-weight:800}
.sweep-grid .covered {background:linear-gradient(160deg,#79feff,#008198);box-shadow:inset 0 0 0 2px #c1fbff}
.sweep-grid img {width:75%;height:auto;visibility:hidden}
.sweep-example:has(details[open]) img {visibility:visible}
.sweep-example summary {cursor:pointer;padding:.8rem 1rem;background:#fff;color:#092e41;border-radius:1rem;font-weight:750}
.sweep-example p {margin:1rem 0 0}
.sweep-modes img {margin-bottom:1.3rem}
.sweep-modes h3 {overflow-wrap:anywhere;letter-spacing:-.02em}
.sweep-hero ~ #support {scroll-margin-top:6rem}
"""


def load(languages):
    content = {lang: json.loads((MEDIA / f"{lang}.json").read_text()) for lang in languages}
    return {
        "brand": "LogicSweep", "family": SLUG, "theme": THEME, "website": content,
        "name": {lang: "LogicSweep" for lang in languages},
        "subtitle": {lang: text["game"] for lang, text in content.items()},
        "screenshot_files": (),
    }


def copy_art(site):
    destination = site / "assets" / SLUG
    destination.mkdir(parents=True, exist_ok=True)
    for name in (*ART, "Flag"):
        shutil.copyfile(MEDIA / f"{name}.png", destination / f"{name}.png")


def product(copy, support_label, store, contact, art):
    labels = copy["modes"]
    cells = "".join(
        '<span class="covered"><img src="' + art("Flag") + '" alt="" width="90" height="90"></span>'
        if index == 2 else f'<span>{value}</span>'
        for index, value in enumerate(("", 1, "", "", 1, 1, "", "", ""))
    )
    cards = "".join(
        f'<article><img src="{art(name)}" alt="" width="65" height="65">'
        f'<h3>{escape(labels[index])}</h3><p>{escape(copy[name_key])}</p></article>'
        for index, (name, name_key) in enumerate(zip(ART, ("intro", "daily", "dungeon")))
    )
    questions = "".join(
        f'<details class="support-answer"><summary>{escape(question)}</summary>'
        f'<div><p>{escape(answer)}</p></div></details>'
        for question, answer in zip(labels[4:], copy["help"], strict=True)
    )
    return f'''<section class="app-hero sweep-hero"><div class="app-hero-grid">
      <div class="app-hero-copy"><p class="eyebrow">{escape(copy["game"])}</p>
        <h1>LogicSweep</h1><p class="lede">{escape(copy["promo"])}</p>{store}</div>
      <section class="sweep-example"><h2>{escape(copy["question"])}</h2>
        <div class="sweep-grid" role="img" aria-label="{escape(copy['board'])}">{cells}</div>
        <details><summary>{escape(labels[3])}</summary><p>{escape(copy["solution"])}</p></details>
      </section></div></section>
    <section class="section"><h2>{escape(copy["subtitle"])}</h2><div class="value-grid sweep-modes">{cards}</div></section>
    <section class="section soft-section" id="support"><h2>{escape(support_label)}</h2>
      <div class="support-list">{questions}</div>{contact}</section>'''


def policy(copy, common, title, support):
    intro, *items = copy["privacy"]
    items.append((common["website_heading"], common["website_body"]))
    body = "".join(
        f'<section class="policy-section"><h2>{escape(heading)}</h2><p>{escape(text)}</p></section>'
        for heading, text in items
    )
    return f'''<section class="page-hero"><div class="narrow">
    <h1>{escape(title)}</h1><p class="lede">{escape(intro)}</p></div></section>
    <div class="section narrow">{body}<section class="policy-section"><h2>{escape(common["links_heading"])}</h2>
    <ul><li>{support}</li>
    <li><a href="https://policies.google.com/privacy">Google</a></li>
    <li><a href="https://www.apple.com/legal/privacy/">Apple</a></li>
    <li><a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub</a></li>
    </ul></section></div>'''
