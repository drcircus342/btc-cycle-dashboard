import asyncio, os, sys
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve, PORT
async def main(path, width=1440):
    serve()
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={"width": width, "height": 1000})
        pg = await ctx.new_page()
        await pg.goto(f"http://127.0.0.1:{PORT}" + path, wait_until="domcontentloaded")
        await pg.wait_for_timeout(1200)
        out = await pg.evaluate("""() => [...document.querySelectorAll('body *')].filter(el => {
            const r = el.getBoundingClientRect();
            return r.width > 0 && (r.right > window.innerWidth + 2 || r.left < -2);
          }).slice(0, 12).map(el => [el.tagName + '.' + (el.className||''), Math.round(el.getBoundingClientRect().left), Math.round(el.getBoundingClientRect().right), (el.textContent||'').trim().slice(0,40)])""")
        for o in out: print(o)
        await b.close()
asyncio.run(main(sys.argv[1], int(sys.argv[2]) if len(sys.argv)>2 else 1440))
