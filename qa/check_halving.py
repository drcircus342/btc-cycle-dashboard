#!/usr/bin/env python3
"""halving.html 시뮬레이터 독립 재계산 + 사이트 연결 점검.

1) assets/data/btc-history.json 만 보고 시뮬레이터 규칙을 파이썬으로 다시 구현해
   브라우저(window.BTCHalving)가 계산한 값과 비교한다.
2) 내비게이션·sitemap·hreflang·링크·JS 오류·모바일 가로 넘침을 점검한다.
"""
import asyncio, json, math, os, re, sys, datetime as dt
from playwright.async_api import async_playwright
from serve import serve, PORT, ROOT

DATA = os.path.join(ROOT, "assets", "data", "btc-history.json")
HALVINGS = ["2012-11-28", "2016-07-09", "2020-05-11", "2024-04-20"]
MONTH_DAYS = 30.44
DAY = 86400000


def d(s):
    return dt.date.fromisoformat(s)


def cal_months(a, b):
    m = (b.year - a.year) * 12 + (b.month - a.month)
    if b.day < a.day:
        m -= 1
    return m


def load_months():
    data = json.load(open(DATA, encoding="utf-8"))
    weeks = [w for w in data["weeks"] if w.get("c") and w.get("x")]
    map_ = {}
    order = []
    for i, w in enumerate(weeks):
        key = w["w"][:7]
        if key not in map_:
            order.append(key)
        map_[key] = i
    months = []
    for key in order:
        w = weeks[map_[key]]
        ci = max(i for i, h in enumerate(HALVINGS) if h <= w["w"])
        months.append({"i": len(months), "date": w["w"], "c": w["c"], "x": w["x"],
                       "cidx": ci, "ms": cal_months(d(HALVINGS[ci]), d(w["w"]))})
    cycle_idx = {}
    for m in months:
        cycle_idx.setdefault(m["cidx"], {})
        cycle_idx[m["cidx"]].setdefault(m["ms"], m["i"])
    return months, cycle_idx, weeks[0]["w"], weeks[-1]["w"]


def simulate(kind, months, cycle_idx, currency="krw", initial=10_000_000, monthly=500_000, B=24, S=15):
    cash = btc = invested = units = 0.0
    nav = peak_nav = 1.0
    mdd = 0.0
    plan = None
    c0 = None
    sell_idx = None
    block_cycle = None
    buys = sells = 0

    for m in months:
        p = m["c"] if currency == "usd" else m["c"] * m["x"]
        amt = initial if m["i"] == 0 else monthly
        if amt > 0:
            if units <= 0:
                units = float(amt)
            else:
                before = (btc * p + cash) / units
                if before > 0:
                    units += amt / before
            cash += amt
            invested += amt

        def buy_all():
            nonlocal cash, btc, buys
            if cash > 0 and p > 0:
                btc += cash / p
                cash = 0.0
                buys += 1

        def sell_qty(q):
            nonlocal btc, cash, sells
            if q > 0 and p > 0 and btc > 0:
                q = min(q, btc)
                if q > 0:
                    btc -= q
                    cash += q * p
                    sells += 1

        if kind == "dca":
            buy_all()
        elif kind == "bear":
            if 18 <= m["ms"] <= 36:
                buy_all()
        elif kind == "switch":
            if m["ms"] == 0:
                plan = None
            if plan is None and m["ms"] == 15:
                plan = btc / 4
            if 15 <= m["ms"] <= 18 and plan is not None:
                sell_qty(min(plan, btc))
            if (24 <= m["ms"] <= 36) or (42 <= m["ms"] <= 47):
                buy_all()
        elif kind == "custom":
            if c0 is None:
                if m["ms"] >= B and m["ms"] <= 47 and (block_cycle is None or m["cidx"] > block_cycle):
                    c0 = m["cidx"]
                    tc = m["cidx"] + (0 if S >= B else 1)
                    by = cycle_idx.get(tc, {})
                    sell_idx = by.get(S)
            if c0 is not None and sell_idx is not None and m["i"] >= sell_idx:
                sell_qty(btc)
                block_cycle = c0
                c0 = None
                sell_idx = None
            elif c0 is not None:
                buy_all()

        v = btc * p + cash
        nav = v / units if units > 0 else 1.0
        peak_nav = max(peak_nav, nav)
        mdd = min(mdd, nav / peak_nav - 1)

    final = btc * p + cash
    years = (d(months[-1]["date"]) - d(months[0]["date"])).days / 365.25
    ret = (final / invested - 1) * 100 if invested > 0 else 0
    cagr = ((final / invested) ** (1 / years) - 1) * 100 if years > 0.5 and invested > 0 and final > 0 else None
    return {"invested": invested, "final": final, "ret": ret, "cagr": cagr,
            "mdd": mdd * 100, "cash": cash, "years": years}


def close(a, b, tol=1e-6):
    if a is None or b is None:
        return a is None and b is None
    return abs(a - b) <= max(tol, abs(b) * 1e-9)


CFGS = [
    dict(currency="krw", initial=10_000_000, monthly=500_000, B=24, S=15),
    dict(currency="usd", initial=10_000, monthly=500, B=24, S=15),
    dict(currency="usd", initial=25_000, monthly=1_000, B=12, S=30),
    dict(currency="krw", initial=0, monthly=300_000, B=30, S=6),
    dict(currency="usd", initial=5_000, monthly=0, B=0, S=48 if False else 30),
]


async def main():
    serve()
    months, cycle_idx, first, last = load_months()
    print(f"data: {len(months)} months, {first} ~ {last}")

    failures = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=["--no-sandbox"])
        page = await browser.new_page(viewport={"width": 1440, "height": 900})
        errs = []
        page.on("pageerror", lambda e: errs.append(str(e)))
        await page.goto(f"http://127.0.0.1:{PORT}/halving.html", wait_until="networkidle")
        await page.wait_for_timeout(2500)

        # ---- 1. 독립 재계산 대조
        for n, cfg in enumerate(CFGS):
            js = await page.evaluate(
                """(c) => {
                    window.BTCHalving.setOpts(c);
                    return window.BTCHalving.results().map(r => ({
                      id: r.id, invested: r.invested, final: r.finalValue,
                      ret: r.ret, cagr: r.cagr, mdd: r.mdd, cash: r.cash
                    }));
                }""", cfg)
            for r in js:
                py = simulate(r["id"], months, cycle_idx, cfg["currency"], cfg["initial"],
                              cfg["monthly"], cfg["B"], cfg["S"])
                rows = [("invested", r["invested"], py["invested"]),
                        ("final", r["final"], py["final"]),
                        ("ret", r["ret"], py["ret"]),
                        ("cagr", r["cagr"], py["cagr"]),
                        ("mdd", r["mdd"], py["mdd"])]
                bad = [(k, a, b) for k, a, b in rows if not close(a, b)]
                tag = f'{cfg["currency"]} {r["id"]} B={cfg["B"]} S={cfg["S"]}'
                if bad:
                    failures.append((tag, bad))
                    print("  MISMATCH", tag, bad)
                else:
                    print(f"  ok  {tag:34s} invested={r['invested']:>12,.0f} final={r['final']:>16,.2f} "
                          f"ret={r['ret']:9.2f}% cagr={('-' if r['cagr'] is None else format(r['cagr'], '.2f'))}% mdd={r['mdd']:.2f}%")

        # ---- 2. 기본 상태로 되돌리고 화면 확인
        await page.evaluate("window.BTCHalving.setOpts({currency:'krw', initial:10000000, monthly:500000, B:24, S:15, preset:'switch'})")
        await page.wait_for_timeout(300)
        dom = await page.evaluate("""() => ({
            rows: document.querySelectorAll('#hvRows tr').length,
            final: document.querySelector('#hvSimFinal').textContent,
            custom: document.querySelector('#hvCustom').hasAttribute('hidden'),
            phase: document.querySelector('#hvPhaseNow').textContent,
            marker: document.querySelector('#cycMarker').style.left
        })""")
        print("  DOM:", json.dumps(dom, ensure_ascii=False))
        if dom["rows"] != 4 or dom["custom"] is not True:
            failures.append(("dom", dom))

        # 커스텀 선택 시 슬라이더 노출
        await page.click('input[name="hvPreset"][value="custom"]')
        await page.wait_for_timeout(300)
        if await page.evaluate("document.querySelector('#hvCustom').hasAttribute('hidden')"):
            failures.append(("custom-hidden", True))
        # 통화 전환
        await page.click('input[name="hvCurrency"][value="usd"]')
        await page.wait_for_timeout(300)
        cur = await page.evaluate("() => ({ini: document.querySelector('#hvInitial').value, sym: document.querySelector('#hvSimFinal').textContent})")
        print("  after USD switch:", cur)
        if not cur["sym"].startswith("$"):
            failures.append(("currency", cur))

        if errs:
            failures.append(("js-errors", errs))
        print("  pageerror:", errs)

        # ---- 3. 사이트 연결 점검
        await page.evaluate("localStorage.removeItem('btc.hv.settings.v1')")
        pages = ["index.html", "peak.html", "cashflow.html", "strategies.html", "halving.html",
                 "about.html", "contact.html", "privacy.html", "guides/index.html",
                 "en/index.html", "en/peak.html", "en/cashflow.html", "en/strategies.html", "en/halving.html"]
        for name in sorted(os.listdir(os.path.join(ROOT, "guides"))):
            if name.endswith(".html") and name != "index.html":
                pages.append("guides/" + name)

        nav_bad = []
        for name in pages:
            html = open(os.path.join(ROOT, name), encoding="utf-8").read()
            navm = re.search(r'<nav class="site-nav"[^>]*>.*?</nav>', html, re.S)
            if not navm:
                nav_bad.append((name, "no-nav"))
                continue
            if "halving.html" not in navm.group(0):
                nav_bad.append((name, "no-halving-link"))
            if "//halving.html" in html:
                nav_bad.append((name, "double-slash"))
        print(f"  nav check: {len(pages)} pages, issues={nav_bad}")
        if nav_bad:
            failures.append(("nav", nav_bad))

        # 내부 링크 404 확인 (정적 파일 존재 여부)
        missing = set()
        for name in pages:
            html = open(os.path.join(ROOT, name), encoding="utf-8").read()
            base = os.path.dirname(name)
            for href in re.findall(r'href="([^"#:]+?)(?:#[^"]*)?"', html):
                if href.startswith(("http", "mailto", "//")):
                    continue
                href = href.split("?")[0]  # 쿼리스트링(?preset=…)은 같은 파일
                if href.startswith("/"):
                    target = href.lstrip("/")
                else:
                    target = os.path.normpath(os.path.join(base, href))
                if target.endswith("/"):
                    target = os.path.join(target, "index.html")
                if not os.path.exists(os.path.join(ROOT, target)):
                    missing.add((name, href))
        print(f"  broken internal links: {len(missing)} {sorted(missing)[:6]}")
        if missing:
            failures.append(("links", sorted(missing)))

        # sitemap
        sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
        for u in ["https://www.bitcyclelab.com/halving.html", "https://www.bitcyclelab.com/en/halving.html"]:
            if f"<loc>{u}</loc>" not in sm:
                failures.append(("sitemap", u))
        if 'hreflang="en" href="https://www.bitcyclelab.com/en/halving.html"' not in sm:
            failures.append(("sitemap-hreflang", "en"))

        # hreflang 상호 연결
        ko = open(os.path.join(ROOT, "halving.html"), encoding="utf-8").read()
        en = open(os.path.join(ROOT, "en", "halving.html"), encoding="utf-8").read()
        for html, other in ((ko, "https://www.bitcyclelab.com/en/halving.html"),
                            (en, "https://www.bitcyclelab.com/halving.html")):
            if other not in html:
                failures.append(("hreflang", other))

        # ---- 4. 모바일 넘침 + 리소스 오류
        for path, width in [("/halving.html", 390), ("/en/halving.html", 390)]:
            pg = await browser.new_page(viewport={"width": width, "height": 844})
            bad = []
            pg.on("response", lambda r: bad.append((r.status, r.url)) if r.status >= 400 and
                  (r.url.startswith(f"http://127.0.0.1:{PORT}")) else None)
            perrs = []
            pg.on("pageerror", lambda e: perrs.append(str(e)))
            await pg.goto(f"http://127.0.0.1:{PORT}{path}", wait_until="networkidle")
            await pg.wait_for_timeout(2500)
            ov = await pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
            print(f"  {path} @{width}: overflow={ov} errors={perrs} bad={bad}")
            if ov > 0 or perrs or bad:
                failures.append((path, ov, perrs, bad))
            await pg.close()

        await browser.close()

    print()
    if failures:
        print("FAILURES:")
        for f in failures:
            print(" -", f)
        sys.exit(1)
    print("ALL CHECKS PASSED")


asyncio.run(main())
