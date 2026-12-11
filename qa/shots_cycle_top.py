import asyncio, os, sys
sys.path.insert(0, 'qa')
from serve import serve
from playwright.async_api import async_playwright
OUT = 'qa/cycle/top'


async def main():
    serve()
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for w, h, tag in [(1440, 900, '1440'), (390, 844, '390'), (360, 740, '360')]:
            pg = await b.new_page(viewport={"width": w, "height": h}, device_scale_factor=2)
            await pg.goto('http://localhost:8899/', wait_until='networkidle')
            await pg.wait_for_timeout(2500)
            for cid in ['cyclePosition', 'cycleTimeline', 'trendPosition']:
                el = await pg.query_selector('#' + cid)
                await el.screenshot(path=f'{OUT}/{cid}_{tag}.png')
            await pg.close()
        await b.close()

asyncio.run(main())
