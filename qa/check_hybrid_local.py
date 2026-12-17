import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import serve
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "qa", "hybrid_local")

async def main():
    os.makedirs(OUT, exist_ok=True)
    httpd = serve.serve()
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for path, tag in [("/index.html", "ko"), ("/en/index.html", "en"), ("/de/index.html", "de"), ("/ja/index.html", "ja"), ("/es/index.html", "es")]:
            pg = await b.new_page(viewport={"width": 1440, "height": 900})
            errs = []
            pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
            pg.on("console", lambda m: errs.append("console: " + m.text) if m.type == "error" else None)
            await pg.goto("http://127.0.0.1:8899" + path, wait_until="networkidle", timeout=60000)
            await pg.wait_for_timeout(2500)
            info = await pg.evaluate("""() => {
              const box = document.querySelector('#sma50VerifyBox');
              const cards = box ? Array.from(box.querySelectorAll('div')).filter(d => d.style && d.style.borderRadius === '10px') : [];
              return {
                box: !!box,
                title: box ? box.querySelector('h3')?.textContent : null,
                paths: box ? box.querySelectorAll('svg path').length : 0,
                legend: box ? Array.from(box.querySelectorAll('.cyc-legend .lg')).map(x => x.textContent.trim()) : [],
                cards: cards.map(c => c.textContent.replace(/\\s+/g, ' ').trim().slice(0, 200)),
                recentRows: box ? box.querySelectorAll('div[style*="border-top"] > div').length : 0,
                sig: document.querySelector('#sma50SignalBadge')?.textContent
              };
            }""")
            print("==", tag, "errors:", errs[:3])
            print(json.dumps(info, ensure_ascii=False, indent=1)[:2200])
            await pg.close()
        # halving page: select hybrid preset
        for path, tag in [("/halving.html", "ko"), ("/en/halving.html", "en")]:
            pg = await b.new_page(viewport={"width": 1440, "height": 900})
            errs = []
            pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
            pg.on("console", lambda m: errs.append("console: " + m.text) if m.type == "error" else None)
            await pg.goto("http://127.0.0.1:8899" + path, wait_until="networkidle", timeout=60000)
            await pg.wait_for_timeout(2000)
            await pg.evaluate("""() => { const r = document.querySelector('input[name="hvPreset"][value="hybrid"]'); r.checked = true; r.dispatchEvent(new Event('change', {bubbles:true})); }""")
            await pg.wait_for_timeout(800)
            info = await pg.evaluate("""() => ({
              radios: document.querySelectorAll('input[name="hvPreset"]').length,
              rows: Array.from(document.querySelectorAll('#hvRows tr')).map(r => r.textContent.replace(/\\s+/g,' ').trim().slice(0,120)),
              rule: document.querySelector('#hvPresetRule')?.textContent.trim().slice(0,200),
              final: document.querySelector('#hvSimFinal')?.textContent,
              ret: document.querySelector('#hvSimRet')?.textContent,
              mdd: document.querySelector('#hvSimMdd')?.textContent,
              legend: document.querySelector('#simLegend')?.textContent.replace(/\\s+/g,' ').trim().slice(0,300)
            })""")
            print("== halving", tag, "errors:", errs[:3])
            print(json.dumps(info, ensure_ascii=False, indent=1)[:2000])
            await pg.close()
        await b.close()
    httpd.shutdown()

asyncio.run(main())
