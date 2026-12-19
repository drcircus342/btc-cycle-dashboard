#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate tools/i18n/trans/zh/js/*.py (LIT dicts) from the English literal keys that
the Spanish JS translation already covers (same English source scripts).

The machine translation is shared with zh_gen.py through ZH_MT_CACHE.
"""
import glob
import html
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)

CACHE_PATH = os.environ.get("ZH_MT_CACHE", "/tmp/zh_mt_cache.json")

spec = importlib.util.spec_from_file_location("zg", os.path.join(HERE, "zh_gen.py"))
zg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(zg)
zg._cache = json.load(open(CACHE_PATH, encoding="utf-8")) if os.path.exists(CACHE_PATH) else {}
zg.CACHE_PATH = CACHE_PATH

OUT = os.path.join(HERE, "trans", "zh", "js")
ES = os.path.join(HERE, "trans", "es", "js")


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    os.makedirs(OUT, exist_ok=True)
    keys = {}
    for f in sorted(glob.glob(os.path.join(ES, "*.py"))):
        name = os.path.basename(f)[:-3]
        mod = load(f, "es_" + name)
        lit = getattr(mod, "LIT", {}) or {}
        keys[name] = list(lit.keys())
    allkeys = [k for v in keys.values() for k in v]
    print("files", len(keys), "literals", len(allkeys), "unique", len(set(allkeys)))
    zg.mt(allkeys)
    for name, ks in keys.items():
        lit = {k: zg.fix(zg.raw_zh(k)) for k in ks}
        path = os.path.join(OUT, name + ".py")
        old_rep = []
        if os.path.exists(path):
            try:
                old_rep = getattr(load(path, "old_" + name), "REPLACE", []) or []
            except Exception:  # noqa: BLE001
                old_rep = []
        body = ["# -*- coding: utf-8 -*-", '"""%s.js — 중국어 간체 (원문: en/assets/js/%s.js)."""' % (name, name), ""]
        body.append("LIT = " + json.dumps(lit, ensure_ascii=False, indent=1))
        if old_rep:
            body.append("")
            body.append("REPLACE = " + json.dumps([list(x) for x in old_rep], ensure_ascii=False, indent=1))
        body.append("")
        open(path, "w", encoding="utf-8").write("\n".join(body))
    zg.save_cache()
    print("written", len(keys), "zh js LIT files")


if __name__ == "__main__":
    main()
