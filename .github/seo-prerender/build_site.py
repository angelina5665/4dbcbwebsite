#!/usr/bin/env python3
"""Build crawlable Batch 2-3 result pages from a validated results snapshot."""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
import tempfile
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable

import prerender_results as pre


TOOL_DIR = Path(__file__).resolve().parent
REPO_ROOT = TOOL_DIR.parents[1]
BASE_URL = "https://my4d.co"
ARCHIVE_METADATA_PATH = TOOL_DIR / "archive-metadata.json"
ARCHIVE_METADATA_SCHEMA_VERSION = 1

PROVIDER_PAGES = (
    {
        "slug": "magnum-4d-results",
        "question": "How do I check a Magnum 4D number with a leading zero?",
        "title": "Magnum 4D Results in Malaysia | Draw Number & Prizes | MY4D",
        "description": "Check the Magnum 4D draw date, draw number and all 23 prize entries. See how to search past Magnum results for a number starting with zero.",
        "example_number": "0063",
        "malay_example": "Cara semak nombor Magnum 4D yang bermula dengan sifar",
        "h1": "Magnum 4D Results",
        "lead": "Match the draw number on your Magnum ticket to the card below. If your four digits are missing from the top three, check all ten Special and ten Consolation entries.",
        "keys": ("magnum",),
        "context": "Keep all four digits in the order printed. On 6 September 2026, Magnum draw 419-26 listed 0063 as first prize. Entering 63 drops two digits, while 0630 is a different number.",
        "coverage": "The same draw listed 0448 under Special and 0838 under Consolation. The zero counts in all three groups. Read the heading above the match to identify its category.",
        "reading": "Searching by number? Enter 0063 in the history search and select Magnum. Compare the date and draw number of each match with your ticket.",
        "verification": "For confirmation, check the entry against the published Magnum result for that draw.",
        "related_href": "/west-malaysia-4d-results/",
        "related_label": "Compare the current West Malaysia provider results",
    },
    {
        "slug": "sports-toto-4d-results",
        "question": "Which card shows the Toto 4D result?",
        "title": "Sports Toto 4D Results Malaysia | 5D, 6D & Lotto | MY4D",
        "description": "Find Sports Toto 4D results by draw number. Check Special and Consolation separately, then use the second card for Toto 5D, 6D and Lotto.",
        "example_number": "0122",
        "malay_example": "Cara membezakan kad Toto 4D daripada kad 5D dan 6D",
        "h1": "Sports Toto 4D Results",
        "lead": "For Toto 4D, check the first card for the top three, special and consolation numbers. For 5D, 6D or lotto, use the second card and match the game name.",
        "keys": ("toto", "totoextra"),
        "context": "Use the Sports Toto 4D card for first, second, third, Special and Consolation. The second card lists other games from the same provider. A four-digit entry can appear there too.",
        "coverage": "For example, in draw 6182-26 on 6 September 2026, 9616 was first prize in Toto 4D. The entry 4424 appeared in the 5D list. Its length alone does not identify the game.",
        "reading": "In that 4D draw, 0122 appeared under Special and 0656 under Consolation. Search with the initial zero and check both lists if the number is missing from the top three.",
        "verification": "Check the game and draw number against the published Sports Toto result. For older draws, some history records omit Consolation.",
        "related_href": "/west-malaysia-4d-results/",
        "related_label": "Compare the current West Malaysia provider results",
    },
    {
        "slug": "da-ma-cai-results",
        "question": "How do Da Ma Cai 4D and 1+3D results differ?",
        "title": "Da Ma Cai Results Malaysia | 4D & 1+3D | MY4D",
        "description": "Compare Da Ma Cai 4D and 1+3D results for the same draw. Check both cards by date and draw number and search earlier four-digit prize records.",
        "example_number": "0694",
        "malay_example": "Perbezaan antara keputusan Da Ma Cai 4D dan 1+3D",
        "h1": "Da Ma Cai 4D Results",
        "lead": "Match the draw number on both cards. For 4D, compare all four digits, including leading zeros. For 1+3D, read the full six-digit entry in its displayed groups.",
        "keys": ("damacai", "damacai13d"),
        "context": "In Da Ma Cai draw 6129-26 on 6 September 2026, the first prize on the 4D card was 0694. The first entry on the 1+3D card read 720 694.",
        "coverage": "Both entries end in 694 and share a draw number. The last three digits alone cannot tell you which result to use. Start with the game printed on your ticket.",
        "reading": "For 4D, search for 0694, including the first zero. For 1+3D, open the dated archive and read both groups together on the 1+3D card.",
        "verification": "Verify the full entry and its prize category against the published Da Ma Cai result for the same game.",
        "related_href": "/west-malaysia-4d-results/",
        "related_label": "Compare the current West Malaysia provider results",
    },
    {
        "slug": "sabah-88-4d-results",
        "title": "Sabah 88 4D Results | MY4D",
        "description": "Check the latest completed Sabah 88 4D result on MY4D, including draw date and prize numbers.",
        "h1": "Sabah 88 4D Results",
        "lead": "View the latest completed Sabah 88 4D result available to this independent reference site.",
        "keys": ("sabah88",),
        "question": "Which Sabah 88 numbers belong to the 3D draw?",
        "context": "In Sabah 88 draw 4248-26, the first 4D prize was 7864. The first 3D prize was 859. Read the separate 3D row below Consolation instead of taking the last three digits of 7864.",
        "coverage": "The Sabah 88 card includes the 4D top-three, special and consolation groups and the available 3D top-three fields. These are presented under separate labels so the shorter 3D values are not mistaken for incomplete 4D numbers.",
        "reading": "Check the Sabah 88 draw number and date first, then read the 4D and 3D sections independently. The website update time shows when the imported file changed; it is not a provider confirmation time.",
        "verification": "This provider currently comes from one automated aggregation feed. Because no automated second feed is recorded for it, verify important numbers and the draw date with the relevant provider before relying on this reference page.",
        "related_href": "/east-malaysia-4d-results/",
        "related_label": "Compare the current East Malaysia provider results",
    },
    {
        "slug": "special-cash-sweep-results",
        "title": "Special Cash Sweep Results | MY4D",
        "description": "Check the latest completed Special Cash Sweep 4D result on MY4D for Sarawak result reference.",
        "h1": "Special Cash Sweep 4D Results",
        "lead": "View the latest completed Special Cash Sweep result available for Sarawak result reference.",
        "keys": ("cashsweep",),
        "question": "Is every Special Cash Sweep prize a Special prize?",
        "context": "Special Cash Sweep is the name of the Sarawak draw. In draw 5341-26, 9125 was first prize, 9285 appeared under Special and 3319 appeared under Consolation. Check the heading above your number.",
        "coverage": "The Special Cash Sweep card presents one draw's first, second and third prizes followed by special and consolation groups. The displayed draw number belongs to that provider result and is not shared with the other Sarawak or Sabah cards.",
        "reading": "Use the provider name, draw date and draw number together when checking a result. Similar four-digit numbers can appear in different categories or draws, so the category heading is part of the factual result.",
        "verification": "This provider currently comes from one automated aggregation feed. MY4D does not treat the import timestamp as independent proof, so verify important numbers and the draw date with the relevant provider before relying on this reference page.",
        "related_href": "/east-malaysia-4d-results/",
        "related_label": "Compare the current East Malaysia provider results",
    },
    {
        "slug": "sandakan-stc-4d-results",
        "title": "Sandakan STC 4D Results | MY4D",
        "description": "Check the latest completed Sandakan Turf Club or STC 4D result on MY4D, with draw date and numbers.",
        "h1": "Sandakan STC 4D Results",
        "lead": "View the latest completed Sandakan Turf Club (STC) 4D result available to this reference site.",
        "keys": ("sandakan",),
        "question": "How do I check a Sandakan STC number starting with zero?",
        "context": "In Sandakan Turf Club draw 113-26, 0113 appeared under Consolation. Keep the leading zero when searching. The 113 in the draw number identifies the draw and does not tell you the prize category.",
        "coverage": "The Sandakan Turf Club card contains the top-three, special and consolation numbers for the displayed STC draw. Check the date and draw number above the prizes to make sure you are reading the result you need.",
        "reading": "Confirm the draw date and STC draw number before reading the prize group. A page update can occur after a draw without changing its numbers, so freshness and the provider draw date are reported separately.",
        "verification": "This provider currently comes from one automated aggregation feed. Because no automated second feed is recorded for it, verify important numbers and the draw date with the relevant provider before relying on this reference page.",
        "related_href": "/east-malaysia-4d-results/",
        "related_label": "Compare the current East Malaysia provider results",
    },
)

LIVE_DRAW_PAGES = (
    {
        "slug": "grand-dragon-4d-results",
        "keys": ("gd4d",),
        "title": "Grand Dragon 4D Results Today | GD4D Malaysia | MY4D",
        "description": "Check Grand Dragon 4D results by draw date and number. See the top three prizes, Special and Consolation numbers and how to read the GD4D grid.",
        "h1": "Grand Dragon 4D Results",
        "lead": "Check the Grand Dragon draw date first. The card below shows the most recent GD4D result available on MY4D.",
        "context": "Why are there gaps on the Grand Dragon board?",
        "coverage": "Some GD4D boards leave spaces or dashes in the Special grid. MY4D lists the four-digit entries together and shows the first three prizes separately. Compare the digits and prize category, since a number may appear in a different column here.",
        "reading": "Keep any initial zero. For example, 0897 has four digits. A search for 897 alone could also match 1897. Check the complete number in Special and Consolation as well as the top row.",
        "verification": "If two Grand Dragon boards differ, compare their draw dates and draw identifiers before comparing individual numbers. A newer file update can reflect a different provider.",
        "related_href": "/nine-lotto-4d-results/",
        "related_label": "Check Nine Lotto 4D results",
    },
    {
        "slug": "nine-lotto-4d-results",
        "keys": ("nine",),
        "title": "Nine Lotto 4D Results Today | Draw Number & Prizes | MY4D",
        "description": "Check Nine Lotto 4D results by draw number and date. Find first, second, third, Special and Consolation numbers and see how MY4D checks each draw.",
        "h1": "Nine Lotto 4D Results",
        "lead": "Match the Nine Lotto draw number and year to the card below before checking your four digits.",
        "context": "What does the slash in a Nine Lotto draw number mean?",
        "coverage": "In a draw identifier such as 1598/2027, 1598 identifies the draw and 2027 is the year. Neither field identifies a prize. Read the three prize columns first, then scan the Special and Consolation lists separately.",
        "reading": "Keep all four digits when comparing entries. For example, 0648 and 6048 contain the same digits in different positions and are different results.",
        "verification": "MY4D compares the public Nine Lotto listings from 4dgm.com and lotto09.com. If they disagree or a list is incomplete, the previous verified draw can remain visible. Use the date on the Nine Lotto card to identify the draw shown.",
        "related_href": "/grand-dragon-4d-results/",
        "related_label": "Check Grand Dragon 4D results",
    },
)

REGION_PAGES = (
    {
        "slug": "west-malaysia-4d-results",
        "title": "West Malaysia 4D Results | MY4D",
        "description": "Compare the latest completed Magnum, Sports Toto and Da Ma Cai 4D results for West Malaysia in one reference page.",
        "h1": "West Malaysia 4D Results",
        "lead": "Compare the latest completed result data available for Magnum 4D, Sports Toto and Da Ma Cai.",
        "keys": ("magnum", "toto", "damacai"),
        "scope": "A single date can have three draw numbers. On 6 September 2026, Magnum used 419-26, Sports Toto used 6182-26 and Da Ma Cai used 6129-26. Use the number printed alongside the provider name to find the right card.",
        "reading": "Compare the dates on the three cards before reading across them. If one date differs, open the archive for the date on your ticket. A missing card means the archive has no result for that provider on that date.",
        "verification": "Verify Magnum, Sports Toto and Da Ma Cai results separately. Match each card's draw date, draw number and prize labels with the relevant provider's published result before relying on the numbers shown here.",
        "links": (("Compare the three draws from 6 September 2026", "/results/2026-09-06/"), ("Search by four-digit number", "/prize-history/"), ("Find another draw date", "/past-results/"), ("Magnum 4D results", "/magnum-4d-results/"), ("Sports Toto 4D, 5D and 6D results", "/sports-toto-4d-results/"), ("Da Ma Cai 4D and 1+3D results", "/da-ma-cai-results/")),
    },
    {
        "slug": "east-malaysia-4d-results",
        "title": "East Malaysia 4D Results: Sabah and Sarawak | MY4D",
        "description": "Compare the latest completed Sabah 88, Sandakan STC and Special Cash Sweep results for Sabah and Sarawak.",
        "h1": "East Malaysia 4D Results",
        "lead": "For Sabah, match the name on the ticket to Sabah 88 or Sandakan STC. For Sarawak, use Special Cash Sweep. Check each draw date separately.",
        "keys": ("sabah88", "sandakan", "cashsweep"),
        "scope": "On 6 September 2026, Sabah 88 draw 4248-26 listed 7864 as first prize. Sandakan STC draw 113-26 listed 9208 and Special Cash Sweep draw 5341-26 listed 9125. Match the provider and draw number before comparing tickets from the same Sunday.",
        "reading": "Read each card independently and keep its provider draw number with the number being checked. Sabah 88 also carries a separately labelled 3D result, while the other cards on this page present their own 4D categories.",
        "verification": "These regional providers currently come from one automated aggregation feed. The import timestamp is not an independent confirmation, so users should verify important numbers and draw dates with the relevant provider.",
        "links": (("Compare the three cards from 6 September 2026", "/results/2026-09-06/"), ("Check which dates the number search covers", "/prize-history/#coverage"), ("Sabah 88 details", "/sabah-88-4d-results/"), ("Sandakan STC details", "/sandakan-stc-4d-results/"), ("Special Cash Sweep details", "/special-cash-sweep-results/")),
    },
)

MALAY_PROVIDER_KEYS = (
    "toto",
    "magnum",
    "damacai",
    "gd4d",
    "sabah88",
    "sandakan",
    "cashsweep",
)


def esc(value: Any) -> str:
    return html.escape(str(value if value is not None else ""), quote=True)


def canonical(path: str) -> str:
    return BASE_URL + path


def atomic_write(path: Path, content: str) -> bool:
    encoded = content.encode("utf-8")
    if path.exists() and path.read_bytes() == encoded:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary_name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(handle, "wb") as stream:
            stream.write(encoded)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary_name, path)
    finally:
        if os.path.exists(temporary_name):
            os.unlink(temporary_name)
    return True


def replace_marker(document: str, name: str, content: str) -> str:
    start = f"<!-- GENERATED_{name}_START -->"
    end = f"<!-- GENERATED_{name}_END -->"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if len(pattern.findall(document)) != 1:
        raise pre.ValidationError(f"index marker {name} is missing or duplicated")
    return pattern.sub(start + content + end, document)


def nav(current: str, language: str = "en-MY") -> str:
    if language == "ms-MY":
        items = (
            ("home", "/", "Utama"),
            ("magnum", "/magnum-4d-results/", "Magnum"),
            ("toto", "/sports-toto-4d-results/", "Sports Toto"),
            ("damacai", "/da-ma-cai-results/", "Da Ma Cai"),
            ("history", "/past-results/", "Keputusan lepas"),
            ("ms", "/ms/", "Bahasa Melayu"),
        )
    else:
        items = (
            ("home", "/", "Home"),
            ("magnum", "/magnum-4d-results/", "Magnum"),
            ("toto", "/sports-toto-4d-results/", "Sports Toto"),
            ("damacai", "/da-ma-cai-results/", "Da Ma Cai"),
            ("history", "/past-results/", "Past results"),
            ("ms", "/ms/", "Bahasa Melayu"),
        )
    links = []
    for key, href, label in items:
        current_attr = ' aria-current="page"' if key == current else ""
        lang_attr = ' lang="ms"' if key == "ms" else ""
        links.append(f'<a href="{href}"{current_attr}{lang_attr}>{esc(label)}</a>')
    return "".join(links)


def footer(language: str = "en-MY") -> str:
    if language == "ms-MY":
        return """
<footer class="site-footer"><div class="footer-inner">
  <nav class="footer-nav" aria-label="Navigasi kaki halaman">
    <a href="/">Utama</a><a href="/about.html">Tentang Kami</a><a href="/methodology.html">Sumber &amp; Kaedah</a>
    <a href="/past-results/">Keputusan Lepas</a><a href="/4d-prize-guide/">Panduan Hadiah</a><a href="/dictionary.html">Kamus</a>
    <a href="/play-guide/">Panduan Permainan</a><a href="/east-malaysia-4d-results/">Malaysia Timur</a>
    <a href="/privacy.html">Privasi</a><a href="/disclaimer.html">Penafian</a>
    <a href="/affiliate-disclosure.html">Pendedahan Afiliasi</a><a href="/sitemap.xml">Peta Laman</a>
  </nav>
  <p class="footer-note">MY4D ialah laman maklumat bebas. Laman ini tidak menerima pertaruhan atau mewakili penyedia keputusan yang dinamakan pada halaman ini. Sahkan nombor penting dengan penyedia berkaitan.</p>
</div></footer>"""
    return """
<footer class="site-footer"><div class="footer-inner">
  <nav class="footer-nav" aria-label="Footer">
    <a href="/">Home</a><a href="/about.html">About</a><a href="/methodology.html">Sources &amp; Method</a>
    <a href="/past-results/">Past Results</a><a href="/4d-prize-guide/">Prize Guide</a><a href="/dictionary.html">Dictionary</a>
    <a href="/play-guide/">Play Guide</a><a href="/east-malaysia-4d-results/">East Malaysia</a>
    <a href="/privacy.html">Privacy</a><a href="/disclaimer.html">Disclaimer</a>
    <a href="/affiliate-disclosure.html">Affiliate Disclosure</a><a href="/sitemap.xml">Sitemap</a>
  </nav>
  <p class="footer-note">MY4D is an independent information website. It does not accept wagers or represent the result providers named on these pages. Verify important numbers with the relevant provider.</p>
</div></footer>"""


def page_schema(title: str, description: str, path: str, language: str, crumbs: list[tuple[str, str]]) -> str:
    graph: list[dict[str, Any]] = [
        {
            "@type": "WebPage",
            "@id": canonical(path) + "#webpage",
            "url": canonical(path),
            "name": title,
            "description": description,
            "inLanguage": language,
            "isPartOf": {"@id": BASE_URL + "/#website"},
        }
    ]
    if crumbs:
        graph.append(
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": position, "name": name, "item": canonical(href)}
                    for position, (name, href) in enumerate(crumbs, 1)
                ],
            }
        )
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))


LIVE_DRAW_STYLE = '''<style>
.page-shell{max-width:760px;margin-top:14px}
.header-inner{padding:4px 12px;gap:6px}
.site-header{background:#181818;border-bottom:3px solid #d71920}
.site-header a{color:#fff}
.site-header .site-brand{color:#ff6569}
.primary-nav a:hover{background:#393939;color:#fff}
.page-hero{padding:0;border:0;background:transparent;box-shadow:none}
.breadcrumbs,.result-card .provider-title,.page-hero+section>h2{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);margin:0}
.breadcrumbs:focus-within{position:static;width:auto;height:auto;clip-path:none}
h1{font-size:clamp(21px,5vw,32px);margin:0 0 10px}
.page-hero+section{padding:0;margin:0;border:0;background:transparent}
.results-grid{grid-template-columns:1fr;margin:0}
.result-card{padding:12px;border-top:3px solid #d71920}
.result-meta{font-size:14px;font-weight:600;color:#36414b;line-height:1.4}
.number-list{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:5px}
.number-list li{min-width:0;padding:5px 0;font-size:clamp(16px,4.6vw,22px);font-weight:700;background:#f1f3f6;color:#17191c}
.number-group strong{font-size:15px}
.number-group:last-child{margin-bottom:0}
.top-prizes td{font-size:clamp(22px,6vw,30px);padding:4px}
.top-prizes th{padding:5px 1px}
.status-box{margin-top:12px;font-size:14px}
html[data-theme="dark"] .result-meta{color:#e0e5eb}
html[data-theme="dark"] .number-list li{color:#fff;background:#31363e;border-color:#656c76}
html[data-theme="dark"] .status-box{background:#242424;color:#e1e4e8}
html[data-theme="dark"] .result-card{border-top-color:#ff474e}
@media(max-width:760px){
.header-inner{flex-wrap:nowrap;align-items:center;padding:2px 6px}
.primary-nav{min-width:0;flex-wrap:wrap;white-space:nowrap;gap:0}
.primary-nav a{font-size:13px;padding:4px 6px;min-height:34px}
.page-shell{padding:0 10px}
.result-card{padding:10px}
}
</style>'''


def page_document(
    *,
    title: str,
    description: str,
    path: str,
    h1: str,
    lead: str,
    body: str,
    current: str,
    language: str = "en-MY",
    hreflang: bool = False,
    crumbs: list[tuple[str, str]] | None = None,
    draw_first: bool = False,
) -> str:
    crumbs = crumbs or [("Home", "/"), (h1, path)]
    breadcrumb_html = " &rsaquo; ".join(
        f'<a href="{esc(href)}">{esc(name)}</a>' if index < len(crumbs) - 1 else esc(name)
        for index, (name, href) in enumerate(crumbs)
    )
    alternates = ""
    if hreflang:
        alternates = (
            '<link rel="alternate" hreflang="en-MY" href="https://my4d.co/">'
            '<link rel="alternate" hreflang="ms-MY" href="https://my4d.co/ms/">'
            '<link rel="alternate" hreflang="x-default" href="https://my4d.co/">'
        )
    schema = page_schema(title, description, path, language, crumbs)
    breadcrumb_label = "Jejak halaman" if language == "ms-MY" else "Breadcrumb"
    locale = ('<script data-site-locale-loader defer src="/assets/site-locale.js?v=20261224b"></script>\n  '
              if language == "ms-MY" else "")
    intro = "" if draw_first else f'\n    <p class="lead">{esc(lead)}</p>'
    draw_style = ("\n  " + LIVE_DRAW_STYLE) if draw_first else ""
    document = f"""<!doctype html>
<html lang="{esc(language)}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <link rel="stylesheet" href="/assets/theme.css?v=20261003r1">
  {locale}<script src="/assets/theme.js?v=20261223"></script>
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <link rel="canonical" href="{esc(canonical(path))}">
  {alternates}
  <link rel="stylesheet" href="/assets/site.css?v=20260824-b23">{draw_style}
  <script type="application/ld+json">{schema}</script>
</head>
<body>
<header class="site-header"><div class="header-inner"><a class="site-brand" href="/">MY4D</a><nav class="primary-nav" aria-label="{'Navigasi utama' if language == 'ms-MY' else 'Primary'}">{nav(current, language)}</nav></div></header>
<main class="page-shell">
  <section class="page-hero">
    <nav class="breadcrumbs" aria-label="{breadcrumb_label}">{breadcrumb_html}</nav>
    <h1>{esc(h1)}</h1>{intro}
  </section>
  {body}
</main>
{footer(language)}
</body>
</html>
"""
    return "\n".join(line.rstrip() for line in document.splitlines()) + "\n"


def result_status(results: dict[str, Any], keys: Iterable[str]) -> str:
    shown = [results["providers"][key] for key in keys]
    latest = max(shown, key=lambda provider: datetime.strptime(provider["drawDate"], "%d-%m-%Y"))
    return (
        '<div class="status-box">'
        f'<p><strong>Most recent provider draw shown:</strong> {esc(latest["drawDate"])} ({esc(latest["drawDay"])})</p>'
        f'<p><strong>Data file updated:</strong> {esc(results["updated"])}</p>'
        '<p>Use this as a reference and verify important results with the relevant provider.</p>'
        '</div>'
    )


def result_grid(results: dict[str, Any], keys: Iterable[str], heading: str, *, draw_first: bool = False) -> str:
    keys = tuple(keys)
    status = result_status(results, keys)
    return (
        '<section class="content-card">'
        f'<h2>{esc(heading)}</h2>{"" if draw_first else status}'
        f'<div class="results-grid">{pre.render_cards(results, keys)}</div>{status if draw_first else ""}'
        '</section>'
    )


def provider_page(results: dict[str, Any], config: dict[str, Any]) -> str:
    body = result_grid(results, config["keys"], "Latest completed result", draw_first=config in LIVE_DRAW_PAGES)
    example = config.get("example_number")
    lookup = ""
    if example:
        operator = config["keys"][0]
        lookup = (f'<p><a href="/prize-history/#number={example}&amp;operator={operator}">'
                  f'Look up {example} in past 4D results</a>. '
                  'Choose 6 September 2026 to isolate this example, or clear the number and search again to see other prizes from that draw.</p>'
                  f'<p lang="ms"><a href="/ms/#contoh-{operator}">{esc(config["malay_example"])}</a></p>')
    body += (
        '<section class="content-card"><h2>What this result page covers</h2>'
        + (f'<h3>{esc(config["question"])}</h3><p>Historical example from the <a href="/results/2026-09-06/">6 September 2026 results</a>. '
           'For the latest draw, use the cards above or <a href="/">check today’s Malaysia 4D results</a>. '
           '<a href="/ms/" lang="ms">Keputusan 4D hari ini</a></p>' if "question" in config else "")
        +
        (f'<h3>{esc(config["context"])}</h3>' if config in LIVE_DRAW_PAGES else f'<p>{esc(config["context"])}</p>')
        + f'<p>{esc(config["coverage"])}</p>'
        '<h2>How to read and verify the result</h2>'
        f'<p>{esc(config["reading"])}</p>{lookup}'
        f'<p>{esc(config["verification"])}</p>'
        '<p>The imported update time records when the data file changed. It does not by itself establish official status, finality or endorsement.</p>'
        + ('<p><a href="/">Compare all Malaysia 4D results</a> or read the <a href="/4d-prize-guide/">4D prize guide</a>.</p>'
           if config in LIVE_DRAW_PAGES else
           '<p>Checking an earlier draw? See the <a href="/past-results/">available draw dates</a>. For a four-digit number, use <a href="/prize-history/">4D number history</a> and check the provider and date of each match.</p>')
        +
        f'<p><a href="{esc(config["related_href"])}">{esc(config["related_label"])}</a></p>'
        '<p><a href="/methodology.html">Read the source, freshness and correction methodology.</a></p></section>'
    )
    current = "magnum" if config["slug"].startswith("magnum") else "toto" if config["slug"].startswith("sports") else "damacai" if config["slug"].startswith("da-ma") else ""
    return page_document(
        title=config["title"], description=config["description"], path=f'/{config["slug"]}/',
        h1=config["h1"], lead=config["lead"], body=body, current=current, draw_first=config in LIVE_DRAW_PAGES,
    )


def region_page(results: dict[str, Any], config: dict[str, Any]) -> str:
    body = result_grid(results, config["keys"], "Provider comparison")
    body += (
        '<section class="content-card"><h2>What this regional page covers</h2>'
        f'<p>{esc(config["scope"])}</p>'
        '<h2>How to compare the results</h2>'
        f'<p>{esc(config["reading"])}</p>'
        f'<p>{esc(config["verification"])}</p>'
        '<ul class="page-links">'
        + "".join(f'<li><a href="{esc(href)}">{esc(label)}</a></li>' for label, href in config["links"])
        + '</ul></section>'
    )
    return page_document(
        title=config["title"], description=config["description"], path=f'/{config["slug"]}/',
        h1=config["h1"], lead=config["lead"], body=body, current="",
    )


def archive_page(results: dict[str, Any], iso_date: str, *, provider_keys: Iterable[str] | None = None) -> str:
    display_date = datetime.strptime(iso_date, "%Y-%m-%d").strftime("%d %B %Y")
    path = f"/results/{iso_date}/"
    draw_date = datetime.strptime(iso_date, "%Y-%m-%d").strftime("%d-%m-%Y")
    selected = tuple(pre.REQUIRED_PROVIDERS if provider_keys is None else provider_keys)
    if len(set(selected)) != len(selected) or set(selected) - set(pre.REQUIRED_PROVIDERS):
        raise pre.ValidationError("archive provider selection contains duplicate or unknown keys")
    matching_providers = tuple(
        key for key in selected if results["providers"][key].get("drawDate") == draw_date
    )
    if not matching_providers:
        raise pre.ValidationError(f"archive {iso_date} has no provider results with that draw date")
    body = result_grid(results, matching_providers, f"Recorded provider results for {display_date}")
    body += (
        '<section class="content-card"><h2>Archive scope</h2>'
        '<p>This dated page includes only provider records whose own draw date matches the date in this URL. Providers with a different schedule or draw date are not relabelled to fit the archive.</p>'
        '<p>Older result archives are retained as files. If an older draw needs a correction, verified retained source data and a dated manual rebuild are required; the current automated job regenerates only its newest completed draw.</p>'
        '<p><a href="/past-results/">Browse available past results.</a></p></section>'
    )
    return page_document(
        title=f"Malaysia 4D Results for {display_date} | MY4D",
        description=f"Recorded Malaysia 4D results for {display_date}, including provider draw dates, numbers and source-status guidance.",
        path=path, h1=f"Malaysia 4D Results: {display_date}",
        lead="An archive containing only provider results recorded with this draw date.",
        body=body, current="history",
        crumbs=[("Home", "/"), ("Past results", "/past-results/"), (display_date, path)],
    )


def archive_dates(planned: dict[Path, str], current_iso: str) -> list[str]:
    dates = {current_iso}
    archive_root = REPO_ROOT / "results"
    if archive_root.exists():
        for child in archive_root.iterdir():
            if child.is_dir() and re.fullmatch(r"\d{4}-\d{2}-\d{2}", child.name) and (child / "index.html").exists():
                dates.add(child.name)
    for path in planned:
        match = re.search(r"results[\\/](\d{4}-\d{2}-\d{2})[\\/]index\.html$", str(path))
        if match:
            dates.add(match.group(1))
    return sorted(dates, reverse=True)


def archive_lastmods(
    metadata: dict[str, Any],
    dates: list[str],
    *,
    current_iso: str,
    content_modified_iso: str,
    mode: str,
    now: datetime | None = None,
) -> dict[str, str]:
    """Validate deterministic sitemap dates for every retained archive."""
    if metadata.get("schemaVersion") != ARCHIVE_METADATA_SCHEMA_VERSION:
        raise pre.ValidationError(
            f"archive metadata schemaVersion must be {ARCHIVE_METADATA_SCHEMA_VERSION}"
        )
    records = metadata.get("archives")
    if not isinstance(records, dict) or not records:
        raise pre.ValidationError("archive metadata records are missing")

    expected_dates = set(dates)
    recorded_dates = set(records)
    extra_dates = sorted(recorded_dates - expected_dates)
    missing_dates = sorted(expected_dates - recorded_dates)
    allowed_missing = {current_iso} if mode == "staging" else set()
    if extra_dates:
        raise pre.ValidationError(
            "archive metadata contains unretained dates: " + ", ".join(extra_dates)
        )
    if set(missing_dates) - allowed_missing:
        raise pre.ValidationError(
            "archive metadata is missing retained dates: " + ", ".join(missing_dates)
        )

    reference_now = now or datetime.now(pre.MYT)
    if reference_now.tzinfo is None or reference_now.utcoffset() is None:
        reference_now = reference_now.replace(tzinfo=pre.MYT)
    validated: dict[str, str] = {}
    for archive_date in sorted(recorded_dates):
        try:
            parsed_archive_date = datetime.strptime(archive_date, "%Y-%m-%d")
        except ValueError as exc:
            raise pre.ValidationError(
                f"archive metadata contains invalid date {archive_date!r}"
            ) from exc
        record = records[archive_date]
        if not isinstance(record, dict) or set(record) != {"lastmod"}:
            raise pre.ValidationError(
                f"archive metadata record for {archive_date} must contain only lastmod"
            )
        lastmod = record.get("lastmod")
        if not isinstance(lastmod, str):
            raise pre.ValidationError(f"archive metadata lastmod for {archive_date} is invalid")
        try:
            parsed_lastmod = datetime.strptime(lastmod, "%Y-%m-%d")
        except ValueError as exc:
            raise pre.ValidationError(
                f"archive metadata lastmod for {archive_date} is invalid"
            ) from exc
        if parsed_lastmod.date() < parsed_archive_date.date():
            raise pre.ValidationError(
                f"archive metadata lastmod for {archive_date} predates the archive"
            )
        if parsed_lastmod.date() > reference_now.astimezone(pre.MYT).date():
            raise pre.ValidationError(
                f"archive metadata lastmod for {archive_date} is in the future"
            )
        validated[archive_date] = lastmod

    if mode == "staging":
        validated[current_iso] = max(
            validated.get(current_iso, content_modified_iso),
            content_modified_iso,
        )
    elif validated.get(current_iso, "") < content_modified_iso:
        raise pre.ValidationError(
            f"archive metadata lastmod for current archive {current_iso} "
            f"predates the snapshot update {content_modified_iso}"
        )
    return validated


ARCHIVE_COVERAGE = {
    "2026-08-23": "Magnum, Sports Toto, Da Ma Cai, Singapore Pools, Sabah 88, Sandakan STC, Special Cash Sweep and Grand Dragon",
    "2026-08-24": "Grand Dragon 4D only",
    "2026-09-05": "Magnum, Sports Toto, Da Ma Cai, Singapore Pools, Sabah 88, Sandakan STC and Special Cash Sweep",
    "2026-09-06": "Magnum, Sports Toto, Da Ma Cai, Singapore Pools, Sabah 88, Sandakan STC and Special Cash Sweep",
}


def past_results_page(dates: list[str]) -> str:
    links = "".join(
        f'<li><a href="/results/{date}/">{datetime.strptime(date, "%Y-%m-%d").strftime("%d %B %Y")}</a>'
        f' — {esc(ARCHIVE_COVERAGE.get(date, "View recorded providers"))}</li>'
        for date in dates
    )
    body = (
        '<section class="content-card"><h2>Available completed draw archives</h2>'
        f'<ul class="archive-list">{links}</ul>'
        '<p>Looking for a specific number? Use the <a href="/prize-history/">4D number history search</a> to check more dates. Review <a href="/prize-history/#coverage">coverage by year</a> first, especially for older Sports Toto consolation numbers.</p>'
        '<h2>What if the draw date is missing?</h2><p>The list above covers selected full draw boards. The <a href="/prize-history/">number search</a> covers more dates. Choose the provider first, then enter the four digits. Check the date and category on each match against your ticket. For the latest draw, use the <a href="/">Malaysia 4D results page</a> or <a href="/ms/" lang="ms">keputusan 4D hari ini</a>.</p><h2>What a dated archive contains</h2>'
        '<p>Each archive URL represents one completed draw date and includes only provider records carrying that same date. Providers can follow different schedules, so an older provider record is not relabelled to make a date page look more complete.</p>'
        '<p>The page preserves the provider name, its draw date, available draw number and the result categories stored in the verified result record. The date in the URL describes the draw; the separate update timestamp records when the retained website file changed.</p>'
        '<h2>How to use the history carefully</h2>'
        '<ol><li>Open the required completed date.</li><li>Find the named provider and confirm its draw number.</li><li>Keep each number with its top, special or consolation label.</li><li>Verify important historical information with the relevant provider.</li></ol>'
        '<p>For more recent results, compare <a href="/west-malaysia-4d-results/">Magnum, Sports Toto and Da Ma Cai</a> or <a href="/east-malaysia-4d-results/">Sabah and Sarawak results</a>.</p>'
        '<p><a href="/methodology.html">Read the source, retention and correction methodology.</a></p></section>'
    )
    return page_document(
        title="Malaysia 4D Past Results by Date and Provider | MY4D",
        description="Find August and September 2026 4D draw results by date and provider. Check which boards are available or search earlier draws by four-digit number.",
        path="/past-results/", h1="Malaysia 4D Past Results",
        lead="Choose a draw date below. Each entry lists the providers recorded for that date.",
        body=body, current="history",
    )


def prize_guide_page() -> str:
    body = """
<section class="content-card">
  <h2>What the common result labels mean</h2>
  <p>A result table identifies numbers by category; it does not by itself determine what a ticket is worth. Read the provider, product, draw date and draw number before comparing any number.</p>
  <table class="guide-table">
    <caption>Common labels used on the result pages</caption>
    <thead><tr><th scope="col">Label</th><th scope="col">What this site displays</th><th scope="col">What to check</th></tr></thead>
    <tbody>
      <tr><th scope="row">First, second and third prize</th><td>The three top result-number positions for the named draw.</td><td>Match the exact number, including any leading zero, and keep it with its displayed position.</td></tr>
      <tr><th scope="row">Special</th><td>A separate group of published result numbers.</td><td>Do not treat a special number as a top-three result.</td></tr>
      <tr><th scope="row">Consolation</th><td>Another separately labelled group of result numbers.</td><td>Keep the category label when recording or comparing the result.</td></tr>
      <tr><th scope="row">3D, 5D, 6D or lotto</th><td>Product-specific formats shown only when present in the retained source data.</td><td>Use that product's own labels and rules; these fields are not ordinary 4D categories.</td></tr>
    </tbody>
  </table>
  <h2>Why fixed prize amounts are not listed here</h2>
  <p>Prize value, eligibility and claim rules can depend on the provider, product, ticket type, stake, draw and current terms. Those rules can change independently of the result number. MY4D therefore does not infer a payout from a number, promise that a ticket wins, or present an imported jackpot figure as claim advice.</p>
  <p>For a monetary value or claim decision, use the relevant provider's current rules and the information printed on the ticket. The result pages are an independent factual reference, not a substitute for provider confirmation.</p>
  <h2>A careful checking sequence</h2>
  <ol>
    <li>Choose the provider and product named on the ticket or record.</li>
    <li>Match the provider draw date and draw number.</li>
    <li>Compare every digit exactly and preserve leading zeroes.</li>
    <li>Keep the number with its first, second, third, special or consolation label.</li>
    <li>Verify prize value, eligibility and claim details with the relevant provider.</li>
  </ol>
  <h2>How to tell Special from Consolation in a 4D result</h2>
  <p>In <a href="/results/2026-09-06/">Sports Toto draw 6182-26 on 6 September 2026</a>, <a href="/prize-history/#number=0122&amp;operator=toto">0122</a> appears under Special and <a href="/prize-history/#number=0656&amp;operator=toto">0656</a> under Consolation. Both begin with zero. Keep all four digits and read the heading above the matching number.</p>
  <p>For a different draw, open <a href="/">today&#39;s Malaysia 4D results</a> or <a href="/past-results/">choose an earlier draw date</a>. For Malay category names, see <a href="/ms/" lang="ms">cara membaca keputusan 4D</a>.</p>
  <h2>Choose a provider result</h2>
  <ul class="page-links"><li><a href="/magnum-4d-results/">Magnum 4D results</a></li><li><a href="/sports-toto-4d-results/">Sports Toto results</a></li><li><a href="/da-ma-cai-results/">Da Ma Cai results</a></li></ul>
  <p><a href="/methodology.html">Read how source, freshness and correction checks are handled.</a></p>
</section>"""
    return page_document(
        title="Malaysia 4D Prize Guide | Result Labels Explained | MY4D",
        description="Understand common Malaysia 4D prize and result-table labels without unsupported payout or winning claims.",
        path="/4d-prize-guide/", h1="Malaysia 4D Prize Guide",
        lead="A factual guide to common labels used in 4D result tables.",
        body=body, current="",
    )


def malay_card(key: str, provider: dict[str, Any]) -> str:
    name = pre.DISPLAY_NAMES.get(key, provider.get("name", key))
    draw_date = malay_draw_date(provider.get("drawDate"), provider.get("drawDay"))
    draw_no = f' · Nombor cabutan: {esc(provider["drawNo"])}' if provider.get("drawNo") else ""
    provider_link = pre.PROVIDER_LINKS.get(key)
    heading = esc(name) if not provider_link else f'<a href="{esc(provider_link)}">{esc(name)}</a>'
    special = "".join(f"<li>{esc(value)}</li>" for value in pre.meaningful_numbers(provider.get("special")))
    consolation = "".join(f"<li>{esc(value)}</li>" for value in pre.meaningful_numbers(provider.get("consolation")))
    three_d = ""
    if key == "sabah88":
        values = provider.get("threeD", {})
        three_d = f"""
  <table class="top-prizes"><caption class="sr-only">Hadiah utama 3D Sabah 88</caption><thead><tr><th scope="col">Hadiah pertama 3D</th><th scope="col">Hadiah kedua 3D</th><th scope="col">Hadiah ketiga 3D</th></tr></thead>
  <tbody><tr><td>{esc(values.get("first"))}</td><td>{esc(values.get("second"))}</td><td>{esc(values.get("third"))}</td></tr></tbody></table>"""
    return f"""<article class="result-card">
  <div class="provider-heading"><h3 class="provider-title">{heading}</h3></div>
  <p class="result-meta">Tarikh cabutan: {esc(draw_date)}{draw_no}</p>
  <table class="top-prizes"><caption class="sr-only">Hadiah utama untuk {esc(name)}</caption><thead><tr><th scope="col">Hadiah pertama</th><th scope="col">Hadiah kedua</th><th scope="col">Hadiah ketiga</th></tr></thead>
  <tbody><tr><td>{esc(provider.get("first"))}</td><td>{esc(provider.get("second"))}</td><td>{esc(provider.get("third"))}</td></tr></tbody></table>
  <div class="number-group"><strong>Hadiah khas</strong><ul class="number-list">{special}</ul></div>
  <div class="number-group"><strong>Hadiah saguhati</strong><ul class="number-list">{consolation}</ul></div>
  {three_d}
</article>"""


def malay_draw_date(value: Any, day: Any) -> str:
    months = ("Januari", "Februari", "Mac", "April", "Mei", "Jun", "Julai", "Ogos", "September", "Oktober", "November", "Disember")
    days = {"Mon": "Isnin", "Tue": "Selasa", "Wed": "Rabu", "Thu": "Khamis", "Fri": "Jumaat", "Sat": "Sabtu", "Sun": "Ahad"}
    parsed = datetime.strptime(str(value), "%d-%m-%Y")
    return f"{parsed.day} {months[parsed.month - 1]} {parsed.year} ({days.get(str(day), str(day))})"


def malay_updated(value: Any) -> str:
    months = ("Januari", "Februari", "Mac", "April", "Mei", "Jun", "Julai", "Ogos", "September", "Oktober", "November", "Disember")
    match = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2}) (\d{2}:\d{2}) MYT", str(value))
    if not match:
        return str(value)
    year, month, day, clock = match.groups()
    return f"{int(day)} {months[int(month) - 1]} {year}, {clock} MYT"


def malay_page(results: dict[str, Any]) -> str:
    cards = "".join(
        malay_card(key, results["providers"][key])
        for key in MALAY_PROVIDER_KEYS
    )
    draw_date = malay_draw_date(results["drawDate"], results["drawDay"])
    updated = malay_updated(results["updated"])
    body = f"""
<section class="content-card">
  <h2>Keputusan 4D mengikut penyedia</h2>
  <p>Semak tarikh pada kad penyedia sebelum membandingkan nombor tiket. Jika kad masih menunjukkan tarikh lama, keputusan untuk cabutan baharu belum dipaparkan pada kad itu. Masa kemas kini laman boleh berubah apabila penyedia lain mengeluarkan keputusan.</p>
  <p>Untuk cabutan di Sabah, pilih <a href="/sabah-88-4d-results/">Sabah 88</a> atau <a href="/sandakan-stc-4d-results/">Sandakan STC</a> mengikut nama pada tiket. Untuk Sarawak, semak <a href="/special-cash-sweep-results/">Special Cash Sweep</a>.</p>
  <p>Bandingkan <a href="/west-malaysia-4d-results/">keputusan 4D Semenanjung Malaysia</a> atau pilih satu penyedia sahaja: <a href="/magnum-4d-results/">Magnum 4D</a>, <a href="/sports-toto-4d-results/">Sports Toto</a> atau <a href="/da-ma-cai-results/">Da Ma Cai</a>. Untuk Sabah dan Sarawak, lihat <a href="/east-malaysia-4d-results/">keputusan Malaysia Timur</a>.</p>
  <div class="status-box"><p><strong>Tarikh keputusan terkini yang dipaparkan:</strong> {esc(draw_date)}</p><p><strong>Masa kemas kini data:</strong> {esc(updated)}</p></div>
  <div class="results-grid">{cards}</div>
  <h2>Cara membaca keputusan</h2>
  <p>Padankan nama penyedia, tarikh dan nombor cabutan pada tiket dengan kad di atas. Semak keempat-empat digit mengikut urutan asal, termasuk sifar di hadapan. Kemudian semak kategori hadiah pertama, kedua, ketiga, khas dan saguhati.</p>
  <h2>Kad mana yang perlu saya semak?</h2>
  <p id="contoh-toto">Untuk tiket <a href="/sports-toto-4d-results/">Sports Toto 4D</a>, semak kad 4D. Kad 5D, 6D dan Lotto memaparkan permainan lain. Dalam cabutan 6182-26 pada 6 September 2026, <a href="/prize-history/#number=0122&amp;operator=toto">0122 ialah hadiah khas</a> dan 0656 ialah hadiah saguhati.</p>
  <p id="contoh-damacai">Untuk <a href="/da-ma-cai-results/">Da Ma Cai</a>, semak jenis permainan pada tiket. Dalam cabutan 6129-26 pada 6 September 2026, hadiah pertama 4D ialah <a href="/prize-history/#number=0694&amp;operator=damacai">0694</a>. Kad 1+3D pula memaparkan 720 694. Semak kedua-dua kumpulan digit untuk 1+3D.</p>
  <h2 id="contoh-magnum">Cara semak nombor Magnum 4D yang bermula dengan sifar</h2>
  <p>Contohnya, dalam <a href="/results/2026-09-06/">cabutan 6 September 2026</a>, hadiah pertama Magnum 4D ialah 0063 (cabutan 419-26). Untuk menyemak rekod ini, buka <a href="/prize-history/#number=0063&amp;operator=magnum">carian Magnum 0063</a> atau pilih tarikh dalam <a href="/prize-history/">carian nombor 4D</a>. Jika anda memasukkan 0630, anda akan mencari nombor yang berbeza.</p>
  <h2>Bagaimana jika tarikh cabutan berbeza?</h2>
  <p>Jika kad masih menunjukkan tarikh semalam, keputusan itu hanya untuk cabutan semalam. Walaupun masa kemas kini laman sudah berubah, semak tarikh pada kad penyedia sebelum membandingkan nombor.</p>
  <h2>Cara semak keputusan 4D yang lepas</h2>
  <p>Jika anda tahu tarikh cabutan, lihat <a href="/past-results/">senarai tarikh dalam arkib</a>. Jika anda hanya tahu nombor, buka <a href="/prize-history/">carian sejarah nombor 4D</a>, masukkan empat digit dan pilih penyedia.</p>
  <p>Tiada padanan? Semak <a href="/prize-history/#coverage">liputan arkib mengikut tahun</a>. Sebahagian rekod lama Sports Toto tidak menyenaraikan hadiah saguhati. Bagi Sabah 88, Sandakan STC dan Special Cash Sweep, carian sejarah hanya meliputi 5 dan 6 September 2026.</p>
  <h2>Apakah perbezaan antara hadiah khas dan saguhati?</h2>
  <p>Hadiah khas dilabel sebagai “Special” dalam bahasa Inggeris dan hadiah saguhati sebagai “Consolation”. Jika nombor anda tiada dalam tiga hadiah utama, semak kedua-dua senarai pada kad yang sama.</p>
  <h2>Sumber dan pengesahan</h2>
  <p>MY4D ialah laman maklumat bebas dan tidak mewakili penyedia keputusan yang dinamakan pada halaman ini. Keputusan bagi beberapa penyedia utama disemak silang menggunakan dua suapan data agregat, manakala keputusan bagi penyedia lain diperoleh daripada satu suapan automatik. Untuk pengesahan, bandingkan nombor dan tarikh cabutan dengan keputusan yang diterbitkan oleh penyedia berkaitan.</p>
  <p><a href="/methodology.html">Baca kaedah sumber, kesegaran data dan pembetulan.</a></p>
  <p class="language-switch"><a href="/" hreflang="en-MY">Lihat halaman ini dalam bahasa Inggeris</a></p>
</section>"""
    return page_document(
        title="Keputusan 4D Hari Ini Malaysia | Magnum, Toto dan Da Ma Cai | MY4D",
        description="Semak keputusan 4D hari ini mengikut tarikh dan nombor cabutan. Cari hadiah pertama, kedua, ketiga, khas dan saguhati atau semak nombor 4D lama.",
        path="/ms/", h1="Keputusan 4D Hari Ini Malaysia",
        lead="Semak keputusan 4D hari ini bagi penyedia utama di Malaysia, bersama tarikh cabutan dan masa kemas kini.",
        body=body, current="ms", language="ms-MY", hreflang=True,
        crumbs=[("Utama", "/"), ("Keputusan 4D", "/ms/")],
    )


def sitemap_document(paths: list[tuple[str, str]]) -> str:
    rows = []
    for path, lastmod in paths:
        rows.append(f"  <url>\n    <loc>{esc(canonical(path))}</loc>\n    <lastmod>{lastmod}</lastmod>\n  </url>")
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(rows) + "\n</urlset>\n"


def build(
    results: dict[str, Any],
    policy: dict[str, Any],
    *,
    mode: str,
    now: datetime | None = None,
) -> dict[Path, str]:
    pre.validate_results_shape(results, now=now)
    blockers = pre.policy_blockers(policy, results, mode=mode, now=now)
    if blockers:
        raise pre.ValidationError(mode.upper() + "_BLOCKED: " + "; ".join(blockers))

    current_iso = datetime.strptime(results["drawDate"], "%d-%m-%Y").strftime("%Y-%m-%d")
    content_modified_iso = pre.parse_updated(results["updated"]).strftime("%Y-%m-%d")
    planned: dict[Path, str] = {}

    index_path = REPO_ROOT / "index.html"
    index = index_path.read_text(encoding="utf-8")
    index = replace_marker(
        index,
        "UPDATED",
        f'<span data-generated-draw="{esc(results["drawDate"])}" data-generated-updated="{esc(results["updated"])}">'
        f'Draw {esc(results["drawDate"])} ({esc(results["drawDay"])}) · updated {esc(results["updated"])}</span>',
    )
    index = replace_marker(index, "RESULTS", "\n" + pre.render_results_fragment(results))
    planned[index_path] = index

    provider_pages = PROVIDER_PAGES + tuple(
        c for c in LIVE_DRAW_PAGES if c["keys"][0] in results["providers"]
    )
    for config in provider_pages:
        planned[REPO_ROOT / config["slug"] / "index.html"] = provider_page(results, config)
    for config in REGION_PAGES:
        planned[REPO_ROOT / config["slug"] / "index.html"] = region_page(results, config)

    archive_path = REPO_ROOT / "results" / current_iso / "index.html"
    planned[archive_path] = archive_page(results, current_iso)
    dates = archive_dates(planned, current_iso)
    metadata = pre.read_json(ARCHIVE_METADATA_PATH)
    archive_lastmod = archive_lastmods(
        metadata,
        dates,
        current_iso=current_iso,
        content_modified_iso=content_modified_iso,
        mode=mode,
        now=now,
    )
    planned[REPO_ROOT / "past-results" / "index.html"] = past_results_page(dates)
    planned[REPO_ROOT / "4d-prize-guide" / "index.html"] = prize_guide_page()
    planned[REPO_ROOT / "ms" / "index.html"] = malay_page(results)

    static_paths = [
        ("/", content_modified_iso),
        ("/privacy.html", "2026-09-17"),
        ("/disclaimer.html", "2026-08-24"),
        ("/about.html", "2026-11-22"),
        ("/methodology.html", "2026-12-21"),
        ("/affiliate-disclosure.html", "2026-08-24"),
        ("/dictionary.html", "2026-09-17"),
        ("/prize-history/", "2026-12-24"),
    ]
    generated_paths = [(f'/{config["slug"]}/', content_modified_iso) for config in provider_pages + REGION_PAGES]
    generated_paths.extend([("/past-results/", content_modified_iso), ("/4d-prize-guide/", "2026-08-24"), ("/ms/", content_modified_iso)])
    archive_paths = [
        (f"/results/{date}/", archive_lastmod[date])
        for date in dates
    ]
    planned[REPO_ROOT / "sitemap.xml"] = sitemap_document(static_paths + generated_paths + archive_paths)
    return planned


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("staging", "publication"), required=True)
    parser.add_argument("--results", type=Path, default=REPO_ROOT / "results.json")
    parser.add_argument("--policy", type=Path, default=TOOL_DIR / "provenance-policy.json")
    parser.add_argument("--check", action="store_true", help="fail if generated files differ; do not write")
    return parser.parse_args(argv)


def run(argv: list[str]) -> int:
    args = parse_args(argv)
    try:
        results = pre.read_json(args.results.resolve())
        policy = pre.read_json(args.policy.resolve())
        planned = build(results, policy, mode=args.mode)
        changed = [path for path, content in planned.items() if not path.exists() or path.read_text(encoding="utf-8") != content]
        if args.check:
            if changed:
                print("OUT_OF_DATE: " + ", ".join(str(path.relative_to(REPO_ROOT)) for path in changed), file=sys.stderr)
                return 1
            print(f"CHECKED {len(planned)} generated files")
            return 0
        written = [path for path, content in planned.items() if atomic_write(path, content)]
        print(f"BUILT {len(planned)} files; changed {len(written)}")
        for path in written:
            print(path.relative_to(REPO_ROOT))
        return 0
    except (OSError, pre.ValidationError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


def main() -> None:
    raise SystemExit(run(sys.argv[1:]))


if __name__ == "__main__":
    main()
