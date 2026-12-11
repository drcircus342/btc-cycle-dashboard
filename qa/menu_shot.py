import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve
from playwright.async_api import async_playwright
async def main():
    serve()
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':390,'height':844})
        await pg.goto('http://localhost:8899/', wait_until='domcontentloaded'); await pg.wait_for_timeout(800)
        await pg.click('.nav-toggle'); await pg.wait_for_timeout(300)
        await pg.screenshot(path='qa/cycle/parts/ko_menu_390.png')
        items=await pg.evaluate("()=>[...document.querySelectorAll('.site-nav a')].filter(a=>a.offsetParent).length")
        print('visible nav items', items)
        await b.close()
asyncio.run(main())
