"""QA for the English guides, the API-failure wording and the hidden ad slots.

Usage:
  LD_LIBRARY_PATH=/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu python3 qa/check_en_guides.py
"""
import asyncio
import os
import sys

from playwright.async_api import async_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve, PORT  # noqa: E402

BASE = f"http://127.0.0.1:{PORT}"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "en-guides-qa")

EN_PAGES = [
    "/en/",
    "/en/peak.html",
    "/en/halving.html",
    "/en/strategies.html",
    "/en/cashflow.html",
    "/en/altcoins.html",
    "/en/about.html",
    "/en/privacy.html",
    "/en/guides/",
    "/en/guides/bitcoin-mdd-bear-market.html",
    "/en/guides/200-week-moving-average.html",
    "/en/guides/fibonacci-retracement.html",
    "/en/guides/halving-cycle-timing.html",
    "/en/guides/profit-taking-playbook.html",
]

KO_PAGES = [
    "/",
    "/peak.html",
    "/halving.html",
    "/strategies.html",
    "/cashflow.html",
    "/altcoins.html",
    "/guides/",
    "/guides/bitcoin-mdd-bear-market.html",
]

BAD_TEXT = ["(KR)", "(Korean)", "Guides (KR)"]
BAD_ERR = ["불러오지 못했", "Failed to fetch", "Live feed unavailable", "sources live", "실시간 연결 실패"]
BAD_AD = ["애드센스 승인 후", "Ad slot", "Ad slot —", "ADVERTISEMENT", "광고 영역"]

API_HOSTS = [
    "api.coingecko.com",
    "api.alternative.me",
    "mempool.space",
    "api.exchange.coinbase.com",
    "api.coinpaprika.com",
    "api.coinbase.com",
]


async def audit(browser, path, width, block_api=False):
    ctx = await browser.new_context(viewport={"width": width, "height": 1000})
    page = await ctx.new_page()
    errs = []
    page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    if block_api:
        async def handler(route):
            await route.abort()
        for host in API_HOSTS:
            await page.route(f"https://{host}/**", handler)
    resp = await page.goto(BASE + path, wait_until="domcontentloaded")
    await page.wait_for_timeout(3500 if block_api else 2500)
    res = await page.evaluate(
        """() => {
      const de = document.documentElement;
      const bad = [...document.querySelectorAll('body *')].filter(el => {
        const r = el.getBoundingClientRect();
        return r.width > 0 && (r.right > window.innerWidth + 2 || r.left < -2) &&
          !el.closest('.table-wrap, .bt-cmp-scroll, .st-cmp-scroll, .fib-ladder');
      }).slice(0, 5).map(el => (el.tagName + '.' + (el.className || '')).slice(0, 70));
      const visibleAd = [...document.querySelectorAll('.ad-slot, .ad-label')].filter(el => {
        const s = getComputedStyle(el);
        return s.display !== 'none' && el.getBoundingClientRect().height > 0;
      }).length;
      const text = document.body.innerText;
      const guideLinks = [...document.querySelectorAll('a[href*="/guides/"]')].map(a => a.getAttribute('href'));
      return {
        overflow: de.scrollWidth - window.innerWidth,
        bad, visibleAd, text,
        guideLinks: [...new Set(guideLinks)],
        status: (document.getElementById('dataStatusText') || {}).textContent || null,
        bsStatus: (document.getElementById('bsStatus') || {}).textContent || null,
        bsFresh: (document.getElementById('bsFresh') || {}).textContent || null
      };
    }"""
    )
    await page.close()
    await ctx.close()
    problems = []
    if resp is None or resp.status != 200:
        problems.append(f"HTTP {resp.status if resp else 'none'}")
    if res["overflow"] > 0:
        problems.append(f"overflow {res['overflow']}px {res['bad']}")
    # Browser-generated messages for blocked/failed network requests are the
    # API-failure path this site is designed to absorb; they are not page errors.
    NET_NOISE = ("Failed to load resource", "CORS policy", "net::ERR_", "Access to fetch at")
    real_errs = [e for e in errs if not any(n in e for n in NET_NOISE)]
    if real_errs:
        problems.append("js: " + "; ".join(real_errs[:3]))
    if res["visibleAd"]:
        problems.append(f"visible ad placeholders: {res['visibleAd']}")
    for t in BAD_AD:
        if t in res["text"]:
            problems.append(f"ad text visible: {t!r}")
    if path.startswith("/en/"):
        for t in BAD_TEXT:
            if t in res["text"]:
                problems.append(f"bad text: {t!r}")
    for t in BAD_ERR:
        if t in res["text"]:
            problems.append(f"error text: {t!r}")
    return path, width, problems, res


async def check_links(browser, paths):
    """Fetch every internal /en/guides/ link found on the English pages."""
    seen = set()
    ctx = await browser.new_context()
    page = await ctx.new_page()
    for p in paths:
        await page.goto(BASE + p, wait_until="domcontentloaded")
        await page.wait_for_timeout(1200)
        hrefs = await page.eval_on_selector_all(
            "a[href^='/en/guides']", "els => els.map(e => e.getAttribute('href'))"
        )
        for h in hrefs:
            seen.add(h.split("#")[0])
    bad = []
    for h in sorted(seen):
        r = await ctx.request.get(BASE + h)
        if r.status != 200:
            bad.append(f"{h} -> {r.status}")
    await ctx.close()
    return sorted(seen), bad


async def main():
    os.makedirs(OUT, exist_ok=True)
    serve()
    all_problems = []
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(args=["--no-sandbox"])
        for path in EN_PAGES + KO_PAGES:
            for width in (1440, 390):
                p, w, probs, res = await audit(browser, path, width)
                flag = "OK " if not probs else "FAIL"
                print(f"{flag} {p} @{w}" + ("" if not probs else " :: " + " | ".join(probs)))
                if probs:
                    all_problems.append((p, w, probs))

        # API failure pass: every external API is aborted.
        for path in ("/en/", "/", "/en/peak.html", "/peak.html"):
            for width in (1440, 390):
                p, w, probs, res = await audit(browser, path, width, block_api=True)
                print(f"[api-fail] {'OK ' if not probs else 'FAIL'} {p} @{w}"
                      + (f" status={res['status']!r} bs={res['bsStatus']!r}" if not probs else " :: " + " | ".join(probs)))
                if probs:
                    all_problems.append((p + " (api-fail)", w, probs))

        links, badlinks = await check_links(browser, EN_PAGES)
        print(f"\ninternal /en/guides links checked: {len(links)}; broken: {len(badlinks)}")
        for b in badlinks:
            print("  BROKEN", b)
        await browser.close()
    print("\nTOTAL PROBLEMS:", len(all_problems) + len(badlinks))
    return 1 if all_problems or badlinks else 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
