#!/usr/bin/env python3
"""Extract segments for a chosen set of English pages (fast path for new pages)."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools", "i18n"))
import extract  # noqa: E402

OUT = os.path.join(ROOT, "tools", "i18n", "segments")

rels = sys.argv[1:] or ["en/wallets.html", "en/guides/bitcoin-wallet-transfer.html", "en/guides/index.html"]
os.makedirs(OUT, exist_ok=True)
for rel in rels:
    d = extract.extract(rel)
    key = extract.page_key(rel)
    with open(os.path.join(OUT, key + ".json"), "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    print("%-50s %4d segments %7d chars" % (rel, len(d["segments"]),
                                            sum(len(s["en"]) for s in d["segments"])))
