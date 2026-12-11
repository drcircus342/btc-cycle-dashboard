#!/usr/bin/env python3
"""비트코인 입문(why-bitcoin.html) 내비게이션·푸터 링크를 사이트 전체(한국어·영문)에 연결한다.

· 내비게이션: `현금흐름`과 `가이드` 사이에 넣는다(영문: `Cashflow`와 `Guides` 사이).
  루트·en·guides·en/guides의 모든 HTML 페이지에 같은 자리를 유지한다.
· 푸터: 도구 목록(<li><a ...>현금흐름 계산기</a></li>)이 있는 페이지에는 같은 목록 끝에 덧붙인다.
한 번만 실행해도 되고, 다시 실행해도 중복되지 않는다(이미 있으면 skip).
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

KO_NAV = '<a href="{p}why-bitcoin.html">비트코인 입문</a>'
EN_NAV = '<a href="{p}why-bitcoin.html">Why Bitcoin</a>'

KO_FOOT_AFTER = [("현금흐름 계산기", "비트코인 입문")]
EN_FOOT_AFTER = [("Cashflow calculator", "Why Bitcoin")]


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def write(path, s):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(s)


def target_files():
    out = []
    for name in sorted(os.listdir(ROOT)):
        if name.endswith(".html"):
            out.append(os.path.join(ROOT, name))
    for sub in ("guides", "en", os.path.join("en", "guides")):
        d = os.path.join(ROOT, sub)
        if not os.path.isdir(d):
            continue
        for name in sorted(os.listdir(d)):
            if name.endswith(".html"):
                out.append(os.path.join(d, name))
    return out


def patch_nav(path):
    s = read(path)
    m = re.search(r'<nav class="site-nav"[^>]*>(.*?)</nav>', s, re.S)
    if not m:
        return "no-nav"
    block = m.group(1)
    if "why-bitcoin.html" in block:
        return "skip"
    anchor = re.search(r'\n([ \t]*)<a href="([^"]*?)cashflow\.html"[^>]*>(현금흐름 계산기|현금흐름|Cashflow)</a>', block)
    if not anchor:
        return "no-anchor"
    prefix = os.path.dirname(anchor.group(2))
    prefix = (prefix + "/") if prefix and not prefix.endswith("/") else prefix
    label = EN_NAV if anchor.group(3) == "Cashflow" else KO_NAV
    new_link = anchor.group(0) + "\n" + anchor.group(1) + label.format(p=prefix)
    new_block = block.replace(anchor.group(0), new_link, 1)
    s = s[:m.start(1)] + new_block + s[m.end(1):]
    write(path, s)
    return "ok"


def patch_footer(path):
    s = read(path)
    foot_start = s.rfind('<footer class="site-footer">')
    if foot_start < 0:
        return "no-footer"
    foot = s[foot_start:]
    if "why-bitcoin.html" in foot:
        return "skip"
    pairs = EN_FOOT_AFTER if 'href="/en/' in foot else KO_FOOT_AFTER
    for before, label in pairs:
        pat = re.compile(r'\n([ \t]*)<li><a href="([^"]*?)cashflow\.html">' + re.escape(before) + r'</a></li>')
        m = pat.search(foot)
        if not m:
            continue
        prefix = os.path.dirname(m.group(2))
        prefix = (prefix + "/") if prefix and not prefix.endswith("/") else prefix
        item = "\n" + m.group(1) + '<li><a href="' + prefix + 'why-bitcoin.html">' + label + "</a></li>"
        foot_new = foot.replace(m.group(0), m.group(0) + item, 1)
        s = s[:foot_start] + foot_new
        write(path, s)
        return "ok"

    # 도구 목록이 없는 짧은 푸터는 하단 링크 줄에 덧붙인다.
    m2 = re.search(r'<a href="([^"]*?)altcoins\.html">(알트코인|Altcoins)</a>', foot)
    if m2:
        prefix = os.path.dirname(m2.group(1))
        prefix = (prefix + "/") if prefix and not prefix.endswith("/") else prefix
        label = "Why Bitcoin" if m2.group(2) == "Altcoins" else "비트코인 입문"
        add = ' · <a href="' + prefix + 'why-bitcoin.html">' + label + "</a>"
        foot_new = foot.replace(m2.group(0), m2.group(0) + add, 1)
        s = s[:foot_start] + foot_new
        write(path, s)
        return "ok-min"

    # 현금흐름 항목이 없는 푸터는 도구 목록 끝에 덧붙인다.
    m = re.search(r'<h4>(도구|Tools)</h4>\s*<ul>(.*?)</ul>', foot, re.S)
    if not m:
        return "no-item"
    en = m.group(1) == "Tools"
    label = "Why Bitcoin" if en else "비트코인 입문"
    prefix = "/en/" if en else "/"
    last_li = re.search(r'\n([ \t]*)<li><a href="([^"]*?)(?:altcoins|halving|cashflow)\.html"[^>]*>[^<]*</a></li>', m.group(2))
    indent = last_li.group(1) if last_li else "          "
    item = "\n" + indent + '<li><a href="' + prefix + 'why-bitcoin.html">' + label + "</a></li>"
    body_new = m.group(2) + item
    foot_new = foot[:m.start(2)] + body_new + foot[m.end(2):]
    s = s[:foot_start] + foot_new
    write(path, s)
    return "ok-end"


def main():
    for path in target_files():
        nav = patch_nav(path)
        foot = patch_footer(path)
        print(f"{os.path.relpath(path, ROOT):46s} nav={nav:10s} footer={foot}")


if __name__ == "__main__":
    main()
