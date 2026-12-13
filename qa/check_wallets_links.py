"""Internal link check + language-switch navigation for the wallet pages."""
import asyncio
import os
import sys

from playwright.async_api import async_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve, PORT  # noqa: E402

BASE = f"http://127.0.0.1:{PORT}"
PAGES = ["/%swallets.html" % p for p in ("", "en/", "de/", "ja/", "es/")] + \
        ["/%sguides/bitcoin-wallet-transfer.html" % p for p in ("", "en/", "de/", "ja/", "es/")]


async def main():
    serve()
    bad = []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={"width": 1440, "height": 1000})
        pg = await ctx.new_page()
        for path in PAGES:
            await pg.goto(BASE + path, wait_until="domcontentloaded")
            hrefs = await pg.evaluate("""() => [...new Set([...document.querySelectorAll('a[href]')]
                .map(a => a.getAttribute('href'))
                .filter(h => h && !h.startsWith('http') && !h.startsWith('#') && !h.startsWith('mailto')))]""")
            for h in hrefs:
                url = BASE + h if h.startswith("/") else None
                if not url:
                    continue
                r = await ctx.request.get(url)
                if r.status != 200:
                    bad.append((path, h, r.status))
            print("%-46s %2d links" % (path, len(hrefs)))
        # language switch navigation
        for src, expect in (("/en/wallets.html", "/de/wallets.html"),
                            ("/de/guides/bitcoin-wallet-transfer.html", "/ja/guides/bitcoin-wallet-transfer.html"),
                            ("/ja/wallets.html", "/es/wallets.html"),
                            ("/es/wallets.html", "/wallets.html")):
            await pg.goto(BASE + src, wait_until="domcontentloaded")
            lang = expect.split("/")[1] if expect.count("/") > 1 else "ko"
            if expect.startswith("/wallets"):
                sel = '.lang-switch a[hreflang="ko"]'
            else:
                sel = '.lang-switch a[hreflang="%s"]' % lang
            await pg.click(sel)
            await pg.wait_for_timeout(700)
            got = pg.url.replace(BASE, "")
            print("switch %-40s -> %-42s %s" % (src, got, "OK" if got == expect else "MISMATCH"))
            if got != expect:
                bad.append((src, "switch", got))
        await b.close()
    print("BAD", bad if bad else "none")

asyncio.run(main())
