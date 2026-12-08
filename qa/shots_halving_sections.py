import asyncio, os
from playwright.async_api import async_playwright
from serve import serve, PORT

BASE = f"http://127.0.0.1:{PORT}"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hv")

async def main():
    os.makedirs(OUT, exist_ok=True)
    serve()
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1440, "height": 1000})
        await pg.goto(BASE + "/halving.html", wait_until="networkidle")
        await pg.wait_for_timeout(3000)
        for sel, name in [("#clock", "clock"), ("#history", "history"), ("#simulator", "simulator")]:
            el = await pg.query_selector(sel)
            await el.scroll_into_view_if_needed()
            await pg.wait_for_timeout(300)
            await el.screenshot(path=os.path.join(OUT, f"el_{name}.png"))
        await b.close()

asyncio.run(main())
