"""비트코인 입문 페이지(why-bitcoin.html) 로컬 검증 — 데스크톱·모바일 렌더·오류·가로 스크롤."""
import asyncio, json, os, re, sys
# 이 작업 환경에는 libnspr4 등이 없어 로컬에 푼 라이브러리를 쓴다(브라우저 실행용).
os.environ.setdefault("LD_LIBRARY_PATH", "/workspace/.libs/all")
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import serve

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "qa", "why-bitcoin")
os.makedirs(OUT, exist_ok=True)
BASE = "http://localhost:8899"


async def check(page, path, width, tag):
    errors, failed = [], []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))
    page.on("requestfailed", lambda r: failed.append(r.url + " :: " + str(r.failure)))
    await page.set_viewport_size({"width": width, "height": 900})
    await page.goto(BASE + path, wait_until="networkidle")
    await page.wait_for_timeout(2500)

    info = await page.evaluate("""() => {
      const q = s => document.querySelector(s);
      const navs = [...document.querySelectorAll('.site-nav a')].map(a => a.textContent.trim());
      const html = document.documentElement;
      const hosts = ['wbCashChart','wbMultChart','wbRadar','wbRewardChart','wbSupply2Chart','wbSimChart'];
      const charts = {};
      hosts.forEach(id => { const e = document.getElementById(id); charts[id] = e ? { svg: !!e.querySelector('svg'), text: (e.textContent||'').slice(0,40) } : 'missing'; });
      return {
        nav: navs,
        navWidth: q('.site-nav') ? q('.site-nav').scrollWidth : 0,
        navClient: q('.site-nav') ? q('.site-nav').clientWidth : 0,
        docScroll: html.scrollWidth, win: window.innerWidth,
        charts,
        values: {
          cash: q('#wbCashValue') && q('#wbCashValue').textContent,
          cap: q('#wbCapValue') && q('#wbCapValue').textContent,
          principal: q('#wbPrincipal') && q('#wbPrincipal').textContent,
          value: q('#wbValue') && q('#wbValue').textContent,
          pnl: q('#wbPnl') && q('#wbPnl').textContent,
          btc: q('#wbBtc') && q('#wbBtc').textContent,
          lump: q('#wbLump') && q('#wbLump').textContent
        },
        jsonld: [...document.querySelectorAll('script[type="application/ld+json"]')].map(s => s.textContent.length)
      };
    }""")

    # 넘치는 요소 찾기 (가로 스크롤 원인)
    overflow = await page.evaluate("""() => {
      const w = window.innerWidth, bad = [];
      document.querySelectorAll('main *').forEach(e => {
        const r = e.getBoundingClientRect();
        if (r.width > 0 && r.right > w + 1.5) bad.push(e.tagName + '.' + (e.className||'').toString().slice(0,40) + ' right=' + Math.round(r.right));
      });
      return bad.slice(0, 12);
    }""")

    await page.screenshot(path=os.path.join(OUT, f"full_{tag}.png"), full_page=True)
    print(f"\n=== {path} @ {width} ===")
    print("nav", len(info["nav"]), info["nav"])
    print("nav scroll/client", info["navWidth"], info["navClient"])
    print("doc scroll/win", info["docScroll"], info["win"], "OK" if info["docScroll"] <= info["win"] else "OVERFLOW")
    print("charts", json.dumps(info["charts"], ensure_ascii=False))
    print("values", json.dumps(info["values"], ensure_ascii=False))
    print("jsonld blocks", info["jsonld"])
    print("overflow", overflow)
    print("console errors", errors)
    print("failed requests", failed)
    return info, errors, failed, overflow


async def main():
    httpd = serve.serve()
    mid = []
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(args=["--no-sandbox"], env=dict(os.environ))
            for path, width, tag in [("/why-bitcoin.html", 1440, "ko_1440"),
                                     ("/why-bitcoin.html", 390, "ko_390"),
                                     ("/why-bitcoin.html", 1024, "ko_1024"),
                                     ("/en/why-bitcoin.html", 1440, "en_1440"),
                                     ("/en/why-bitcoin.html", 390, "en_390")]:
                pg = await b.new_page()
                i, e, f, o = await check(pg, path, width, tag)
                if width == 1440:
                    mid = i
                await pg.close()
            await b.close()
    finally:
        httpd.shutdown()

    # JSON-LD 파싱 검증 (국문·영문)
    for doc in ("why-bitcoin.html", os.path.join("en", "why-bitcoin.html")):
        html = open(os.path.join(ROOT, doc), encoding="utf-8").read()
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
        for i, blk in enumerate(blocks):
            try:
                obj = json.loads(blk)
                print(f"JSON-LD {doc}#{i}: ok @type={obj.get('@type')}")
            except Exception as ex:
                print(f"JSON-LD {doc}#{i}: PARSE ERROR {ex}")


asyncio.run(main())
