"""2026-12-11 사이클 대시보드 개편 검증 — 로컬 서버로 데스크톱(1440)·모바일(390) 확인."""
import asyncio
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

BASE = "http://localhost:8899"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cycle")
PAGES = ["/", "/bottom.html", "/peak.html", "/en/", "/en/bottom.html", "/en/peak.html"]
VIEWS = [(1440, 900, "1440"), (390, 844, "390")]


async def main():
    os.makedirs(OUT, exist_ok=True)
    serve()
    errors = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for path in PAGES:
            for w, h, tag in VIEWS:
                pg = await b.new_page(viewport={"width": w, "height": h})
                msgs = []
                pg.on("console", lambda m: msgs.append((m.type, m.text)) if m.type in ("error",) else None)
                pg.on("pageerror", lambda e: msgs.append(("pageerror", str(e))))
                pg.on("response", lambda r: msgs.append(("http404", r.url)) if r.status >= 400 else None)
                await pg.goto(BASE + path, wait_until="networkidle")
                await pg.wait_for_timeout(2500)
                info = await pg.evaluate("""() => {
                  const nav = document.querySelector('.site-nav');
                  const r = nav ? nav.getBoundingClientRect() : null;
                  const links = [...document.querySelectorAll('.site-nav a')].map(a => a.textContent.trim());
                  const charts = [...document.querySelectorAll('[id$="Chart"], #fngGauge')].map(el => ({
                    id: el.id, h: Math.round(el.getBoundingClientRect().height),
                    svg: !!el.querySelector('svg'), txt: (el.textContent || '').trim().slice(0, 40)
                  }));
                  return {navH: r ? Math.round(r.height) : null, navW: r ? Math.round(r.width) : null,
                          links, charts, overflowX: document.documentElement.scrollWidth > window.innerWidth + 1,
                          title: document.title};
                }""")
                name = path.strip("/").replace("/", "_") or "index"
                await pg.screenshot(path=os.path.join(OUT, f"{name}_{tag}.png"), full_page=True)
                print(f"{path} @{tag}: navH={info['navH']} navW={info['navW']} overflowX={info['overflowX']}")
                print("   nav:", " | ".join(info["links"]))
                for c in info["charts"]:
                    print(f"   chart {c['id']}: h={c['h']} svg={c['svg']} {c['txt']!r}")
                if msgs:
                    for t, m in msgs:
                        errors.append((path, tag, t, m))
                        print("   !!", t, m[:180])
                await pg.close()
        await b.close()
    print("\nconsole errors:", len(errors))
    for e in errors:
        print(" ", e[0], e[1], e[2], e[3][:200])


asyncio.run(main())
