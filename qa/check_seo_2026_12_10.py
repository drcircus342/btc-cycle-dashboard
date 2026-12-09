"""QA for the 2026-12-10 SEO pass (landing sections, meta, structured data).

    python3 qa/check_seo_2026_12_10.py pages     # 60 pages @1440/390: overflow, JS errors, HTTP
    python3 qa/check_seo_2026_12_10.py seo       # titles/descriptions, JSON-LD, sections, links

Requires the bundled Chromium libraries:
  LD_LIBRARY_PATH=/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu
"""
import asyncio
import json
import os
import re
import sys

from playwright.async_api import async_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve, PORT  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = f"http://127.0.0.1:{PORT}"

GUIDES = sorted(f[:-5] for f in os.listdir(os.path.join(ROOT, "guides"))
                if f.endswith(".html") and f != "index.html")

TOOL_KO = ["/", "/peak.html", "/halving.html", "/strategies.html", "/cashflow.html", "/altcoins.html"]
TOOL_EN = ["/en/", "/en/peak.html", "/en/halving.html", "/en/strategies.html",
           "/en/cashflow.html", "/en/altcoins.html"]
PAGES = (TOOL_KO + TOOL_EN
         + ["/about.html", "/privacy.html", "/contact.html", "/404.html", "/guides/"]
         + [f"/guides/{g}.html" for g in GUIDES]
         + ["/en/about.html", "/en/privacy.html", "/en/guides/"]
         + [f"/en/guides/{g}.html" for g in GUIDES])

NET_NOISE = ("Failed to load resource", "CORS policy", "net::ERR_", "Access to fetch at")
problems = []


def fail(where, what):
    problems.append(f"{where}: {what}")


async def audit(browser, path, width):
    ctx = await browser.new_context(viewport={"width": width, "height": 1000})
    page = await ctx.new_page()
    errs = []
    page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    resp = await page.goto(BASE + path, wait_until="domcontentloaded")
    await page.wait_for_timeout(1500)
    res = await page.evaluate("""() => {
      const bad = [...document.querySelectorAll('body *')].filter(el => {
        const r = el.getBoundingClientRect();
        return r.width > 0 && (r.right > window.innerWidth + 2 || r.left < -2) &&
          !el.closest('.table-wrap, .bt-cmp-scroll, .st-cmp-scroll, .fib-ladder');
      }).slice(0, 4).map(el => (el.tagName + '.' + (el.className || '')).slice(0, 70));
      return {
        overflow: document.documentElement.scrollWidth - window.innerWidth,
        bad,
        formula: !!document.getElementById('formula'),
        ld: [...document.querySelectorAll('script[type="application/ld+json"]')].map(s => s.textContent),
      };
    }""")
    await ctx.close()
    if resp is None or resp.status != 200:
        fail(f"{path}@{width}", f"HTTP {resp.status if resp else 'none'}")
    if res["overflow"] > 0:
        fail(f"{path}@{width}", f"overflow {res['overflow']}px {res['bad']}")
    real = [e for e in errs if not any(n in e for n in NET_NOISE)]
    if real:
        fail(f"{path}@{width}", "js: " + "; ".join(real[:3]))
    return res


async def group_pages(browser, paths):
    for path in paths:
        for width in (1440, 390):
            before = len(problems)
            await audit(browser, path, width)
            print(("FAIL" if len(problems) > before else "OK  "), path, f"@{width}", flush=True)


def types_of(blocks):
    out = []
    for block in blocks:
        obj = json.loads(block)
        out += [n.get("@type") for n in obj.get("@graph", [obj])]
    return out


async def seo_checks(browser):
    # 1. the 12 tool pages: NEW #formula section, title/description lengths, JSON-LD types
    for path in TOOL_KO + TOOL_EN:
        for width in (1440, 390):
            res = await audit(browser, path, width)
            if not res["formula"]:
                fail(path, "no #formula landing section")
            if width == 1440:
                types = types_of(res["ld"])
                for need in ("WebSite", "SoftwareApplication", "Person", "BreadcrumbList"):
                    if need not in types:
                        fail(path, f"JSON-LD missing {need} (got {types})")
                app = next((n for b in res["ld"] for n in json.loads(b).get("@graph", [])
                            if n.get("@type") == "SoftwareApplication"), None)
                if not app:
                    fail(path, "no SoftwareApplication")
                else:
                    if app.get("applicationCategory") != "FinanceApplication":
                        fail(path, f"applicationCategory {app.get('applicationCategory')!r}")
                    if app.get("operatingSystem") != "Web":
                        fail(path, f"operatingSystem {app.get('operatingSystem')!r}")
                    offer = app.get("offers", {})
                    if offer.get("price") != "0" or offer.get("priceCurrency") not in ("KRW", "USD"):
                        fail(path, f"offers {offer}")
                person = next((n for b in res["ld"] for n in json.loads(b).get("@graph", [])
                               if n.get("@type") == "Person"), None)
                if not person or not person.get("name"):
                    fail(path, "Person node without a name")

    # 2. head meta lengths measured as rendered text
    for path in TOOL_KO + TOOL_EN:
        ctx = await browser.new_context()
        page = await ctx.new_page()
        await page.goto(BASE + path, wait_until="domcontentloaded")
        meta = await page.evaluate("""() => {
          const d = document.querySelector('meta[name="description"]');
          const a = document.querySelector('meta[name="author"]');
          return { title: document.title, desc: d ? d.content : null, author: a ? a.content : null };
        }""")
        await ctx.close()
        ko = not path.startswith("/en/")
        lo, hi = (35, 50) if ko else (60, 70)
        if not lo <= len(meta["title"]) <= hi:
            fail(path, f"title {len(meta['title'])} chars (want {lo}-{hi}): {meta['title']}")
        if not meta["desc"] or not 118 <= len(meta["desc"]) <= 158:
            fail(path, f"description {len(meta['desc'] or '')} chars")
        if not meta["author"] or ("김치용" not in meta["author"] and "Chiyong Kim" not in meta["author"]):
            fail(path, f"author meta {meta['author']!r}")
        print(path, "|", len(meta["title"]), "/", len(meta["desc"] or ""), "|", meta["author"])

    # 3. every guide: Article + BreadcrumbList (home → guides → title)
    for path in [f"/guides/{g}.html" for g in GUIDES] + [f"/en/guides/{g}.html" for g in GUIDES]:
        ctx = await browser.new_context()
        page = await ctx.new_page()
        await page.goto(BASE + path, wait_until="domcontentloaded")
        ld = await page.eval_on_selector_all("script[type='application/ld+json']", "els => els.map(e => e.textContent)")
        await ctx.close()
        types = types_of(ld)
        if "Article" not in types:
            fail(path, f"no Article ({types})")
        bc = None
        for block in ld:
            obj = json.loads(block)
            for node in obj.get("@graph", [obj]):
                if node.get("@type") == "BreadcrumbList":
                    bc = node
        if not bc:
            fail(path, "no BreadcrumbList")
            continue
        items = bc.get("itemListElement", [])
        home = items[0]["item"] if items else ""
        if len(items) != 3 or home not in ("https://www.bitcyclelab.com/", "https://www.bitcyclelab.com/en/") \
                or "/guides/" not in items[1]["item"]:
            fail(path, f"breadcrumb trail {[i.get('name') for i in items]}")

    # 4. internal links resolve
    ctx = await browser.new_context()
    page = await ctx.new_page()
    hrefs = set()
    for path in PAGES:
        await page.goto(BASE + path, wait_until="domcontentloaded")
        hs = await page.eval_on_selector_all("a[href^='/'], a[href^='../']",
                                             "els => els.map(e => e.getAttribute('href'))")
        for h in hs:
            if h and not h.startswith("#"):
                hrefs.add(h.split("#")[0])
    for h in sorted(hrefs):
        r = await ctx.request.get(BASE + h)
        if r.status != 200:
            fail("link", f"{h} -> {r.status}")
    print(f"internal links checked: {len(hrefs)}")
    await ctx.close()


async def main(group):
    serve()
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(args=["--no-sandbox"])
        if group == "pages":
            await group_pages(browser, PAGES)
        elif group == "pages-ko":
            await group_pages(browser, [p for p in PAGES if not p.startswith("/en/")])
        elif group == "pages-en":
            await group_pages(browser, [p for p in PAGES if p.startswith("/en/")])
        else:
            await seo_checks(browser)
        await browser.close()
    print(f"\n{group}: TOTAL PROBLEMS:", len(problems), flush=True)
    for p in problems:
        print(" -", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else "seo")))
