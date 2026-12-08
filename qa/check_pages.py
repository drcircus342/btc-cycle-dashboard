"""Headless Chromium QA for the new guides and the English pages.

Usage: LD_LIBRARY_PATH=/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu python3 qa/check_pages.py
Requires a local server on http://localhost:8899 serving the project root.
"""
import asyncio
import json
import os
import sys

from playwright.async_api import async_playwright

BASE = "http://localhost:8899"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "en-and-guides")

PAGES = [
    "/en/",
    "/en/peak.html",
    "/en/cashflow.html",
    "/en/strategies.html",
    "/guides/btc-etf-vs-spot.html",
    "/guides/dividend-tax-isa.html",
    "/guides/halving-cycle-timing.html",
    "/guides/profit-taking-playbook.html",
    "/guides/dca-vs-dip-buying.html",
    "/guides/index.html",
    "/",
]

WIDTHS = [1440, 900, 768, 390]


async def audit(page, path, width, shot=False):
    errs = []
    page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    await page.set_viewport_size({"width": width, "height": 900})
    await page.goto(BASE + path, wait_until="networkidle")
    await page.wait_for_timeout(2200)
    res = await page.evaluate(
        """() => {
      const de = document.documentElement;
      const nav = document.querySelector('.site-nav');
      const links = nav ? [...nav.querySelectorAll('a')] : [];
      const navRows = new Set(links.map(a => Math.round(a.getBoundingClientRect().top))).size;
      const header = document.querySelector('.header-inner');
      const lang = document.querySelector('.lang-switch a');
      const bad = [...document.querySelectorAll('body *')].filter(el => {
        const r = el.getBoundingClientRect();
        return r.width > 0 && (r.right > window.innerWidth + 2 || r.left < -2) &&
          !el.closest('.table-wrap, .bt-cmp-scroll, .st-cmp-scroll, .fib-ladder');
      }).slice(0, 4).map(el => (el.tagName + '.' + (el.className || '')).slice(0, 60));
      return {
        overflow: de.scrollWidth - window.innerWidth,
        headerH: header ? Math.round(header.getBoundingClientRect().height) : null,
        navRows, navLinks: links.length,
        langText: lang ? lang.textContent.trim() : null,
        bad
      };
    }"""
    )
    res["path"], res["width"], res["errors"] = path, width, errs[:8]
    if shot:
        name = path.strip("/").replace("/", "_").replace(".html", "") or "root"
        await page.screenshot(path=os.path.join(OUT, f"{name}_{width}.png"), full_page=False)
    return res


async def functional(browser):
    """Check that live data, calculators and the backtest actually produced values."""
    out = {}
    pg = await browser.new_page(viewport={"width": 1440, "height": 900})
    await pg.goto(BASE + "/en/", wait_until="networkidle")
    await pg.wait_for_timeout(2500)
    out["en_index"] = await pg.evaluate(
        """() => ({
      price: document.querySelector('#btcUsd')?.textContent,
      range: document.querySelector('#btcKrw')?.textContent,
      mdd: document.querySelector('#mddResult')?.textContent,
      fibRows: document.querySelectorAll('#fibRows .fib-row').length,
      checklist: document.querySelectorAll('#checklist .check-item').length,
      status: document.querySelector('#dataStatusText')?.textContent
    })"""
    )
    await pg.close()

    pg = await browser.new_page(viewport={"width": 1440, "height": 900})
    await pg.goto(BASE + "/en/peak.html", wait_until="networkidle")
    await pg.wait_for_timeout(3500)
    out["en_peak"] = await pg.evaluate(
        """() => ({
      score: document.querySelector('#pkScore')?.textContent,
      verdict: document.querySelector('#pkVerdict')?.textContent,
      indicators: document.querySelectorAll('#pkIndicators .pk-ind').length,
      refRows: document.querySelectorAll('#pkRefBody tr').length,
      refScore2017: document.querySelector('#pkRefScore2017')?.textContent,
      fibRows: document.querySelectorAll('#fibRows .fib-row').length,
      checklist: document.querySelectorAll('#pkChecklist .check-item').length,
      exitRows: document.querySelectorAll('#exitRows tr').length,
      exitTotal: document.querySelector('#exitTotalUsd')?.textContent,
      target: document.querySelector('#multTargetUsd')?.textContent,
      status: document.querySelector('#pkStatusText')?.textContent
    })"""
    )
    await pg.close()

    pg = await browser.new_page(viewport={"width": 1440, "height": 900})
    await pg.goto(BASE + "/en/cashflow.html", wait_until="networkidle")
    await pg.wait_for_timeout(2000)
    out["en_cashflow"] = await pg.evaluate(
        """() => ({
      need: document.querySelector('#needPrincipal')?.textContent,
      needSub: document.querySelector('#needPrincipalSub')?.textContent,
      monthly: document.querySelector('#monthlyNet')?.textContent,
      compareRows: document.querySelectorAll('#compareBody tr').length,
      simRows: document.querySelectorAll('#simTableBody tr').length,
      chart: !!document.querySelector('#cfChartBox svg'),
      goal: document.querySelector('#goalTitle')?.textContent,
      endAsset: document.querySelector('#endAsset')?.textContent
    })"""
    )
    # change tax rate to 25% and confirm the requirement rises
    await pg.fill("#taxRate", "25")
    await pg.dispatch_event("#taxRate", "input")
    await pg.wait_for_timeout(500)
    out["en_cashflow_tax25"] = await pg.evaluate(
        """() => ({ need: document.querySelector('#needPrincipal')?.textContent,
                    tax: document.querySelector('#taxAmount')?.textContent,
                    sub: document.querySelector('#needPrincipalSub')?.textContent })"""
    )
    await pg.close()

    pg = await browser.new_page(viewport={"width": 1440, "height": 900})
    await pg.goto(BASE + "/en/strategies.html", wait_until="networkidle")
    await pg.wait_for_timeout(4000)
    out["en_strategies"] = await pg.evaluate(
        """() => ({
      cards: document.querySelectorAll('#stBoard .st-card').length,
      filterNote: document.querySelector('#stFilterNote')?.textContent,
      badge: document.querySelector('#btDataBadge')?.textContent,
      rows: document.querySelectorAll('#btRows tr').length,
      firstRow: document.querySelector('#btRows tr')?.innerText?.slice(0, 120),
      chart: !!document.querySelector('#btChartBox svg'),
      legend: document.querySelectorAll('#btLegend input').length,
      kpis: document.querySelectorAll('#btKpis .bt-kpi').length,
      note: document.querySelector('#btTableNote')?.textContent?.slice(0, 80),
      customName: document.querySelector('#btCustomName')?.textContent
    })"""
    )
    # custom rule: trailing stop 10% then read the custom row
    await pg.fill("#btSellVal", "20")
    await pg.fill("#btMonthly", "500")
    await pg.wait_for_timeout(800)
    out["en_strategies_custom"] = await pg.evaluate(
        """() => ({ custom: [...document.querySelectorAll('#btRows tr')].map(r=>r.innerText.slice(0,60)).pop(),
                    summary: document.querySelector('#btRangeSummary')?.textContent })"""
    )
    # shared strategy link flow
    await pg.fill("#stName", "Test rule")
    await pg.fill("#stBuy", "Buy at -30% from the high")
    await pg.fill("#stSell", "Sell all at -20% from the high")
    await pg.click("#stShare")
    await pg.wait_for_timeout(600)
    out["en_share"] = await pg.evaluate(
        """() => ({ url: document.querySelector('#stShareUrl')?.value?.slice(0, 90), msg: document.querySelector('#stFormMsg')?.textContent })"""
    )
    await pg.close()
    return out


async def main():
    os.makedirs(OUT, exist_ok=True)
    results = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=["--no-sandbox"])
        for path in PAGES:
            for width in WIDTHS:
                pg = await browser.new_page()
                results.append(await audit(pg, path, width, shot=(width in (1440, 390))))
                await pg.close()
        func = await functional(browser)
        await browser.close()

    problems = [r for r in results if r["errors"] or r["overflow"] > 1 or r["navRows"] > 1]
    print(json.dumps({"problems": problems, "functional": func}, ensure_ascii=False, indent=1))
    print(f"\n{len(results)} page/width combos checked, {len(problems)} with problems")


if __name__ == "__main__":
    asyncio.run(main())
