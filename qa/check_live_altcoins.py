#!/usr/bin/env python3
"""라이브(www.bitcyclelab.com) 점검: 스크린샷 + JS 오류·모바일 넘침·자체 리소스 4xx/5xx."""
import asyncio
import json
import os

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

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "alt")
BASE = "https://www.bitcyclelab.com"
PAGES = [("/altcoins.html", "live_ko"), ("/en/altcoins.html", "live_en")]


async def main():
    os.makedirs(OUT, exist_ok=True)
    bad_all = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for path, tag in PAGES:
            for w, h, wname in [(1440, 900, "desk"), (390, 844, "mob")]:
                pg = await b.new_page(viewport={"width": w, "height": h})
                errs, bad, noisy = [], [], []
                pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))

                def _console(m):
                    if m.type != "error":
                        return
                    if ("coingecko" in m.text.lower() or "coinpaprika" in m.text.lower() or "CORS" in m.text
                            or "429" in m.text or "ERR_FAILED" in m.text or "Failed to load resource" in m.text):
                        noisy.append(m.text[:100])
                    else:
                        errs.append("console: " + m.text)

                pg.on("console", _console)
                pg.on("response", lambda r: bad.append(f"{r.status} {r.url}") if (r.status >= 400 and "bitcyclelab.com" in r.url) else None)
                resp = await pg.goto(BASE + path, wait_until="networkidle", timeout=60000)
                await pg.wait_for_timeout(4000)
                info = await pg.evaluate("""() => ({
                  title: document.title,
                  h1: document.querySelector('h1')?.textContent.replace(/\\s+/g,' ').trim(),
                  rows: document.querySelectorAll('#altRows tr').length,
                  first: document.querySelector('#altRows tr')?.innerText.replace(/\\n/g,' | ').slice(0,120),
                  cards: document.querySelectorAll('.alt-card').length,
                  warn: !!document.querySelector('.alt-warn'),
                  checks: document.querySelectorAll('.alt-check').length,
                  kpiUp: document.querySelector('#altKpiUp')?.textContent,
                  kpiMed: document.querySelector('#altKpiMedian')?.textContent,
                  kpiDom: document.querySelector('#altKpiDom')?.textContent,
                  status: document.querySelector('#altStatusText')?.textContent,
                  mode: window.BTCAlts?.state?.mode,
                  basis: document.querySelector('#altBasisNote')?.textContent,
                  spark: document.querySelectorAll('.alt-spark svg').length,
                  overflow: document.documentElement.scrollWidth - window.innerWidth,
                  ld: document.querySelectorAll('script[type="application/ld+json"]').length
                })""")
                print(tag, wname, resp.status, json.dumps(info, ensure_ascii=False))
                print("   errors:", errs[:4], "bad:", bad[:4], "apiNoise:", len(noisy))
                if resp.status != 200 or errs or bad or info["overflow"] > 0 or info["rows"] < 30 or not info["warn"]:
                    bad_all.append((tag, wname, resp.status, errs[:3], bad[:3], info["overflow"], info["rows"]))
                await pg.evaluate("() => window.scrollTo(0,0)")
                await pg.wait_for_timeout(300)
                await pg.screenshot(path=os.path.join(OUT, f"{tag}_{wname}_top.png"))
                await pg.screenshot(path=os.path.join(OUT, f"{tag}_{wname}_full.png"), full_page=True)
                rank = await pg.query_selector("#ranking")
                if rank:
                    await rank.scroll_into_view_if_needed()
                    await pg.wait_for_timeout(400)
                    await pg.screenshot(path=os.path.join(OUT, f"{tag}_{wname}_ranking.png"))
                await pg.close()
        await b.close()
    print()
    print("PROBLEMS:", bad_all if bad_all else "없음")


asyncio.run(main())
