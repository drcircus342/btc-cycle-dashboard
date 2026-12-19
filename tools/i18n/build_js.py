#!/usr/bin/env python3
"""Build de/assets/js and ja/assets/js from the English scripts.

* copies each script and replaces the language detection idiom so the copy behaves
  like the English version (USD formatting, English-style dates) while its text is
  translated;
* replaces string literals using tools/i18n/trans/<lang>/js/<file>.py: LIT = {en: tr}.

Usage: python3 tools/i18n/build_js.py [--langs de,ja]
"""
import argparse
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(ROOT, "en", "assets", "js")
TRANS = os.path.join(HERE, "trans")

FILES = ["common.js", "btc-data.js", "dashboard.js", "price-chart.js", "bottom-chart.js",
         "bottom-score.js", "cashflow.js", "cycle-charts.js", "gold-btc.js", "halving-window.js",
         "halving.js", "peak-comic.js", "peak.js", "sns-share.js",
         "strategies.js", "backtest.js", "altcoins.js", "dominance-chart.js", "why-bitcoin.js",
         "flow-charts.js",
         "wallets.js", "transfer-guide.js"]

LIT = re.compile(r'"((?:[^"\\\n]|\\.)*)"|\'((?:[^\'\\\n]|\\.)*)\'')

IDIOM = [
    ('String(document.documentElement.lang || "ko").toLowerCase().indexOf("en") === 0 ? "en" : "ko"', '"en"'),
    ('String(document.documentElement.lang || "ko").toLowerCase().indexOf("en") === 0', 'true'),
    ('String(document.documentElement.lang || "ko").indexOf("en") === 0 ? "en" : "ko"', '"en"'),
    ('String(document.documentElement.lang || "ko").indexOf("en") === 0', 'true'),
]


def load(path, name):
    if not os.path.exists(path):
        return None
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# Fear & Greed 등급 맵은 '영어 키 → 해당 언어 값'이어야 조회가 살아 있다.
# (키까지 번역되면 API의 원본 분류값을 못 찾아 영어가 그대로 노출된다.)
FNG_LABELS = {
    "es": [("Extreme Fear", "Miedo extremo"), ("Fear", "Miedo"), ("Neutral", "Neutral"),
           ("Greed", "Codicia"), ("Extreme Greed", "Codicia extrema")],
    "de": [("Extreme Fear", "Extreme Angst"), ("Fear", "Angst"), ("Neutral", "Neutral"),
           ("Greed", "Gier"), ("Extreme Greed", "Extreme Gier")],
    "ja": [("Extreme Fear", "極度の恐怖"), ("Fear", "恐怖"), ("Neutral", "中立"),
           ("Greed", "強欲"), ("Extreme Greed", "極度の強欲")],
    "zh": [("Extreme Fear", "极度恐惧"), ("Fear", "恐惧"), ("Neutral", "中立"),
           ("Greed", "贪婪"), ("Extreme Greed", "极度贪婪")],
}


def fng_map(lang):
    return "{ " + ", ".join('"%s": "%s"' % kv for kv in FNG_LABELS[lang]) + " }"


def fng_post(lang):
    m = fng_map(lang)
    return {
        "cycle-charts.js": [(r'en: \{\s*[^}]*\}', "en: " + m)],
        "bottom-score.js": [(r'fng: \{[^}]*\}', "fng: " + m)],
        "peak.js": [(r'function koreanFng\(cls\) \{\s*return cls \|\| "";\s*\}',
                     'function koreanFng(cls) {\n    var map = ' + m + ';\n    return map[cls] || cls || "";\n  }')],
    }


def build(lang, fname):
    src = open(os.path.join(SRC, fname), encoding="utf-8").read()
    for a, b in IDIOM:
        src = src.replace(a, b)
    src = src.replace('var GUIDE_BASE = "/en/guides/"', 'var GUIDE_BASE = "/en/guides/"')
    mod = load(os.path.join(TRANS, lang, "js", fname[:-3] + ".py"), "%s_%s" % (lang, fname))
    lit = getattr(mod, "LIT", {}) if mod else {}

    def rep(m):
        v = m.group(1) if m.group(1) is not None else m.group(2)
        tr = lit.get(v)
        if tr is None:
            return m.group(0)
        quote = '"' if m.group(1) is not None else "'"
        return quote + tr + quote

    pre = src
    for a, b in (getattr(mod, "REPLACE", []) or []):
        if a not in pre:
            print("  ! %s: REPLACE pattern not found: %s" % (fname, a[:60]))
        pre = pre.replace(a, b)
    out = LIT.sub(rep, pre)
    if lang in FNG_LABELS:
        for pat, sub in fng_post(lang).get(fname, []):
            out, n = re.subn(pat, sub, out, count=1)
            if not n:
                print("  ! %s: FNG map pattern not found" % fname)
    dst_dir = os.path.join(ROOT, lang, "assets", "js")
    os.makedirs(dst_dir, exist_ok=True)
    open(os.path.join(dst_dir, fname), "w", encoding="utf-8").write(out)
    return len(lit), out.count("<") == src.count("<")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--langs", default="de,ja")
    args = ap.parse_args()
    for lang in [x for x in args.langs.split(",") if x]:
        for f in FILES:
            n, _ = build(lang, f)
            print("%-3s %-20s %3d literals" % (lang, f, n))


if __name__ == "__main__":
    main()
