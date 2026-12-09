"""Headless Chromium QA for the 2026-12 trust/SEO pass.

Checks, for / and /en/ at 1440px and 390px:
  - console errors / pageerrors
  - horizontal overflow (px)
  - score, caveat and data-freshness text (no '초초'/'ss' duplication)
  - hero jump links resolve to existing anchors
  - share bar: the 1:1 PNG download fires; the caption copy reaches the clipboard
  - every internal link on these pages and on the 20 guides resolves (HTTP 200)

Usage: python3 qa/check_share_seo.py   (starts its own server on :8899)
Screenshots go to qa/share/.
"""
import asyncio
import os
import re
import sys

from playwright.async_api import async_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve  # noqa: E402

LIVE = os.environ.get("BASE_URL")
BASE = LIVE or "http://localhost:8899"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "share")
PAGES = ["/", "/en/"]
EXTERNAL = ("api.coingecko.com", "api.alternative.me", "mempool.space",
            "api.exchange.coinbase.com", "api.coinpaprika.com",
            "Failed to load resource", "net::ERR_", "CORS policy")


def split_errors(errs):
    ext = [e for e in errs if any(k in e for k in EXTERNAL)]
    internal = [e for e in errs if not any(k in e for k in EXTERNAL)]
    return internal, ext


def abs_(path):
    return BASE + path


async def audit_page(browser, path, width):
    ctx = await browser.new_context(
        viewport={"width": width, "height": 900},
        accept_downloads=True,
        permissions=["clipboard-read", "clipboard-write"],
    )
    page = await ctx.new_page()
    errs = []
    page.on("console", lambda m: errs.append("console.%s: %s" % (m.type, m.text)) if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))

    await page.goto(abs_(path), wait_until="networkidle")
    await page.wait_for_timeout(2500)

    info = await page.evaluate(
        """() => {
      const de = document.documentElement;
      // hero jump targets must exist
      const jumps = [...document.querySelectorAll('.hero-jump a')].map(a => {
        const h = a.getAttribute('href') || '';
        const id = h.startsWith('#') ? h.slice(1) : null;
        return { href: h, ok: id ? !!document.getElementById(id) : true };
      });
      const bad = [...document.querySelectorAll('body *')].filter(el => {
        const r = el.getBoundingClientRect();
        return r.width > 0 && (r.right > window.innerWidth + 2 || r.left < -2) &&
          !el.closest('.table-wrap, .bt-cmp-scroll, .st-cmp-scroll, .fib-ladder, .skip-link') &&
          !el.classList.contains('skip-link');
      }).slice(0, 4).map(el => (el.tagName + '.' + (el.className || '')).slice(0, 60));
      const txt = id => { const el = document.getElementById(id); return el ? el.textContent.trim() : null; };
      const guides = [...document.querySelectorAll('#bsIndicators a.bs-ind-link')].map(a => a.getAttribute('href'));
      return {
        overflow: de.scrollWidth - window.innerWidth,
        scrollW: de.scrollWidth,
        bad,
        jumps,
        score: txt('bsScore'),
        verdict: txt('bsVerdict'),
        caveat: txt('bsCaveat') || (document.querySelector('.bs-caveat') || {}).textContent,
        fresh: txt('bsFresh'),
        countdown: txt('bsCountdown'),
        clock: (document.querySelector('.bs-cd') || {}).textContent,
        status: txt('bsStatus'),
        guideLinks: guides,
        shareBtns: (() => {
          const bar = document.querySelector('[data-sns="bottom"]');
          return [!!bar, bar ? bar.querySelectorAll('button[data-act]').length : 0];
        })(),
        h1: (document.querySelector('h1') || {}).textContent
      };
    }"""
    )

    # share card image
    shot = os.path.join(OUT, "card_%s_%d.png" % (path.strip("/").replace("/", "_") or "ko", width))
    dl_path = None
    try:
        async with page.expect_download(timeout=15000) as dl:
            await page.click('[data-sns="bottom"] button[data-act="square"]')
        d = await dl.value
        await d.save_as(shot)
        dl_path = (shot, os.path.getsize(shot))
    except Exception as e:
        dl_path = ("ERROR " + str(e), 0)

    # copy summary
    copy_text = ""
    try:
        await page.click('[data-sns="bottom"] button[data-act="caption"]')
        await page.wait_for_timeout(600)
        copy_text = await page.evaluate("() => navigator.clipboard.readText()")
    except Exception as e:
        copy_text = "ERROR " + str(e)
    note = await page.evaluate(
        "() => { const n=document.querySelector('[data-sns=\"bottom\"] .sns-share-note'); return n?n.textContent:''; }")

    await page.screenshot(path=os.path.join(OUT, "page_%s_%d.png" % (path.strip("/").replace("/", "_") or "ko", width)), full_page=False)
    await page.evaluate("() => document.getElementById('bottom-score').scrollIntoView()")
    await page.wait_for_timeout(400)
    await page.screenshot(path=os.path.join(OUT, "score_%s_%d.png" % (path.strip("/").replace("/", "_") or "ko", width)))

    await ctx.close()
    return {"path": path, "width": width, "errs": errs, "info": info,
            "download": dl_path, "copy": copy_text, "note": note}


async def collect_links(page, path):
    await page.goto(abs_(path), wait_until="networkidle")
    return await page.evaluate(
        """() => [...document.querySelectorAll('a[href]')].map(a => a.href)"""
    )


async def main():
    os.makedirs(OUT, exist_ok=True)
    if not LIVE:
        serve()
    results = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=["--no-sandbox"])

        for path in PAGES:
            for w in (1440, 390):
                results.append(await audit_page(browser, path, w))

        # internal link audit
        ctx = await browser.new_context()
        page = await ctx.new_page()
        urls = set()
        for path in ["/", "/en/", "/guides/index.html"] + ["/guides/" + f for f in sorted(os.listdir(
                os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "guides"))) if f.endswith(".html")]:
            for u in await collect_links(page, path):
                if u.startswith(BASE):
                    urls.add(u.split("#")[0])
        await ctx.close()

        broken = []
        ctx = await browser.new_context()
        page = await ctx.new_page()
        for u in sorted(urls):
            rel = u[len(BASE):] or "/"
            try:
                if rel.endswith("/") or "." not in os.path.basename(rel):
                    target = rel + ("index.html" if rel.endswith("/") else "/index.html")
                else:
                    target = rel
                r = await page.goto(BASE + target, wait_until="domcontentloaded")
                if r is None or r.status >= 400:
                    broken.append((u, r.status if r else "none"))
            except Exception as e:
                broken.append((u, str(e)[:60]))
        await ctx.close()
        await browser.close()

    print("\n=== page checks ===")
    ok = True
    for r in results:
        i = r["info"]
        print("\n%s  @%dpx" % (r["path"], r["width"]))
        print("  overflow:", i["overflow"], "px", "| bad elements:", i["bad"])
        internal, ext = split_errors(r["errs"])
        print("  internal errors:", internal or "none")
        print("  external API errors (sandbox network):", len(ext))
        print("  score:", i["score"], "|", i["verdict"])
        print("  caveat:", (i["caveat"] or "").strip()[:80])
        print("  fresh:", i["fresh"])
        print("  clock:", (i["clock"] or "").strip(), "| countdown el:", i["countdown"])
        print("  guide links:", i["guideLinks"])
        print("  hero jumps:", i["jumps"])
        print("  download:", r["download"])
        print("  copy note:", r["note"], "| clipboard:", (r["copy"] or "").replace("\n", " / ")[:140])
        internal, _ext = split_errors(r["errs"])
        if internal or i["overflow"] > 0 or not all(j["ok"] for j in i["jumps"]):
            ok = False
        if "초초" in (i["clock"] or "") or "ss" in (i["countdown"] or "") + (i["clock"] or ""):
            ok = False
        if not r["download"] or r["download"][1] < 5000:
            ok = False
        if len(i["guideLinks"]) != 8 or not all(i["guideLinks"]):
            ok = False
        if not i["shareBtns"] == [True, 6]:
            ok = False

    print("\n=== internal links ===")
    print("checked:", len(urls), "| broken:", len(broken))
    for b in broken:
        print("  BROKEN", b)
    if broken:
        ok = False
    print("\nRESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
