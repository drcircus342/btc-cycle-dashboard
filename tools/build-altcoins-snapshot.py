#!/usr/bin/env python3
"""알트코인 TOP 30 스냅샷(assets/data/altcoins-snapshot.json) 생성.

역할
  1) CoinGecko /coins/markets 한 번으로 상위 250개 코인의 시총·가격·FDV·ATH를 받는다.
  2) 비트코인·스테이블코인·금 토큰·토큰화 펀드를 빼고 '실제 알트코인' 상위 30개와
     순위 변동 여유분을 합쳐 상위 60개를 고른다(화면은 TOP 30만 표시).
  3) 코인마다 10일 전 일봉 종가를 받아 10일 수익률의 기준값으로 저장한다.
     · CoinGecko market_chart(일봉) → Coinbase → OKX → Bitfinex → HTX 순서로 시도
  4) 브라우저는 이 파일을 폴백이자 '10일 전 기준가'로 쓰고, 실시간 시세는
     CoinGecko markets(1회 호출) 또는 CoinPaprika tickers(1회 호출)로 갱신한다.

실행
    python3 tools/build-altcoins-snapshot.py
"""
import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "data", "altcoins-snapshot.json")
KEEP = 60   # 화면 표시 TOP 30 + 순위 변동 여유분 30개

UA = {"User-Agent": "btcyclelab-snapshot/1.0 (+https://bitcyclelab.com)", "accept": "application/json"}

# ---------------------------------------------------------------- 제외 목록
STABLECOINS = {
    "USDT", "USDC", "USDS", "USDE", "DAI", "FDUSD", "TUSD", "USDP", "GUSD", "FRAX", "LUSD",
    "PYUSD", "RLUSD", "USDG", "USD1", "USDY", "USYC", "USDF", "USDD", "USDB", "USDX", "USD0",
    "USDE", "SUSDE", "SUSDS", "CRVUSD", "GHO", "EURC", "EURS", "EURE", "USDT0", "BFUSD", "U",
    "OUSD", "BUIDL", "EURSAFO", "FIGR_HELOC", "USTB", "USCC", "WUSD", "AUSD", "DOLA", "MIM",
    "ALUSD", "USDP", "XUSD", "VAI", "USDH", "SUSD", "ZCHF", "AID", "YUSD", "MSUSD", "USR",
}
GOLD_TOKENS = {"XAUT", "PAXG", "KAU", "XAU", "XAUM", "DGX", "GOLD"}
WRAPPED = {"WBTC", "CBBTC", "TBTC", "LBTC", "KBTC", "WETH", "WBETH", "STETH", "WSTETH", "RETH", "CBETH", "WEETH"}

# 카테고리: (필터 묶음, 한국어 설명, 영문 설명, 위험 배지)
#   묶음: L1 · L2 · DeFi · AI · Meme · Infra · Etc
CATEGORY = {
    "ETH": ("L1", "L1 · 스마트 컨트랙트", "L1 · smart contracts", None),
    "BNB": ("L1", "L1 · 거래소 체인", "L1 · exchange chain", None),
    "XRP": ("L1", "L1 · 결제·송금", "L1 · payments", None),
    "SOL": ("L1", "L1 · 고성능 체인", "L1 · high-throughput chain", None),
    "TRX": ("L1", "L1 · TRON", "L1 · TRON", None),
    "HYPE": ("L1", "L1 · 탈중앙 거래소", "L1 · on-chain exchange", "high"),
    "ZEC": ("L1", "프라이버시", "Privacy coin", None),
    "LEO": ("Etc", "거래소 토큰 · 비상장", "Exchange token", "low-liq"),
    "DOGE": ("Meme", "밈 · 최초의 밈코인", "Meme · the original", "meme"),
    "XMR": ("L1", "프라이버시 · 모네로", "Privacy · Monero", None),
    "LINK": ("Infra", "오라클 · 데이터", "Oracle · data", None),
    "ADA": ("L1", "L1 · 카르다노", "L1 · Cardano", None),
    "XLM": ("L1", "L1 · 결제·송금", "L1 · payments", None),
    "NEAR": ("L1", "L1 · AI 친화 체인", "L1 · AI-friendly chain", None),
    "BCH": ("L1", "L1 · 비트코인 포크", "L1 · Bitcoin fork", None),
    "CC": ("Etc", "기관용 프라이빗 체인", "Institutional chain", "low-liq"),
    "LTC": ("L1", "결제 · 비트코인 포크", "Payments · Bitcoin fork", None),
    "AVAX": ("L1", "L1 · 서브넷", "L1 · subnets", None),
    "SUI": ("L1", "L1 · Move 언어", "L1 · Move language", None),
    "UNI": ("DeFi", "DeFi · 탈중앙 거래소", "DeFi · DEX", None),
    "GRAM": ("L1", "L1 · 텔레그램 생태계", "L1 · Telegram ecosystem", "high"),
    "HBAR": ("L1", "L1 · 기업용 해시그래프", "L1 · enterprise hashgraph", None),
    "SHIB": ("Meme", "밈 · 시바이누", "Meme · Shiba Inu", "meme"),
    "CRO": ("L1", "L1 · 크립토닷컴 체인", "L1 · Crypto.com chain", None),
    "TAO": ("AI", "AI · 분산 학습", "AI · decentralized training", None),
    "QNT": ("Infra", "인프라 · 상호운용", "Infra · interoperability", None),
    "OKB": ("Etc", "거래소 토큰 · OKX", "Exchange token · OKX", None),
    "PEPE": ("Meme", "밈 · PEPE", "Meme · PEPE", "meme"),
    "ENA": ("DeFi", "DeFi · 합성 달러", "DeFi · synthetic dollar", None),
    "M": ("Meme", "밈 · MemeCore", "Meme · MemeCore", "meme"),
    "AAVE": ("DeFi", "DeFi · 렌딩", "DeFi · lending", None),
    "BTW": ("Etc", "신규 · 고희석", "New listing · high dilution", "high"),
    "RAIN": ("Etc", "결제 카드 · 신규", "Payments card · new", "high"),
    "JST": ("DeFi", "DeFi · TRON", "DeFi · TRON", None),
    "HTX": ("Etc", "거래소 토큰 · HTX", "Exchange token · HTX", None),
    "PIEVERSE": ("Etc", "신규 · 고희석", "New listing · high dilution", "high"),
    "VVV": ("AI", "AI · Venice", "AI · Venice", None),
    "ONDO": ("DeFi", "RWA · 토큰화 국채", "RWA · tokenized treasuries", None),
    "FET": ("AI", "AI · 에이전트", "AI · agents", None),
    "RENDER": ("AI", "AI · GPU 렌더", "AI · GPU rendering", None),
    "ARB": ("L2", "L2 · Arbitrum", "L2 · Arbitrum", None),
    "OP": ("L2", "L2 · Optimism", "L2 · Optimism", None),
    "TIA": ("Infra", "모듈러 DA", "Modular DA", None),
    "DOT": ("L1", "L1 · 파라체인", "L1 · parachains", None),
    "ATOM": ("L1", "L1 · 코스모스 허브", "L1 · Cosmos hub", None),
    "ETC": ("L1", "L1 · 이더리움 클래식", "L1 · Ethereum Classic", None),
    "FIL": ("Infra", "스토리지", "Storage", None),
    "INJ": ("DeFi", "DeFi · 인젝티브", "DeFi · Injective", None),
    "SEI": ("L1", "L1 · Sei", "L1 · Sei", None),
    "APT": ("L1", "L1 · Aptos", "L1 · Aptos", None),
    "ICP": ("L1", "L1 · 인터넷 컴퓨터", "L1 · Internet Computer", None),
    "POL": ("L2", "L2 · Polygon", "L2 · Polygon", None),
    "MKR": ("DeFi", "DeFi · DAI 발행", "DeFi · DAI issuer", None),
    "LDO": ("DeFi", "DeFi · 리퀴드 스테이킹", "DeFi · liquid staking", None),
    "CRV": ("DeFi", "DeFi · 스테이블 스왑", "DeFi · stable swaps", None),
    "WLD": ("AI", "AI · 월드", "AI · World", "high"),
    "DEXE": ("DeFi", "DeFi · 자동화", "DeFi · automation", None),
    "KAS": ("L1", "L1 · Kaspa", "L1 · Kaspa", None),
    "XDC": ("L1", "L1 · 기업 결제", "L1 · enterprise payments", None),
    "FLR": ("L1", "L1 · 데이터 오라클", "L1 · data oracle", None),
    "ALGO": ("L1", "L1 · 알고랜드", "L1 · Algorand", None),
    "VET": ("L1", "L1 · 공급망", "L1 · supply chain", None),
    "STX": ("L2", "L2 · 비트코인 L2", "L2 · Bitcoin L2", None),
    "IMX": ("L2", "L2 · 게임", "L2 · gaming", None),
    "WBT": ("Etc", "거래소 토큰 · WhiteBIT", "Exchange token · WhiteBIT", None),
    "PUMP": ("DeFi", "DeFi · 토큰 런치패드", "DeFi · token launchpad", "high"),
    "MORPHO": ("DeFi", "DeFi · 렌딩", "DeFi · lending", None),
    "SKY": ("DeFi", "DeFi · DAI 생태계", "DeFi · DAI ecosystem", None),
    "ASTER": ("DeFi", "DeFi · 탈중앙 거래소", "DeFi · DEX", "high"),
    "NIGHT": ("L1", "L1 · 프라이버시", "L1 · privacy", "high"),
    "GT": ("Etc", "거래소 토큰 · Gate", "Exchange token · Gate", None),
    "LIT": ("DeFi", "DeFi · 영구 선물 거래소", "DeFi · perp DEX", None),
    "JUP": ("DeFi", "DeFi · Solana 거래소", "DeFi · Solana DEX", None),
    "PI": ("L1", "L1 · Pi Network", "L1 · Pi Network", None),
    "MNT": ("L2", "L2 · Mantle", "L2 · Mantle", None),
    "CAKE": ("DeFi", "DeFi · BNB 체인 거래소", "DeFi · BNB Chain DEX", None),
    "币安人生": ("Meme", "밈 · BinanceLife", "Meme · BinanceLife", "meme"),
    "PEARL": ("AI", "AI · Pearl", "AI · Pearl", None),
}


def get_json(url, tries=3, wait=3):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=30) as fh:
                return json.loads(fh.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            last = e
            if e.code in (429, 503):
                time.sleep(wait * (i + 2))
                continue
            raise
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(wait)
    raise last


def is_stable(c):
    sym = c["symbol"].upper()
    if sym in STABLECOINS or sym in GOLD_TOKENS or sym in WRAPPED:
        return True
    price = c.get("current_price") or 0
    c7 = c.get("price_change_percentage_7d_in_currency")
    c24 = c.get("price_change_percentage_24h")
    if 0.97 <= price <= 1.03 and abs(c24 or 0) < 0.6 and abs(c7 or 0) < 1.2:
        return True          # 1달러 고정 토큰
    if 1.0 <= price <= 1.2 and abs(c7 or 0) < 0.4:
        return True          # 토큰화 펀드·수익형 달러
    return False


# ---------------------------------------------------------------- 일봉
def day(ts_ms):
    return dt.datetime.fromtimestamp(ts_ms / 1000, dt.timezone.utc).date()


def candles_coingecko(cid, days=12):
    j = get_json("https://api.coingecko.com/api/v3/coins/%s/market_chart?vs_currency=usd&days=%d&interval=daily"
                 % (cid, days), tries=1)
    return {day(t): float(p) for t, p in j.get("prices", []) if p}, "CoinGecko"


def candles_coingecko_slow(cid):
    """429에 걸리면 잠시 기다렸다가 한 번 더 시도한다(무료 API는 분당 호출 수가 적다)."""
    try:
        return candles_coingecko(cid)
    except Exception:
        time.sleep(35)
        return candles_coingecko(cid)


def candles_coinbase(sym):
    j = get_json("https://api.exchange.coinbase.com/products/%s-USD/candles?granularity=86400" % sym, tries=1)
    return {day(r[0]): float(r[4]) for r in j}, "Coinbase"


def candles_okx(sym):
    j = get_json("https://www.okx.com/api/v5/market/candles?instId=%s-USDT&bar=1D&limit=13" % sym, tries=1)
    return {day(int(r[0])): float(r[4]) for r in j.get("data", [])}, "OKX"


def candles_bitfinex(sym):
    j = get_json("https://api-pub.bitfinex.com/v2/candles/trade:1D:t%sUSD/hist?limit=13" % sym, tries=1)
    return {day(r[0]): float(r[2]) for r in j}, "Bitfinex"


def candles_htx(sym):
    j = get_json("https://api.huobi.pro/market/history/kline?symbol=%susdt&period=1day&size=13" % sym.lower(), tries=1)
    return {day(r["id"] * 1000): float(r["close"]) for r in j.get("data", [])}, "HTX"


def build_record(c, closes, src, basis, today, fx):
    sym = c["symbol"].upper()
    spark = []
    for k in range(10, -1, -1):
        d = today - dt.timedelta(days=k)
        if d in closes:
            spark.append({"d": d.isoformat(), "p": closes[d]})
    cat, desc_ko, desc_en, risk = CATEGORY.get(sym, ("Etc", "기타 · 분류 없음", "Other", None))
    price = float(c["current_price"])
    base = closes[basis]
    return {
        "symbol": sym,
        "name": c["name"],
        "id": c["id"],
        "category": cat,
        "category_label": desc_ko,
        "category_label_en": desc_en,
        "risk": risk,
        "price": price,
        "market_cap": c["market_cap"],
        "fdv": c.get("fully_diluted_valuation") or None,
        "volume_24h": c.get("total_volume"),
        "change_24h": c.get("price_change_percentage_24h"),
        "change_7d": c.get("price_change_percentage_7d_in_currency"),
        "change_30d": c.get("price_change_percentage_30d_in_currency"),
        "ath": c.get("ath"),
        "ath_change": c.get("ath_change_percentage"),
        "ath_date": (c.get("ath_date") or "")[:10],
        "circulating_supply": c.get("circulating_supply"),
        "total_supply": c.get("total_supply") or c.get("max_supply"),
        "price_basis": base,
        "change_10d": round((price / base - 1) * 100, 2),
        "basis_date": basis.isoformat(),
        "basis_source": src,
        "spark": spark,
    }


def collect_closes(coin, basis, today):
    """basis(10일 전) ~ today 구간 종가. 성공한 소스의 (날짜→종가, 소스명) 반환."""
    sym = coin["symbol"].upper()
    cid = coin["id"]
    attempts = [
        (lambda: candles_coingecko(cid), "CoinGecko"),
        (lambda: candles_coinbase(sym), "Coinbase"),
        (lambda: candles_okx(sym), "OKX"),
        (lambda: candles_bitfinex(sym), "Bitfinex"),
        (lambda: candles_htx(sym), "HTX"),
    ]
    best = None
    for fn, name in attempts:
        try:
            data, src = fn()
        except Exception as e:  # noqa: BLE001
            print("      · %s 실패: %s" % (name, str(e)[:80]))
            continue
        if not data or basis not in data:
            missing = "기준일 없음" if data else "응답 비어 있음"
            print("      · %s: %s" % (name, missing))
            continue
        return data, src
    return best, None


def main():
    now = dt.datetime.now(dt.timezone.utc)
    today = now.date()
    basis = today - dt.timedelta(days=10)

    print("1) CoinGecko markets 상위 250개")
    mk = get_json("https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&order=market_cap_desc"
                  "&per_page=250&page=1&price_change_percentage=24h,7d,30d&sparkline=false")
    mk = [c for c in mk if c.get("market_cap")]
    mk.sort(key=lambda c: c["market_cap"], reverse=True)

    alts, excluded = [], []
    for c in mk:
        if c["symbol"].upper() == "BTC":
            excluded.append((c["symbol"].upper(), c["name"], "비트코인"))
            continue
        if is_stable(c):
            excluded.append((c["symbol"].upper(), c["name"], "스테이블·금·랩"))
            continue
        alts.append(c)

    print("   알트 후보 %d개 (제외 %d개)" % (len(alts), len(excluded)))
    picked = alts[:KEEP]   # 표시 30 + 순위 변동 대비 여유 30개(나중에 30위로 들어와도 기준가가 있도록)

    fx = None
    try:
        fx = float(get_json("https://open.er-api.com/v6/latest/USD", tries=2)["rates"]["KRW"])
    except Exception:  # noqa: BLE001
        try:
            fx = float(get_json("https://api.coingecko.com/api/v3/simple/price?ids=tether&vs_currencies=krw",
                                tries=1)["tether"]["krw"])
        except Exception:  # noqa: BLE001
            fx = 1317.5
    print("   USD/KRW %.2f" % fx)

    coins = []
    pending = []
    for i, c in enumerate(picked, start=1):
        sym = c["symbol"].upper()
        print("2-%02d) %s %s" % (i, sym, c["name"]))
        closes, src = collect_closes(c, basis, today)
        if not closes or basis not in closes:
            print("      ! 10일 종가를 못 받음 — 마지막에 한 번 더 시도")
            pending.append(c)
            continue
        coins.append(build_record(c, closes, src, basis, today, fx))
        print("      10일 전 %s %.6f → %.2f%% (%s)" % (basis, closes[basis], coins[-1]["change_10d"], src))
        time.sleep(1.2 if src == "CoinGecko" else 0.3)

    for c in pending:
        print("3) 재시도 %s %s" % (c["symbol"].upper(), c["name"]))
        try:
            closes = candles_coingecko_slow(c["id"])
        except Exception as e:  # noqa: BLE001
            print("      ! 실패:", str(e)[:80])
            continue
        if not closes or basis not in closes:
            print("      ! 기준일 없음")
            continue
        coins.append(build_record(c, closes, "CoinGecko", basis, today, fx))
        print("      10일 전 %s %.6f → %.2f%% (CoinGecko)" % (basis, closes[basis], coins[-1]["change_10d"]))

    coins.sort(key=lambda r: r["market_cap"], reverse=True)
    coins = coins[:KEEP]
    for n, c in enumerate(coins, start=1):
        c["rank"] = n

    dom = None
    try:
        dom = get_json("https://api.coingecko.com/api/v3/global", tries=3, wait=10)["data"]["market_cap_percentage"]["btc"]
    except Exception:  # noqa: BLE001
        try:
            dom = json.load(open(OUT, encoding="utf-8")).get("btc_dominance")
        except Exception:  # noqa: BLE001
            dom = None

    payload = {
        "generated_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "as_of_utc": today.isoformat(),
        "basis_date": basis.isoformat(),
        "fx_usd_krw": round(fx, 2),
        "btc_dominance": round(dom, 2) if dom else None,
        "source_note": "시총·가격: CoinGecko markets / 10일 전 종가: CoinGecko 일봉, 없으면 거래소 일봉",
        "excluded_rules": [
            "비트코인(BTC)과 랩드 BTC",
            "스테이블코인(USDT·USDC·DAI·USDe·PYUSD·RLUSD 등)과 1달러 고정 토큰",
            "금 토큰(XAUT·PAXG)과 토큰화 펀드(BUIDL·USYC·USDY 등)",
            "유동성 스테이킹 파생(stETH·wBETH 등)",
        ],
        "excluded": [{"symbol": s, "name": n, "reason": r} for s, n, r in excluded[:12]],
        "coins": coins,
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=1)
    print("\n저장: %s (%d개 코인)" % (os.path.relpath(OUT, ROOT), len(coins)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
