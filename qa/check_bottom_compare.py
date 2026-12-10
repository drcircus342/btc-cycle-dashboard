"""과거 저점 비교 차트 QA — 360~410일 띠 + 위기 사건 ①~④ 마커 (한·영).

로컬 정적 서버(또는 BASE_URL) + Chromium. 확인 항목:
  · 콘솔/페이지 오류 0건, 가로 넘침 0px
  · 360~410일 띠(rect)·좌우 경계 점선·배지 텍스트가 있는지
  · 배지 텍스트와 사건 핀·번호가 SVG 폭 안에 들어오는지(잘림 0)
  · 배지 텍스트·현재가 라벨·핀끼리 겹치지 않는지
  · 위기 사건 점선 4개 + 번호 핀 4개 + 칩 4개, ④ 핀이 띠(360~410일) 오른쪽인지
  · 칩 문구에 발생 시점(고점 후 +Nd)과 사이클 저점일이 구분돼 있는지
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
  const svgR = svg.getBoundingClientRect();
  const rel = r => ({ x: r.x - svgR.x, y: r.y - svgR.y, w: r.width, h: r.height });
  const rects = [...svg.querySelectorAll('rect')].map(r => ({
    x: +r.getAttribute('x'), y: +r.getAttribute('y'),
    w: +r.getAttribute('width'), h: +r.getAttribute('height'),
    fill: r.getAttribute('fill'), op: r.getAttribute('opacity')
  }));
  const texts = [...svg.querySelectorAll('text')].map(t => {
    const b = rel(t.getBoundingClientRect());
    return { s: t.textContent, x: b.x, y: b.y, w: b.w, h: b.h, fs: t.getAttribute('font-size') };
  });
  const dashed = [...svg.querySelectorAll('line')].filter(l => l.getAttribute('stroke-dasharray')).length;
  const pins = [...svg.querySelectorAll('circle')].filter(c => +c.getAttribute('r') >= 6.9);
  const chips = [...document.querySelectorAll('#bcEvents .bc-ev')].map(c => c.textContent.trim());
  const legend = document.getElementById('bcLegend') ? document.getElementById('bcLegend').textContent.trim() : null;
  const band = texts.find(t => /360/.test(t.s) && /410/.test(t.s));
  const bandRect = rects.find(r => r.fill === '#22c55e');
  const now = texts.find(t => /^(지금|Now)\\s/.test(t.s));
  const nums = [...svg.querySelectorAll('text')].filter(t => ['1','2','3','4'].includes(t.textContent.trim()))
    .map(t => ({ n: t.textContent.trim(), x: t.getBoundingClientRect().x - svgR.x, y: t.getBoundingClientRect().y - svgR.y, b: rel(t.getBoundingClientRect()) }));
  return {
    svg: true, vb: svg.getAttribute('viewBox'), svgW: svgR.width, svgH: svgR.height,
    texts, dashed, pins: pins.length, chips, legend,
    bandText: band ? band.s : null,
    bandBox: band ? { x: band.x, y: band.y, w: band.w, h: band.h } : null,
    bandRect: bandRect ? { x: bandRect.x, w: bandRect.w } : null,
    nowBox: now ? { s: now.s, x: now.x, y: now.y, w: now.w, h: now.h } : null,
    pinBoxes: pins.map(p => rel(p.getBoundingClientRect())),
    pinNums: nums,
    stats: document.querySelectorAll('#bcStats .bc-stat').length,
    note: (document.getElementById('bcNote') || {}).textContent || ''
  };
}
"""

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
    stamp = str(int(time.time()))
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

                # 캐시로 한/영 스크립트가 섞이지 않게 모든 js 요청에 버전 쿼리를 붙인다
                async def bust(route):
                    url = route.request.url
                    sep = "&" if "?" in url else "?"
                    await route.continue_(url=url + sep + "v=" + stamp,
                                          headers={**route.request.headers, "cache-control": "no-store"})
                await page.route("**/*.js", bust)

                await page.goto(BASE + path + "?t=" + stamp,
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
                    if data["dashed"] < 6:
                        fail(where, f"dashed lines only {data['dashed']} (2 band edges + 4 events expected)")
                    if data["pins"] != 4:
                        fail(where, f"event pins {data['pins']} (expected 4)")
                    if len(data["chips"]) != 4:
                        fail(where, f"event chips {len(data['chips'])} (expected 4)")
                    if len(data["pinNums"]) != 4:
                        fail(where, f"pin numbers {len(data['pinNums'])} (expected 4)")
                    if data["stats"] != 4:
                        fail(where, f"stat cards {data['stats']} (expected 4)")
                    if not data["bandText"]:
                        fail(where, "band badge text missing")

                    # 칩 문구: 발생 시점(고점 후 +Nd)과 사이클 저점일이 구분돼 있는지
                    dayMark = "(고점 후 +" if lang == "ko" else "(+"
                    lowMark = "저점" if lang == "ko" else "Bottom"
                    ongoingMark = "진행 중" if lang == "ko" else "Ongoing"
                    for i, chip in enumerate(data["chips"]):
                        if dayMark not in chip:
                            fail(where, f"chip {i + 1} missing event day marker: {chip!r}")
                        if i < 3 and lowMark not in chip:
                            fail(where, f"chip {i + 1} missing bottom day: {chip!r}")
                    if len(data["chips"]) == 4 and ongoingMark not in data["chips"][3]:
                        fail(where, f"chip 4 not marked ongoing: {data['chips'][3]!r}")
                    if lang == "ko" and "마운트곡스" not in " ".join(data["chips"]):
                        fail(where, "Korean chips missing (script cache mix-up?)")
                    if lang == "en" and "Gox" not in " ".join(data["chips"]):
                        fail(where, "English chips missing (script cache mix-up?)")

                    # 글자가 SVG 밖으로 나가거나 잘리지 않는지
                    for t in data["texts"]:
                        if t["x"] < -1 or t["x"] + t["w"] > data["svgW"] + 1:
                            fail(where, f"text clipped: {t['s']!r} x={t['x']:.0f} w={t['w']:.0f} svg={data['svgW']:.0f}")

                    pbs = data["pinBoxes"]
                    if data["bandBox"]:
                        for i, pb in enumerate(pbs):
                            if overlap(data["bandBox"], pb):
                                fail(where, f"band badge overlaps event pin {i + 1}")
                    for i in range(len(pbs)):
                        for j in range(i + 1, len(pbs)):
                            if overlap(pbs[i], pbs[j]):
                                fail(where, f"event pins {i + 1}/{j + 1} overlap")
                    nb = data.get("nowBox")
                    if nb:
                        for i, pb in enumerate(pbs):
                            if overlap(nb, pb):
                                fail(where, f"now label overlaps event pin {i + 1}")
                        if data["bandBox"] and overlap(nb, data["bandBox"]):
                            fail(where, "now label overlaps band badge")
                    # 번호 글자끼리 겹침
                    nms = data["pinNums"]
                    for i in range(len(nms)):
                        for j in range(i + 1, len(nms)):
                            if overlap(nms[i]["b"], nms[j]["b"]):
                                fail(where, f"pin numbers {nms[i]['n']}/{nms[j]['n']} overlap")
                    # ④(+423일)는 360~410일 띠 오른쪽에 찍혀야 한다
                    if data.get("bandRect") and len(nms) == 4:
                        bandR = data["bandRect"]["x"] + data["bandRect"]["w"]
                        if nms[3]["x"] <= bandR:
                            fail(where, f"pin 4 at {nms[3]['x']:.0f} not right of the band ({bandR:.0f})")

                    print(f"\n=== {where} ===")
                    print("viewBox:", data["vb"], "| rendered:", round(data["svgW"]), "x", round(data["svgH"]))
                    print("band   :", data["bandText"], {k: round(v) for k, v in data["bandBox"].items()})
                    print("pins   :", data["pins"], [(n["n"], round(n["x"]), round(n["y"])) for n in nms],
                          "| dashed lines:", data["dashed"])
                    print("chips  :", data["chips"])
                    print("legend :", data["legend"])
                    print("note   :", data["note"][:160])
                    print("Err/overflow:", errs or "none", overflow)
                card = page.locator("#bottom-breakdown")
                shot = os.path.join(OUT, f"bottom-compare-{lang}-{w}.png")
                await card.screenshot(path=shot)
                rows.append({"lang": lang, "w": w, "path": path, "shot": shot,
                             "errs": errs, "overflow": overflow,
                             "data": {k: v for k, v in data.items() if k != "texts"}})
                await ctx.close()
        await browser.close()

    with open(os.path.join(OUT, "bottom-compare.json"), "w", encoding="utf-8") as fh:
        json.dump(rows, fh, ensure_ascii=False, indent=1, default=str)
    print("\nPROBLEMS:", problems or "none")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(asyncio.run(run()))
