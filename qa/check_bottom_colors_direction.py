"""저점 유사도 점수판 색 방향 QA — 0=빨강 · 100=녹색 (한·영).

로컬 정적 서버 + Chromium. 확인 항목:
  · 배지·result-label·게이지 aria-label 문구가 0=빨강 → 100=녹색인지
  · .bs-meter 그라데이션의 첫/끝 색
  · 점수 숫자·판정 배지·핀 색, 구간 목록 첫/끝 색, 지표 막대 색
  · JS 오류·가로 넘침, 데스크톱/모바일 스크린샷
  · 공유 카드 PNG(1080×1080 / 1200×630)를 qa/sns/에 저장

    python3 qa/check_bottom_colors_direction.py
"""
import asyncio
import base64
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve, PORT  # noqa: E402

from playwright.async_api import async_playwright  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "qa", "sns")
SHOTS = "/workspace/qa/bottom-colors"
BASE = os.environ.get("BASE_URL", f"http://127.0.0.1:{PORT}")

PROBE = """() => {
  const cs = el => el ? getComputedStyle(el) : null;
  const num = document.getElementById('bsScore');
  const pin = document.getElementById('bsPin');
  const meter = document.querySelector('.bs-meter');
  const bands = [...document.querySelectorAll('#bsBands .bs-band i')].map(i => getComputedStyle(i).backgroundColor);
  const dots = [...document.querySelectorAll('.bs-scale i')].map(i => i.className + '=' + getComputedStyle(i).backgroundColor);
  const track = [...document.querySelectorAll('.bs-ind-track > i')].map(i => ({
    w: i.style.width, bg: getComputedStyle(i).backgroundColor }));
  const txt = id => { const e = document.getElementById(id); return e ? e.textContent.trim() : null; };
  return {
    badge: document.querySelector('#bottom-score .badge') ? document.querySelector('#bottom-score .badge').textContent.trim() : null,
    label: document.querySelector('#bottom-score .result-label') ? document.querySelector('#bottom-score .result-label').textContent.trim() : null,
    aria: meter ? meter.getAttribute('aria-label') : null,
    intro: document.querySelector('#bottom-score .section-head p') ? document.querySelector('#bottom-score .section-head p').textContent.trim() : null,
    score: txt('bsScore'), scoreColor: cs(num) ? cs(num).color : null,
    verdict: txt('bsVerdict'), verdictColor: document.querySelector('#bsVerdict') ? getComputedStyle(document.querySelector('#bsVerdict')).color : null,
    pinColor: pin ? getComputedStyle(pin).backgroundColor : null,
    meterBg: meter ? getComputedStyle(meter).backgroundImage : null,
    bands, dots, track,
    bandNames: [...document.querySelectorAll('#bsBands .bs-band')].map(b => b.textContent.trim()),
    scale: [...document.querySelectorAll('.bs-scale span')].map(s => s.textContent.trim())
  };
}"""


async def run():
    if not os.environ.get("BASE_URL"):
        serve()
    rows = []
    problems = []
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(SHOTS, exist_ok=True)
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=["--no-sandbox"])
        for url in ("/", "/en/"):
            for w, h, tag in ((1440, 1000, "desk"), (390, 844, "mobile")):
                pg = await browser.new_page(viewport={"width": w, "height": h})
                errs = []
                pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
                pg.on("console", lambda m: errs.append("console: " + m.text) if m.type == "error" else None)
                await pg.goto(BASE + url, wait_until="load", timeout=60000)
                await pg.wait_for_timeout(2500)
                data = await pg.evaluate(PROBE)
                overflow = await pg.evaluate("() => Math.max(0, document.documentElement.scrollWidth - window.innerWidth)")
                js = [e for e in errs if not e.startswith("console: Failed to load resource")
                      and "CORS" not in e and "net::ERR" not in e]
                name = ("en-" if url.startswith("/en/") else "ko-") + "bottom-" + tag + ".png"
                card = pg.locator("#bottom-score .bs-score-card")
                try:
                    await card.screenshot(path=os.path.join(SHOTS, name))
                except Exception as exc:
                    problems.append(f"{url} {w}: screenshot failed {exc}")
                # 공유 카드 PNG
                pngs = {}
                for mode in ("square", "wide"):
                    try:
                        await pg.wait_for_function("() => !!(window.BTCSns && window.BTCSns.card('bottom'))", timeout=30000)
                    except Exception:
                        pass
                    raw = await pg.evaluate("m => window.BTCSns ? window.BTCSns.png('bottom', m) : null", mode)
                    if isinstance(raw, str) and raw.startswith("data:image/png;base64,"):
                        blob = base64.b64decode(raw.split(",", 1)[1])
                        pngs[mode] = len(blob)
                        fn = ("en-" if url.startswith("/en/") else "ko-") + "bottom-" + \
                             ("1080x1080" if mode == "square" else "1200x630") + ".png"
                        if tag == "desk":
                            with open(os.path.join(OUT, fn), "wb") as fh:
                                fh.write(blob)
                    else:
                        pngs[mode] = raw
                rows.append({"url": url, "w": w, **data, "overflow": overflow,
                             "js": js, "pngs": pngs})
                await pg.close()
        await browser.close()

    with open(os.path.join(SHOTS, "bottom-colors.json"), "w", encoding="utf-8") as fh:
        json.dump(rows, fh, ensure_ascii=False, indent=1)

    for r in rows:
        print(f"\n=== {r['url']} @{r['w']} ===")
        print("badge:", r["badge"])
        print("label:", r["label"])
        print("aria :", r["aria"])
        print("intro:", r["intro"])
        print("score:", r["score"], r["scoreColor"], "| verdict:", r["verdict"], r["verdictColor"], "| pin:", r["pinColor"])
        print("meter:", (r["meterBg"] or "")[:150])
        print("bands:", r["bands"])
        print("dots :", r["dots"])
        print("scale:", r["scale"])
        print("track:", [t["w"] + " " + t["bg"] for t in r["track"]])
        print("png  :", r["pngs"], "| overflow:", r["overflow"], "| js:", r["js"])

    for r in rows:
        if r["overflow"] > 0:
            problems.append(f"{r['url']} @{r['w']}: overflow {r['overflow']}px")
        if r["js"]:
            problems.append(f"{r['url']} @{r['w']}: {r['js'][:2]}")
    print("\nPROBLEMS:", problems or "none")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(asyncio.run(run()))
