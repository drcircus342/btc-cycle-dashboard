"""Live check of the five-language wallet pages on production."""
import asyncio
import os
import sys

from playwright.async_api import async_playwright

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "wallets-live")
BASE = "https://www.bitcyclelab.com"
PAGES = ["/%swallets.html" % p for p in ("", "en/", "de/", "ja/", "es/")] + \
        ["/%sguides/bitcoin-wallet-transfer.html" % p for p in ("", "en/", "de/", "ja/", "es/")]
NOISE = ("_vercel", "net::ERR", "Failed to load resource")


async def main():
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for path in PAGES:
            ctx = await b.new_context(viewport={"width": 1440, "height": 1000})
            pg = await ctx.new_page()
            errs = []
            pg.on("console", lambda m: errs.append(f"{m.type}: {m.text}") if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
            r = await pg.goto(BASE + path, wait_until="domcontentloaded")
            await pg.wait_for_timeout(1600)
            info = await pg.evaluate("""() => {
              const de = document.documentElement;
              return {lang: de.lang, overflow: de.scrollWidth - window.innerWidth,
                      title: document.title,
                      hreflang: [...document.querySelectorAll('link[rel=alternate][hreflang]')].map(l=>l.hreflang).join(','),
                      switch: [...document.querySelectorAll('.lang-switch a')].map(a=>a.getAttribute('hreflang')).join(',')};
            }""")
            # interactive checks on the wallet page
            extra = ""
            if path.endswith("wallets.html"):
                await pg.click('#wlSteps .wl-step:nth-child(1) [data-check]')
                await pg.click('#wlAmount button[data-amount="mid"]')
                await pg.click('#wlPurpose button[data-purpose="hold"]')
                await pg.wait_for_timeout(300)
                count = await pg.inner_text("#wlDoneCount")
                res = (await pg.inner_text("#wlResult")).replace("\n", " ")[:60]
                extra = " | step=%s result=%r" % (count, res)
                await pg.click("#wlReset")
            name = path.strip("/").replace("/", "_")
            await pg.screenshot(path=os.path.join(OUT, name + ".png"), full_page=True)
            print("%-46s %s %-3s ov=%-3s %s%s" % (path, r.status, info["lang"], info["overflow"],
                                                 "OK" if (info["hreflang"].startswith("ko,en,de,ja,es") or "guides/" in path) else "HREF?",
                                                 extra))
            if errs:
                print("     errors:", [e for e in errs if not any(n in e for n in NOISE)][:3])
            if info["overflow"] > 2:
                print("     OVERFLOW", info["overflow"])
            await ctx.close()
        await b.close()

asyncio.run(main())
