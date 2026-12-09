#!/usr/bin/env python3
"""CLS(누적 레이아웃 이동) 실측: 외부 API 응답을 늦춰 숫자가 늦게 채워질 때의 흔들림을 잰다.

  python3 qa/cls_probe.py            # ko/en 도구 페이지 12개 @1440, 390
  python3 qa/cls_probe.py / /en/     # 지정한 페이지만

각 페이지에서 /api/ 요청(외부 호스트)을 3초 지연시킨 뒤 6초 동안 layout-shift 항목을 모아
CLS 값과 이동을 일으킨 요소를 출력한다.
"""
import asyncio
import os
import sys

_LIBDIRS = [
    "/workspace/.cache/chromedeps/sysroot/usr/lib/x86_64-linux-gnu",
    "/workspace/.cache/chromedeps/sysroot/lib/x86_64-linux-gnu",
    "/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu",
    "/workspace/.qa-libs/ext/lib/x86_64-linux-gnu",
]
_extra = ":".join(d for d in _LIBDIRS if os.path.isdir(d))
if _extra:
    os.environ["LD_LIBRARY_PATH"] = _extra + (":" + os.environ["LD_LIBRARY_PATH"] if os.environ.get("LD_LIBRARY_PATH") else "")

from playwright.async_api import async_playwright  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve, PORT  # noqa: E402

BASE = f"http://127.0.0.1:{PORT}"
PAGES = ["/", "/peak.html", "/halving.html", "/altcoins.html",
         "/en/", "/en/peak.html", "/en/halving.html", "/en/altcoins.html"]

INIT = """
window.__cls = { value: 0, shifts: [] };
try {
  new PerformanceObserver(list => {
    for (const e of list.getEntries()) {
      if (e.hadRecentInput) continue;
      window.__cls.value += e.value;
      const nodes = (e.sources || []).map(s => {
        const n = s.node;
        if (!n) return '?';
        const el = n.nodeType === 1 ? n : n.parentElement;
        if (!el || !el.tagName) return 'text';
        return el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') +
          (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\\s+/).join('.') : '');
      });
      window.__cls.shifts.push({ v: e.value, t: Math.round(e.startTime), nodes });
    }
  }).observe({ type: 'layout-shift', buffered: true });
} catch (e) {}
"""


async def probe(browser, path, width, delay=3000, wait=6000):
    ctx = await browser.new_context(viewport={"width": width, "height": 900})
    page = await ctx.new_page()
    await page.add_init_script(INIT)

    async def slow(route):
        await asyncio.sleep(delay / 1000.0)
        try:
            await route.continue_()
        except Exception:
            pass

    await page.route("**/*", lambda route: asyncio.ensure_future(
        slow(route) if (route.request.url.startswith("http") and not route.request.url.startswith(BASE)) else route.continue_()))
    await page.goto(BASE + path, wait_until="domcontentloaded")
    await page.wait_for_timeout(wait)
    res = await page.evaluate("() => window.__cls")
    await ctx.close()
    return res


async def main(paths):
    serve()
    rows = []
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(args=["--no-sandbox"])
        for path in paths:
            for width in (1440, 390):
                r = await probe(browser, path, width)
                top = sorted(r["shifts"], key=lambda s: -s["v"])[:3]
                rows.append((path, width, r["value"]))
                print(f"{path:22s} @{width:<5d} CLS={r['value']:.4f}  shifts={len(r['shifts'])}")
                for s in top:
                    print(f"    {s['v']:.4f} @{s['t']}ms  {', '.join(dict.fromkeys(s['nodes']))[:160]}")
        await browser.close()
    print()
    worst = max(rows, key=lambda r: r[2])
    print("worst:", worst)
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main(sys.argv[1:] or PAGES)))
