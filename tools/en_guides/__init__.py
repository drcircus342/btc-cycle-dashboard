"""English editions of the Korean guide library under /guides/.

Every guide lives in its own module (g03.py … g23.py) and exposes:

  NUM       "03"                      — guide number, used for sorting and labels
  SLUG      "puell-multiple.html"     — file name under en/guides/
  KO        "puell-multiple.html"     — the Korean guide it translates
  CATEGORY  "On-chain"                — hub grouping (see CAT_ORDER)
  BADGE     "On-chain indicator"      — the pill above the H1
  H1        article headline
  TITLE     <title> text
  OG        og:title / schema headline
  DESC      meta description (also og/twitter description)
  MINUTES   reading time shown in the byline
  DATE      ISO date for the byline and schema (datePublished)
  MODDATE   optional ISO date of the last revision; defaults to DATE
  FAQ       optional list of schema.org Question dicts for a FAQPage block
  BLURB     one-sentence card text on the hub
  BODY      the inner .article-body HTML (h2/h3 keep their ids)
  RELATED   [(label, href, text), …] for the "Read next" box
  ASIDE     optional extra sidebar block after the table of contents

The surrounding article chrome (header, byline, table of contents, related
links, sidebar) is built here so all 23 English pages stay structurally
identical to each other and to the five hand-written originals.
"""
import importlib
import os
import pkgutil
import re

# Hub grouping, in the order the Korean hub uses.
CAT_ORDER = [
    "Cycle analysis &amp; strategy",
    "Technical analysis &amp; sentiment",
    "On-chain",
    "Flows &amp; macro",
    "Tax &amp; accounts",
]

_HERE = os.path.dirname(os.path.abspath(__file__))


def _modules():
    out = []
    for info in sorted(pkgutil.iter_modules([_HERE])):
        if not re.fullmatch(r"g\d\d", info.name):
            continue
        out.append(importlib.import_module(__name__ + "." + info.name))
    out.sort(key=lambda m: m.NUM)
    return out


def _clean(text):
    import html as htmllib
    return htmllib.unescape(re.sub(r"<[^>]+>", "", text)).strip()


def faq_items(body):
    """FAQPage mainEntity from the visible .faq-item blocks, so the schema and the page
    always carry the same questions and answers."""
    items = []
    for m in re.finditer(r'<div class="faq-item">\s*<h3>(.*?)</h3>(.*?)</div>', body, re.S):
        question = _clean(m.group(1))
        answer = _clean(m.group(2))
        if question and answer:
            items.append({
                "@type": "Question",
                "name": question,
                "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"\s+", " ", answer)},
            })
    return items


def _toc(body):
    """Table of contents from the h2 ids, keeping each heading's own number."""
    items = re.findall(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', body, re.S)
    return [(aid, _clean(txt)) for aid, txt in items]


def render_article(m):
    toc = "\n".join(
        '            <li><a href="#%s">%s</a></li>' % (aid, text)
        for aid, text in _toc(m.BODY)
    )
    related = "\n".join(
        '            <a class="related-item" href="%s"><span>%s</span><strong>%s</strong></a>' % (href, label, text)
        for label, href, text in m.RELATED
    )
    aside = getattr(m, "ASIDE", "")
    if aside:
        aside = "        " + aside.strip() + "\n"
    date_text = _date_text(m.DATE)
    moddate = getattr(m, "MODDATE", m.DATE)
    moddate_text = _date_text(moddate)
    return """
<main id="main">
  <div class="wrap">
    <div class="article-layout">
      <article>
        <header class="article-header">
          <span class="badge badge-btc">%(badge)s</span>
          <h1>%(h1)s</h1>
          <div class="article-meta">
            <span><a class="article-author" href="/en/about.html">Chiyong Kim | BitCycleLab</a></span><span>·</span>
            <time datetime="%(date)s">%(date_text)s</time><span>·</span>
            <span>About %(minutes)s minutes</span>
          </div>
          <p class="article-updated">Last updated: %(moddate)s</p>
          <p class="article-note-line">Educational reference only — not financial or investment advice.</p>
        </header>

        <div class="article-body">%(body)s
          <p class="article-foot-meta"><span class="upd">Last updated: %(moddate)s</span><span>Educational reference only — not financial or investment advice.</span></p>
        </div>

        <div class="related">
          <h2>Read next</h2>
          <div class="related-list">
%(related)s
          </div>
        </div>
      </article>

      <aside>
        <nav class="toc" aria-label="Contents">
          <h4>Contents</h4>
          <ul>
%(toc)s
          </ul>
        </nav>
%(aside)s      </aside>
    </div>
  </div>
</main>
""" % {
        "badge": m.BADGE,
        "h1": m.H1,
        "date": m.DATE,
        "date_text": date_text,
        "moddate": moddate,
        "minutes": m.MINUTES,
        "body": m.BODY,
        "related": related,
        "toc": toc,
        "moddate_text": moddate_text,
        "aside": aside,
    }


_MONTHS = ["January", "February", "March", "April", "May", "June", "July",
           "August", "September", "October", "November", "December"]


def _date_text(iso):
    y, mth, d = iso.split("-")
    return "%d %s %s" % (int(d), _MONTHS[int(mth) - 1], y)


def render_hub(entries):
    """entries: list of dicts with num/slug/category/title/blurb/minutes/date."""
    by_cat = {}
    for e in entries:
        by_cat.setdefault(e["category"], []).append(e)

    blocks = []
    for cat in CAT_ORDER:
        items = by_cat.get(cat) or []
        if not items:
            continue
        cards = "\n".join(
            '      <a class="guide-card" href="/en/guides/%s">\n'
            '        <span class="num">GUIDE %s · %s</span>\n'
            '        <h3>%s</h3>\n'
            '        <p>%s</p>\n'
            '        <span class="meta">About %s min · %s</span>\n'
            '      </a>' % (e["slug"], e["num"], _short_cat(cat), e["title"], e["blurb"],
                            e["minutes"], _date_short(e["date"]))
            for e in items
        )
        blocks.append('    <h2 class="mt-2">%s</h2>\n    <div class="grid grid-2">\n%s\n    </div>' % (cat, cards))
    return "\n\n".join(blocks)


def _short_cat(cat):
    return (cat.replace(" &amp; ", " · ")
               .replace("Cycle analysis · strategy", "Cycle analysis")
               .replace("Technical analysis · sentiment", "Technical analysis")
               .replace("Flows · macro", "Flows")
               .replace("Tax · accounts", "Tax &amp; accounts"))


def _date_short(iso):
    y, mth, d = iso.split("-")
    return "%s.%s.%s" % (y, mth, d)


def hub_entries(mods, extra):
    rows = []
    for m in mods:
        rows.append({
            "num": m.NUM, "slug": m.SLUG, "category": m.CATEGORY,
            "title": _clean(m.H1), "blurb": _clean(m.BLURB),
            "minutes": m.MINUTES, "date": getattr(m, "MODDATE", m.DATE),
        })
    rows.extend(extra)
    rows.sort(key=lambda r: r["num"])
    return rows


def pages():
    return _modules()
