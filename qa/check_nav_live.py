"""Extra QA: nav layout at 768/900px and the live-price path with a mocked CoinGecko response."""
import asyncio
import json
import os

from playwright.async_api import async_playwright

BASE = "http://localhost:8899"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "en-and-guides")

MOCK_MARKETS = [{
    "id": "bitcoin", "symbol": "btc", "name": "Bitcoin",
    "current_price": 50555.5, "market_cap": 1000000000000,
    "total_volume": 50000000000, "high_24h": 51200.0, "low_24h": 49500.0,
    "ath": 126080, "ath_date": "2025-10-06T10:57:42.000Z",
    "ath_change_percentage": -59.9, "price_change_percentage_24h": 1.25,
}]
MOCK_SIMPLE = {"bitcoin": {"krw": 66000000, "usd_24h_change": 1.25}}


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=["--no-sandbox"])
        for width in (768, 900):
            for path in ("/", "/en/", "/en/strategies.html", "/en/peak.html"):
                pg = await browser.new_page(viewport={"width": width, "height": 800})
                await pg.goto(BASE + path, wait_until="networkidle")
                await pg.wait_for_timeout(800)
                info = await pg.evaluate(
                    """() => {
                  const links=[...document.querySelectorAll('.site-nav a')];
                  const rows=new Set(links.map(a=>Math.round(a.getBoundingClientRect().top))).size;
                  const last=links.length?links[links.length-1].getBoundingClientRect():null;
                  const lang=document.querySelector('.lang-switch')?.getBoundingClientRect();
                  const brand=document.querySelector('.brand').getBoundingClientRect();
                  return {rows, rightEdge: last?Math.round(last.right):null, langLeft: lang?Math.round(lang.left):null,
                          brandRight: Math.round(brand.right), vw: window.innerWidth,
                          overlapBrandLang: lang? brand.right > lang.left : false,
                          overlapNavLang: (last && lang)? last.right > lang.left : false};
                }"""
                )
                name = (path.strip("/").replace("/", "_") or "root") + f"_nav{width}.png"
                await pg.screenshot(path=os.path.join(OUT, name), clip={"x": 0, "y": 0, "width": width, "height": 90})
                print(path, width, json.dumps(info))
                await pg.close()

        # Mocked live data on both language homes
        for path in ("/en/", "/"):
            pg = await browser.new_page(viewport={"width": 1440, "height": 900})
            await pg.route("**/api.coingecko.com/**", lambda route: asyncio.ensure_future(
                route.fulfill(status=200, content_type="application/json",
                              headers={"access-control-allow-origin": "*"},
                              body=json.dumps(MOCK_MARKETS if "markets" in route.request.url else MOCK_SIMPLE))
            ))
            await pg.goto(BASE + path, wait_until="networkidle")
            await pg.wait_for_timeout(2500)
            res = await pg.evaluate(
                """() => ({price: document.querySelector('#btcUsd')?.textContent,
                           change: document.querySelector('#btcChange')?.textContent,
                           status: document.querySelector('#dataStatusText')?.textContent,
                           mdd: document.querySelector('#athMdd')?.textContent})"""
            )
            print("MOCK", path, json.dumps(res, ensure_ascii=False))
            await pg.screenshot(path=os.path.join(OUT, ("en" if path.startswith("/en") else "root") + "_live_mock.png"))
            await pg.close()
        await browser.close()


asyncio.run(main())
