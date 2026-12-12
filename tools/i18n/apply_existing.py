#!/usr/bin/env python3
"""Apply the 4-way language switcher and the matching hreflang block to every existing page
(KO and EN trees included), based on which language versions actually exist.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402


def pages():
    out = []
    for lang in ("ko", "en"):
        root = B.ROOT if lang == "ko" else os.path.join(B.ROOT, lang)
        for base, dirs, fs in os.walk(root):
            dirs[:] = [d for d in dirs if d not in ("assets", "tools", "qa", ".git", ".github", "en", "de", "ja", "es")]
            for f in sorted(fs):
                if f.endswith(".html"):
                    out.append(os.path.relpath(os.path.join(base, f), B.ROOT).replace(os.sep, "/"))
    return out


def hreflang_block(lang, log):
    lines = []
    for code in B.LANGS:
        if B.exists(code, log) or code == lang:
            lines.append('<link rel="alternate" hreflang="%s" href="%s">' % (code, B.url_for(code, log)))
    lines.append('<link rel="alternate" hreflang="x-default" href="%s">' % B.url_for("ko", log))
    return "\n".join(lines)


def main():
    changed = 0
    for rel in pages():
        path = os.path.join(B.ROOT, rel)
        text = open(path, encoding="utf-8").read()
        if rel == "404.html":
            continue
        lang = B.lang_of(rel)
        log = B.log_of(rel)
        orig = text
        block = hreflang_block(lang, log)
        if re.search(r'<link rel="alternate" hreflang="[^"]*"[^>]*>', text):
            text = re.sub(r'(?:[ \t]*<link rel="alternate" hreflang="[^"]*"[^>]*>\s*\n)+', block + "\n", text, count=1)
        else:
            text = text.replace('<link rel="canonical"', block + '\n<link rel="canonical"', 1)
        text = re.sub(r'<div class="lang-switch"[^>]*>.*?</div>', B.switch_html(lang, log), text, count=1, flags=re.S)
        if text != orig:
            open(path, "w", encoding="utf-8").write(text)
            changed += 1
    print("pages updated:", changed)


if __name__ == "__main__":
    main()
