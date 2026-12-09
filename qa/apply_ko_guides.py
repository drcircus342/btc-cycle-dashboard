#!/usr/bin/env python3
"""한국어 가이드 23편에 화면 날짜·1줄 고지를 넣고, 핵심 5편 본문을 교체한다.

  python3 qa/apply_ko_guides.py

- 23편 전부: byline 아래 &quot;최종 업데이트: YYYY-MM-DD&quot; + 1줄 고지, 본문 끝에도 날짜·고지 1줄
- 5편(bitcoin-mdd-bear-market·200-week-moving-average·fear-greed-index·
  halving-cycle-timing·profit-taking-playbook): qa/build/ko-<slug>.html 조각으로
  본문·목차·관련 글을 갈아 끼우고 FAQPage JSON-LD를 넣고 dateModified를 2026-12-10으로 올린다.

스크립트는 여러 번 돌려도 결과가 같다(멱등).
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDES = os.path.join(ROOT, "guides")
BUILD = os.path.join(ROOT, "qa", "build")

TARGETS = {
    "bitcoin-mdd-bear-market.html": "ko-bitcoin-mdd-bear-market.html",
    "200-week-moving-average.html": "ko-200-week-moving-average.html",
    "fear-greed-index.html": "ko-fear-greed-index.html",
    "halving-cycle-timing.html": "ko-halving-cycle-timing.html",
    "profit-taking-playbook.html": "ko-profit-taking-playbook.html",
}
UPDATED = "2026-12-10"
NOTE = "이 글은 정보 제공·교육 목적이며 특정 자산의 매수·매도 권유가 아닙니다."


def split_fragment(path):
    raw = open(path, encoding="utf-8").read()

    def grab(tag):
        m = re.search(r"<!--%s-->(.*?)<!--/%s-->" % (tag, tag), raw, re.S)
        if not m:
            sys.exit("missing %s in %s" % (tag, path))
        return m.group(1)

    return {k: grab(k) for k in ("BODY", "TOC", "RELATED", "FAQ")}


def add_header_note(html, date):
    """byline 아래에 최종 업데이트 + 1줄 고지를 넣는다."""
    if 'class="article-updated"' in html:
        return html
    m = re.search(r'(<div class="article-meta">.*?</div>\n)', html, re.S)
    if not m:
        return html
    block = (
        m.group(1)
        + '          <p class="article-updated">최종 업데이트: %s</p>\n' % date
        + '          <p class="article-note-line">%s</p>\n' % NOTE
    )
    return html[:m.start(1)] + block + html[m.end(1):]


def add_footer_note(html, date):
    """본문 끝(면책 박스 위)에 날짜·고지를 한 줄 더 넣는다."""
    if 'class="article-foot-meta"' in html:
        return html
    anchor = '          <div class="disclaimer-box">'
    line = (
        '          <p class="article-foot-meta"><span class="upd">최종 업데이트: %s</span>'
        "<span>%s</span></p>\n\n" % (date, NOTE)
    )
    if anchor in html:
        return html.replace(anchor, line + anchor, 1)
    return html.replace("        </div>\n\n        <div class=\"related\">",
                        line + "        </div>\n\n        <div class=\"related\">", 1)


def replace_block(html, start, end, new):
    i = html.find(start)
    j = html.find(end, i)
    if i < 0 or j < 0:
        sys.exit("block not found: %r" % start[:60])
    return html[: i + len(start)] + new + html[j:]


def apply_target(html, slug):
    frag = split_fragment(os.path.join(BUILD, TARGETS[slug]))
    body = frag["BODY"].rstrip() + "\n"
    html = replace_block(html, '<div class="article-body">\n', '\n        </div>\n\n        <div class="related">', body)
    html = replace_block(html, '<div class="related-list">\n', '\n          </div>', frag["RELATED"].rstrip())
    html = replace_block(html, '<h4>목차</h4>\n          <ul>\n', '\n          </ul>', frag["TOC"].rstrip())
    # dateModified / datePublished 는 그대로 두고 dateModified 만 올린다.
    html = re.sub(r'("dateModified": ")[0-9-]{10}(")', r"\g<1>%s\g<2>" % UPDATED, html, count=1)
    # FAQPage 구조화데이터: 마지막 ld+json 블록 뒤에 붙인다.
    if '"FAQPage"' not in html:
        faq = '\n<script type="application/ld+json">\n%s\n</script>' % frag["FAQ"].strip()
        k = html.find("</head>")
        html = html[:k] + faq + "\n" + html[k:]
    return html


def main():
    changed = 0
    for name in sorted(os.listdir(GUIDES)):
        if not name.endswith(".html") or name == "index.html":
            continue
        path = os.path.join(GUIDES, name)
        html = open(path, encoding="utf-8").read()
        before = html
        m = re.search(r'<time datetime="([0-9-]{10})"', html)
        date = m.group(1) if m else None
        if name in TARGETS:
            html = apply_target(html, name)
            date = UPDATED
        if date:
            html = add_header_note(html, date)
            html = add_footer_note(html, date)
        if html != before:
            open(path, "w", encoding="utf-8").write(html)
            changed += 1
            print("updated", name)
    print("files changed:", changed)


if __name__ == "__main__":
    main()
