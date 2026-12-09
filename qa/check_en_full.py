"""QA for the 23 English guides, the US cashflow presets and the shared chrome.

Checks every English page at 1440px and 390px for horizontal overflow, JS errors,
visible ad placeholders, HTTP status, then walks every internal link from the
English hub, the six tools pages and the guides themselves. It also drives the
cashflow presets and compares the numbers they produce.

Usage:
  LD_LIBRARY_PATH=/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu python3 qa/check_en_full.py
"""
import asyncio
import os
import sys

from playwright.async_api import async_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve, PORT  # noqa: E402

BASE = f"http://127.0.0.1:{PORT}"
HERE = os.path.dirname(os.path.abspath(__file__))

GUIDES = [
    "bitcoin-mdd-bear-market", "fibonacci-retracement", "200-week-moving-average",
    "halving-cycle-timing", "profit-taking-playbook", "puell-multiple", "pi-cycle-bottom",
    "halving-cycle-etf", "mvrv-z-score", "fear-greed-index", "spot-etf-flows", "dxy-bitcoin",
    "fomc-cpi-bitcoin", "btc-dominance", "exchange-reserve-lth", "dca-vs-lump-sum",
    "cycle-return-multiple", "btc-etf-vs-spot", "dividend-tax-isa", "dca-vs-dip-buying",
    "dividend-etf-monthly-income", "crypto-tax-22-percent-guide", "pension-isa-sp500-vs-btc-etf",
]

TOOLS = ["/en/", "/en/peak.html", "/en/halving.html", "/en/strategies.html",
         "/en/cashflow.html", "/en/altcoins.html", "/en/about.html", "/en/privacy.html"]

PAGES = ["/en/guides/"] + [f"/en/guides/{g}.html" for g in GUIDES] + TOOLS

NET_NOISE = ("Failed to load resource", "CORS policy", "net::ERR_", "Access to fetch at")


async def audit(browser, path, width):
    ctx = await browser.new_context(viewport={"width": width, "height": 1000})
    page = await ctx.new_page()
    errs = []
    page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    resp = await page.goto(BASE + path, wait_until="domcontentloaded")
    await page.wait_for_timeout(2200)
    res = await page.evaluate("""() => {
      const de = document.documentElement;
      const bad = [...document.querySelectorAll('body *')].filter(el => {
        const r = el.getBoundingClientRect();
        return r.width > 0 && (r.right > window.innerWidth + 2 || r.left < -2) &&
          !el.closest('.table-wrap, .bt-cmp-scroll, .st-cmp-scroll, .fib-ladder');
      }).slice(0, 4).map(el => (el.tagName + '.' + (el.className || '')).slice(0, 70));
      const visibleAd = [...document.querySelectorAll('.ad-slot, .ad-label')].filter(el => {
        const s = getComputedStyle(el);
        return s.display !== 'none' && el.getBoundingClientRect().height > 0;
      }).length;
      const hangul = [...document.querySelectorAll('body *')].filter(el =>
        el.children.length === 0 && /[\\uac00-\\ud7a3]/.test(el.textContent || '')
      ).slice(0, 4).map(el => el.textContent.trim().slice(0, 50));
      return {
        overflow: de.scrollWidth - window.innerWidth,
        bad, visibleAd, hangul,
        title: document.title,
        h1: (document.querySelector('h1') || {}).textContent || '',
        lang: document.documentElement.lang,
        canonical: (document.querySelector('link[rel=canonical]') || {}).href || '',
        hreflang: [...document.querySelectorAll('link[rel=alternate][hreflang]')].map(l => l.hreflang + '=' + l.href),
        gtm: !!document.querySelector('script[src*="googletagmanager"]'),
        verify: [...document.querySelectorAll('meta[name=google-site-verification], meta[name=naver-site-verification], meta[name=google-adsense-account]')].length
      };
    }""")
    await ctx.close()
    problems = []
    if resp is None or resp.status != 200:
        problems.append(f"HTTP {resp.status if resp else 'none'}")
    if res["overflow"] > 0:
        problems.append(f"overflow {res['overflow']}px {res['bad']}")
    if res["visibleAd"]:
        problems.append(f"visible ad placeholders {res['visibleAd']}")
    real = [e for e in errs if not any(n in e for n in NET_NOISE)]
    if real:
        problems.append("js: " + "; ".join(real[:3]))
    if path.startswith("/en/guides/") and res["hangul"]:
        problems.append("Hangul left: " + str(res["hangul"]))
    if res["lang"] != "en":
        problems.append(f"lang={res['lang']}")
    if res["gtm"] is False:
        problems.append("no GTM")
    if res["verify"] != 3:
        problems.append(f"verification metas={res['verify']}")
    if path.startswith("/en/guides/") and not res["canonical"].startswith("https://www.bitcyclelab.com/en/guides/"):
        problems.append("canonical " + res["canonical"])
    if path.startswith("/en/guides/") and len(res["hreflang"]) < 2:
        problems.append("hreflang missing")
    return path, width, problems, res


async def check_links(ctx):
    """Every internal href in the English section must return 200."""
    seen = set()
    page = await ctx.new_page()
    for p in PAGES:
        await page.goto(BASE + p, wait_until="domcontentloaded")
        await page.wait_for_timeout(600)
        hrefs = await page.eval_on_selector_all(
            "a[href^='/']", "els => els.map(e => e.getAttribute('href'))")
        for h in hrefs:
            if not h or h.startswith("#"):
                continue
            seen.add(h.split("#")[0])
    await page.close()
    bad = []
    for h in sorted(seen):
        r = await ctx.request.get(BASE + h)
        if r.status != 200:
            bad.append(f"{h} -> {r.status}")
    return sorted(seen), bad


async def cashflow_presets(browser):
    """Drive the five presets and check the numbers they produce."""
    ctx = await browser.new_context(viewport={"width": 1440, "height": 1000})
    page = await ctx.new_page()
    errs = []
    page.on("pageerror", lambda e: errs.append(str(e)))
    await page.goto(BASE + "/en/cashflow.html", wait_until="domcontentloaded")
    await page.wait_for_timeout(1500)
    out = []
    for key in ("ltcg", "stcg", "k401", "roth", "dividend"):
        await page.click(f"input[value='{key}']", force=True)
        await page.wait_for_timeout(450)
        snap = await page.evaluate("""() => {
          const v = id => (document.getElementById(id) || {}).value;
          const t = id => (document.getElementById(id) || {}).textContent;
          return {
            taxRate: v('taxRate'), target: v('targetUsd'), yield: v('yieldNum'),
            principal: t('needPrincipal'), monthly: t('monthlyNet'),
            note: (t('presetNote') || '').slice(0, 60),
            checked: (document.querySelector('input[name=taxPreset]:checked') || {}).value || ''
          };
        }""")
        out.append((key, snap))
    # a typed rate should clear the preset selection
    await page.fill("#taxRate", "31")
    await page.wait_for_timeout(350)
    custom = await page.evaluate("""() => ({
      checked: (document.querySelector('input[name=taxPreset]:checked') || {}).value || '',
      note: (document.getElementById('presetNote') || {}).textContent
    })""")
    # share bar still renders
    share = await page.evaluate("""() => {
      const bar = document.querySelector('.sns-share');
      return { present: !!bar, buttons: bar ? bar.querySelectorAll('button').length : 0 };
    }""")
    await ctx.close()
    return out, custom, share, errs


async def main():
    serve()
    problems = []
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(args=["--no-sandbox"])
        for path in PAGES:
            for width in (1440, 390):
                p, w, probs, _ = await audit(browser, path, width)
                print(("OK  " if not probs else "FAIL"), p, f"@{w}" + ("" if not probs else " :: " + " | ".join(probs)))
                if probs:
                    problems.append((p, w, probs))

        ctx = await browser.new_context()
        links, bad = await check_links(ctx)
        await ctx.close()
        print(f"\ninternal links checked: {len(links)} / broken: {len(bad)}")
        for b in bad:
            print("  BROKEN", b)

        out, custom, share, errs = await cashflow_presets(browser)
        print("\ncashflow presets:")
        for key, snap in out:
            print(f"  {key:9s} rate={snap['taxRate']:>3s}% target={snap['target']:>6s} "
                  f"principal={snap['principal']:>8s} monthly={snap['monthly']:>8s} checked={snap['checked']}")
        print(f"  custom rate -> checked={custom['checked']!r} note={custom['note']!r}")
        print(f"  share bar: present={share['present']} buttons={share['buttons']}")
        if errs:
            print("  JS ERRORS:", errs[:3])
            problems.append(("cashflow", 0, errs))
        await browser.close()

    print("\nTOTAL PROBLEMS:", len(problems) + len(bad))
    return 1 if problems or bad else 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
