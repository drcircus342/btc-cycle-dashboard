import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve
from playwright.async_api import async_playwright
async def main():
    serve()
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox'])
        for w,h,tag in [(1440,900,'1440'),(390,844,'390')]:
            pg=await b.new_page(viewport={'width':w,'height':h})
            await pg.goto('http://localhost:8899/#pi', wait_until='networkidle'); await pg.wait_for_timeout(1500)
            el=await pg.query_selector('#pi'); await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(300)
            await el.screenshot(path=f'qa/cycle/parts/pi_{tag}.png')
            await pg.close()
        await b.close()
asyncio.run(main())
