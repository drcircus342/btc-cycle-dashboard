"""QA for the 금 × 비트코인 gold/BTC peak section (#gold-btc) on peak.html and en/peak.html.

  LD_LIBRARY_PATH=/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu \
    python3 qa/check_gold_btc_2026_12_10.py

Groups: pages (1440/390 layout, console, overflow), live (mocked CoinGecko gold quote),
calc (comma input, target ratio, share presets), shots (section screenshots).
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
GOLD_RECORD = date(2026, 1, 29)      # 금 사상 최고(종가) — ① 진행 막대의 기준일
LAG_MEDIAN = 495                     # 네 사이클 시차(820·529·461·3일)의 중간값
ELAPSED = (date.today() - GOLD_RECORD).days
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


async def new_page(browser, width):
    ctx = await browser.new_context(viewport={"width": width, "height": 1000})
    page = await ctx.new_page()
    errs = page_errors(page)
    await page.route("**/*.js", lambda route: route.continue_(headers={**route.request.headers, "cache-control": "no-store"}))
    await page.goto(BASE + "/peak.html?t=" + str(int(time.time())), wait_until="domcontentloaded")
    return ctx, page, errs


async def audit(browser, path, width, lang):
    ctx = await browser.new_context(viewport={"width": width, "height": 1000})
    page = await ctx.new_page()
    errs = page_errors(page)
    await page.route("**/*.js", lambda route: route.continue_(headers={**route.request.headers, "cache-control": "no-store"}))
    await page.goto(BASE + path + "?t=" + str(int(time.time())), wait_until="domcontentloaded")
    await page.wait_for_timeout(2600)
    res = await page.evaluate("""() => {
      const de = document.documentElement;
      const bad = [...document.querySelectorAll('body *')].filter(el => {
        if (el.classList.contains('skip-link') || el.classList.contains('visually-hidden')) return false;
        const r = el.getBoundingClientRect();
        return r.width > 0 && (r.right > window.innerWidth + 2 || r.left < -2) &&
          !el.closest('.table-wrap, .bt-cmp-scroll, .st-cmp-scroll, .fib-ladder, .sns-share, .alt-cards, #gbChart');
      }).slice(0, 4).map(el => (el.tagName + '.' + (el.className || '')).slice(0, 70));
      const gb = document.getElementById('gold-btc');
      const svg = document.querySelector('#gbChart svg');
      return {
        overflow: de.scrollWidth - window.innerWidth,
        bad: bad,
        checklist: !!document.getElementById('checklist'),
        section: !!gb,
        bars: document.querySelectorAll('#gbChart svg rect').length,
        svgW: svg ? Math.round(svg.getBoundingClientRect().width) : 0,
        ratioNow: (document.getElementById('gbRatioNow') || {}).textContent || '',
        target: (document.getElementById('gbTargetPrice') || {}).textContent || '',
        goldVal: (document.getElementById('gbGoldOz') || {}).value || '',
        goldType: (document.getElementById('gbGoldOz') || {}).type || '',
        badge: (document.getElementById('gbGoldBadge') || {}).textContent || '',
        share: (document.getElementById('gbShareNow') || {}).textContent || '',
        sharePrice: (document.getElementById('gbSharePrice') || {}).textContent || '',
        rows: document.querySelectorAll('#gbShareTable tbody tr').length,
        jsonld: document.querySelector('script[type="application/ld+json"]').textContent,
        lagBars: [].filter.call(document.querySelectorAll('#gbLagChart svg rect'), r => r.getAttribute('fill') === '#f5c451').length,
        lagSvgW: (() => { const s = document.querySelector('#gbLagChart svg'); return s ? Math.round(s.getBoundingClientRect().width) : 0; })(),
        progSvg: !!document.querySelector('#gbProgChart svg'),
        progDots: document.querySelectorAll('#gbProgChart svg circle').length,
        progMedianLine: [...document.querySelectorAll('#gbProgChart svg line')].filter(l => l.getAttribute('stroke-dasharray') === '5 4').length,
        median: (document.getElementById('gbMedianDays') || {}).textContent || '',
        medianMo: (document.getElementById('gbMedianMonths') || {}).textContent || '',
        nowDays: (document.getElementById('gbNowDays') || {}).textContent || '',
        nowPct: (document.getElementById('gbNowPct') || {}).textContent || '',
        progLine: (document.getElementById('gbProgLine') || {}).textContent || '',
        lagRows: [].map.call(document.querySelectorAll('#gbLagList li'), li => li.innerText.split(String.fromCharCode(10)).join(' ').trim()),
        heads: [...document.querySelectorAll('#gold-btc h3')].map(h => h.textContent.trim().slice(0, 18)),
        tlCards: document.querySelectorAll('#gold-btc .gb-tl').length
      };
    }""")
    where = f"{path}@{width}"
    if res["overflow"] > 0:
        fail(where, f"horizontal overflow {res['overflow']}px {res['bad']}")
    if res["bad"]:
        fail(where, f"elements past the viewport {res['bad']}")
    expect(not res["checklist"], where, "old checklist section still present")
    expect(res["section"], where, "#gold-btc section missing")
    expect(res["bars"] == 4, where, f"chart bars = {res['bars']}, expected 4")
    expect(res["svgW"] > 200, where, f"chart width {res['svgW']}px")
    expect(res["rows"] == 5, where, f"share table rows = {res['rows']}")
    expect("체크리스트" not in res["jsonld"] and "checklist" not in res["jsonld"], where, "JSON-LD still mentions the checklist")
    expect("gold" in res["jsonld"].lower() or "금" in res["jsonld"], where, "JSON-LD missing the gold feature")

    # ① 시차 카드: 사이클 막대 4개 + 중간값 + 진행 타임라인
    expect(res["lagBars"] == 4, where, f"lag chart bars = {res['lagBars']}, expected 4")
    expect(res["lagSvgW"] > 200, where, f"lag chart width {res['lagSvgW']}px")
    expect(res["progSvg"], where, "progress timeline svg missing")
    expect(res["progDots"] == 1, where, f"progress marker circles = {res['progDots']}, expected 1")
    expect(res["progMedianLine"] == 1, where, f"median line in progress chart = {res['progMedianLine']}")
    expect("495" in res["median"], where, f"median tile {res['median']!r} is not 495")
    expect("16.3" in res["medianMo"], where, f"median months {res['medianMo']!r} is not 16.3")
    expect(str(ELAPSED) in res["nowDays"], where, f"days since gold high {res['nowDays']!r}, expected {ELAPSED}")
    expect(str(round(ELAPSED / 495 * 100)) in res["nowPct"], where, f"progress pct {res['nowPct']!r}")
    expect("495" in res["progLine"] and str(abs(495 - ELAPSED)) in res["progLine"], where, f"progress line {res['progLine']!r}")
    expect(len(res["lagRows"]) == 4, where, f"lag list rows = {len(res['lagRows'])}")
    for needle in ("820", "529", "461", "3"):
        expect(any(needle in r for r in res["lagRows"]), where, f"lag list missing {needle}")
    expect(res["tlCards"] == 0, where, "old timeline cards (.gb-tl) still present")
    heads = " | ".join(res["heads"])
    expect("①" in res["heads"][0] if res["heads"] else False, where, f"first card head is not ①: {heads}")
    expect("②" in heads and "③" in heads and heads.index("②") < heads.index("③"), where, f"card numbering/order wrong: {heads}")
    if errs:
        fail(where, "; ".join(errs[:3]))
    # 초기 값이 숫자로 채워졌는지
    expect(any(ch.isdigit() for ch in res["ratioNow"]), where, f"ratio now empty ({res['ratioNow']!r})")
    expect(res["target"].startswith("$"), where, f"target price empty ({res['target']!r})")
    expect(any(ch.isdigit() for ch in res["share"]), where, f"share empty ({res['share']!r})")
    expect(res["goldType"] == "text", where, f"gold input type {res['goldType']} (comma input not applied)")
    await ctx.close()
    return res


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
        await page.wait_for_timeout(2600)
        out = await page.evaluate("""() => ({
          badge: (document.getElementById('gbGoldBadge') || {}).textContent || '',
          gold: (document.getElementById('gbGoldOz') || {}).value || '',
          ratio: (document.getElementById('gbRatioNow') || {}).textContent || '',
          target: (document.getElementById('gbTargetPrice') || {}).textContent || '',
          src: (document.getElementById('gbGoldSrc') || {}).textContent || '',
          sharePrice: (document.getElementById('gbSharePrice') || {}).textContent || ''
        })""")
        where = f"live {path}"
        expect(out["gold"].replace(",", "") == "4000", where, f"live quote not applied ({out['gold']!r})")
        expect("실시간" in out["badge"] or "Live" in out["badge"], where, f"badge did not switch ({out['badge']!r})")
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
        await page.wait_for_timeout(2200)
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
        expect("+1" in got["sub"] or "+2" in got["sub"], where, f"vs-now line looks wrong: {got['sub']}")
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
        # 금 시총 = 6.94456e9 × 4,000 = $27.78T, 25% = 6.9446e12 ÷ 2,012만 ≈ $345,149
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


async def lag_progress(browser):
    """금값 입력이 ① 진행 카드와 연동되는지, 신고가를 넘기면 기준일이 오늘로 바뀌는지 본다."""
    for path, lang in PAGES:
        ctx = await browser.new_context(viewport={"width": 1440, "height": 1000})
        page = await ctx.new_page()
        errs = page_errors(page)
        await page.goto(BASE + path + "?t=" + str(int(time.time())), wait_until="domcontentloaded")
        await page.wait_for_timeout(2400)
        where = f"lag-link {path}"

        async def facts():
            return await page.evaluate("""() => ({
              gold: document.getElementById('gbProgGold').textContent,
              sub: document.getElementById('gbProgGoldSub').textContent,
              now: document.getElementById('gbNowDays').textContent,
              line: document.getElementById('gbProgLine').textContent,
              marker: [].map.call(document.querySelectorAll('#gbProgChart svg text'), t => t.textContent).join('|')
            })""")

        # 1) 신고가 아래 값 — 고점 대비 하락률이 다시 계산된다
        await page.click("#gbGoldOz")
        await page.fill("#gbGoldOz", "")
        await page.type("#gbGoldOz", "4000", delay=30)
        await page.wait_for_timeout(320)
        g = await facts()
        expect("$4,000" in g["gold"], where, f"gold fact {g['gold']!r}")
        expect("-27" in g["sub"], where, f"vs-high line {g['sub']!r}")
        expect(str(ELAPSED) in g["now"], where, f"days since high {g['now']!r}")

        # 2) 신고가 위 값 — 기준일이 오늘로 바뀌고 진행 막대가 0일이 된다
        await page.fill("#gbGoldOz", "")
        await page.type("#gbGoldOz", "6000", delay=30)
        await page.wait_for_timeout(320)
        g = await facts()
        expect("$6,000" in g["gold"], where, f"gold fact {g['gold']!r}")
        expect("+9" in g["sub"], where, f"record-beaten line {g['sub']!r}")
        expect("신고가" in g["now"] or "new high" in g["now"].lower(), where, f"crossed state {g['now']!r}")
        expect("넘어" in g["line"] or "above the record" in g["line"], where, f"crossed note {g['line']!r}")
        expect("0" in g["marker"], where, f"progress labels {g['marker']!r}")
        print("  lag linkage:", path, g["gold"], g["sub"], g["now"])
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
            await page.wait_for_timeout(2600)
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
                r = await audit(browser, path, width, lang)
                print(f"  {path}@{width}: overflow={r['overflow']} bars={r['bars']} ratio={r['ratioNow']} target={r['target']} share={r['share']}")
        print("[live quote]")
        await live_quote(browser)
        print("[calculators]")
        await calc(browser)
        print("[lag linkage]")
        await lag_progress(browser)
        print("[screenshots]")
        await shots(browser)
        await browser.close()
    print("\n".join(problems) if problems else "OK — no problems found")
    sys.exit(1 if problems else 0)

asyncio.run(main())
