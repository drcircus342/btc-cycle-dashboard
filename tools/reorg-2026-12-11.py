#!/usr/bin/env python3
"""2026-12-11 메뉴·페이지 재편 일괄 적용.

1) 한·영 전 페이지 네비게이션 순서를 확정 순서로 교체
   대시보드 → 바닥 예측 → 꼭지 예측 → 반감기 → 전략 비교 → 알트코인 → 현금흐름 → 가이드 (→ 소개 → 문의)
2) 한국어 페이지의 "고점 예측" 표기를 "꼭지 예측"으로 변경
3) 저점 도구 앵커(/#bottom-score 등)를 /bottom.html#... 로 이동 (영문은 /en/bottom.html)
4) 언어 전환 링크가 대응 페이지를 가리키도록 수정
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

KO_NAV = """    <nav class="site-nav" id="siteNav" aria-label="주요 메뉴">
      <a href="/">대시보드</a>
      <a href="/bottom.html">바닥 예측</a>
      <a href="/peak.html">꼭지 예측</a>
      <a href="/halving.html">반감기</a>
      <a href="/strategies.html">전략 비교</a>
      <a href="/altcoins.html">알트코인</a>
      <a href="/cashflow.html">현금흐름</a>
      <a href="/guides/">가이드</a>
      <a href="/about.html">소개</a>
      <a href="/contact.html">문의</a>
    </nav>"""

EN_NAV = """    <nav class="site-nav" id="siteNav" aria-label="Main menu">
      <a href="/en/">Dashboard</a>
      <a href="/en/bottom.html">Bottom</a>
      <a href="/en/peak.html">Peak</a>
      <a href="/en/halving.html">Halving</a>
      <a href="/en/strategies.html">Strategies</a>
      <a href="/en/altcoins.html">Altcoins</a>
      <a href="/en/cashflow.html">Cashflow</a>
      <a href="/en/guides/">Guides</a>
      <a href="/en/about.html">About</a>
      <a href="/contact.html">Contact</a>
    </nav>"""

ANCHORS = ["bottom-score", "bottom-breakdown", "mdd", "fibonacci", "cycles", "formula"]

# 대응 영문 페이지 (언어 전환 링크)
PAIRS = {
    "": "en/",
    "index.html": "en/",
    "bottom.html": "en/bottom.html",
    "peak.html": "en/peak.html",
    "halving.html": "en/halving.html",
    "strategies.html": "en/strategies.html",
    "altcoins.html": "en/altcoins.html",
    "cashflow.html": "en/cashflow.html",
    "about.html": "en/about.html",
    "privacy.html": "en/privacy.html",
    "guides/index.html": "en/guides/",
}
REV = {v: k for k, v in PAIRS.items()}
REV["en/"] = ""


def files():
    out = []
    for base, dirs, names in os.walk(ROOT):
        if "/qa" in base or "/.git" in base or "/tools" in base or "/node_modules" in base:
            continue
        for n in names:
            if n.endswith(".html"):
                out.append(os.path.join(base, n))
    return sorted(out)


def main():
    changed = []
    for path in files():
        rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
        src = open(path, encoding="utf-8").read()
        out = src
        en = rel.startswith("en/")

        # 1) 네비게이션
        out = re.sub(r'<nav class="site-nav" id="siteNav".*?</nav>', EN_NAV if en else KO_NAV, out, flags=re.S)

        # 2) 고점 예측 → 꼭지 예측 (한국어 페이지만)
        if not en:
            out = out.replace("고점 예측", "꼭지 예측")

        # 3) 저점 도구 앵커 이동
        prefix = "/en" if en else ""
        for a in ANCHORS:
            out = out.replace('href="%s/#%s"' % (prefix, a), 'href="%s/bottom.html#%s"' % (prefix, a))
        # 영문 index의 상대 앵커
        if en and rel in ("en/index.html",):
            for a in ANCHORS:
                out = out.replace('href="#%s"' % a, 'href="/en/bottom.html#%s"' % a)

        # 4) 언어 전환 링크
        if rel.startswith("en/") and rel not in ("en/index.html",):
            ko = REV.get(rel)
            if ko is not None:
                ko_href = "/" if ko in ("", "index.html") else "/" + ko
                out = re.sub(r'(<a href=")[^"]*(" hreflang="ko")', r"\1" + ko_href + r"\2", out, count=1)
        elif not rel.startswith("en/"):
            enp = PAIRS.get(rel)
            if enp:
                en_href = "/" + enp
                out = re.sub(r'(<a href=")[^"]*(" hreflang="en")', r"\1" + en_href + r"\2", out, count=1)

        if out != src:
            open(path, "w", encoding="utf-8").write(out)
            changed.append(rel)
    print(len(changed), "files changed")
    for c in changed:
        print(" ", c)


if __name__ == "__main__":
    main()
