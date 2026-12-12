#!/usr/bin/env python3
"""Fetch daily BTC price/on-chain data plus the three extra overheat inputs.

Sources (all free, no API key):
  · CoinMetrics Community API
      https://community-api.coinmetrics.io/v4/timeseries/asset-metrics
      metrics: PriceUSD, CapMrktCurUSD, CapMVRVCur
  · blockchain.info miners' revenue (USD/day, 400 days)
      https://api.blockchain.info/charts/miners-revenue?timespan=400days&format=json
      → Puell Multiple = latest day ÷ mean of the previous 365 days
  · OKX public funding rate (BTC-USDT-SWAP, 8h)
      https://www.okx.com/api/v5/public/funding-rate?instId=BTC-USDT-SWAP
      → fundingRate (decimal) × 100 = % per 8 hours

Writes a local cache (tools/.cache/cycle-raw.json) that
tools/build-cycle-metrics.py turns into assets/data/cycle-metrics.json.

Each source is retried (tries=3). If a source still fails, the previous cache
value for that source is kept so a temporary network error never empties the
site's data; the build step then reports the last good value and its date.
"""
import datetime as dt
import json
import os
import time
import urllib.request

BASE = "https://community-api.coinmetrics.io/v4/timeseries/asset-metrics"
MINERS = "https://api.blockchain.info/charts/miners-revenue?timespan=400days&format=json"
FUNDING = "https://www.okx.com/api/v5/public/funding-rate?instId=BTC-USDT-SWAP"
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".cache", "cycle-raw.json")
UA = {"User-Agent": "btcyclelab-build/1.0"}


def get(url, tries=3):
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


def utc_day(ts):
    return dt.datetime.fromtimestamp(int(ts), dt.timezone.utc)


def load_cache():
    try:
        with open(CACHE, encoding="utf-8") as fh:
            return json.load(fh)
    except Exception:  # noqa: BLE001
        return {}


def fetch_rows():
    """CoinMetrics daily rows. Raises when the API cannot be reached at all."""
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
    return rows


def fetch_miners(prev):
    """Daily miners' revenue (USD). Falls back to the cached series on failure."""
    try:
        data = get(MINERS, tries=3)
        values = [{"x": int(p["x"]), "y": float(p["y"])}
                  for p in data.get("values", []) if p.get("y") is not None]
        if len(values) < 370:
            raise ValueError("too few points: %d" % len(values))
        gaps = {values[i + 1]["x"] - values[i]["x"] for i in range(len(values) - 1)}
        if gaps - {86400}:
            raise ValueError("not a daily series: %s" % sorted(gaps)[:5])
        latest = utc_day(values[-1]["x"])
        lag = (dt.datetime.now(dt.timezone.utc) - latest).days
        if lag > 10:
            raise ValueError("series is %d days old: %s" % (lag, latest.date()))
        print("miners-revenue", len(values), "days,", latest.date(), f"(lag {lag}d)")
        return {
            "source": MINERS,
            "fetchedAt": dt.datetime.now(dt.timezone.utc).isoformat(),
            "firstDate": utc_day(values[0]["x"]).date().isoformat(),
            "lastDate": latest.date().isoformat(),
            "values": values,
        }
    except Exception as e:  # noqa: BLE001
        if prev:
            print("! miners-revenue failed (%s) — keeping cached series to %s" % (e, prev.get("lastDate")))
            return prev
        print("! miners-revenue failed and no cache:", e)
        return None


def fetch_funding(prev):
    """OKX 8h funding rate for BTC-USDT-SWAP, in % (e.g. -0.0063)."""
    try:
        data = get(FUNDING, tries=3)
        row = (data.get("data") or [None])[0]
        if not row or row.get("fundingRate") in (None, ""):
            raise ValueError("no funding row: %s" % data.get("msg"))
        rate = float(row["fundingRate"])
        now = dt.datetime.now(dt.timezone.utc)
        ft = row.get("fundingTime")
        got = utc_day(int(ft) / 1000) if ft else None
        if got and abs((now - got).total_seconds()) > 86400 * 3:
            raise ValueError("funding row is stale: %s" % got.isoformat())
        print("okx funding %.6f%% / 8h at %s" % (rate * 100, got.date() if got else "?"))
        return {
            "source": FUNDING,
            "instId": row.get("instId") or "BTC-USDT-SWAP",
            "rate": rate,
            "ratePct": round(rate * 100, 6),
            "fundingTime": got.isoformat() if got else None,
            "nextFundingTime": (utc_day(int(row["nextFundingTime"]) / 1000).isoformat()
                                if row.get("nextFundingTime") else None),
            "fetchedAt": now.isoformat(),
        }
    except Exception as e:  # noqa: BLE001
        if prev:
            print("! okx funding failed (%s) — keeping cached %.4f%%" % (e, prev.get("ratePct") or 0))
            return prev
        print("! okx funding failed and no cache:", e)
        return None


def main():
    cache = load_cache()
    extras = cache.get("extras") or {}
    rows = fetch_rows()
    extras["minersRevenue"] = fetch_miners(extras.get("minersRevenue"))
    extras["fundingRate"] = fetch_funding(extras.get("fundingRate"))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    with open(CACHE, "w", encoding="utf-8") as fh:
        json.dump({
            "fetchedAt": dt.datetime.now(dt.timezone.utc).isoformat(),
            "rows": rows,
            "extras": extras,
        }, fh)
    print("saved", len(rows), "rows ->", CACHE)


if __name__ == "__main__":
    main()
