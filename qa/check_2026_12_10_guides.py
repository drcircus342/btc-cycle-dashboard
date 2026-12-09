#!/usr/bin/env python3
"""2026-12-10 보강분 검증: 46편 날짜·고지, 핵심 5편(한/영) 본문·FAQ·구조화데이터, sitemap, CLS.

  python3 qa/check_2026_12_10_guides.py static   # 파일만 읽는 검사 (서버·브라우저 불필요)
  python3 qa/check_2026_12_10_guides.py cls      # 외부 API 지연 상황에서의 CLS 실측
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "guides")
EN = os.path.join(ROOT, "en", "guides")

TARGETS = ["bitcoin-mdd-bear-market", "200-week-moving-average", "fear-greed-index",
           "halving-cycle-timing", "profit-taking-playbook"]
KO_NOTE = "이 글은 정보 제공·교육 목적이며 특정 자산의 매수·매도 권유가 아닙니다."
EN_NOTE = "Educational reference only — not financial or investment advice."
problems = []


def fail(where, what):
    problems.append(f"{where}: {what}")


import html as htmllib

_PUNCT = {"\u2212": "-", "\u2013": "-", "\u2014": "-", "\u2018": "'", "\u2019": "'",
          "\u201c": '"', "\u201d": '"', "\u00a0": " "}


def norm(text):
    text = htmllib.unescape(text)
    for a, b in _PUNCT.items():
        text = text.replace(a, b)
    return re.sub(r"\s+", " ", text).strip()


def text_of(html):
    return norm(re.sub(r"<[^>]+>", " ", html))


def body_of(html):
    m = re.search(r'<div class="article-body">(.*?)<div class="related">', html, re.S)
    return m.group(1) if m else ""


def article_ld(html):
    for m in re.finditer(r'<script type="application/ld\+json">\s*(.*?)</script>', html, re.S):
        try:
            data = json.loads(m.group(1))
        except Exception as exc:
            fail("json-ld", str(exc))
            continue
        nodes = data.get("@graph", [data])
        for n in nodes:
            if n.get("@type") in ("Article", "FAQPage"):
                yield n


def check_dates_and_notes():
    files = [(f, os.path.join(KO, f)) for f in sorted(os.listdir(KO)) if f.endswith(".html") and f != "index.html"]
    files += [(f, os.path.join(EN, f)) for f in sorted(os.listdir(EN)) if f.endswith(".html") and f != "index.html"]
    if len(files) != 46:
        fail("guides", f"expected 46 articles, found {len(files)}")
    for name, path in files:
        html = open(path, encoding="utf-8").read()
        is_ko = path.startswith(KO)
        note, label = (KO_NOTE, "최종 업데이트: ") if is_ko else (EN_NOTE, "Last updated: ")
        hits = re.findall(r"(%s)([0-9]{4}-[0-9]{2}-[0-9]{2})" % re.escape(label), html)
        if len(hits) < 2:
            fail(name, f"visible date lines: {len(hits)}")
        if html.count(note) < 2:
            fail(name, f"one-line disclaimer count: {html.count(note)}")
        slug = name[:-5]
        for _, date in hits:
            if not re.fullmatch(r"2026-\d{2}-\d{2}", date):
                fail(name, f"bad date {date}")
        if slug in TARGETS:
            for _, date in hits:
                if date != "2026-12-10":
                    fail(name, f"updated date {date} != 2026-12-10")
            arts = [n for n in article_ld(html) if n.get("@type") == "Article"]
            if not arts or arts[0].get("dateModified") != "2026-12-10":
                fail(name, f"dateModified {arts[0].get('dateModified') if arts else None}")


def check_faq_and_length():
    for slug in TARGETS:
        for folder, lang in ((KO, "ko"), (EN, "en")):
            path = os.path.join(folder, slug + ".html")
            html = open(path, encoding="utf-8").read()
            body = body_of(html)
            words = len(text_of(body).split()) if lang == "en" else len(re.sub(r"<[^>]+>", " ", body).split())
            if lang == "ko" and words < 1500:
                fail(f"{lang}/{slug}", f"body tokens {words} < 1500")
            if lang == "en" and words < 1500:
                fail(f"{lang}/{slug}", f"body words {words} < 1500")
            if words > 2600:
                fail(f"{lang}/{slug}", f"body words {words} > 2600")
            faqs = [n for n in article_ld(html) if n.get("@type") == "FAQPage"]
            if not faqs:
                fail(f"{lang}/{slug}", "no FAQPage schema")
                continue
            items = faqs[0].get("mainEntity", [])
            if not 3 <= len(items) <= 4:
                fail(f"{lang}/{slug}", f"FAQ count {len(items)}")
            visible = text_of(body)
            for q in items:
                name = q.get("name", "")
                answer = q.get("acceptedAnswer", {}).get("text", "")
                if norm(name) not in visible:
                    fail(f"{lang}/{slug}", f"FAQ question not in body: {name[:40]}")
                if norm(answer)[:40] not in visible:
                    fail(f"{lang}/{slug}", f"FAQ answer not in body: {answer[:40]}")
            if slug == "fear-greed-index" and lang == "en":
                print(f"  faq items {lang}/{slug}: {len(items)}")
            print(f"  {lang}/{slug}: body {words} words, FAQ {len(items)}")
        # 내부링크·도구 링크가 붙어 있는지
        for folder, lang, pref in ((KO, "ko", "/guides/"), (EN, "en", "/en/guides/")):
            html = open(os.path.join(folder, slug + ".html"), encoding="utf-8").read()
            rel = re.search(r'<div class="related-list">(.*?)</div>', html, re.S)
            links = re.findall(r'href="([^"]+)"', rel.group(1)) if rel else []
            if len([l for l in links if l not in ("#",)]) < 4:
                fail(f"{lang}/{slug}", f"related links {len(links)} < 4")
            tools = {"ko": ["/#mdd", "/peak.html", "/halving.html", "/strategies.html",
                            "/#bottom-score", "/#checklist-section", "/#cycles", "/cashflow.html"],
                     "en": ["/en/#mdd", "/en/peak.html", "/en/halving.html", "/en/strategies.html",
                            "/en/#bottom-score", "/en/#checklist-section", "/en/#cycles"]}[lang]
            if not any(t in links for t in tools):
                fail(f"{lang}/{slug}", "no calculator link in related box")


def check_sitemap_and_ads():
    sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    for slug in TARGETS:
        for pref in ("guides", "en/guides"):
            pat = r"<loc>https://www\.bitcyclelab\.com/%s/%s\.html</loc>\s*<lastmod>([0-9-]{10})</lastmod>" % (pref, slug)
            m = re.search(pat, sm)
            if not m or m.group(1) != "2026-12-10":
                fail("sitemap", f"{pref}/{slug} lastmod {m.group(1) if m else None}")
    css = open(os.path.join(ROOT, "assets", "css", "style.css"), encoding="utf-8").read()
    if not re.search(r"\.ad-slot\s*\{\s*display:\s*none", css):
        fail("css", "ad-slot hidden rule missing")
    for path in ("index.html", "peak.html", "halving.html", "altcoins.html", "en/index.html"):
        html = open(os.path.join(ROOT, path), encoding="utf-8").read()
        if "adsbygoogle.js" in html:
            fail(path, "adsbygoogle.js present before approval")
    for rule in ("min-height: 1.3em", "tabular-nums", ".article-updated", ".faq-item"):
        if rule not in css:
            fail("css", f"missing {rule}")


def cls_check():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    _LIBDIRS = ["/workspace/.cache/chromedeps/sysroot/usr/lib/x86_64-linux-gnu",
                "/workspace/.cache/chromedeps/sysroot/lib/x86_64-linux-gnu",
                "/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu",
                "/workspace/.qa-libs/ext/lib/x86_64-linux-gnu"]
    extra = ":".join(d for d in _LIBDIRS if os.path.isdir(d))
    if extra:
        os.environ["LD_LIBRARY_PATH"] = extra + (":" + os.environ["LD_LIBRARY_PATH"] if os.environ.get("LD_LIBRARY_PATH") else "")
    import asyncio
    from playwright.async_api import async_playwright
    from serve import serve, PORT
    from cls_probe import INIT, probe, BASE

    async def run():
        serve()
        async with async_playwright() as pw:
            browser = await pw.chromium.launch(args=["--no-sandbox"])
            for path in ("/", "/peak.html", "/halving.html", "/altcoins.html",
                         "/en/", "/en/peak.html", "/en/halving.html", "/en/altcoins.html"):
                for width in (1440, 390):
                    r = await probe(browser, path, width)
                    print(f"  {path:20s} @{width:<5d} CLS={r['value']:.4f}")
                    if r["value"] > 0.1:
                        fail(f"cls {path}@{width}", f"{r['value']:.4f}")
            await browser.close()

    asyncio.run(run())


def main(mode):
    if mode == "cls":
        cls_check()
    else:
        check_dates_and_notes()
        check_faq_and_length()
        check_sitemap_and_ads()
    print(f"\n{mode}: TOTAL PROBLEMS: {len(problems)}")
    for p in problems:
        print(" -", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "static"))
