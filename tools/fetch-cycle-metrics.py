#!/usr/bin/env python3
"""Fetch daily BTC price and on-chain valuation data for the cycle dashboard.

Source: CoinMetrics Community API (free, no key)
  https://community-api.coinmetrics.io/v4/timeseries/asset-metrics
  metrics: PriceUSD, CapMrktCurUSD, CapMVRVCur

Writes a local cache (tools/.cache/cycle-raw.json) that
tools/build-cycle-metrics.py turns into assets/data/cycle-metrics.json.
"""
import datetime as dt
import json
import os
import time
import urllib.request

BASE = "https://community-api.coinmetrics.io/v4/timeseries/asset-metrics"
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".cache", "cycle-raw.json")
UA = {"User-Agent": "btcyclelab-build/1.0"}


def get(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            if i == tries - 1:
                raise
            print("retry", i, e)
            time.sleep(4)


def main():
    url = (BASE + "?assets=btc&metrics=PriceUSD,CapMrktCurUSD,CapMVRVCur"
           "&frequency=1d&page_size=10000&start_time=2010-01-01")
    rows = []
    while url:
        data = get(url)
        batch = data.get("data", [])
        rows.extend(batch)
        url = data.get("next_page_url")
        print(len(rows), rows[-1]["time"] if rows else "-")
        time.sleep(0.4)
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    with open(CACHE, "w", encoding="utf-8") as fh:
        json.dump({"fetchedAt": dt.datetime.now(dt.timezone.utc).isoformat(), "rows": rows}, fh)
    print("saved", len(rows), "rows ->", CACHE)


if __name__ == "__main__":
    main()
