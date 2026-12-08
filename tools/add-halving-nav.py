#!/usr/bin/env python3
"""halving.html 내비게이션·푸터 링크를 사이트 전체에 연결한다 (한 번만 실행)."""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

KO_NAV = '<a href="{p}halving.html">반감기</a>'
EN_NAV = '<a href="{p}halving.html">Halving</a>'


def patch_nav(path, rel):
    with open(path, encoding="utf-8") as fh:
        s = fh.read()
    if "halving.html" in s.split("</header>")[0]:
        return "skip"
    m = re.search(r'<nav class="site-nav"[^>]*>(.*?)</nav>', s, re.S)
    if not m:
        return "no-nav"
    block = m.group(1)
    anchor = re.search(r'<a href="([^"]*?)index\.html">(?:대시보드|Dashboard)</a>', block)
    if not anchor:
        return "no-anchor"
    prefix = os.path.dirname(anchor.group(1))
    prefix = (prefix + "/") if prefix else ""
    lang_en = "Dashboard" in anchor.group(0)
    new_link = (EN_NAV if lang_en else KO_NAV).format(p=prefix)
    # 들여쓰기는 기존 링크 줄을 따른다
    line = re.search(r'\n([ \t]*)' + re.escape(anchor.group(0)), block)
    indent = line.group(1) if line else "      "
    ins = anchor.group(0) + "\n" + indent + new_link
    new_block = block.replace(anchor.group(0), ins, 1)
    s = s[:m.start(1)] + new_block + s[m.end(1):]
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(s)
    return "ok"


def patch_footer(path):
    with open(path, encoding="utf-8") as fh:
        s = fh.read()
    m = re.search(r'<h4>(도구|Tools)</h4>\s*<ul>(.*?)</ul>', s, re.S)
    if not m:
        return "no-footer"
    body = m.group(2)
    if "halving.html" in body:
        return "skip"
    ko = m.group(1) == "도구"
    first = re.search(r'\n([ \t]*)<li><a href="([^"]*?)(?:index|peak|cashflow|strategies)\.html', body)
    if not first:
        return "no-item"
    prefix = os.path.dirname(first.group(2))
    prefix = (prefix + "/") if prefix else ""
    indent = first.group(1)
    label = "반감기 · 사이클" if ko else "Halving &amp; cycle"
    item = f'\n{indent}<li><a href="{prefix}halving.html">{label}</a></li>'
    new_body = body + item
    s = s[:m.start(2)] + new_body + s[m.end(2):]
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(s)
    return "ok"


def main():
    targets = []
    for name in ["index.html", "peak.html", "cashflow.html", "strategies.html",
                 "about.html", "contact.html", "privacy.html", "404.html", "halving.html"]:
        targets.append(os.path.join(ROOT, name))
    gdir = os.path.join(ROOT, "guides")
    for name in sorted(os.listdir(gdir)):
        if name.endswith(".html"):
            targets.append(os.path.join(gdir, name))
    edir = os.path.join(ROOT, "en")
    for name in sorted(os.listdir(edir)):
        if name.endswith(".html"):
            targets.append(os.path.join(edir, name))

    for path in targets:
        nav = patch_nav(path, os.path.relpath(path, ROOT))
        foot = patch_footer(path)
        print(f"{os.path.relpath(path, ROOT):45s} nav={nav:9s} footer={foot}")


if __name__ == "__main__":
    main()
