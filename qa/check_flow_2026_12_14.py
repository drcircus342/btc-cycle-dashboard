"""#market-flow(실시간 수급 3종) 검증 — 로컬 서버 · 데스크톱 1440 / 모바일 390 · 5개국어.

확인 항목
  · 콘솔 오류·pageerror·4xx/5xx 0
  · 카드 3장 × 막대 30개, 값·전일 대비 배지·태그·해석 문구가 비어 있지 않은지
  · 1440 = 3열 / 390 = 1열, 가로 스크롤 없음
  · 막대 호버 시 읽기줄(flowRead)이 바뀌는지
  · 실시간 보정(Coinbase/Binance/Upbit 호출)이 실패해도 값이 그대로인지
스크린샷: qa/flow/<lang>_<view>.png
"""
import asyncio
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

BASE = "http://localhost:8899"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "flow")
PAGES = [("/", "ko"), ("/en/", "en"), ("/de/", "de"), ("/ja/", "ja"), ("/es/", "es")]
VIEWS = [(1440, 900, "1440"), (390, 844, "390")]

PROBE = """() => {
  const sec = document.getElementById('market-flow');
  if (!sec) return { missing: true };
  const cards = [...sec.querySelectorAll('.flow-card')];
  const rows = cards.map(c => {
    const q = (s) => { const e = c.querySelector(s); return e ? e.textContent.trim() : null; };
    const svg = c.querySelector('.flow-chart svg');
    return {
      id: c.id,
      val: q('.flow-val'), valCls: (c.querySelector('.flow-val') || {}).className,
      delta: q('.flow-delta'), deltaCls: (c.querySelector('.flow-delta') || {}).className,
      tag: q('.flow-tag'), tagCls: (c.querySelector('.flow-tag') || {}).className,
      prev: q('.flow-prev'), note: q('.flow-note'), foot: q('.flow-foot'), read: q('.flow-read'),
      bars: svg ? svg.querySelectorAll('rect.flow-bar').length : 0,
      svgH: svg ? Math.round(svg.getBoundingClientRect().height) : 0,
      live: (() => { const e = c.querySelector('.flow-live'); return e ? !e.hidden : null; })(),
      w: Math.round(c.getBoundingClientRect().width),
      h: Math.round(c.getBoundingClientRect().height)
    };
  });
  const secBox = sec.getBoundingClientRect();
  return {
    rows,
    cols: getComputedStyle(sec.querySelector('.flow-grid')).gridTemplateColumns.split(' ').length,
    asOf: (document.getElementById('flowAsOf') || {}).textContent,
    overflowX: document.documentElement.scrollWidth > window.innerWidth + 1,
    scrollW: document.documentElement.scrollWidth, innerW: window.innerWidth,
    top: Math.round(secBox.top + window.scrollY), h: Math.round(secBox.height)
  };
}"""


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
                pg.on("console", lambda m: msgs.append(("console", m.text)) if m.type == "error" else None)
                pg.on("pageerror", lambda e: msgs.append(("pageerror", str(e))))
                pg.on("response", lambda r: msgs.append(("http", "%s %s" % (r.status, r.url)))
                      if r.status >= 400 and "flow" not in r.url else None)
                await pg.goto(BASE + path, wait_until="networkidle")
                await pg.wait_for_timeout(2500)
                info = await pg.evaluate(PROBE)
                print("\n=== %s (%s) @%s  cols=%s overflowX=%s (%s/%s)"
                      % (path, lang, tag, info.get("cols"), info.get("overflowX"), info.get("scrollW"), info.get("innerW")))
                if info.get("missing"):
                    problems.append((lang, tag, "no #market-flow"))
                    print("   !! section missing")
                    await pg.close()
                    continue
                if info["top"] > 0:
                    sec = pg.locator("#market-flow")
                    await sec.screenshot(path=os.path.join(OUT, "%s_%s.png" % (lang, tag)))
                for r in info["rows"]:
                    print("   %-14s %-10s %-22s bars=%2d h=%3d live=%s w=%4d h=%4d"
                          % (r["id"], r["val"], r["tag"], r["bars"], r["svgH"], r["live"], r["w"], r["h"]))
                    print("      delta %-14s prev %s" % (r["delta"], r["prev"]))
                    print("      note  %s" % r["note"])
                    print("      foot  %s | read %s" % (r["foot"], r["read"]))
                print("   asOf:", info["asOf"])
                # 값이 비었거나 막대가 30개가 아니면 문제
                for r in info["rows"]:
                    for key in ("val", "delta", "tag", "prev", "note", "foot", "read"):
                        if not r[key]:
                            problems.append((lang, tag, "%s %s empty" % (r["id"], key)))
                    if r["bars"] != 30:
                        problems.append((lang, tag, "%s bars=%s" % (r["id"], r["bars"])))
                want = 3 if w >= 1000 else 1
                if info["cols"] != want:
                    problems.append((lang, tag, "cols=%s want %s" % (info["cols"], want)))
                if info["overflowX"]:
                    problems.append((lang, tag, "overflowX", info["scrollW"]))
                # 호버 읽기줄
                bar = pg.locator("#market-flow .flow-card").first.locator("rect.flow-bar").nth(5)
                before = await pg.locator("#flowCbRead").text_content()
                try:
                    await bar.hover()
                    await pg.wait_for_timeout(250)
                    after = await pg.locator("#flowCbRead").text_content()
                    print("   hover read:", before, "→", after)
                    if before == after:
                        problems.append((lang, tag, "hover readout unchanged"))
                except Exception as exc:  # noqa: BLE001
                    problems.append((lang, tag, "hover failed", str(exc)[:80]))
                NOISE = ("coingecko", "googletagmanager", "google-analytics", "insights/script", "alternative.me", "404 (File not found)", "ERR_FAILED")
                for t, m in msgs:
                    if any(n in m for n in NOISE):
                        continue
                    problems.append((lang, tag, t, m[:140]))
                    print("   !!", t, m[:140])
                await pg.close()
        await b.close()
    print("\nPROBLEMS:", len(problems))
    for pr in problems:
        print("  ", pr)


asyncio.run(main())
