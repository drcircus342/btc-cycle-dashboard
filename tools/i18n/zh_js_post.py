#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Post-process the built /zh/assets/js files: Chinese-only language branches, zh locale
date formatting, the sma50-deriv.js I18N block, and replacing Korean/Japanese text that
the English scripts keep in comments and fallback branches.

Usage: ZH_MT_CACHE=/workspace/.zh_mt_cache.json python3 tools/i18n/zh_js_post.py
"""
import json
import os
import re
import sys
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
JS = os.path.join(ROOT, "zh", "assets", "js")
ENJS = os.path.join(ROOT, "en", "assets", "js")
CACHE_PATH = os.environ.get("ZH_MT_CACHE", "/tmp/zh_mt_cache.json")

spec = importlib.util.spec_from_file_location("zg", os.path.join(HERE, "zh_gen.py"))
zg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(zg)
zg._cache = json.load(open(CACHE_PATH, encoding="utf-8")) if os.path.exists(CACHE_PATH) else {}
zg.CACHE_PATH = CACHE_PATH

K = re.compile(r"[\uac00-\ud7af\u3131-\u318e]")
J = re.compile(r"[\u3040-\u30ff]")

# ---------------------------------------------------------------- halving.js chains
HALVING_ZH = {
    "50W SMA Slope": "50周均线斜率",
    "1st Deriv (+/−)": "一阶导数 (+/−)",
    "Buys and holds while the 50-week SMA 1st derivative (slope) stays positive for 2 consecutive weeks, and sells 100% to cash when it turns negative for 2 consecutive weeks.":
        "只要50周SMA的一阶导数（斜率）连续2周为正，就买入并持有；一旦连续2周转负，就全部卖出换成现金。",
    "50W SMA Cross": "50周均线突破",
    "Price vs 50W": "价格 vs 50周线",
    "Buys 100% when the weekly close crosses above the 50W SMA, and sells 100% to cash when it drops below.":
        "周收盘价上穿50周SMA时买入100%，跌破时全部卖出换成现金。",
    "120D SMA Cross": "120日均线突破",
    "Price vs 120D": "价格 vs 120日线",
    "Buys 100% above the 120-day (~17W) SMA and sells 100% to cash below it.":
        "周收盘价站上120日（约17周）SMA时买入100%，跌破则全部卖出换成现金。",
    "120D + 50W Accel Hybrid": "120日线 + 50周线加速度混合策略",
    "Fast in & out": "快进快出",
    "Buys 100% when the weekly close is above the 120D (~17W) SMA, that SMA is rising, and the 50W SMA 2nd derivative (acceleration) is positive. Sells 100% to cash when the weekly close falls below the 120D SMA or drops 25% from the highest close since entry.":
        "周收盘价高于120日（约17周）SMA、该SMA向上且50周SMA二阶导数（加速度）为正时买入100%。周收盘价跌破120日SMA，或较入场后最高收盘价回撤25%时，全部卖出换成现金。",
}

LIT_STR = r'"(?:[^"\\]|\\.)*"'


def js_str(s):
    """Chinese text as a JS double-quoted literal."""
    return json.dumps(s, ensure_ascii=False)


def decode_js(lit):
    return json.loads(lit)


def process_halving():
    p = os.path.join(JS, "halving.js")
    s = open(p, encoding="utf-8").read()
    tern = re.compile(r'return l === "en" \? (%s) : l === "de" \? %s : l === "ja" \? %s : l === "es" \? %s : %s;'
                      % (LIT_STR, LIT_STR, LIT_STR, LIT_STR, LIT_STR))
    block = re.compile(r'if \(l === "en"\) return (%s);\n(?:\s*if \(l === "(?:de|ja|es)"\) return %s;\n)+\s*return %s;'
                       % (LIT_STR, LIT_STR, LIT_STR))
    n = 0
    missing = []

    def rep(m):
        nonlocal n
        en = decode_js(m.group(1))
        zh = HALVING_ZH.get(en)
        if zh is None:
            missing.append(en)
            return m.group(0)
        n += 1
        return "return " + js_str(zh) + ";"

    s = tern.sub(rep, s)
    s = block.sub(rep, s)
    open(p, "w", encoding="utf-8").write(s)
    print("halving.js chains replaced:", n, "missing:", missing)


def process_flowcharts():
    p = os.path.join(JS, "flow-charts.js")
    s = open(p, encoding="utf-8").read()
    old = 'if (LANG === "ja") return y + "年" + m + "月" + d + "日";'
    new = old + '\n    if (LANG === "zh") return y + "年" + m + "月" + d + "日";'
    if new not in s and old in s:
        s = s.replace(old, new, 1)
    open(p, "w", encoding="utf-8").write(s)


# ---------------------------------------------------------------- JS tokens
def has_cjk_kr(s):
    return bool(K.search(s) or J.search(s))


def tokenize(text):
    import esprima
    return esprima.tokenize(text, {"comment": True, "range": True})


def localize_mixed(path):
    """Replace Korean/Japanese text in comments and string literals with Chinese."""
    import esprima
    text = open(path, encoding="utf-8").read()
    try:
        toks = tokenize(text)
    except Exception as e:  # noqa: BLE001
        print("  ! tokenize failed", path, e)
        return 0
    repls = []
    to_tr = []
    for t in toks:
        a, b = t.range
        raw = text[a:b]
        if t.type in ("LineComment", "BlockComment") and has_cjk_kr(raw):
            to_tr.append(("c:" + t.type, a, b, t.value))
        elif t.type == "String" and has_cjk_kr(raw):
            to_tr.append(("s", a, b, raw))
        elif t.type == "Template" and has_cjk_kr(raw):
            to_tr.append(("t", a, b, raw))
    if not to_tr:
        return 0

    def inner_of(kind, val):
        if kind in ("c:LineComment", "c:BlockComment"):
            return val
        if kind == "s":
            return val[1:-1]
        return val  # template part (raw)

    ko_items = [inner_of(k, v) for (k, a, b, v) in to_tr if K.search(inner_of(k, v)) and not J.search(inner_of(k, v))]
    ja_items = [inner_of(k, v) for (k, a, b, v) in to_tr if J.search(inner_of(k, v)) and not K.search(inner_of(k, v))]
    both = [inner_of(k, v) for (k, a, b, v) in to_tr if K.search(inner_of(k, v)) and J.search(inner_of(k, v))]
    if ko_items:
        zg.mt(ko_items, sl="ko")
    if ja_items:
        zg.mt(ja_items, sl="ja")
    if both:
        zg.mt(both, sl="ko")
    zg.save_cache()

    def zh_of(inner):
        if J.search(inner) and not K.search(inner):
            v = zg._cache.get("ja>zh-CN::%s" % inner, inner)
        else:
            v = zg._cache.get("ko>zh-CN::%s" % inner, inner)
        return zg.fix(v)

    for kind, a, b, val in to_tr:
        raw = text[a:b]
        inner = inner_of(kind, val)
        if kind == "c:LineComment":
            lead = inner[: len(inner) - len(inner.lstrip())]
            tr = zh_of(inner.strip()).replace("\n", " ")
            repls.append((a, b, "//" + lead + tr))
        elif kind == "c:BlockComment":
            tr = zh_of(inner).replace("*/", "* /").replace("\n", " ")
            repls.append((a, b, "/*" + tr + "*/"))
        elif kind == "s":
            q = raw[0]
            tr = zh_of(inner).replace("\\", "\\\\").replace(q, "\\" + q).replace("\n", "\\n")
            repls.append((a, b, q + tr + q))
        elif kind == "t":
            tr = zh_of(inner).replace("\n", " ")
            repls.append((a, b, tr))

    for st, en, new in sorted(repls, reverse=True):
        text = text[:st] + new + text[en:]
    open(path, "w", encoding="utf-8").write(text)
    return len(repls)


def build_sma50():
    src = open(os.path.join(ENJS, "sma50-deriv.js"), encoding="utf-8").read()
    i = src.find("  var I18N = {")
    e_start = src.find("    en: {", i)
    d_start = src.find("    de: {", e_start)
    block = src[e_start:d_start]
    # block: "    en: {\n ... \n    },\n"
    inner = block[block.find("{") + 1: block.rfind("}")]
    lits = re.findall(LIT_STR, inner)

    def unesc(lit):
        return json.loads(lit)

    sources = [unesc(x) for x in lits]
    zg.mt(sources)
    zg.save_cache()

    def rep(m):
        en = unesc(m.group(0))
        zh = zg.fix(zg._cache.get("en>zh-CN::%s" % en, en)).replace('"', '\\"')
        return '"' + zh + '"'

    zh_inner = re.sub(LIT_STR, rep, inner)
    i18n_end = src.find("\n  };", d_start)
    assert i18n_end > 0
    head = src[:i]
    tail = src[i18n_end + len("\n  };"):]
    out = head + "  var I18N = {\n    zh: {" + zh_inner + "    }\n  };" + tail
    out = out.replace("var T = I18N[lang] || I18N.ko;", "var T = I18N.zh;")
    out = out.replace('aria-label="Equity curve comparison"', 'aria-label="资产曲线对比"')
    out = out.replace('aria-label="BTC 50W SMA & 1st Derivative"', 'aria-label="BTC 50周SMA与一阶导数"')
    open(os.path.join(JS, "sma50-deriv.js"), "w", encoding="utf-8").write(out)
    print("sma50-deriv.js: literals", len(lits))


def main():
    process_halving()
    process_flowcharts()
    build_sma50()
    total = 0
    for f in sorted(os.listdir(JS)):
        if f.endswith(".js"):
            n = localize_mixed(os.path.join(JS, f))
            if n:
                print("  %-22s %d spans" % (f, n))
                total += n
    print("localized spans:", total)
    # final scan
    left = []
    for f in sorted(os.listdir(JS)):
        if not f.endswith(".js"):
            continue
        s = open(os.path.join(JS, f), encoding="utf-8").read()
        kl = sum(1 for l in s.splitlines() if K.search(l))
        jl = sum(1 for l in s.splitlines() if J.search(l))
        if kl or jl:
            left.append((f, kl, jl))
    print("files still containing hangul/kana:", left)


if __name__ == "__main__":
    main()
