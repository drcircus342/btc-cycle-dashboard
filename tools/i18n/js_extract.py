#!/usr/bin/env python3
"""Extract translatable string literals from the English scripts.

  python3 tools/i18n/js_extract.py common.js          # list candidates
  python3 tools/i18n/js_extract.py --all              # counts per file
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
JSDIR = os.path.join(ROOT, "en", "assets", "js")

LIT = re.compile(r'"((?:[^"\\\n]|\\.)*)"|\'((?:[^\'\\\n]|\\.)*)\'')

SKIP_PATTERNS = [
    r'^[a-z0-9_\-\.#:;%,\s{}()\[\]<>/]*$',        # ids, classes, css, paths in lowercase
    r'^(https?:|mailto:|/|\.\./|#)',              # urls and anchors
    r'^[A-Z0-9_\-]{2,}$',                          # CONSTANT_NAMES
    r'^[0-9.,%+\-\s]+$',                           # numbers
    r'^[a-z]+[A-Z][a-zA-Z]*$',                     # camelCase keys
]


TAG = re.compile(r"<[^>]*>")


def words(v):
    return re.findall(r"[A-Za-z]{3,}", v)


def text_of(v):
    """Visible text inside a literal (tags and attributes removed)."""
    return " ".join(TAG.sub(" ", v).split())


def candidates(path):
    s = open(path, encoding="utf-8").read()
    out = []
    for m in LIT.finditer(s):
        v = m.group(1) if m.group(1) is not None else m.group(2)
        if len(v) < 3:
            continue
        t = text_of(v)
        if not words(t) or len(words(t)) < 1:
            continue
        if "<" in v and len(words(t)) < 2:
            continue
        if any(re.match(p, t) for p in SKIP_PATTERNS):
            continue
        line = s.count("\n", 0, m.start()) + 1
        out.append((line, v))
    return out


def main():
    args = sys.argv[1:]
    if args and args[0] == "--all":
        total = 0
        for f in sorted(os.listdir(JSDIR)):
            if not f.endswith(".js"):
                continue
            c = candidates(os.path.join(JSDIR, f))
            chars = sum(len(v) for _, v in c)
            total += chars
            print("%-24s %4d  %6d chars" % (f, len(c), chars))
        print("total chars", total)
        return
    name = args[0]
    seen = set()
    for line, v in candidates(os.path.join(JSDIR, name)):
        if v in seen:
            continue
        seen.add(v)
        print("%4d | %s" % (line, v))


if __name__ == "__main__":
    main()
