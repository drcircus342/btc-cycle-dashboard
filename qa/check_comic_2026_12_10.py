"""QA for the 2026-12-10 redesign: charts, comic share, comma inputs (KR + EN).

  LD_LIBRARY_PATH=/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu \
    python3 qa/check_comic_2026_12_10.py [ko|en|charts|comic]

Every group starts its own static server on port 8899.
"""
import asyncio
import base64
import os
import sys
import time

from playwright.async_api import async_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve, PORT  # noqa: E402

BASE = f"http://127.0.0.1:{PORT}"
HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(HERE, "comic")
NOISE = ("Failed to load resource", "CORS policy", "net::ERR_", "Access to fetch at",
         "api.coingecko.com", "api.alternative.me", "mempool.space", "coinpaprika")

KO = ["/", "/peak.html", "/halving.html", "/altcoins.html", "/cashflow.html", "/strategies.html"]
EN = ["/en/", "/en/peak.html", "/en/halving.html", "/en/altcoins.html", "/en/cashflow.html", "/en/strategies.html"]

problems = []


def fail(where, what):
    problems.append(f"{where}: {what}")


async def page_errors(page):
    errs = []

    def on_console(m):
        if m.type != "error":
            return
        text = m.text or ""
        if any(n in text for n in NOISE):
            return
        errs.append("console: " + text)

    page.on("console", on_console)
    page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    return errs


async def audit(browser, path, width, errs, checks):
    ctx = await browser.new_context(viewport={"width": width, "height": 1000})
    page = await ctx.new_page()
    e = await page_errors(page)
    await page.goto(BASE + path + ("?t=" + str(int(time.time())) if "?" not in path else ""),
                    wait_until="domcontentloaded")
    await page.wait_for_timeout(3200)
    res = await page.evaluate("""() => {
      const de = document.documentElement;
      const bad = [...document.querySelectorAll('body *')].filter(el => {
        if (el.classList.contains('skip-link') || el.classList.contains('visually-hidden')) return false;
        const r = el.getBoundingClientRect();
        return r.width > 0 && (r.right > window.innerWidth + 2 || r.left < -2) &&
          !el.closest('.table-wrap, .bt-cmp-scroll, .st-cmp-scroll, .fib-ladder, .sns-share, .alt-cards');
      }).slice(0, 4).map(el => (el.tagName + '.' + (el.className || '')).slice(0, 70));
      const has = id => !!document.getElementById(id);
      const svgs = id => { const el = document.getElementById(id); return el ? el.querySelectorAll('svg').length : -1; };
      const paths = id => { const el = document.getElementById(id); return el ? el.querySelectorAll('svg path').length : -1; };
      const cv = document.getElementById('comicCanvas');
      return {
        overflow: de.scrollWidth - window.innerWidth,
        bad,
        priceSvg: svgs('priceChart'),
        bottomPaths: paths('bottomChart'),
        domPaths: paths('domChart'),
        winPaths: paths('hvWinChart'),
        checklist: has('checklist-section'),
        dday: (document.getElementById('hvDaysNum') || {}).textContent || null,
        hvRemain: has('hvRemain'),
        comic: cv ? cv.toDataURL('image/png').length : -1,
        snsBtns: document.querySelectorAll('.sns-share button').length,
        comicBtns: document.querySelectorAll('#comicActions button').length
      };
    }""")
    if res["overflow"] > 0:
        fail(f"{path}@{width}", f"horizontal overflow {res['overflow']}px {res['bad']}")
    if res["bad"]:
        fail(f"{path}@{width}", f"elements past the viewport {res['bad']}")
    if e:
        fail(f"{path}@{width}", "; ".join(e[:3]))
    for key, fn in checks.items():
        fn(res, path, width)
    await ctx.close()
    return res


def expect(cond, where, what):
    if not cond:
        fail(where, what)


async def group_pages(browser, pages, label):
    for path in pages:
        checks = {}
        if path in ("/", "/en/"):
            checks["price"] = lambda r, p, w: expect(r["priceSvg"] == 1, p, "price chart missing")
            checks["bottom"] = lambda r, p, w: expect(r["bottomPaths"] >= 4, p, f"bottom chart missing ({r['bottomPaths']})")
            checks["noChecklist"] = lambda r, p, w: expect(not r["checklist"], p, "checklist section still present")
        if "halving" in path:
            checks["dday"] = lambda r, p, w: expect(r["dday"] and r["dday"].strip().isdigit(), p, "D-day missing")
            checks["noBlocks"] = lambda r, p, w: expect(not r["hvRemain"], p, "block countdown still present")
            # 02-2 반감기 ±500일 차트: 주봉이 있는 2·3·4차 세 사이클 경로
            checks["window"] = lambda r, p, w: expect(r["winPaths"] >= 3, p, f"halving window chart missing ({r['winPaths']})")
        if "altcoins" in path:
            checks["dom"] = lambda r, p, w: expect(r["domPaths"] >= 2, p, f"dominance chart missing ({r['domPaths']})")
        if "peak" in path:
            checks["comic"] = lambda r, p, w: expect(r["comic"] > 40000, p, "comic canvas empty")
            checks["buttons"] = lambda r, p, w: expect(r["comicBtns"] == 6, p, "comic share buttons missing")
        for width in (1440, 390):
            await audit(browser, path, width, [], checks)
            print(f"  {label} {path} @{width}")


async def group_comic(browser):
    os.makedirs(SHOTS, exist_ok=True)
    ctx = await browser.new_context(viewport={"width": 1440, "height": 1000})
    page = await ctx.new_page()
    # 스크립트는 캐시하지 않는다(그리기 코드를 고친 뒤 옛 파일이 보이지 않도록)
    await page.route("**/*.js", lambda route: route.continue_(headers={**route.request.headers, "cache-control": "no-store"}))
    errs = await page_errors(page)
    await page.goto(BASE + "/peak.html?t=" + str(int(time.time())), wait_until="domcontentloaded")
    await page.wait_for_timeout(2500)

    sizes = {}
    for mult, tag, tier in (("1.2", "calm", 1), ("2.0", "hopeful", 2), ("3.0", "strong", 3), ("6.0", "moonshot", 4)):
        await page.fill("#multValue", mult)
        await page.dispatch_event("#multValue", "input")
        await page.wait_for_timeout(450)
        got = await page.evaluate("() => window.BTCComic.tier()")
        if got != tier:
            fail("comic", f"{mult}x gave tier {got}, expected {tier}")
        png = await page.evaluate("() => window.BTCComic.png('square')")
        sizes[tag] = len(png)
        with open(os.path.join(SHOTS, f"comic-{mult.replace('.', '_')}x-1080.png"), "wb") as fh:
            fh.write(base64.b64decode(png.split(",")[1]))
    if len(set(sizes.values())) < 4:
        fail("comic", f"tier images look identical: {sizes}")
    print("  1080 PNG sizes:", sizes)

    wide = await page.evaluate("() => window.BTCComic.png('wide')")
    with open(os.path.join(SHOTS, "comic-wide-1200x630.png"), "wb") as fh:
        fh.write(base64.b64decode(wide.split(",")[1]))
    dims = await page.evaluate("""() => {
      const c = document.createElement('canvas');
      return null;
    }""")

    # download button really produces a file
    async with page.expect_download(timeout=15000) as dl:
        await page.click('#comicActions button[data-comic="square"]')
    download = await dl.value
    name = download.suggested_filename
    if "1080x1080" not in name:
        fail("comic", f"unexpected download name {name}")
    note = await page.text_content("#comicNote")
    print("  download:", name, "| note:", note)
    if not note or "저장" not in note:
        fail("comic", "no save confirmation shown")

    # preset button re-renders with a new tier
    await page.click('.pk-preset[data-mult="4"]')
    await page.wait_for_timeout(500)
    tier_after = await page.evaluate("() => window.BTCComic.tier()")
    if tier_after != 3:
        fail("comic", f"preset 4.0x gave tier {tier_after}")

    # width of the exported PNGs
    res = await page.evaluate("""async () => {
      const out = [];
      for (const mode of ['square','wide']) {
        const url = window.BTCComic.png(mode);
        const img = new Image();
        await new Promise(r => { img.onload = r; img.src = url; });
        out.push([mode, img.width, img.height]);
      }
      return out;
    }""")
    print("  png dims:", res)
    for mode, w, h in res:
        if mode == "square" and (w, h) != (1080, 1080):
            fail("comic", f"square size {w}x{h}")
        if mode == "wide" and (w, h) != (1200, 630):
            fail("comic", f"wide size {w}x{h}")
    if errs:
        fail("comic", "; ".join(errs[:3]))
    await ctx.close()


async def group_comma(browser):
    for path, ids in (("/", ["mddPeak", "mddTrough"]),
                      ("/en/", ["mddPeak", "mddTrough"]),
                      ("/peak.html", ["multLow", "multValue", "fibPeak"]),
                      ("/cashflow.html", ["targetMan", "startMan"]),
                      ("/halving.html", ["hvInitial", "hvMonthly"])):
        ctx = await browser.new_context(viewport={"width": 1440, "height": 1000})
        page = await ctx.new_page()
        errs = await page_errors(page)
        await page.goto(BASE + path + "?t=" + str(int(time.time())), wait_until="domcontentloaded")
        await page.wait_for_timeout(1800)
        for id_ in ids:
            val = await page.evaluate(f"() => {{ const e = document.getElementById('{id_}'); return e ? [e.type, e.value] : null; }}")
            if not val or val[0] != "text":
                fail(path, f"#{id_} is not a text input ({val})")
            elif val[1] and "," not in val[1] and len(val[1].split(".")[0]) > 3:
                fail(path, f"#{id_} not comma formatted: {val[1]}")
        if path == "/":
            await page.click("#mddTrough")
            await page.fill("#mddTrough", "")
            await page.type("#mddTrough", "1500000", delay=25)
            await page.wait_for_timeout(250)
            out = await page.evaluate("""() => ({v: document.getElementById('mddTrough').value,
              r: document.getElementById('mddResult').textContent})""")
            print("  comma typing:", out)
            if out["v"] != "1,500,000":
                fail(path, f"typing gave {out['v']}")
            if not out["r"].endswith("%") or float(out["r"].rstrip("%")) < 100:
                fail(path, f"result after typing looks wrong: {out['r']}")
        if errs:
            fail(path, "; ".join(errs[:3]))
        await ctx.close()


async def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    serve()
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        if which in ("all", "ko"):
            print("[ko pages]")
            await group_pages(browser, KO, "ko")
        if which in ("all", "en"):
            print("[en pages]")
            await group_pages(browser, EN, "en")
        if which in ("all", "comic"):
            print("[comic]")
            await group_comic(browser)
            print("[comma inputs]")
            await group_comma(browser)
        await browser.close()
    print("\n".join(problems) if problems else "OK — no problems found")
    sys.exit(1 if problems else 0)


asyncio.run(main())
