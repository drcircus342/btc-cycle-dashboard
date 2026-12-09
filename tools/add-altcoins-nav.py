#!/usr/bin/env python3
"""altcoins.html 내비게이션·푸터 링크를 사이트 전체(한국어·영문)에 연결한다 (한 번만 실행)."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

KO_NAV = '<a href="{p}altcoins.html">알트코인</a>'
EN_NAV = '<a href="{p}altcoins.html">Altcoins</a>'


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def write(path, s):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(s)


def patch_nav(path):
    s = read(path)
    head = s.split("</header>")[0]
    if "altcoins.html" in head:
        return "skip"
    m = re.search(r'<nav class="site-nav"[^>]*>(.*?)</nav>', s, re.S)
    if not m:
        return "no-nav"
    block = m.group(1)
    anchor = re.search(r'<a href="([^"]*?)halving\.html"[^>]*>[^<]*</a>', block)
    if not anchor:
        anchor = re.search(r'<a href="([^"]*?)index\.html"[^>]*>[^<]*</a>', block)
    if not anchor:
        return "no-anchor"
    prefix = os.path.dirname(anchor.group(1))
    prefix = (prefix + "/") if prefix and not prefix.endswith("/") else prefix
    lang_en = "Dashboard" in block
    new_link = (EN_NAV if lang_en else KO_NAV).format(p=prefix)
    line = re.search(r"\n([ \t]*)" + re.escape(anchor.group(0)), block)
    indent = line.group(1) if line else "      "
    ins = anchor.group(0) + "\n" + indent + new_link
    new_block = block.replace(anchor.group(0), ins, 1)
    s = s[:m.start(1)] + new_block + s[m.end(1):]
    write(path, s)
    return "ok"


def patch_footer(path):
    s = read(path)
    m = re.search(r"<h4>(도구|Tools)</h4>\s*<ul>(.*?)</ul>", s, re.S)
    if not m:
        return "no-footer"
    body = m.group(2)
    if "altcoins.html" in body:
        return "skip"
    ko = m.group(1) == "도구"
    ref = re.search(r'\n([ \t]*)<li><a href="([^"]*?)halving\.html">[^<]*</a></li>', body)
    if not ref:
        ref = re.search(r'\n([ \t]*)<li><a href="([^"]*?)(?:index|peak|cashflow|strategies)\.html', body)
    if not ref:
        return "no-item"
    prefix = os.path.dirname(ref.group(2))
    prefix = (prefix + "/") if prefix and not prefix.endswith("/") else prefix
    indent = ref.group(1)
    label = "알트코인 TOP 30" if ko else "Altcoin top 30"
    item = f'\n{indent}<li><a href="{prefix}altcoins.html">{label}</a></li>'
    if "halving.html" in body:
        new_body = body.replace(ref.group(0), ref.group(0) + item, 1)
    else:
        new_body = body + item
    s = s[:m.start(2)] + new_body + s[m.end(2):]
    write(path, s)
    return "ok"


def patch_footer_min(path):
    """도구 목록이 없는 짧은 푸터(소개·가이드 등)에는 하단 링크 줄에 추가한다."""
    s = read(path)
    foot = s.split('<footer class="site-footer">')[-1]
    if "altcoins.html" in foot:
        return "skip"
    m = re.search(r'<a href="([^"]*?)(?:strategies|cashflow|peak)\.html">(?:전략 비교|전략|Strategies|Peak|Cashflow)</a>', foot)
    if not m:
        return "no-min"
    prefix = os.path.dirname(m.group(1))
    prefix = (prefix + "/") if prefix and not prefix.endswith("/") else prefix
    label = "Altcoins" if "Strategies" in m.group(0) else "알트코인"
    add = f' · <a href="{prefix}altcoins.html">{label}</a>'
    s = s.replace(m.group(0), m.group(0) + add, 1)
    write(path, s)
    return "ok"


def main():
    targets = []
    for name in ["index.html", "peak.html", "cashflow.html", "strategies.html", "halving.html",
                 "altcoins.html", "about.html", "contact.html", "privacy.html", "404.html"]:
        targets.append(os.path.join(ROOT, name))
    for sub in ("guides", "en"):
        d = os.path.join(ROOT, sub)
        for name in sorted(os.listdir(d)):
            if name.endswith(".html"):
                targets.append(os.path.join(d, name))

    for path in targets:
        nav = patch_nav(path)
        foot = patch_footer(path)
        if foot == "no-footer":
            foot = patch_footer_min(path)
        elif foot == "skip" and "altcoins.html" not in read(path).split('<footer class="site-footer">')[-1]:
            patch_footer_min(path)
        print(f"{os.path.relpath(path, ROOT):48s} nav={nav:9s} footer={foot}")


if __name__ == "__main__":
    main()
