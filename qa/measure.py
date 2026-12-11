import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve
from playwright.async_api import async_playwright
async def main():
    serve()
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox'])
        for w in (1440, 1024, 390):
            pg=await b.new_page(viewport={'width':w,'height':900})
            await pg.goto('http://localhost:8899/', wait_until='networkidle'); await pg.wait_for_timeout(1500)
            r=await pg.evaluate("""() => [['rainbowChart','maHeatChart','mayerChart','mvrvChart','piChart','cycleChart','fngGauge'].map(id=>{const e=document.getElementById(id); const b=e.getBoundingClientRect(); return id+':'+Math.round(b.width)+'x'+Math.round(b.height);})]""")
            print(w, r)
            await pg.close()
        await b.close()
asyncio.run(main())
