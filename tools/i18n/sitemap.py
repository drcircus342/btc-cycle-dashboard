#!/usr/bin/env python3
"""Regenerate sitemap.xml for KO / EN / DE / JA / ES from the pages that actually exist.

  python3 tools/i18n/sitemap.py [--date 2026-12-12]
"""
import argparse
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
BASE = "https://www.bitcyclelab.com"
SKIP_DIRS = {"assets", "tools", "qa", "en", "de", "ja", "es", "zh", ".git", ".github", "node_modules"}

LANGS = ("ko", "en", "de", "ja", "es", "zh")
HREFLANG = {"zh": "zh-CN"}

PRIORITY = {
    "": ("daily", "1.0"),
    "bottom.html": ("daily", "1.0"),
    "peak.html": ("daily", "0.9"),
    "halving.html": ("daily", "0.9"),
    "strategies.html": ("weekly", "0.8"),
    "altcoins.html": ("daily", "0.8"),
    "cashflow.html": ("monthly", "0.8"),
    "why-bitcoin.html": ("monthly", "0.8"),
    "guides/": ("weekly", "0.8"),
    "about.html": ("monthly", "0.6"),
    "privacy.html": ("yearly", "0.4"),
    "terms.html": ("yearly", "0.4"),
    "contact.html": ("yearly", "0.4"),
}


def pages():
    """logical path -> set of languages that have the page"""
    out = {}
    for lang in LANGS:
        root = ROOT if lang == "ko" else os.path.join(ROOT, lang)
        if not os.path.isdir(root):
            continue
        for base, dirs, fs in os.walk(root):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
            for f in fs:
                if not f.endswith(".html"):
                    continue
                rel = os.path.relpath(os.path.join(base, f), root).replace(os.sep, "/")
                log = "" if rel == "index.html" else rel
                out.setdefault(log, set()).add(lang)
    return out


def url(lang, log):
    p = ("" if lang == "ko" else lang + "/") + (log if log else "index.html")
    if p == "index.html" or p.endswith("/index.html"):
        p = p[: -len("index.html")]
    return BASE + "/" + p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=None)
    args = ap.parse_args()
    import datetime
    date = args.date or datetime.date.today().isoformat()

    items = pages()
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for log in sorted(items, key=lambda p: (p != "", p)):
        langs = [l for l in LANGS if l in items[log]]
        freq, prio = PRIORITY.get(log, ("monthly", "0.5"))
        for lang in langs:
            lines.append("  <url>")
            lines.append("    <loc>%s</loc>" % url(lang, log))
            lines.append("    <lastmod>%s</lastmod>" % date)
            lines.append("    <changefreq>%s</changefreq>" % freq)
            lines.append("    <priority>%s</priority>" % prio)
            for alt in langs:
                lines.append('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (HREFLANG.get(alt, alt), url(alt, log)))
            if "ko" in langs:
                lines.append('    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % url("ko", log))
            lines.append("  </url>")
    lines.append("</urlset>")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("sitemap: %d pages, %d urls" % (len(items), sum(len(v) for v in items.values())))


if __name__ == "__main__":
    main()
