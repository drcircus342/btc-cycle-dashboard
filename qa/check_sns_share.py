"""Headless check for the SNS share bar (인스타 1:1 · 가로형 · 스레드 · 페이스북).

Local static server + Chromium. For every tool page (Korean and /en/):
  · collects pageerror / console errors
  · counts horizontal overflow at 1440px and 390px
  · confirms the share bar rendered with its six buttons inside the viewport
  · generates the 1080×1080 and 1200×630 PNGs through window.BTCSns and reports bytes
Samples for home / strategies / halving go to qa/sns/ (gitignored).

    python3 qa/check_sns_share.py                       # local
    BASE_URL=https://www.bitcyclelab.com python3 qa/check_sns_share.py   # live
"""
import asyncio
import base64
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve  # noqa: E402

from playwright.async_api import async_playwright  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIVE = os.environ.get("BASE_URL")  # set to https://www.bitcyclelab.com to audit the deployment
OUT = os.path.join(ROOT, "qa", "sns")

PAGES = [
    ("/", "bottom"),
    ("/peak.html", "peak"),
    ("/halving.html", "halving"),
    ("/strategies.html", "strategies"),
    ("/cashflow.html", "cashflow"),
    ("/altcoins.html", "altcoins"),
]
VIEWPORTS = [(1440, 900), (390, 844)]
SAMPLES = {"/", "/en/", "/peak.html", "/en/peak.html",
           "/halving.html", "/en/halving.html", "/strategies.html", "/en/strategies.html",
           "/cashflow.html", "/en/cashflow.html", "/altcoins.html", "/en/altcoins.html"}


async def wait_ready(pg, kind, timeout=35000):
    try:
        await pg.wait_for_function(
            "k => !!(window.BTCSns && window.BTCSns.card(k))", arg=kind, timeout=timeout
        )
        return True
    except Exception:
        return False


async def shoot(pg, path, url, kind, tag):
    info = await pg.evaluate(
        """(kind) => {
          const bar = document.querySelector('[data-sns="' + kind + '"]');
          const btns = bar ? [...bar.querySelectorAll('button[data-act]')] : [];
          const vw = window.innerWidth;
          const outside = btns.filter(b => {
            const r = b.getBoundingClientRect();
            return r.width > 0 && (r.right > vw + 0.5 || r.left < -0.5);
          }).length;
          const note = bar ? bar.querySelector('.sns-share-note') : null;
          const card = window.BTCSns ? window.BTCSns.card(kind) : null;
          return {
            bar: !!bar,
            buttons: btns.length,
            labels: btns.map(b => b.textContent.trim()),
            outside: outside,
            barWidth: bar ? Math.round(bar.getBoundingClientRect().width) : 0,
            note: note ? note.textContent.trim() : '',
            hasCard: !!card,
            main: card ? card.main : '',
            band: card ? card.band : '',
            head: card && card.head ? card.head : '',
            detail: card && card.detail ? card.detail : '',
            rows: card ? card.rows.map(r => r.label + '=' + r.value).join(' | ') : ''
          };
        }""",
        kind,
    )
    pngs = {}
    for mode in ("square", "wide"):
        data = await pg.evaluate(
            """([k, m]) => {
              try { return window.BTCSns ? window.BTCSns.png(k, m) : null; } catch (e) { return 'ERR:' + e.message; }
            }""",
            [kind, mode],
        )
        if isinstance(data, str) and data.startswith("data:image/png;base64,"):
            raw = base64.b64decode(data.split(",", 1)[1])
            pngs[mode] = len(raw)
            if tag and url in SAMPLES:
                os.makedirs(OUT, exist_ok=True)
                prefix = "en-" if url.startswith("/en/") else "ko-"
                name = prefix + kind + "-" + ("1080x1080" if mode == "square" else "1200x630") + ".png"
                with open(os.path.join(OUT, name), "wb") as fh:
                    fh.write(raw)
        else:
            pngs[mode] = data if isinstance(data, str) else 0
    overflow = await pg.evaluate(
        "() => Math.max(0, document.documentElement.scrollWidth - window.innerWidth)"
    )
    wide = []
    if overflow > 0:
        wide = await pg.evaluate(
            """() => {
              const w = window.innerWidth, out = [];
              document.querySelectorAll('body *').forEach(el => {
                const r = el.getBoundingClientRect();
                if (r.width > 0 && r.right > w + 1 && !el.closest('.table-wrap'))
                  out.push(el.tagName + '.' + String(el.className).slice(0, 28) + ' right=' + Math.round(r.right) + ' w=' + Math.round(r.width));
              });
              return out.slice(0, 6);
            }"""
        )
    caption = await pg.evaluate("k => window.BTCSns ? window.BTCSns.caption(k) : ''", kind)
    return {"info": info, "pngs": pngs, "overflow": overflow, "caption": caption, "wide": wide}


async def main():
    global OUT
    base = LIVE or "http://127.0.0.1:8899"
    if not LIVE:
        serve()
    else:
        OUT = os.path.join(ROOT, "qa", "sns-live")
    rows = []
    problems = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=["--no-sandbox"])
        for path, kind in PAGES:
            for url in (path, "/en" + (path if path != "/" else "/")):
                for w, h in VIEWPORTS:
                    pg = await browser.new_page(viewport={"width": w, "height": h})
                    errors = []
                    pg.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))
                    pg.on(
                        "console",
                        lambda m: errors.append("console: " + m.text) if m.type == "error" else None,
                    )
                    await pg.goto(base + url, wait_until="load", timeout=60000)
                    ready = await wait_ready(pg, kind)
                    await pg.wait_for_timeout(600)
                    res = await shoot(pg, path, url, kind, tag=(w == 1440))
                    js_errors = [e for e in errors if not e.startswith("console: Failed to load resource")]
                    net_fail = len(errors) - len(js_errors)
                    row = {
                        "url": url,
                        "width": w,
                        "ready": ready,
                        "overflow": res["overflow"],
                        "buttons": res["info"]["buttons"],
                        "outside": res["info"]["outside"],
                        "square": res["pngs"]["square"],
                        "wide": res["pngs"]["wide"],
                        "main": res["info"]["main"],
                        "js_errors": [e for e in js_errors if "CORS policy" not in e],
                        "net_fail": net_fail,
                    }
                    rows.append(row)
                    if not ready:
                        problems.append((url, w, "card not ready"))
                    if res["overflow"] > 0:
                        problems.append((url, w, "horizontal overflow %dpx: %s"
                                         % (res["overflow"], " | ".join(res["wide"]))))
                    js_errors = [e for e in js_errors if "CORS policy" not in e]
                    if res["info"]["buttons"] != 6:
                        problems.append((url, w, "buttons=%d" % res["info"]["buttons"]))
                    if res["info"]["outside"]:
                        problems.append((url, w, "%d buttons outside viewport" % res["info"]["outside"]))
                    for mode in ("square", "wide"):
                        v = res["pngs"][mode]
                        if not isinstance(v, int) or v < 5000:
                            problems.append((url, w, "%s png bytes=%s" % (mode, v)))
                    if js_errors:
                        problems.append((url, w, "js errors: " + "; ".join(js_errors[:3])))
                    if w == 1440:
                        print(json.dumps({k: v for k, v in res["info"].items() if k != "labels"},
                                         ensure_ascii=False))
                        print("   caption:", res["caption"].replace("\n", " / "))
                    elif url in ("/", "/en/"):
                        shot = os.path.join(OUT, ("en-" if url.startswith("/en/") else "ko-") + "bar-390.png")
                        os.makedirs(OUT, exist_ok=True)
                        bar = await pg.query_selector('.sns-share')
                        if bar:
                            await bar.screenshot(path=shot)
                            print("   mobile bar ->", shot)
                    await pg.close()
        await browser.close()

    print("\n=== summary ===")
    for r in rows:
        print("%-22s %4dpx ready=%s overflow=%s btns=%d out=%d sq=%s wide=%s main=%s jsErr=%d netFail=%d"
              % (r["url"], r["width"], r["ready"], r["overflow"], r["buttons"], r["outside"],
                 r["square"], r["wide"], r["main"], len(r["js_errors"]), r["net_fail"]))
    print("\n=== problems (%d) ===" % len(problems))
    for p_ in problems:
        print(" -", p_)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
