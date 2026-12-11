"""MVRV 타일 신호등 4단계 확인용 임시 프로브(로컬). now.z를 2.4 / 3.2로 바꿔 클래스·문구 확인."""
import asyncio
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cycle", "mvrv")


async def main():
    serve()
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for z in (2.4, 3.2):
            pg = await b.new_page(viewport={"width": 1440, "height": 900})

            def make_handler(zv):
                async def handle(route, _req=None):
                    with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "data", "cycle-metrics.json"), encoding="utf-8") as fh:
                        j = json.load(fh)
                    j["now"]["z"] = zv
                    await route.fulfill(status=200, content_type="application/json", body=json.dumps(j))
                return handle

            await pg.route("**/assets/data/cycle-metrics.json", make_handler(z))
            await pg.goto("http://localhost:8899" + (os.environ.get("PATH_") or "/"), wait_until="domcontentloaded")
            await pg.wait_for_timeout(3000)
            info = await pg.evaluate("""() => {
              const t = document.getElementById('tile-mvrv');
              const svg = document.querySelector('#mvrvChart svg');
              return {cls: t.className, tag: document.getElementById('tagZ').textContent,
                      v: document.getElementById('sumZ').textContent, svg: !!svg};
            }""")
            print(z, info)
            grid = await pg.query_selector(".cyc-sum-grid")
            await grid.screenshot(path=os.path.join(OUT, f"tiles_{os.environ.get('PFX','')}z{z}.png"))
            await pg.close()
        await b.close()


asyncio.run(main())
