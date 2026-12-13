"""Screenshot + console check for given local paths."""
import asyncio, os, sys
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve, PORT
BASE = f"http://127.0.0.1:{PORT}"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "wallets-shots")

async def main(paths, width=1440):
    os.makedirs(OUT, exist_ok=True)
    serve()
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for path in paths:
            ctx = await b.new_context(viewport={"width": width, "height": 1000})
            pg = await ctx.new_page()
            errs = []
            pg.on("console", lambda m: errs.append(m.type + ": " + m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
            r = await pg.goto(BASE + path, wait_until="domcontentloaded")
            await pg.wait_for_timeout(1400)
            ov = await pg.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
            hangul = await pg.evaluate("""() => [...document.querySelectorAll('body *')].filter(el => el.children.length === 0 && /[\\uac00-\\ud7a3]/.test(el.textContent||'')).length""")
            name = path.strip("/").replace("/", "_")
            await pg.screenshot(path=os.path.join(OUT, f"{name}_{width}.png"), full_page=True)
            print(path, r.status, "overflow", ov, "hangul", hangul, "errors", [e for e in errs if "_vercel" not in e][:4])
            await ctx.close()
        await b.close()

w = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 1440
paths = [a for a in sys.argv[1:] if a.startswith("/")]
asyncio.run(main(paths, w))
