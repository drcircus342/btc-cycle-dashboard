"""네비게이션 줄바꿈·가로 넘침 검사 (1440 ~ 390)."""
import asyncio
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402


async def main():
    serve()
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for path in ["/", "/en/"]:
            for w in (1440, 1200, 1120, 1000, 960, 860, 800, 760, 390):
                pg = await b.new_page(viewport={"width": w, "height": 900})
                await pg.goto("http://localhost:8899" + path, wait_until="domcontentloaded")
                await pg.wait_for_timeout(350)
                r = await pg.evaluate("""() => {const n=document.querySelector('.site-nav'); const rect=n.getBoundingClientRect();
                  const tops=new Set([...n.children].map(a=>Math.round(a.getBoundingClientRect().top)));
                  return {h:Math.round(rect.height), rows:tops.size, w:Math.round(rect.width), display:getComputedStyle(n).display,
                          overflow: document.documentElement.scrollWidth > window.innerWidth+1};}""")
                print(path, w, r)
                await pg.close()
        await b.close()


asyncio.run(main())
