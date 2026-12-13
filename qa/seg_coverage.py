#!/usr/bin/env python3
"""Report which segments of an English page are not covered by a language's _shared map."""
import importlib.util, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
I18N = os.path.join(ROOT, "tools", "i18n")


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


page = sys.argv[1]
langs = sys.argv[2].split(",") if len(sys.argv) > 2 else ["de", "ja", "es"]
d = json.load(open(os.path.join(I18N, "segments", page + ".json"), encoding="utf-8"))
for lang in langs:
    shared = {norm(k): v for k, v in load(os.path.join(I18N, "trans", lang, "_shared.py"), lang + "_shared").SHARED.items()}
    uncovered = [s for s in d["segments"] if norm(s["en"]) not in shared]
    chars = sum(len(s["en"]) for s in uncovered)
    print("%s %-42s %3d segs, %3d uncovered, %6d chars" % (lang, page, len(d["segments"]), len(uncovered), chars))
