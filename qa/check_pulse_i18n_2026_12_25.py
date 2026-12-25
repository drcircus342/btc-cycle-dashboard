#!/usr/bin/env python3
"""시장 펄스 5개국어 확장 QA (2026-12-25).

정적 검사: 태그 밸런스, JSON-LD 파싱, hreflang 상호 연결, 내부 링크, 금칙어, 제휴 링크,
필수 수치·X 원문 URL 5건, 언어 전환 링크.
런타임(Playwright): 데스크톱 1280px · 모바일 390px 가로 스크롤 0px, 헤더 넘침,
인포그래픽 시각 확인용 스크린샷. 로컬 http 서버로 검사한다.
"""
import asyncio
import functools
import http.server
import json
import os
import re
import socketserver
import sys
import threading
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "qa", "pulse-i18n-2026-12-25")
os.makedirs(OUT, exist_ok=True)
BASE = "https://www.bitcyclelab.com"
LANGS = ["en", "de", "ja", "es", "zh"]
ALL = ["ko"] + LANGS
HREFLANG = {"ko": "ko", "en": "en", "de": "de", "ja": "ja", "es": "es", "zh": "zh-CN"}
PAGE = {"ko": "pulse.html", **{c: f"{c}/pulse.html" for c in LANGS}}
X_URLS = [
    "https://x.com/the_defi_report/status/2136009793835811038",
    "https://x.com/LimWiseman/status/2136207486801846670",
    "https://x.com/gaah_im/status/2136205302798147683",
    "https://x.com/CryptoAvengerUK/status/2136170681830097200",
    "https://x.com/JoeBitcoin_/status/2135893999483232573",
]
REQUIRED_NUMBERS = [
    "2026-12-25 07:00 KST", "2026-12-25 07:25 KST", "n=5",
    "20%", "40%", "63%", "37%", "$49,950", "$48,340", "+$19.82M", "−$293.9M",
    "+$58.65M", "−$39.21M", "−$350.9M", "−$1.98B", "7,430.93", "+0.71%",
    "3.4%", "85%", "~$2B", "17:00 KST", "$12B", "$60,000", "$48,300", "+$11,700",
    "$45K", "$50K", "$55K", "$60K", "+24%", "$48,380", "$49,500", "$50,000",
    "$46,500", "$47,000", "13", "54.2%", "54%", "−15.8%", "$3,400", "~$3,800",
    "$15,800", "~$17,100", "0.99", "MVRV 0.95", "$49.4K", "134", "−34%", "179",
    "−29%", "$47,003", "−2.03%", "$46,600", "$47,500", "$48,100", "$46,073",
    "$45,500", "2026-12-24", "2026-12-25",
]
FORBIDDEN = ["중소벤처", "기술평가", "kosmes", "KOSME", "진흥공단", "Korea SMEs",
             "Small and Medium", "Mittelstand", "中小企業", "中小企业", "pymes",
             "coupang", "쿠팡", "ledger.com", "trezor", "bithumb", "빗썸",
             "QMEYU03F57", "2235e2f8018b", "sponsored", "affiliate", "제휴",
             "adsbygoogle", "pagead2"]
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
        "param", "source", "track", "wbr", "circle", "path", "rect", "line", "polyline",
        "polygon", "stop", "use", "ellipse"}


class Balance(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.errors = []
        self.ids = []
        self.links = []
        self.imgs = []
        self.hreflangs = []
        self.canonical = None
        self.lang_switch = []
        self.in_lang_switch = 0
        self.scripts = []
        self._script = None
        self._title = False
        self.nav_links = []
        self.in_nav = 0
        self.title = ""
        self.in_head = False
        self.head_althref = []
        self.metas = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.append(a["id"])
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        if tag == "link" and a.get("rel") == "alternate" and a.get("hreflang"):
            self.head_althref.append((a.get("hreflang"), a.get("href")))
        if tag == "meta" and a.get("name") and a.get("content") is not None:
            self.metas.setdefault(a["name"], a["content"])
        if tag == "a":
            self.links.append(a)
            if self.in_lang_switch:
                self.lang_switch.append(a)
            if self.in_nav:
                self.nav_links.append(a)
        if tag == "div" and "lang-switch" in (a.get("class") or ""):
            self.in_lang_switch += 1
        if tag == "nav" and "site-nav" in (a.get("class") or ""):
            self.in_nav += 1
        if tag == "img":
            self.imgs.append(a)
        if tag == "script":
            self._script = {"type": a.get("type", ""), "text": ""}
        if tag == "title":
            self._title = True
        if tag in VOID or tag == "source":
            return
        self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.append(a["id"])

    def handle_endtag(self, tag):
        if tag == "script" and self._script is not None:
            self.scripts.append(self._script)
            self._script = None
        if tag == "title":
            self._title = False
        if tag == "div" and self.in_lang_switch:
            self.in_lang_switch -= 1
        if tag == "nav" and self.in_nav:
            self.in_nav -= 1
        if tag in VOID:
            return
        if not self.stack:
            self.errors.append(f"unexpected </{tag}>")
            return
        if self.stack[-1] == tag:
            self.stack.pop()
        else:
            # 찾을 때까지 위에서부터 pop (구조 오류 기록)
            if tag in self.stack:
                while self.stack and self.stack[-1] != tag:
                    self.errors.append(f"unclosed <{self.stack.pop()}> before </{tag}>")
                self.stack.pop()
            else:
                self.errors.append(f"stray </{tag}>")

    def handle_data(self, data):
        if self._script is not None:
            self._script["text"] += data
        if self._title:
            self.title += data


def static_checks():
    problems = []
    summary = {}
    for code in ALL:
        p = os.path.join(ROOT, PAGE[code])
        s = open(p, encoding="utf-8").read()
        bp = Balance()
        bp.feed(s)
        bp.close()
        url = f"{BASE}/" + ("" if code == "ko" else f"{code}/") + "pulse.html"
        # 태그 밸런스
        if bp.stack:
            problems.append(f"{code}: unclosed tags {bp.stack[:10]}")
        if bp.errors:
            problems.append(f"{code}: tag errors {bp.errors[:10]}")
        if bp.canonical != url:
            problems.append(f"{code}: canonical {bp.canonical} != {url}")
        # JSON-LD
        lds = [sc for sc in bp.scripts if "ld+json" in sc["type"]]
        types = []
        if len(lds) != 1:
            problems.append(f"{code}: ld+json count {len(lds)}")
        else:
            try:
                j = json.loads(lds[0]["text"])
                types = [g.get("@type") for g in j.get("@graph", [])]
                need = {"WebSite", "Article", "BreadcrumbList", "FAQPage"}
                if set(types) != need:
                    problems.append(f"{code}: JSON-LD types {types}")
                faq = [g for g in j["@graph"] if g["@type"] == "FAQPage"][0]
                if len(faq["mainEntity"]) != 4:
                    problems.append(f"{code}: FAQ count {len(faq['mainEntity'])}")
            except Exception as e:  # noqa: BLE001
                problems.append(f"{code}: JSON-LD parse error {e}")
        # hreflang 상호 연결
        want = {HREFLANG[c]: f"{BASE}/" + ("" if c == "ko" else f"{c}/") + "pulse.html" for c in ALL}
        want["x-default"] = f"{BASE}/pulse.html"
        got = dict(bp.head_althref)
        if got != want:
            problems.append(f"{code}: hreflang mismatch got={got}")
        # 언어 전환 버튼
        sw = {a.get("hreflang"): a.get("href") for a in bp.lang_switch}
        want_sw = {HREFLANG[c]: f"{BASE}/" + ("" if c == "ko" else f"{c}/") + "pulse.html" for c in ALL}
        if sw != want_sw:
            problems.append(f"{code}: lang-switch mismatch got={sw}")
        active = [a for a in bp.lang_switch if a.get("aria-current") == "true"]
        if len(active) != 1 or active[0].get("hreflang") != HREFLANG[code]:
            problems.append(f"{code}: lang-switch active wrong {[a.get('hreflang') for a in active]}")
        # nav
        nav_hrefs = [a.get("href") for a in bp.nav_links]
        want_nav = "/pulse.html" if code == "ko" else f"/{code}/pulse.html"
        if want_nav not in nav_hrefs:
            problems.append(f"{code}: nav pulse link missing {nav_hrefs}")
        # X 원문 URL 5건
        hrefs = [a.get("href") for a in bp.links if a.get("href")]
        for xu in X_URLS:
            if hrefs.count(xu) != 1:
                problems.append(f"{code}: X url count {hrefs.count(xu)} for {xu}")
        xs = sorted(set(h for h in hrefs if h.startswith("https://x.com/")))
        if xs != sorted(X_URLS):
            problems.append(f"{code}: unexpected X urls {xs}")
        # 외부 링크는 X 5건만 허용 (canonical/hreflang은 link 태그)
        ext = [h for h in hrefs if h.startswith("http") and not h.startswith("https://x.com/")
               and not h.startswith("https://www.bitcyclelab.com/")]
        if ext:
            problems.append(f"{code}: external links {ext[:5]}")
        # 내부 링크 존재 확인
        broken = []
        missing_anchor = []
        for h in hrefs:
            if h.startswith(("http", "mailto:", "#")):
                if h.startswith("#") and h[1:] and h[1:] not in bp.ids:
                    missing_anchor.append(h)
                continue
            path, _, frag = h.partition("#")
            if path.startswith("/"):
                fp = os.path.join(ROOT, path.lstrip("/"))
            else:
                fp = os.path.normpath(os.path.join(os.path.dirname(p), path))
            if not os.path.exists(fp):
                broken.append(h)
                continue
            if frag and frag not in bp.ids and fp != p:
                # 다른 페이지 앵커는 대상 파일 id 로 확인
                try:
                    t = open(fp, encoding="utf-8").read() if os.path.isfile(fp) else ""
                    if f'id="{frag}"' not in t:
                        missing_anchor.append(h)
                except Exception:  # noqa: BLE001
                    pass
        if broken:
            problems.append(f"{code}: broken internal links {broken[:8]}")
        if missing_anchor:
            problems.append(f"{code}: missing anchors {missing_anchor[:8]}")
        # 금칙어
        low = s.lower()
        hits = [w for w in FORBIDDEN if w.lower() in low]
        if hits:
            problems.append(f"{code}: forbidden terms {hits}")
        # 제휴/광고 링크
        if "ad-slot" in s and not re.search(r'<div class="ad-slot" aria-hidden="true"></div>', s):
            problems.append(f"{code}: ad-slot not empty")
        # 필수 수치 (ko 는 기존 본문 그대로이므로 별도 기준: 서브셋)
        missing_num = [n for n in REQUIRED_NUMBERS if n not in s]
        if code != "ko" and missing_num:
            problems.append(f"{code}: missing numbers {missing_num}")
        # 외국어 페이지 HTML 인포그래픽
        if code != "ko":
            for sel in ('class="pulse-infog"', 'is-call', 'is-put', '$48,300', '$60,000',
                        '+$11,700', 'pulse-infog-checks'):
                if sel not in s:
                    problems.append(f"{code}: infographic part missing {sel}")
            if "pulse-options-expiry-20261225" in s:
                problems.append(f"{code}: Korean PNG referenced")
        # title/description 길이
        desc = bp.metas.get("description", "")
        summary[code] = dict(title_len=len(bp.title), desc_len=len(desc), nav=len(bp.nav_links),
                             langs=len(bp.lang_switch), ids=len(bp.ids), links=len(hrefs))
        print(f"{code}: title {len(bp.title)}자 | desc {len(desc)}자 | nav {len(bp.nav_links)}개 | "
              f"lang-switch {len(bp.lang_switch)}개 | JSON-LD {types}")
    return problems, summary


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve():
    handler = functools.partial(Quiet, directory=ROOT)
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, httpd.server_address[1]


async def runtime_checks():
    os.environ.setdefault("LD_LIBRARY_PATH", "/workspace/.libs/all")
    from playwright.async_api import async_playwright  # noqa: E402
    httpd, port = serve()
    base = f"http://127.0.0.1:{port}"
    problems = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=["--no-sandbox"])
        for code in ALL:
            path = "/" + PAGE[code]
            for width in (1280, 390):
                pg = await browser.new_page(viewport={"width": width, "height": 900})
                errs = []
                pg.on("console", lambda m: errs.append(m.text) if (m.type == "error" and "404" not in m.text) else None)
                pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
                pg.on("response", lambda r: errs.append(f"{r.status} {r.url}") if (r.status >= 400 and "/_vercel/" not in r.url) else None)
                await pg.goto(base + path, wait_until="load", timeout=60000)
                await pg.wait_for_timeout(1200)
                info = await pg.evaluate("""() => {
                  const de = document.documentElement;
                  const header = document.querySelector('.header-inner');
                  const nav = document.querySelector('.site-nav');
                  const navAs = [...document.querySelectorAll('.site-nav a')];
                  const tops = navAs.map(a => Math.round(a.getBoundingClientRect().top));
                  const navRows = new Set(tops).size;
                  const navRight = nav ? Math.max(...navAs.map(a => a.getBoundingClientRect().right)) : 0;
                  const sw = document.querySelector('.lang-switch');
                  const infog = document.querySelector('.pulse-infog');
                  let infogOverflow = 0, infogW = 0;
                  if (infog) {
                    const r = infog.getBoundingClientRect();
                    infogW = Math.round(r.width);
                    infogOverflow = Math.max(infog.scrollWidth - infog.clientWidth, 0);
                    for (const el of infog.querySelectorAll('*')) {
                      const rr = el.getBoundingClientRect();
                      const er = r.right;
                      if (rr.right > er + 1.5) infogOverflow = Math.max(infogOverflow, Math.round(rr.right - er));
                    }
                  }
                  const bars = [...document.querySelectorAll('.pulse-infog-bar span')].map(s => s.getBoundingClientRect().width);
                  const fig = document.querySelector('.pulse-figure');
                  return {
                    docW: de.scrollWidth, winW: innerWidth,
                    headerOverflow: header ? Math.max(header.scrollWidth - header.clientWidth, 0) : 0,
                    navRight: Math.round(navRight), swRight: sw ? Math.round(sw.getBoundingClientRect().right) : 0,
                    navRows, navVisible: nav ? getComputedStyle(nav).display : 'none',
                    infog: !!infog, infogOverflow, infogW,
                    bars: bars.map(b => Math.round(b)),
                    figW: fig ? Math.round(fig.getBoundingClientRect().width) : 0,
                    h1: document.querySelector('h1') ? document.querySelector('h1').innerText : '',
                    title: document.title,
                  };
                }""")
                overflow = info["docW"] - info["winW"]
                tag = f"{code}_{width}"
                print(f"\n=== {path} @ {width} ===")
                print(f" scroll overflow {overflow}px | headerOverflow {info['headerOverflow']}px | navRows {info['navRows']} | infogW {info['infogW']} | infogOverflow {info['infogOverflow']} | bars {info['bars']}")
                if overflow > 0:
                    problems.append(f"{path}@{width}: horizontal overflow {overflow}px")
                if info["headerOverflow"] > 0:
                    problems.append(f"{path}@{width}: header overflow {info['headerOverflow']}px")
                if width >= 961 and info["navRows"] > 1:
                    problems.append(f"{path}@{width}: nav wrapped into {info['navRows']} rows")
                if info["infogOverflow"] > 1:
                    problems.append(f"{path}@{width}: infographic overflow {info['infogOverflow']}px")
                if errs:
                    problems.append(f"{path}@{width}: console/response errors {errs[:5]}")
                # 스크린샷: 인포그래픽 섹션 + 전체 상단
                if width == 1280:
                    fig = await pg.query_selector("#easy-picture .pulse-figure")
                    if fig:
                        await fig.scroll_into_view_if_needed()
                        await pg.wait_for_timeout(400)
                        await fig.screenshot(path=os.path.join(OUT, f"infog_{code}_1280.png"))
                    sec = await pg.query_selector("#easy-picture")
                    if sec:
                        await sec.screenshot(path=os.path.join(OUT, f"easy_{code}_1280.png"))
                    await pg.evaluate("window.scrollTo(0,0)")
                    await pg.wait_for_timeout(200)
                    await pg.screenshot(path=os.path.join(OUT, f"top_{code}_1280.png"))
                else:
                    sec = await pg.query_selector("#easy-picture")
                    if sec:
                        await sec.scroll_into_view_if_needed()
                        await pg.wait_for_timeout(400)
                        await sec.screenshot(path=os.path.join(OUT, f"easy_{code}_390.png"))
                await pg.close()

        # 헤더 넘침 추가 폭 점검 (6개국어)
        print("\n=== header widths (all pages) ===")
        for code in ALL:
            pg = await browser.new_page(viewport={"width": 1280, "height": 800})
            await pg.goto(base + "/" + PAGE[code], wait_until="load")
            row = []
            for w in (1920, 1600, 1440, 1366, 1280, 1200, 1130, 1101, 1100, 1000, 961):
                await pg.set_viewport_size({"width": w, "height": 800})
                await pg.wait_for_timeout(120)
                r = await pg.evaluate("""() => {
                  const h = document.querySelector('.header-inner');
                  const nav = document.querySelector('.site-nav');
                  const as = [...document.querySelectorAll('.site-nav a')];
                  const rows = new Set(as.map(a => Math.round(a.getBoundingClientRect().top))).size;
                  return {ov: Math.max(h.scrollWidth - h.clientWidth, 0), rows,
                          doc: Math.max(document.documentElement.scrollWidth - innerWidth, 0)};
                }""")
                row.append(f"{w}:ov{r['ov']}/r{r['rows']}/doc{r['doc']}")
                if r["ov"] > 0 or r["rows"] > 1 or r["doc"] > 0:
                    problems.append(f"{code} header @{w}: ov={r['ov']} rows={r['rows']} doc={r['doc']}")
            print(f" {code}: " + " ".join(row))
            await pg.close()

        await browser.close()
    httpd.shutdown()
    return problems


def main():
    problems, summary = static_checks()
    problems += asyncio.run(runtime_checks())
    print("\n================ RESULT ================")
    if problems:
        print(f"FAIL — {len(problems)} problems")
        for x in problems:
            print(" -", x)
        sys.exit(1)
    print("PASS — 0 problems")


if __name__ == "__main__":
    main()
