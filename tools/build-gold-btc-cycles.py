#!/usr/bin/env python3
"""
assets/data/gold-btc-cycles.json 생성 스크립트

입력 (둘 다 공개 데이터, 1회성 빌드)
  - 금: Yahoo Finance COMEX 금 선물 연속물 GC=F 일별 종가 (2011-01 ~ 현재)
        https://query1.finance.yahoo.com/v8/finance/chart/GC=F?period1=...&interval=1d
  - 비트코인: blockchain.com 시세 차트 API — 주요 거래소 평균 일별 가격 (2011~현재)
        https://api.blockchain.info/charts/market-price?timespan=all&format=json&sampled=false
        · 2027-01-01 기준 이 API 가 2026-12-09 에서 멈춰 있어(전 차트 공통), 그 이후 주봉 종가는
          같은 저장소의 assets/data/btc-history.json(Bitstamp BTC/USD 주봉, build-btc-history.py 가
          먼저 갱신)으로 이어 붙인다. 이 때 meta.btcSource 에 두 출처를 적는다.
  - 입력 원본 JSON(gc_daily.json, btc_bc.json)이 없으면 위 주소에서 받아 캐시에 저장한다.
  - refresh-data.yml (6시간마다) 에서 자동 실행된다. 실패하면 예외로 끝나고(기존 파일 유지) 워크플로는 계속된다.

출력 (assets/data/gold-btc-cycles.json)
  meta  : 출처·표본 규칙. gold/btc 는 [기준일, 종가(USD)] 주봉(주 마지막 거래일) 배열.
  cycles: 사이클별 구간(from·to), 금 고점(gp)·비트코인 고점(bp)의 날짜와 그날 종가, 시차 일수(days).
  · 고점 날짜는 확인된 역사 날짜를 그대로 쓰고, 가격은 같은 날 종가를 데이터에서 그대로 읽는다.
  · 고점일이 주봉 표본에 없으면 그 날짜를 표본에 따로 넣어 날짜와 값이 어긋나지 않게 한다.

사용:  python3 tools/build-gold-btc-cycles.py
"""
import json
import os
import sys
import time
import urllib.request
import datetime as dt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "tools", ".cache")
OUT = os.path.join(ROOT, "assets", "data", "gold-btc-cycles.json")
BTC_HISTORY = os.path.join(ROOT, "assets", "data", "btc-history.json")
# 2026-12-10: Chrome UA 를 주면 Yahoo Finance 가 429 를 준다. 짧은 UA 로 받는다.
UA = {"User-Agent": "Mozilla/5.0 (compatible; BitcycleLab/1.0)"}

GOLD_RECORD = "2026-01-29"   # 금 사상 최고(종가) — ① 진행 막대의 기준일
GOLD_URL = ("https://query1.finance.yahoo.com/v8/finance/chart/GC%3DF"
            "?period1=1293840000&period2={end}&interval=1d")
BTC_URL = "https://api.blockchain.info/charts/market-price?timespan=all&format=json&sampled=false"

# 사이클 구간과 고점 날짜 — 고점 날짜는 기존 페이지가 쓰던 확인된 역사 날짜 그대로
CYCLES = [
    {"id": "c2011", "label": "2011–13", "from": "2011-01-03", "to": "2014-04-30",
     "gp": "2011-09-06", "bp": "2013-12-04"},
    {"id": "c2016", "label": "2016–17", "from": "2015-07-06", "to": "2018-04-17",
     "gp": "2016-07-06", "bp": "2017-12-17"},
    {"id": "c2020", "label": "2020–21", "from": "2019-08-06", "to": "2022-03-10",
     "gp": "2020-08-06", "bp": "2021-11-10"},
    {"id": "c2024", "label": "2024–26", "from": "2024-01-02", "to": None,
     "gp": "2025-10-03", "bp": "2025-10-06"},
]


def fetch(url, cache_name):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, cache_name)
    if os.path.exists(path) and os.path.getsize(path) > 5000:
        return json.load(open(path, encoding="utf-8"))
    last_err = None
    for i in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            data = json.load(urllib.request.urlopen(req, timeout=120))
            with open(path, "w", encoding="utf-8") as fh:
                json.dump(data, fh)
            return data
        except Exception as e:  # noqa: BLE001
            last_err = e
            print("retry", cache_name, e, file=sys.stderr)
            time.sleep(3 * (i + 1))
    raise RuntimeError("fetch failed: %s (%s)" % (url, last_err))


def gold_daily():
    end = int(dt.datetime.now(dt.timezone.utc).timestamp()) + 86400
    raw = fetch(GOLD_URL.format(end=end), "gc_daily.json")
    r = raw["chart"]["result"][0]
    q = r["indicators"]["quote"][0]
    rows = []
    for t, c in zip(r["timestamp"], q["close"]):
        if c is None:
            continue
        rows.append((dt.datetime.fromtimestamp(t, dt.timezone.utc).date(), round(float(c), 2)))
    return rows


def btc_daily():
    raw = fetch(BTC_URL, "btc_bc.json")
    rows = []
    for v in raw["values"]:
        day = dt.datetime.fromtimestamp(v["x"], dt.timezone.utc).date()
        val = float(v["y"])
        if val <= 0:            # 2009~2010년 0값은 가격이 아니라 빈 기록
            continue
        rows.append((day, round(val, 2)))
    return rows


def weekly(rows):
    """ISO 주(월~일)의 마지막 거래일 종가만 남긴다."""
    out = {}
    order = []
    for day, val in rows:
        y, w, _ = day.isocalendar()
        key = (y, w)
        if key not in out:
            order.append(key)
        out[key] = (day, val)
    return [out[k] for k in order]


def lookup(rows, day):
    """day 이하 마지막 표본값(없으면 그 이후 첫 값)."""
    iso = day.isoformat()
    prev = None
    for d, v in rows:
        if d.isoformat() == iso:
            return v
        if d.isoformat() < iso:
            prev = v
        elif prev is not None:
            return prev
        else:
            return v
    return prev


def main():
    gold_d = gold_daily()
    btc_d = btc_daily()
    gold = weekly(gold_d)
    btc = weekly(btc_d)
    today = dt.date.today()

    # 고점 날짜를 표본에 넣어 날짜와 값이 정확히 맞게 한다
    def ensure(rows, day):
        iso = day.isoformat()
        for d, _ in rows:
            if d.isoformat() == iso:
                return
    gset = {d.isoformat() for d, _ in gold}
    bset = {d.isoformat() for d, _ in btc}

    cycles = []
    extra_gold, extra_btc = [], []
    for c in CYCLES:
        gpd = dt.date.fromisoformat(c["gp"])
        bpd = dt.date.fromisoformat(c["bp"])
        gpx = lookup(gold_d, gpd)
        bpx = lookup(btc_d, bpd)
        # 정확한 날짜 값이 필요하므로 일별 원본에서 그 날(또는 직전 거래일) 종가를 다시 확인
        cycles.append({
            "id": c["id"], "label": c["label"], "from": c["from"], "open": c["to"] is None,
            "to": c["to"] or today.isoformat(),
            "gp": {"d": c["gp"], "usd": gpx}, "bp": {"d": c["bp"], "usd": bpx},
            "days": (bpd - gpd).days,
        })
        if c["gp"] not in gset:
            extra_gold.append((gpd, gpx))
        if c["bp"] not in bset:
            extra_btc.append((bpd, bpx))

    # 금 사상 최고일(진행 기준일)도 표본에 넣어 마커가 곡선 위에 정확히 놓이게 한다
    ghd = dt.date.fromisoformat(GOLD_RECORD)
    if GOLD_RECORD not in gset:
        extra_gold.append((ghd, lookup(gold_d, ghd)))

    gold = sorted(gold + extra_gold)
    btc = sorted(btc + extra_btc)
    # 같은 날짜 중복 제거
    gold = list({d.isoformat(): (d, v) for d, v in gold}.values())
    btc = list({d.isoformat(): (d, v) for d, v in btc}.values())
    gold.sort(key=lambda r: r[0])
    btc.sort(key=lambda r: r[0])

    # blockchain.com 시세 차트 API 가 최근 날짜에서 멈춘 경우(2026-12-09 이후 갱신 없음),
    # 그 이후 주봉 종가는 사이트의 주봉 BTC 자료(btc-history.json — Bitstamp BTC/USD)로 잇는다.
    #   · 과거 이력은 blockchain.com 원본을 그대로 보존한다(고점 값 123,519 등이 페이지 기본값과 연결).
    #   · btc-history.json 은 같은 실행에서 tools/build-btc-history.py 가 먼저 갱신한다.
    btc_source = "주요 거래소 평균 일별 가격 — blockchain.com"
    last_bc = btc[-1][0]
    added = 0
    if os.path.exists(BTC_HISTORY):
        hist = json.load(open(BTC_HISTORY, encoding="utf-8"))
        for w in hist.get("weeks", []):
            try:
                wd = dt.date.fromisoformat(w["w"])
                wc = round(float(w["c"]), 2)
            except (KeyError, TypeError, ValueError):
                continue
            if wd > last_bc:
                btc.append((wd, wc))
                added += 1
        if added:
            btc.sort(key=lambda r: r[0])
            btc_source = ("주요 거래소 평균 일별 가격 — blockchain.com (%s까지) + "
                          "Bitstamp BTC/USD 주봉 종가 — btc-history.json (그 이후)" % last_bc.isoformat())
        print("btc tail from btc-history.json:", added, "points | blockchain.com last:", last_bc.isoformat(),
              "→ btc last:", btc[-1][0].isoformat())
    else:
        print("warning: btc-history.json 없음 — blockchain.com 이력까지만 기록", file=sys.stderr)

    out = {
        "meta": {
            "title": "금·비트코인 사이클별 가격 곡선",
            "goldSource": "COMEX 금 선물 연속물(GC=F) 일별 종가 — Yahoo Finance",
            "goldSourceUrl": "https://finance.yahoo.com/quote/GC%3DF",
            "btcSource": btc_source,
            "btcSourceUrl": "https://api.blockchain.info/charts/market-price",
            "sampling": "ISO 주(월~일)의 마지막 거래일 종가 + 각 사이클 고점일. 값은 USD.",
            "fetchedAt": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "goldRange": [gold[0][0].isoformat(), gold[-1][0].isoformat()],
            "btcRange": [btc[0][0].isoformat(), btc[-1][0].isoformat()],
            "note": "고점 가격은 그 고점일의 일별 종가입니다(당일 장중 최고가는 이보다 높습니다).",
        },
        "cycles": cycles,
        "gold": [[d.isoformat(), v] for d, v in gold],
        "btc": [[d.isoformat(), v] for d, v in btc],
    }
    payload = json.dumps(out, ensure_ascii=False, separators=(",", ":"))
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(payload)
    print("wrote", OUT, len(payload), "bytes |", len(gold), "gold pts", len(btc), "btc pts")
    for c in cycles:
        print(" ", c["id"], c["label"], c["from"], "→", c["to"], "| gold", c["gp"]["d"], c["gp"]["usd"],
              "| btc", c["bp"]["d"], c["bp"]["usd"], "|", c["days"], "days")


if __name__ == "__main__":
    main()
