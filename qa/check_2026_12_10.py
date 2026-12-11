"""QA for the 2026-12-10 AdSense-diagnosis fixes (KR + EN).

Run in three groups so each stays inside the shell timeout:

  python3 qa/check_2026_12_10.py ko       # 36 Korean pages @1440/390: overflow, JS errors
  python3 qa/check_2026_12_10.py en       # 32 English pages @1440/390: overflow, JS errors
  python3 qa/check_2026_12_10.py checks   # the five deliverables, GA4 events, links, regressions

Requires the bundled Chromium libraries:
  LD_LIBRARY_PATH=/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu
"""
import asyncio
import os
import re
import sys

from playwright.async_api import async_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve, PORT  # noqa: E402

BASE = f"http://127.0.0.1:{PORT}"

GUIDES = [
    "bitcoin-mdd-bear-market", "fibonacci-retracement", "200-week-moving-average",
    "halving-cycle-timing", "profit-taking-playbook", "puell-multiple", "pi-cycle-bottom",
    "halving-cycle-etf", "mvrv-z-score", "fear-greed-index", "spot-etf-flows", "dxy-bitcoin",
    "fomc-cpi-bitcoin", "btc-dominance", "exchange-reserve-lth", "dca-vs-lump-sum",
    "cycle-return-multiple", "btc-etf-vs-spot", "dividend-tax-isa", "dca-vs-dip-buying",
    "dividend-etf-monthly-income", "crypto-tax-22-percent-guide", "pension-isa-sp500-vs-btc-etf",
]

KO_PAGES = ["/", "/peak.html", "/halving.html", "/cashflow.html", "/altcoins.html",
            "/strategies.html", "/about.html", "/privacy.html", "/contact.html",
            "/404.html", "/guides/"] + [f"/guides/{g}.html" for g in GUIDES]
EN_PAGES = ["/en/", "/en/peak.html", "/en/halving.html", "/en/cashflow.html", "/en/altcoins.html",
            "/en/strategies.html", "/en/about.html", "/en/privacy.html", "/en/guides/"] + \
           [f"/en/guides/{g}.html" for g in GUIDES]

NET_NOISE = ("Failed to load resource", "CORS policy", "net::ERR_", "Access to fetch at")

problems = []


def fail(where, what):
    problems.append(f"{where}: {what}")


async def audit(browser, path, width, wait=1500):
    ctx = await browser.new_context(viewport={"width": width, "height": 1000})
    page = await ctx.new_page()
    errs = []
    page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    resp = await page.goto(BASE + path, wait_until="domcontentloaded")
    await page.wait_for_timeout(wait)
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
      const t = id => { const e = document.getElementById(id); return e ? e.textContent.trim() : null; };
      return {
        overflow: de.scrollWidth - window.innerWidth,
        bad, visibleAd,
        lang: document.documentElement.lang,
        status: t('dataStatusText'),
        cycleMdd: t('cycleMdd'), cycleDays: t('cycleDays'), cycleLowDate: t('cycleLowDate'),
        cycleRef: t('cycleRefAt'),
        fx: t('fxSource'),
        peakWarn: t('pkCoverageWarn'), peakCoverage: t('pkCoverage'), pkStatus: t('pkStatusText'),
        taxFound: !!document.getElementById('tax-assumption'),
        dataLayer: (window.dataLayer || []).map(x => x && x.event).filter(Boolean),
        sns: document.querySelectorAll('.sns-share button').length
      };
    }""")
    await ctx.close()
    if resp is None or resp.status != 200:
        fail(f"{path}@{width}", f"HTTP {resp.status if resp else 'none'}")
    if res["overflow"] > 0:
        fail(f"{path}@{width}", f"overflow {res['overflow']}px {res['bad']}")
    if res["visibleAd"]:
        fail(f"{path}@{width}", f"visible ad placeholders {res['visibleAd']}")
    real = [e for e in errs if not any(n in e for n in NET_NOISE)]
    if real:
        fail(f"{path}@{width}", "js: " + "; ".join(real[:3]))
    return res


async def check_links(ctx):
    seen = set()
    page = await ctx.new_page()
    for p in KO_PAGES + EN_PAGES:
        await page.goto(BASE + p, wait_until="domcontentloaded")
        await page.wait_for_timeout(250)
        hrefs = await page.eval_on_selector_all(
            "a[href^='/'], a[href^='../']", "els => els.map(e => e.getAttribute('href'))")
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
    return len(seen), bad


async def group_pages(browser, pages):
    for path in pages:
        for width in (1440, 390):
            await audit(browser, path, width)
            mark = "FAIL" if any(p.startswith(f"{path}@{width}") for p in problems) else "OK  "
            print(mark, path, f"@{width}", flush=True)


async def checks(browser):
    results = {}
    for path in ("/", "/peak.html", "/altcoins.html", "/cashflow.html",
                 "/en/", "/en/peak.html", "/en/altcoins.html", "/en/cashflow.html"):
        results[path] = await audit(browser, path, 1440, wait=1800)

    # 1. drawdown basis
    for path in ("/", "/en/"):
        r = results[path]
        if not r.get("cycleRef") or not r["cycleRef"]:
            fail(path, f"cycle table has no reference time: {r.get('cycleRef')!r}")
        if not r["cycleLowDate"]:
            fail(path, "cycle low date missing")
        if not r["status"]:
            fail(path, "no data status text")
        print(path, "cycleDays:", r["cycleDays"], "| low date:", r["cycleLowDate"], "| ref:", r.get("cycleRef"))

    # 2. shared FX rate — one browser context, like a real visitor
    ctx = await browser.new_context(viewport={"width": 1440, "height": 1000})
    page = await ctx.new_page()
    rates = {}
    for path in ("/", "/peak.html", "/altcoins.html", "/en/altcoins.html"):
        await page.goto(BASE + path, wait_until="domcontentloaded")
        await page.wait_for_timeout(2200)
        txt = await page.evaluate("() => { const e = document.getElementById('fxSource'); return e ? e.textContent.trim() : ''; }")
        m = re.search(r"([0-9][0-9,\.]+)\s*(?:원|per USD)", txt or "")
        if not m:
            fail(path, f"no FX label: {txt!r}")
            continue
        rates[path] = m.group(1).replace(",", "")
    await ctx.close()
    print("FX rates (one context):", rates)
    if len(set(rates.values())) > 1:
        fail("fx", f"rate differs across pages: {rates}")

    # 3. peak coverage warning + status
    for path in ("/peak.html", "/en/peak.html"):
        r = results[path]
        if not r["peakWarn"] or "/7" not in (r["peakCoverage"] or ""):
            fail(path, f"coverage warning missing: warn={r['peakWarn']!r} cov={r['peakCoverage']!r}")
        if not r["pkStatus"]:
            fail(path, "no peak data status")
        print(path, "warn:", r["peakWarn"], "| status:", r["pkStatus"])

    # 4. cashflow tax note
    if not results["/cashflow.html"]["taxFound"]:
        fail("/cashflow.html", "tax assumption box missing")

    # 5. GA4 events
    ctx = await browser.new_context(viewport={"width": 1440, "height": 1000})
    page = await ctx.new_page()
    page.on("pageerror", lambda e: fail("ga4", f"pageerror {e}"))
    await page.goto(BASE + "/cashflow.html", wait_until="domcontentloaded")
    await page.wait_for_timeout(1200)
    await page.fill("#targetMan", "400")
    await page.dispatch_event("#targetMan", "input")
    await page.wait_for_timeout(2400)
    ev = await page.evaluate("() => (window.dataLayer || []).filter(x => x && x.event).map(x => x.event)")
    print("cashflow dataLayer:", ev)
    for name in ("tool_open", "calculator_submit", "calculator_result_view"):
        if name not in ev:
            fail("ga4", f"missing event {name} (got {sorted(set(ev))})")

    await page.goto(BASE + "/", wait_until="domcontentloaded")
    await page.wait_for_timeout(1000)
    # keep the page in place so the pushed events can be read back
    await page.evaluate("""() => {
      document.addEventListener('click', e => {
        const a = e.target.closest && e.target.closest('a');
        if (a && ['/guides/', '/peak.html'].includes(a.getAttribute('href'))) e.preventDefault();
      }, true);
    }""")
    await page.click("a[href='/guides/'] >> nth=0")
    await page.wait_for_timeout(300)
    await page.click("a[href='/peak.html'] >> nth=0")
    await page.wait_for_timeout(300)
    await page.click("#refreshBtn")
    await page.wait_for_timeout(700)
    ev2 = await page.evaluate("() => (window.dataLayer || []).filter(x => x && x.event).map(x => x.event)")
    print("dashboard dataLayer:", sorted(set(ev2)))
    for name in ("guide_click", "related_tool_click", "tool_open", "data_refresh"):
        if name not in ev2:
            fail("ga4", f"missing {name} on dashboard (got {sorted(set(ev2))})")
    keys = await page.evaluate("""() => {
      const out = new Set();
      (window.dataLayer || []).forEach(x => { if (x && x.event) Object.keys(x).forEach(k => out.add(k)); });
      return [...out];
    }""")
    print("dataLayer keys:", keys)
    for bad_key in ("email", "phone", "name", "amount", "principal", "target"):
        if bad_key in keys:
            fail("ga4", f"payload carries field {bad_key}")
    await ctx.close()

    # 6. author byline + JSON-LD, privacy identifiers
    for path, expect in (("/guides/bitcoin-mdd-bear-market.html", "김치용 | 비트사이클 운영자"),
                         ("/guides/fear-greed-index.html", "김치용 | 비트사이클 운영자"),
                         ("/en/guides/puell-multiple.html", "Chiyong Kim | BitCycleLab")):
        ctx = await browser.new_context(viewport={"width": 1440, "height": 1000})
        page = await ctx.new_page()
        await page.goto(BASE + path, wait_until="domcontentloaded")
        info = await page.evaluate("""() => {
          const a = document.querySelector('.article-author');
          const ld = document.querySelector('script[type="application/ld+json"]');
          let author = null;
          try {
            const o = JSON.parse(ld.textContent);
            const nodes = o['@graph'] || [o];
            const art = nodes.find(n => n['@type'] === 'Article') || nodes[0];
            author = art ? art.author : null;
          } catch (e) {}
          return { byline: a ? a.textContent.trim() : null, href: a ? a.getAttribute('href') : null, author };
        }""")
        await ctx.close()
        if info["byline"] != expect:
            fail(path, f"byline {info['byline']!r} != {expect!r}")
        if not info["author"] or info["author"].get("@type") != "Person":
            fail(path, f"JSON-LD author {info['author']}")
        print(path, "byline:", info["byline"], "| ld:", (info["author"] or {}).get("name"))

    for path, needles in (
        ("/privacy.html", ["GTM-57Q9JVQK", "G-XQ999EPR47", "ca-pub-5269886012356494",
                           "네이버 서치어드바이저", "mempool.space", "Google Analytics 차단"]),
        ("/en/privacy.html", ["GTM-57Q9JVQK", "G-XQ999EPR47", "ca-pub-5269886012356494",
                              "mempool.space", "opt-out"]),
    ):
        ctx = await browser.new_context(viewport={"width": 1440, "height": 1000})
        page = await ctx.new_page()
        await page.goto(BASE + path, wait_until="domcontentloaded")
        html = await page.content()
        await ctx.close()
        for n in needles:
            if n not in html:
                fail(path, f"privacy missing {n}")

    # 7. regressions: EN cashflow US presets, ad slots hidden, sns bar
    ctx = await browser.new_context(viewport={"width": 1440, "height": 1000})
    page = await ctx.new_page()
    await page.goto(BASE + "/en/cashflow.html", wait_until="domcontentloaded")
    await page.wait_for_timeout(1500)
    presets = await page.evaluate("""() => {
      const out = [];
      document.querySelectorAll("input[name=taxPreset]").forEach(r => out.push(r.value));
      return out;
    }""")
    print("EN cashflow presets:", presets)
    for p in ("k401", "roth", "ltcg"):
        if p not in presets:
            fail("/en/cashflow.html", f"preset {p} missing")
    await ctx.close()

    for path in ("/", "/en/"):
        if not results[path]["sns"]:
            fail(path, "SNS share bar has no buttons")

    ctx = await browser.new_context()
    n, bad = await check_links(ctx)
    await ctx.close()
    print(f"\ninternal links checked: {n} / broken: {len(bad)}")
    for b in bad:
        print("  BROKEN", b)
        problems.append("link " + b)


async def main(group):
    serve()
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(args=["--no-sandbox"])
        if group == "ko":
            await group_pages(browser, KO_PAGES)
        elif group == "en":
            await group_pages(browser, EN_PAGES)
        else:
            await checks(browser)
        await browser.close()

    print(f"\n{group}: TOTAL PROBLEMS:", len(problems), flush=True)
    for p in problems:
        print(" -", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else "checks")))
