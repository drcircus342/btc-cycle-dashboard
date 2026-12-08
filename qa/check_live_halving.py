"""라이브(www.bitcyclelab.com) 점검: 스크린샷 + JS 오류·모바일 넘침·자체 리소스 4xx/5xx."""
import asyncio, json, os, sys
from playwright.async_api import async_playwright

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hv")
BASE = "https://www.bitcyclelab.com"
PAGES = [("/halving.html", "live_ko"), ("/en/halving.html", "live_en")]


async def main():
    os.makedirs(OUT, exist_ok=True)
    bad_all = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for path, tag in PAGES:
            for w, h, wname in [(1440, 900, "desk"), (390, 844, "mob")]:
                pg = await b.new_page(viewport={"width": w, "height": h})
                errs, bad = [], []
                pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
                pg.on("console", lambda m: errs.append("console: " + m.text) if m.type == "error" else None)
                pg.on("response", lambda r: bad.append(f"{r.status} {r.url}") if (r.status >= 400 and "bitcyclelab.com" in r.url) else None)
                resp = await pg.goto(BASE + path, wait_until="networkidle", timeout=60000)
                await pg.wait_for_timeout(3500)
                info = await pg.evaluate("""() => ({
                  title: document.title,
                  h1: document.querySelector('h1')?.textContent.replace(/\\s+/g,' ').trim(),
                  block: document.querySelector('#hvBlock')?.textContent,
                  remain: document.querySelector('#hvRemain')?.textContent,
                  est: document.querySelector('#hvEstDate')?.textContent,
                  since: document.querySelector('#hvSinceDays')?.textContent,
                  chart: !!document.querySelector('#cycChartBox svg'),
                  simChart: !!document.querySelector('#hvChartBox svg'),
                  rows: document.querySelectorAll('#hvRows tr').length,
                  final: document.querySelector('#hvSimFinal')?.textContent,
                  ret: document.querySelector('#hvSimRet')?.textContent,
                  mdd: document.querySelector('#hvSimMdd')?.textContent,
                  ready: window.BTCHalving?.ready,
                  overflow: document.documentElement.scrollWidth - window.innerWidth
                })""")
                print(tag, wname, resp.status, json.dumps(info, ensure_ascii=False))
                print("   errors:", errs[:4], "bad:", bad[:4])
                if resp.status != 200 or errs or bad or info["overflow"] > 0:
                    bad_all.append((tag, wname, resp.status, errs[:3], bad[:3], info["overflow"]))
                await pg.screenshot(path=os.path.join(OUT, f"{tag}_{wname}_top.png"))
                await pg.screenshot(path=os.path.join(OUT, f"{tag}_{wname}_full.png"), full_page=True)
                await pg.close()
        await b.close()
    print()
    print("PROBLEMS:", bad_all if bad_all else "none")


asyncio.run(main())
