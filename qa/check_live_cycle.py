"""라이브(www.bitcyclelab.com) 검증 — 차트 6종·네비 한 줄·콘솔 오류."""
import asyncio
import os
from playwright.async_api import async_playwright

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cycle", "live")
PAGES = ["/", "/bottom.html", "/peak.html", "/en/", "/en/bottom.html"]
VIEWS = [(1440, 900, "1440"), (390, 844, "390")]


async def main():
    os.makedirs(OUT, exist_ok=True)
    errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for path in PAGES:
            for w, h, tag in VIEWS:
                pg = await b.new_page(viewport={"width": w, "height": h})
                msgs = []
                pg.on("pageerror", lambda e: msgs.append(("pageerror", str(e))))
                pg.on("console", lambda m: msgs.append(("console", m.text)) if m.type == "error" else None)
                await pg.goto("https://www.bitcyclelab.com" + path, wait_until="networkidle")
                await pg.wait_for_timeout(2500)
                info = await pg.evaluate("""() => {
                  const nav = document.querySelector('.site-nav');
                  return {
                    navH: nav ? Math.round(nav.getBoundingClientRect().height) : null,
                    charts: [...document.querySelectorAll('[id$="Chart"], #fngGauge')].map(el => ({
                      id: el.id, h: Math.round(el.getBoundingClientRect().height), svg: !!el.querySelector('svg')
                    })),
                    price: (document.getElementById('btcUsd') || {}).textContent,
                    band: (document.getElementById('bandChip') || {}).textContent,
                    fng: (document.getElementById('sumFng') || {}).textContent,
                    overflow: document.documentElement.scrollWidth > window.innerWidth + 1
                  };
                }""")
                name = path.strip("/").replace("/", "_") or "index"
                await pg.screenshot(path=os.path.join(OUT, f"{name}_{tag}.png"), full_page=True)
                print(path, tag, "navH", info["navH"], "overflow", info["overflow"], "price", info["price"])
                print("   charts", [(c["id"], c["h"], c["svg"]) for c in info["charts"]])
                print("   band", info["band"], "| fng", info["fng"])
                for t, m in msgs:
                    errs.append((path, tag, t, m[:160]))
                    print("   !!", t, m[:160])
                await pg.close()
        await b.close()
    print("errors", len(errs))


asyncio.run(main())
