"""차트 1개씩 확대 캡처 — 레이아웃·라벨 확인용."""
import asyncio
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

BASE = "http://localhost:8899"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cycle", "parts")

SHOTS = [
    ("/", "#rainbow", "ko_rainbow"),
    ("/", "#ma-heat", "ko_maheat"),
    ("/", "#mvrv", "ko_mvrv"),
    ("/", "#sentiment", "ko_sent"),
    ("/en/", "#rainbow", "en_rainbow"),
    ("/en/", "#sentiment", "en_sent"),
]


async def main():
    os.makedirs(OUT, exist_ok=True)
    serve()
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for path, sel, name in SHOTS:
            for w, h, tag in [(1440, 900, "1440"), (390, 844, "390")]:
                pg = await b.new_page(viewport={"width": w, "height": h})
                await pg.goto(BASE + path, wait_until="domcontentloaded")
                await pg.wait_for_timeout(2200)
                el = await pg.query_selector(sel)
                await el.scroll_into_view_if_needed()
                await pg.wait_for_timeout(400)
                await el.screenshot(path=os.path.join(OUT, f"{name}_{tag}.png"))
                await pg.close()
        # 상단 히어로
        for path, name in [("/", "ko_hero"), ("/en/", "en_hero")]:
            pg = await b.new_page(viewport={"width": 1440, "height": 900})
            await pg.goto(BASE + path, wait_until="domcontentloaded")
            await pg.wait_for_timeout(2000)
            await pg.screenshot(path=os.path.join(OUT, name + "_1440.png"))
            await pg.close()
        await b.close()
    print("done")


asyncio.run(main())
