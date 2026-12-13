"""Report English leftovers on translated wallet pages (visible text, SVG labels included)."""
import asyncio
import os
import re
import sys

from playwright.async_api import async_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import serve, PORT  # noqa: E402

BASE = f"http://127.0.0.1:{PORT}"
PAGES = []
for lang in ("de", "ja", "es"):
    for page in ("wallets.html", "guides/bitcoin-wallet-transfer.html", "guides/index.html"):
        PAGES.append("/%s/%s" % (lang, page))

ALLOW = re.compile(
    r"^(?:"
    r"BT Cycle|BTCYCLE|Bitcoin|Coinbase|Kraken|Binance|BlueWallet|Ledger|Trezor|Ledger Live|"
    r"Ledger Nano S Plus|Ledger Nano X|Trezor Safe 3|Nano S Plus|MetaMask|Kaia|Phantom|Polkadot|Kepler|"
    r"Block #[\d.]+|bc1q|bc1p|BEP-20|ERC-20|BSC|ETH|BTC|JSON-LD|mempool\.space|MetaMask|Upbit|Bithumb|"
    r"BT Cycle operator"
    r")$")
WORD = re.compile(r"[A-Za-z][A-Za-z'’\-]+")


def suspicious(line):
    line = line.strip()
    if len(line) < 12:
        return False
    words = WORD.findall(line)
    if len(words) < 3:
        return False
    keep = [w for w in words if not ALLOW.match(w)]
    # ignore lines that are mostly product/brand names or tickers
    return len(keep) >= 3


async def main():
    serve()
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for path in PAGES:
            ctx = await b.new_context(viewport={"width": 1440, "height": 1000})
            pg = await ctx.new_page()
            await pg.goto(BASE + path, wait_until="domcontentloaded")
            await pg.wait_for_timeout(800)
            txt = await pg.evaluate("() => document.body.innerText")
            hits = [l for l in txt.split("\n") if suspicious(l)]
            print("==", path, len(hits), "lines")
            for h in hits[:12]:
                print("   ", h[:120])
            await ctx.close()
        await b.close()

asyncio.run(main())
