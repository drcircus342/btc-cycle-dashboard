#!/usr/bin/env python3
"""altcoins.html 검증: 데이터 정합성 + 로컬 렌더(데스크톱·모바일) + 상호작용.

1) assets/data/altcoins-snapshot.json 만 보고 규칙을 파이썬으로 다시 확인한다.
2) 로컬 서버에서 한국어·영문 페이지를 띄워 JS 오류 0, 가로 넘침 0, 자체 리소스 4xx/5xx 0,
   경고 배너 노출, TOP 30 표 렌더, 정렬·필터·통화 전환 동작을 확인하고 스크린샷을 남긴다.
"""
import asyncio
import json
import math
import os
import sys

# 이 환경의 headless Chromium은 시스템 라이브러리가 일부 빠져 있어, 미리 받아 둔 사본을 쓴다.
_LIBDIRS = [
    "/workspace/.cache/chromedeps/sysroot/usr/lib/x86_64-linux-gnu",
    "/workspace/.cache/chromedeps/sysroot/lib/x86_64-linux-gnu",
    "/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu",
    "/workspace/.qa-libs/ext/lib/x86_64-linux-gnu",
]
_extra = ":".join(d for d in _LIBDIRS if os.path.isdir(d))
if _extra:
    os.environ["LD_LIBRARY_PATH"] = _extra + (":" + os.environ["LD_LIBRARY_PATH"] if os.environ.get("LD_LIBRARY_PATH") else "")

from playwright.async_api import async_playwright

from serve import serve, PORT, ROOT

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "alt")
BASE = f"http://127.0.0.1:{PORT}"
SNAP = os.path.join(ROOT, "assets", "data", "altcoins-snapshot.json")

STABLE = set("USDT USDC USDS USDE DAI FDUSD TUSD USDP GUSD FRAX LUSD PYUSD RLUSD USDG USD1 USDY USYC "
             "USDF USDD USDB USDX USD0 SUSDE SUSDS CRVUSD GHO EURC EURS EURSAFO USDT0 BFUSD U OUSD "
             "BUIDL FIGR_HELOC USTB USCC WUSD AUSD DOLA MIM ALUSD XUSD VAI USDH SUSD ZCHF AID YUSD MSUSD USR".split())
GOLD = set("XAUT PAXG KAU XAU XAUM DGX GOLD".split())
WRAPPED = set("WBTC CBBTC TBTC LBTC KBTC WBETH STETH WSTETH RETH CBETH WEETH".split())


def check_data():
    d = json.load(open(SNAP, encoding="utf-8"))
    coins = d["coins"]
    problems = []
    if len(coins) < 30:
        problems.append(f"코인 수 {len(coins)} < 30")
    seen = set()
    last_cap = None
    for c in coins:
        sym = c["symbol"].upper()
        if sym in seen:
            problems.append("중복 심볼 " + sym)
        seen.add(sym)
        if sym == "BTC" or sym in STABLE or sym in GOLD or sym in WRAPPED:
            problems.append("제외 대상이 포함됨: " + sym)
        calc = (c["price"] / c["price_basis"] - 1) * 100
        if abs(calc - c["change_10d"]) > 0.05:
            problems.append(f"{sym} 10일 수익률 불일치 {calc:.4f} vs {c['change_10d']}")
        if last_cap is not None and c["market_cap"] > last_cap * 1.0001:
            problems.append(f"{sym} 시총 정렬 깨짐")
        last_cap = c["market_cap"]
        if not c.get("spark") or len(c["spark"]) < 8:
            problems.append(f"{sym} 스파크 데이터 부족")
        if not c.get("category_label_en"):
            problems.append(f"{sym} 영문 카테고리 없음")
    ranks = [c["rank"] for c in coins]
    if ranks != list(range(1, len(coins) + 1)):
        problems.append("rank 연속성 오류")
    if not d.get("btc_dominance"):
        problems.append("BTC 도미넌스 없음")
    print(f"[data] 코인 {len(coins)}개 · 기준일 {d['basis_date']} · FX {d['fx_usd_krw']} · 도미넌스 {d.get('btc_dominance')}")
    print("[data] 문제:", problems if problems else "없음")
    return problems


async def check_page(pg, path, tag):
    errs, bad, noisy = [], [], []
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    def _console(m):
        if m.type != "error":
            return
        # 외부 시세 API의 429·CORS 응답은 폴백으로 처리되는 정상 잡음이라 따로 센다.
        if ("coingecko" in m.text.lower() or "coinpaprika" in m.text.lower() or "CORS" in m.text
                or "429" in m.text or "ERR_FAILED" in m.text or "Failed to load resource" in m.text):
            noisy.append(m.text[:120])
        else:
            errs.append("console: " + m.text)
    pg.on("console", _console)
    pg.on("response", lambda r: bad.append(f"{r.status} {r.url}") if r.status >= 400 and r.url.startswith(BASE) else None)
    resp = await pg.goto(BASE + path, wait_until="networkidle", timeout=60000)
    await pg.wait_for_timeout(3500)
    info = await pg.evaluate("""() => {
      const rows = document.querySelectorAll('#altRows tr');
      const first = rows[0] ? rows[0].innerText.replace(/\\n/g, ' | ') : null;
      return {
        title: document.title,
        h1: document.querySelector('h1') ? document.querySelector('h1').textContent.replace(/\\s+/g,' ').trim() : null,
        rows: rows.length,
        first,
        cards: document.querySelectorAll('.alt-card').length,
        warn: !!document.querySelector('.alt-warn'),
        warnVisible: document.querySelector('.alt-warn') ? document.querySelector('.alt-warn').getBoundingClientRect().height > 80 : false,
        checks: document.querySelectorAll('.alt-check').length,
        kpiUp: document.querySelector('#altKpiUp')?.textContent,
        kpiMed: document.querySelector('#altKpiMedian')?.textContent,
        kpiDom: document.querySelector('#altKpiDom')?.textContent,
        status: document.querySelector('#altStatusText')?.textContent,
        mode: window.BTCAlts?.state?.mode,
        coins: window.BTCAlts?.state?.coins?.length,
        basis: document.querySelector('#altBasisNote')?.textContent,
        overflow: document.documentElement.scrollWidth - window.innerWidth,
        spark: document.querySelectorAll('.alt-table .alt-spark svg').length
      };
    }""")
    print(f"[{tag}] {resp.status} {json.dumps(info, ensure_ascii=False)}")
    if errs:
        print(f"[{tag}] errors:", errs[:5])
    if noisy:
        info["apiNoise"] = len(noisy)
    if bad:
        print(f"[{tag}] bad:", bad[:5])
    return info, errs, bad


async def interact(pg, tag):
    """정렬·필터·통화·검색 동작 확인."""
    out = {}
    await pg.click('input[name="altSort"][value="ret"]', force=True)
    await pg.wait_for_timeout(400)
    out["sortRet"] = await pg.evaluate("""() => [...document.querySelectorAll('#altRows tr')].slice(0,3).map(r=>{
       const c=r.querySelectorAll('td'); return c.length>4 ? c[1].innerText.split('\\n')[0]+' '+c[4].innerText : r.innerText; })""")
    await pg.click('input[name="altCur"][value="krw"]', force=True)
    await pg.wait_for_timeout(400)
    out["krw"] = await pg.evaluate("""() => { const c=document.querySelectorAll('#altRows tr td'); return c.length>2 ? c[2].innerText : null; }""")
    await pg.click('input[name="altCur"][value="usd"]', force=True)
    await pg.click('input[name="altCat"][value="defi"]', force=True)
    await pg.wait_for_timeout(400)
    out["defi"] = await pg.evaluate("""() => [...document.querySelectorAll('#altRows tr')].map(r=>r.innerText.split('\\n')[0])""")
    await pg.click('input[name="altCat"][value="all"]', force=True)
    await pg.click('input[name="altCat"][value="risk"]', force=True)
    await pg.wait_for_timeout(300)
    out["risk"] = await pg.evaluate("""() => [...document.querySelectorAll('#altRows tr')].map(r=>r.innerText.split('\\n')[0])""")
    await pg.click('input[name="altCat"][value="all"]', force=True)
    await pg.fill('#altSearch', 'eth')
    await pg.wait_for_timeout(400)
    out["search"] = await pg.evaluate("""() => [...document.querySelectorAll('#altRows tr')].map(r=>r.innerText.split('\\n')[0])""")
    await pg.fill('#altSearch', 'zzzz')
    await pg.wait_for_timeout(300)
    out["empty"] = await pg.evaluate("""() => document.querySelector('#altRows').innerText.trim()""")
    await pg.fill('#altSearch', '')
    await pg.click('input[name="altSort"][value="cap"]', force=True)
    print(f"[{tag}] interact:", json.dumps(out, ensure_ascii=False))
    return out


async def main():
    os.makedirs(OUT, exist_ok=True)
    problems = check_data()
    httpd = serve()
    bad_pages = []
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(args=["--no-sandbox"])
            for path, tag in [("/altcoins.html", "ko"), ("/en/altcoins.html", "en")]:
                for w, h, wname in [(1440, 900, "desk"), (390, 844, "mob")]:
                    pg = await b.new_page(viewport={"width": w, "height": h})
                    info, errs, bad = await check_page(pg, path, f"{tag}-{wname}")
                    await pg.evaluate("() => window.scrollTo(0, 0)")
                    await pg.wait_for_timeout(300)
                    await pg.screenshot(path=os.path.join(OUT, f"{tag}_{wname}_top.png"))
                    await pg.screenshot(path=os.path.join(OUT, f"{tag}_{wname}_full.png"), full_page=True)
                    rank = await pg.query_selector("#ranking")
                    if rank:
                        await rank.scroll_into_view_if_needed()
                        await pg.wait_for_timeout(400)
                        await pg.screenshot(path=os.path.join(OUT, f"{tag}_{wname}_ranking.png"))
                        await pg.evaluate("() => window.scrollTo(0, 0)")
                    if wname == "desk":
                        await interact(pg, f"{tag}-{wname}")
                        await pg.evaluate("() => window.scrollTo(0, 0)")
                        await pg.wait_for_timeout(300)
                        await pg.screenshot(path=os.path.join(OUT, f"{tag}_{wname}_table.png"))
                        el = await pg.query_selector("#ranking")
                        if el:
                            await el.scroll_into_view_if_needed()
                            await pg.wait_for_timeout(300)
                            await pg.screenshot(path=os.path.join(OUT, f"{tag}_{wname}_ranking.png"))
                    warn = await pg.query_selector(".alt-warn")
                    if warn:
                        await warn.screenshot(path=os.path.join(OUT, f"{tag}_{wname}_warn.png"))
                    if info["overflow"] > 0 or errs or bad or info["rows"] == 0 or not info["warn"]:
                        bad_pages.append((tag, wname, info["overflow"], errs[:3], bad[:3], info["rows"]))
                    await pg.close()
            await b.close()
    finally:
        httpd.shutdown()
    print()
    print("PROBLEMS:", bad_pages if bad_pages else "없음")
    print("DATA PROBLEMS:", problems if problems else "없음")
    return 1 if (bad_pages or problems) else 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
