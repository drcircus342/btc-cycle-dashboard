import asyncio, os
from playwright.async_api import async_playwright
BASE="http://localhost:8899"; OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"en-and-guides")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--no-sandbox"])
        for path,sel,name in [("/en/peak.html","#score","peak_score_390"),("/en/peak.html","#exit","peak_exit_390"),
                              ("/en/cashflow.html","#simulator","cashflow_sim_390"),("/en/strategies.html","#backtest","strategies_bt_390")]:
            pg=await b.new_page(viewport={"width":390,"height":844})
            await pg.goto(BASE+path, wait_until="networkidle"); await pg.wait_for_timeout(3000)
            el=await pg.query_selector(sel)
            await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(500)
            await el.screenshot(path=os.path.join(OUT,name+".png"))
            await pg.close()
        await b.close()
asyncio.run(main())
