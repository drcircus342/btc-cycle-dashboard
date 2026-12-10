"""Live check for the 2026-12-10 redesign (www.bitcyclelab.com).

    LD_LIBRARY_PATH=/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu \
      python3 qa/check_live_comic.py

No local server: this hits the deployed site, so it also confirms what Vercel serves.
"""
import asyncio
import base64
import os
import sys

from playwright.async_api import async_playwright

BASE = "https://www.bitcyclelab.com"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "comic", "live")
problems = []


def check(cond, what):
    if not cond:
        problems.append(what)
        print("  ! " + what)


async def main():
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for path in ("/", "/halving.html", "/altcoins.html", "/peak.html", "/en/", "/en/peak.html"):
            ctx = await browser.new_context(viewport={"width": 1440, "height": 1000})
            page = await ctx.new_page()
            errs = []
            page.on("pageerror", lambda e: errs.append(str(e)))
            await page.goto(BASE + path, wait_until="domcontentloaded")
            await page.wait_for_timeout(4000)
            info = await page.evaluate("""() => {
              const el = id => document.getElementById(id);
              const svg = id => el(id) ? el(id).querySelectorAll('svg').length : -1;
              const cv = el('comicCanvas');
              return {
                price: svg('priceChart'), bottom: svg('bottomChart'),
                dom: svg('domChart'), win: svg('hvWinChart'),
                dday: (el('hvDaysNum') || {}).textContent || null,
                est: (el('hvEstDate') || {}).textContent || null,
                comic: cv ? cv.toDataURL('image/png').length : -1,
                overflow: document.documentElement.scrollWidth - window.innerWidth,
                mddType: (el('mddTrough') || {}).type,
                mddVal: (el('mddTrough') || {}).value
              };
            }""")
            print(path, info, "errs:", errs)
            check(not errs, f"{path}: pageerror {errs[:2]}")
            check(info["overflow"] <= 0, f"{path}: overflow {info['overflow']}")
            if path in ("/", "/en/"):
                check(info["price"] == 1, f"{path}: price chart")
                check(info["bottom"] >= 1, f"{path}: bottom chart")
                check(info["mddType"] == "text" and "," in (info["mddVal"] or ""), f"{path}: comma input {info['mddVal']}")
            if "halving" in path:
                check(info["win"] >= 1, f"{path}: halving window chart")
                check(bool(info["dday"]), f"{path}: D-day")
            if "altcoins" in path:
                check(info["dom"] >= 1, f"{path}: dominance chart")
            if "peak" in path:
                check(info["comic"] > 40000, f"{path}: comic canvas")
                png = await page.evaluate("() => window.BTCComic.png('square')")
                name = "live-comic-" + ("en-" if path.startswith("/en") else "") + "1080.png"
                with open(os.path.join(OUT, name), "wb") as fh:
                    fh.write(base64.b64decode(png.split(",")[1]))
                print("   saved", name, len(png))
            await ctx.close()
        await browser.close()
    print("\n".join(problems) if problems else "LIVE OK — no problems found")
    sys.exit(1 if problems else 0)


asyncio.run(main())
