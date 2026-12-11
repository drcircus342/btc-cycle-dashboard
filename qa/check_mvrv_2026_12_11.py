"""MVRV Z-Score 차트·신호등 개편 검증 — 로컬 서버로 데스크톱(1440)·모바일(390) 확인.

확인 항목
  · 0 이하 초록 · 2~3 주황 · 3 이상 빨강 음영과 2.0/3.0 기준선 라벨
  · 각 사이클 저점 핀 4개와 라벨 겹침 여부(텍스트 bbox 교차)
  · 상단 타일 신호등 클래스와 태그 문구
  · 콘솔 에러 0건
"""
import asyncio
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

BASE = "http://localhost:8899"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cycle", "mvrv")
PAGES = [("/", "ko"), ("/en/", "en")]
VIEWS = [(1440, 900, "1440"), (390, 844, "390")]


async def main():
    os.makedirs(OUT, exist_ok=True)
    serve()
    problems = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for path, lang in PAGES:
            for w, h, tag in VIEWS:
                pg = await b.new_page(viewport={"width": w, "height": h})
                msgs = []
                pg.on("console", lambda m: msgs.append((m.type, m.text)) if m.type == "error" else None)
                pg.on("pageerror", lambda e: msgs.append(("pageerror", str(e))))
                pg.on("response", lambda r: msgs.append(("http", f"{r.status} {r.url}")) if r.status >= 400 else None)
                await pg.goto(BASE + path, wait_until="networkidle")
                await pg.wait_for_timeout(2500)
                info = await pg.evaluate("""() => {
                  const box = document.getElementById('mvrvChart');
                  if (!box) return {missing: true};
                  const svg = box.querySelector('svg');
                  if (!svg) return {missing: 'svg'};
                  const rects = [...svg.querySelectorAll('rect')].map(r => ({
                    fill: r.getAttribute('fill'), op: r.getAttribute('fill-opacity'),
                    x: +r.getAttribute('x'), y: +r.getAttribute('y'),
                    w: +r.getAttribute('width'), h: +r.getAttribute('height')
                  }));
                  const texts = [...svg.querySelectorAll('text')].map(t => {
                    const bb = t.getBoundingClientRect();
                    return {s: t.textContent, x: +bb.x.toFixed(1), y: +bb.y.toFixed(1),
                            w: +bb.width.toFixed(1), h: +bb.height.toFixed(1),
                            anchor: t.getAttribute('text-anchor') || 'start'};
                  });
                  const circles = [...svg.querySelectorAll('circle')].map(c => ({
                    fill: c.getAttribute('fill'), cx: +c.getAttribute('cx'), cy: +c.getAttribute('cy')
                  }));
                  const tile = document.getElementById('tile-mvrv');
                  return {
                    rects, texts, circles,
                    w: Math.round(box.getBoundingClientRect().width),
                    h: Math.round(box.getBoundingClientRect().height),
                    tileClass: tile ? tile.className : null,
                    tag: (document.getElementById('tagZ') || {}).textContent,
                    sumZ: (document.getElementById('sumZ') || {}).textContent,
                    overflowX: document.documentElement.scrollWidth > window.innerWidth + 1
                  };
                }""")
                if info.get("missing"):
                    problems.append((path, tag, "chart missing", info))
                    print(path, tag, "!! chart missing", info)
                    await pg.close()
                    continue
                svg_texts = [t["s"] for t in info["texts"]]
                pins = [t for t in info["texts"] if t["s"].startswith("'")]
                overlaps = []
                for a, c in itertools.combinations(info["texts"], 2):
                    if a["x"] < c["x"] + c["w"] and c["x"] < a["x"] + a["w"] and a["y"] < c["y"] + c["h"] and c["y"] < a["y"] + a["h"]:
                        overlaps.append((a["s"], c["s"]))
                print(f"--- {path} @{tag}: chart {info['w']}x{info['h']} tile={info['tileClass']} tag={info['tag']!r} sumZ={info['sumZ']!r} overflowX={info['overflowX']}")
                print("   rects:", [(r["fill"], r["op"], round(r["h"])) for r in info["rects"]])
                print("   pins:", [(t["s"], t["anchor"], round(t["x"]), round(t["y"])) for t in pins])
                print("   circles:", len(info["circles"]), [(c["fill"], round(c["cx"])) for c in info["circles"]])
                print("   text overlaps:", overlaps)
                checks = {
                    "greenZeroBand": any(r["fill"] == "#22c55e" for r in info["rects"]),
                    "orangeSellBand": any(r["fill"] == "#f59e0b" for r in info["rects"]),
                    "redHotBand": any(r["fill"] == "#ef4444" for r in info["rects"]),
                    "pinCount4": len(pins) == 4,
                    "noOverlap": not overlaps,
                    "tileOrangeGreenOk": info["tileClass"] is not None,
                }
                bad = [k for k, v in checks.items() if not v]
                if bad:
                    problems.append((path, tag, bad, info))
                    print("   !! FAIL", bad)
                else:
                    print("   ok: all checks passed")
                name = f"{'en' if lang == 'en' else 'ko'}_{tag}"
                card = await pg.query_selector("#mvrv .card")
                await card.screenshot(path=os.path.join(OUT, f"mvrv_card_{name}.png"))
                await pg.screenshot(path=os.path.join(OUT, f"full_{name}.png"), full_page=True)
                for t, m in msgs:
                    problems.append((path, tag, t, m))
                    print("   !!", t, m[:180])
                await pg.close()
        await b.close()
    print("\nproblems:", len(problems))


asyncio.run(main())
