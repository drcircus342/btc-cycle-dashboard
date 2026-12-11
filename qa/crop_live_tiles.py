"""라이브 페이지의 요약 타일(신호등) 영역을 전체 페이지 캡처에서 잘라 저장한다."""
import asyncio
import os

os.environ.setdefault("LD_LIBRARY_PATH",
                      "/workspace/tmp/chrome-root/usr/lib/x86_64-linux-gnu:/workspace/tmp/chrome-root/lib/x86_64-linux-gnu")

from playwright.async_api import async_playwright  # noqa: E402
from PIL import Image  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cycle", "live")
PAGES = [("/", "ko"), ("/en/", "en")]
VIEWS = [(1440, 900, "1440"), (390, 844, "390")]


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for path, lang in PAGES:
            for w, h, tag in VIEWS:
                pg = await b.new_page(viewport={"width": w, "height": h})
                await pg.goto("https://www.bitcyclelab.com" + path, wait_until="networkidle")
                await pg.wait_for_timeout(3000)
                png = os.path.join(OUT, f"live_{lang}_{tag}_page.png")
                await pg.screenshot(path=png, full_page=True)
                box = await pg.evaluate("""() => {
                  const one = (s) => { const e = document.querySelector(s); if (!e) return null;
                    const r = e.getBoundingClientRect();
                    return {x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height}; };
                  return {key: one('.cyc-light-key'), grid: one('.cyc-sum-grid')};
                }""")
                im = Image.open(png)
                k, g = box["key"], box["grid"]
                im.crop((int(k["x"]) - 6, int(k["y"]) - 10,
                         int(k["x"] + k["w"]) + 6, int(g["y"] + g["h"]) + 12)).save(
                    os.path.join(OUT, f"rainbow_powerlaw_tiles_{lang}_{tag}.png"))
                await pg.close()
        await b.close()
    print("cropped")


asyncio.run(main())
