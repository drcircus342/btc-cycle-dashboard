"""Headless Chromium QA for 전략 1 (고단가 가이드 3편 · 미니 계산기 · cashflow 프리셋).

Usage:
  LD_LIBRARY_PATH=/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu \
    python3 qa/check_strategy1.py [BASE_URL]

Local run serves the project root on http://localhost:8899 (qa/serve.py).
"""
import asyncio
import json
import os
import sys

from playwright.async_api import async_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import serve  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "strategy1")

PAGES = [
    "/guides/dividend-etf-monthly-income.html",
    "/guides/crypto-tax-22-percent-guide.html",
    "/guides/pension-isa-sp500-vs-btc-etf.html",
    "/guides/",
    "/cashflow.html",
    "/guides/dividend-tax-isa.html",
    "/guides/btc-etf-vs-spot.html",
]

WIDTHS = [1440, 390]


async def audit(page, base, path, width, shot=False, errors=None):
    errs = errors if errors is not None else []
    await page.set_viewport_size({"width": width, "height": 900})
    await page.goto(base + path, wait_until="networkidle")
    await page.wait_for_timeout(900)
    res = await page.evaluate(
        """() => {
      const de = document.documentElement;
      const ads = [...document.querySelectorAll('.ad-slot')].map(el => {
        const cs = getComputedStyle(el);
        const r = el.getBoundingClientRect();
        return { display: cs.display, visible: r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' };
      });
      const bad = [...document.querySelectorAll('body *')].filter(el => {
        const r = el.getBoundingClientRect();
        return r.width > 0 && (r.right > window.innerWidth + 2 || r.left < -2) &&
          !el.closest('.table-wrap, .bt-cmp-scroll, .st-cmp-scroll, .fib-ladder, .sns-share');
      }).slice(0, 4).map(el => (el.tagName + '.' + (el.className || '')).slice(0, 70));
      return {
        overflow: de.scrollWidth - window.innerWidth,
        h1: (document.querySelector('h1') || {}).textContent || '',
        ads,
        bad,
        miniCalcs: document.querySelectorAll('.mini-calc').length
      };
    }"""
    )
    if shot:
        os.makedirs(OUT, exist_ok=True)
        name = path.strip("/").replace("/", "_") or "home"
        await page.screenshot(path=os.path.join(OUT, f"{name}-{width}.png"), full_page=True)
    return res


async def dividend_widget(page, base, path):
    """미니 계산기: 초기값 → 값 변경 → 재계산 확인"""
    await page.goto(base + path, wait_until="networkidle")
    await page.set_viewport_size({"width": 1440, "height": 900})
    await page.wait_for_timeout(500)
    def read():
        return page.evaluate(
            """() => {
          const root = document.querySelector('.mini-calc[data-calc="dividend"]');
          if (!root) return null;
          return {
            principal: root.querySelector('[data-out="principal"]').textContent.trim(),
            flag: root.querySelector('[data-out="flag"]').textContent.trim(),
            href: (root.querySelector('.mc-cta') || {}).getAttribute ? root.querySelector('.mc-cta').getAttribute('href') : null,
            target: root.querySelector('[data-in="target"]').value,
            y: root.querySelector('[data-in="yield"]').value
          };
        }"""
        )
    first = await read()
    # 목표 300만 · 배당률 3% → 14억 1,844만 원
    await page.fill('.mini-calc[data-calc="dividend"] [data-in="target"]', "500")
    await page.fill('.mini-calc[data-calc="dividend"] [data-in="yield"]', "5")
    await page.wait_for_timeout(300)
    second = await read()
    # 미국 15% 토글
    await page.click('.mini-calc[data-calc="dividend"] input[value="us"]')
    await page.wait_for_timeout(250)
    third = await read()
    return first, second, third


async def crypto_widget(page, base, path):
    await page.goto(base + path, wait_until="networkidle")
    await page.set_viewport_size({"width": 390, "height": 900})
    await page.wait_for_timeout(500)
    def read():
        return page.evaluate(
            """() => {
          const root = document.querySelector('.mini-calc[data-calc="crypto"]');
          if (!root) return null;
          return {
            net: root.querySelector('[data-out="net"]').textContent.trim(),
            tax: root.querySelector('[data-out="tax"]').textContent.trim(),
            taxable: root.querySelector('[data-out="taxable"]').textContent.trim(),
            flag: root.querySelector('[data-out="flag"]').textContent.trim(),
            href: root.querySelector('.mc-cta').getAttribute('href')
          };
        }"""
        )
    first = await read()
    await page.fill('.mini-calc[data-calc="crypto"] [data-in="sell"]', "1400")
    await page.wait_for_timeout(300)
    second = await read()
    return first, second


async def cashflow(page, base):
    out = {}
    await page.set_viewport_size({"width": 1440, "height": 900})
    await page.goto(base + "/cashflow.html", wait_until="networkidle")
    await page.wait_for_timeout(800)

    async def snap():
        return await page.evaluate(
            """() => ({
          target: document.getElementById('targetMan').value,
          yld: document.getElementById('yieldNum').value,
          start: document.getElementById('startMan').value,
          years: document.getElementById('yearsNum').value,
          principal: document.getElementById('needPrincipal').textContent.trim(),
          monthly: document.getElementById('monthlyNet').textContent.trim(),
          note: document.getElementById('presetNote').hidden ? '' : document.getElementById('presetNote').textContent.trim(),
          pressed: [...document.querySelectorAll('[data-preset]')].filter(b => b.getAttribute('aria-pressed') === 'true').map(b => b.getAttribute('data-preset')),
          dripOff: document.getElementById('dripOff').checked
        })"""
        )
    out["default"] = await snap()

    await page.click('[data-preset="dividend"]')
    await page.wait_for_timeout(400)
    out["dividend"] = await snap()

    await page.click('[data-preset="btc"]')
    await page.wait_for_timeout(400)
    out["btc"] = await snap()

    await page.click('[data-preset="tax"]')
    await page.wait_for_timeout(400)
    out["tax"] = await snap()

    # 직접 입력하면 프리셋 표시가 해제되는지
    await page.fill("#targetMan", "450")
    await page.wait_for_timeout(300)
    out["manual"] = await snap()

    # SNS 공유 바 + 캔버스 생성
    out["sns"] = await page.evaluate(
        """() => {
      const bar = document.querySelector('.sns-share[data-sns="cashflow"]');
      const png = window.BTCSns ? window.BTCSns.png('cashflow', 'square') : null;
      return {
        bar: !!bar,
        buttons: bar ? bar.querySelectorAll('button[data-act]').length : 0,
        png: png ? png.length : 0,
        size: window.BTCSns ? window.BTCSns.size('cashflow', 'square') : null,
        caption: window.BTCSns ? window.BTCSns.caption('cashflow').slice(0, 60) : ''
      };
    }"""
    )

    # URL 파라미터
    await page.goto(base + "/cashflow.html?preset=dividend&target=500&yield=5", wait_until="networkidle")
    await page.wait_for_timeout(700)
    out["query"] = await snap()
    out["query"]["hrefs"] = await page.evaluate(
        """() => [...document.querySelectorAll('a[href*="cashflow.html?preset"]')].slice(0, 3).map(a => a.getAttribute('href'))"""
    )
    return out


async def main():
    base = sys.argv[1] if len(sys.argv) > 1 else None
    httpd = None
    if not base:
        httpd = serve.serve()
        base = "http://localhost:8899"
    report = {"base": base, "pages": [], "widgets": {}, "cashflow": {}}
    errs = []

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
        page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))

        for path in PAGES:
            for width in WIDTHS:
                errs.clear()
                res = await audit(page, base, path, width, shot=(width == 1440 and path.startswith("/guides/") and path.count("/") == 2))
                report["pages"].append({"path": path, "width": width, **res, "errors": list(errs)})

        report["widgets"]["dividend_21"] = await dividend_widget(
            page, base, "/guides/dividend-etf-monthly-income.html"
        )
        report["widgets"]["crypto_22"] = await crypto_widget(
            page, base, "/guides/crypto-tax-22-percent-guide.html"
        )
        report["widgets"]["dividend_isa"] = await dividend_widget(
            page, base, "/guides/dividend-tax-isa.html"
        )
        report["widgets"]["crypto_spot"] = await crypto_widget(
            page, base, "/guides/btc-etf-vs-spot.html"
        )
        report["widgets"]["crypto_23"] = await crypto_widget(
            page, base, "/guides/pension-isa-sp500-vs-btc-etf.html"
        )

        report["cashflow"] = await cashflow(page, base)
        report["errors"] = errs
        await browser.close()

    if httpd:
        httpd.shutdown()
    print(json.dumps(report, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    asyncio.run(main())
