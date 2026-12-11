#!/usr/bin/env python3
"""Compare the HTML tag sequence of every /de/ and /ja/ page with its /en/ source.

  python3 tools/i18n/parity.py [lang ...]

Prints only pages whose tag sequence differs, plus the first divergence so the
offending segment can be found quickly.
"""
import os
import sys
from html.parser import HTMLParser

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.t = []

    def handle_starttag(self, tag, attrs):
        self.t.append(("+", tag))

    def handle_endtag(self, tag):
        self.t.append(("-", tag))


def tags(path):
    p = P()
    p.feed(open(path, encoding="utf-8").read())
    return p.t


def main():
    langs = sys.argv[1:] or ["de", "ja"]
    bad = 0
    total = 0
    for lang in langs:
        root = os.path.join(ROOT, lang)
        for base, dirs, fs in os.walk(root):
            dirs[:] = [d for d in dirs if d != "assets"]
            for f in sorted(fs):
                if not f.endswith(".html"):
                    continue
                path = os.path.join(base, f)
                rel = os.path.relpath(path, os.path.join(ROOT, lang))
                src = os.path.join(ROOT, "en", rel)
                if not os.path.exists(src):
                    continue
                total += 1
                a, b = tags(src), tags(path)
                if a == b:
                    continue
                if sorted(a) == sorted(b):
                    print("%-46s order differs only (same tags)" % ("%s/%s" % (lang, rel)))
                    continue
                bad += 1
                n = min(len(a), len(b))
                where = "length %d vs %d" % (len(b), len(a))
                for i in range(n):
                    if a[i] != b[i]:
                        where = "first diff at %d: en %s / %s %s" % (i, a[i - 4:i + 4], lang, b[i - 4:i + 4])
                        break
                print("%-46s %s" % ("%s/%s" % (lang, rel), where))
    print("pages checked %d · mismatched %d" % (total, bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
