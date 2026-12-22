"""QA for the 2026-12-11 P0/P1 batch — local server, desktop and mobile.

Checks per page:
  · console errors / page errors / HTTP 404
  · Korean '애드센스 승인 후' placeholder and internal employer-term text absent
  · peak score gated when fewer than 4 indicators
  · altcoins table rows present in the initial HTML (JS disabled)
  · snapshot reference labels identical across pages
"""
import asyncio
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

BASE = "http://localhost:8899"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "batch")
PAGES = ["/", "/bottom.html", "/peak.html", "/halving.html", "/altcoins.html", "/about.html",
         "/terms.html", "/privacy.html", "/guides/", "/guides/2027-fomc-cpi-calendar.html",
         "/guides/isa-pension-year-end-checklist.html", "/en/", "/en/peak.html", "/en/terms.html"]
VIEWS = [(1440, 900, "1440"), (390, 844, "390")]


async def main():
    os.makedirs(OUT, exist_ok=True)
    serve()
    problems = []
    snaps = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for path in PAGES:
            for w, h, tag in VIEWS:
                pg = await b.new_page(viewport={"width": w, "height": h})
                msgs = []
                pg.on("console", lambda m: msgs.append(("console", m.text)) if m.type == "error" else None)
                pg.on("pageerror", lambda e: msgs.append(("pageerror", str(e))))
                pg.on("response", lambda r: msgs.append(("http", r.url)) if r.status >= 400 else None)
                await pg.goto(BASE + path, wait_until="networkidle")
                await pg.wait_for_timeout(2200)
                text = await pg.evaluate("document.body.innerText")
                html = await pg.content()
                for needle in ("애드센스 승인 후", "AdSense approval", "\uae30\uc220\ud3c9\uac00", "\ubcf8\uc5c5"):
                    if needle in html or needle in text:
                        problems.append((path, tag, "text:" + needle))
                if "ADVERTISEMENT" in html:
                    problems.append((path, tag, "ad label left"))
                # snapshot labels
                if path in ("/", "/bottom.html", "/peak.html"):
                    lbl = await pg.evaluate("""() => {
                      const ids = ['athRefAt','dataStatusText','bsFresh','pkStatusText'];
                      return ids.map(i => { const e=document.getElementById(i); return e?e.textContent.trim():null; })
                                .filter(Boolean).join(' | ');
                    }""")
                    snaps[path] = lbl
                if path == "/peak.html":
                    gated = await pg.evaluate("""() => {
                      const c=document.querySelector('.pk-score-card');
                      const min=document.getElementById('pkScoreMin');
                      const num=document.getElementById('pkScore');
                      const visible = num ? getComputedStyle(num).display !== 'none' && num.offsetParent !== null : null;
                      return {low: c ? c.classList.contains('is-lowcov') : null,
                              minText: min ? min.textContent.trim() : null,
                              minHidden: min ? min.hidden : null,
                              numVisible: visible};
                    }""")
                    if not gated["low"] or gated["numVisible"]:
                        problems.append((path, tag, "peak gate:" + str(gated)))
                if path.startswith("/altcoins"):
                    rows = await pg.evaluate("document.querySelectorAll('#altRows tr').length")
                    if rows < 25:
                        problems.append((path, tag, "alt rows %d" % rows))
                if msgs:
                    problems.append((path, tag, msgs[:4]))
                await pg.screenshot(path=os.path.join(OUT, path.strip("/").replace("/", "_") + "_" + tag + ".png"), full_page=(tag == "1440"))
                await pg.close()

        # JS disabled: altcoins table must still render
        ctx = await b.new_context(java_script_enabled=False, viewport={"width": 390, "height": 844})
        pg = await ctx.new_page()
        await pg.goto(BASE + "/altcoins.html", wait_until="domcontentloaded")
        rows = await pg.evaluate("document.querySelectorAll('#altRows tr').length")
        cards = await pg.evaluate("document.querySelectorAll('#altCards .alt-card').length")
        print(f"no-JS altcoins: table rows {rows}, cards {cards}")
        if rows < 25 or cards < 25:
            problems.append(("/altcoins.html", "nojs", f"rows {rows} cards {cards}"))
        await pg.screenshot(path=os.path.join(OUT, "altcoins_nojs_390.png"), full_page=True)
        await ctx.close()
        await b.close()

    print("snapshot labels:")
    for k, v in snaps.items():
        print(" ", k, "->", v)
    print("problems:", len(problems))
    for x in problems:
        print("  -", x)


if __name__ == "__main__":
    asyncio.run(main())
