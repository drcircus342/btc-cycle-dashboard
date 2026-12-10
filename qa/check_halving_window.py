#!/usr/bin/env python3
"""02-2 · Halving Window (반감기 ±500일) 점검.

1) assets/data/btc-history.json 만 보고 −500일 / 반감기 / +500일 가격과
   ① 500일 전 → 반감기, ② 500일 전 → 500일 후, ③ 반감기 → 500일 후 배수를 파이썬으로 다시 계산해
   페이지의 카드·차트 라벨과 비교한다.
2) 1440px·390px 한/영에서 콘솔 오류 0, 가로 넘침 0px,
   SVG 라벨(text)끼리 겹침 0건, 카드 라벨 잘림 0건을 확인한다.

  LD_LIBRARY_PATH=/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu \
    python3 qa/check_halving_window.py
"""
import asyncio
import datetime as dt
import json
import os
import re
import sys

from playwright.async_api import async_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve, PORT  # noqa: E402

BASE = f"http://127.0.0.1:{PORT}"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "assets", "data", "btc-history.json")
SHOTS = os.path.join(ROOT, "qa", "halving-window")
PAGES = [("/halving.html", "ko"), ("/en/halving.html", "en")]
WIDTHS = [1440, 390]
NOISE = ("Failed to load resource", "CORS policy", "net::ERR_", "api.coingecko.com",
         "api.alternative.me", "mempool.space", "coinpaprika")
CYCLES = [("2", "2016-07-09"), ("3", "2020-05-11"), ("4", "2024-04-20")]
WIN = 500

problems = []


def fail(where, what):
    problems.append(f"{where}: {what}")


def day(s):
    return dt.date.fromisoformat(s)


def expected():
    """데이터에서 직접 계산한 기준값."""
    weeks = json.load(open(DATA, encoding="utf-8"))["weeks"]
    out = {}
    for n, hd in CYCLES:
        h = day(hd)
        t0 = h - dt.timedelta(days=WIN)
        t2 = h + dt.timedelta(days=WIN)
        start = min(weeks, key=lambda w: abs((day(w["w"]) - t0).days))
        end = min(weeks, key=lambda w: abs((day(w["w"]) - t2).days))
        mid = [w for w in weeks if day(w["w"]) <= h][-1]
        assert abs((day(start["w"]) - t0).days) <= 4, (n, start)
        assert abs((day(end["w"]) - t2).days) <= 4, (n, end)
        base = start["c"]
        out[n] = {
            "start": start["c"], "startDate": start["w"],
            "mid": mid["c"], "midDate": mid["w"],
            "end": end["c"], "endDate": end["w"],
            "m1": mid["c"] / base, "m2": end["c"] / base, "m3": end["c"] / mid["c"],
        }
    return out


def mult(v):
    s = f"{v:.0f}" if v >= 100 else f"{v:.2f}".rstrip("0").rstrip(".")
    return "×" + s


def usd(v):
    a = abs(v)
    if a >= 1000:
        return "$" + f"{round(v):,}"
    if a >= 10:
        return "$" + f"{round(v, 1):.1f}"
    return "$" + f"{v:.2f}"


async def audit(browser, path, tag, width, exp):
    ctx = await browser.new_context(viewport={"width": width, "height": 1000})
    page = await ctx.new_page()
    errs = []

    def on_console(m):
        if m.type != "error":
            return
        text = m.text or ""
        if any(n in text for n in NOISE):
            return
        errs.append(text)

    page.on("console", on_console)
    page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    await page.goto(BASE + path, wait_until="domcontentloaded")
    await page.wait_for_timeout(3500)

    where = f"{tag}-{width}"
    if errs:
        fail(where, "콘솔 오류 " + str(errs[:3]))

    info = await page.evaluate("""() => {
      const de = document.documentElement;
      const host = document.querySelector('#hvWinChart');
      const svg = host ? host.querySelector('svg') : null;
      const texts = svg ? [...svg.querySelectorAll('text')].map(t => {
        const r = t.getBoundingClientRect();
        return {s: t.textContent, x: r.left, y: r.top, w: r.width, h: r.height};
      }) : [];
      const vb = svg ? svg.viewBox.baseVal : null;
      const cut = [];
      if (svg) {
        const box = svg.getBoundingClientRect();
        const k = box.width / (vb ? vb.width : box.width);
        texts.forEach(t => {
          const r = svg.createSVGRect ? null : null;
        });
        // SVG 좌표계 기준으로 라벨이 그림 영역을 벗어나는지
        [...svg.querySelectorAll('text')].forEach(t => {
          const bb = t.getBBox();
          if (bb.x < 0 || bb.x + bb.width > vb.width + 0.5) cut.push(t.textContent);
        });
      }
      const cards = [...document.querySelectorAll('#hwSums .hw-sum-row')].map(row => ({
        k: row.querySelector('.k').textContent,
        kTrunc: row.querySelector('.k').scrollWidth - row.querySelector('.k').clientWidth,
        v: row.querySelector('.v').textContent,
        p: row.querySelector('.p').textContent
      }));
      const heads = [...document.querySelectorAll('#hwSums .hw-sum-h')].map(h => h.textContent.trim());
      const legend = document.querySelector('#hwLegend') ? document.querySelector('#hwLegend').textContent : '';
      const note = document.querySelector('#hwNote') ? document.querySelector('#hwNote').textContent : '';
      return {overflow: de.scrollWidth - window.innerWidth,
              texts, cut, cards, heads, legend, note,
              svgW: vb ? vb.width : null, svgH: vb ? vb.height : null};
    }""")

    if info["overflow"] != 0:
        fail(where, f"가로 넘침 {info['overflow']}px")

    # 라벨 겹침(같은 줄에 놓인 텍스트끼리)
    ts = info["texts"]
    for i in range(len(ts)):
        for j in range(i + 1, len(ts)):
            a, b = ts[i], ts[j]
            ox = min(a["x"] + a["w"], b["x"] + b["w"]) - max(a["x"], b["x"])
            oy = min(a["y"] + a["h"], b["y"] + b["h"]) - max(a["y"], b["y"])
            if ox > 0.6 and oy > 0.6:
                fail(where, f"SVG 라벨 겹침: {a['s']!r} ↔ {b['s']!r} ({ox:.1f}×{oy:.1f}px)")

    if info["cut"]:
        fail(where, "차트 밖으로 잘린 라벨: " + ", ".join(info["cut"]))

    # 카드 값 검증
    for c in info["cards"]:
        if c["kTrunc"] > 0:
            fail(where, f"카드 라벨 잘림: {c['k']!r} (+{c['kTrunc']}px)")

    txt = " | ".join(c["k"] + " " + c["v"] + " " + c["p"] for c in info["cards"])
    for n, _ in CYCLES:
        e = exp[n]
        for label, v in [("①", e["m1"]), ("③", e["m3"]), ("②", e["m2"]),
                         ("start", e["start"]), ("mid", e["mid"]), ("end", e["end"])]:
            want = usd(v) if label in ("start", "mid", "end") else mult(v)
            if want not in txt:
                fail(where, f"{n}차 {label} 값 {want} 가 카드에 없음")
    # 카드 개수·헤더
    if len(info["cards"]) != 9:
        fail(where, f"카드 행 {len(info['cards'])}개 (기대 9)")
    for n, d in CYCLES:
        if d.replace("-", ".") not in " ".join(info["heads"]):
            fail(where, f"{n}차 카드 헤더에 날짜 {d} 없음")

    # 차트 라벨(전체 배수) 검증
    labels = [t["s"] for t in info["texts"]]
    for n, _ in CYCLES:
        if mult(exp[n]["m2"]) not in labels:
            fail(where, f"{n}차 전체 배수 라벨 {mult(exp[n]['m2'])} 없음")
        if mult(exp[n]["m1"]) not in labels:
            fail(where, f"{n}차 반감기 배수 라벨 {mult(exp[n]['m1'])} 없음")

    os.makedirs(SHOTS, exist_ok=True)
    el = await page.query_selector("#window")
    await el.scroll_into_view_if_needed()
    await page.wait_for_timeout(500)
    await el.screenshot(path=os.path.join(SHOTS, f"{tag}-{width}.png"))
    print(f"{where}: OK (라벨 {len(ts)}개, 카드 {len(info['cards'])}행)")
    await ctx.close()


async def main():
    exp = expected()
    print("계산값:")
    for n, _ in CYCLES:
        e = exp[n]
        print(f"  {n}차  −500 {usd(e['start'])} ({e['startDate']}) → 반감기 {usd(e['mid'])} ({e['midDate']}) "
              f"→ +500 {usd(e['end'])} ({e['endDate']})  "
              f"① {mult(e['m1'])}  ③ {mult(e['m3'])}  ② {mult(e['m2'])}")

    serve()
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=["--no-sandbox"])
        for path, tag in PAGES:
            for w in WIDTHS:
                await audit(browser, path, tag, w, exp)
        await browser.close()

    print()
    if problems:
        print(f"문제 {len(problems)}건")
        for x in problems:
            print("  -", x)
        sys.exit(1)
    print("모든 점검 통과")


asyncio.run(main())
