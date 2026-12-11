"""중간 화면(1024)에서 MVRV 카드 배치·라벨 위치 확인용."""
import asyncio
import os

from playwright.async_api import async_playwright

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cycle", "mvrv")


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for w, h in ((1024, 900), (768, 900)):
            pg = await b.new_page(viewport={"width": w, "height": h})
            await pg.goto("https://www.bitcyclelab.com/", wait_until="networkidle")
            await pg.wait_for_timeout(2500)
            info = await pg.evaluate("""() => {
              const svg = document.querySelector('#mvrvChart svg');
              const t = [...svg.querySelectorAll('text')].filter(e => /매도|과열|\\.0$/.test(e.textContent));
              const vb = svg.getBoundingClientRect();
              return {chartW: Math.round(vb.width), labels: t.map(e => {
                const b = e.getBoundingClientRect();
                return [e.textContent, Math.round(b.x - vb.x), Math.round(b.x + b.width - vb.x)];
              })};
            }""")
            print(w, info)
            sec = await pg.query_selector("#mvrv")
            await sec.screenshot(path=os.path.join(OUT, f"live_{w}.png"))
            await pg.close()
        await b.close()


asyncio.run(main())
