#!/usr/bin/env python3
"""전 HTML 페이지에 PWA 메타·manifest·mobile-nav.js·viewport-fit=cover 를 한 번에 반영 (idempotent).

대상: qa/·tools/·.git/ 을 뺀 모든 *.html (한국어 + en/de/ja/es/zh + guides)
반영 내용
  · viewport → width=device-width, initial-scale=1, viewport-fit=cover
  · theme-color(있으면 그대로) 아래에 iOS/Android 웹앱 메타 + <link rel="manifest" href="/manifest.json">
  · </body> 앞에 <script src="/assets/js/mobile-nav.js?v=20261229a" defer></script>
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {"qa", "tools", ".git", "node_modules"}

META_BLOCK = (
    '<meta name="apple-mobile-web-app-capable" content="yes">\n'
    '<meta name="mobile-web-app-capable" content="yes">\n'
    '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n'
    '<meta name="apple-mobile-web-app-title" content="BitCycle">\n'
    '<meta name="format-detection" content="telephone=no">\n'
    '<link rel="manifest" href="/manifest.json">\n'
)
SCRIPT_TAG = "<script>(function(){function g(){var s=document.createElement(\"script\");s.src=\"/assets/js/mobile-nav.js?v=20270101a\";s.async=true;document.body.appendChild(s)}function i(){if(window.requestIdleCallback)window.requestIdleCallback(g,{timeout:1200});else setTimeout(g,200)}if(document.readyState===\"complete\")i();else window.addEventListener(\"load\",i,{once:true})})();</script>"


def iter_html():
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in sorted(filenames):
            if fn.endswith(".html"):
                yield os.path.join(dirpath, fn)


def patch(path):
    with open(path, encoding="utf-8") as fh:
        s = fh.read()
    orig = s
    changed = []

    # 1) viewport-fit=cover
    old_vp = '<meta name="viewport" content="width=device-width, initial-scale=1">'
    new_vp = '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
    if old_vp in s:
        s = s.replace(old_vp, new_vp)
        changed.append("viewport")

    # 2) iOS/Android PWA 메타 + manifest
    if 'rel="manifest"' not in s:
        anchor = '<link rel="apple-touch-icon" sizes="180x180" href="/assets/img/apple-touch-icon.png">'
        idx = s.find(anchor)
        if idx >= 0:
            end = idx + len(anchor)
            s = s[:end] + "\n" + META_BLOCK.rstrip("\n") + s[end:]
            changed.append("meta")
        else:
            # apple-touch-icon 이 없는 예외 페이지: theme-color 다음에 넣는다
            m = re.search(r'<meta name="theme-color"[^>]*>', s)
            if m:
                s = s[:m.end()] + "\n" + META_BLOCK.rstrip("\n") + s[m.end():]
                changed.append("meta(theme)")

    # 3) mobile-nav.js
    if "assets/js/mobile-nav.js" not in s:
        m = re.search(r"</body>", s, flags=re.I)
        if m:
            s = s[:m.start()] + SCRIPT_TAG + "\n" + s[m.start():]
            changed.append("script")

    if s != orig:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(s)
    return changed


def main():
    total = 0
    touched = 0
    for p in iter_html():
        total += 1
        ch = patch(p)
        if ch:
            touched += 1
    print(f"pages={total} changed={touched}")


if __name__ == "__main__":
    main()
