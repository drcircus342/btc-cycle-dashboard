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
  · Rainbow              log10(price) = a + b·log10(days since 2010-07-18), fitted on all
                         daily closes; band edges are fixed price/trend ratios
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

# price / log-trend ratio boundaries, low → high (9 bands)
BAND_EDGES = [0.35, 0.50, 0.65, 0.85, 1.15, 1.60, 2.40, 3.60]
BAND_LABELS = [
    "사상 최저 (파이어 세일)",
    "매수 구간",
    "저렴",
    "아직 저렴",
    "적정",
    "회복 국면",
    "과열 (FOMO)",
    "매도 고려",
    "역대 최고 과열",
]
BAND_LABELS_EN = [
    "Fire sale",
    "BUY!",
    "Accumulate",
    "Still cheap",
    "HODL",
    "Recovery",
    "FOMO",
    "Sell, seriously",
    "Maximum bubble",
]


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

    # ---- rainbow regression ----
    t0 = pts[0]["d"]
    X = [math.log10((x["d"] - t0).days + 1) for x in pts]
    Y = [math.log10(x["p"]) for x in pts]
    mx, my = sum(X) / n, sum(Y) / n
    b = sum((a - mx) * (c - my) for a, c in zip(X, Y)) / sum((a - mx) ** 2 for a in X)
    a = my - b * mx
    resid_sd = st.pstdev([c - (a + b * d) for d, c in zip(X, Y)])

    def trend(day):
        return 10 ** (a + b * math.log10((day - t0).days + 1))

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

    # ---- weekly sample (last day kept) ----
    idx = list(range(n - 1, -1, -7))[::-1]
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
        "trend": r(trend(last["d"]), 0),
        "ratioTrend": r(last["p"] / trend(last["d"]), 3),
        "band": next((i for i, e in enumerate(BAND_EDGES) if last["p"] / trend(last["d"]) < e), len(BAND_EDGES)),
        "daysSinceHalving": (last["d"] - h4).days,
        "daysToHalving": (NEXT_HALVING - last["d"]).days,
        "mvrvPeak": r(max(x["mv"] for x in pts), 3),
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
                "rainbow": "log10(가격) = a + b·log10(2010-07-18부터 경과일). 밴드는 추세 대비 가격 배수 구간",
                "cycle": "각 반감기 당일 가격을 1.0으로 두고 경과일별 가격 배수"
            },
            "notes": "MVRV·시가총액은 CoinMetrics Community API의 무료 제공 지표입니다. 레인보우 밴드는 블록체인센터 등 외부 차트의 고정 밴드가 아니라 이 사이트가 2010-07-18~현재 일별 종가로 직접 적합한 추세선과 배수 구간입니다."
        },
        "rainbow": {
            "t0": t0.isoformat(),
            "a": round(a, 6),
            "b": round(b, 6),
            "residSd": round(resid_sd, 4),
            "bandEdges": BAND_EDGES,
            "bands": BAND_LABELS,
            "bandsEn": BAND_LABELS_EN
        },
        "series": series,
        "cycles": cycles,
        "piCross": crosses,
        "now": now,
    }
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, separators=(",", ":"))
    print("wrote", OUT, os.path.getsize(OUT) // 1024, "KB", len(series["d"]), "weekly rows")
    print("now:", json.dumps(now, ensure_ascii=False))


if __name__ == "__main__":
    main()
