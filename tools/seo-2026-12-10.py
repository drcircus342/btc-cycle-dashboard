#!/usr/bin/env python3
"""2026-12-10 SEO pass — search-intent titles/descriptions, SoftwareApplication
JSON-LD on the tool pages, and BreadcrumbList on the guide articles.

Run from the repo root:

    python3 tools/seo-2026-12-10.py            # rewrite the <head> blocks
    python3 tools/seo-2026-12-10.py --check    # verify only, change nothing

What it touches
  · the six Korean tool pages and the six English tool pages:
    <title>, meta description, og:/twitter: title+description, author meta and
    the single ld+json block (WebSite + SoftwareApplication + Person +
    BreadcrumbList, keeping any existing FAQPage node unchanged)
  · the 23 Korean guide pages: one extra ld+json BreadcrumbList block
    (홈 → 가이드 → 글 제목) appended to <head>. The English guides get the same
    breadcrumb from tools/build-en-guides.py, so they are not touched here.

Everything else in the pages is left byte-for-byte alone. Titles stay inside
the width a search result actually shows (Korean ~40–46 characters, English
60–70); see the report for why the Korean titles are shorter than the English.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.bitcyclelab.com"

PERSON_KO = {
    "@type": "Person",
    "@id": f"{SITE}/#person",
    "name": "김치용",
    "alternateName": "Chiyong Kim",
    "url": f"{SITE}/about.html",
    "jobTitle": "비트사이클 운영자",
}
PERSON_EN = {
    "@type": "Person",
    "@id": f"{SITE}/#person",
    "name": "Chiyong Kim",
    "alternateName": "김치용",
    "url": f"{SITE}/en/about.html",
    "jobTitle": "Operator, BT Cycle",
}

# slug, title, description, app name, app description, featureList, breadcrumb label, is_home
KO = [
    dict(
        file="index.html", url=f"{SITE}/",
        title="비트코인 저점 지표 대시보드 | MDD·공포탐욕·200주선 자동 갱신 | 비트사이클",
        desc="비트코인 저점 유사도 점수(통계 확률 아님), 현재가와 사상 최고가 대비 낙폭(MDD), 역대 약세장 비교, "
             "피보나치 목표가를 한 화면에서 확인하세요. 지표 8종을 60초마다 다시 계산하고 환율과 기준 시각을 함께 "
             "표시하는 무료 도구.",
        name="비트코인 저점 지표 대시보드",
        app_desc="저점 유사도 점수(0~100, 통계적 확률 아님), 현재가와 사상 최고가 대비 낙폭(MDD), 역대 약세장 비교표, "
                 "피보나치 되돌림 계산기, 저점 체크리스트를 한 화면에서 제공하는 무료 웹 도구.",
        features=["비트코인 저점 유사도 점수 0~100점", "현재가 기준 ATH 대비 낙폭(MDD) 계산기",
                  "역대 비트코인 약세장 비교표", "피보나치 되돌림 목표가 계산기",
                  "저점 체크리스트(브라우저 저장)", "시장·온체인 지표 8종 60초 자동 갱신"],
        crumb="비트코인 저점 지표 대시보드", home=True,
    ),
    dict(
        file="peak.html", url=f"{SITE}/peak.html",
        title="비트코인 고점 과열 지표 | MVRV·Puell·공포탐욕 점수 계산 | 비트사이클",
        desc="MVRV·Puell·Pi Cycle·200주선·공포탐욕·NUPL·펀딩비 7종을 가중 합산한 과열 점수(0~100)와 구간 판정, "
             "사이클 상승 배수 목표가, 피보나치 확장, 분할 익절 계산기. 반영한 지표 수와 마지막 갱신 시각을 함께 "
             "보여 줍니다.",
        name="비트코인 고점 과열 지표 대시보드",
        app_desc="온체인·시장 지표 7종을 가중 합산한 과열 점수(0~100, 통계적 확률 아님), 사이클 상승 배수 시뮬레이터, "
                 "피보나치 확장 목표가, 과열 체크리스트, 분할 익절 계산기를 제공하는 무료 웹 도구.",
        features=["지표 7종 가중 합산 과열 점수", "반영 지표 수·마지막 갱신 시각 표시",
                  "사이클 상승 배수 목표가 시뮬레이터", "피보나치 확장 목표가 계산기",
                  "고점 과열 체크리스트", "분할 익절 시뮬레이터"],
        crumb="비트코인 고점 과열 지표",
    ),
    dict(
        file="cashflow.html", url=f"{SITE}/cashflow.html",
        title="배당금 계산기 | 목표 월 현금흐름에 필요한 투자 원금 | 비트사이클",
        desc="목표 월 현금흐름을 세후 기준으로 환산해 필요한 투자 원금을 배당률별로 역산합니다. 현재 자산과 월 "
             "적립금으로 목표 시점을 연도별로 계산하고, 배당소득세 15.4% 단순 가정과 2,000만 원 종합과세 기준도 "
             "함께 안내합니다.",
        name="배당금 계산기 — 목표 월 현금흐름 역산",
        app_desc="목표 월 현금흐름을 세후 기준으로 환산해 필요한 투자 원금을 배당률별로 역산하고, 현재 자산과 월 적립금으로 "
                 "목표 달성 시점을 연도별로 시뮬레이션하는 무료 웹 도구.",
        features=["목표 월 현금흐름 → 필요 원금 역산", "배당률 3~6%별 원금 비교",
                  "배당소득세 15.4% 단순 가정 안내", "금융소득 2,000만 원 종합과세 경고",
                  "현재 자산·월 적립금 기준 목표 시점 계산", "배당 재투자(DRIP) 비교"],
        crumb="배당금 계산기",
    ),
    dict(
        file="halving.html", url=f"{SITE}/halving.html",
        title="비트코인 반감기 카운트다운 | 4년 사이클·과거 상승률 비교 | 비트사이클",
        desc="5차 비트코인 반감기(블록 1,050,000)까지 남은 블록과 예상 시점을 계산하고, 역대 1~4차 반감기 이후 "
             "가격을 1.0배로 겹쳐 비교합니다. 2015~2026년 주봉으로 저점 매수·고점 매도 규칙을 백테스트하는 무료 "
             "도구.",
        name="비트코인 반감기 카운트다운 · 4년 사이클 시뮬레이터",
        app_desc="5차 비트코인 반감기(블록 1,050,000)까지 남은 블록을 계산하고, 역대 1~4차 반감기 이후 가격을 1.0배로 "
                 "정규화해 비교하며, 반감기 사이클 매수·매도 규칙을 2015~2026년 주봉 데이터로 백테스트하는 무료 웹 도구.",
        features=["5차 반감기 남은 블록·예상 시점", "역대 1~4차 반감기 이후 가격 1.0배 정규화 비교",
                  "반감기 사이클 4단계 시계", "저점 매수·고점 매도 규칙 백테스트"],
        crumb="비트코인 반감기 카운트다운",
    ),
    dict(
        file="strategies.html", url=f"{SITE}/strategies.html",
        title="비트코인 적립식(DCA)·분할 익절 백테스트 | 과거 수익률 비교 | 비트사이클",
        desc="마이클 세일러·아서 헤이즈·벤자민 코웬 등 전문가 8인의 공개 전략을 매수 기준·매도 규칙·약점까지 "
             "비교하고, 2015년부터 실제 비트코인 주봉으로 수익률·CAGR·최대 낙폭을 돌려 봅니다. 내 규칙 추가와 링크 "
             "공유도 지원합니다.",
        name="비트코인 투자 전략 비교 · 백테스트",
        app_desc="전문가·인플루언서 8인의 공개된 비트코인 투자 전략을 비교하고, 2015~2026년 비트코인 주봉 가격으로 "
                 "적립식(DCA)·분할 익절 등 매수·매도 규칙의 수익률·CAGR·최대 낙폭을 계산하는 무료 웹 도구.",
        features=["전문가 8인 전략 비교 보드", "적립식(DCA)·분할 익절 백테스트",
                  "수익률·CAGR·최대 낙폭(MDD) 계산", "내 전략 추가와 링크 공유"],
        crumb="비트코인 전략 비교·백테스트",
    ),
    dict(
        file="altcoins.html", url=f"{SITE}/altcoins.html",
        title="알트코인 시가총액 TOP 30 | 10일 수익률·비트코인 도미넌스 | 비트사이클",
        desc="비트코인과 스테이블코인을 뺀 알트코인 시가총액 상위 30개의 순위, 최근 10일 수익률, 고점 대비 낙폭을 "
             "한 표에서 봅니다. 비트코인 도미넌스와 FDV 희석·토큰 언락 위험까지 함께 짚어 주는 설치 없이 무료인 "
             "도구입니다.",
        name="알트코인 시가총액 TOP 30 · 10일 수익률",
        app_desc="비트코인과 스테이블코인을 제외한 알트코인 시가총액 상위 30개의 순위, 최근 10일 수익률, 24시간 변동률, "
                 "고점(ATH) 대비 낙폭을 표시하고 FDV 희석·토큰 언락 위험을 함께 설명하는 무료 웹 도구.",
        features=["알트코인 시가총액 TOP 30 순위", "최근 10일 수익률·24시간 변동",
                  "고점(ATH) 대비 낙폭", "비트코인 도미넌스와 알트 순환매 해설",
                  "FDV·토큰 언락 위험 체크리스트", "USD·KRW 전환과 정렬·필터"],
        crumb="알트코인 시가총액 TOP 30",
    ),
]

EN = [
    dict(
        file="en/index.html", url=f"{SITE}/en/",
        title="Bitcoin Bottom Indicators: MDD, Fear & Greed, 200W MA | BT Cycle",
        desc="Bottom similarity score, drawdown from the ATH, past bear markets and Fibonacci targets on one "
             "screen. Eight indicators refreshed every 60 seconds. Free.",
        name="Bitcoin Bottom Indicators Dashboard",
        app_desc="A bottom similarity score (0–100, not a statistical probability), live price and drawdown from the "
                 "all-time high, past bear markets side by side, a Fibonacci retracement calculator and a bottom "
                 "checklist on one screen.",
        features=["Bitcoin bottom similarity score (0–100)", "Drawdown from the all-time high (MDD) calculator",
                  "Past Bitcoin bear markets compared", "Fibonacci retracement targets",
                  "Bottom checklist saved in the browser", "Eight indicators refreshed every 60 seconds"],
        crumb="Bitcoin Bottom Indicators Dashboard", home=True,
    ),
    dict(
        file="en/peak.html", url=f"{SITE}/en/peak.html",
        title="Bitcoin Peak Indicators: MVRV, Puell & Fear-Greed Score | BT Cycle",
        desc="A 0–100 overheating score from MVRV, Puell, Pi Cycle, the 200W MA, Fear & Greed and funding, with "
             "cycle targets and a staged profit-taking simulator.",
        name="Bitcoin Peak Overheating Dashboard",
        app_desc="A weighted 0–100 overheating score from seven market and on-chain indicators (not a statistical "
                 "probability), a cycle-multiple target simulator, Fibonacci extensions, an overheating checklist and "
                 "a staged profit-taking simulator.",
        features=["Seven-indicator weighted overheating score", "Coverage count and last-updated time",
                  "Cycle multiple targets", "Fibonacci extension targets",
                  "Overheating checklist", "Staged profit-taking simulator"],
        crumb="Bitcoin Peak Indicators",
    ),
    dict(
        file="en/cashflow.html", url=f"{SITE}/en/cashflow.html",
        title="Dividend Calculator: Capital Needed for Monthly Income | BT Cycle",
        desc="Work back from a target monthly income to the capital you need at 3–6% yields, with tax, a DRIP "
             "projection and a year-by-year table. USD, free.",
        name="Dividend & Monthly Cashflow Calculator",
        app_desc="Works back from a target monthly cashflow to the principal needed at 3–6% yields, with a configurable "
                 "tax rate, a DRIP projection chart and a year-by-year table.",
        features=["Target monthly cashflow → required capital", "Yield comparison at 3–6%",
                  "Configurable tax rate", "DRIP on/off comparison", "Year-by-year projection chart"],
        crumb="Dividend Calculator",
    ),
    dict(
        file="en/halving.html", url=f"{SITE}/en/halving.html",
        title="Bitcoin Halving Countdown & 4-Year Cycle Comparison | BT Cycle",
        desc="Blocks left to the 5th halving, four past cycles overlaid on one chart, and a 2015–2026 backtest of "
             "low-buy, high-sell rules. Free, no sign-up.",
        name="Bitcoin Halving Countdown & Cycle Simulator",
        app_desc="Counts the blocks left until the 5th Bitcoin halving (block 1,050,000), compares the last four halving "
                 "cycles on a 1.0× normalized chart and backtests low-buy/high-sell rules on 2015–2026 weekly data.",
        features=["5th halving block countdown and expected date", "Four past halving cycles normalized to 1.0×",
                  "Four-stage cycle clock", "Low-buy / high-sell rule backtest"],
        crumb="Bitcoin Halving Countdown",
    ),
    dict(
        file="en/strategies.html", url=f"{SITE}/en/strategies.html",
        title="Bitcoin Strategy Backtest: DCA, Profit-Taking, 8 Experts | BT Cycle",
        desc="Eight documented Bitcoin strategies compared, plus a 624-week backtester for your own buy and sell "
             "rules. Share your strategy with a link.",
        name="Bitcoin Strategy Comparison & Backtester",
        app_desc="Compares eight publicly documented Bitcoin investment strategies and backtests DCA and staged "
                 "profit-taking rules on 2015–2026 weekly price data, returning total return, CAGR and maximum drawdown.",
        features=["Eight expert strategies side by side", "DCA and staged profit-taking backtest",
                  "Total return, CAGR and maximum drawdown", "Add your own rules and share a link"],
        crumb="Bitcoin Strategy Backtest",
    ),
    dict(
        file="en/altcoins.html", url=f"{SITE}/en/altcoins.html",
        title="Top 30 Altcoins by Market Cap: 10-Day Returns & Risk | BT Cycle",
        desc="The 30 largest altcoins by market cap: live ranking, 10-day returns, drawdown from ATH, Bitcoin "
             "dominance and FDV dilution risk. USD and KRW.",
        name="Altcoin Market Cap Top 30",
        app_desc="Ranks the 30 largest altcoins by market cap, excluding Bitcoin and stablecoins, with 10-day returns, "
                 "24-hour moves, drawdown from the all-time high and the FDV dilution and token-unlock risks to check.",
        features=["Altcoin market cap top 30", "10-day return and 24-hour move",
                  "Drawdown from the all-time high", "Bitcoin dominance and altcoin rotation",
                  "FDV dilution and token unlock checklist", "USD/KRW switching, sorting and filters"],
        crumb="Altcoin Market Cap Top 30",
    ),
]

WEBSITE_KO = {
    "@type": "WebSite",
    "@id": f"{SITE}/#website",
    "url": f"{SITE}/",
    "name": "비트사이클",
    "inLanguage": "ko-KR",
    "description": "비트코인 사이클 지표와 계산기를 제공하는 무료 대시보드",
}
WEBSITE_EN = {
    "@type": "WebSite",
    "@id": f"{SITE}/en/#website",
    "url": f"{SITE}/en/",
    "name": "BT Cycle",
    "inLanguage": "en",
    "description": "Free Bitcoin cycle dashboards and calculators",
}


def ld_block(obj):
    return ('<script type="application/ld+json">\n'
            + json.dumps(obj, ensure_ascii=False, indent=2)
            + '\n</script>')


def build_graph(page, lang):
    ko = lang == "ko"
    site = WEBSITE_KO if ko else WEBSITE_EN
    person = PERSON_KO if ko else PERSON_EN
    urls = page["url"]
    app = {
        "@type": "SoftwareApplication",
        "@id": urls + "#app",
        "name": page["name"],
        "url": urls,
        "applicationCategory": "FinanceApplication",
        "operatingSystem": "Web",
        "inLanguage": "ko-KR" if ko else "en",
        "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW" if ko else "USD"},
        "description": page["app_desc"],
        "featureList": page["features"],
        "author": {"@id": person["@id"]},
        "isPartOf": {"@id": site["@id"]},
    }
    home_name = "비트사이클" if ko else "BT Cycle"
    if page.get("home"):
        crumbs = [{"@type": "ListItem", "position": 1, "name": home_name, "item": urls}]
    else:
        crumbs = [
            {"@type": "ListItem", "position": 1, "name": home_name,
             "item": f"{SITE}/en/" if not ko else f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": page["crumb"], "item": urls},
        ]
    breadcrumb = {"@type": "BreadcrumbList", "@id": urls + "#breadcrumb", "itemListElement": crumbs}
    return [site, app, person, breadcrumb]


def rewrite_tool_page(path, page, lang):
    src = open(path, encoding="utf-8").read()
    out = src
    ko = lang == "ko"

    out = re.sub(r"<title>.*?</title>", lambda m: "<title>%s</title>" % html_escape(page["title"]), out, count=1, flags=re.S)
    out = re.sub(r'<meta name="description" content=".*?">',
                 lambda m: '<meta name="description" content="%s">' % html_escape(page["desc"]), out, count=1, flags=re.S)
    out = re.sub(r'<meta property="og:title" content=".*?">',
                 lambda m: '<meta property="og:title" content="%s">' % html_escape(page["title"]), out, count=1, flags=re.S)
    out = re.sub(r'<meta property="og:description" content=".*?">',
                 lambda m: '<meta property="og:description" content="%s">' % html_escape(page["desc"]), out, count=1, flags=re.S)
    out = re.sub(r'<meta name="twitter:title" content=".*?">',
                 lambda m: '<meta name="twitter:title" content="%s">' % html_escape(page["name"]), out, count=1, flags=re.S)
    out = re.sub(r'<meta name="twitter:description" content=".*?">',
                 lambda m: '<meta name="twitter:description" content="%s">' % html_escape(page["desc"][:200]), out, count=1, flags=re.S)
    author = "김치용 | 비트사이클 운영자" if ko else "Chiyong Kim | BT Cycle operator"
    out = re.sub(r'<meta name="author" content=".*?">',
                 lambda m: '<meta name="author" content="%s">' % html_escape(author), out, count=1, flags=re.S)

    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', out, re.S)
    if not m:
        raise SystemExit("no ld+json in " + path)
    old = json.loads(m.group(1))
    faq = None
    if "@graph" in old:
        faq = next((n for n in old["@graph"] if n.get("@type") == "FAQPage"), None)
    elif old.get("@type") == "FAQPage":
        faq = old
    graph = build_graph(page, lang)
    if faq:
        graph.append(faq)
    new_block = ld_block({"@context": "https://schema.org", "@graph": graph})
    out = out[:m.start()] + new_block + out[m.end():]

    if out != src:
        open(path, "w", encoding="utf-8").write(out)
    return out


def html_escape(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")


def strip_tags(s):
    import html as _html
    return _html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def add_guide_breadcrumb(path):
    src = open(path, encoding="utf-8").read()
    if '"BreadcrumbList"' in src:
        return False
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", src, re.S)
    if not h1:
        raise SystemExit("no h1 in " + path)
    title = re.sub(r"\s+", " ", strip_tags(h1.group(1))).strip()
    rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
    url = f"{SITE}/{rel}"
    block = ld_block({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "@id": url + "#breadcrumb",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "비트사이클", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "가이드", "item": f"{SITE}/guides/"},
            {"@type": "ListItem", "position": 3, "name": title, "item": url},
        ],
    })
    out = src.replace("</head>", block + "\n</head>", 1)
    open(path, "w", encoding="utf-8").write(out)
    return True


def check():
    problems = []
    for lang, pages in (("ko", KO), ("en", EN)):
        for p in pages:
            src = open(os.path.join(ROOT, p["file"]), encoding="utf-8").read()
            t = re.search(r"<title>(.*?)</title>", src, re.S).group(1)
            t = t.replace("&amp;", "&").replace("&quot;", '"')
            d = re.search(r'<meta name="description" content="(.*?)">', src, re.S).group(1)
            d = d.replace("&amp;", "&").replace("&quot;", '"')
            lo, hi = (35, 50) if lang == "ko" else (60, 70)
            if not lo <= len(t) <= hi:
                problems.append(f"{p['file']} title {len(t)} chars (want {lo}-{hi}): {t}")
            if not 118 <= len(d) <= 158:
                problems.append(f"{p['file']} description {len(d)} chars: {d[:60]}…")
            lds = re.findall(r'<script type="application/ld\+json">(.*?)</script>', src, re.S)
            types = []
            for block in lds:
                obj = json.loads(block)          # raises on a syntax error
                types += [n.get("@type") for n in obj.get("@graph", [obj])]
            for need in ("WebSite", "SoftwareApplication", "Person", "BreadcrumbList"):
                if need not in types:
                    problems.append(f"{p['file']} missing {need}")
            app = next(n for b in lds for n in json.loads(b).get("@graph", [])
                       if n.get("@type") == "SoftwareApplication")
            if app.get("applicationCategory") != "FinanceApplication":
                problems.append(f"{p['file']} applicationCategory {app.get('applicationCategory')!r}")
            if app.get("operatingSystem") != "Web":
                problems.append(f"{p['file']} operatingSystem {app.get('operatingSystem')!r}")
            if app.get("offers", {}).get("price") != "0":
                problems.append(f"{p['file']} not free in offers")
    guides = sorted(f for f in os.listdir(os.path.join(ROOT, "guides")) if f.endswith(".html") and f != "index.html")
    for g in guides:
        src = open(os.path.join(ROOT, "guides", g), encoding="utf-8").read()
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', src, re.S)
        types = []
        for b in blocks:
            obj = json.loads(b)
            types += [n.get("@type") for n in obj.get("@graph", [obj])]
        if "Article" not in types or "BreadcrumbList" not in types:
            problems.append(f"guides/{g} types {types}")
        bc = next((n for b in blocks for n in [json.loads(b)] if n.get("@type") == "BreadcrumbList"), None)
        if bc and len(bc.get("itemListElement", [])) != 3:
            problems.append(f"guides/{g} breadcrumb has {len(bc.get('itemListElement', []))} items")
    en_guides = sorted(f for f in os.listdir(os.path.join(ROOT, "en", "guides"))
                       if f.endswith(".html") and f != "index.html")
    for g in en_guides:
        src = open(os.path.join(ROOT, "en", "guides", g), encoding="utf-8").read()
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', src, re.S)
        types = []
        for b in blocks:
            obj = json.loads(b)
            types += [n.get("@type") for n in obj.get("@graph", [obj])]
        if "Article" not in types or "BreadcrumbList" not in types:
            problems.append(f"en/guides/{g} types {types}")
    return problems


def main(argv):
    if "--check" in argv:
        problems = check()
        for p in problems:
            print("FAIL", p)
        print(f"\n{len(problems)} problems")
        return 1 if problems else 0
    for p in KO:
        rewrite_tool_page(os.path.join(ROOT, p["file"]), p, "ko")
    for p in EN:
        rewrite_tool_page(os.path.join(ROOT, p["file"]), p, "en")
    added = 0
    for g in sorted(os.listdir(os.path.join(ROOT, "guides"))):
        if g.endswith(".html") and g != "index.html":
            if add_guide_breadcrumb(os.path.join(ROOT, "guides", g)):
                added += 1
    print(f"rewrote 12 tool page heads, added {added} guide breadcrumbs")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
