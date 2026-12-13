import asyncio, os, sys
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve, PORT
async def main(paths, width=1440):
    serve()
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for path in paths:
            ctx = await b.new_context(viewport={"width": width, "height": 900})
            pg = await ctx.new_page()
            await pg.goto(f"http://127.0.0.1:{PORT}" + path, wait_until="domcontentloaded")
            await pg.wait_for_timeout(900)
            print(path, await pg.evaluate("""() => {
              const g = s => { const e=document.querySelector(s); if(!e) return null; const r=e.getBoundingClientRect(); const cs=getComputedStyle(e); return [Math.round(r.left),Math.round(r.right),Math.round(r.width), cs.display, cs.position, cs.flexWrap]; };
              return {hdr:g('.header-inner'), nav:g('.site-nav'), sw:g('.lang-switch'), brand:g('.brand')};
            }"""))
            await ctx.close()
        await b.close()
asyncio.run(main([a for a in sys.argv[1:] if a.startswith('/')]))
