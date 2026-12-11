"""라이브(www.bitcyclelab.com) MVRV Z-Score 개편 검증 — 1440·390 스크린샷과 콘솔 오류 확인.

산출물: qa/cycle/live/mvrv_updated_1440.png, mvrv_updated_390.png, full_*_*.png
"""
import asyncio
import itertools
import os

from playwright.async_api import async_playwright

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cycle", "live")
PAGES = [("/", "ko"), ("/en/", "en")]
VIEWS = [(1440, 900, "1440"), (390, 844, "390")]


async def main():
    os.makedirs(OUT, exist_ok=True)
    problems = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for path, lang in PAGES:
            for w, h, tag in VIEWS:
                pg = await b.new_page(viewport={"width": w, "height": h})
                msgs = []
                pg.on("console", lambda m: msgs.append((m.type, m.text, (m.location or {}).get("url", ""))) if m.type == "error" else None)
                pg.on("pageerror", lambda e: msgs.append(("pageerror", str(e), "")))
                await pg.goto("https://www.bitcyclelab.com" + path, wait_until="networkidle")
                await pg.wait_for_timeout(3000)
                info = await pg.evaluate("""() => {
                  const box = document.getElementById('mvrvChart');
                  const svg = box && box.querySelector('svg');
                  if (!svg) return {missing: true};
                  const texts = [...svg.querySelectorAll('text')].map(t => {
                    const b = t.getBoundingClientRect();
                    return {s: t.textContent, x: +b.x.toFixed(1), y: +b.y.toFixed(1), w: +b.width.toFixed(1), h: +b.height.toFixed(1)};
                  });
                  const rects = [...svg.querySelectorAll('rect')].map(r => ({fill: r.getAttribute('fill'), h: Math.round(+r.getAttribute('height'))}));
                  const tile = document.getElementById('tile-mvrv');
                  return {
                    texts, rects,
                    pins: texts.filter(t => t.s.startsWith("'")).map(t => t.s),
                    circles: svg.querySelectorAll('circle').length,
                    tile: tile ? tile.className : null,
                    tag: (document.getElementById('tagZ') || {}).textContent,
                    sumZ: (document.getElementById('sumZ') || {}).textContent,
                    chartW: Math.round(box.getBoundingClientRect().width),
                    chartH: Math.round(box.getBoundingClientRect().height),
                    legend: !!document.getElementById('mvrvLegend'),
                    overflowX: document.documentElement.scrollWidth > window.innerWidth + 1
                  };
                }""")
                if info.get("missing"):
                    problems.append((path, tag, "chart missing"))
                    print(path, tag, "!! chart missing")
                    await pg.close()
                    continue
                overlaps = [(a["s"], c["s"]) for a, c in itertools.combinations(info["texts"], 2)
                            if a["x"] < c["x"] + c["w"] and c["x"] < a["x"] + a["w"]
                            and a["y"] < c["y"] + c["h"] and c["y"] < a["y"] + a["h"]]
                zones = {r["fill"]: r["h"] for r in info["rects"]}
                print(f"--- {path} @{tag} {info['chartW']}x{info['chartH']} tile={info['tile']} tag={info['tag']!r} sumZ={info['sumZ']!r} legend={info['legend']} overflowX={info['overflowX']}")
                print("   zones:", zones, "circles:", info["circles"])
                print("   pins:", info["pins"], "overlaps:", overlaps)
                ok = (zones.get("#22c55e") and zones.get("#f59e0b") and zones.get("#ef4444")
                      and len(info["pins"]) == 4 and not overlaps and info["legend"] and not info["overflowX"])
                print("   ok:", bool(ok))
                if not ok:
                    problems.append((path, tag, "checks failed"))
                name = ("en_" if lang == "en" else "") + tag
                sec = await pg.query_selector("#mvrv")
                await sec.screenshot(path=os.path.join(OUT, f"mvrv_updated_{name}.png"))
                await pg.screenshot(path=os.path.join(OUT, f"full_updated_{name}.png"), full_page=True)
                for t, m, loc in msgs:
                    site = t == "pageerror" or "/assets/js/" in loc
                    if site:
                        problems.append((path, tag, t, m))
                        print("   !! SITE", t, loc, m[:140])
                print(f"   third-party resource errors (sandbox 429/503 blocks): {sum(1 for _t, _m, loc in msgs if _t != 'pageerror' and '/assets/js/' not in loc)}")
                await pg.close()
        await b.close()
    print("\nproblems:", len(problems))


asyncio.run(main())
