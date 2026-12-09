"""End-to-end check of the SNS share bar buttons (headless Chromium).

For the Korean home page and the English halving page it clicks every button and verifies:
  · '캡션 복사'      → clipboard holds the caption + hashtags
  · '인스타용 1:1 저장' → a 1080×1080 PNG download starts
  · '가로형 저장'      → a 1200×630 PNG download starts
  · '스레드 올리기'    → 1:1 download + threads.net intent window carrying the caption
  · '페이스북 공유'    → sharer.php window with the encoded page URL
  · '이미지 공유'      → Web Share API absent in headless, so the documented fallback runs
                        (1:1 download + caption copied + guidance note)

    python3 qa/check_sns_actions.py
"""
import asyncio
import os
import sys
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve  # noqa: E402

from playwright.async_api import async_playwright  # noqa: E402

CASES = [("/", "bottom", "ko"), ("/en/halving.html", "halving", "en")]


async def read_note(pg, kind):
    return await pg.evaluate(
        "k => { const b = document.querySelector('[data-sns=\"' + k + '\"]');"
        " const n = b && b.querySelector('.sns-share-note'); return n ? n.textContent.trim() : ''; }",
        kind,
    )


async def read_clipboard(pg):
    return await pg.evaluate("() => navigator.clipboard.readText()")


async def main():
    serve()
    base = "http://127.0.0.1:8899"
    problems = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=["--no-sandbox"])
        for path, kind, lang in CASES:
            ctx = await browser.new_context(viewport={"width": 1440, "height": 900},
                                            accept_downloads=True)
            await ctx.grant_permissions(["clipboard-read", "clipboard-write"],
                                        origin=base)
            pg = await ctx.new_page()
            errors = []
            pg.on("pageerror", lambda e: errors.append(str(e)))
            await pg.goto(base + path, wait_until="load", timeout=60000)
            await pg.wait_for_function("k => !!(window.BTCSns && window.BTCSns.card(k))",
                                       arg=kind, timeout=40000)
            caption = await pg.evaluate("k => window.BTCSns.caption(k)", kind)
            print("\n==", path, "| caption:", caption.replace("\n", " / "))
            sel = '[data-sns="%s"] button[data-act="%s"]'

            # 1. caption copy
            await pg.click(sel % (kind, "caption"))
            await pg.wait_for_timeout(400)
            clip = await read_clipboard(pg)
            note = await read_note(pg, kind)
            ok = clip.strip() == caption.strip()
            print("  caption copy:", ok, "| note:", note)
            if not ok:
                problems.append((path, "clipboard mismatch", clip[:80]))

            # 2. square save
            async with pg.expect_download(timeout=15000) as dl:
                await pg.click(sel % (kind, "square"))
            d = await dl.value
            print("  square:", d.suggested_filename)
            if "1080x1080" not in d.suggested_filename:
                problems.append((path, "square filename", d.suggested_filename))

            # 3. wide save
            async with pg.expect_download(timeout=15000) as dl:
                await pg.click(sel % (kind, "wide"))
            d = await dl.value
            print("  wide:", d.suggested_filename)
            if "1200x630" not in d.suggested_filename:
                problems.append((path, "wide filename", d.suggested_filename))

            # 4. threads: download + intent popup
            async with ctx.expect_page(timeout=15000) as pop:
                async with pg.expect_download(timeout=15000) as dl:
                    await pg.click(sel % (kind, "threads"))
            tp = await pop.value
            turl = tp.url
            print("  threads popup:", turl[:90])
            await tp.close()
            d = await dl.value
            # threads.net redirects to threads.com/login when signed out; the intent (and the
            # caption) travels in the "next" parameter, so unwrap it before checking.
            flat = urllib.parse.unquote(urllib.parse.unquote(turl))
            q = urllib.parse.parse_qs(urllib.parse.urlparse(flat).query)
            inner = q.get("next", [flat])[0]
            text = urllib.parse.parse_qs(urllib.parse.urlparse(inner).query).get("text", [""])[0].strip()
            # numbers move with each refresh, so assert on the stable parts of the caption
            ok_text = text.startswith("[") and "bitcyclelab.com" in text
            if "threads" not in turl or "intent/post" not in flat or not ok_text:
                problems.append((path, "threads url", turl[:140]))
            else:
                print("  threads text param ok:", text[:70])
            if "1080x1080" not in d.suggested_filename:
                problems.append((path, "threads download", d.suggested_filename))
            await pg.wait_for_timeout(300)
            print("  threads note:", await read_note(pg, kind))

            # 5. facebook
            async with ctx.expect_page(timeout=15000) as pop:
                await pg.click(sel % (kind, "facebook"))
            fp = await pop.value
            furl = fp.url
            print("  facebook popup:", furl[:110])
            await fp.close()
            fq = urllib.parse.parse_qs(urllib.parse.urlparse(furl).query)
            if "facebook.com/sharer" not in furl or not fq.get("u"):
                problems.append((path, "facebook url", furl[:120]))
            elif "bitcyclelab.com" not in fq["u"][0]:
                problems.append((path, "facebook target", fq["u"][0]))

            # 6. share image -> fallback in headless (no navigator.share)
            has_share = await pg.evaluate("() => typeof navigator.share === 'function'")
            if has_share:
                print("  share image: navigator.share present (skipped in headless)")
            else:
                async with pg.expect_download(timeout=15000) as dl:
                    await pg.click(sel % (kind, "share"))
                d = await dl.value
                await pg.wait_for_timeout(400)
                note = await read_note(pg, kind)
                clip2 = await read_clipboard(pg)
                print("  share fallback:", d.suggested_filename, "| note:", note)
                if "1080x1080" not in d.suggested_filename:
                    problems.append((path, "share fallback download", d.suggested_filename))
                # the page refreshes its numbers every 60s, so compare on the tail that must match
                if "bitcyclelab.com" not in clip2 or "#" not in clip2:
                    problems.append((path, "share fallback clipboard", clip2[:60]))

            if errors:
                problems.append((path, "pageerror", "; ".join(errors[:3])))
            await ctx.close()
        await browser.close()

    print("\n=== problems (%d) ===" % len(problems))
    for x in problems:
        print(" -", x)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
