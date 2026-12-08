import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--no-sandbox"])
        for url in ["https://www.bitcyclelab.com/en/","https://www.bitcyclelab.com/en/strategies.html"]:
            pg=await b.new_page(viewport={"width":1440,"height":900})
            errs=[]
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.on("console", lambda m: errs.append(m.text) if m.type=="error" else None)
            await pg.goto(url, wait_until="networkidle", timeout=60000)
            await pg.wait_for_timeout(4000)
            info=await pg.evaluate("""() => ({
              title: document.title,
              price: document.querySelector('#btcUsd')?.textContent,
              rows: document.querySelectorAll('#btRows tr').length,
              invested: document.querySelector('#btRows tr td:nth-child(2)')?.textContent,
              chart: !!document.querySelector('#btChartBox svg'),
              overflow: document.documentElement.scrollWidth - window.innerWidth
            })""")
            print(url, json.dumps(info,ensure_ascii=False), "errors:", [e for e in errs if 'coingecko' not in e.lower() and 'ERR_FAILED' not in e][:3])
            await pg.close()
        await b.close()
asyncio.run(main())
