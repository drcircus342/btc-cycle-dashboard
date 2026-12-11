"""내비게이션 11개 항목 검증(로컬) — 줄바꿈·겹침·가로 스크롤."""
import asyncio, os, sys
os.environ.setdefault("LD_LIBRARY_PATH", "/workspace/.libs/all")
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import serve

PAGES = ["/", "/bottom.html", "/peak.html", "/halving.html", "/strategies.html", "/altcoins.html",
         "/cashflow.html", "/why-bitcoin.html", "/about.html", "/404.html", "/guides/",
         "/guides/dca-vs-lump-sum.html", "/en/", "/en/cashflow.html", "/en/why-bitcoin.html",
         "/en/guides/", "/en/about.html", "/en/terms.html"]
WIDTHS = (1440, 900)


async def main():
    httpd = serve.serve()
    bad = 0
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(args=["--no-sandbox"], env=dict(os.environ))
            pg = await b.new_page()
            for w in WIDTHS:
                for path in PAGES:
                    await pg.set_viewport_size({"width": w, "height": 800})
                    await pg.goto("http://localhost:8899" + path, wait_until="domcontentloaded")
                    await pg.wait_for_timeout(250)
                    r = await pg.evaluate("""() => {
                      const links=[...document.querySelectorAll('.site-nav a')];
                      const rows=new Set(links.map(a=>Math.round(a.getBoundingClientRect().top))).size;
                      const last=links.length?links[links.length-1].getBoundingClientRect():null;
                      const lang=document.querySelector('.lang-switch');
                      const langR=lang?lang.getBoundingClientRect():null;
                      const brand=document.querySelector('.brand').getBoundingClientRect();
                      return {n:links.length, rows, over: last? last.right > innerWidth-2 : false,
                              overlapLang: langR? last.right > langR.left : false,
                              brandGap: Math.round((links.length? links[0].getBoundingClientRect().left:0) - brand.right),
                              doc: document.documentElement.scrollWidth, win: innerWidth,
                              has: links.some(a => /why-bitcoin/.test(a.getAttribute('href')||''))};
                    }""")
                    flag = ""
                    if r["n"] < 9 or not r["has"] or r["doc"] > r["win"] or r["rows"] > 1 or r["over"] or r["overlapLang"]:
                        flag = "  <-- CHECK"
                        bad += 1
                    print(f"{w} {path:32s} links={r['n']} rows={r['rows']} brandGap={r['brandGap']:4d} doc={r['doc']}>{r['win']}{flag}")
            await b.close()
    finally:
        httpd.shutdown()
    print("issues:", bad)


asyncio.run(main())
