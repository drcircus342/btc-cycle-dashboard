"""QA for the 금 × 비트코인 gold/BTC peak section (#gold-btc) on peak.html and en/peak.html.

  LD_LIBRARY_PATH=/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu \
    python3 qa/check_gold_btc_2026_12_10.py

Groups
  pages   1440/390 레이아웃·콘솔 오류·가로 넘침, 지금 상황 요약·사이클 차트·탭·목록·②③ 계산기
  labels  사이클 4개 ×(1440·390)의 SVG 라벨 겹침·잘림 점검
  tabs    탭을 눌렀을 때 차트·요약 줄·aria-label이 그 사이클로 바뀌는지
  live    CoinGecko 응답을 흉내 내 실시간 금값 경로(배지·재계산) 확인
  calc    금값 콤마 입력, 목표 비율, 점유율 프리셋
  progress 금값 입력이 맨 위 '지금 상황'과 차트에 반영되는지
  shots   섹션 스크린샷(qa/gold-btc/)
"""
import asyncio
import os
import sys
import time
from datetime import date

from playwright.async_api import async_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve, PORT  # noqa: E402

BASE = f"http://127.0.0.1:{PORT}"
HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(HERE, "gold-btc")
NOISE = ("Failed to load resource", "CORS policy", "net::ERR_", "Access to fetch at",
         "api.coingecko.com", "api.alternative.me", "mempool.space", "coinpaprika")

PAGES = [("/peak.html", "ko"), ("/en/peak.html", "en")]
GOLD_RECORD = date(2026, 1, 29)      # 금 사상 최고(종가) — 진행 기준일
LAG_MEDIAN = 495                     # 네 사이클 시차(820·529·461·3일)의 중간값
ELAPSED = (date.today() - GOLD_RECORD).days
CYCLES = [("c2011", "820"), ("c2016", "529"), ("c2020", "461"), ("c2024", "3")]
problems = []


def fail(where, what):
    problems.append(f"{where}: {what}")


def expect(cond, where, what):
    if not cond:
        fail(where, what)


def page_errors(page):
    errs = []

    def on_console(m):
        if m.type != "error":
            return
        text = m.text or ""
        if any(n in text for n in NOISE):
            return
        errs.append("console: " + text)

    page.on("console", on_console)
    page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    return errs


async def open_page(browser, path, width):
    ctx = await browser.new_context(viewport={"width": width, "height": 1000})
    page = await ctx.new_page()
    errs = page_errors(page)
    await page.route("**/*.js", lambda route: route.continue_(headers={**route.request.headers, "cache-control": "no-store"}))
    await page.goto(BASE + path + "?t=" + str(int(time.time())), wait_until="domcontentloaded")
    await page.wait_for_timeout(2800)
    return ctx, page, errs


AUDIT_JS = """() => {
  const de = document.documentElement;
  const bad = [...document.querySelectorAll('body *')].filter(el => {
    if (el.classList.contains('skip-link') || el.classList.contains('visually-hidden')) return false;
    const r = el.getBoundingClientRect();
    return r.width > 0 && (r.right > window.innerWidth + 2 || r.left < -2) &&
      !el.closest('.table-wrap, .bt-cmp-scroll, .st-cmp-scroll, .fib-ladder, .sns-share, .alt-cards, #gbChart');
  }).slice(0, 4).map(el => (el.tagName + '.' + (el.className || '')).slice(0, 70));
  const gb = document.getElementById('gold-btc');
  const svg = document.querySelector('#gbCycleChart svg');
  const paths = svg ? [...svg.querySelectorAll('path')] : [];
  const txt = id => (document.getElementById(id) || {}).textContent || '';
  return {
    overflow: de.scrollWidth - window.innerWidth,
    bad: bad,
    section: !!gb,
    hero: txt('gbNowHead'),
    goldNow: txt('gbProgGold'),
    goldNowSub: txt('gbProgGoldSub'),
    btcNow: txt('gbProgBtc'),
    btcNowSub: txt('gbProgBtcSub'),
    barWidth: (document.getElementById('gbProgBar') || {}).style ? document.getElementById('gbProgBar').style.width : '',
    medianMark: txt('gbProgMedianMark'),
    cycles: document.querySelectorAll('#gbCycleTabs input[name="gbCycle"]').length,
    checked: (document.querySelector('#gbCycleTabs input:checked') || {}).value || '',
    tabs: [...document.querySelectorAll('#gbCycleTabs label span')].map(s => s.textContent.trim()),
    chartSvg: !!svg,
    goldPath: paths.filter(p => (p.getAttribute('stroke') || '').toLowerCase() === '#f5c451').length,
    btcPath: paths.filter(p => (p.getAttribute('stroke') || '').toLowerCase() === '#38bdf8').length,
    goldPts: paths.length ? (paths[paths.length - 1].getAttribute('d') || '').length : 0,
    circles: svg ? svg.querySelectorAll('circle').length : 0,
    band: svg ? [...svg.querySelectorAll('rect')].filter(r => (r.getAttribute('fill') || '').indexOf('245,196,81') >= 0).length : 0,
    chartAria: svg ? svg.getAttribute('aria-label') : '',
    line: txt('gbCycleLine'),
    lagRows: [...document.querySelectorAll('#gbLagList li')].map(li => li.innerText.split(String.fromCharCode(10)).join(' ').trim()),
    bars: document.querySelectorAll('#gbChart svg rect').length,
    ratioNow: txt('gbRatioNow'),
    target: txt('gbTargetPrice'),
    share: txt('gbShareNow'),
    sharePrice: txt('gbSharePrice'),
    rows: document.querySelectorAll('#gbShareTable tbody tr').length,
    jsonld: document.querySelector('script[type="application/ld+json"]').textContent
  };
}"""


async def audit(browser, path, width):
    ctx, page, errs = await open_page(browser, path, width)
    res = await page.evaluate(AUDIT_JS)
    where = f"{path}@{width}"
    if res["overflow"] > 0:
        fail(where, f"horizontal overflow {res['overflow']}px {res['bad']}")
    if res["bad"]:
        fail(where, f"elements past the viewport {res['bad']}")
    expect(res["section"], where, "#gold-btc section missing")
    if errs:
        fail(where, "; ".join(errs[:3]))

    # 맨 위 '지금 상황'
    expect(str(ELAPSED) in res["hero"], where, f"elapsed days missing in the hero ({res['hero'][:80]!r})")
    expect(str(LAG_MEDIAN) in res["hero"], where, "median days missing in the hero")
    expect(f"{round(ELAPSED / LAG_MEDIAN * 100)}%" in res["hero"], where, "progress percentage missing in the hero")
    expect(res["goldNow"].startswith("$"), where, f"gold now empty ({res['goldNow']!r})")
    expect(res["btcNow"].startswith("$"), where, f"bitcoin now empty ({res['btcNow']!r})")
    expect("-" in res["goldNowSub"] and "-" in res["btcNowSub"], where,
           f"drawdown lines look wrong ({res['goldNowSub']!r} / {res['btcNowSub']!r})")
    expect(res["barWidth"] and res["barWidth"] != "0%", where, f"progress bar not filled ({res['barWidth']!r})")
    expect(str(LAG_MEDIAN) in res["medianMark"], where, f"median marker {res['medianMark']!r}")

    # 사이클 탭 · 차트
    expect(res["cycles"] == 4, where, f"cycle tabs = {res['cycles']}, expected 4")
    expect(res["checked"] == "c2024", where, f"default tab is {res['checked']!r}, expected c2024")
    expect(len(res["tabs"]) == 4 and all(res["tabs"]), where, f"tab labels {res['tabs']}")
    expect(res["chartSvg"], where, "cycle chart svg missing")
    expect(res["btcPath"] >= 1 and res["goldPath"] >= 1, where,
           f"price curves missing (gold {res['goldPath']}, btc {res['btcPath']})")
    expect(res["goldPts"] > 1200, where, f"curve path too short ({res['goldPts']} chars)")
    expect(res["circles"] >= 3, where, f"peak markers = {res['circles']}, expected at least 3")
    expect(res["band"] >= 1, where, "lag band missing")
    expect("3" in res["chartAria"], where, f"chart aria-label {res['chartAria']!r}")
    expect("3" in res["line"], where, f"cycle summary line {res['line'][:80]!r}")

    # 사이클별 목록
    expect(len(res["lagRows"]) == 4, where, f"cycle list rows = {len(res['lagRows'])}")
    for needle in ("820", "529", "461"):
        expect(any(needle in r for r in res["lagRows"]), where, f"cycle list missing {needle}")

    # ②③ 계산기
    expect(res["bars"] == 4, where, f"ratio chart bars = {res['bars']}, expected 4")
    expect(any(ch.isdigit() for ch in res["ratioNow"]), where, f"ratio now empty ({res['ratioNow']!r})")
    expect(res["target"].startswith("$"), where, f"target price empty ({res['target']!r})")
    expect(any(ch.isdigit() for ch in res["share"]), where, f"share empty ({res['share']!r})")
    expect(res["rows"] == 5, where, f"share table rows = {res['rows']}")
    expect("gold" in res["jsonld"].lower() or "금" in res["jsonld"], where, "JSON-LD missing the gold feature")
    await ctx.close()
    return res


LABEL_JS = """() => {
  const svg = document.querySelector('#gbCycleChart svg');
  if (!svg) return {err: 'no svg'};
  const vb = svg.viewBox.baseVal;
  const items = [...svg.querySelectorAll('text')].map(t => {
    const b = t.getBBox();
    return {t: t.textContent, x: b.x, y: b.y, w: b.width, h: b.height};
  });
  return {W: vb.width, H: vb.height, items: items};
}"""


async def labels(browser):
    for path, lang in PAGES:
        for width in (1440, 390):
            ctx, page, errs = await open_page(browser, path, width)
            for i, (cid, days) in enumerate(CYCLES, 1):
                await page.click(f"#gbCycleTabs label:nth-child({i}) span")
                await page.wait_for_timeout(320)
                res = await page.evaluate(LABEL_JS)
                where = f"labels {path}@{width} {cid}"
                if res.get("err"):
                    fail(where, res["err"])
                    continue
                items = res["items"]
                if len(items) < 4:
                    fail(where, f"only {len(items)} svg labels")
                for a in items:
                    if a["x"] < -1 or a["y"] < -1 or a["x"] + a["w"] > res["W"] + 1 or a["y"] + a["h"] > res["H"] + 1:
                        fail(where, f"label clipped: {a['t']!r} at {a['x']:.0f},{a['y']:.0f} {a['w']:.0f}x{a['h']:.0f}")
                for a in range(len(items)):
                    for b in range(a + 1, len(items)):
                        p, q = items[a], items[b]
                        ox = min(p["x"] + p["w"], q["x"] + q["w"]) - max(p["x"], q["x"])
                        oy = min(p["y"] + p["h"], q["y"] + q["h"]) - max(p["y"], q["y"])
                        if ox > 1.5 and oy > 1.5:
                            fail(where, f"labels overlap: {p['t']!r} / {q['t']!r} ({ox:.0f}x{oy:.0f})")
            if errs:
                fail(f"labels {path}@{width}", "; ".join(errs[:3]))
            await ctx.close()


async def tabs(browser):
    for path, lang in PAGES:
        ctx, page, errs = await open_page(browser, path, 1440)
        where = f"tabs {path}"
        for i, (cid, days) in enumerate(CYCLES, 1):
            await page.click(f"#gbCycleTabs label:nth-child({i}) span")
            await page.wait_for_timeout(320)
            got = await page.evaluate("""() => ({
              aria: document.querySelector('#gbCycleChart svg').getAttribute('aria-label'),
              line: document.getElementById('gbCycleLine').textContent,
              gold: [...document.querySelectorAll('#gbCycleChart svg path')]
                .filter(p => p.getAttribute('stroke') === '#f5c451').length,
              checked: document.querySelector('#gbCycleTabs input:checked').value
            })""")
            expect(got["checked"] == cid, where, f"tab {cid} not selected ({got['checked']})")
            expect(days in got["line"], where, f"{cid} summary line missing {days}: {got['line'][:90]!r}")
            expect(got["gold"] >= 1, where, f"{cid} gold curve missing")
        if errs:
            fail(where, "; ".join(errs[:3]))
        await ctx.close()


async def live_quote(browser):
    """CoinGecko PAX Gold 응답을 흉내 내 실시간 경로(배지·재계산)를 확인한다."""
    for path, lang in PAGES:
        ctx = await browser.new_context(viewport={"width": 1440, "height": 1000})
        page = await ctx.new_page()
        errs = page_errors(page)

        async def gold(route):
            if "simple/price" in route.request.url and "pax-gold" in route.request.url:
                await route.fulfill(status=200, content_type="application/json",
                                    body='{"pax-gold":{"usd":4000,"last_updated_at":1796884800},'
                                         '"tether-gold":{"usd":4001,"last_updated_at":1796884800}}')
            else:
                await route.continue_()

        await page.route("https://api.coingecko.com/**", gold)
        await page.goto(BASE + path + "?t=" + str(int(time.time())), wait_until="domcontentloaded")
        await page.wait_for_timeout(2800)
        out = await page.evaluate("""() => ({
          badge: (document.getElementById('gbGoldBadge') || {}).textContent || '',
          gold: (document.getElementById('gbGoldOz') || {}).value || '',
          now: (document.getElementById('gbProgGold') || {}).textContent || '',
          ratio: (document.getElementById('gbRatioNow') || {}).textContent || '',
          target: (document.getElementById('gbTargetPrice') || {}).textContent || '',
          src: (document.getElementById('gbGoldSrc') || {}).textContent || '',
          sharePrice: (document.getElementById('gbSharePrice') || {}).textContent || ''
        })""")
        where = f"live {path}"
        expect(out["gold"].replace(",", "") == "4000", where, f"live quote not applied ({out['gold']!r})")
        expect("실시간" in out["badge"] or "Live" in out["badge"], where, f"badge did not switch ({out['badge']!r})")
        expect(out["now"] == "$4,000", where, f"hero gold not updated ({out['now']!r})")
        expect(out["target"] == "$120,000", where, f"30 oz at $4,000 should be $120,000, got {out['target']}")
        print("  live:", path, out["badge"], out["gold"], out["ratio"], out["target"], out["sharePrice"])
        if errs:
            fail(where, "; ".join(errs[:3]))
        await ctx.close()


async def calc(browser):
    for path, lang in PAGES:
        ctx = await browser.new_context(viewport={"width": 1440, "height": 1000})
        page = await ctx.new_page()
        errs = page_errors(page)
        await page.goto(BASE + path + "?t=" + str(int(time.time())), wait_until="domcontentloaded")
        await page.wait_for_timeout(2500)
        where = f"calc {path}"

        # 1) 금 가격 콤마 입력: 4000 → 4,000
        await page.click("#gbGoldOz")
        await page.fill("#gbGoldOz", "")
        await page.type("#gbGoldOz", "4000", delay=30)
        await page.wait_for_timeout(250)
        got = await page.evaluate("""() => ({
          v: document.getElementById('gbGoldOz').value,
          t: document.getElementById('gbTargetPrice').textContent,
          r: document.getElementById('gbRatioNow').textContent,
          badge: document.getElementById('gbGoldBadge').textContent,
          sub: document.getElementById('gbTargetSub').textContent
        })""")
        expect(got["v"] == "4,000", where, f"typing gave {got['v']!r}")
        expect(got["t"] == "$120,000", where, f"30 oz at 4,000 should be $120,000, got {got['t']}")
        expect("직접" in got["badge"] or "Manual" in got["badge"], where, f"manual badge missing ({got['badge']!r})")
        print("  gold typing:", path, got["v"], got["t"], got["badge"])

        # 2) 목표 비율 36 oz (2021 고점)
        await page.click('.seg input[name="gbRatio"][value="36"]')
        await page.wait_for_timeout(200)
        t36 = await page.text_content("#gbTargetPrice")
        expect(t36 == "$144,000", where, f"36 oz at 4,000 should be $144,000, got {t36}")

        # 3) 직접 입력 36.3
        await page.click('.seg input[name="gbRatio"][value="custom"]')
        await page.wait_for_timeout(150)
        hidden = await page.evaluate("() => document.getElementById('gbRatioCustom').hidden")
        expect(hidden is False, where, "custom ratio input did not open")
        await page.fill("#gbRatioCustom", "")
        await page.type("#gbRatioCustom", "36.3", delay=30)
        await page.wait_for_timeout(200)
        tc = await page.evaluate("""() => ({
          v: document.getElementById('gbRatioCustom').value,
          t: document.getElementById('gbTargetPrice').textContent,
          k: document.getElementById('gbRatioTarget').textContent
        })""")
        expect(tc["v"] == "36.3", where, f"custom ratio typing gave {tc['v']!r}")
        expect(tc["t"] == "$145,200", where, f"36.3 oz at 4,000 should be $145,200, got {tc['t']}")
        expect(tc["k"] == "36.3", where, f"target label shows {tc['k']!r}")

        # 4) 점유율 프리셋 25%
        await page.click('#gbSharePresets .gb-chip[data-share="25"]')
        await page.wait_for_timeout(200)
        s = await page.evaluate("""() => ({
          label: document.getElementById('gbShareTarget').textContent,
          price: document.getElementById('gbSharePrice').textContent,
          active: (document.querySelector('#gbSharePresets .gb-chip.is-active') || {}).textContent || '',
          picked: document.querySelectorAll('#gbShareTable tr.is-picked').length,
          bar: document.getElementById('gbShareBar').style.width,
          cap: document.getElementById('gbGoldCap').textContent
        })""")
        expect(s["label"] == "25", where, f"share label {s['label']!r}")
        expect(s["price"].startswith("$34"), where, f"25% price looks wrong: {s['price']}")
        expect(s["picked"] == 1, where, f"active row not highlighted ({s['picked']})")
        expect("25%" in s["active"], where, f"chip not active ({s['active']!r})")
        print("  25%:", path, s["price"], s["cap"], s["bar"])

        # 5) 점유율 직접 입력 7.5%
        await page.click("#gbShareCustom")
        await page.type("#gbShareCustom", "7.5", delay=30)
        await page.wait_for_timeout(220)
        c = await page.evaluate("""() => ({
          v: document.getElementById('gbShareCustom').value,
          label: document.getElementById('gbShareTarget').textContent,
          price: document.getElementById('gbSharePrice').textContent,
          picked: document.querySelectorAll('#gbShareTable tr.is-picked').length
        })""")
        expect(c["label"] == "7.5", where, f"custom share label {c['label']!r}")
        expect(not c["price"].startswith("$3"), where, f"custom share price {c['price']}")
        print("  7.5%:", path, c["label"], c["price"])

        if errs:
            fail(where, "; ".join(errs[:3]))
        await ctx.close()


async def progress_link(browser):
    """금값 입력이 맨 위 '지금 상황'과 차트에 반영되는지, 신고가를 넘기면 기준일이 오늘로 바뀌는지 본다."""
    for path, lang in PAGES:
        ctx = await browser.new_context(viewport={"width": 1440, "height": 1000})
        page = await ctx.new_page()
        errs = page_errors(page)
        await page.goto(BASE + path + "?t=" + str(int(time.time())), wait_until="domcontentloaded")
        await page.wait_for_timeout(2600)
        where = f"progress {path}"

        async def facts():
            return await page.evaluate("""() => ({
              gold: document.getElementById('gbProgGold').textContent,
              sub: document.getElementById('gbProgGoldSub').textContent,
              head: document.getElementById('gbNowHead').textContent,
              bar: document.getElementById('gbProgBar').style.width
            })""")

        # 1) 신고가 아래 값 — 고점 대비 하락률이 다시 계산된다
        await page.click("#gbGoldOz")
        await page.fill("#gbGoldOz", "")
        await page.type("#gbGoldOz", "4000", delay=30)
        await page.wait_for_timeout(350)
        g = await facts()
        expect("$4,000" in g["gold"], where, f"gold fact {g['gold']!r}")
        expect("-27" in g["sub"], where, f"vs-high line {g['sub']!r}")
        expect(str(ELAPSED) in g["head"], where, f"days since high missing ({g['head'][:60]!r})")

        # 2) 신고가 위 값 — 기준일이 오늘로 바뀌고 진행 막대가 0%
        await page.fill("#gbGoldOz", "")
        await page.type("#gbGoldOz", "6000", delay=30)
        await page.wait_for_timeout(350)
        g = await facts()
        expect("$6,000" in g["gold"], where, f"gold fact {g['gold']!r}")
        expect("+9" in g["sub"], where, f"record-beaten line {g['sub']!r}")
        expect("오늘" in g["head"] or "today" in g["head"].lower(), where, f"crossed state {g['head'][:70]!r}")
        expect(g["bar"].startswith("0"), where, f"crossed progress bar {g['bar']!r}")
        print("  progress:", path, g["gold"], g["sub"], g["bar"])
        if errs:
            fail(where, "; ".join(errs[:3]))
        await ctx.close()


async def shots(browser):
    os.makedirs(SHOTS, exist_ok=True)
    for path, lang in PAGES:
        for width in (1440, 390):
            ctx = await browser.new_context(viewport={"width": width, "height": 1100})
            page = await ctx.new_page()
            await page.goto(BASE + path + "?t=" + str(int(time.time())), wait_until="domcontentloaded")
            await page.wait_for_timeout(2800)
            # 스크린숏에 고정 헤더가 섹션을 가리지 않게 한다
            await page.add_style_tag(content=".site-header{position:static !important}")
            name = ("gold-btc-ko" if lang == "ko" else "gold-btc-en") + f"-{width}"
            el = await page.query_selector("#gold-btc")
            await el.scroll_into_view_if_needed()
            await page.wait_for_timeout(400)
            await el.screenshot(path=os.path.join(SHOTS, name + ".png"))
            print("  shot:", name)
            await ctx.close()


async def main():
    serve()
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        print("[pages]")
        for path, lang in PAGES:
            for width in (1440, 390):
                r = await audit(browser, path, width)
                print(f"  {path}@{width}: overflow={r['overflow']} cycles={r['cycles']} "
                      f"curve={r['goldPath']}/{r['btcPath']} labels={len(r['lagRows'])}")
        print("[labels]")
        await labels(browser)
        print("[tabs]")
        await tabs(browser)
        print("[live quote]")
        await live_quote(browser)
        print("[calculators]")
        await calc(browser)
        print("[progress]")
        await progress_link(browser)
        print("[screenshots]")
        await shots(browser)
        await browser.close()
    print("\n".join(problems) if problems else "OK — no problems found")
    sys.exit(1 if problems else 0)


asyncio.run(main())
