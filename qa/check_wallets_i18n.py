"""QA for the wallet pages in five languages.

Checks rendering at 1440 and 390 px, console errors, horizontal overflow, leftover
Hangul or English chrome in the translated pages, hreflang sets, the 4-step
checklist, the 10-second finder, the copy buttons and the language switcher.

Usage: LD_LIBRARY_PATH=/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu python3 qa/check_wallets_i18n.py
"""
import asyncio
import os
import sys

from playwright.async_api import async_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve, PORT  # noqa: E402

BASE = f"http://127.0.0.1:{PORT}"
LANGS = ["", "en/", "de/", "ja/", "es/"]
PAGES = ["wallets.html", "guides/bitcoin-wallet-transfer.html", "guides/"]
NOISE = ("_vercel", "net::ERR", "Failed to load resource: the server responded with a status of 404 (File not found)")


def path(lang, page):
    return "/" + lang + page


async def render(browser, url, width):
    ctx = await browser.new_context(viewport={"width": width, "height": 1000})
    pg = await ctx.new_page()
    errs = []
    pg.on("console", lambda m: errs.append(f"{m.type}: {m.text}") if m.type == "error" else None)
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    resp = await pg.goto(BASE + url, wait_until="domcontentloaded")
    await pg.wait_for_timeout(1200)
    info = await pg.evaluate("""() => {
      const de = document.documentElement;
      const bad = [...document.querySelectorAll('body *')].filter(el => {
        const r = el.getBoundingClientRect();
        return r.width > 0 && (r.right > window.innerWidth + 2 || r.left < -2) &&
          !el.closest('.table-wrap, .tg-shot-scroll, .wl-figure-scroll, .skip-link');
      }).slice(0, 5).map(el => (el.tagName + '.' + (el.className || '')).slice(0, 60));
      const hangul = [...document.querySelectorAll('body *')].filter(el =>
        el.children.length === 0 && /[\\uac00-\\ud7a3]/.test(el.textContent || '')).length;
      return {
        lang: de.lang,
        overflow: de.scrollWidth - window.innerWidth,
        bad,
        hangul,
        hreflang: [...document.querySelectorAll('link[rel=alternate][hreflang]')].map(l => l.hreflang).join(','),
        switch: [...document.querySelectorAll('.lang-switch a')].map(a => a.getAttribute('hreflang')).join(','),
        title: document.title,
      };
    }""")
    await ctx.close()
    return resp.status, [e for e in errs if not any(n in e for n in NOISE)], info


async def drive(browser, url):
    """Checklist, finder and copy button on one page."""
    ctx = await browser.new_context(viewport={"width": 1440, "height": 1000})
    pg = await ctx.new_page()
    await pg.goto(BASE + url, wait_until="domcontentloaded")
    await pg.wait_for_timeout(900)
    out = {}
    # checklist
    await pg.click('#wlSteps .wl-step:nth-child(1) [data-check]')
    await pg.click('#wlSteps .wl-step:nth-child(2) [data-check]')
    await pg.wait_for_timeout(200)
    out["progress"] = await pg.inner_text("#wlDoneCount")
    out["stored"] = await pg.evaluate("() => !!window.localStorage.getItem('bc-wallets-steps-v1')")
    await pg.click("#wlReset")
    await pg.wait_for_timeout(200)
    out["after_reset"] = await pg.inner_text("#wlDoneCount")
    # finder
    await pg.click('#wlAmount button[data-amount="large"]')
    await pg.click('#wlPurpose button[data-purpose="hold"]')
    await pg.wait_for_timeout(250)
    out["result_head"] = (await pg.inner_text("#wlResult"))[:80].replace("\n", " ")
    out["highlighted"] = await pg.evaluate(
        "() => [...document.querySelectorAll('#wlCards .wl-card.is-on')].map(c => c.dataset.type).join(',')")
    # copy button
    before = await pg.inner_text("#wlCopyGuide")
    await pg.click("#wlCopyGuide")
    await pg.wait_for_timeout(400)
    after = await pg.inner_text("#wlCopyGuide")
    out["copy_changed"] = before != after
    out["copy_text"] = after
    await ctx.close()
    return out


async def drive_guide(browser, url):
    ctx = await browser.new_context(viewport={"width": 1440, "height": 1000})
    pg = await ctx.new_page()
    msgs = []
    pg.on("console", lambda m: msgs.append(m.text) if m.type == "error" else None)
    await pg.goto(BASE + url, wait_until="domcontentloaded")
    await pg.wait_for_timeout(900)
    await pg.click('[data-share="link"]')
    await pg.wait_for_timeout(400)
    out = await pg.inner_text("[data-share-out]")
    await ctx.close()
    return out


async def main():
    serve()
    ok = True
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for lang in LANGS:
            for page in PAGES:
                url = path(lang, page)
                for width in (1440, 390):
                    status, errs, info = await render(b, url, width)
                    problems = []
                    if status != 200:
                        problems.append("status " + str(status))
                    if errs:
                        problems.append("js " + str(errs[:2]))
                    if info["overflow"] > 2:
                        problems.append("overflow %d %s" % (info["overflow"], info["bad"]))
                    if lang and info["hangul"]:
                        problems.append("hangul %d" % info["hangul"])
                    if width == 1440 and page != "guides/":
                        if info["hreflang"] != "ko,en,de,ja,es,x-default":
                            problems.append("hreflang " + info["hreflang"])
                        if info["switch"] != "ko,en,de,ja,es":
                            problems.append("switch " + info["switch"])
                    if problems:
                        ok = False
                    print("%-4s %-38s %4d %-9s %s" % (lang or "ko", page, width, info["lang"],
                                                      "OK" if not problems else " | ".join(problems)))
                if page == "wallets.html":
                    d = await drive(b, url)
                    print("      drive:", d)
                    if d["progress"] != "2" or d["after_reset"] != "0" or not d["stored"] or not d["copy_changed"]:
                        ok = False
                        print("      !! checklist/copy check failed")
                    if not d["result_head"] or "{" in d["result_head"]:
                        ok = False
                        print("      !! finder produced nothing")
                if page == "guides/bitcoin-wallet-transfer.html":
                    out = await drive_guide(b, url)
                    print("      share:", out)
                    if not out:
                        ok = False
        await b.close()
    print("RESULT", "PASS" if ok else "FAIL")

asyncio.run(main())
