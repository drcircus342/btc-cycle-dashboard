"""좁은 화면(100px)에서 음수 rect 오류가 어느 차트에서 나는지 확인."""
import asyncio

from playwright.async_api import async_playwright


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for width in (100, 200, 320):
            pg = await b.new_page(viewport={"width": width, "height": 600})
            msgs = []
            pg.on("console", lambda m: msgs.append((m.text[:110], m.location.get("url", ""))) if m.type == "error" and "rect" in m.text else None)
            pg.on("pageerror", lambda e: msgs.append(("pageerror " + str(e)[:110], "")))
            await pg.goto("https://www.bitcyclelab.com/", wait_until="networkidle")
            await pg.wait_for_timeout(2500)
            print(width, msgs)
            await pg.close()
        await b.close()


asyncio.run(main())
