#!/usr/bin/env python3
"""
assets/data/btc-history.json 생성 스크립트 (1회성 데이터 빌드)

입력
  - Bitstamp BTC/USD 일봉 공개 API (2015-01-01 ~ 현재, UTC)
      https://www.bitstamp.net/api/v2/ohlc/btcusd/?step=86400&limit=1000&start=<unix>
  - ECB 기준환율 USD→KRW (Frankfurter API)
      https://api.frankfurter.app/2014-12-20..<오늘>?from=USD&to=KRW

출력 (assets/data/btc-history.json)
  meta : 출처·기준일·주봉 규칙 설명
  weeks: [ 기간, 종가(USD), 전고점(USD), 전고점 대비 낙폭(%), 50주선, 200주선, 사이클 저점, 원/달러 ]

사용:  python3 tools/build-btc-history.py > assets/data/btc-history.json
        (또는 출력 경로를 인자로: python3 tools/build-btc-history.py assets/data/btc-history.json)
"""
import json
import sys
import time
import urllib.request
import datetime as dt

PAIR = "https://www.bitstamp.net/api/v2/ohlc/btcusd/?step=86400&limit=1000&start={}"
FX = "https://api.frankfurter.app/{start}..{end}?from=USD&to=KRW"
START = dt.date(2015, 1, 1)
UA = {"User-Agent": "btcyclelab-backtest/1.0"}


def get_json(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            return json.load(urllib.request.urlopen(req, timeout=60))
        except Exception as e:  # noqa: BLE001
            if i == tries - 1:
                raise
            print("retry", url, e, file=sys.stderr)
            time.sleep(3)


def fetch_daily(end):
    rows = {}
    cur = int(dt.datetime(START.year, START.month, START.day, tzinfo=dt.timezone.utc).timestamp())
    stop = int(dt.datetime(end.year, end.month, end.day, tzinfo=dt.timezone.utc).timestamp()) + 86400
    while cur < stop:
        data = get_json(PAIR.format(cur))
        ohlc = data["data"]["ohlc"]
        if not ohlc:
            break
        for r in ohlc:
            rows[int(r["timestamp"])] = float(r["close"])
        last = int(ohlc[-1]["timestamp"])
        if last <= cur:
            break
        cur = last + 86400
        time.sleep(0.4)
    out = sorted(rows.items())
    return [(dt.datetime.fromtimestamp(t, dt.timezone.utc).date(), c) for t, c in out]


def fetch_fx(end):
    d = get_json(FX.format(start=START - dt.timedelta(days=12), end=end))
    return {dt.date.fromisoformat(k): v["KRW"] for k, v in d["rates"].items()}


def main():
    today = dt.datetime.now(dt.timezone.utc).date()
    daily = fetch_daily(today)
    fx_days = sorted(fetch_fx(today).items())

    # ---- 주봉 종가: 월~일(UTC) 주의 마지막 거래일 종가 ----
    weekly = []  # (date, close)
    for day, close in daily:
        iso_year, iso_week, _ = day.isocalendar()
        key = (iso_year, iso_week)
        if weekly and weekly[-1][2] == key:
            weekly[-1] = (day, close, key)
        else:
            weekly.append((day, close, key))

    closes = [c for _, c, _ in weekly]
    n = len(closes)

    def sma(i, window):
        if i + 1 < window:
            return None
        return sum(closes[i + 1 - window:i + 1]) / window

    weeks = []
    ath = 0.0
    cycle_low = None
    fx_map = fx_days
    fx_i = 0
    for i, (day, close, _) in enumerate(weekly):
        if close > ath:
            ath = close
            cycle_low = close
        if cycle_low is None or close < cycle_low:
            cycle_low = close

        while fx_i + 1 < len(fx_map) and fx_map[fx_i + 1][0] <= day:
            fx_i += 1
        fx = fx_map[fx_i][1] if fx_map and fx_map[fx_i][0] <= day else (fx_map[0][1] if fx_map else None)

        m50 = sma(i, 50)
        m200 = sma(i, 200)
        weeks.append({
            "w": day.isoformat(),
            "c": round(close, 2),
            "a": round(ath, 2),
            "d": round((close / ath - 1) * 100, 2),
            "m50": round(m50, 2) if m50 else None,
            "m200": round(m200, 2) if m200 else None,
            "l": round(cycle_low, 2),
            "x": round(fx, 2) if fx else None,
        })

    meta = {
        "title": "비트코인 주봉 종가와 파생 지표",
        "source": "Bitstamp BTC/USD 일봉(공개 API)",
        "sourceUrl": "https://www.bitstamp.net/api/v2/ohlc/btcusd/",
        "fxSource": "ECB 기준환율 USD/KRW (Frankfurter API)",
        "fxSourceUrl": "https://api.frankfurter.app/",
        "fetchedAt": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "firstDate": weeks[0]["w"],
        "lastDate": weeks[-1]["w"],
        "lastCloseUsd": weeks[-1]["c"],
        "lastFxUsdKrw": weeks[-1]["x"],
        "rows": len(weeks),
        "weekRule": "ISO 주(월~일, UTC)의 마지막 거래일 종가를 주봉 종가로 사용. 마지막 주는 진행 중인 주입니다.",
        "fields": {
            "w": "주 종가 기준일(YYYY-MM-DD)",
            "c": "주봉 종가(USD, Bitstamp)",
            "a": "그 주까지의 사상 최고 주봉 종가(USD)",
            "d": "사상 최고 주봉 종가 대비 낙폭(%)",
            "m50": "50주 단순이동평균(USD), 50주가 모이기 전 null",
            "m200": "200주 단순이동평균(USD), 200주가 모이기 전 null",
            "l": "진행 중인 사이클의 최저 주봉 종가(USD) — 현재 전고점 이후 최저 종가",
            "x": "해당 주 기준 USD/KRW 환율(ECB, 직전 영업일 값 승계)",
        },
        "halvings": ["2016-07-09", "2020-05-11", "2024-04-20"],
    }

    out = {"meta": meta, "weeks": weeks}
    payload = json.dumps(out, ensure_ascii=False, separators=(",", ":"))
    path = sys.argv[1] if len(sys.argv) > 1 else None
    if path:
        with open(path, "w", encoding="utf-8") as f:
            f.write(payload)
        print("wrote", path, len(payload), "bytes", len(weeks), "weeks", file=sys.stderr)
    else:
        print(payload)


if __name__ == "__main__":
    main()
