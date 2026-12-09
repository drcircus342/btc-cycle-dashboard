#!/usr/bin/env python3
"""한국어 가이드의 FAQPage 구조화데이터를 본문(.faq-item)과 글자 단위로 일치시킨다.

  python3 qa/sync_faq_schema.py

본문 질문·답변을 고친 뒤 실행하면 JSON-LD만 다시 만들어 넣는다. 구조화데이터의
질문/답변이 화면 텍스트와 다르면 구글 검색 정책상 위반이므로 이 스크립트로 맞춘다.
"""
import html as htmllib
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "guides")
SLUGS = ["bitcoin-mdd-bear-market", "200-week-moving-average", "fear-greed-index",
         "halving-cycle-timing", "profit-taking-playbook"]


def clean(text):
    text = htmllib.unescape(re.sub(r"<[^>]+>", " ", text))
    return re.sub(r"\s+", " ", text).strip()


def items_from(body):
    out = []
    for m in re.finditer(r'<div class="faq-item">\s*<h3>(.*?)</h3>(.*?)</div>', body, re.S):
        q, a = clean(m.group(1)), clean(m.group(2))
        if q and a:
            out.append({"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}})
    return out


def main():
    for slug in SLUGS:
        path = os.path.join(KO, slug + ".html")
        src = open(path, encoding="utf-8").read()
        body = re.search(r'<div class="article-body">(.*?)<div class="related">', src, re.S).group(1)
        items = items_from(body)
        block = json.dumps({"@context": "https://schema.org", "@type": "FAQPage",
                            "inLanguage": "ko-KR", "mainEntity": items},
                           ensure_ascii=False, indent=2)
        new = '<script type="application/ld+json">\n%s\n</script>' % block
        pat = re.compile(r'<script type="application/ld\+json">\s*\{\s*"@context": "https://schema\.org",\s*"@type": "FAQPage".*?</script>', re.S)
        if not pat.search(src):
            raise SystemExit("FAQPage block not found in " + slug)
        src = pat.sub(lambda m: new, src, count=1)
        open(path, "w", encoding="utf-8").write(src)
        print(f"{slug}: {len(items)} QA items synced")


if __name__ == "__main__":
    main()
