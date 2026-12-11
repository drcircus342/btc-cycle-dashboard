#!/usr/bin/env python3
"""List the segments of an EN page that still need hand translation.

  python3 tools/i18n/todo.py en__guides__puell-multiple

A segment is skipped when the shared dictionary of either language already
covers it (navigation, footer, guide meta lines, repeated phrases) or when its
visible text holds no untranslated Latin words.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build as B  # noqa: E402


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def shared_keys():
    keys = set()
    for lang in ("de", "ja"):
        mod = B.load_module(os.path.join(HERE, "trans", lang, "_shared.py"), lang + "_sh")
        for k in getattr(mod, "SHARED", {}):
            keys.add(norm(k))
    return keys


def main():
    key = sys.argv[1]
    path = os.path.join(HERE, "segments", key + ".json")
    data = json.load(open(path, encoding="utf-8"))
    sh = shared_keys()
    skip = 0
    for s in data["segments"]:
        if norm(s["en"]) in sh:
            skip += 1
            continue
        if not B.residual_english(s["en"], B.DEFAULT_ALLOW):
            skip += 1
            continue
        print("[%s] %s" % (s["id"], s["en"]))
    print("---- %d segments, %d covered by shared, %d to translate"
          % (len(data["segments"]), skip, len(data["segments"]) - skip))
    print("ATTRS:", json.dumps(data["attrs"], ensure_ascii=False))
    print("ALTS:", json.dumps(data["alts"], ensure_ascii=False))


if __name__ == "__main__":
    main()
