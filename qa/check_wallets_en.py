"""Quick smoke: render the new English wallet pages, report JS errors and a screenshot."""
import asyncio, os, sys
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve, PORT

BASE = f"http://127.0.0.1:{PORT}"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "wallets-shots")
PAGES = ["/en/wallets.html", "/en/guides/bitcoin-wallet-transfer.html"]

async def main():
    os.makedirs(OUT, exist_ok=True)
    serve()
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for path in PAGES:
            ctx = await b.new_context(viewport={"width": 1440, "height": 1000})
            pg = await ctx.new_page()
            errs = []
            pg.on("console", lambda m: errs.append(m.type + ": " + m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
            r = await pg.goto(BASE + path, wait_until="domcontentloaded")
            await pg.wait_for_timeout(1500)
            overflow = await pg.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
            name = path.strip("/").replace("/", "_")
            await pg.screenshot(path=os.path.join(OUT, name + ".png"), full_page=True)
            print(path, r.status, "overflow", overflow, "errors", errs[:4])
            await ctx.close()
        await b.close()

asyncio.run(main())
