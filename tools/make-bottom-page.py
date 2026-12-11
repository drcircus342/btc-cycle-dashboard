#!/usr/bin/env python3
"""Create bottom.html from the previous index.html (git HEAD) — 2026-12-11 restructure.

The old index held the bottom-similarity dashboard. It moves to /bottom.html while
index.html becomes the cycle dashboard, so every section, id and script of the old
page is carried over unchanged apart from the head metadata and navigation.
"""
import re
import subprocess

OLD = subprocess.run(["git", "show", "HEAD:index.html"], capture_output=True, text=True, check=True).stdout
s = OLD

NAV = """    <nav class="site-nav" id="siteNav" aria-label="주요 메뉴">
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

s = re.sub(r'<nav class="site-nav" id="siteNav".*?</nav>', NAV, s, flags=re.S)

# ---- head ----
s = s.replace(
    "<title>비트코인 저점 지표 대시보드 | MDD·공포탐욕·200주선 자동 갱신 | 비트사이클</title>",
    "<title>비트코인 바닥(저점) 예측 대시보드 | 저점 유사도·MDD·피보나치 | 비트사이클</title>")
s = s.replace(
    'content="비트코인 저점 유사도 점수(통계 확률 아님), 현재가와 사상 최고가 대비 낙폭(MDD), 역대 약세장 비교, 피보나치 목표가를 한 화면에서 확인하세요. 지표 8종을 60초마다 다시 계산하고 환율과 기준 시각을 함께 표시하는 무료 도구."',
    'content="비트코인 저점 유사도 점수(통계 확률 아님), 현재가와 사상 최고가 대비 낙폭(MDD), 역대 약세장 비교, 과거 저점 겹쳐보기, 피보나치 목표가를 한 화면에서 확인하세요. 지표 8종을 60초마다 다시 계산하는 무료 도구."')
s = s.replace('href="https://www.bitcyclelab.com/">', 'href="https://www.bitcyclelab.com/bottom.html">')
s = s.replace('hreflang="ko" href="https://www.bitcyclelab.com/"', 'hreflang="ko" href="https://www.bitcyclelab.com/bottom.html"')
s = s.replace('hreflang="en" href="https://www.bitcyclelab.com/en/"', 'hreflang="en" href="https://www.bitcyclelab.com/en/bottom.html"')
s = s.replace('hreflang="x-default" href="https://www.bitcyclelab.com/"', 'hreflang="x-default" href="https://www.bitcyclelab.com/bottom.html"')
s = s.replace('property="og:url" content="https://www.bitcyclelab.com/"', 'property="og:url" content="https://www.bitcyclelab.com/bottom.html"')
s = s.replace('property="og:title" content="비트코인 저점 지표 대시보드 | MDD·공포탐욕·200주선 자동 갱신 | 비트사이클"',
              'property="og:title" content="비트코인 바닥(저점) 예측 대시보드 | 저점 유사도·MDD·피보나치 | 비트사이클"')
s = s.replace('name="twitter:title" content="비트코인 저점 지표 대시보드"',
              'name="twitter:title" content="비트코인 바닥(저점) 예측 대시보드"')

# SoftwareApplication / breadcrumb names
s = s.replace('"name": "비트코인 저점 지표 대시보드",\n      "url": "https://www.bitcyclelab.com/",',
              '"name": "비트코인 바닥(저점) 예측 대시보드",\n      "url": "https://www.bitcyclelab.com/bottom.html",')
s = s.replace('''        {
          "@type": "ListItem",
          "position": 1,
          "name": "비트사이클",
          "item": "https://www.bitcyclelab.com/"
        }''', '''        {
          "@type": "ListItem",
          "position": 1,
          "name": "비트사이클",
          "item": "https://www.bitcyclelab.com/"
        },
        {
          "@type": "ListItem",
          "position": 2,
          "name": "바닥 예측",
          "item": "https://www.bitcyclelab.com/bottom.html"
        }''')

# ---- hero ----
s = s.replace('<span class="eyebrow">Bitcoin Cycle Dashboard</span>', '<span class="eyebrow">Bitcoin Bottom Dashboard</span>')
s = s.replace('<h1>비트코인 <span class="hl">저점</span>을 숫자로 읽는 대시보드</h1>',
              '<h1>비트코인 <span class="hl">바닥</span>을 숫자로 읽는 대시보드</h1>')
s = s.replace('''      <div class="hero-jump">
        <a class="btn btn-sm btn-primary" href="#bottom-score">현재 지표 보기 →</a>
        <a class="btn btn-sm" href="#mdd">MDD 계산하기 →</a>
        <a class="btn btn-sm btn-ghost" href="/guides/">지표 해설 읽기 →</a>
        <a class="btn btn-sm btn-ghost" href="#bottom-breakdown">과거 저점과 비교 →</a>
      </div>''', '''      <div class="hero-jump">
        <a class="btn btn-sm btn-primary" href="#bottom-score">저점 유사도 점수 보기 →</a>
        <a class="btn btn-sm" href="#bottom-breakdown">과거 저점과 겹쳐 보기 →</a>
        <a class="btn btn-sm" href="#mdd">MDD 계산하기 →</a>
        <a class="btn btn-sm btn-ghost" href="/#rainbow">사이클 차트 6종 →</a>
      </div>''')

# ---- callout: next tools ----
s = s.replace('''        <p>
          바닥을 봤다면 다음 질문은 “언제 파나”입니다. <a href="/peak.html">고점 과열 지표</a>에서 같은 방식의 7개 지표를
          보고, <a href="/halving.html">반감기 사이클</a>에서 다음 반감기까지 남은 시간을 확인하세요.''', '''        <p>
          바닥을 봤다면 다음 질문은 “언제 파나”입니다. <a href="/peak.html">꼭지 예측</a>에서 같은 방식의 7개 지표를
          보고, <a href="/halving.html">반감기 사이클</a>에서 다음 반감기까지 남은 시간을 확인하세요.
          200주선·MVRV Z·레인보우 같은 사이클 차트 6종은 <a href="/">대시보드</a>에 모아 두었습니다.''')

# ---- footer ----
s = s.replace('''        <ul>
          <li><a href="/peak.html">고점 예측 대시보드</a></li>''', '''        <ul>
          <li><a href="/">사이클 대시보드</a></li>
          <li><a href="/bottom.html">바닥 예측 대시보드</a></li>
          <li><a href="/peak.html">꼭지 예측 대시보드</a></li>''')
s = s.replace('''          <li><a href="/#bottom-score">저점 유사도 점수판</a></li>
          <li><a href="/#mdd">MDD 계산기</a></li>
          <li><a href="/#fibonacci">피보나치 계산기</a></li>
          <li><a href="/#bottom-breakdown">과거 저점과 겹쳐 보기</a></li>
          <li><a href="/#cycles">역대 약세장 비교</a></li>
          <li><a href="/halving.html">반감기 · 사이클</a></li>
          <li><a href="/altcoins.html">알트코인 TOP 30</a></li>''', '''          <li><a href="/bottom.html#bottom-score">저점 유사도 점수판</a></li>
          <li><a href="/bottom.html#mdd">MDD 계산기</a></li>
          <li><a href="/bottom.html#fibonacci">피보나치 계산기</a></li>
          <li><a href="/bottom.html#bottom-breakdown">과거 저점과 겹쳐 보기</a></li>
          <li><a href="/bottom.html#cycles">역대 약세장 비교</a></li>
          <li><a href="/halving.html">반감기 · 사이클</a></li>
          <li><a href="/altcoins.html">알트코인 TOP 30</a></li>''')

# 가이드 카드의 저점 링크는 그대로 두고, 과거 저점 비교 섹션 번호만 정리
s = s.replace('<!-- ==================== 과거 저점과 겹쳐 보기 ==================== -->\n', '')

with open("bottom.html", "w", encoding="utf-8") as fh:
    fh.write(s)
print("bottom.html written", len(s), "bytes")
