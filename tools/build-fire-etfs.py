#!/usr/bin/env python3
"""Build assets/data/fire-etfs.json — FIRE 계산기 5개 분류 × 대표 ETF·종목 5개 (25종).

cashflow.html(한국어 FIRE 계산기)의 02 포트폴리오 구성 · 04 백테스팅(최근 3년 · 2년 · 1년 · 6개월 · 3개월)이 읽는 데이터다.

무엇을 담나
  · 5개 분류(한국 커버드콜 ETF · 미국 커버드콜 ETF · 한국 고배당주 · 미국 고배당·배당성장 ·
    단기 안전자산/현금)마다 "자산규모(AUM)·인지도·거래량" 기준 대표 5개, 모두 25종.
    단기 안전자산/현금은 국내 파킹형 ETF 4종 + 미국 0~3개월 초단기 국채 ETF SGOV(2026-12-27 추가, 357870 제외).
  · 종마다 최근 3년+ (3년 시작일 30일 전 ~ 기준일) 일별 종가(prices) + 실제 배당·분배금 이력(dividends).
  · 최근가(price) · 최근 12개월 분배금 합계(ttmDividend) · 최근 12개월 분배수익률(ttmYield, %).
  · 원/달러 환율 최신값(open.er-api.com)과 일별 환율 이력(Yahoo USDKRW=X) — 최근 3년+. 미국 종목(USD)은
    JSON에서 USD 그대로 두고, 화면(JS)이 날짜별 환율로 원화 환산한다(SGOV 포함).
  · 3년보다 짧게 상장된 종목(예: 498400·486290·494300·QQQI·481050)은 실제로 있는 데이터만 싣는다.
    가상 가격을 지어내지 않으며, prices[0][0](= firstDate)이 그 종목의 실제 첫 거래일이다. 화면(JS)이
    선택 기간 시작일보다 늦게 상장된 종목을 그 첫 거래일부터 편입하고 안내 배지를 띄운다.

출처
  · 주가·배당: Yahoo Finance chart API (query1.finance.yahoo.com/v8/finance/chart/<symbol>?range=4y)
    Yahoo의 close·배당 amount 는 액면분할이 이미 반영된 값이라 추가 보정하지 않는다(SCHD 2024-10-11 3:1 분할 확인).
  · 환율: open.er-api.com/v6/latest/USD (최신) + Yahoo USDKRW=X (일별 이력)
  · 순자산·보수 등 메타데이터는 2026-12-24 전후 공개 자료(운용사·ETF 정보 사이트)를 사람이
    확인해 CATALOG에 적어 둔 값이다. 시세·배당은 매 실행마다 새로 받는다.

실패 처리 (지어내지 않는다)
  · 개별 종목 조회가 실패하면 직전 fire-etfs.json의 해당 종목을 그대로 남기고 stale=true,
    staleSince=직전 updatedAt 을 붙인 뒤 로그를 찍는다.
  · 환율 조회가 실패하면 직전 환율 블록을 유지한다.
  · 전부 실패하면 파일을 덮어쓰지 않고 종료 코드 1.

자동 갱신
  · tools/build-cycle-metrics.py 가 끝에서 이 모듈의 build()를 호출한다. GitHub Actions
    refresh-data.yml 이 6시간마다 build-cycle-metrics.py 를 돌리고 assets/data 전체를 커밋하므로,
    workflow 파일을 건드리지 않아도 fire-etfs.json 이 함께 갱신된다.
  · 같은 실행이 짧은 시간에 겹치지 않도록, 최근 3시간 안에 갱신된 파일은 건너뛴다(--force 로 강제).
  · 직접 실행: python3 tools/build-fire-etfs.py [--force]

Usage: python3 tools/build-fire-etfs.py
"""
import calendar
import datetime as dt
import json
import os
import sys
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "data", "fire-etfs.json")
UA = {"User-Agent": "Mozilla/5.0 (compatible; btcyclelab-fire-etfs/1.0)"}
KST = dt.timezone(dt.timedelta(hours=9))
UTC = dt.timezone.utc
MIN_REFRESH_SEC = 3 * 3600
FX_URL = "https://open.er-api.com/v6/latest/USD"
FX_HISTORY_SYMBOL = "USDKRW=X"
CHART = "https://query1.finance.yahoo.com/v8/finance/chart/"

# ---------------------------------------------------------------------------
# 분류 (기존 cashflow.html 의 5버킷 id 를 그대로 유지: krcc / uscc / krhd / ushd / cash)
# ---------------------------------------------------------------------------
CATEGORIES = [
    {
        "id": "krcc", "name": "한국 커버드콜 ETF", "color": "#f7931a",
        "basis": "국내 상장 커버드콜 ETF 중 순자산·거래대금 상위 5종 (2026-12-24 기준)",
        "desc": "국내 증시에 상장돼 원화로 사는 커버드콜 ETF입니다. 옵션 프리미엄을 매달 분배금으로 주는 대신, 주가가 크게 올라도 상승분을 다 누리지 못합니다.",
    },
    {
        "id": "uscc", "name": "미국 커버드콜 ETF", "color": "#38bdf8",
        "basis": "미국 상장 커버드콜 ETF 중 순자산 상위 5종 (2026-12-24 기준)",
        "desc": "미국 증시에 상장된 커버드콜 ETF입니다. 달러로 사고, 원화 수령액은 원/달러 환율에 따라 달라집니다.",
    },
    {
        "id": "krhd", "name": "한국 고배당주", "color": "#22c55e",
        "basis": "국내 고배당 대형주 중 시가총액·인지도·거래량 상위 5종목",
        "desc": "국내 대형 고배당주입니다. 배당 시기가 회사마다 달라(분기·반기·연 1회) 월별 현금흐름이 들쭉날쭉할 수 있습니다.",
    },
    {
        "id": "ushd", "name": "미국 고배당·배당성장", "color": "#a78bfa",
        "basis": "미국 배당 ETF·리츠 중 순자산·인지도 상위 5종 (2026-12-24 기준)",
        "desc": "미국 대표 배당 ETF와 리츠입니다. 배당을 꾸준히 늘리는 '배당성장'과 배당수익률이 높은 '고배당'을 섞었습니다.",
    },
    {
        "id": "cash", "name": "단기 안전자산 / 현금", "color": "#94a3b8",
        "basis": "국내 파킹형(CD·KOFR) ETF 4종 + 미국 0~3개월 초단기 국채 ETF SGOV (2026-12-27 기준)",
        "desc": "CD·KOFR 금리를 따라가는 원화 파킹형 ETF 4종과 미국 만기 0~3개월 초단기 국채 ETF(SGOV)입니다. SGOV는 달러로 사고 매월 분배받으며, 원화 수령액은 원/달러 환율에 따라 달라집니다.",
    },
]

# ---------------------------------------------------------------------------
# 25종 카탈로그 — name 은 화면에 보여 줄 쉬운 이름, nameEn 은 공식 이름(영문/국문)
# size 는 순자산(AUM) 또는 규모 설명, fee 는 총보수, freq 는 분배 주기, note 는 한 줄 특징.
# ---------------------------------------------------------------------------
CATALOG = [
    # ---- krcc: 한국 커버드콜 ETF ----
    {"cat": "krcc", "ticker": "498400", "symbol": "498400.KS", "name": "KODEX 200타겟위클리커버드콜",
     "nameEn": "KODEX 200 Target Weekly Covered Call", "currency": "KRW", "freq": "월배당",
     "size": "약 5.1조 원", "fee": "0.39%", "note": "코스피200에 매주 콜옵션을 팔아 월 분배금을 주는 국내 최대 커버드콜"},
    {"cat": "krcc", "ticker": "486290", "symbol": "486290.KS", "name": "TIGER 미국나스닥100타겟데일리커버드콜",
     "nameEn": "TIGER US Nasdaq100 Target Daily Covered Call", "currency": "KRW", "freq": "월배당",
     "size": "약 2.4조 원", "fee": "0.25%", "note": "나스닥100에 매일 옵션을 팔아 연 15% 분배를 노리는 고분배 ETF"},
    {"cat": "krcc", "ticker": "472150", "symbol": "472150.KS", "name": "TIGER 배당커버드콜액티브",
     "nameEn": "TIGER Dividend Covered Call Active", "currency": "KRW", "freq": "월배당",
     "size": "약 2.4조 원", "fee": "0.50%", "note": "국내 고배당주를 골라 담고 콜옵션을 얹은 액티브 커버드콜"},
    {"cat": "krcc", "ticker": "441640", "symbol": "441640.KS", "name": "KODEX 미국배당커버드콜액티브",
     "nameEn": "KODEX US Dividend Covered Call Active", "currency": "KRW", "freq": "월배당",
     "size": "약 1.6조 원", "fee": "0.19%", "note": "미국 배당주에 콜옵션을 더해 안정적인 월 분배를 추구"},
    {"cat": "krcc", "ticker": "494300", "symbol": "494300.KS", "name": "KODEX 미국나스닥100데일리커버드콜OTM",
     "nameEn": "KODEX US Nasdaq100 Daily Covered Call OTM", "currency": "KRW", "freq": "월배당",
     "size": "약 0.9조 원", "fee": "0.25%", "note": "나스닥100 콜옵션을 외가격으로 팔아 상승 여지를 조금 남긴 ETF"},

    # ---- uscc: 미국 커버드콜 ETF ----
    {"cat": "uscc", "ticker": "JEPI", "symbol": "JEPI", "name": "JEPI · JP모건 미국 대형주 커버드콜",
     "nameEn": "JPMorgan Equity Premium Income ETF", "currency": "USD", "freq": "월배당",
     "size": "$46.2B", "fee": "0.35%", "note": "S&P500 대형주에 콜옵션을 더한 미국 1위 커버드콜 ETF"},
    {"cat": "uscc", "ticker": "JEPQ", "symbol": "JEPQ", "name": "JEPQ · JP모건 나스닥 커버드콜",
     "nameEn": "JPMorgan Nasdaq Equity Premium Income ETF", "currency": "USD", "freq": "월배당",
     "size": "$41.9B", "fee": "0.35%", "note": "나스닥100에 투자하며 매달 분배금을 주는 미국 2위 커버드콜"},
    {"cat": "uscc", "ticker": "QQQI", "symbol": "QQQI", "name": "QQQI · NEOS 나스닥100 하이인컴",
     "nameEn": "NEOS Nasdaq-100 High Income ETF", "currency": "USD", "freq": "월배당",
     "size": "$15.1B", "fee": "0.68%", "note": "나스닥100 콜옵션으로 세금 효율이 높은 월분배를 추구"},
    {"cat": "uscc", "ticker": "SPYI", "symbol": "SPYI", "name": "SPYI · NEOS S&P500 하이인컴",
     "nameEn": "NEOS S&P 500 High Income ETF", "currency": "USD", "freq": "월배당",
     "size": "$13.0B", "fee": "0.68%", "note": "S&P500 콜옵션에 외가격 매수 옵션을 더해 상승 여지를 남긴 ETF"},
    {"cat": "uscc", "ticker": "QYLD", "symbol": "QYLD", "name": "QYLD · 글로벌X 나스닥100 커버드콜",
     "nameEn": "Global X NASDAQ 100 Covered Call ETF", "currency": "USD", "freq": "월배당",
     "size": "$7.7B", "fee": "0.60%", "note": "나스닥100 전체에 콜옵션을 팔아온 오리지널 커버드콜 ETF"},

    # ---- krhd: 한국 고배당주 ----
    {"cat": "krhd", "ticker": "105560", "symbol": "105560.KS", "name": "KB금융",
     "nameEn": "KB Financial Group", "currency": "KRW", "freq": "분기배당",
     "size": "코스피 시가총액 상위 금융지주", "fee": "—", "note": "국내 대표 금융지주 — 분기 배당과 주주환원 확대"},
    {"cat": "krhd", "ticker": "055550", "symbol": "055550.KS", "name": "신한지주",
     "nameEn": "Shinhan Financial Group", "currency": "KRW", "freq": "분기배당",
     "size": "코스피 시가총액 상위 금융지주", "fee": "—", "note": "대형 금융지주 — 꾸준한 분기 배당, 거래량 상위"},
    {"cat": "krhd", "ticker": "000810", "symbol": "000810.KS", "name": "삼성화재",
     "nameEn": "Samsung Fire & Marine Insurance", "currency": "KRW", "freq": "연 1회",
     "size": "국내 최대 손해보험사", "fee": "—", "note": "국내 1위 손해보험사 — 탄탄한 자본, 연 1회 결산 배당"},
    {"cat": "krhd", "ticker": "033780", "symbol": "033780.KS", "name": "KT&G",
     "nameEn": "KT&G Corporation", "currency": "KRW", "freq": "반기배당",
     "size": "코스피 대형 배당주", "fee": "—", "note": "담배·홍삼의 현금창출력으로 반기 배당을 주는 배당주"},
    {"cat": "krhd", "ticker": "017670", "symbol": "017670.KS", "name": "SK텔레콤",
     "nameEn": "SK Telecom", "currency": "KRW", "freq": "분기배당",
     "size": "국내 통신 1위", "fee": "—", "note": "국내 통신 1위 — 분기 배당, AI 사업으로 전환 중"},

    # ---- ushd: 미국 고배당·배당성장 ----
    {"cat": "ushd", "ticker": "SCHD", "symbol": "SCHD", "name": "SCHD · 찰스슈왑 미국 배당주",
     "nameEn": "Schwab U.S. Dividend Equity ETF", "currency": "USD", "freq": "분기배당",
     "size": "$125B", "fee": "0.06%", "note": "배당 지속성·재무 건전성으로 고른 미국 배당주 100개"},
    {"cat": "ushd", "ticker": "VIG", "symbol": "VIG", "name": "VIG · 뱅가드 배당성장",
     "nameEn": "Vanguard Dividend Appreciation ETF", "currency": "USD", "freq": "분기배당",
     "size": "$115B", "fee": "0.04%", "note": "10년 넘게 배당을 늘려온 미국 기업 — 배당 성장의 대표주"},
    {"cat": "ushd", "ticker": "VYM", "symbol": "VYM", "name": "VYM · 뱅가드 고배당",
     "nameEn": "Vanguard High Dividend Yield ETF", "currency": "USD", "freq": "분기배당",
     "size": "$82B", "fee": "0.04%", "note": "배당수익률이 높은 미국 대형주 500여 개를 담은 고배당 ETF"},
    {"cat": "ushd", "ticker": "DGRO", "symbol": "DGRO", "name": "DGRO · iShares 코어 배당성장",
     "nameEn": "iShares Core Dividend Growth ETF", "currency": "USD", "freq": "분기배당",
     "size": "$45B", "fee": "0.08%", "note": "배당을 꾸준히 늘리는 미국 기업에 집중하는 배당성장 ETF"},
    {"cat": "ushd", "ticker": "O", "symbol": "O", "name": "O · 리얼티인컴",
     "nameEn": "Realty Income Corporation", "currency": "USD", "freq": "월배당",
     "size": "미국 대형 리츠", "fee": "—", "note": "미국 상업용 부동산 리츠 — 매월 배당을 주는 '월배당' 대표주"},

    # ---- cash: 단기 안전자산 / 현금 ----
    {"cat": "cash", "ticker": "459580", "symbol": "459580.KS", "name": "KODEX CD금리액티브(합성)",
     "nameEn": "KODEX CD Rate Active (Synthetic)", "currency": "KRW", "freq": "월배당",
     "size": "약 6.2조 원", "fee": "0.02%", "note": "CD 91일물 금리를 따라가는 국내 최대 파킹형 ETF, 매월 분배"},
    {"cat": "cash", "ticker": "423160", "symbol": "423160.KS", "name": "KODEX KOFR금리액티브(합성)",
     "nameEn": "KODEX KOFR Rate Active (Synthetic)", "currency": "KRW", "freq": "월배당",
     "size": "약 3.8조 원", "fee": "0.05%", "note": "하루짜리 국채담보 금리(KOFR)를 따라가는 파킹형 ETF, 매월 분배"},
    {"cat": "cash", "ticker": "SGOV", "symbol": "SGOV", "name": "SGOV · iShares 0-3개월 미국 국채",
     "nameEn": "iShares 0-3 Month Treasury Bond ETF", "currency": "USD", "freq": "월배당",
     "size": "$127.1B", "fee": "0.09%", "note": "미국 만기 0~3개월 초단기 국채 ETF — 매월 분배, 달러로 사서 원화 수령액은 환율에 따라 달라짐"},
    {"cat": "cash", "ticker": "481050", "symbol": "481050.KS", "name": "KODEX CD1년금리플러스액티브(합성)",
     "nameEn": "KODEX 1Y CD Rate Plus Active (Synthetic)", "currency": "KRW", "freq": "월배당",
     "size": "약 2.7조 원", "fee": "0.05%", "note": "1년물 CD 금리에 추가 수익을 더해 추구하는 파킹형 ETF, 매월 분배"},
    {"cat": "cash", "ticker": "449170", "symbol": "449170.KS", "name": "TIGER KOFR금리액티브(합성)",
     "nameEn": "TIGER KOFR Rate Active (Synthetic)", "currency": "KRW", "freq": "연 1회",
     "size": "약 2.3조 원", "fee": "0.03%", "note": "KOFR 금리를 따라가는 파킹형 ETF — 보수 0.03%, 분배는 연 1회"},
]

# 백테스팅 최장 구간(3년)과 시계열 시작 여유 — 일별 시계열은 3년 시작일 30일 전부터 저장한다.
MAX_PERIOD_MONTHS = 36
SERIES_PAD_DAYS = 30
FETCH_RANGE = "4y"


def _sub_months(d, n):
    """d 에서 n개월 전 같은 날(그 달에 없으면 말일). JS monthsBefore 와 같은 규칙."""
    total = d.year * 12 + (d.month - 1) - n
    ny, nm0 = divmod(total, 12)
    nm = nm0 + 1
    return dt.date(ny, nm, min(d.day, calendar.monthrange(ny, nm)[1]))


def _num(v, nd):
    """반올림 후 정수면 정수로(JSON 바이트 절약)."""
    r = round(float(v), nd)
    return int(r) if r == int(r) else r


# ---------------------------------------------------------------------------
# http
# ---------------------------------------------------------------------------
def _get_json(url, tries=3, timeout=30):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as exc:  # noqa: BLE001
            last = exc
            if i < tries - 1:
                time.sleep(1.5 * (i + 1))
    raise RuntimeError("GET failed: %s (%s)" % (url.split("?")[0], last))


def _date_utc(ts):
    return dt.datetime.fromtimestamp(int(ts), UTC).date()


# ---------------------------------------------------------------------------
# Yahoo chart
# ---------------------------------------------------------------------------
def fetch_symbol(symbol):
    """Yahoo chart(4년 일별 + 배당) → (prices, dividends).

    prices:     [(date, close)] — Yahoo close 는 액면분할이 이미 반영된 값이라 그대로 쓴다.
    dividends:  [(ex_date, amount)] — Yahoo amount 도 분할 반영 값, 최근 4년.
    """
    url = CHART + urllib.parse.quote(symbol) + "?range=%s&interval=1d&events=div" % FETCH_RANGE
    j = _get_json(url)
    res = ((j.get("chart") or {}).get("result") or [None])[0]
    if not res:
        raise RuntimeError("empty chart result for " + symbol)
    err = (j.get("chart") or {}).get("error")
    if err:
        raise RuntimeError("yahoo error for %s: %s" % (symbol, err))
    ts = res.get("timestamp") or []
    q = ((res.get("indicators") or {}).get("quote") or [{}])[0]
    closes = q.get("close") or []
    if not ts or not closes:
        raise RuntimeError("no prices for " + symbol)

    prices = []
    for t, c in zip(ts, closes):
        if c is None:
            continue
        prices.append((_date_utc(t), float(c)))
    if not prices:
        raise RuntimeError("no valid closes for " + symbol)

    divs = []
    for k, v in ((res.get("events") or {}).get("dividends") or {}).items():
        try:
            amt = float(v.get("amount") or 0)
            if amt > 0:
                divs.append((_date_utc(k), amt))
        except Exception:  # noqa: BLE001
            pass
    divs.sort()
    return prices, divs


def fetch_fx():
    """최신 달러/원 환율(open.er-api.com) + 일별 환율 이력(Yahoo USDKRW=X, 4년)."""
    latest = None
    source = None
    as_of = None
    try:
        j = _get_json(FX_URL, tries=2, timeout=20)
        rate = ((j.get("rates") or {}).get("KRW"))
        if rate and float(rate) > 500:
            latest = round(float(rate), 2)
            source = "open.er-api.com"
            as_of = str(j.get("time_last_update_utc") or "")
    except Exception as exc:  # noqa: BLE001
        print("  [fx] open.er-api failed:", exc)
    hist_prices, _ = fetch_symbol(FX_HISTORY_SYMBOL)
    hist = list(hist_prices)
    if latest is None and hist:
        latest = round(hist[-1][1], 2)
        source = "Yahoo USDKRW=X"
        as_of = hist[-1][0].isoformat()
    if latest is None:
        raise RuntimeError("no USD/KRW rate available")
    return {
        "usdkrw": latest,
        "asOf": as_of,
        "historyDate": hist[-1][0].isoformat() if hist else None,
        "source": source,
        "history": hist,  # [(date, rate)] — build() 에서 시계열 시작일부터 자른다
    }


# ---------------------------------------------------------------------------
# 조립
# ---------------------------------------------------------------------------
def build_item(meta, prices, divs, anchor_date, end_date, series_from):
    """카탈로그 메타 + Yahoo 시계열 → fire-etfs.json 종목 하나.

    prices 는 series_from(3년 시작일 30일 전) ~ end_date 만 남긴다. 3년보다 짧게 상장된
    종목은 데이터가 있는 첫 거래일부터만 실린다(가상 가격을 만들지 않는다).
    """
    cur = meta.get("currency")
    pnd = 2 if cur == "USD" else 1
    dnd = 4 if cur == "USD" else 2
    px = [(d, _num(c, pnd)) for d, c in prices if series_from <= d <= end_date]
    if not px:
        raise RuntimeError("no prices in series window")
    first_date, first_price = px[0]
    # 1년 전 앵커(최근 12개월 분배율 기준) — 상장이 앵커보다 늦으면 시리즈 첫 가격
    start_px = None
    for d, c in px:
        if d <= anchor_date:
            start_px = (d, c)
    if not start_px:
        start_px = px[0]
    end_date_eff, end_price = px[-1]

    # 최근 12개월(앵커 다음 날 ~ 종료일) 배당: 분배락일(ex-date) 기준
    ttm = [(d, a) for d, a in divs if anchor_date < d <= end_date_eff]
    ttm_sum = round(sum(a for _, a in ttm), 4)
    ttm_yield = round(ttm_sum / end_price * 100, 2) if end_price > 0 else 0.0

    series = [[d.isoformat(), c] for d, c in px]
    # 백테스트용 배당 이력은 시리즈 시작일부터 (기간 토글 3/6/12/24/36개월)
    div_hist = [[d.isoformat(), _num(a, dnd)] for d, a in divs
                if series_from <= d <= end_date_eff and a > 0]

    out = dict(meta)
    out.update({
        "price": _num(end_price, pnd),
        "priceDate": end_date_eff.isoformat(),
        "firstDate": first_date.isoformat(),
        "firstPrice": first_price,
        "startDate": start_px[0].isoformat(),
        "startPrice": start_px[1],
        "ttmDividend": _num(ttm_sum, dnd),
        "ttmYield": ttm_yield,
        "ttmCount": len(ttm),
        "lastDividend": _num(ttm[-1][1] if ttm else (divs[-1][1] if divs else 0), dnd),
        "dividends": div_hist,
        "prices": series,
        "stale": False,
    })
    return out, end_date_eff


def _load_old():
    try:
        with open(OUT, "r", encoding="utf-8") as fh:
            old = json.load(fh)
        if isinstance(old, dict) and isinstance(old.get("items"), dict):
            return old
    except Exception:  # noqa: BLE001
        pass
    return None


def _too_soon(old):
    try:
        t = dt.datetime.fromisoformat(old.get("updatedAt", ""))
        if t.tzinfo is None:
            t = t.replace(tzinfo=KST)
        return (dt.datetime.now(KST) - t).total_seconds() < MIN_REFRESH_SEC
    except Exception:  # noqa: BLE001
        return False


def build(force=False):
    """fire-etfs.json 생성. 반환: 요약 문자열."""
    old = _load_old()
    if old and not force and _too_soon(old):
        print("fire-etfs: recently updated (%s) — skip (use --force to rebuild)" % old.get("updatedAt"))
        return "skip"

    # 1) 환율
    fx = None
    try:
        fx = fetch_fx()
    except Exception as exc:  # noqa: BLE001
        print("  [fx] failed:", exc)
        if old:
            fx = old.get("fx")
            print("  [fx] keep previous fx:", (fx or {}).get("usdkrw"))
    if not fx:
        raise RuntimeError("fx unavailable and no previous value")

    # 2) 종목별 시세·배당
    fetched = {}
    errors = []
    for i, meta in enumerate(CATALOG):
        tk = meta["ticker"]
        try:
            prices, divs = fetch_symbol(meta["symbol"])
            fetched[tk] = (prices, divs)
            print("  ok  %-8s %d px, %d divs" % (tk, len(prices), len(divs)))
        except Exception as exc:  # noqa: BLE001
            errors.append((tk, str(exc)))
            print("  ERR %-8s %s" % (tk, exc))
        time.sleep(0.25)

    if not fetched:
        raise RuntimeError("all symbols failed: %s" % errors[:3])

    # 3) 공통 기준일 = 성공한 종목의 마지막 거래일 중 가장 최근 (대부분 2026-12-24)
    end_date = max(prices[-1][0] for prices, _ in fetched.values())
    try:
        anchor_date = end_date.replace(year=end_date.year - 1)  # 1년 전 같은 날 (TTM 분배율 기준)
    except ValueError:  # 2월 29일
        anchor_date = end_date.replace(year=end_date.year - 1, day=28)
    backtest_from = _sub_months(end_date, MAX_PERIOD_MONTHS)  # 3년 전 같은 날 (최장 백테스트 시작)
    series_from = backtest_from - dt.timedelta(days=SERIES_PAD_DAYS)  # 일별 시계열 시작 (3년 + 30일)

    # 환율 이력도 시계열 시작일부터만 남긴다 (3년 백테스트의 날짜별 환산용)
    fx_hist = fx.get("history") or []
    fx_hist = [h for h in fx_hist if str(h[0]) >= series_from.isoformat()]
    fx["history"] = [[str(h[0]), round(float(h[1]), 2)] for h in fx_hist]
    if fx_hist:
        fx["historyDate"] = str(fx_hist[-1][0])

    items = {}
    stale_n = 0
    for meta in CATALOG:
        tk = meta["ticker"]
        try:
            if tk in fetched:
                prices, divs = fetched[tk]
                item, _ = build_item(meta, prices, divs, anchor_date, end_date, series_from)
            else:
                raise RuntimeError("fetch failed")
        except Exception as exc:  # noqa: BLE001
            prev = (old or {}).get("items", {}).get(tk)
            if prev:
                item = dict(prev)
                item["stale"] = True
                item["staleSince"] = (old or {}).get("updatedAt")
                stale_n += 1
                print("  [stale] %s — keep previous data: %s" % (tk, exc))
            else:
                print("  [skip] %s — no data and no previous value: %s" % (tk, exc))
                continue
        items[tk] = item

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    # 분류별 순서(순위) — JS 객체 키는 숫자형 코드가 오름차순으로 재정렬되므로 순서를 따로 싣는다.
    cats_out = []
    for c in CATEGORIES:
        cc = dict(c)
        cc["items"] = [m["ticker"] for m in CATALOG if m["cat"] == c["id"]]
        cats_out.append(cc)
    for c in cats_out:
        for idx, tk in enumerate(c["items"]):
            if tk in items:
                items[tk]["rank"] = idx + 1

    # 4) 메타 — recent 1년(TTM) 앵커와 최장 3년 백테스트 시작일을 함께 싣는다.
    data = {
        "schema": 2,
        "updatedAt": dt.datetime.now(KST).replace(microsecond=0).isoformat(),
        "asOf": end_date.isoformat(),
        "anchor": anchor_date.isoformat(),
        "backtestFrom": backtest_from.isoformat(),
        "seriesFrom": series_from.isoformat(),
        "maxPeriodMonths": MAX_PERIOD_MONTHS,
        "windowLabel": "최근 3년 (%s ~ %s)" % (backtest_from.isoformat(), end_date.isoformat()),
        "source": {
            "prices": "Yahoo Finance chart API (일별 종가·배당, 분할 반영값)",
            "fx": fx.get("source"),
            "meta": "순자산·보수·특징: 2026-12-24 전후 공개 자료(운용사·ETF 정보 사이트)에서 확인",
            "note": "배당·분배금은 Yahoo Finance가 제공하는 분배락일(ex-date) 기준 내역이며 일부 누락이 있을 수 있습니다. 3년보다 짧게 상장된 종목은 실제 데이터가 있는 첫 거래일부터만 수록합니다.",
        },
        "fx": fx,
        "categories": cats_out,
        "items": items,
    }
    tmp = OUT + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, separators=(",", ":"))
    os.replace(tmp, OUT)

    # 5) 로그 요약
    size_kb = os.path.getsize(OUT) // 1024
    print("wrote %s (%d KB = %.1f KB) — %d items, %d stale, asOf %s, anchor %s, backtestFrom %s, seriesFrom %s, USD/KRW %.2f"
          % (OUT, size_kb, os.path.getsize(OUT) / 1024.0, len(items), stale_n, end_date, anchor_date, backtest_from, series_from, fx.get("usdkrw", 0)))
    for meta in CATALOG:
        it = items.get(meta["ticker"])
        if not it:
            continue
        r = (it["price"] / it["startPrice"] - 1) * 100 if it.get("startPrice") else 0
        late = " | 상장 %s (3년 미만 → 그 전 구간 데이터 없음)" % it["firstDate"] if it.get("firstDate", "") > backtest_from.isoformat() else ""
        print("  %-8s %-7s px %10.2f  ttmYield %6.2f%%  ttmCnt %2d  priceChg1y %+7.2f%%  px %d  %s%s%s"
              % (it["ticker"], it["cat"], it["price"], it["ttmYield"], it.get("ttmCount", 0),
                 r, len(it.get("prices", [])), it["name"][:26], (" [stale]" if it.get("stale") else ""), late))
    return "ok %d items (%d stale) asOf %s" % (len(items), stale_n, end_date)


if __name__ == "__main__":
    try:
        msg = build(force="--force" in sys.argv)
        print("fire-etfs:", msg)
    except Exception as exc:  # noqa: BLE001
        print("fire-etfs FAILED:", exc, file=sys.stderr)
        sys.exit(1)
