#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sync the language switcher and the hreflang alternates across all language trees
(KO / EN / DE / JA / ES / ZH) so every existing page links to every translation that exists.

  python3 tools/i18n/sync_lang_switch.py [--check]

Also repairs canonical URLs that were cut short by the old url_for() "index.html" suffix
bug (guides/fear-greed-index.html).
"""
import argparse
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
BASE = "https://www.bitcyclelab.com"
LANGS = ["ko", "en", "de", "ja", "es", "zh"]
HREFLANG = {"zh": "zh-CN"}
NAMES = {"ko": "한국어", "en": "English", "de": "Deutsch", "ja": "日本語", "es": "Español", "zh": "中文"}
SHORT = {"ko": "KO", "en": "EN", "de": "DE", "ja": "JA", "es": "ES", "zh": "ZH"}
SWITCH_LABEL = {"ko": "Language", "en": "Language", "de": "Sprache", "ja": "言語", "es": "Idioma", "zh": "语言"}
SKIP_DIRS = {"assets", "tools", "qa", "en", "de", "ja", "es", "zh", ".git", ".github", "node_modules"}


def rel_for(lang, log):
    if log == "":
        return "index.html" if lang == "ko" else lang + "/index.html"
    return ("" if lang == "ko" else lang + "/") + log


def url_for(lang, log):
    p = rel_for(lang, log)
    if p == "index.html" or p.endswith("/index.html"):
        p = p[: -len("index.html")]
    return BASE + "/" + p


def exists(lang, log):
    return os.path.exists(os.path.join(ROOT, rel_for(lang, log)))


def switch_html(lang, log):
    parts = []
    for code in LANGS:
        if code != lang and not exists(code, log):
            continue
        href = url_for(code, log)
        cls = ' class="is-active"' if code == lang else ""
        cur = ' aria-current="true"' if code == lang else ""
        hl = HREFLANG.get(code, code)
        parts.append('<a href="%s" hreflang="%s" lang="%s" aria-label="%s"%s%s>%s</a>'
                     % (href, hl, hl, NAMES[code], cur, cls, SHORT[code]))
    return '<div class="lang-switch" aria-label="%s">%s</div>' % (SWITCH_LABEL[lang], "".join(parts))


def hreflang_block(lang, log):
    lines = []
    for code in LANGS:
        if exists(code, log) or code == lang:
            lines.append('<link rel="alternate" hreflang="%s" href="%s">' % (HREFLANG.get(code, code), url_for(code, log)))
    if exists("ko", log) or lang == "ko":
        lines.append('<link rel="alternate" hreflang="x-default" href="%s">' % url_for("ko", log))
    return "\n".join(lines)


SKIP_BASE = {"assets", "tools", "qa", ".git", ".github", "node_modules", "__pycache__"}


def all_html():
    out = []
    for base, dirs, fs in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_BASE]
        for f in sorted(fs):
            if f.endswith(".html"):
                out.append(os.path.relpath(os.path.join(base, f), ROOT).replace(os.sep, "/"))
    return sorted(out)


def lang_log(rel):
    head = rel.split("/", 1)[0]
    if head in LANGS[1:]:
        log = rel.split("/", 1)[1]
        return head, ("" if log == "index.html" else log)
    return "ko", ("" if rel == "index.html" else rel)


SW = re.compile(r'<div class="lang-switch"[^>]*>.*?</div>', re.S)
HL = re.compile(r'(?:[ \t]*<link rel="alternate" hreflang="[^"]*"[^>]*>\s*\n)+')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    changed = 0
    for rel in all_html():
        lang, log = lang_log(rel)
        path = os.path.join(ROOT, rel)
        s = open(path, encoding="utf-8").read()
        if not SW.search(s):
            continue
        orig = s
        s = SW.sub(lambda m: switch_html(lang, log), s, count=1)
        blk = hreflang_block(lang, log)
        if HL.search(s):
            s = HL.sub(lambda m: blk + "\n", s, count=1)
        # repair canonical cut short by the old index.html strip bug
        m = re.search(r'(<link rel="canonical" href=")([^"]*)(")', s)
        if m and m.group(2).endswith("-"):
            s = s[:m.start(2)] + url_for(lang, log) + s[m.end(2):]
        if s != orig:
            changed += 1
            if not args.check:
                open(path, "w", encoding="utf-8").write(s)
            print("updated", rel)
    print("files changed:", changed)


if __name__ == "__main__":
    main()
