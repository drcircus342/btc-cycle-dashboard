#!/usr/bin/env python3
"""시장 펄스 5개국어 확장: 한국어 pulse.html hreflang·언어전환 보강, 언어별 <nav> Pulse 링크,
sitemap.xml 신규 5개 URL 추가.  여러 번 실행해도 중복되지 않는다.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://www.bitcyclelab.com"
LANGS = ["en", "de", "ja", "es", "zh"]
HREFLANG = {"ko": "ko", "en": "en", "de": "de", "ja": "ja", "es": "es", "zh": "zh-CN"}
LANG_LABEL = {"ko": ("한국어", "KO"), "en": ("English", "EN"), "de": ("Deutsch", "DE"),
              "ja": ("日本語", "JA"), "es": ("Español", "ES"), "zh": ("中文", "ZH")}
NAV_LABEL = {"en": "Pulse", "de": "Puls", "ja": "パルス", "es": "Pulso", "zh": "市场脉搏"}


def read(p):
    with open(p, encoding="utf-8") as fh:
        return fh.read()


def write(p, s):
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(s)


def lang_switch(active):
    out = []
    for code in ("ko", "en", "de", "ja", "es", "zh"):
        href = BASE + ("/pulse.html" if code == "ko" else f"/{code}/pulse.html")
        name, short = LANG_LABEL[code]
        cur = ' aria-current="true" class="is-active"' if code == active else ""
        out.append(f'<a href="{href}" hreflang="{HREFLANG[code]}" lang="{HREFLANG[code]}" aria-label="{name}"{cur}>{short}</a>')
    return '<div class="lang-switch" aria-label="Language">' + "".join(out) + "</div>"


def patch_ko_pulse():
    p = os.path.join(ROOT, "pulse.html")
    s = read(p)
    # 1) hreflang 6개국어 + x-default
    lines = [f'<link rel="alternate" hreflang="ko" href="{BASE}/pulse.html">']
    for code in LANGS:
        lines.append(f'<link rel="alternate" hreflang="{HREFLANG[code]}" href="{BASE}/{code}/pulse.html">')
    lines.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}/pulse.html">')
    want = "\n".join(lines)
    m = re.search(r'<link rel="alternate" hreflang="ko" href="https://www\.bitcyclelab\.com/pulse\.html">\n<link rel="alternate" hreflang="x-default" href="https://www\.bitcyclelab\.com/pulse\.html">', s)
    if m:
        s = s[:m.start()] + want + s[m.end():]
        print("pulse.html: hreflang 보강")
    elif want in s:
        print("pulse.html: hreflang 이미 최신")
    else:
        raise SystemExit("pulse.html: hreflang 블록을 찾지 못함")
    # 2) 언어 전환 버튼 6개
    new_sw = lang_switch("ko")
    s2, n = re.subn(r'<div class="lang-switch" aria-label="Language">.*?</div>', new_sw, s, count=1, flags=re.S)
    if n != 1:
        raise SystemExit("pulse.html: lang-switch 를 찾지 못함")
    write(p, s2)
    print("pulse.html: 언어 전환 6개국어 연결")


def patch_nav_in_file(p, code):
    s = read(p)
    m = re.search(r'<nav class="site-nav"[^>]*>(.*?)</nav>', s, re.S)
    if not m:
        return "no-nav"
    block = m.group(1)
    if "pulse.html" in block:
        return "skip"
    a = re.search(r'\n([ \t]*)<a href="([^"]*?)"[^>]*>[^<]*</a>', block)
    if not a:
        return "no-anchor"
    href = a.group(2)
    # 첫 메뉴(대시보드) 바로 뒤에 pulse.html 링크를 넣는다.
    prefix = href[: href.rindex("/") + 1] if "/" in href else "/"
    label = NAV_LABEL[code]
    new_link = a.group(0) + "\n" + a.group(1) + f'<a href="{prefix}pulse.html">{label}</a>'
    new_block = block.replace(a.group(0), new_link, 1)
    s = s[: m.start(1)] + new_block + s[m.end(1):]
    write(p, s)
    return "ok"


def patch_all_navs():
    counts = {}
    for code in LANGS:
        ok = skip = other = 0
        for dirpath, _dirs, files in os.walk(os.path.join(ROOT, code)):
            for fn in sorted(files):
                if not fn.endswith(".html"):
                    continue
                p = os.path.join(dirpath, fn)
                r = patch_nav_in_file(p, code)
                if r == "ok":
                    ok += 1
                elif r == "skip":
                    skip += 1
                else:
                    other += 1
                    print("  !", os.path.relpath(p, ROOT), r)
        counts[code] = (ok, skip, other)
        print(f"nav {code}: patched={ok} already={skip} other={other}")
    return counts


def patch_sitemap():
    p = os.path.join(ROOT, "sitemap.xml")
    s = read(p)
    # 1) 한국어 pulse 항목의 hreflang alternate 를 6개국어로 확장
    ko_old = (f'    <xhtml:link rel="alternate" hreflang="ko" href="{BASE}/pulse.html"/>\n'
              f'    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/pulse.html"/>')
    ko_new = (f'    <xhtml:link rel="alternate" hreflang="ko" href="{BASE}/pulse.html"/>\n' +
              "".join(f'    <xhtml:link rel="alternate" hreflang="{HREFLANG[c]}" href="{BASE}/{c}/pulse.html"/>\n' for c in LANGS) +
              f'    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/pulse.html"/>')
    s = s.replace(ko_old, ko_new, 1)

    added = []
    for code in LANGS:
        loc = f"{BASE}/{code}/pulse.html"
        if f"<loc>{loc}</loc>" in s:
            continue
        block = [f"  <url>", f"    <loc>{loc}</loc>", "    <lastmod>2026-12-25</lastmod>",
                 "    <changefreq>daily</changefreq>", "    <priority>0.9</priority>"]
        for c in ("ko",) + tuple(LANGS):
            href = BASE + ("/pulse.html" if c == "ko" else f"/{c}/pulse.html")
            block.append(f'    <xhtml:link rel="alternate" hreflang="{HREFLANG[c]}" href="{href}"/>')
        block.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/pulse.html"/>')
        block.append("  </url>")
        s = s.replace("</urlset>", "\n".join(block) + "\n</urlset>", 1)
        added.append(loc)
    # 한국어 pulse 항목 lastmod 도 오늘로
    s = re.sub(r'(<loc>https://www\.bitcyclelab\.com/pulse\.html</loc>\s*\n\s*<lastmod>)[^<]+(</lastmod>)',
               r'\g<1>2026-12-25\g<2>', s, count=1)
    write(p, s)
    print("sitemap.xml: added", added, "| total loc:", s.count("<loc>"))


if __name__ == "__main__":
    patch_ko_pulse()
    patch_all_navs()
    patch_sitemap()
