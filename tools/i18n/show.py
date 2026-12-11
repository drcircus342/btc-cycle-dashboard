#!/usr/bin/env python3
"""Print a compact listing of a page's translatable segments.

  python3 tools/i18n/show.py en__bottom            # all segments
  python3 tools/i18n/show.py en__bottom de         # only segments still missing in de/
  python3 tools/i18n/show.py en__bottom --attrs    # head attributes only
"""
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load(path, name):
    if not os.path.exists(path):
        return None
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def main():
    key = sys.argv[1]
    lang = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("-") else None
    d = json.load(open(os.path.join(HERE, "segments", key + ".json"), encoding="utf-8"))
    if "--attrs" in sys.argv:
        print(json.dumps(d["attrs"], ensure_ascii=False, indent=1))
        print("ALTS:", json.dumps(d["alts"], ensure_ascii=False, indent=1))
        return
    page = getattr(load(os.path.join(HERE, "trans", lang, key + ".py"), "p") if lang else None, "PAGE", {}) if lang else {}
    shared = getattr(load(os.path.join(HERE, "trans", lang, "_shared.py"), "s") if lang else None, "SHARED", {}) if lang else {}
    shared = {norm(k) for k in shared}
    for s in d["segments"]:
        if lang and (s["id"] in page or norm(s["en"]) in shared):
            continue
        print("%d | %s | %s" % (s["id"], s["tag"], norm(s["en"])))


if __name__ == "__main__":
    main()
