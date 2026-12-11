#!/usr/bin/env python3
"""Recover a per-page translation dict from an already built page.

For each <lang>/<page>.html that exists, extract the leaf segments of the built page
(they are already translated) and pair them by position with the ids of the English
source segments.  Writes tools/i18n/trans/<lang>/<page>.py.
"""
import importlib.util
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from segs import segments, strip_lang_switch  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
HERE = os.path.dirname(os.path.abspath(__file__))


def load(path, name):
    if not os.path.exists(path):
        return None
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def dump_module(path, mod):
    def blk(name, d):
        if not d:
            return ""
        lines = ["%s = {" % name]
        for k, v in d.items():
            key = str(k) if isinstance(k, int) else '"%s"' % k.replace('"', '\\"')
            lines.append("    %s: \"\"\"%s\"\"\"," % (key, v))
        lines.append("}")
        return "\n".join(lines)
    doc = (getattr(mod, "__doc__", "") or "").strip()
    parts = ["# -*- coding: utf-8 -*-", '"""%s"""' % doc if doc else "", ""]
    for name in ("ATTRS", "ALTS", "LD", "PAGE"):
        b = blk(name, getattr(mod, name, None))
        if b:
            parts += [b, ""]
    open(path, "w", encoding="utf-8").write("\n".join(parts))


def main():
    langs = sys.argv[1:] or ["de", "ja"]
    for lang in langs:
        for base, dirs, fs in os.walk(os.path.join(ROOT, lang)):
            dirs[:] = [d for d in dirs if d != "assets"]
            for f in sorted(fs):
                if not f.endswith(".html"):
                    continue
                built = os.path.join(base, f)
                rel = os.path.relpath(built, os.path.join(ROOT, lang))
                en_rel = "en/" + (rel if rel != "index.html" else "index.html")
                en_path = os.path.join(ROOT, en_rel)
                key = ("en/" + rel)[:-5].replace("/", "__")
                seg_file = os.path.join(HERE, "segments", key + ".json")
                if not (os.path.exists(en_path) and os.path.exists(seg_file)):
                    print("skip", built)
                    continue
                ids = [s["id"] for s in json.load(open(seg_file, encoding="utf-8"))["segments"]]
                text = strip_lang_switch(open(built, encoding="utf-8").read())
                tr = segments(text)
                if len(tr) != len(ids):
                    print("!! %s count %d vs en %d — skipped" % (built, len(tr), len(ids)))
                    continue
                tpath = os.path.join(HERE, "trans", lang, key + ".py")
                mod = load(tpath, "m")
                mod.PAGE = {i: s["inner"] for i, s in zip(ids, tr)}
                dump_module(tpath, mod)
                print("%s %-14s %3d segments recovered" % (lang, key, len(tr)))


if __name__ == "__main__":
    main()
