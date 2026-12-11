"""why-bitcoin 섹션별 스크린샷 (1440 / 390) — 육안 확인용."""
import asyncio, os, sys
os.environ.setdefault("LD_LIBRARY_PATH", "/workspace/.libs/all")
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import serve

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "qa", "why-bitcoin")
BASE = "http://localhost:8899"


async def main():
    httpd = serve.serve()
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(args=["--no-sandbox"], env=dict(os.environ))
            for path, tag in [("/why-bitcoin.html", "ko"), ("/en/why-bitcoin.html", "en")]:
                for w in (1440, 390):
                    pg = await b.new_page(viewport={"width": w, "height": 900})
                    await pg.goto(BASE + path, wait_until="networkidle")
                    await pg.wait_for_timeout(2000)
                    for sec in ("money", "assets", "supply", "practice", "faq"):
                        node = await pg.query_selector("#" + sec)
                        if not node:
                            continue
                        await node.scroll_into_view_if_needed()
                        await pg.wait_for_timeout(400)
                        await node.screenshot(path=os.path.join(OUT, f"{tag}_{w}_{sec}.png"))
                    await pg.close()
            await b.close()
    finally:
        httpd.shutdown()


asyncio.run(main())
