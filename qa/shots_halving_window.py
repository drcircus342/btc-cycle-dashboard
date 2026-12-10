"""#window (02-2 · Halving Window) 섹션 스크린샷 — 한/영 · 1440/390."""
import asyncio, os, sys
from playwright.async_api import async_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve, PORT  # noqa: E402

BASE = f"http://127.0.0.1:{PORT}"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "halving-window")


async def main():
    os.makedirs(OUT, exist_ok=True)
    serve()
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for path, tag in [("/halving.html", "ko"), ("/en/halving.html", "en")]:
            for w in (1440, 390):
                ctx = await b.new_context(viewport={"width": w, "height": 1000},
                                          device_scale_factor=2 if w == 390 else 1)
                pg = await ctx.new_page()
                errs = []
                pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
                pg.on("pageerror", lambda e: errs.append(str(e)))
                await pg.goto(BASE + path, wait_until="networkidle")
                await pg.wait_for_timeout(3200)
                el = await pg.query_selector("#window")
                await el.scroll_into_view_if_needed()
                await pg.wait_for_timeout(700)
                await el.screenshot(path=os.path.join(OUT, f"{tag}-{w}.png"))
                info = await pg.evaluate("""() => {
                  const de = document.documentElement;
                  const box = document.querySelector('#hvWinChart');
                  return {overflow: de.scrollWidth - window.innerWidth,
                          boxW: box ? Math.round(box.getBoundingClientRect().width) : null};
                }""")
                print(tag, w, info, "console errors:", len(errs))
                if errs:
                    print("   ", errs[:5])
                await ctx.close()
        await b.close()

asyncio.run(main())
