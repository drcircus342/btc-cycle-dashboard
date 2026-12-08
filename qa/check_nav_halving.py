"""전 페이지 회귀 점검: JS pageerror 0, 모바일 가로 넘침 0 (내비게이션 수정 뒤 확인용)."""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
from serve import serve, PORT

PAGES = [
    "/", "/peak.html", "/cashflow.html", "/strategies.html", "/halving.html",
    "/guides/index.html", "/guides/halving-cycle-timing.html",
    "/en/", "/en/peak.html", "/en/cashflow.html", "/en/strategies.html", "/en/halving.html",
    "/404.html",
]


async def main():
    serve()
    bad = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for path in PAGES:
            for w in (1440, 390):
                pg = await b.new_page(viewport={"width": w, "height": 900})
                errs = []
                pg.on("pageerror", lambda e: errs.append(str(e)))
                pg.on("console", lambda m: errs.append("console: " + m.text) if m.type == "error" and "favicon" not in m.text else None)
                await pg.goto(f"http://127.0.0.1:{PORT}{path}", wait_until="networkidle")
                await pg.wait_for_timeout(1800)
                ov = await pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
                nav = await pg.evaluate("!!document.querySelector('.site-nav a[href$=\"halving.html\"]')")
                print(f"{path:38s} {w:5d} overflow={ov:3d} halving-nav={nav} errors={len(errs)}")
                if ov > 0 or errs or not nav:
                    bad.append((path, w, ov, errs[:2], nav))
                await pg.close()
        await b.close()
    if bad:
        print("ISSUES:", bad)
        sys.exit(1)
    print("OK")


asyncio.run(main())
