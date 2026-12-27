#!/usr/bin/env python3
"""Build assets/data/cycle-metrics.json — the data behind the cycle dashboard.

Input : tools/.cache/cycle-raw.json (CoinMetrics Community, see fetch-cycle-metrics.py)
Output: assets/data/cycle-metrics.json

What is computed (all from daily CoinMetrics data, then sampled once a week):
  · price                CapMrktCurUSD / SplyCur is not needed; PriceUSD is used directly
  · 200-day SMA          Mayer Multiple = price / 200-day SMA
  · 200-week MA (1,400일) and 4-year SMA (1,458일) and price / each
  · Pi Cycle             111-day SMA and 2 × 350-day SMA, with historical cross dates
  · MVRV                 CapMVRVCur (CoinMetrics). Realized cap = market cap / MVRV
  · MVRV Z-Score         (market cap − realized cap) / stdev(market cap up to that day)
                         — expanding-window stdev, the standard Glassnode definition, which
                         reproduces the well-known history (2015 −0.6, 2018 −0.5, 2022 −0.3)
                         The chart gets the daily track (zDaily) so cycle-bottom dips are not
                         lost between weekly samples, plus each cycle's lowest day (zLows).
  · NUPL                 1 − (1 / MVRV) from the same CapMVRVCur — no extra API call
  · Puell Multiple       latest miners' revenue (blockchain.info, USD/day) ÷ mean of the
                         previous 365 days; needs extras.minersRevenue in the raw cache
  · Funding (8h, %)      OKX public BTC-USDT-SWAP funding rate × 100 (extras.fundingRate)
  · Power-law rainbow    log10(price) = a + b·log10(days since 2009-01-03 genesis), fitted on
                         all daily closes; the seven band edges are the same model moved
                         ±9/27/45/63/81 months in time (band = time shift, not a price multiple)
  · Cycle tracks         price divided by the price on each halving day, by days since it

Usage: python3 tools/build-cycle-metrics.py
"""
import datetime as dt
import json
import math
import os
import statistics as st

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "tools", ".cache", "cycle-raw.json")
OUT = os.path.join(ROOT, "assets", "data", "cycle-metrics.json")

HALVINGS = [
    ("2012-11-28", "1차"),
    ("2016-07-09", "2차"),
    ("2020-05-11", "3차"),
    ("2024-04-20", "4차"),
]
NEXT_HALVING = dt.date(2028, 5, 16)

GENESIS = dt.date(2009, 1, 3)

# Power-law rainbow: every band edge is the model price moved in time.
#   Low            = model(d − 27 months)
#   Purple top     = model(d −  9 months)
#   Blue top       = model(d +  9 months)
#   Green top      = model(d + 27 months)
#   Yellow top     = model(d + 45 months)
#   Orange top     = model(d + 63 months)
#   Red top        = model(d + 81 months)
BAND_MONTHS = [-9, 9, 27, 45, 63, 81]
LOW_MONTHS = -27
MONTH_DAYS = 30.4375
BAND_LABELS = ["퍼플", "블루", "그린", "옐로", "오렌지", "레드"]
BAND_LABELS_EN = ["Purple", "Blue", "Green", "Yellow", "Orange", "Red"]


def sma(src, k, i):
    if i + 1 < k:
        return None
    return sum(src[i + 1 - k:i + 1]) / k


def main():
    raw = json.load(open(RAW, encoding="utf-8"))
    pts = []
    for r in raw["rows"]:
        if not r.get("PriceUSD") or not r.get("CapMrktCurUSD") or not r.get("CapMVRVCur"):
            continue
        pts.append({
            "d": dt.date.fromisoformat(r["time"][:10]),
            "p": float(r["PriceUSD"]),
            "mc": float(r["CapMrktCurUSD"]),
            "mv": float(r["CapMVRVCur"]),
        })
    pts.sort(key=lambda x: x["d"])
    price = [x["p"] for x in pts]
    mcap = [x["mc"] for x in pts]
    n = len(pts)

    # ---- MVRV Z-Score: expanding stdev of market cap ----
    z = []
    for i, x in enumerate(pts):
        if i < 30:
            z.append(None)
            continue
        sd = st.pstdev(mcap[:i + 1])
        realized = x["mc"] / x["mv"]
        z.append((x["mc"] - realized) / sd if sd > 0 else None)

    # ---- cycle-bottom pins: the lowest daily Z inside each halving cycle ----
    # window = [halving day, next halving day) so the 2015 low belongs to the 2012 cycle
    zd_dates = [x["d"] for i, x in enumerate(pts) if z[i] is not None]
    z_contiguous = all((zd_dates[k + 1] - zd_dates[k]).days == 1 for k in range(len(zd_dates) - 1))
    z_lows = []
    for ci, (hdate, _label) in enumerate(HALVINGS):
        start = dt.date.fromisoformat(hdate)
        end = dt.date.fromisoformat(HALVINGS[ci + 1][0]) if ci + 1 < len(HALVINGS) else dt.date.max
        best = None
        for i, x in enumerate(pts):
            if z[i] is None or not (start <= x["d"] < end):
                continue
            if best is None or z[i] < best[1]:
                best = (x["d"], z[i])
        if best:
            z_lows.append({"d": best[0].isoformat(), "z": round(best[1], 2)})

    def days_from_genesis(day):
        return (day - GENESIS).days + 1

    def months_later(day, months):
        """모델을 months개월만큼 시간 이동한 지점의 가격(일수 기준으로 환산)."""
        return 10 ** (a + b * math.log10(days_from_genesis(day) + months * MONTH_DAYS))

    # ---- power-law regression (x = log10 days since genesis, y = log10 price) ----
    t0 = pts[0]["d"]
    X = [math.log10(days_from_genesis(x["d"])) for x in pts]
    Y = [math.log10(x["p"]) for x in pts]
    mx, my = sum(X) / n, sum(Y) / n
    b = sum((a - mx) * (c - my) for a, c in zip(X, Y)) / sum((a - mx) ** 2 for a in X)
    a = my - b * mx
    resid_sd = st.pstdev([c - (a + b * d) for d, c in zip(X, Y)])
    resid = [c - (a + b * d) for d, c in zip(X, Y)]

    def trend(day):
        return 10 ** (a + b * math.log10(days_from_genesis(day)))

    # ---- Pi cycle crosses ----
    crosses = []
    prev = None
    for i in range(n):
        s111, s350 = sma(price, 111, i), sma(price, 350, i)
        if s111 is None or s350 is None:
            continue
        cur = s111 - 2 * s350
        if prev is not None and prev <= 0 < cur:
            crosses.append({"d": pts[i]["d"].isoformat(), "type": "up"})
        if prev is not None and prev >= 0 > cur:
            crosses.append({"d": pts[i]["d"].isoformat(), "type": "down"})
        prev = cur

    # ---- weekly sample (fixed weekday anchor: the latest Monday in the data) ----
    # 끝날짜(오늘)에 앵커를 두면 데이터가 하루 길어질 때마다 주봉 표본 요일이 한 칸씩 밀려
    # 백테스트·차트 수치가 매일 바뀐다. 요일을 월요일(UTC)로 고정해 주봉 표본을 안정화한다.
    anchor_back = (pts[-1]["d"].weekday() - 0) % 7
    end_i = max(0, n - 1 - anchor_back)
    idx = list(range(end_i, -1, -7))[::-1]
    if 0 not in idx:
        idx.insert(0, 0)

    def r(v, dp=2):
        return None if v is None else round(v, dp)

    series = {
        "d": [pts[i]["d"].isoformat() for i in idx],
        "p": [r(price[i], 2 if price[i] >= 1 else 4) for i in idx],
        "ma200": [r(sma(price, 200, i)) for i in idx],
        "ma1400": [r(sma(price, 1400, i)) for i in idx],
        "sma1458": [r(sma(price, 1458, i)) for i in idx],
        "pi111": [r(sma(price, 111, i)) for i in idx],
        "pi350x2": [r(2 * sma(price, 350, i)) if sma(price, 350, i) else None for i in idx],
        "mayer": [r(price[i] / sma(price, 200, i), 3) if sma(price, 200, i) else None for i in idx],
        "mvrv": [r(pts[i]["mv"], 3) for i in idx],
        "z": [r(z[i], 2) for i in idx],
    }

    # ---- cycle tracks: price / price on halving day, weekly ----
    cycles = []
    for ci, (hdate, label) in enumerate(HALVINGS):
        hd = dt.date.fromisoformat(hdate)
        base_idx = next((i for i, x in enumerate(pts) if x["d"] >= hd), None)
        if base_idx is None:
            continue
        # 다음 반감기 전날까지만 그린다(마지막 사이클은 오늘까지)
        end = dt.date.fromisoformat(HALVINGS[ci + 1][0]) if ci + 1 < len(HALVINGS) else pts[-1]["d"]
        base = pts[base_idx]["p"]
        days, mult = [], []
        for i in range(base_idx, n, 7):
            if pts[i]["d"] >= end:
                break
            days.append((pts[i]["d"] - hd).days)
            mult.append(round(pts[i]["p"] / base, 3))
        cycles.append({"h": hdate, "label": label, "base": r(base, 2), "end": end.isoformat(), "d": days, "v": mult})

    last = pts[-1]
    h4 = dt.date.fromisoformat(HALVINGS[-1][0])
    ma1400 = sma(price, 1400, n - 1)

    # ---- NUPL: 1 − 1/MVRV (같은 MVRV 비율에서 바로 나온다) ----
    nupl = r(1 - 1 / last["mv"], 3) if last["mv"] else None

    # ---- Puell Multiple: 최신 채굴자 수익 ÷ 직전 365일 평균 ----
    extras = raw.get("extras") or {}
    mr = extras.get("minersRevenue") or {}
    mr_vals = [p["y"] for p in mr.get("values", []) if p.get("y")]
    puell = puell_date = mr_now = puell_avg = None
    if len(mr_vals) >= 366:
        puell_avg = sum(mr_vals[-366:-1]) / 365
        if puell_avg > 0:
            puell = r(mr_vals[-1] / puell_avg, 3)
            mr_now = r(mr_vals[-1], 0)
            puell_date = dt.datetime.fromtimestamp(
                mr["values"][-1]["x"], dt.timezone.utc).date().isoformat()

    # ---- 선물 펀딩비(8시간, %) ----
    fr = extras.get("fundingRate") or {}
    funding_pct = r(fr.get("ratePct"), 4) if fr.get("ratePct") is not None else None

    now = {
        "date": last["d"].isoformat(),
        "price": r(last["p"], 2),
        "ma200": r(sma(price, 200, n - 1)),
        "ma1400": r(ma1400),
        "sma1458": r(sma(price, 1458, n - 1)),
        "mayer": r(last["p"] / sma(price, 200, n - 1), 3),
        "ratio200w": r(last["p"] / ma1400, 3),
        "ratio1458": r(last["p"] / sma(price, 1458, n - 1), 3),
        "pi111": r(sma(price, 111, n - 1)),
        "pi350x2": r(2 * sma(price, 350, n - 1)),
        "piSpread": r((sma(price, 111, n - 1) / (2 * sma(price, 350, n - 1)) - 1) * 100, 1),
        "mvrv": r(last["mv"], 3),
        "z": r(z[-1], 2),
        "nupl": nupl,
        "puell": puell,
        "puellDate": puell_date,
        "puellAvg365": puell_avg,
        "minersRevenueUsd": mr_now,
        "fundingRatePct": funding_pct,
        "fundingAt": fr.get("fundingTime"),
        "trend": r(trend(last["d"]), 0),
        "model": r(trend(last["d"]), 0),
        "low": r(months_later(last["d"], LOW_MONTHS), 0),
        "ratioTrend": r(last["p"] / trend(last["d"]), 3),
        "ratioLow": r(last["p"] / months_later(last["d"], LOW_MONTHS), 3),
        "band": (-1 if last["p"] < months_later(last["d"], LOW_MONTHS) else
                 next((i for i, m in enumerate(BAND_MONTHS) if last["p"] < months_later(last["d"], m)), len(BAND_MONTHS))),
        "daysSinceHalving": (last["d"] - h4).days,
        "daysToHalving": (NEXT_HALVING - last["d"]).days,
        "mvrvPeak": r(max(x["mv"] for x in pts), 3),
    }

    # ---- 한 달 전(30일 전) 같은 지표 — 6개 신호등 카드의 '한 달 전 대비' 변화량 ----
    m1_target = last["d"] - dt.timedelta(days=30)
    m1_idx = min(range(n), key=lambda i: abs((pts[i]["d"] - m1_target).days))
    m1 = pts[m1_idx]
    m1_350 = sma(price, 350, m1_idx)
    m1_low = months_later(m1["d"], LOW_MONTHS)
    month_ago = {
        "date": m1["d"].isoformat(),
        "daysAgo": (last["d"] - m1["d"]).days,
        "price": r(m1["p"], 2),
        "ratioTrend": r(m1["p"] / trend(m1["d"]), 3),
        "ratio200w": r(m1["p"] / sma(price, 1400, m1_idx), 3),
        "mayer": r(m1["p"] / sma(price, 200, m1_idx), 3),
        "z": r(z[m1_idx], 2),
        "piSpread": r((sma(price, 111, m1_idx) / (2 * m1_350) - 1) * 100, 1) if m1_350 else None,
        "ratioLow": r(m1["p"] / m1_low, 3),
        # 그날의 파워법칙 밴드 — now.band와 같은 계산식(지지선 아래 = -1).
        "band": (-1 if m1["p"] < m1_low else
                 next((i for i, bm in enumerate(BAND_MONTHS) if m1["p"] < months_later(m1["d"], bm)), len(BAND_MONTHS))),
    }

    out = {
        "meta": {
            "title": "비트코인 사이클 지표 (레인보우·200주선·Mayer·MVRV Z·파이 사이클)",
            "source": "CoinMetrics Community API",
            "sourceUrl": "https://community-api.coinmetrics.io/v4/timeseries/asset-metrics",
            "metrics": ["PriceUSD", "CapMrktCurUSD", "CapMVRVCur"],
            "fetchedAt": raw.get("fetchedAt"),
            "firstDate": pts[0]["d"].isoformat(),
            "lastDate": last["d"].isoformat(),
            "rows": n,
            "sample": "일별 종가로 계산한 뒤 7일 간격(마지막 날 포함)으로 표본화",
            "formulas": {
                "mayer": "가격 ÷ 200일 단순이동평균",
                "ma200w": "200주(1,400일) 단순이동평균, 4년선은 1,458일 단순이동평균",
                "pi": "111일 단순이동평균과 350일 단순이동평균 × 2의 교차(위로 교차 = 고점 신호)",
                "mvrv": "시가총액 ÷ 실현시가총액. 실현시총은 CoinMetrics CapMVRVCur에서 시총 ÷ MVRV로 산출",
                "z": "(시가총액 − 실현시가총액) ÷ 해당일까지 전체 일별 시가총액의 표준편차(확장 창)",
                "rainbow": "log10(가격) = a + b·log10(제네시스부터 경과일). 밴드 경계는 같은 모델을 시간축으로 ±9·27·45·63·81개월 옮긴 가격",
                "rainbowBand": "Low = 모델(−27개월), 퍼플 상단 = 모델(−9개월), 블루 +9, 그린 +27, 옐로 +45, 오렌지 +63, 레드 +81개월",
                "cycle": "각 반감기 당일 가격을 1.0으로 두고 경과일별 가격 배수",
                "nupl": "1 − (1 ÷ MVRV). MVRV는 같은 CoinMetrics CapMVRVCur 값",
                "puell": "최신 채굴자 수익(USD/일) ÷ 직전 365일 평균. blockchain.info miners-revenue",
                "funding": "OKX BTC-USDT-SWAP 8시간 펀딩비 × 100 (%). 양수면 롱이 숏에게 지불"
            },
            "extraSources": {
                "minersRevenue": mr.get("source"),
                "fundingRate": fr.get("source")
            },
            "notes": "MVRV·시가총액은 CoinMetrics Community API의 무료 제공 지표입니다. 파워법칙 레인보우의 회귀선·밴드는 외부 차트를 옮겨 온 값이 아니라 이 사이트가 2009-01-03 제네시스부터의 경과일과 2010-07-18~현재 일별 종가로 직접 적합한 모델과 시간 이동 구간입니다."
        },
        "rainbow": {
            "genesis": GENESIS.isoformat(),
            "t0": t0.isoformat(),
            "a": round(a, 6),
            "b": round(b, 6),
            "residSd": round(resid_sd, 4),
            "residMin": round(min(resid), 4),
            "residMax": round(max(resid), 4),
            "lowMonths": LOW_MONTHS,
            "bandMonths": BAND_MONTHS,
            "monthDays": MONTH_DAYS,
            "xStart": "2013-01-01",
            "xEnd": "2030-12-31",
            "bands": BAND_LABELS,
            "bandsEn": BAND_LABELS_EN
        },
        "series": series,
        "zDaily": {
            # 날짜는 연속 일별이면 start + v로, 아니면 날짜 배열을 함께 싣는다.
            "start": zd_dates[0].isoformat(),
            "v": [round(z[i], 2) for i in range(n) if z[i] is not None],
        } if z_contiguous else {
            "d": [x.isoformat() for x in zd_dates],
            "v": [round(z[i], 2) for i in range(n) if z[i] is not None],
        },
        "zLows": z_lows,
        "cycles": cycles,
        "piCross": crosses,
        "now": now,
        "monthAgo": month_ago,
    }
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, separators=(",", ":"))
    print("wrote", OUT, os.path.getsize(OUT) // 1024, "KB", len(series["d"]), "weekly rows")
    print("now:", json.dumps(now, ensure_ascii=False))
    print("monthAgo:", json.dumps(month_ago, ensure_ascii=False))

    # ---- 실시간 수급 3종(코인베이스·김치 프리미엄·현물 ETF 순유입) ----
    # 같은 실행에서 tools/build-flow-metrics.py 를 돌려 assets/data/flow-metrics.json 을 만든다.
    # GitHub Actions(refresh-data.yml)는 이 파일만 실행하므로 수급 데이터도 6시간마다 함께 갱신된다.
    # 실패해도 사이클 지표 빌드는 그대로 끝나고, flow-metrics.json 은 직전 값이 남는다.
    try:
        import importlib.util
        flow_py = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build-flow-metrics.py")
        spec = importlib.util.spec_from_file_location("build_flow_metrics", flow_py)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        print("flow:", mod.build())
    except Exception as exc:  # noqa: BLE001
        print("flow metrics skipped:", exc)

    # ---- FIRE 계산기 ETF·종목 25종 (2026-12-27) ----
    # 같은 실행에서 tools/build-fire-etfs.py 를 돌려 assets/data/fire-etfs.json 을 새로 만든다.
    # refresh-data.yml 은 이 스크립트만 실행하므로 workflow 파일을 고치지 않아도
    # 6시간마다 ETF 25종 시세·배당·환율이 함께 갱신된다(최근 3시간 안에 갱신됐으면 건너뜀).
    # 실패해도 사이클 지표 빌드는 그대로 끝나고, fire-etfs.json 은 직전 값이 남는다.
    try:
        import importlib.util
        fire_py = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build-fire-etfs.py")
        spec = importlib.util.spec_from_file_location("build_fire_etfs", fire_py)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        print("fire-etfs:", mod.build())
    except Exception as exc:  # noqa: BLE001
        print("fire-etfs skipped:", exc)


if __name__ == "__main__":
    main()
