"""파워법칙 레인보우(한·영) 로컬 렌더 검증 — 차트·요약 타일 신호등·콘솔 오류."""
import asyncio
import os
import sys

os.environ.setdefault("LD_LIBRARY_PATH",
                      "/workspace/tmp/chrome-root/usr/lib/x86_64-linux-gnu:/workspace/tmp/chrome-root/lib/x86_64-linux-gnu")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cycle", "local")
PAGES = ["/", "/en/"]
VIEWS = [(1440, 900, "1440"), (390, 844, "390")]


async def main():
    os.makedirs(OUT, exist_ok=True)
    serve()
    bad = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for path in PAGES:
            for w, h, tag in VIEWS:
                pg = await b.new_page(viewport={"width": w, "height": h})
                msgs = []
                pg.on("pageerror", lambda e: msgs.append(("pageerror", str(e))))
                pg.on("console lambda" if False else "console",
                      lambda m: msgs.append(("console", m.text)) if m.type == "error" else None)
                await pg.goto("http://127.0.0.1:8899" + path, wait_until="networkidle")
                await pg.wait_for_timeout(2500)
                info = await pg.evaluate("""() => {
                  const box = document.getElementById('rainbowChart');
                  const svg = box ? box.querySelector('svg') : null;
                  return {
                    price: (document.getElementById('btcUsd') || {}).textContent,
                    chip: (document.getElementById('bandChip') || {}).textContent,
                    sub: (document.getElementById('bandChipSub') || {}).textContent,
                    sum: (document.getElementById('sumBand') || {}).textContent,
                    tiles: [...document.querySelectorAll('.cyc-sum')].map(el => ({
                      id: el.id, light: el.getAttribute('data-light'),
                      k: (el.querySelector('.cyc-sum-k') || {}).textContent,
                      v: (el.querySelector('.cyc-sum-v') || {}).textContent,
                      tag: (el.querySelector('.cyc-tag') || {}).textContent
                    })),
                    chartH: box ? Math.round(box.getBoundingClientRect().height) : null,
                    svgOK: !!svg,
                    polys: svg ? svg.querySelectorAll('polygon').length : 0,
                    overflow: document.documentElement.scrollWidth > window.innerWidth + 1
                  };
                }""")
                name = ("en-" if path.startswith("/en") else "ko-") + tag
                page_png = os.path.join(OUT, f"page_{name}.png")
                await pg.screenshot(path=page_png, full_page=True)
                boxes = await pg.evaluate("""() => {
                  const doc = (sel) => { const el = document.querySelector(sel); if (!el) return null;
                    const r = el.getBoundingClientRect();
                    return {x: r.left + window.scrollX, y: r.top + window.scrollY, w: r.width, h: r.height}; };
                  return {tiles: doc('.cyc-sum-grid'), key: doc('.cyc-light-key'), rainbow: doc('#rainbow .card')};
                }""")
                from PIL import Image as _Img
                im = _Img.open(page_png)
                for key_name, extra in (("tiles", 0), ("rainbowcard", 0)):
                    b = boxes.get("key" if key_name == "tiles" else "rainbow")
                    if not b:
                        continue
                    bot = boxes["tiles"]["y"] + boxes["tiles"]["h"] if key_name == "tiles" else b["y"] + b["h"]
                    top = b["y"] - (8 if key_name == "tiles" else 0)
                    im.crop((int(b["x"]) - 4, int(top), int(b["x"] + b["w"]) + 4, int(bot) + 8)).save(
                        os.path.join(OUT, f"{key_name}_{name}.png"))
                el = await pg.query_selector("#rainbow .card")
                if el:
                    await el.scroll_into_view_if_needed()
                    await pg.wait_for_timeout(400)
                    await el.screenshot(path=os.path.join(OUT, f"card_{name}.png"))
                tiles = await pg.query_selector(".cyc-sum-grid")
                if tiles:
                    await pg.evaluate("() => {document.querySelectorAll('header, .site-header').forEach(e => e.style.position = 'static');}")
                    await tiles.scroll_into_view_if_needed()
                    await pg.evaluate("() => window.scrollBy(0, -150)")
                    await pg.wait_for_timeout(400)
                    key = await pg.query_selector(".cyc-light-key")
                    if key:
                        await key.screenshot(path=os.path.join(OUT, f"key_{name}.png"))
                    await tiles.screenshot(path=os.path.join(OUT, f"tiles_{name}.png"))
                bad += len(msgs)
                print(path, tag, info["chip"], "|", info["sub"], "|", info["sum"],
                      "| svg", info["svgOK"], "polys", info["polys"], "h", info["chartH"],
                      "overflow", info["overflow"], "errors", len(msgs))
                for t in info["tiles"]:
                    print("    ", t["id"], t["light"], t["k"].strip(), t["v"], t["tag"])
                for m in msgs[:6]:
                    print("   !", m)
        await b.close()
    print("total console errors:", bad)


asyncio.run(main())
