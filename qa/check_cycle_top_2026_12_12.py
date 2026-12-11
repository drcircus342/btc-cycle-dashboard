"""상단 3개 박스 개편(2026-12-12) 검증 — 로컬 서버 · 데스크톱 1440 / 모바일 390.

확인 항목
  · 콘솔 오류·pageerror·404 0
  · 가로 스크롤 0
  · 상단 3개 박스의 카드 높이와 게이지/타임라인 마커 위치
  · DOM id(btcUsd·btcKrw·btcChange·refreshBtn·dataStatus·cycDays·cycHalvingPct·
    cycToHalving·athMdd·athUsd·athDays)가 살아 있는지
"""
import asyncio
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

BASE = "http://localhost:8899"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cycle", "top")
PAGES = ["/", "/en/"]
VIEWS = [(1440, 900, "1440"), (1024, 900, "1024"), (390, 844, "390"), (360, 740, "360")]
IDS = ["btcUsd", "btcKrw", "btcChange", "refreshBtn", "dataStatus", "dataStatusText",
       "cycDays", "cycHalvingPct", "cycToHalving", "athMdd", "athUsd", "athDays",
       "posBadge", "posBadgeSub", "posPin", "tlFill", "tlNow", "tlNowLb", "tlNowText",
       "tlPeakTick", "tlPeakLb", "plRatio", "plWhere", "plPin", "plLowMark", "plModelMark",
       "plModel", "plLow", "posMa200w", "tlLow", "tlLowDate", "tlLowMdd",
       "plUpLow", "plUpModel"]


async def main():
    os.makedirs(OUT, exist_ok=True)
    serve()
    problems = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for path in PAGES:
            for w, h, tag in VIEWS:
                pg = await b.new_page(viewport={"width": w, "height": h})
                msgs = []
                pg.on("console", lambda m: msgs.append(("console", m.text)) if m.type == "error" else None)
                pg.on("pageerror", lambda e: msgs.append(("pageerror", str(e))))
                pg.on("response", lambda r: msgs.append(("http", f"{r.status} {r.url}")) if r.status >= 400 else None)
                await pg.goto(BASE + path, wait_until="networkidle")
                await pg.wait_for_timeout(3000)
                info = await pg.evaluate("""(ids) => {
                  const box = el => { const r = el.getBoundingClientRect();
                    return {x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}; };
                  const txt = id => { const el = document.getElementById(id); return el ? el.textContent.trim() : null; };
                  const cards = [...document.querySelectorAll('.price-panel.cycle-top > .card')].map(c => ({
                    id: c.id || c.className, box: box(c)
                  }));
                  const pins = ['posPin', 'plPin', 'tlNow'].map(id => {
                    const el = document.getElementById(id);
                    if (!el) return [id, null, null];
                    const p = el.getBoundingClientRect(), t = el.parentElement.getBoundingClientRect();
                    return [id, Math.round(el.style.left), Math.round((p.x + p.width/2 - t.x) / t.width * 100)];
                  });
                  const marks = ['plLowMark', 'plModelMark', 'tlPeakLb'].map(id => {
                    const el = document.getElementById(id);
                    if (!el) return [id, null, null];
                    const p = el.getBoundingClientRect(), t = el.parentElement.getBoundingClientRect();
                    return [id, Math.round(el.style.left), Math.round((p.x - t.x) / t.width * 100)];
                  });
                  const missing = ids.filter(id => !document.getElementById(id));
                  const vals = {};
                  ['btcUsd','btcKrw','btcChange','dataStatusText','cycDays','cycHalvingPct','cycToHalving',
                   'athMdd','athUsd','athDays','posBadge','posBadgeSub','tlNowText','plRatio','plWhere',
                   'plModel','plLow','posMa200w','plLowMark','plModelMark','tlLow','tlLowDate','tlLowMdd','plUpLow','plUpModel'].forEach(id => vals[id] = txt(id));
                  const badges = [...document.querySelectorAll('[class*="cyc-pos-badge"]')].map(e => e.className);
                  return {
                    cards, pins, marks, missing, vals, badges,
                    overflowX: document.documentElement.scrollWidth > window.innerWidth + 1,
                    scrollW: document.documentElement.scrollWidth, innerW: window.innerWidth,
                    pinOverflow: [...document.querySelectorAll('.cyc-gauge-pin b, .cyc-tl-now b')].map(e => {
                      const r = e.getBoundingClientRect(), card = e.closest('.card').getBoundingClientRect();
                      return Math.round(card.right - r.right) < 0 || Math.round(r.left - card.left) < 0;
                    })
                  };
                }""", IDS)
                name = path.strip("/").replace("/", "_") or "index"
                shot = os.path.join(OUT, f"{name}_{tag}.png")
                await pg.screenshot(path=shot, full_page=True)
                clip = os.path.join(OUT, f"{name}_{tag}_top.png")
                await pg.screenshot(path=clip, clip={"x": 0, "y": 0, "width": w, "height": min(900, h)})
                print(f"\n=== {path} @{tag}  overflowX={info['overflowX']} ({info['scrollW']}/{info['innerW']})")
                for c in info["cards"]:
                    print(f"   card {c['id'][:34]:36s} {c['box']}")
                print("   pins   ", info["pins"])
                print("   marks  ", info["marks"])
                print("   badge  ", info["badges"], "| pin labels over card edge:", info["pinOverflow"])
                if info["missing"]:
                    problems.append((path, tag, "missing ids", info["missing"]))
                    print("   !! missing ids:", info["missing"])
                for k, v in info["vals"].items():
                    print(f"      {k:14s} {v}")
                if info["overflowX"]:
                    problems.append((path, tag, "overflowX", info["scrollW"]))
                if any(info["pinOverflow"]):
                    problems.append((path, tag, "pin label clipped", info["pinOverflow"]))
                for t, m in msgs:
                    problems.append((path, tag, t, m[:160]))
                    print("   !!", t, m[:160])
                await pg.close()
        await b.close()
    print("\nPROBLEMS:", len(problems))
    for p_ in problems:
        print("  ", p_)


asyncio.run(main())
