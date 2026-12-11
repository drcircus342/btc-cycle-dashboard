#!/usr/bin/env python3
"""Remap per-page translation dicts from the previous ids to the current segment ids.

The mapping is made by matching the exact English source text, so it survives
re-extraction as long as the source text itself did not change.
"""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OLD = os.path.join(HERE, "segments_old")
NEW = os.path.join(HERE, "segments")


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def dump_module(path, path_obj, doc):
    def blk(name, d):
        if not d:
            return ""
        lines = ["%s = {" % name]
        for k, v in d.items():
            key = str(k) if isinstance(k, int) else '"%s"' % k.replace('"', '\\"')
            lines.append("    %s: \"\"\"%s\"\"\"," % (key, v))
        lines.append("}")
        return "\n".join(lines)
    doc = (doc or "").strip()
    parts = ["# -*- coding: utf-8 -*-", '"""%s"""' % doc if doc else "", ""]
    for name, d in (("ATTRS", getattr(path_obj, "ATTRS", None)), ("ALTS", getattr(path_obj, "ALTS", None)),
                    ("LD", getattr(path_obj, "LD", None)), ("PAGE", path_obj.PAGE)):
        b = blk(name, d)
        if b:
            parts.append(b)
            parts.append("")
    open(path, "w", encoding="utf-8").write("\n".join(parts))


def main():
    langs = sys.argv[1:] or ["de", "ja"]
    moved = 0
    for lang in langs:
        tdir = os.path.join(HERE, "trans", lang)
        for f in sorted(os.listdir(tdir)):
            if not f.endswith(".py") or f.startswith("_"):
                continue
            key = f[:-3]
            old_p = os.path.join(OLD, key + ".json")
            new_p = os.path.join(NEW, key + ".json")
            if not os.path.exists(old_p) or not os.path.exists(new_p):
                continue
            old = {s["id"]: s["en"] for s in json.load(open(old_p, encoding="utf-8"))["segments"]}
            new = json.load(open(new_p, encoding="utf-8"))["segments"]
            index = {}
            for s in new:
                index.setdefault(s["en"], []).append(s["id"])
            mod = load(os.path.join(tdir, f), "m")
            page = dict(getattr(mod, "PAGE", {}))
            out = {}
            for oid, val in page.items():
                en = old.get(oid)
                cands = index.get(en) or []
                if not cands:
                    print("  !! %s %s id %s: source text no longer present" % (lang, key, oid))
                    continue
                out[cands.pop(0)] = val
                moved += 1
            mod.PAGE = dict(sorted(out.items()))
            dump_module(os.path.join(tdir, f), mod, getattr(mod, "__doc__", "") or "")
            print("%s %-14s %d entries mapped" % (lang, key, len(out)))
    print("mapped", moved)


if __name__ == "__main__":
    main()
