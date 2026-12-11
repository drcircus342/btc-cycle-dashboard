#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build two new practical guides (KO + EN): 2027 FOMC/CPI calendar and the ISA/pension year-end checklist."""
import io, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NAV_KO = '''      <a href="/">대시보드</a>
      <a href="/bottom.html">바닥 예측</a>
      <a href="/peak.html">꼭지 예측</a>
      <a href="/halving.html">반감기</a>
      <a href="/strategies.html">전략 비교</a>
      <a href="/altcoins.html">알트코인</a>
      <a href="/cashflow.html">현금흐름</a>
      <a href="/guides/">가이드</a>
      <a href="/about.html">소개</a>
      <a href="/contact.html">문의</a>'''

NAV_EN = '''      <a href="/en/">Dashboard</a>
      <a href="/en/bottom.html">Bottom</a>
      <a href="/en/peak.html">Peak</a>
      <a href="/en/halving.html">Halving</a>
      <a href="/en/strategies.html">Strategies</a>
      <a href="/en/altcoins.html">Altcoins</a>
      <a href="/en/cashflow.html">Cashflow</a>
      <a href="/en/guides/">Guides</a>
      <a href="/en/about.html">About</a>
      <a href="/contact.html">Contact</a>'''


def page(lang, slug, data):
    ko = lang == 'ko'
    prefix = '' if ko else '/en'
    href_ko = f'https://www.bitcyclelab.com/guides/{slug}.html'
    href_en = f'https://www.bitcyclelab.com/en/guides/{slug}.html'
    canonical = href_ko if ko else href_en
    nav = NAV_KO if ko else NAV_EN
    doc_lang = 'ko' if ko else 'en'
    title, desc = data['title'], data['desc']
    jsonld = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": data['h1'],
        "description": desc,
        "inLanguage": "ko-KR" if ko else "en-US",
        "datePublished": "2026-12-11",
        "dateModified": "2026-12-11",
        "author": {"@type": "Person", "name": "김치용" if ko else "Kim Chiyong",
                   "url": f"https://www.bitcyclelab.com{'' if ko else '/en'}/about.html",
                   "jobTitle": "비트사이클 운영자" if ko else "BT Cycle operator"},
        "publisher": {"@type": "Organization", "name": "비트사이클" if ko else "BT Cycle"},
        "mainEntityOfPage": canonical,
    }
    crumbs = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "@id": canonical + "#breadcrumb",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "비트사이클" if ko else "BT Cycle",
             "item": "https://www.bitcyclelab.com" + ('' if ko else '/en/')},
            {"@type": "ListItem", "position": 2, "name": "가이드" if ko else "Guides",
             "item": f"https://www.bitcyclelab.com{'' if ko else '/en'}/guides/"},
            {"@type": "ListItem", "position": 3, "name": data['h1'], "item": canonical},
        ],
    }
    alt_ko = f'<link rel="alternate" hreflang="ko" href="{href_ko}">'
    alt_en = f'<link rel="alternate" hreflang="en" href="{href_en}">'
    alt_x = f'<link rel="alternate" hreflang="x-default" href="{href_ko}">'
    toc = "\n".join(f'            <li><a href="#{i}">{n}</a></li>' for i, n in data['toc'])
    related = "\n".join(
        f'            <a class="related-item" href="{u}"><span>{k}</span><strong>{t}</strong></a>'
        for u, k, t in data['related'])
    other_lang = href_en if ko else href_ko
    lang_label = 'EN' if ko else 'KR'

    return f'''<!DOCTYPE html>
<html lang="{doc_lang}">
<head>
<meta charset="utf-8">
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-57Q9JVQK"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-adsense-account" content="ca-pub-5269886012356494">
<meta name="google-site-verification" content="JKORv9r5mbYk0DsGjeopg1cc8YV_ilF0mCA6feWlz6Q" />
<meta name="naver-site-verification" content="15ef0366ad24c88346e36aec59587d436caeef8c" />
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="author" content="{'김치용 | 비트사이클 운영자' if ko else 'Kim Chiyong | BT Cycle'}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{canonical}">
{alt_ko}
{alt_en}
{alt_x}
<meta property="og:type" content="article">
<meta property="og:site_name" content="{'비트사이클' if ko else 'BT Cycle'}">
<meta property="og:title" content="{data['h1']}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="https://www.bitcyclelab.com/assets/img/og-cover.png">
<meta property="og:locale" content="{'ko_KR' if ko else 'en_US'}">
<meta name="theme-color" content="#080b12">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/css/style.css">
<script type="application/ld+json">
{json.dumps(jsonld, ensure_ascii=False, indent=2)}
</script>
<script type="application/ld+json">
{json.dumps(crumbs, ensure_ascii=False, indent=2)}
</script>
<!-- Vercel Web Analytics -->
<script>window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};</script>
<script defer src="/_vercel/insights/script.js"></script>
</head>
<body>
<a class="skip-link" href="#main">{'본문 바로가기' if ko else 'Skip to content'}</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{prefix}/"><span class="brand-mark" aria-hidden="true">₿</span>{'비트사이클' if ko else 'BT Cycle'} <span class="brand-sub">BTCYCLE</span></a>
    <button class="nav-toggle" aria-label="{'메뉴 열기' if ko else 'Open menu'}" aria-expanded="false" aria-controls="siteNav">☰</button>
        <nav class="site-nav" id="siteNav" aria-label="{'주요 메뉴' if ko else 'Main menu'}">
{nav}
    </nav>
    <div class="lang-switch" aria-label="Language">
      <a href="{other_lang}" hreflang="{'en' if ko else 'ko'}" lang="{'en' if ko else 'ko'}" aria-label="{'English version' if ko else '한국어 버전'}">{lang_label}</a>
    </div>
  </div>
</header>

<main id="main">
  <div class="wrap">
    <div class="article-layout">
      <article>
        <header class="article-header">
          <span class="badge badge-btc">{data['badge']}</span>
          <h1>{data['h1']}</h1>
          <div class="article-meta">
            <span><a class="article-author" href="{prefix}/about.html">{'김치용 | 비트사이클 운영자' if ko else 'Kim Chiyong | BT Cycle'}</a></span><span>·</span>
            <time datetime="2026-12-11">{'2026년 12월 11일' if ko else '11 December 2026'}</time><span>·</span>
            <span>{'읽는 시간 약 8분' if ko else 'About 8 minutes'}</span>
          </div>
          <p class="article-updated">{'최종 업데이트: 2026-12-11' if ko else 'Last updated: 2026-12-11'}</p>
          <p class="article-note-line">{'이 글은 정보 제공·교육 목적이며 특정 자산의 매수·매도 권유가 아닙니다.' if ko else 'For information only — not a solicitation to buy or sell any asset.'}</p>
        </header>

        <div class="article-body">
{data['body']}

          <h2 id="sources">{'1차 출처' if ko else 'Primary sources'}</h2>
          <ul class="small">
{data['sources']}
          </ul>
          <p class="small muted">{data['asof']}</p>

          <p class="article-foot-meta"><span class="upd">{'최종 업데이트: 2026-12-11' if ko else 'Last updated: 2026-12-11'}</span><span>{'이 글은 정보 제공·교육 목적이며 특정 자산의 매수·매도 권유가 아닙니다.' if ko else 'For information only — not a solicitation to buy or sell any asset.'}</span></p>

          <div class="disclaimer-box">
            {data['disclaimer']}
          </div>
        </div>

        <div class="related">
          <h2>{'함께 읽으면 좋은 글' if ko else 'Read next'}</h2>
          <div class="related-list">
{related}
          </div>
        </div>
      </article>

      <aside>
        <nav class="toc" aria-label="{'목차' if ko else 'Contents'}">
          <h4>{'목차' if ko else 'Contents'}</h4>
          <ul>
{toc}
          </ul>
        </nav>
        <div class="cta-box">
          <strong>{data['cta_title']}</strong>
          <p class="small muted mt-1 mb-0">{data['cta_text']}</p>
          <p class="mt-1 mb-0"><a href="{data['cta_href']}">{data['cta_label']} →</a></p>
        </div>
        <div class="ad-slot" aria-hidden="true"></div>
      </aside>
    </div>
  </div>
</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> {'비트사이클 · 정보 제공 목적, 투자 권유 아님' if ko else 'BT Cycle · information only, not investment advice'}</span>
      <span><a href="{prefix}/about.html">{'소개' if ko else 'About'}</a> · <a href="{prefix}/privacy.html">{'개인정보처리방침' if ko else 'Privacy'}</a> · <a href="{prefix}/terms.html">{'이용약관' if ko else 'Terms'}</a> · <a href="/contact.html">{'문의' if ko else 'Contact'}</a> · <a href="{prefix}/strategies.html">{'전략 비교' if ko else 'Strategies'}</a> · <a href="{prefix}/altcoins.html">{'알트코인' if ko else 'Altcoins'}</a></span>
    </div>
  </div>
</footer>
<script src="../assets/js/common.js" defer></script>
<script src="../assets/js/analytics.js" defer></script>
</body>
</html>
'''


# ------------------------------------------------------------------ guide A: 2027 FOMC·CPI
A_KO_BODY = '''          <p>
            2027년 연준(FOMC) 회의는 <strong>8회</strong>, 미국 소비자물가지수(CPI) 발표는 <strong>매달</strong> 있습니다.
            두 일정 모두 미국 동부 시간으로 공지되기 때문에, 한국에서 보면 새벽이나 밤 9~10시대가 됩니다.
            이 글은 2027년 일정을 한국 시간(KST)으로 바꿔 표로 정리하고, 발표 전후에 무엇을 확인하면 좋은지 짧게 적었습니다.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/peak.html">과열 점수 보기 →</a>
            <a class="btn btn-sm btn-ghost" href="/bottom.html#mdd">MDD 계산기 →</a>
          </div>

          <h2 id="rule">1. 한국 시간으로 바꾸는 규칙</h2>
          <p>
            미국 동부 시간(ET)은 서머타임에 따라 UTC 기준 -5시간(EST) 또는 -4시간(EDT)입니다. 한국은 UTC+9로 서머타임이 없습니다.
            그래서 한국 시간은 <strong>겨울(EST)에는 ET + 14시간</strong>, <strong>여름(EDT)에는 ET + 13시간</strong>입니다.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">미국 동부 시간을 한국 시간으로 바꾸는 기준</caption>
              <thead><tr><th scope="col">이벤트</th><th scope="col">미국 동부 시간</th><th scope="col">한국 시간(겨울, EST)</th><th scope="col">한국 시간(여름, EDT)</th></tr></thead>
              <tbody>
                <tr><td>FOMC 성명·기자회견</td><td>오후 2:00 · 2:30</td><td>다음 날 새벽 4:00 · 4:30</td><td>다음 날 새벽 3:00 · 3:30</td></tr>
                <tr><td>CPI 발표</td><td>오전 8:30</td><td>같은 날 밤 10:30</td><td>같은 날 밤 9:30</td></tr>
              </tbody>
            </table>
            <div class="table-note">2027년 미국 서머타임은 3월 14일 시작해 11월 7일에 끝납니다(현지 기준). 이 기간에만 EDT가 적용됩니다.</div>
          </div>

          <h2 id="now">2. 2026년 12월, 남은 일정</h2>
          <ul>
            <li><strong>12월 8~9일 FOMC</strong> — 결과(성명·점도표)는 한국 시간 <strong>12월 10일 새벽 4:00</strong>, 기자회견은 4:30에 있었습니다.</li>
            <li><strong>11월분 CPI</strong> — 미국 노동통계국 기준 <strong>12월 10일 오전 8:30 ET = 한국 시간 12월 10일 밤 10:30</strong>에 발표됐습니다.</li>
            <li>12월 남은 주요 매크로 일정은 없습니다. 다음 FOMC는 2027년 1월 26~27일입니다.</li>
          </ul>

          <h2 id="fomc">3. 2027년 FOMC 일정 (한국 시간)</h2>
          <p>
            연준이 2026년 11월 12일 수정 발표한 일정입니다. 성명은 이틀째 회의일 오후 2시(ET)에 나오고, 기자회견은 30분 뒤에 시작합니다.
            10월 회의는 금리 결정 없이 통화정책 전략을 논의하는 회의입니다.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">2027년 FOMC 회의와 한국 시간 기준 발표 시각</caption>
              <thead><tr><th scope="col">회의</th><th scope="col">결정일(ET)</th><th scope="col">한국 시간 성명</th><th scope="col">비고</th></tr></thead>
              <tbody>
                <tr><td>1월 26~27일</td><td>1월 27일</td><td>1월 28일 04:00</td><td>—</td></tr>
                <tr><td>3월 16~17일</td><td>3월 17일</td><td>3월 18일 03:00</td><td>경제전망(SEP) · 서머타임 시작 후</td></tr>
                <tr><td>4월 27~28일</td><td>4월 28일</td><td>4월 29일 03:00</td><td>—</td></tr>
                <tr><td>6월 8~9일</td><td>6월 9일</td><td>6월 10일 03:00</td><td>경제전망(SEP)</td></tr>
                <tr><td>7월 27~28일</td><td>7월 28일</td><td>7월 29일 03:00</td><td>—</td></tr>
                <tr><td>9월 14~15일</td><td>9월 15일</td><td>9월 16일 03:00</td><td>경제전망(SEP)</td></tr>
                <tr><td>10월 26~27일</td><td>—</td><td>—</td><td>통화정책 전략 회의(금리 결정 없음)</td></tr>
                <tr><td>11월 16~17일</td><td>11월 17일</td><td>11월 18일 04:00</td><td>경제전망(SEP) · 서머타임 종료 후</td></tr>
              </tbody>
            </table>
            <div class="table-note">회의 날짜는 직전 회의에서 확정되기 전까지 잠정치입니다. 연준은 필요하면 정례회의 외에 추가 회의를 열 수 있습니다.</div>
          </div>

          <h2 id="cpi">4. 2027년 CPI 발표일 (한국 시간)</h2>
          <p>
            노동통계국이 공표한 2027년 CPI 발표 일정입니다. 발표 시각은 오전 8:30(ET)으로 고정이고,
            한국 시간은 서머타임 기간에만 30분 빨라집니다.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">2027년 소비자물가지수 발표일과 한국 시간</caption>
              <thead><tr><th scope="col">대상 월</th><th scope="col">발표일(ET)</th><th scope="col">한국 시간</th></tr></thead>
              <tbody>
                <tr><td>2026년 12월</td><td>2027년 1월 13일</td><td>1월 13일 22:30</td></tr>
                <tr><td>2027년 1월</td><td>2월 11일</td><td>2월 11일 22:30</td></tr>
                <tr><td>2월</td><td>3월 10일</td><td>3월 10일 22:30</td></tr>
                <tr><td>3월</td><td>4월 13일</td><td>4월 13일 21:30</td></tr>
                <tr><td>4월</td><td>5월 12일</td><td>5월 12일 21:30</td></tr>
                <tr><td>5월</td><td>6월 10일</td><td>6월 10일 21:30</td></tr>
                <tr><td>6월</td><td>7월 14일</td><td>7월 14일 21:30</td></tr>
                <tr><td>7월</td><td>8월 11일</td><td>8월 11일 21:30</td></tr>
                <tr><td>8월</td><td>9월 14일</td><td>9월 14일 21:30</td></tr>
                <tr><td>9월</td><td>10월 14일</td><td>10월 14일 21:30</td></tr>
                <tr><td>10월</td><td>11월 10일</td><td>11월 10일 22:30</td></tr>
                <tr><td>11월</td><td>12월 10일</td><td>12월 10일 22:30</td></tr>
              </tbody>
            </table>
            <div class="table-note">일정은 노동통계국이 필요에 따라 조정할 수 있습니다. 발표 전에 원문 일정을 확인하세요.</div>
          </div>

          <h2 id="use">5. 발표일 전후에 확인할 것</h2>
          <ul>
            <li><strong>발표 직전 30분</strong> — 호가가 얇아지고 변동성이 커집니다. 시장가 주문보다 지정가를 쓰는 편이 안전합니다.</li>
            <li><strong>발표 직후 10분</strong> — 첫 반응은 되돌려지는 경우가 많습니다. 이 사이트의 <a href="/peak.html">과열 점수</a>와 <a href="/bottom.html#mdd">MDD</a>는 발표 뒤에도 같은 기준으로 다시 볼 수 있습니다.</li>
            <li><strong>다음 날</strong> — 금리 경로(점도표·선물 시장)와 달러(DXY)가 함께 움직였는지 확인합니다. <a href="/guides/dxy-bitcoin.html">달러 인덱스 해설</a>에서 경로를 정리했습니다.</li>
            <li><strong>기록</strong> — 발표 전 가격·발표 후 30분 가격·다음 날 종가를 적어 두면, 다음 이벤트에서 자기 규칙을 점검할 수 있습니다.</li>
          </ul>

          <h2 id="limits">6. 한계</h2>
          <ul>
            <li>일정과 시각은 공식 발표를 옮긴 것이고, 실제 시장 반응은 그때의 금리 기대와 유동성에 따라 달라집니다.</li>
            <li>서머타임 시작·종료 주간에는 한국 시간이 1시간 달라지므로 표의 시간을 그대로 믿기 전에 날짜를 확인하세요.</li>
            <li>이 캘린더는 매매 신호가 아닙니다. 발표 시각을 안다고 방향을 아는 것은 아닙니다.</li>
          </ul>

'''

A_KO = dict(
    title='2027년 FOMC·CPI 일정(한국 시간) 캘린더 | 비트사이클',
    desc='2027년 FOMC 8회 회의와 CPI 12회 발표일을 한국 시간(KST)으로 정리한 캘린더입니다. 성명·기자회견·물가 발표 시각과 서머타임 적용, 발표 전후 확인할 것을 함께 적었습니다.',
    h1='2027년 FOMC·CPI 일정 — 한국 시간 캘린더',
    badge='매크로 이벤트',
    body=A_KO_BODY,
    sources='''            <li><a href="https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm" target="_blank" rel="noopener">연준 FOMC 회의 일정(2027년, 2026.11.12 수정 발표)</a></li>
            <li><a href="https://www.federalreserve.gov/newsevents/pressreleases/monetary20261112a.htm" target="_blank" rel="noopener">연준 보도자료 — 2027년 FOMC 일정 수정(2026.11.12)</a></li>
            <li><a href="https://www.bls.gov/schedule/news_release/cpi.htm" target="_blank" rel="noopener">미국 노동통계국 CPI 발표 일정</a></li>''',
    asof='일정은 2026-12-11에 위 원문을 확인해 정리했습니다. 연준·노동통계국이 일정을 바꾸면 이 글도 함께 고칩니다.',
    disclaimer='''<strong>투자 유의</strong> — 이 글은 정보 제공 목적이며 특정 자산의 매수·매도 권유가 아닙니다.
            일정과 발표 시각은 공식 자료를 기준으로 정리했으나 변경될 수 있고, 서머타임 적용에 따라 한국 시간이 달라집니다.
            가상자산 투자는 원금 전액 손실이 가능하며, 모든 판단과 책임은 투자자 본인에게 있습니다.''',
    toc=[('rule', '1. 한국 시간 규칙'), ('now', '2. 2026년 12월'), ('fomc', '3. 2027 FOMC'),
         ('cpi', '4. 2027 CPI'), ('use', '5. 발표 전후 확인'), ('limits', '6. 한계'), ('sources', '7. 출처')],
    related=[('/guides/fomc-cpi-bitcoin.html', 'GUIDE 11', 'FOMC·CPI 발표 시각과 비트코인 변동성 대응'),
             ('/guides/dxy-bitcoin.html', 'GUIDE 10', '달러 인덱스(DXY)와 비트코인 상관관계'),
             ('/guides/fear-greed-index.html', 'GUIDE 08', '비트코인 공포·탐욕 지수 해석과 한계')],
    cta_title='발표 전 점검', cta_text='지금 과열도와 낙폭을 먼저 확인하세요.', cta_href='/peak.html', cta_label='과열 점수 보기',
)

A_EN_BODY = '''          <p>
            The Federal Reserve meets <strong>eight times</strong> in 2027 and US CPI is published <strong>every month</strong>.
            Both are announced in US Eastern Time, which lands in the early morning or around 9–10 pm in Korea.
            This page converts the 2027 schedule to Korea Standard Time (KST) and adds a short checklist for the hours around each release.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/peak.html">Open the overheat score →</a>
            <a class="btn btn-sm btn-ghost" href="/en/bottom.html#mdd">MDD calculator →</a>
          </div>

          <h2 id="rule">1. Converting to Korean time</h2>
          <p>
            US Eastern Time is UTC−5 (EST) or UTC−4 (EDT) during daylight saving. Korea is UTC+9 all year.
            So KST is <strong>ET + 14 hours in winter (EST)</strong> and <strong>ET + 13 hours in summer (EDT)</strong>.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Converting US Eastern Time to Korean time</caption>
              <thead><tr><th scope="col">Event</th><th scope="col">US Eastern</th><th scope="col">KST (winter, EST)</th><th scope="col">KST (summer, EDT)</th></tr></thead>
              <tbody>
                <tr><td>FOMC statement · press conference</td><td>2:00 pm · 2:30 pm</td><td>next day 04:00 · 04:30</td><td>next day 03:00 · 03:30</td></tr>
                <tr><td>CPI release</td><td>8:30 am</td><td>same day 22:30</td><td>same day 21:30</td></tr>
              </tbody>
            </table>
            <div class="table-note">US daylight saving in 2027 runs from 14 March to 7 November (local dates). EDT applies only in that window.</div>
          </div>

          <h2 id="now">2. What is left of December 2026</h2>
          <ul>
            <li><strong>FOMC, 8–9 December</strong> — the statement and projections were released at <strong>04:00 KST on 10 December</strong>, the press conference at 04:30.</li>
            <li><strong>November CPI</strong> — per the BLS schedule, <strong>10 December 08:30 ET = 22:30 KST on 10 December</strong>.</li>
            <li>No further major macro releases remain in December. The next FOMC is on 26–27 January 2027.</li>
          </ul>

          <h2 id="fomc">3. 2027 FOMC meetings (KST)</h2>
          <p>
            This is the revised schedule the Fed published on 12 November 2026. The statement comes at 2 pm ET on the second day,
            with the press conference 30 minutes later. The October meeting is dedicated to monetary-policy strategy, with no rate decision.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">2027 FOMC meetings and release times in Korean time</caption>
              <thead><tr><th scope="col">Meeting</th><th scope="col">Decision day (ET)</th><th scope="col">Statement (KST)</th><th scope="col">Note</th></tr></thead>
              <tbody>
                <tr><td>26–27 January</td><td>27 January</td><td>28 January 04:00</td><td>—</td></tr>
                <tr><td>16–17 March</td><td>17 March</td><td>18 March 03:00</td><td>Projections (SEP) · after DST starts</td></tr>
                <tr><td>27–28 April</td><td>28 April</td><td>29 April 03:00</td><td>—</td></tr>
                <tr><td>8–9 June</td><td>9 June</td><td>10 June 03:00</td><td>Projections (SEP)</td></tr>
                <tr><td>27–28 July</td><td>28 July</td><td>29 July 03:00</td><td>—</td></tr>
                <tr><td>14–15 September</td><td>15 September</td><td>16 September 03:00</td><td>Projections (SEP)</td></tr>
                <tr><td>26–27 October</td><td>—</td><td>—</td><td>Strategy meeting, no rate decision</td></tr>
                <tr><td>16–17 November</td><td>17 November</td><td>18 November 04:00</td><td>Projections (SEP) · after DST ends</td></tr>
              </tbody>
            </table>
            <div class="table-note">Dates stay tentative until confirmed at the preceding meeting. The Fed can also hold additional meetings outside the regular schedule.</div>
          </div>

          <h2 id="cpi">4. 2027 CPI release dates (KST)</h2>
          <p>
            The BLS schedule for 2027 is below. Releases are at 8:30 am ET, so the Korean time is 30 minutes earlier during daylight saving.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">2027 CPI release dates and Korean time</caption>
              <thead><tr><th scope="col">Reference month</th><th scope="col">Release (ET)</th><th scope="col">KST</th></tr></thead>
              <tbody>
                <tr><td>December 2026</td><td>13 January 2027</td><td>13 January 22:30</td></tr>
                <tr><td>January 2027</td><td>11 February</td><td>11 February 22:30</td></tr>
                <tr><td>February</td><td>10 March</td><td>10 March 22:30</td></tr>
                <tr><td>March</td><td>13 April</td><td>13 April 21:30</td></tr>
                <tr><td>April</td><td>12 May</td><td>12 May 21:30</td></tr>
                <tr><td>May</td><td>10 June</td><td>10 June 21:30</td></tr>
                <tr><td>June</td><td>14 July</td><td>14 July 21:30</td></tr>
                <tr><td>July</td><td>11 August</td><td>11 August 21:30</td></tr>
                <tr><td>August</td><td>14 September</td><td>14 September 21:30</td></tr>
                <tr><td>September</td><td>14 October</td><td>14 October 21:30</td></tr>
                <tr><td>October</td><td>10 November</td><td>10 November 22:30</td></tr>
                <tr><td>November</td><td>10 December</td><td>10 December 22:30</td></tr>
              </tbody>
            </table>
            <div class="table-note">The BLS can adjust the schedule; check the original calendar before a release.</div>
          </div>

          <h2 id="use">5. What to check around a release</h2>
          <ul>
            <li><strong>30 minutes before</strong> — order books thin and volatility rises. Limit orders are safer than market orders.</li>
            <li><strong>10 minutes after</strong> — the first move often reverses. The <a href="/en/peak.html">overheat score</a> and <a href="/en/bottom.html#mdd">MDD</a> still apply on the same basis afterwards.</li>
            <li><strong>The next day</strong> — check whether the rate path (projections, futures) and the dollar moved together. The <a href="/en/guides/dxy-bitcoin.html">DXY guide</a> explains the channel.</li>
            <li><strong>Keep a log</strong> — price before, 30 minutes after and the next close. It is the cheapest way to test your own rule at the next event.</li>
          </ul>

          <h2 id="limits">6. Limits</h2>
          <ul>
            <li>The dates and times are copied from official sources; the market reaction depends on the rate expectations and liquidity of that day.</li>
            <li>In the weeks when daylight saving starts or ends, KST shifts by an hour — check the date before trusting the time.</li>
            <li>This calendar is not a trading signal. Knowing when a release lands is not knowing which way price goes.</li>
          </ul>

'''

A_EN = dict(
    title='2027 FOMC and CPI Calendar in Korean Time (KST) | BT Cycle',
    desc='The eight 2027 FOMC meetings and twelve CPI release dates converted to Korean time, with statement and press-conference times, daylight-saving notes and a short pre/post-release checklist.',
    h1='2027 FOMC and CPI calendar in Korean time',
    badge='Macro events',
    body=A_EN_BODY,
    sources='''            <li><a href="https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm" target="_blank" rel="noopener">Federal Reserve — FOMC meeting calendar (2027, revised 12 November 2026)</a></li>
            <li><a href="https://www.federalreserve.gov/newsevents/pressreleases/monetary20261112a.htm" target="_blank" rel="noopener">Federal Reserve press release — revised 2027 FOMC schedule (12 November 2026)</a></li>
            <li><a href="https://www.bls.gov/schedule/news_release/cpi.htm" target="_blank" rel="noopener">US Bureau of Labor Statistics — CPI release schedule</a></li>''',
    asof='Dates were checked against those sources on 11 December 2026 and are updated here if the Fed or BLS changes them.',
    disclaimer='''<strong>Not investment advice</strong> — this article is for information only and is not a solicitation to buy or sell any asset.
            Dates and times come from official sources and can change; Korean time shifts with US daylight saving. Crypto assets can lose their entire value,
            and every decision and its outcome are the investor's own.''',
    toc=[('rule', '1. Korean time rule'), ('now', '2. December 2026'), ('fomc', '3. 2027 FOMC'),
         ('cpi', '4. 2027 CPI'), ('use', '5. Around a release'), ('limits', '6. Limits'), ('sources', '7. Sources')],
    related=[('/en/guides/fomc-cpi-bitcoin.html', 'GUIDE 11', 'FOMC and CPI release times and how Bitcoin reacts'),
             ('/en/guides/dxy-bitcoin.html', 'GUIDE 10', 'The dollar index (DXY) and Bitcoin'),
             ('/en/guides/fear-greed-index.html', 'GUIDE 08', 'Reading the Fear & Greed Index')],
    cta_title='Before the release', cta_text='Check the overheat score and the drawdown first.', cta_href='/en/peak.html', cta_label='Overheat score',
)


# ------------------------------------------------------------------ guide B: ISA·연금 연말 체크
B_KO_BODY = '''          <p>
            12월은 절세 계좌에 돈을 넣을 수 있는 마지막 달입니다. 연금저축·IRP는 납입한 해의 세액공제를 받고,
            ISA는 다음 해로 이월되지 않는 연간 납입 한도가 있습니다. 이 글은 12월에 확인할 다섯 가지를
            숫자와 순서로 정리했습니다. 세율과 한도는 <strong>2026년 12월 11일</strong> 기준입니다.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/cashflow.html">배당 현금흐름 계산기 →</a>
            <a class="btn btn-sm btn-ghost" href="/guides/dividend-tax-isa.html">배당소득세·ISA 해설 →</a>
          </div>

          <h2 id="why">1. 왜 12월인가</h2>
          <p>
            연금저축·IRP 세액공제는 <strong>그 해에 납입한 금액</strong>으로 계산합니다. 12월 31일을 넘기면 그 금액은 다음 해 공제로 넘어가고,
            올해 공제 한도를 못 채우면 그만큼을 돌려받지 못합니다. ISA도 연간 납입 한도가 해가 바뀌면 새로 생기지만,
            올해 쓰지 않은 한도가 다음 해로 더해지지는 않습니다.
          </p>

          <h2 id="pension">2. 연금저축·IRP — 900만 원까지 세액공제</h2>
          <ul>
            <li>연금저축(펀드·보험) <strong>600만 원</strong> + IRP <strong>300만 원</strong> = 최대 <strong>900만 원</strong>까지 세액공제 대상입니다.</li>
            <li>공제율: 총급여 5,500만 원 이하(종합소득 4,500만 원 이하) <strong>16.5%</strong>, 그 이상 <strong>13.2%</strong>(지방소득세 포함).</li>
            <li>900만 원을 채우면 환급액은 13.2% 구간에서 약 <strong>118만 8,000원</strong>, 16.5% 구간에서 약 <strong>148만 5,000원</strong>입니다.</li>
            <li>IRP는 중도인출이 제한적입니다. 당장 쓸 돈은 IRP가 아니라 연금저축이나 일반 계좌에 두세요.</li>
          </ul>

          <h2 id="isa">3. ISA — 비과세 200만 원, 초과분 9% 분리과세</h2>
          <ul>
            <li>1인 1계좌, 총 납입 한도 <strong>1억 원</strong>, 연간 납입 한도 <strong>2,000만 원</strong>입니다.</li>
            <li>계좌에서 발생한 이자·배당 합계가 비과세 한도(<strong>200만 원</strong>, 서민형·농어민형은 400만 원)까지 비과세이고,
              초과분은 <strong>9%</strong>(지방소득세 포함 9.9%)로 분리과세됩니다. 종합소득에 합산되지 않습니다.</li>
            <li>의무 가입 기간은 3년입니다. 3년 안에 해지하면 받은 세제 혜택을 추징합니다.</li>
            <li>ISA 만기 자금을 연금저축·IRP로 옮기면 최대 3,000만 원까지 추가 납입한도가 생깁니다(계좌별 요건 확인).</li>
          </ul>

          <h2 id="order">4. 어떤 순서로 넣을까</h2>
          <ol>
            <li><strong>회사에서 받는 매칭</strong>이 있으면 먼저 채웁니다. 노동자가 넣는 만큼 회사가 더 넣는 제도는 수익률이 가장 확실합니다.</li>
            <li><strong>연금저축 600만 원</strong>을 채워 세액공제를 확보합니다.</li>
            <li>여유가 더 있으면 <strong>IRP 300만 원</strong>을 채웁니다. 다만 55세 전 인출이 어렵다는 점을 먼저 확인하세요.</li>
            <li>그 다음 <strong>ISA</strong>로 비과세 한도(200만 원)를 노립니다. 3년 이상 묶어 둘 돈이어야 합니다.</li>
            <li>남는 돈은 일반 계좌에서 배당소득세 15.4%를 감수하고 운용합니다. <a href="/cashflow.html">현금흐름 계산기</a>로 세후 목표를 확인할 수 있습니다.</li>
          </ol>

          <h2 id="check">5. 12월 체크리스트</h2>
          <ul>
            <li>올해 연금저축·IRP에 넣은 금액을 금융사 앱에서 확인했습니다.</li>
            <li>총급여(또는 종합소득) 구간에 맞는 공제율(13.2% / 16.5%)을 확인했습니다.</li>
            <li>ISA 연간 한도 2,000만 원 중 남은 금액을 확인했습니다.</li>
            <li>ISA 만기·연금 전환 계획이 있으면 금융사에 요건을 확인했습니다.</li>
            <li>12월 31일 이전 입금 마감 시각(금융사별로 다름)을 확인했습니다.</li>
          </ul>

          <h2 id="limits">6. 한계와 주의</h2>
          <ul>
            <li>세액공제는 <strong>내가 낸 세금을 돌려받는 것</strong>이지 수익이 아닙니다. 납입 자체의 수익률은 상품에 따라 다릅니다.</li>
            <li>연금 수령 시에는 연금소득세(3~5%, 10년 초과 시 3%대)가 부과됩니다. 지금의 공제와 나중의 과세를 함께 봐야 합니다.</li>
            <li>금융소득이 연 2,000만 원을 넘으면 종합과세 대상이 됩니다. ISA·연금 계좌 밖의 이자·배당과 합산해 판단하세요.</li>
            <li>제도와 한도는 바뀝니다. 가입 전 금융사와 국세청 안내를 확인하세요.</li>
          </ul>

'''

B_KO = dict(
    title='ISA·연금저축 12월 연말 체크리스트 — 세액공제 900만 원·비과세 200만 원 | 비트사이클',
    desc='12월에 확인할 연금저축·IRP 세액공제 900만 원, ISA 비과세 200만 원과 9% 분리과세, 납입 순서와 체크리스트를 2026년 12월 기준으로 정리했습니다.',
    h1='ISA·연금저축, 12월에 확인할 다섯 가지',
    badge='세금·절세',
    body=B_KO_BODY,
    sources='''            <li><a href="https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7703&mi=2356" target="_blank" rel="noopener">국세청 — 원천징수 세율</a></li>
            <li><a href="https://www.law.go.kr/LSW/lsLinkProc.do?joNo=009118&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11" target="_blank" rel="noopener">국가법령정보센터 — 조세특례제한법 제91조의18(ISA)</a></li>
            <li><a href="https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=70819&mi=2298" target="_blank" rel="noopener">국세청 — 금융(이자·배당)소득</a></li>''',
    asof='세율·한도는 2026-12-11에 위 원문을 확인했습니다. 개정되면 이 글도 함께 고칩니다. 이 글은 세무 자문이 아닙니다.',
    disclaimer='''<strong>투자·세무 유의</strong> — 이 글은 정보 제공 목적이며 세무·투자 자문이 아닙니다.
            공제율과 한도는 개인의 소득·가입 상품에 따라 달라지고, 제도는 개정될 수 있습니다.
            가입·납입 전 금융사와 국세청 안내를 확인하고, 필요한 경우 세무 전문가와 상담하세요.''',
    toc=[('why', '1. 왜 12월인가'), ('pension', '2. 연금저축·IRP'), ('isa', '3. ISA'),
         ('order', '4. 납입 순서'), ('check', '5. 체크리스트'), ('limits', '6. 한계'), ('sources', '7. 출처')],
    related=[('/guides/dividend-tax-isa.html', 'GUIDE 17', '배당소득세 15.4% 계산법과 ISA·연금저축 절세'),
             ('/cashflow.html', 'TOOL', '배당금 계산기 — 목표 월 현금흐름 역산'),
             ('/guides/dividend-etf-monthly-income.html', 'GUIDE 21', '미국 배당 ETF 월 300만 원 세후 계산')],
    cta_title='세후 목표로 원금 역산', cta_text='목표 월 배당을 넣으면 필요한 원금이 나옵니다.', cta_href='/cashflow.html', cta_label='배당금 계산기',
)

B_EN_BODY = '''          <p>
            December is the last month to put money into tax-advantaged accounts for the year. Pension savings and IRP contributions
            earn the tax credit in the year they are paid, and the ISA annual contribution limit does not carry over unused.
            This page lists five things to check in December, with the numbers and an order to do them. Rates and limits are as of
            <strong>11 December 2026</strong>.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/cashflow.html">Dividend cashflow calculator →</a>
            <a class="btn btn-sm btn-ghost" href="/en/guides/dividend-tax-isa.html">Dividend tax and ISA guide →</a>
          </div>

          <h2 id="why">1. Why December</h2>
          <p>
            The pension tax credit is calculated on <strong>what you paid in during the year</strong>. Amounts paid after 31 December count
            toward the next year, and any unused allowance this year is simply lost. The ISA also opens a fresh annual allowance each
            January, but unused allowance is not added on top.
          </p>

          <h2 id="pension">2. Pension savings and IRP — up to 9 million won credited</h2>
          <ul>
            <li>Pension savings (fund or insurance) <strong>6 million won</strong> + IRP <strong>3 million won</strong> = up to <strong>9 million won</strong> eligible for the tax credit.</li>
            <li>Credit rate: <strong>16.5%</strong> if total salary is 55 million won or less (comprehensive income 45 million or less), otherwise <strong>13.2%</strong>, local tax included.</li>
            <li>Filling the 9 million won gives a refund of about <strong>1,188,000 won</strong> at 13.2% or <strong>1,485,000 won</strong> at 16.5%.</li>
            <li>IRP withdrawals are restricted before retirement. Keep money you may need in pension savings or a normal account, not the IRP.</li>
          </ul>

          <h2 id="isa">3. ISA — 2 million won tax-free, 9% separate tax above it</h2>
          <ul>
            <li>One account per person, total contribution limit <strong>100 million won</strong>, annual limit <strong>20 million won</strong>.</li>
            <li>Interest and dividends up to <strong>2 million won</strong> (4 million for the low-income type) are tax-free; the excess is taxed separately at <strong>9%</strong> (9.9% with local tax) and is not added to comprehensive income.</li>
            <li>The minimum holding period is three years. Closing early claws back the tax benefit received.</li>
            <li>Moving matured ISA money into a pension account or IRP can add up to 30 million won of contribution room, subject to each provider's conditions.</li>
          </ul>

          <h2 id="order">4. In what order</h2>
          <ol>
            <li><strong>Any employer match</strong> first — the return is the most certain money you will get.</li>
            <li><strong>6 million won into pension savings</strong> to secure the credit.</li>
            <li>Then <strong>3 million won into the IRP</strong> if cash allows, accepting that it is locked until retirement.</li>
            <li>Then the <strong>ISA</strong> to use the tax-free allowance — money you can leave for at least three years.</li>
            <li>Anything left goes into a normal account, paying 15.4% on dividends. The <a href="/en/cashflow.html">cashflow calculator</a> shows the after-tax target.</li>
          </ol>

          <h2 id="check">5. December checklist</h2>
          <ul>
            <li>Checked this year's pension and IRP contributions in your provider's app.</li>
            <li>Checked which credit rate (13.2% / 16.5%) applies to your income.</li>
            <li>Checked how much of the 20 million won ISA annual limit is left.</li>
            <li>If you plan an ISA maturity or pension transfer, confirmed the conditions with the provider.</li>
            <li>Confirmed the provider's cut-off time for deposits before 31 December.</li>
          </ul>

          <h2 id="limits">6. Limits and cautions</h2>
          <ul>
            <li>The credit returns tax you already paid; it is not a return on the investment. The product's own performance is separate.</li>
            <li>Pension income is taxed when withdrawn (3–5%, around 3% after ten years). Look at today's credit and tomorrow's tax together.</li>
            <li>Financial income above 20 million won a year is subject to comprehensive taxation; include interest and dividends outside the ISA.</li>
            <li>Rules and limits change. Confirm with your provider and the National Tax Service before subscribing.</li>
          </ul>

'''

B_EN = dict(
    title='ISA and Pension Year-End Checklist (December) — 9M Won Credit, 2M Won Tax-Free | BT Cycle',
    desc='What to check in December: the 9 million won pension and IRP tax credit, the ISA 2 million won tax-free allowance and 9% separate tax, the order to contribute and a checklist, as of December 2026.',
    h1='ISA and pension savings: five things to check in December',
    badge='Tax & allowances',
    body=B_EN_BODY,
    sources='''            <li><a href="https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7703&mi=2356" target="_blank" rel="noopener">National Tax Service — withholding rates</a></li>
            <li><a href="https://www.law.go.kr/LSW/lsLinkProc.do?joNo=009118&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11" target="_blank" rel="noopener">Korean Law Information Center — Restriction of Special Taxation Act Art. 91-18 (ISA)</a></li>
            <li><a href="https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=70819&mi=2298" target="_blank" rel="noopener">National Tax Service — financial (interest and dividend) income</a></li>''',
    asof='Rates and limits were checked against those sources on 11 December 2026 and are updated here if they change. This is not tax advice.',
    disclaimer='''<strong>Not tax or investment advice</strong> — this article is for information only. Credit rates and limits depend on your income and product,
            and the rules change. Confirm with your provider and the National Tax Service, and consult a tax professional where needed.''',
    toc=[('why', '1. Why December'), ('pension', '2. Pension and IRP'), ('isa', '3. ISA'),
         ('order', '4. Order'), ('check', '5. Checklist'), ('limits', '6. Limits'), ('sources', '7. Sources')],
    related=[('/en/guides/dividend-tax-isa.html', 'GUIDE 17', 'Dividend tax at 15.4%, ISA and pension savings'),
             ('/en/cashflow.html', 'TOOL', 'Dividend calculator — work back from a monthly target'),
             ('/en/guides/dividend-etf-monthly-income.html', 'GUIDE 21', 'US dividend ETFs: 3 million won a month after tax')],
    cta_title='Work back from the after-tax target', cta_text='Enter the monthly income you want and see the capital needed.', cta_href='/en/cashflow.html', cta_label='Dividend calculator',
)

for lang, slug, data in (('ko', '2027-fomc-cpi-calendar', A_KO), ('en', '2027-fomc-cpi-calendar', A_EN),
                         ('ko', 'isa-pension-year-end-checklist', B_KO), ('en', 'isa-pension-year-end-checklist', B_EN)):
    path = os.path.join(ROOT, 'en/guides' if lang == 'en' else 'guides', slug + '.html')
    with io.open(path, 'w', encoding='utf-8') as fh:
        fh.write(page(lang, slug, data))
    print('wrote', path)
