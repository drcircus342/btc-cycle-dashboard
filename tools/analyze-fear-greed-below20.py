#!/usr/bin/env python3
"""공포·탐욕 지수 20 이하 매수 백테스트 — guides/fear-greed-below-20-backtest.html 재현 스크립트.

원천 데이터
  - 공포·탐욕 지수: alternative.me 공개 API (https://api.alternative.me/fng/?limit=0&format=json)
    일별 값, 2018-02-01부터. 값이 없는 날(API 공백)은 그냥 없는 날로 둔다.
  - 비트코인 가격: CoinMetrics Community API PriceUSD 일별(UTC일) 값
    (https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?assets=btc&metrics=PriceUSD&frequency=1d)

규칙
  - D일 지수 ≤ 20 → D일 PriceUSD 종가에 매수한 것으로 가정.
    (지수 값은 D일 00:00 UTC에 발표되므로 D일 종가보다 먼저 알 수 있다 — 미래 정보 없음.)
  - 수익률 = (D+H일 종가 ÷ D일 종가 − 1) × 100, H = 30/90/180/365 캘린더일(첫 거래일이 H일 이상 지난 날).
  - 기준선 = 같은 기간의 모든 날(지수와 가격이 모두 있는 날)에서 같은 방식으로 계산.
  - 365일 창이 아직 끝나지 않은 최근 신호는 그 구간의 표본에서 빠진다.

사용:
    python3 tools/analyze-fear-greed-below20.py            # API 조회 후 표 출력
    python3 tools/analyze-fear-greed-below20.py --json out.json
"""
from __future__ import annotations

import argparse
import bisect
import datetime as dt
import json
import statistics as st
import time
import urllib.request
from collections import Counter

FNG_URL = "https://api.alternative.me/fng/?limit=0&format=json"
CM_URL = (
    "https://community-api.coinmetrics.io/v4/timeseries/asset-metrics"
    "?assets=btc&metrics=PriceUSD&start_time=2018-01-01&frequency=1d&page_size=10000"
)
THRESHOLD = 20
UA = {"User-Agent": "Mozilla/5.0 (bitcyclelab backtest script)"}


def get_json(url: str):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def load_data(cache_dir: str | None = None):
    if cache_dir:
        import os

        fp = os.path.join(cache_dir, "fng.json")
        pp = os.path.join(cache_dir, "price_daily.json")
        if os.path.exists(fp) and os.path.exists(pp):
            fng_raw = json.load(open(fp))["data"]
            rows = json.load(open(pp))
            return fng_raw, rows
    fng_raw = get_json(FNG_URL)["data"]
    rows, url = [], CM_URL
    while url:
        j = get_json(url)
        rows += j["data"]
        url = j.get("next_page_url")
        if url:
            time.sleep(0.5)
    return fng_raw, rows


def pct(v: list[float], q: float) -> float:
    v = sorted(v)
    k = (len(v) - 1) * q
    f = int(k)
    c = min(f + 1, len(v) - 1)
    return v[f] + (v[c] - v[f]) * (k - f)


def summarize(v: list[float]):
    if not v:
        return None
    return {
        "n": len(v),
        "mean": round(st.mean(v), 1),
        "med": round(pct(v, 0.5), 1),
        "p25": round(pct(v, 0.25), 1),
        "p75": round(pct(v, 0.75), 1),
        "mn": round(min(v), 1),
        "mx": round(max(v), 1),
        "win": round(sum(x > 0 for x in v) / len(v) * 100, 1),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=None, help="fng.json·price_daily.json이 있는 폴더")
    ap.add_argument("--json", default=None, help="계산 결과를 저장할 JSON 경로")
    args = ap.parse_args()

    fng_raw, rows = load_data(args.cache)
    fng = {
        dt.datetime.fromtimestamp(int(x["timestamp"]), dt.UTC).date().isoformat(): int(x["value"])
        for x in fng_raw
    }
    price = {r["time"][:10]: float(r["PriceUSD"]) for r in rows}
    alld = sorted(set(fng) & set(price))
    idx = {d: i for i, d in enumerate(alld)}

    def fwd(d: str, h: int):
        tgt = (dt.date.fromisoformat(d) + dt.timedelta(days=h)).isoformat()
        j = bisect.bisect_left(alld, tgt)
        if j >= len(alld):
            return None
        return (price[alld[j]] / price[d] - 1) * 100

    def table(pool):
        return {h: summarize([x for x in (fwd(d, h) for d in pool) if x is not None]) for h in (30, 90, 180, 365)}

    out: dict = {}
    out["data"] = {
        "fng_first": min(fng), "fng_last": max(fng), "fng_days": len(fng),
        "price_first": min(price), "price_last": max(price), "aligned_days": len(alld),
        "fng_today": fng.get(max(fng)), "price_last_val": round(price[max(price)], 2),
    }
    sig = [d for d in alld if fng[d] <= THRESHOLD]
    out["signal_days"] = len(sig)
    out["first_signal"] = sig[0]
    out["last_signal"] = sig[-1]
    out["by_year"] = dict(sorted(Counter(d[:4] for d in sig).items()))
    out["fng_le20"] = table(sig)
    out["baseline_all_days"] = table(alld)
    for th in (10, 15, 25):
        pool = [d for d in alld if fng[d] <= th]
        out[f"fng_le{th}_days"] = len(pool)
        out[f"fng_le{th}"] = table(pool)
    out["fng_le20_ex2020"] = table([d for d in sig if not d.startswith("2020")])
    out["baseline_ex2020"] = table([d for d in alld if not d.startswith("2020")])

    # 신호 뒤 추가 하락·상승 (365일 창이 거의 다 찬 경우만: 관측 300일 이상)
    dd, dd30, up, dslow = [], [], [], []
    for d in sig:
        i = idx[d]
        base = dt.date.fromisoformat(d)
        w = [x for x in alld[i + 1:] if (dt.date.fromisoformat(x) - base).days <= 365]
        if len(w) >= 300:
            dd.append((min(price[x] for x in w) / price[d] - 1) * 100)
            lo = min(w, key=lambda x: price[x])
            dslow.append((dt.date.fromisoformat(lo) - base).days)
            up.append((max(price[x] for x in w) / price[d] - 1) * 100)
        w30 = [x for x in alld[i + 1:] if (dt.date.fromisoformat(x) - base).days <= 30]
        if len(w30) >= 25:
            dd30.append((min(price[x] for x in w30) / price[d] - 1) * 100)
    out["dd_within_365d"] = summarize(dd)
    out["dd_within_30d"] = summarize(dd30)
    out["max_up_within_365d"] = summarize(up)
    out["days_to_low"] = summarize([float(x) for x in dslow])
    out["never_lower"] = sum(1 for x in dd if x >= 0)
    out["never_lower_pct"] = round(out["never_lower"] / len(dd) * 100, 1)

    # 에피소드 = 지수 20 이하가 연속으로 이어진 구간
    eps, start = [], None
    for i, d in enumerate(alld):
        if fng[d] <= THRESHOLD and start is None:
            start = d
        if fng[d] > THRESHOLD and start is not None:
            eps.append((start, alld[i - 1]))
            start = None
    if start is not None:
        eps.append((start, alld[-1]))
    epdays = [(dt.date.fromisoformat(e) - dt.date.fromisoformat(s)).days + 1 for s, e in eps]
    out["episodes"] = len(eps)
    out["episode_days"] = {
        "median": st.median(epdays), "mean": round(st.mean(epdays), 1), "max": max(epdays),
        "single": sum(x == 1 for x in epdays), "ge5": sum(x >= 5 for x in epdays),
        "ge10": sum(x >= 10 for x in epdays),
    }
    out["episode_start_fwd"] = {h: summarize([x for x in (fwd(s, h) for s, _ in eps) if x is not None]) for h in (90, 180, 365)}
    big = [(s, e) for s, e in eps if (dt.date.fromisoformat(e) - dt.date.fromisoformat(s)).days + 1 >= 5]
    out["ep_ge5_fwd"] = {h: summarize([x for x in (fwd(s, h) for s, _ in big) if x is not None]) for h in (90, 180, 365)}

    exits, long_exits = [], []
    for s, e in eps:
        i = alld.index(e)
        if i + 1 < len(alld):
            exits.append(alld[i + 1])
            if (dt.date.fromisoformat(e) - dt.date.fromisoformat(s)).days + 1 >= 5:
                long_exits.append(alld[i + 1])
    out["exits_fwd"] = {h: summarize([x for x in (fwd(d, h) for d in exits) if x is not None]) for h in (90, 180, 365)}
    out["long_exits_fwd"] = {h: summarize([x for x in (fwd(d, h) for d in long_exits) if x is not None]) for h in (90, 180, 365)}

    major = []
    for s, e in big:
        sub = [x for x in alld if s <= x <= e]
        major.append({
            "start": s, "end": e,
            "days": (dt.date.fromisoformat(e) - dt.date.fromisoformat(s)).days + 1,
            "minfng": min(fng[x] for x in sub),
            "p_start": round(price[s]), "p_ep_low": round(min(price[x] for x in sub)),
            "f90": None if fwd(s, 90) is None else round(fwd(s, 90), 1),
            "f180": None if fwd(s, 180) is None else round(fwd(s, 180), 1),
            "f365": None if fwd(s, 365) is None else round(fwd(s, 365), 1),
        })
    out["major_episodes"] = major

    s365 = [x for x in (fwd(d, 365) for d in sig) if x is not None]
    b365 = [x for x in (fwd(d, 365) for d in alld) if x is not None]
    edges = [-100, -60, -40, -20, 0, 20, 40, 60, 100, 200, 1100]
    hist = lambda v: [sum(1 for x in v if (a <= x < b if b < edges[-1] else a <= x <= b)) for a, b in zip(edges, edges[1:])]
    out["hist_edges"] = edges
    out["hist_sig_365"] = hist(s365)
    out["hist_base_365"] = hist(b365)
    ranked = sorted([(d, fwd(d, 365)) for d in sig if fwd(d, 365) is not None], key=lambda t: -t[1])
    out["best365"] = [(d, round(v, 1)) for d, v in ranked[:5]]
    out["worst365"] = [(d, round(v, 1)) for d, v in ranked[-5:]]

    print(json.dumps(out, ensure_ascii=False, indent=1))
    if args.json:
        with open(args.json, "w") as f:
            json.dump(out, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
