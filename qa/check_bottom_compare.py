"""과거 저점 비교 차트 QA — 360~410일 띠 강조 + 위기 사건 마커 (한·영).

로컬 정적 서버(또는 BASE_URL) + Chromium. 확인 항목:
  · 콘솔/페이지 오류 0건, 가로 넘침 0px
  · 360~410일 띠(rect)·좌우 경계 점선·배지 텍스트가 있는지
  · 배지 텍스트와 사건 핀·번호가 SVG 폭 안에 들어오는지(잘림 0)
  · 배지 텍스트와 사건 핀 좌표가 서로 겹치지 않는지
  · 위기 사건 점선 3개 + 번호 핀 3개 + 칩 3개
  · 1440px·390px 스크린샷 qa/bottom-compare/ 에 저장

    LD_LIBRARY_PATH=/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu \
      python3 qa/check_bottom_compare.py
"""
import asyncio
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve, PORT  # noqa: E402

from playwright.async_api import async_playwright  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "qa", "bottom-compare")
BASE = os.environ.get("BASE_URL", "http://127.0.0.1:%d" % PORT)

NOISE = ("Failed to load resource", "CORS", "net::ERR", "Access to fetch",
         "api.coingecko.com", "api.alternative.me", "mempool.space", "coinpaprika")

PROBE = """() => {
  const box = document.getElementById('bottomChart');
  const svg = box ? box.querySelector('svg') : null;
  if (!svg) return { svg: false };
  const rects = [...svg.querySelectorAll('rect')].map(r => ({
    x: +r.getAttribute('x'), y: +r.getAttribute('y'),
    w: +r.getAttribute('width'), h: +r.getAttribute('height'),
    fill: r.getAttribute('fill'), op: r.getAttribute('opacity')
  }));
  const svgR = svg.getBoundingClientRect();
  const texts = [...svg.querySelectorAll('text')].map(t => {
    const r = t.getBoundingClientRect();
    return { s: t.textContent, x: r.x - svgR.x, y: r.y - svgR.y, w: r.width, h: r.height, fs: t.getAttribute('font-size') };
  });
  const dashed = [...svg.querySelectorAll('line')].filter(l => l.getAttribute('stroke-dasharray')).length;
  const pins = [...svg.querySelectorAll('circle')].filter(c => +c.getAttribute('r') >= 6.9);
  const chips = [...document.querySelectorAll('#bcEvents .bc-ev')].map(c => c.textContent.trim());
  const legend = document.getElementById('bcLegend') ? document.getElementById('bcLegend').textContent.trim() : null;
  const band = texts.find(t => /360/.test(t.s) && /410/.test(t.s));
  return {
    svg: true, vb: svg.getAttribute('viewBox'), svgW: svgR.width, svgH: svgR.height,
    rects, texts, dashed, pins: pins.length, chips, legend,
    bandText: band ? band.s : null,
    bandBox: band ? { x: band.x, y: band.y, w: band.w, h: band.h } : null,
    nowBox: (() => { const n = texts.find(t => /^(지금|Now)\s/.test(t.s)); return n ? { x: n.x, y: n.y, w: n.w, h: n.h, s: n.s } : null; })(),
    pinBoxes: pins.map(p => { const r = p.getBoundingClientRect(); return { x: r.x - svgR.x, y: r.y - svgR.y, w: r.width, h: r.height }; }),
    pinNums: [...svg.querySelectorAll('text')].filter(t => ['1','2','3'].includes(t.textContent.trim()))
      .map(t => ({ n: t.textContent.trim(), x: t.getBoundingClientRect().x })),
    stats: document.querySelectorAll('#bcStats .bc-stat').length,
    note: (document.getElementById('bcNote') || {}).textContent || ''
  };
}"""

problems = []


def fail(where, what):
    problems.append(f"{where}: {what}")


def overlap(a, b, padx=2, pady=2):
    return not (a["x"] + a["w"] + padx <= b["x"] or b["x"] + b["w"] + padx <= a["x"] or
                a["y"] + a["h"] + pady <= b["y"] or b["y"] + b["h"] + pady <= a["y"])


async def run():
    if not os.environ.get("BASE_URL"):
        serve()
    os.makedirs(OUT, exist_ok=True)
    rows = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=["--no-sandbox"])
        for path, lang in (("/", "ko"), ("/en/", "en")):
            for w, h in ((1440, 1000), (390, 844)):
                ctx = await browser.new_context(viewport={"width": w, "height": h},
                                                device_scale_factor=2 if w < 500 else 1)
                page = await ctx.new_page()
                errs = []

                def on_console(m):
                    if m.type == "error" and not any(n in (m.text or "") for n in NOISE):
                        errs.append("console: " + m.text)
                page.on("console", on_console)
                page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
                await page.route("**/*.js", lambda route: route.continue_(
                    headers={**route.request.headers, "cache-control": "no-store"}))
                await page.goto(BASE + path + "?t=" + str(int(time.time())),
                                wait_until="domcontentloaded", timeout=60000)
                try:
                    await page.wait_for_selector("#bottomChart svg", timeout=30000)
                except Exception:
                    fail(f"{lang}@{w}", "bottom chart svg never rendered")
                await page.wait_for_timeout(1500)
                data = await page.evaluate(PROBE)
                overflow = await page.evaluate("() => Math.max(0, document.documentElement.scrollWidth - window.innerWidth)")
                where = f"{lang}@{w}"
                if overflow > 0:
                    fail(where, f"horizontal overflow {overflow}px")
                if errs:
                    fail(where, "; ".join(errs[:3]))
                if not data.get("svg"):
                    fail(where, "no svg")
                else:
                    if data["dashed"] < 5:
                        fail(where, f"dashed lines only {data['dashed']} (2 band edges + 3 events expected)")
                    if data["pins"] != 3:
                        fail(where, f"event pins {data['pins']} (expected 3)")
                    if len(data["chips"]) != 3:
                        fail(where, f"event chips {len(data['chips'])} (expected 3)")
                    if data["stats"] != 4:
                        fail(where, f"stat cards {data['stats']} (expected 4)")
                    if not data["bandText"]:
                        fail(where, "band badge text missing")
                    # 글자가 SVG 밖으로 나가거나 잘리지 않는지
                    for t in data["texts"]:
                        if t["x"] < -1 or t["x"] + t["w"] > data["svgW"] + 1:
                            fail(where, f"text clipped: {t['s']!r} x={t['x']:.0f} w={t['w']:.0f} svg={data['svgW']:.0f}")
                    # 배지 ↔ 사건 핀 겹침
                    if data["bandBox"]:
                        for i, pb in enumerate(data["pinBoxes"]):
                            if overlap(data["bandBox"], pb):
                                fail(where, f"band badge overlaps event pin {i + 1}")
                    # 핀끼리 겹침
                    pbs = data["pinBoxes"]
                    for i in range(len(pbs)):
                        for j in range(i + 1, len(pbs)):
                            if overlap(pbs[i], pbs[j]):
                                fail(where, f"event pins {i + 1}/{j + 1} overlap")
                    # 현재가 라벨 ↔ 핀·배지 겹침
                    nb = data.get("nowBox")
                    if nb:
                        for i, pb in enumerate(pbs):
                            if overlap(nb, pb):
                                fail(where, f"now label overlaps event pin {i + 1}")
                        if data["bandBox"] and overlap(nb, data["bandBox"]):
                            fail(where, "now label overlaps band badge")
                        print("now    :", nb["s"], {k: round(v) for k, v in nb.items() if k != "s"})
                    print(f"\n=== {where} ===")
                    print("viewBox:", data["vb"], "| rendered:", round(data["svgW"]), "x", round(data["svgH"]))
                    print("band   :", data["bandText"], data["bandBox"])
                    print("pins   :", data["pins"], [round(b["x"]) for b in pbs], "| dashed lines:", data["dashed"])
                    print("chips  :", data["chips"])
                    print("legend :", data["legend"])
                    print("note   :", data["note"][:120])
                    print("Err/overflow:", errs or "none", overflow)
                card = page.locator("#bottom-breakdown")
                shot = os.path.join(OUT, f"bottom-compare-{lang}-{w}.png")
                await card.screenshot(path=shot)
                rows.append({"lang": lang, "w": w, "path": path, "shot": shot,
                             "errs": errs, "overflow": overflow,
                             "data": {k: v for k, v in data.items() if k not in ("texts", "rects")}})
                await ctx.close()
        await browser.close()

    with open(os.path.join(OUT, "bottom-compare.json"), "w", encoding="utf-8") as fh:
        json.dump(rows, fh, ensure_ascii=False, indent=1, default=str)
    print("\nPROBLEMS:", problems or "none")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(asyncio.run(run()))
