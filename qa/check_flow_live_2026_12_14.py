"""#market-flow 라이브 검증 — https://www.bitcyclelab.com (한·영·독·일·스 · 1440/390).

로컬 점검(qa/check_flow_2026_12_14.py)과 같은 항목을 배포본에서 다시 확인한다.
스크린샷: /workspace/downloads/flow-live/<lang>_<view>.png
"""
import asyncio
import os
import sys

from playwright.async_api import async_playwright  # noqa: E402

BASE = "https://www.bitcyclelab.com"
OUT = "/workspace/downloads/flow-live"
PAGES = [("/", "ko"), ("/en/", "en"), ("/de/", "de"), ("/ja/", "ja"), ("/es/", "es")]
VIEWS = [(1440, 900, "1440"), (390, 844, "390")]

PROBE = """() => {
  const sec = document.getElementById('market-flow');
  if (!sec) return { missing: true };
  const cards = [...sec.querySelectorAll('.flow-card')];
  return {
    rows: cards.map(c => {
      const q = (s) => { const e = c.querySelector(s); return e ? e.textContent.trim() : null; };
      const svg = c.querySelector('.flow-chart svg');
      return { id: c.id, val: q('.flow-val'), delta: q('.flow-delta'), tag: q('.flow-tag'),
               prev: q('.flow-prev'), note: q('.flow-note'), foot: q('.flow-foot'),
               bars: svg ? svg.querySelectorAll('rect.flow-bar').length : 0,
               live: (() => { const e = c.querySelector('.flow-live'); return e ? !e.hidden : null; })(),
               w: Math.round(c.getBoundingClientRect().width) };
    }),
    cols: getComputedStyle(sec.querySelector('.flow-grid')).gridTemplateColumns.split(' ').length,
    asOf: (document.getElementById('flowAsOf') || {}).textContent,
    overflowX: document.documentElement.scrollWidth > window.innerWidth + 1
  };
}"""

NOISE = ("coingecko", "googletagmanager", "google-analytics", "alternative.me", "ERR_FAILED",
         "404 (File not found)", "insights/script")


async def main():
    os.makedirs(OUT, exist_ok=True)
    problems = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        for path, lang in PAGES:
            for w, h, tag in VIEWS:
                pg = await b.new_page(viewport={"width": w, "height": h})
                msgs = []
                pg.on("console", lambda m: msgs.append(("console", m.text)) if m.type == "error" else None)
                pg.on("pageerror", lambda e: msgs.append(("pageerror", str(e))))
                pg.on("response", lambda r: msgs.append(("http", "%s %s" % (r.status, r.url)))
                      if r.status >= 400 and "flow" not in r.url else None)
                await pg.goto(BASE + path, wait_until="networkidle")
                await pg.wait_for_timeout(2500)
                info = await pg.evaluate(PROBE)
                print("\n=== %s (%s) @%s cols=%s overflowX=%s" % (path, lang, tag, info.get("cols"), info.get("overflowX")))
                if info.get("missing"):
                    problems.append((lang, tag, "no #market-flow"))
                    print("   !! section missing")
                    await pg.close()
                    continue
                for r in info["rows"]:
                    print("   %-14s %-10s %-24s bars=%2d live=%s" % (r["id"], r["val"], r["tag"], r["bars"], r["live"]))
                    print("      %s | %s" % (r["delta"], r["prev"]))
                print("   asOf:", info["asOf"])
                for r in info["rows"]:
                    for key in ("val", "delta", "tag", "prev", "note", "foot"):
                        if not r[key]:
                            problems.append((lang, tag, "%s %s empty" % (r["id"], key)))
                    if r["bars"] != 30:
                        problems.append((lang, tag, "%s bars=%s" % (r["id"], r["bars"])))
                want = 3 if w >= 1000 else 1
                if info["cols"] != want:
                    problems.append((lang, tag, "cols=%s want %s" % (info["cols"], want)))
                if info["overflowX"]:
                    problems.append((lang, tag, "overflowX"))
                await pg.locator("#market-flow").screenshot(path=os.path.join(OUT, "%s_%s.png" % (lang, tag)))
                for t, m in msgs:
                    if any(n in m for n in NOISE):
                        continue
                    problems.append((lang, tag, t, m[:140]))
                    print("   !!", t, m[:140])
                await pg.close()
        await b.close()
    print("\nPROBLEMS:", len(problems))
    for pr in problems:
        print("  ", pr)


asyncio.run(main())
