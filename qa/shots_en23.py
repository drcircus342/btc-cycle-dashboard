"""Screenshots of the English hub, a translated guide and the cashflow presets."""
import asyncio, os, sys
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve, PORT

BASE = f"http://127.0.0.1:{PORT}"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "en-full-shots")

async def main():
    os.makedirs(OUT, exist_ok=True)
    serve()
    async with async_playwright() as pw:
        b = await pw.chromium.launch(args=["--no-sandbox"])
        for path, name, w, full in (
            ("/en/guides/", "hub-desk", 1440, True),
            ("/en/guides/", "hub-mob", 390, True),
            ("/en/guides/dividend-etf-monthly-income.html", "guide21-desk", 1440, False),
            ("/en/guides/crypto-tax-22-percent-guide.html", "guide22-mob", 390, False),
            ("/en/cashflow.html", "cashflow-presets", 1440, False),
            ("/en/cashflow.html", "cashflow-presets-mob", 390, False),
        ):
            ctx = await b.new_context(viewport={"width": w, "height": 1100})
            page = await ctx.new_page()
            await page.goto(BASE + path, wait_until="domcontentloaded")
            await page.wait_for_timeout(2000)
            await page.screenshot(path=os.path.join(OUT, name + ".png"), full_page=full)
            await ctx.close()
            print("shot", name)
        await b.close()

asyncio.run(main())
