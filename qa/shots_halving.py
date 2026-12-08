"""halving.html / en/halving.html 스크린샷 + 기본 동작 점검 (데스크톱 1440 · 모바일 390)"""
import asyncio, json, sys, os
from playwright.async_api import async_playwright
from serve import serve, PORT

BASE = f"http://127.0.0.1:{PORT}"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hv")

PAGES = [("/halving.html", "ko"), ("/en/halving.html", "en")]


async def main():
    os.makedirs(OUT, exist_ok=True)
    serve()
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for path, tag in PAGES:
            for w, h, wname in [(1440, 900, "desk"), (390, 844, "mob")]:
                pg = await b.new_page(viewport={"width": w, "height": h})
                errs, bad = [], []
                pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
                pg.on("console", lambda m: errs.append("console: " + m.text) if m.type == "error" else None)
                pg.on("response", lambda r: bad.append(f"{r.status} {r.url}") if (r.status >= 400 and (r.url.startswith(BASE) or "bitcyclelab.com" in r.url)) else None)
                await pg.goto(BASE + path, wait_until="networkidle", timeout=60000)
                await pg.wait_for_timeout(3500)
                info = await pg.evaluate("""() => ({
                  title: document.title,
                  remain: document.querySelector('#hvRemain')?.textContent,
                  block: document.querySelector('#hvBlock')?.textContent,
                  est: document.querySelector('#hvEstDate')?.textContent,
                  since: document.querySelector('#hvSinceMonths')?.textContent,
                  phase: document.querySelector('#hvPhaseNow')?.textContent,
                  chart: !!document.querySelector('#cycChartBox svg'),
                  simChart: !!document.querySelector('#hvChartBox svg'),
                  rows: document.querySelectorAll('#hvRows tr').length,
                  final: document.querySelector('#hvSimFinal')?.textContent,
                  ret: document.querySelector('#hvSimRet')?.textContent,
                  cagr: document.querySelector('#hvSimCagr')?.textContent,
                  mdd: document.querySelector('#hvSimMdd')?.textContent,
                  ready: window.BTCHalving?.ready,
                  overflow: document.documentElement.scrollWidth - window.innerWidth
                })""")
                print(tag, wname, json.dumps(info, ensure_ascii=False))
                print("   errors:", errs[:5])
                print("   bad:", bad[:5])
                await pg.screenshot(path=os.path.join(OUT, f"{tag}_{wname}_top.png"))
                await pg.screenshot(path=os.path.join(OUT, f"{tag}_{wname}_full.png"), full_page=True)
                await pg.close()
        await b.close()


asyncio.run(main())
