#!/usr/bin/env python3
"""Build assets/data/btc-dominance.json — weekly BTC dominance history.

Source: CoinMarketCap's public global-metrics chart endpoint (daily points,
reduced to one point every 7 days). Free and keyless, but not a documented
public API, so the file is generated here and committed rather than fetched
in the browser.

    python3 tools/build-btc-dominance.py
"""
import json
import os
import time
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "data", "btc-dominance.json")
URL = ("https://api.coinmarketcap.com/data-api/v3/global-metrics/quotes/historical"
       "?format=chart&interval=1d&timeStart={s}&timeEnd={e}")
UA = "Mozilla/5.0 (compatible; btcycle-data/1.0)"
START_YEAR = 2013
SAMPLE = 7  # one point per week


def fetch(start_ts, end_ts):
    req = urllib.request.Request(URL.format(s=start_ts, e=end_ts), headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=40) as fh:
        data = json.load(fh)
    return (data.get("data") or {}).get("quotes") or []


def main():
    rows = []
    now = datetime.now(timezone.utc)
    for year in range(START_YEAR, now.year + 1):
        s = int(datetime(year, 1, 1, tzinfo=timezone.utc).timestamp())
        e = int(datetime(year + 1, 1, 1, tzinfo=timezone.utc).timestamp())
        try:
            quotes = fetch(s, e)
        except Exception as exc:  # noqa: BLE001
            print(f"  ! {year}: {exc}")
            continue
        pts = [(q["timestamp"][:10], q.get("btcDominance")) for q in quotes
               if q.get("btcDominance") is not None]
        pts.sort()
        kept = pts[::SAMPLE]
        if pts and (not kept or kept[-1][0] != pts[-1][0]):
            kept.append(pts[-1])
        rows.extend(kept)
        print(f"  {year}: {len(pts)} daily → {len(kept)} weekly")
        time.sleep(1.2)

    rows = [(d, round(float(v), 2)) for d, v in rows if v]
    rows.sort()
    data = {
        "meta": {
            "title": "비트코인 도미넌스(BTC.D) 주간 표본",
            "source": "CoinMarketCap global metrics (daily chart, weekly sample)",
            "sourceUrl": "https://coinmarketcap.com/charts/bitcoin-dominance/",
            "fetchedAt": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "firstDate": rows[0][0] if rows else None,
            "lastDate": rows[-1][0] if rows else None,
            "rows": len(rows),
            "fields": ["날짜(YYYY-MM-DD)", "BTC 도미넌스(%, 전체 암호화폐 시가총액 대비)"],
            "note": "7일 간격 표본입니다. 값은 소수 둘째 자리에서 반올림했습니다.",
        },
        "weeks": [[d, v] for d, v in rows],
    }
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, separators=(",", ":"))
        fh.write("\n")
    print(f"wrote {OUT}: {len(rows)} points, {os.path.getsize(OUT) / 1024:.1f} KB")


if __name__ == "__main__":
    main()
