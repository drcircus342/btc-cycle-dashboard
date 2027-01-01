#!/usr/bin/env python3
"""
Build short-term trading backtest datasets (1D, 4H, 1H) for bitcyclelab.com.
Sources:
  - Binance Vision (BTCUSDT OHLCV): 1d (1095d), 4h (365d), 1h (180d)
  - Coinbase Exchange (BTC-USD): Coinbase Premium %
  - Upbit (KRW-BTC) + Frankfurter (USD/KRW): Kimchi Premium %
  - SecretSatoshis Bitcoin-Report-Library (etf_totals_daily.csv): US Spot BTC ETF net flows

Outputs:
  - assets/data/st-1d.json
  - assets/data/st-4h.json
  - assets/data/st-1h.json

refresh-data.yml (6시간마다) 에서 자동 실행된다. 세 파일 모두 검사를 통과해야 한꺼번에 쓰므로,
원천 API 하나가 막히면 예외로 끝나고 기존 파일이 그대로 남는다.
"""
import csv
import datetime as dt
import io
import json
import os
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "assets", "data")
CACHE_DIR = os.path.join(ROOT, "tools", ".cache")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(CACHE_DIR, exist_ok=True)

UA = "Mozilla/5.0 (compatible; BitcycleLab/1.0)"


def fetch_text(url, timeout=20, retries=3):
    last_err = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode("utf-8", errors="ignore")
        except Exception as e:
            last_err = e
            time.sleep(0.5 * (i + 1))
    raise RuntimeError(f"Failed {url}: {last_err}")


def fetch_json(url, timeout=20):
    return json.loads(fetch_text(url, timeout=timeout))


def fetch_binance_klines(interval, start_ms, end_ms):
    """Fetch OHLCV candles from data-api.binance.vision."""
    rows = []
    cur = start_ms
    while cur < end_ms:
        url = (
            f"https://data-api.binance.vision/api/v3/klines"
            f"?symbol=BTCUSDT&interval={interval}&startTime={cur}&endTime={end_ms}&limit=1000"
        )
        data = fetch_json(url)
        if not data:
            break
        rows.extend(data)
        last_open = int(data[-1][0])
        if last_open <= cur or len(data) < 1000:
            break
        cur = last_open + 1
        time.sleep(0.08)
    # Deduplicate by open_time_sec
    seen = {}
    for k in rows:
        t = int(k[0]) // 1000
        seen[t] = (
            t,
            round(float(k[1]), 2),
            round(float(k[2]), 2),
            round(float(k[3]), 2),
            round(float(k[4]), 2),
            round(float(k[5]), 2),
        )
    return [seen[k] for k in sorted(seen)]


def fetch_coinbase_candles(granularity, start_sec, end_sec):
    """Fetch Coinbase BTC-USD close prices keyed by open timestamp (sec)."""
    out = {}
    step = granularity * 300
    cur_end = end_sec
    while cur_end > start_sec:
        cur_start = max(start_sec, cur_end - step)
        s_iso = dt.datetime.fromtimestamp(cur_start, tz=dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        e_iso = dt.datetime.fromtimestamp(cur_end, tz=dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        url = (
            f"https://api.exchange.coinbase.com/products/BTC-USD/candles"
            f"?granularity={granularity}&start={urllib.parse.quote(s_iso)}&end={urllib.parse.quote(e_iso)}"
        )
        try:
            data = fetch_json(url)
            for row in data:
                # [time, low, high, open, close, volume]
                out[int(row[0])] = float(row[4])
        except Exception as e:
            print(f"[warn] coinbase chunk failed ({s_iso}..{e_iso}): {e}")
        cur_end = cur_start
        time.sleep(0.12)
    return out


def fetch_upbit_candles(endpoint, start_sec, end_sec):
    """Fetch Upbit KRW-BTC close prices keyed by UTC open timestamp (sec)."""
    out = {}
    cur_to = end_sec + 60
    max_iters = 30
    for _ in range(max_iters):
        to_iso = dt.datetime.fromtimestamp(cur_to, tz=dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        url = f"https://api.upbit.com/v1/candles/{endpoint}?market=KRW-BTC&count=200&to={urllib.parse.quote(to_iso)}"
        try:
            data = fetch_json(url)
        except Exception as e:
            print(f"[warn] upbit {endpoint} failed: {e}")
            break
        if not data:
            break
        min_t = cur_to
        for row in data:
            t_str = row["candle_date_time_utc"]
            t_dt = dt.datetime.strptime(t_str, "%Y-%m-%dT%H:%M:%S").replace(tzinfo=dt.timezone.utc)
            ts = int(t_dt.timestamp())
            out[ts] = float(row["trade_price"])
            if ts < min_t:
                min_t = ts
        if min_t <= start_sec or min_t >= cur_to:
            break
        cur_to = min_t
        time.sleep(0.13)
    return out


def fetch_fx_usdkrw(start_date_str, end_date_str):
    """Fetch daily USD/KRW rates from Frankfurter API."""
    url = f"https://api.frankfurter.app/{start_date_str}..{end_date_str}?from=USD&to=KRW"
    data = fetch_json(url)
    rates = {d: float(v["KRW"]) for d, v in data.get("rates", {}).items() if "KRW" in v}
    return rates


def lookup_fx(rates, sorted_dates, date_str):
    if date_str in rates:
        return rates[date_str]
    # fallback to latest rate on or before date_str
    lo, hi = 0, len(sorted_dates) - 1
    ans = None
    while lo <= hi:
        mid = (lo + hi) // 2
        if sorted_dates[mid] <= date_str:
            ans = sorted_dates[mid]
            lo = mid + 1
        else:
            hi = mid - 1
    return rates[ans] if ans else (rates[sorted_dates[0]] if sorted_dates else None)


def fetch_etf_flows():
    """Fetch daily US Spot BTC ETF net flows (USD millions) keyed by YYYY-MM-DD."""
    url = "https://secretsatoshis.github.io/Bitcoin-Report-Library/csv/etf_totals_daily.csv"
    text = fetch_text(url, timeout=25)
    reader = csv.DictReader(io.StringIO(text))
    flows = {}
    for row in reader:
        d = row.get("date", "").strip()
        if not d:
            continue
        try:
            flow_m = round(float(row["total_flow_usd"]) / 1e6, 2)
            cum_m = round(float(row["cumulative_flow_usd"]) / 1e6, 2)
            flows[d] = (flow_m, cum_m)
        except (ValueError, KeyError):
            continue
    return flows


def build_dataset(tf, candles, cb_map, upbit_map, fx_rates, fx_dates, etf_flows, cb_step_sec=None):
    etf_dates = sorted(etf_flows.keys())
    rows = []
    last_etf = (None, None)
    etf_idx = 0

    for t, o, h, l, c, v in candles:
        d_utc = dt.datetime.fromtimestamp(t, tz=dt.timezone.utc).strftime("%Y-%m-%d")

        # Coinbase premium %
        cb_price = cb_map.get(t)
        if cb_price is None and cb_step_sec == 14400:
            # 4h candle: use Coinbase 1h close at end of 4h window (t + 10800) or open (t)
            cb_price = cb_map.get(t + 10800) or cb_map.get(t + 7200) or cb_map.get(t + 3600)
        cb_prem = round((cb_price - c) / c * 100, 3) if (cb_price and c > 0) else None

        # Kimchi premium %
        up_price = upbit_map.get(t)
        fx = lookup_fx(fx_rates, fx_dates, d_utc)
        kimp = round((up_price / (c * fx) - 1) * 100, 2) if (up_price and fx and c > 0) else None

        # ETF flow (daily, or latest trading day on or before d_utc)
        while etf_idx < len(etf_dates) and etf_dates[etf_idx] <= d_utc:
            last_etf = etf_flows[etf_dates[etf_idx]]
            etf_idx += 1
        etf_flow_m, etf_cum_m = last_etf if d_utc >= "2024-01-11" else (None, None)

        rows.append([t, o, h, l, c, v, cb_prem, kimp, etf_flow_m, etf_cum_m])

    return {
        "meta": {
            "tf": tf,
            "count": len(rows),
            "start": dt.datetime.fromtimestamp(rows[0][0], tz=dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if rows else None,
            "end": dt.datetime.fromtimestamp(rows[-1][0], tz=dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if rows else None,
            "updatedAt": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "fields": ["t", "o", "h", "l", "c", "v", "cbPrem", "kimp", "etfFlowM", "etfCumM"],
        },
        "candles": rows,
    }


def write_json_atomic(name, obj):
    """임시 파일에 쓰고 바꿔치기 — 쓰는 중에 죽어도 기존 파일이 깨지지 않는다."""
    path = os.path.join(OUT_DIR, name)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, separators=(",", ":"))
    os.replace(tmp, path)


def check_dataset(name, d):
    """원천 API 하나가 막혀서 조용히 빈 값이 생기는 일을 막는다 — 이상하면 예외(기존 파일 유지)."""
    rows = d.get("candles") or []
    if len(rows) < 500:
        raise RuntimeError(f"{name}: 캔들 수가 너무 적음 ({len(rows)})")
    last = rows[-1]
    if last[7] is None:
        raise RuntimeError(f"{name}: 최신 캔들 김치 프리미엄 누락 (업비트 시세 없음)")
    if d["meta"]["tf"] in ("1d", "1h") and last[6] is None:
        raise RuntimeError(f"{name}: 최신 캔들 코인베이스 프리미엄 누락")


def main():
    now_sec = int(time.time())
    now_ms = now_sec * 1000

    # Time horizons
    s_1d = now_sec - 1095 * 86400
    s_4h = now_sec - 365 * 86400
    s_1h = now_sec - 180 * 86400

    print("1) Fetching FX & ETF flows...")
    start_fx_str = dt.datetime.fromtimestamp(s_1d - 7 * 86400, tz=dt.timezone.utc).strftime("%Y-%m-%d")
    end_fx_str = dt.datetime.fromtimestamp(now_sec, tz=dt.timezone.utc).strftime("%Y-%m-%d")
    fx_rates = fetch_fx_usdkrw(start_fx_str, end_fx_str)
    fx_dates = sorted(fx_rates.keys())
    etf_flows = fetch_etf_flows()
    print(f"   FX days={len(fx_dates)}, ETF days={len(etf_flows)}")

    print("2) Fetching 1D candles (3 years)...")
    c_1d = fetch_binance_klines("1d", s_1d * 1000, now_ms)
    cb_1d = fetch_coinbase_candles(86400, s_1d, now_sec)
    up_1d = fetch_upbit_candles("days", s_1d, now_sec)
    d_1d = build_dataset("1d", c_1d, cb_1d, up_1d, fx_rates, fx_dates, etf_flows)
    print(f"   st-1d.json: {len(c_1d)} candles")

    print("3) Fetching 1H candles (180 days)...")
    c_1h = fetch_binance_klines("1h", s_1h * 1000, now_ms)
    cb_1h = fetch_coinbase_candles(3600, s_1h, now_sec)
    up_1h = fetch_upbit_candles("minutes/60", s_1h, now_sec)
    d_1h = build_dataset("1h", c_1h, cb_1h, up_1h, fx_rates, fx_dates, etf_flows)
    print(f"   st-1h.json: {len(c_1h)} candles")

    print("4) Fetching 4H candles (365 days)...")
    c_4h = fetch_binance_klines("4h", s_4h * 1000, now_ms)
    up_4h = fetch_upbit_candles("minutes/240", s_4h, now_sec)
    # Reuse cb_1h for recent 180d 4h candles; earlier 185d cbPrem will be null
    d_4h = build_dataset("4h", c_4h, cb_1h, up_4h, fx_rates, fx_dates, etf_flows, cb_step_sec=14400)
    print(f"   st-4h.json: {len(c_4h)} candles")

    # 세 파일 모두 검사를 통과한 뒤에만 한꺼번에 쓴다(하나가 실패하면 기존 세 파일 유지).
    for name, d in (("st-1d.json", d_1d), ("st-1h.json", d_1h), ("st-4h.json", d_4h)):
        check_dataset(name, d)
    write_json_atomic("st-1d.json", d_1d)
    write_json_atomic("st-1h.json", d_1h)
    write_json_atomic("st-4h.json", d_4h)
    print("wrote st-1d.json, st-1h.json, st-4h.json")


if __name__ == "__main__":
    main()
