"""Local QA for the bottom scoreboard and the strategy-card accordion.

Usage: LD_LIBRARY_PATH=/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu python3 qa/check_score_accordion.py
Requires a local server on http://localhost:8899 serving the project root.
"""
import asyncio
import functools
import json
import os
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from playwright.async_api import async_playwright

BASE = "http://localhost:8899"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = "/workspace/qa/score-and-accordion"


def serve():
    handler = functools.partial(SimpleHTTPRequestHandler, directory=ROOT)
    httpd = ThreadingHTTPServer(("127.0.0.1", 8899), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd

PAGES = [
    ("/", "root"),
    ("/en/", "en"),
    ("/strategies.html", "strategies"),
    ("/en/strategies.html", "en_strategies"),
]
WIDTHS = [1440, 390]


async def audit_score(page, path):
    errs = []
    page.on("console", lambda m: errs.append("console.error: " + m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    await page.goto(BASE + path, wait_until="networkidle")
    await page.wait_for_timeout(3500)
    info = await page.evaluate(
        """() => {
      const s = window.BTCBottom ? window.BTCBottom.state : null;
      const rows = [...document.querySelectorAll('#bsIndicators .bs-ind')];
      return {
        score: document.querySelector('#bsScore')?.textContent,
        scoreColor: getComputedStyle(document.querySelector('#bsScore')).color,
        verdict: document.querySelector('#bsVerdict')?.textContent,
        verdictColor: getComputedStyle(document.querySelector('#bsVerdict')).color,
        pin: document.querySelector('#bsPin')?.style.left,
        pinColor: document.querySelector('#bsPin')?.style.background,
        updated: document.querySelector('#bsUpdated')?.textContent,
        countdown: document.querySelector('#bsCountdown')?.textContent,
        status: document.querySelector('#bsStatus')?.textContent,
        badge: document.querySelector('#bsSourceBadge')?.textContent,
        rows: rows.length,
        rowVals: rows.map(r => r.querySelector('.bs-ind-val')?.textContent),
        rowPts: rows.map(r => r.querySelector('.bs-ind-pts')?.textContent),
        rowColors: rows.map(r => getComputedStyle(r.querySelector('.bs-ind-track i')).backgroundColor),
        stale: rows.filter(r => r.classList.contains('is-stale')).length,
        meterBg: getComputedStyle(document.querySelector('.bs-meter')).backgroundImage.slice(0, 160),
        live: s ? s.live : null,
        stateV: s ? s.v : null,
        total: window.BTCBottom ? window.BTCBottom.total() : null,
        overflow: document.documentElement.scrollWidth - window.innerWidth
      };
    }"""
    )
    info["errors"] = errs[:6]
    return info


async def color_rule(page, path):
    """Force the state to the two extremes and read the rendered color."""
    await page.goto(BASE + path, wait_until="domcontentloaded")
    await page.wait_for_timeout(2500)
    out = {}
    out["min"] = await page.evaluate(
        """() => {
      const s = window.BTCBottom.state;
      s.v.price = 100000; s.v.mdd = 0;
      s.v.ma200w = 30000; s.v.ma200d = 30000;
      s.v.fng = 100; s.fngLabel = 'Extreme Greed';
      s.v.hashNow = 1e21; s.v.hashHigh = 1e21;
      s.v.diffChange = 12; s.v.volRatio = 1; s.v.dom = 40;
      window.BTCBottom.render();
      return new Promise(r => setTimeout(() => r({ total: window.BTCBottom.total(),
               text: document.querySelector('#bsScore').textContent,
               color: getComputedStyle(document.querySelector('#bsScore')).color,
               verdict: document.querySelector('#bsVerdict').textContent,
               pin: document.querySelector('#bsPin').style.left }), 700));
    }"""
    )
    out["max"] = await page.evaluate(
        """() => {
      const s = window.BTCBottom.state;
      s.v.price = 40000; s.v.mdd = -90;
      s.v.ma200w = 100000; s.v.ma200d = 80000;
      s.v.fng = 0; s.fngLabel = 'Extreme Fear';
      s.v.hashNow = 5e20; s.v.hashHigh = 1e21;
      s.v.diffChange = -20; s.v.volRatio = 3; s.v.dom = 70;
      window.BTCBottom.render();
      return new Promise(r => setTimeout(() => r({ total: window.BTCBottom.total(),
               text: document.querySelector('#bsScore').textContent,
               color: getComputedStyle(document.querySelector('#bsScore')).color,
               verdict: document.querySelector('#bsVerdict').textContent,
               pin: document.querySelector('#bsPin').style.left }), 700));
    }"""
    )
    out["mid"] = await page.evaluate(
        """() => {
      const s = window.BTCBottom.state;
      s.v.mdd = -42; s.v.ma200w = 60000; s.v.ma200d = 60000; s.v.price = 60000;
      s.v.fng = 55; s.v.hashNow = 8e20; s.v.hashHigh = 1e21;
      s.v.diffChange = 0; s.v.volRatio = 1.6; s.v.dom = 52;
      window.BTCBottom.render();
      return new Promise(r => setTimeout(() => r({ total: window.BTCBottom.total(), color: getComputedStyle(document.querySelector('#bsScore')).color,
               verdict: document.querySelector('#bsVerdict').textContent }), 700));
    }"""
    )
    out["legend"] = await page.evaluate(
        """() => [...document.querySelectorAll('#bsBands .bs-band')].map(b => b.innerText.replace(/\\n/g, ' '))"""
    )
    return out


async def audit_strategies(page, path):
    errs = []
    page.on("console", lambda m: errs.append("console.error: " + m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    await page.goto(BASE + path, wait_until="networkidle")
    await page.wait_for_timeout(3000)

    collapsed = await page.evaluate(
        """() => {
      const cards = [...document.querySelectorAll('#stBoard .st-card')];
      return {
        cards: cards.length,
        open: cards.filter(c => c.classList.contains('is-open')).length,
        toggles: document.querySelectorAll('#stBoard .st-toggle').length,
        bodies: document.querySelectorAll('#stBoard .st-body').length,
        heights: cards.slice(0, 3).map(c => Math.round(c.getBoundingClientRect().height)),
        firstBodyH: Math.round(document.querySelector('#stBoard .st-body').getBoundingClientRect().height),
        firstText: document.querySelector('#stBoard .st-toggle').textContent.trim(),
        overflow: document.documentElement.scrollWidth - window.innerWidth,
        boardH: Math.round(document.querySelector('#stBoard').getBoundingClientRect().height)
      };
    }"""
    )
    first = page.locator("#stBoard .st-card").first
    await first.locator(".st-toggle").click()
    await page.wait_for_timeout(600)
    opened = await page.evaluate(
        """() => {
      const c = document.querySelector('#stBoard .st-card');
      return {
        isOpen: c.classList.contains('is-open'),
        bodyH: Math.round(c.querySelector('.st-body').getBoundingClientRect().height),
        bodyInnerH: Math.round(c.querySelector('.st-body-inner').getBoundingClientRect().height),
        cardH: Math.round(c.getBoundingClientRect().height),
        toggle: c.querySelector('.st-toggle').textContent.trim(),
        aria: c.querySelector('.st-toggle').getAttribute('aria-expanded')
      };
    }"""
    )
    await first.locator(".st-head").click()
    await page.wait_for_timeout(600)
    closed_again = await page.evaluate(
        """() => {
      const c = document.querySelector('#stBoard .st-card');
      return { isOpen: c.classList.contains('is-open'),
               bodyH: Math.round(c.querySelector('.st-body').getBoundingClientRect().height),
               cardH: Math.round(c.getBoundingClientRect().height) };
    }"""
    )
    await page.click("#stExpandAll")
    await page.wait_for_timeout(700)
    all_open = await page.evaluate(
        """() => ({ open: [...document.querySelectorAll('#stBoard .st-card')].filter(c => c.classList.contains('is-open')).length,
                   boardH: Math.round(document.querySelector('#stBoard').getBoundingClientRect().height) })"""
    )
    await page.click("#stCollapseAll")
    await page.wait_for_timeout(700)
    all_closed = await page.evaluate(
        """() => ({ open: [...document.querySelectorAll('#stBoard .st-card')].filter(c => c.classList.contains('is-open')).length,
                   boardH: Math.round(document.querySelector('#stBoard').getBoundingClientRect().height) })"""
    )
    # comparison still reads hidden blocks
    await page.locator('#stBoard .st-card input[data-compare]').first.check()
    await page.wait_for_timeout(600)
    cmp = await page.evaluate(
        """() => {
      const w = document.querySelector('#stCmpWrap');
      return { visible: w ? !w.hidden : null,
               cells: document.querySelectorAll('#stCmp > div').length,
               text: (document.querySelector('#stCmp')?.innerText || '').slice(0, 80) };
    }"""
    )
    # my strategy card should come back open
    await page.fill("#stName", "QA strategy")
    await page.fill("#stBuy", "buy at -30% from the high")
    await page.fill("#stSell", "sell at +50%")
    await page.click("#stForm button[type=submit]")
    await page.wait_for_timeout(800)
    mine = await page.evaluate(
        """() => {
      const c = document.querySelector('#stBoard .st-card[data-source="mine"]');
      return c ? { open: c.classList.contains('is-open'), dup: document.querySelectorAll('#stBoard .st-card[data-source="mine"]').length,
                   toggle: c.querySelector('.st-toggle')?.textContent.trim() } : null;
    }"""
    )
    info = {
        "collapsed": collapsed,
        "opened": opened,
        "closed_again": closed_again,
        "all_open": all_open,
        "all_closed": all_closed,
        "compare": cmp,
        "mine": mine,
        "errors": errs[:6],
    }
    return info


async def shots(browser):
    for path, name in PAGES:
        for width in WIDTHS:
            pg = await browser.new_page(viewport={"width": width, "height": 950})
            await pg.goto(BASE + path, wait_until="networkidle")
            await pg.wait_for_timeout(3200)
            if "strategies" in path:
                await pg.evaluate("window.scrollTo(0, document.querySelector('#board').offsetTop - 60)")
                await pg.wait_for_timeout(400)
                await pg.screenshot(path=os.path.join(OUT, f"{name}_{width}_collapsed.png"))
                await pg.click("#stExpandAll")
                await pg.wait_for_timeout(800)
                await pg.evaluate("window.scrollTo(0, document.querySelector('#board').offsetTop - 60)")
                await pg.wait_for_timeout(400)
                await pg.screenshot(path=os.path.join(OUT, f"{name}_{width}_expanded.png"))
            else:
                await pg.evaluate("window.scrollTo(0, document.querySelector('#bottom-score').offsetTop - 70)")
                await pg.wait_for_timeout(400)
                await pg.screenshot(path=os.path.join(OUT, f"{name}_{width}_score.png"))
                await pg.screenshot(path=os.path.join(OUT, f"{name}_{width}_full.png"), full_page=True)
            await pg.close()


async def main():
    os.makedirs(OUT, exist_ok=True)
    serve()
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=["--no-sandbox"])
        results = {}
        for path, name in PAGES:
            pg = await browser.new_page(viewport={"width": 1440, "height": 950})
            if "strategies" in path:
                results[name] = await audit_strategies(pg, path)
            else:
                results[name] = await audit_score(pg, path)
                if name == "root":
                    results["color_rule"] = await color_rule(pg, path)
            await pg.close()
        await shots(browser)
        await browser.close()
    print(json.dumps(results, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    asyncio.run(main())
