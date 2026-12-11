#!/usr/bin/env python3
"""Extract translatable leaf-block segments + head attributes from en/ pages.

Output: tools/i18n/segments/<page>.json
  { "page": "en/index.html", "attrs": {...},
    "segments": [{"id": 1, "tag": "p", "en": "<innerHTML>"}, ...] }
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from segs import segments, strip_lang_switch  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(os.path.dirname(__file__), "segments")

META_KEYS = ("description", "keywords", "author", "og:title", "og:description",
             "og:site_name", "twitter:title", "twitter:description")


def page_key(rel):
    k = rel[:-5] if rel.endswith(".html") else rel
    return k.replace("/", "__")


def attrs_of(text):
    attrs = {}
    m = re.search(r"<title>(.*?)</title>", text, re.S)
    if m:
        attrs["title"] = m.group(1)
    for key in META_KEYS:
        for pat in (r'<meta\s+name="%s"\s+content="([^"]*)"', r'<meta\s+property="%s"\s+content="([^"]*)"'):
            mm = re.search(pat % re.escape(key), text)
            if mm:
                attrs["meta:" + key] = mm.group(1)
                break
    return attrs


def attr_strings(text):
    """alt / aria-label / placeholder values worth translating (deduped)."""
    vals = []
    for pat in (r'alt="([^"]{2,})"', r'aria-label="([^"]{2,})"', r'placeholder="([^"]{2,})"'):
        for m in re.finditer(pat, text):
            v = m.group(1)
            if re.search(r"[A-Za-z]{3,}", v):
                vals.append(v)
    seen, out = set(), []
    for v in vals:
        if v not in seen:
            seen.add(v)
            out.append(v)
    return out


def extract(rel):
    path = os.path.join(ROOT, rel)
    raw = open(path, encoding="utf-8").read()
    text = strip_lang_switch(raw)
    segs = segments(text)
    return {
        "page": rel,
        "attrs": attrs_of(text),
        "alts": attr_strings(text),
        "segments": [{"id": i, "tag": s["tag"], "en": s["inner"]} for i, s in enumerate(segs, 1)],
    }


def pages():
    files = []
    for base, dirs, fs in os.walk(os.path.join(ROOT, "en")):
        dirs[:] = [d for d in dirs if d != "assets"]
        for f in sorted(fs):
            if f.endswith(".html"):
                files.append(os.path.relpath(os.path.join(base, f), ROOT).replace(os.sep, "/"))
    return sorted(files)


def main():
    os.makedirs(OUT, exist_ok=True)
    total_seg = total_chars = 0
    for rel in pages():
        d = extract(rel)
        total_seg += len(d["segments"])
        total_chars += sum(len(s["en"]) for s in d["segments"])
        json.dump(d, open(os.path.join(OUT, page_key(rel) + ".json"), "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
        print("%-56s %4d segments %7d chars" % (rel, len(d["segments"]),
                                               sum(len(s["en"]) for s in d["segments"])))
    print("TOTAL", total_seg, "segments", total_chars, "chars")


if __name__ == "__main__":
    main()
