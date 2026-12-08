import asyncio, json, os
from playwright.async_api import async_playwright
BASE="http://localhost:8899"; OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"en-and-guides")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":1440,"height":1000})
        errs=[]
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("console", lambda m: errs.append("console:"+m.text) if m.type=="error" and "coingecko" not in m.text else None)
        await pg.goto(BASE+"/en/strategies.html", wait_until="networkidle")
        await pg.wait_for_timeout(4000)
        info=await pg.evaluate("""() => ({
          initial: document.querySelector('#btInitial')?.value,
          monthly: document.querySelector('#btMonthly')?.value,
          rows: [...document.querySelectorAll('#btRows tr')].map(r=>r.innerText.replace(/\\n/g,' | ').slice(0,150)),
          note: document.querySelector('#btTableNote')?.textContent,
          summary: document.querySelector('#btRangeSummary')?.textContent
        })""")
        print(json.dumps(info,ensure_ascii=False,indent=1))
        el=await pg.query_selector("#backtest")
        await el.screenshot(path=os.path.join(OUT,"en_backtest_section.png"))
        # table only
        t=await pg.query_selector(".bt-table-wrap")
        await t.screenshot(path=os.path.join(OUT,"en_backtest_table.png"))
        print("errors",errs[:5])
        await b.close()
asyncio.run(main())
