"""라이브(www.bitcyclelab.com) 상단 3개 박스 스크린샷·검증 (2026-12-12)."""
import asyncio, os
from playwright.async_api import async_playwright

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cycle", "live-top")
BASE = "https://www.bitcyclelab.com"


async def main():
    os.makedirs(OUT, exist_ok=True)
    errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for path, w, h, tag in [("/", 1440, 900, "ko1440"), ("/en/", 1440, 900, "en1440"),
                                ("/", 390, 844, "ko390"), ("/en/", 390, 844, "en390")]:
            pg = await b.new_page(viewport={"width": w, "height": h})
            msgs = []
            pg.on("pageerror", lambda e: msgs.append(("pageerror", str(e))))
            await pg.goto(BASE + path, wait_until="networkidle")
            await pg.wait_for_timeout(3500)
            info = await pg.evaluate("""() => {
              const t = id => { const e = document.getElementById(id); return e ? e.textContent.trim() : null; };
              const cards = [...document.querySelectorAll('.price-panel.cycle-top > .card')].map(c => {
                const r = c.getBoundingClientRect();
                return [c.id, Math.round(r.width), Math.round(r.height)];
              });
              return {cards, badge: t('posBadge'), sub: t('posBadgeSub'), price: t('btcUsd'),
                      krw: t('btcKrw'), chg: t('btcChange'), status: t('dataStatusText'),
                      cyc: t('cycDays'), pct: t('cycHalvingPct'), left: t('cycToHalving'),
                      tl: t('tlNowText'), low: t('tlLow'), lowd: t('tlLowDate'), lowm: t('tlLowMdd'),
                      ratio: t('plRatio'), where: t('plWhere'), model: t('plModel'), lowline: t('plLow'),
                      up: [t('plUpLow'), t('plUpModel')], mdd: t('athMdd'), ath: t('athUsd'),
                      ma: t('posMa200w'),
                      overflow: document.documentElement.scrollWidth > window.innerWidth + 1};
            }""")
            panel = await pg.query_selector('.price-panel.cycle-top')
            await panel.screenshot(path=os.path.join(OUT, f"panel_{tag}.png"))
            await pg.screenshot(path=os.path.join(OUT, f"page_{tag}.png"), clip={"x": 0, "y": 0, "width": w, "height": min(900, h)})
            print(f"\n=== {path} @{w} cards={info['cards']} overflow={info['overflow']}")
            for k in ["badge", "sub", "price", "krw", "chg", "status", "cyc", "pct", "left", "tl",
                      "low", "lowd", "lowm", "ratio", "where", "model", "lowline", "up", "mdd", "ath", "ma"]:
                print(f"   {k:9s} {info[k]}")
            for t, m in msgs:
                errs.append((path, tag, t, m[:160]))
                print("   !!", t, m[:160])
            await pg.close()
        await b.close()
    print("\npageerrors:", len(errs))


asyncio.run(main())
