"""라이브 검증 — https://www.bitcyclelab.com/why-bitcoin.html (1440 · 390) 및 기존 페이지 메뉴."""
import asyncio, json, os, re, sys
os.environ.setdefault("LD_LIBRARY_PATH", "/workspace/.libs/all")
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "qa", "why-bitcoin-live")
os.makedirs(OUT, exist_ok=True)
BASE = "https://www.bitcyclelab.com"


async def check(browser, path, width, tag):
    pg = await browser.new_page(viewport={"width": width, "height": 900})
    errors, failed = [], []
    pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))
    pg.on("requestfailed", lambda r: failed.append(r.url + " :: " + str(r.failure)))
    await pg.goto(BASE + path, wait_until="networkidle", timeout=60000)
    await pg.wait_for_timeout(3000)
    info = await pg.evaluate("""() => {
      const links = [...document.querySelectorAll('.site-nav a')].map(a => a.textContent.trim());
      const hosts = ['wbCashChart','wbMultChart','wbRadar','wbRewardChart','wbSupply2Chart','wbSimChart'];
      const charts = {};
      hosts.forEach(id => { const e = document.getElementById(id); charts[id] = e ? !!e.querySelector('svg') : 'missing'; });
      const img = document.querySelector('#how img');
      return {
        title: document.title,
        nav: links,
        doc: document.documentElement.scrollWidth, win: innerWidth,
        charts,
        img: img ? {cur: img.currentSrc.split('/').pop(), ok: img.complete && img.naturalWidth > 0} : null,
        values: {
          cash: (document.querySelector('#wbCashValue')||{}).textContent,
          cap: (document.querySelector('#wbCapValue')||{}).textContent,
          pnl: (document.querySelector('#wbPnl')||{}).textContent,
          value: (document.querySelector('#wbValue')||{}).textContent
        },
        faq: document.querySelectorAll('#faq details.wb-q').length,
        jsonld: [...document.querySelectorAll('script[type="application/ld+json"]')].map(s => s.textContent.length),
        hreflang: [...document.querySelectorAll('link[rel=alternate]')].map(l => l.hreflang)
      };
    }""")
    await pg.screenshot(path=os.path.join(OUT, f"{tag}_full.png"), full_page=True)
    for sec in ("how", "money", "assets", "supply", "practice", "faq"):
        node = await pg.query_selector("#" + sec)
        if node:
            await node.scroll_into_view_if_needed()
            await pg.wait_for_timeout(300)
            await node.screenshot(path=os.path.join(OUT, f"{tag}_{sec}.png"))
    print(f"\n=== {path} @ {width} ===")
    print("title:", info["title"])
    print("nav:", len(info["nav"]), info["nav"])
    print("doc/win:", info["doc"], info["win"], "OK" if info["doc"] <= info["win"] else "OVERFLOW")
    print("charts:", json.dumps(info["charts"], ensure_ascii=False))
    print("infographic:", info["img"])
    print("values:", json.dumps(info["values"], ensure_ascii=False))
    print("faq items:", info["faq"], "jsonld:", info["jsonld"], "hreflang:", info["hreflang"])
    print("console errors:", errors)
    print("failed requests:", failed)
    await pg.close()
    return info, errors, failed


async def legacy(browser):
    """기존 페이지에서 새 메뉴가 현금흐름 오른쪽에 있는지."""
    for path in ("/", "/cashflow.html", "/en/cashflow.html", "/guides/", "/en/"):
        pg = await browser.new_page(viewport={"width": 1440, "height": 900})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(BASE + path, wait_until="networkidle", timeout=60000)
        r = await pg.evaluate("""() => {
          const links=[...document.querySelectorAll('.site-nav a')];
          const i=links.findIndex(a=>/why-bitcoin/.test(a.getAttribute('href')||''));
          return {n:links.length, i, prev: i>0?links[i-1].textContent.trim():null, next: i>=0&&i<links.length-1?links[i+1].textContent.trim():null,
                  doc: document.documentElement.scrollWidth, win: innerWidth};
        }""")
        print(f"{path:16s} links={r['n']} index={r['i']} prev={r['prev']} next={r['next']} doc={r['doc']}/{r['win']} err={errs}")
        await pg.screenshot(path=os.path.join(OUT, "legacy_" + (path.strip("/").replace("/", "_") or "index") + ".png"), clip={"x": 0, "y": 0, "width": 1440, "height": 90})
        await pg.close()


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"], env=dict(os.environ))
        for path, w, tag in (("/why-bitcoin.html", 1440, "ko1440"), ("/why-bitcoin.html", 390, "ko390"),
                             ("/en/why-bitcoin.html", 1440, "en1440"), ("/en/why-bitcoin.html", 390, "en390")):
            await check(b, path, w, tag)
        await legacy(b)
        await b.close()


asyncio.run(main())
