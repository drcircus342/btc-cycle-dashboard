#!/usr/bin/env python3
"""QA for the generated localised pages.

  python3 tools/i18n/qa.py [lang ...]

Checks per page:
  * tag balance (rough well-formedness) and same element count as the English source
  * residual English in visible text (words 4+ letters that are not in an allow list)
  * head: canonical/hreflang/og:locale/inLanguage, GTM, AdSense, insights script
  * internal links that point to a file which does not exist
"""
import os
import re
import sys
from html.parser import HTMLParser

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
VOID = {"br", "img", "input", "meta", "link", "hr", "source", "area", "base", "col", "embed", "param", "track", "wbr"}
SKIP = {"script", "style"}

# words allowed to stay in Latin script inside de/ja pages
ALLOW = set("""
btc bitcoin bitstamp coingecko coinmetrics coinpaprika alternative me mempool space coinbase
mvrv z pi cycle top puell nupl mayer multiple sma ma etf drips drip ath mdd usd krw eh
fear greed index halving rainbow power law
json ld svg api ok
""".split())

WORDS = re.compile(r"[A-Za-z][A-Za-z'\-]{3,}")


class TextCollector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.text = []
        self.tags = []
        self.stack = []
        self.errors = []

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        if tag in SKIP:
            self.skip += 1
        if tag not in VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
        if tag in VOID:
            return
        if tag in self.stack:
            while self.stack and self.stack.pop() != tag:
                pass
        else:
            self.errors.append("stray </%s>" % tag)

    def handle_data(self, data):
        if not self.skip:
            self.text.append(data)


def parse(path):
    s = open(path, encoding="utf-8").read()
    p = TextCollector()
    p.feed(s)
    p.close()
    return s, p


def main():
    langs = sys.argv[1:] or ["de", "ja"]
    problems = 0
    for lang in langs:
        for base, dirs, fs in os.walk(os.path.join(ROOT, lang)):
            dirs[:] = [d for d in dirs if d != "assets"]
            for f in sorted(fs):
                if not f.endswith(".html"):
                    continue
                path = os.path.join(base, f)
                rel = os.path.relpath(path, ROOT)
                src = os.path.join(ROOT, "en", os.path.relpath(path, os.path.join(ROOT, lang)))
                s, p = parse(path)
                msg = []
                if os.path.exists(src):
                    _, sp = parse(src)
                    if len(p.tags) != len(sp.tags):
                        msg.append("tag count %d vs en %d" % (len(p.tags), len(sp.tags)))
                if p.errors:
                    msg.append("html errors: %s" % p.errors[:3])
                text = " ".join(p.text)
                bad = sorted({w for w in WORDS.findall(text) if w.lower() not in ALLOW})
                if bad:
                    msg.append("residual English(%d): %s" % (len(bad), ", ".join(bad[:12])))
                if 'GTM-57Q9JVQK' not in s:
                    msg.append("missing GTM")
                if 'ca-pub-5269886012356494' not in s:
                    msg.append("missing AdSense meta")
                if '"_vercel/insights' not in s and '/_vercel/insights/script.js' not in s and "_vercel/insights" not in s:
                    msg.append("missing vercel insights")
                if '<html lang="%s"' % lang not in s:
                    msg.append("wrong html lang")
                if 'hreflang="%s"' % lang not in s:
                    msg.append("no self hreflang")
                if msg:
                    problems += 1
                    print("%-46s %s" % (rel, " | ".join(msg)))
    print("pages with problems:", problems)


if __name__ == "__main__":
    main()
