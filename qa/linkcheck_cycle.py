"""핵심 페이지의 내부 링크·앵커 검사 (로컬 서버)."""
import asyncio, os, sys, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve
from playwright.async_api import async_playwright
PAGES=['/','/bottom.html','/peak.html','/halving.html','/en/','/en/bottom.html','/en/peak.html','/en/guides/','/guides/','/about.html','/en/about.html']
BASE='http://127.0.0.1:8899'
def status(path):
    try:
        with urllib.request.urlopen(BASE+path, timeout=10) as r: return r.status
    except urllib.error.HTTPError as e: return e.code
    except Exception as e: return str(e)
async def main():
    serve()
    bad=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox'])
        for path in PAGES:
            pg=await b.new_page()
            await pg.goto(BASE+path, wait_until='domcontentloaded')
            links=await pg.evaluate("()=>[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href'))")
            anchors=set(await pg.evaluate("()=>[...document.querySelectorAll('[id]')].map(e=>e.id)"))
            for h in sorted(set(links)):
                if not h.startswith('/') : continue
                base,_,frag=h.partition('#')
                if base in ('', path) :
                    if frag and frag not in anchors: bad.append((path,h,'anchor'))
                    continue
                st=status(base)
                if st!=200: bad.append((path,h,st))
            await pg.close()
        await b.close()
    print('broken', len(bad))
    for x in bad[:40]: print(' ', x)
asyncio.run(main())
