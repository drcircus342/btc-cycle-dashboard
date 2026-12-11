"""라이브 콘솔 오류 위치 추적 — negative rect width 오류가 어느 파일·줄에서 나는지."""
import asyncio

from playwright.async_api import async_playwright


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1440, "height": 900})
        pg.on("console", lambda m: print("console", m.type, m.location, m.text[:120]) if m.type == "error" else None)
        pg.on("pageerror", lambda e: print("pageerror", str(e)[:200]))
        await pg.goto("https://www.bitcyclelab.com/", wait_until="networkidle")
        await pg.wait_for_timeout(3000)
        await b.close()


asyncio.run(main())
