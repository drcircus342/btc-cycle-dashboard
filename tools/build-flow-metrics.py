#!/usr/bin/env python3
"""Build assets/data/flow-metrics.json — 실시간 수급 3종(코인베이스·김치 프리미엄·현물 ETF 순유입).

대시보드(index.html · en/de/ja/es/index.html)의 #market-flow 섹션이 읽는 데이터다.
tools/build-cycle-metrics.py 가 끝에서 이 모듈의 build()를 호출하므로, GitHub Actions의
6시간 갱신(.github/workflows/refresh-data.yml)이 그대로 이 파일도 새로 만든다.

지표 정의 (모두 하루 단위, 최근 30일)
  1) 코인베이스 프리미엄(%)
       Coinbase Exchange 일봉 종가 vs Binance BTCUSDT 일봉 종가
       (Coinbase − Binance) ÷ Binance × 100
  2) 김치 프리미엄(%)
       Upbit KRW-BTC 일봉 종가 vs Binance BTCUSDT 일봉 종가 × 달러/원 환율
       (Upbit_KRW ÷ (Binance_USD × USDKRW) − 1) × 100
       환율은 Frankfurter(ECB) 일별 값이고, 주말·공휴일은 직전 영업일 값으로 채운다.
  3) 미국 현물 ETF 일별 순유출입(백만 달러)
       SecretSatoshis Bitcoin-Report-Library 의 etf_totals_daily.csv (12개 펀드 합계).
       일별 값 + 최근 5일·30일 누적을 함께 계산한다.

각 지표에 최근 30일 dates/values, 최신값 latest·latestDate, 직전일 prev·prevDate,
전일 대비 delta, 연속 같은 부호 일수 streak, 5일·30일 평균/합계를 담는다.

한 소스가 실패하면 그 지표만 직전 flow-metrics.json 의 값을 그대로 남긴다
(사이트가 빈 카드로 바뀌지 않게). 전부 실패해도 사이클 지표 빌드는 계속된다.

Usage: python3 tools/build-flow-metrics.py
"""
import csv
import datetime as dt
import io
import json
import os
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "data", "flow-metrics.json")

CB_URL = "https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=86400"
BN_URL = "https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=1d&limit=70"
UP_URL = "https://api.upbit.com/v1/candles/days?market=KRW-BTC&count=70"
FX_URL = "https://api.frankfurter.dev/v1/{start}..{end}?base=USD&symbols=KRW"
ETF_URL = ("https://raw.githubusercontent.com/SecretSatoshis/Bitcoin-Report-Library"
           "/main/csv/etf_totals_daily.csv")
UA = {"User-Agent": "btcyclelab-build/1.0"}
N = 30
UTC = dt.timezone.utc


# ---------------------------------------------------------------- http
def _get(url, tries=3, as_text=False):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                raw = r.read()
            return raw.decode("utf-8-sig") if as_text else json.loads(raw.decode("utf-8"))
        except Exception as exc:  # noqa: BLE001
            if i == tries - 1:
                raise
            print("  retry", i + 1, url.split("?")[0], exc)
            time.sleep(3)


def _day(ts):
    """에포크(초·밀리초) → UTC 날짜."""
    ts = int(ts)
    if ts > 10 ** 11:
        ts //= 1000
    return dt.datetime.fromtimestamp(ts, UTC).date()


# ---------------------------------------------------------------- 소스별 시계열
def coinbase_closes():
    rows = _get(CB_URL)
    return {_day(r[0]): float(r[4]) for r in rows}          # [time, low, high, open, close, volume]


def binance_closes():
    rows = _get(BN_URL)
    return {_day(r[0]): float(r[4]) for r in rows}          # [openTime, o, h, l, close, ...]


def upbit_closes():
    rows = _get(UP_URL)
    out = {}
    for r in rows:
        d = dt.datetime.strptime(r["candle_date_time_utc"][:10], "%Y-%m-%d").date()
        out[d] = float(r["trade_price"])
    return out


def usdkrw_rates(days=90):
    end = dt.date.today()
    start = end - dt.timedelta(days=days)
    data = _get(FX_URL.format(start=start.isoformat(), end=end.isoformat()))
    rates = {}
    for k, v in (data.get("rates") or {}).items():
        if v.get("KRW"):
            rates[dt.date.fromisoformat(k)] = float(v["KRW"])
    return rates


def fx_on(rates, day):
    """주말·공휴일은 직전 영업일 환율을 쓴다(없으면 가장 이른 값)."""
    if not rates:
        return None
    if day in rates:
        return rates[day]
    earlier = [d for d in rates if d <= day]
    if earlier:
        return rates[max(earlier)]
    return rates[min(rates)]


def etf_flows():
    csv_text = _get(ETF_URL, as_text=True)
    out = {}
    for row in csv.DictReader(io.StringIO(csv_text)):
        try:
            d = dt.date.fromisoformat(row["date"].strip())
            out[d] = float(row["total_flow_usd"]) / 1e6      # 백만 달러
        except (KeyError, ValueError):
            continue
    return out


# ---------------------------------------------------------------- 계산
def _pair(series, dates):
    return [series[d] for d in dates]


def _common(a, b):
    return sorted(set(a) & set(b))


def summarise(dates, values, dp=3):
    """30일 창의 최신·직전·변화량·연속일수·평균/합계."""
    if not values:
        return None
    latest = values[-1]
    prev = values[-2] if len(values) > 1 else None
    streak = 0
    sgn = (latest > 0) - (latest < 0)
    for v in reversed(values):
        if ((v > 0) - (v < 0)) != sgn or sgn == 0:
            break
        streak += 1
    last5 = values[-5:]
    return {
        "dates": [d.isoformat() for d in dates],
        "values": [round(v, dp) for v in values],
        "latest": round(latest, dp),
        "latestDate": dates[-1].isoformat(),
        "prev": None if prev is None else round(prev, dp),
        "prevDate": dates[-2].isoformat() if len(dates) > 1 else None,
        "delta": None if prev is None else round(latest - prev, dp),
        "streak": streak,
        "streakSign": 1 if sgn > 0 else (-1 if sgn < 0 else 0),
        "avg5": round(sum(last5) / len(last5), dp),
        "sum5": round(sum(last5), 2 if dp <= 2 else dp),
        "avg30": round(sum(values) / len(values), dp),
        "sum30": round(sum(values), 2 if dp <= 2 else dp),
        "min30": round(min(values), dp),
        "max30": round(max(values), dp),
        "upDays30": sum(1 for v in values if v > 0),
        "days": len(values),
    }


def build():
    now = dt.datetime.now(UTC)
    today = now.date()
    prev_out = {}
    try:
        with open(OUT, encoding="utf-8") as fh:
            prev_out = json.load(fh)
    except Exception:  # noqa: BLE001
        prev_out = {}

    sources_ok = {}
    out = {"meta": {
        "generatedAt": now.replace(microsecond=0).isoformat(),
        "window": N,
        "unitNote": "premium = percent, etf = million USD, daily bars are UTC days",
        "sources": {
            "coinbase": CB_URL,
            "binance": BN_URL,
            "upbit": UP_URL,
            "fx": FX_URL.format(start="YYYY-MM-DD", end="YYYY-MM-DD"),
            "etf": ETF_URL,
        },
        "definitions": {
            "coinbase": "(Coinbase BTC-USD close - Binance BTCUSDT close) / Binance close * 100",
            "kimchi": "(Upbit KRW-BTC / (Binance BTCUSDT * USDKRW) - 1) * 100",
            "etf": "daily net flow of the 12 US spot bitcoin funds, in million USD",
        },
    }}

    # ---- 1) 코인베이스 프리미엄
    try:
        cb, bn = coinbase_closes(), binance_closes()
        days = _common(cb, bn)[-N:]
        vals = [(cb[d] - bn[d]) / bn[d] * 100 for d in days]
        out["coinbase"] = summarise(days, vals)
        out["coinbase"]["price"] = {"coinbase": round(cb[days[-1]], 2), "binance": round(bn[days[-1]], 2)}
        sources_ok["coinbase"] = True
    except Exception as exc:  # noqa: BLE001
        sources_ok["coinbase"] = False
        print("  ! coinbase premium failed:", exc)
        if prev_out.get("coinbase"):
            out["coinbase"] = prev_out["coinbase"]

    # ---- 2) 김치 프리미엄
    try:
        up, bn2, rates = upbit_closes(), binance_closes(), usdkrw_rates()
        days = _common(up, bn2)[-N:]
        vals, fx_used = [], {}
        for d in days:
            fx = fx_on(rates, d)
            fx_used[d.isoformat()] = round(fx, 2)
            vals.append((up[d] / (bn2[d] * fx) - 1) * 100)
        out["kimchi"] = summarise(days, vals)
        out["kimchi"]["fx"] = {"usdkrw": fx_used[days[-1].isoformat()], "byDate": fx_used}
        out["kimchi"]["price"] = {"upbitKrw": round(up[days[-1]]), "globalKrw": round(bn2[days[-1]] * fx_on(rates, days[-1]))}
        sources_ok["kimchi"] = True
    except Exception as exc:  # noqa: BLE001
        sources_ok["kimchi"] = False
        print("  ! kimchi premium failed:", exc)
        if prev_out.get("kimchi"):
            out["kimchi"] = prev_out["kimchi"]

    # ---- 3) 미국 현물 ETF 순유출입
    try:
        etf = etf_flows()
        days = sorted(etf)[-N:]
        vals = [etf[d] for d in days]
        out["etf"] = summarise(days, vals, dp=1)
        sources_ok["etf"] = True
    except Exception as exc:  # noqa: BLE001
        sources_ok["etf"] = False
        print("  ! ETF flows failed:", exc)
        if prev_out.get("etf"):
            out["etf"] = prev_out["etf"]

    # 오늘(UTC) 봉이 아직 진행 중이면 그 사실을 표시한다.
    for key in ("coinbase", "kimchi"):
        m = out.get(key) or {}
        m["provisional"] = bool(m.get("latestDate") == today.isoformat())
    if out.get("etf"):
        out["etf"]["provisional"] = False

    out["meta"]["sourcesOk"] = sources_ok
    out["meta"]["asOf"] = max((m.get("latestDate") or "") for k, m in out.items()
                              if isinstance(m, dict) and m.get("latestDate")) or None

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, separators=(",", ":"))
    size = os.path.getsize(OUT) // 1024
    line = []
    for key, label, unit in (("coinbase", "코인베이스", "%"), ("kimchi", "김치", "%"), ("etf", "ETF", "M$")):
        m = out.get(key) or {}
        line.append("%s %s%s (Δ%s, %d일연속, %s)" % (label, m.get("latest"), unit, m.get("delta"),
                                                     m.get("streak") or 0, m.get("latestDate")))
    res = "wrote %s %dKB · %s" % (OUT, size, " · ".join(line))
    print(res)
    return res


if __name__ == "__main__":
    build()
