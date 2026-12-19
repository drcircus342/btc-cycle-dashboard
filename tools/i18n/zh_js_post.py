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

SMA50_ZH = {
    "BUY · Uptrend": "买入 · 上升趋势",
    "SELL · Cash Wait": "卖出 · 现金等待",
    "Slowing Drop · Watch": "跌势放缓 · 观察",
    "50W SMA": "50周均线",
    "1st Deriv (Slope)": "一阶导数（斜率）",
    "2nd Deriv (Accel)": "二阶导数（加速度）",
    "BTC Price (Log)": "BTC 价格（对数）",
    "Slope Buy": "斜率买入",
    "Slope Sell": "斜率卖出",
    "%/wk": "%/周",
    "pp/wk": "百分点/周",
    "The 50W SMA slope has stayed positive for 2+ weeks, confirming a macro uptrend.": "50周均线斜率已连续 2 周以上保持正值，确认了宏观上升趋势。",
    "The 50W SMA slope is negative. Historically safer to hold cash until the 2nd derivative turns positive.": "50周均线斜率为负。从历史看，在二阶导数转正前持有现金更安全。",
    "Slope is still negative, but 2nd derivative (acceleration) turned positive — bearish momentum is slowing.": "斜率仍为负，但二阶导数（加速度）已转正——看跌动能正在放缓。",
    "120D Cross vs 50W Cross vs 50W Derivative vs Hybrid — Growth of $10,000": "120日线突破 vs 50周线突破 vs 50周线导数 vs 混合策略 — 初始 $10,000 的资产增长",
    "Equity curve since Jan 2015 (flat lines = sitting safely in cash during bear markets)": "2015年1月以来的资产曲线（水平线 = 熊市期间安全持有现金）",
    "Win rate": "胜率",
    "⚡ 120D + 50W Accel Hybrid (No.1 return & defense)": "⚡ 120日线 + 50周线加速度混合策略（回报与防守均第1）",
    "Buys when the close is above the 120D SMA, that SMA is rising, and the 50W SMA 2nd derivative (acceleration) is positive. Exits on a close below the 120D SMA or a -25% trailing stop from the peak — fast in and out.": "周收盘价高于120日SMA、该SMA向上且50周SMA二阶导数（加速度）为正时买入。周收盘价跌破120日SMA或较峰值回撤25%的追踪止损时退出——快进快出。",
    "Price 50W Cross (No.2 defense)": "价格 50周线突破（防守第2）",
    "Buy above 50W SMA, sell below. Solid defense (-68.6%) with fewer trades, moderate whipsaws.": "站上50周SMA买入，跌破卖出。防守稳健（-68.6%），交易次数较少，来回打脸程度中等。",
    "Price 120D Cross (No.2 return)": "价格 120日线突破（回报第2）",
    "~17W SMA. Very fast entry and high return (No.2), but requires frequent trading with 50% whipsaw rate.": "约17周SMA。入场很快、回报高（第2），但交易频繁，来回打脸率50%。",
    "50W SMA Derivative": "50周SMA导数",
    "Buy/sell on 2-week 50W slope flip. Enters 2–3 months later, 100% win rate since 2015.": "按50周线斜率2周翻转买卖。入场晚2–3个月，2015年以来胜率100%。",
    "Buy & Hold": "买入并持有",
    "Hold through every cycle. No timing errors, but suffers full -77% to -84% drawdowns.": "穿越每个周期一直持有。没有择时错误，但要承受 -77% 至 -84% 的完整回撤。",
    "W": "胜",
    "L": "负",
    "Max Drawdown": "最大回撤",
    "Now": "现在",
    "Cash": "现金",
    "BTC": "BTC",
    "Recent Trades (2020 – Present)": "近期交易（2020年至今）",
    "Price 50W Cross": "价格 50周线突破",
    "50W Derivative": "50周线导数",
    "Hybrid (120D + 50W Accel)": "混合策略（120日线 + 50周线加速度）",
    "Open": "持仓中",
}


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
        zh = SMA50_ZH.get(en) or zg.fix(zg._cache.get("en>zh-CN::%s" % en, en))
        return '"' + zh.replace('"', '\\"') + '"'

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
