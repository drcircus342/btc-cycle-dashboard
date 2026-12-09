"""Render every guide at 1440 and 390 to catch overflow, console/page errors and
broken layouts after the SEO pass. Screenshots go to qa/share/g_<name>_<w>.png.
"""
import asyncio
import os
import sys

from playwright.async_api import async_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve  # noqa: E402

BASE = "http://localhost:8899"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "share")
GUIDES = sorted(f for f in os.listdir(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "guides")) if f.endswith(".html"))


async def main():
    os.makedirs(OUT, exist_ok=True)
    serve()
    rows = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for g in GUIDES:
            for w in (1440, 390):
                ctx = await b.new_context(viewport={"width": w, "height": 900})
                pg = await ctx.new_page()
                errs = []
                pg.on("console", lambda m: errs.append(m.type + ": " + m.text) if m.type == "error" else None)
                pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
                await pg.goto(BASE + "/guides/" + g, wait_until="networkidle")
                await pg.wait_for_timeout(500)
                r = await pg.evaluate("""() => {
                  const de = document.documentElement;
                  const bad = [...document.querySelectorAll('body *')].filter(el => {
                    const b = el.getBoundingClientRect();
                    return b.width > 0 && (b.right > window.innerWidth + 2 || b.left < -2) &&
                      !el.closest('.table-wrap, .skip-link') && !el.classList.contains('skip-link');
                  }).slice(0,3).map(el => el.tagName + '.' + (el.className||''));
                  const p = document.querySelector('.article-body p');
                  const cta = document.querySelector('.guide-cta');
                  return {overflow: de.scrollWidth - window.innerWidth, bad,
                          firstP: p ? p.textContent.trim().slice(0, 50) : null,
                          cta: cta ? [...cta.querySelectorAll('a')].map(a=>a.getAttribute('href')) : null};
                }""")
                if w == 390:
                    await pg.screenshot(path=os.path.join(OUT, "g_%s_390.png" % g.replace(".html", "")))
                rows.append((g, w, r, errs))
                await ctx.close()
        await b.close()

    ok = True
    for g, w, r, errs in rows:
        flag = ""
        if r["overflow"] or r["bad"] or errs or not r["cta"]:
            flag = "  <<<"
            ok = False
        print("%-32s %5d  overflow=%3d bad=%s errors=%d cta=%s%s" % (
            g, w, r["overflow"], r["bad"], len(errs), r["cta"], flag))
        if errs:
            print("     ", errs[:2])
    print("\nRESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
