#!/usr/bin/env python3
"""Swap the four hand-written English guide bodies in tools/build-en-guides.py for the
expanded editions in qa/build/en-*.html, and extend PAGES with date/FAQ data."""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "qa", "build")
TARGET = os.path.join(ROOT, "tools", "build-en-guides.py")

MAP = {
    "MDD": "en-bitcoin-mdd-bear-market.html",
    "MA200": "en-200-week-moving-average.html",
    "HALVING": "en-halving-cycle-timing.html",
    "PLAYBOOK": "en-profit-taking-playbook.html",
}


def fragment(path):
    raw = open(path, encoding="utf-8").read()
    body = re.search(r"<!--BODY-->(.*?)<!--/BODY-->", raw, re.S).group(1).strip()
    faq = re.search(r"<!--FAQ-->(.*?)<!--/FAQ-->", raw, re.S).group(1).strip()
    return body, json.loads(faq)


src = open(TARGET, encoding="utf-8").read()

for name, fname in MAP.items():
    body, _ = fragment(os.path.join(BUILD, fname))
    pat = re.compile(r'(\n%s = """\n).*?(\n"""\n)' % name, re.S)
    if not pat.search(src):
        raise SystemExit("body constant not found: " + name)
    src = pat.sub(lambda m: m.group(1) + body + m.group(2), src, count=1)
    print("replaced", name, len(body.splitlines()), "lines")

# PAGES: add published/modified/faq per entry, keyed by slug.
faqs = {slug: fragment(os.path.join(BUILD, f))[1] for slug, f in
        [("bitcoin-mdd-bear-market.html", "en-bitcoin-mdd-bear-market.html"),
         ("200-week-moving-average.html", "en-200-week-moving-average.html"),
         ("halving-cycle-timing.html", "en-halving-cycle-timing.html"),
         ("profit-taking-playbook.html", "en-profit-taking-playbook.html")]}

start = src.index("PAGES = [")
end = src.index("\n]\n", start) + 3
block = src[start:end]

entries = []
pattern = re.compile(
    r'    \(\n        "([^"]+)",\n        "([^"]+)",\n        "(.*?)",\n        "(.*?)",\n        "(.*?)",\n        (\w+),\n    \),',
    re.S)
for m in pattern.finditer(block):
    slug, ko, title, og, desc, body_var = m.groups()
    if slug in faqs:
        mod = '"2026-12-10"'
        faq = json.dumps(faqs[slug], ensure_ascii=False, indent=4)
        faq = "\n".join("        " + line for line in faq.splitlines()).lstrip()
        entries.append(
            '    (\n        "%s",\n        "%s",\n        "%s",\n        "%s",\n        "%s",\n        %s,\n        "2026-12-09", %s,\n        FAQ_%s,\n        %s,\n    ),'
            % (slug, ko, title, og, desc, body_var, mod, body_var, faq))
    else:
        entries.append(
            '    (\n        "%s",\n        "%s",\n        "%s",\n        "%s",\n        "%s",\n        %s,\n        "2026-12-09", "2026-12-09", None,\n        None,\n    ),'
            % (slug, ko, title, og, desc, body_var))

new_block = "PAGES = [\n" + "\n".join(entries) + "\n]\n"
src = src[:start] + new_block + src[end:]

# Unpack the new 9-field tuples in main(), and carry the modified date onto the hub card.
src = src.replace(
    "    for slug, ko_slug, title, og_title, desc, body in PAGES:\n"
    "        html = page(slug, ko_slug, title, og_title, desc, body)",
    "    for slug, ko_slug, title, og_title, desc, body, published, modified, faq_var, faq in PAGES:\n"
    "        html = page(slug, ko_slug, title, og_title, desc, body, published, modified, faq)")
src = src.replace(
    '            "blurb": blurb, "minutes": minutes, "date": "2026-12-09",',
    '            "blurb": blurb, "minutes": minutes, "date": modified,')

# Reading times and hub blurbs for the rebuilt guides.
src = src.replace(
    '"bitcoin-mdd-bear-market.html": ("01", "Cycle analysis &amp; strategy", 9,',
    '"bitcoin-mdd-bear-market.html": ("01", "Cycle analysis &amp; strategy", 11,')
src = src.replace(
    '"200-week-moving-average.html": ("07", "Technical analysis &amp; sentiment", 9,',
    '"200-week-moving-average.html": ("07", "Technical analysis &amp; sentiment", 11,')
src = src.replace(
    '"halving-cycle-timing.html": ("18", "Cycle analysis &amp; strategy", 10,',
    '"halving-cycle-timing.html": ("18", "Cycle analysis &amp; strategy", 11,')
src = src.replace(
    '"profit-taking-playbook.html": ("19", "Cycle analysis &amp; strategy", 12,',
    '"profit-taking-playbook.html": ("19", "Cycle analysis &amp; strategy", 13,')

# The FAQPage data lives next to the PAGES list so the questions match the article text.
faq_block = []
for slug, f in [("bitcoin-mdd-bear-market.html", "en-bitcoin-mdd-bear-market.html"),
                ("200-week-moving-average.html", "en-200-week-moving-average.html"),
                ("halving-cycle-timing.html", "en-halving-cycle-timing.html"),
                ("profit-taking-playbook.html", "en-profit-taking-playbook.html")]:
    var = {"bitcoin-mdd-bear-market.html": "MDD", "200-week-moving-average.html": "MA200",
           "halving-cycle-timing.html": "HALVING", "profit-taking-playbook.html": "PLAYBOOK"}[slug]
    body = json.dumps(faqs[slug], ensure_ascii=False, indent=4)
    faq_block.append("FAQ_%s = %s\n" % (var, body))

marker = "PAGES = ["
src = src.replace(marker, "\n".join(faq_block) + "\n" + marker, 1)

open(TARGET, "w", encoding="utf-8").write(src)
print("build-en-guides.py updated:", len(src.splitlines()), "lines")
