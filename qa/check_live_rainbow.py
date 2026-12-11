"""라이브 파워법칙 레인보우 검증 — 한·영 데스크톱(1440)·모바일(390) 스크린샷·콘솔 오류·반감기 선."""
import asyncio
import os

os.environ.setdefault("LD_LIBRARY_PATH",
                      "/workspace/tmp/chrome-root/usr/lib/x86_64-linux-gnu:/workspace/tmp/chrome-root/lib/x86_64-linux-gnu")

from playwright.async_api import async_playwright  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cycle", "live")
PAGES = [("/", "ko"), ("/en/", "en")]
VIEWS = [(1440, 900, "1440"), (390, 844, "390")]


async def main():
    os.makedirs(OUT, exist_ok=True)
    total_err = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for path, lang in PAGES:
            for w, h, tag in VIEWS:
                pg = await b.new_page(viewport={"width": w, "height": h})
                msgs = []
                pg.on("pageerror", lambda e: msgs.append(("pageerror", str(e))))
                pg.on("console", lambda m: msgs.append(("console", m.text)) if m.type == "error" else None)
                await pg.goto("https://www.bitcyclelab.com" + path, wait_until="networkidle")
                await pg.wait_for_timeout(3500)
                info = await pg.evaluate("""() => {
                  const svg = document.querySelector('#rainbowChart svg');
                  const labels = svg ? [...svg.querySelectorAll('text')].map(t => t.textContent)
                                       .filter(t => /차|H\\d/.test(t)) : [];
                  return {
                    price: (document.getElementById('btcUsd') || {}).textContent,
                    chip: (document.getElementById('bandChip') || {}).textContent,
                    sub: (document.getElementById('bandChipSub') || {}).textContent,
                    sum: (document.getElementById('sumBand') || {}).textContent,
                    val: (document.getElementById('sumBandVal') || {}).textContent,
                    pct: (document.getElementById('sumBandPct') || {}).textContent,
                    tiles: [...document.querySelectorAll('.cyc-sum')].map(el => ({
                      id: el.id, light: el.getAttribute('data-light'),
                      v: (el.querySelector('.cyc-sum-v') || {}).textContent,
                      tag: (el.querySelector('.cyc-tag') || {}).textContent })),
                    charts: [...document.querySelectorAll('[id$="Chart"], #fngGauge')].map(el => ({
                      id: el.id, h: Math.round(el.getBoundingClientRect().height), svg: !!el.querySelector('svg') })),
                    halvingLabels: labels,
                    polys: svg ? svg.querySelectorAll('polygon').length : 0,
                    overflow: document.documentElement.scrollWidth > window.innerWidth + 1
                  };
                }""")
                base = f"rainbow_powerlaw_{lang}_{tag}"
                await pg.screenshot(path=os.path.join(OUT, base + "_full.png"), full_page=True)
                card = await pg.query_selector("#rainbow .card")
                if card:
                    await pg.evaluate("() => {document.querySelectorAll('header, .site-header').forEach(e => e.style.position = 'static');}")
                    await card.scroll_into_view_if_needed()
                    await pg.evaluate("() => window.scrollBy(0, -90)")
                    await pg.wait_for_timeout(500)
                    await card.screenshot(path=os.path.join(OUT, base + "_card.png"))
                tiles = await pg.query_selector(".cyc-sum-grid")
                if tiles:
                    await tiles.scroll_into_view_if_needed()
                    await pg.evaluate("() => window.scrollBy(0, -140)")
                    await pg.wait_for_timeout(400)
                    await tiles.screenshot(path=os.path.join(OUT, base + "_tiles.png"))
                total_err += len(msgs)
                print(f"[{lang} {tag}] price {info['price']} | {info['chip']} | {info['sub']}")
                print(f"   sum {info['sum']} / {info['val']} / pct {info['pct']} | polys {info['polys']} | overflow {info['overflow']}")
                print(f"   halving labels {info['halvingLabels']}")
                print(f"   tiles {[(t['id'], t['light'], t['v'], t['tag']) for t in info['tiles']]}")
                print(f"   charts {[(c['id'], c['h'], c['svg']) for c in info['charts']]}")
                print(f"   console/page errors: {len(msgs)}")
                for m in msgs[:5]:
                    print("     !", m[0], m[1][:180])
        await b.close()
    print("TOTAL ERRORS:", total_err)


asyncio.run(main())
