#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate tools/i18n/trans/zh/*.py (Simplified Chinese) from /en/ sources.

The translation source text is every leaf-block segment of the English pages, the
alt/aria-label/placeholder attributes and the JSON-LD strings.  Machine translation
(Google gtx endpoint) is cached in /tmp/zh_mt_cache.json so re-runs are cheap; the
committed trans/zh files hold the reviewed result and build.py rebuilds /zh/ from them.

Usage: python3 tools/i18n/zh_gen.py [--langs-only]
"""
import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
from segs import segments, strip_lang_switch  # noqa: E402

CACHE_PATH = os.environ.get("ZH_MT_CACHE", "/tmp/zh_mt_cache.json")
TRANS = os.path.join(HERE, "trans", "zh")
CJK = re.compile(r"[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]")
LETTER = re.compile(r"[A-Za-z\u00c0-\u024f]")

_cache = {}
if os.path.exists(CACHE_PATH):
    _cache = json.load(open(CACHE_PATH, encoding="utf-8"))


def save_cache():
    json.dump(_cache, open(CACHE_PATH, "w", encoding="utf-8"), ensure_ascii=False)


def _request(chunk, sl, tl):
    params = [("client", "dict-chrome-ex"), ("sl", sl), ("tl", tl), ("format", "html")]
    params += [("q", q) for q in chunk]
    data = urllib.parse.urlencode(params)
    req = urllib.request.Request("https://clients5.google.com/translate_a/t?" + data,
                                 headers={"User-Agent": "Mozilla/5.0"})
    raw = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")
    res = json.loads(raw)
    if isinstance(res, dict):
        res = res.get("sentences") and [s.get("trans", "") for s in res["sentences"]]
    if not isinstance(res, list):
        raise ValueError("unexpected response %r" % (raw[:120],))
    return res


def mt(items, sl="en", tl="zh-CN"):
    """Translate items; returns {item: translation}.  Cached."""
    items = list(dict.fromkeys(items))
    todo = [x for x in items if ("%s>%s::%s" % (sl, tl, x)) not in _cache]
    chunk, size = [], 0
    chunks = []
    for x in todo:
        if len(x) > 4500 or (chunk and (size + len(x) > 3200 or len(chunk) >= 30)):
            chunks.append(chunk)
            chunk, size = [], 0
        chunk.append(x)
        size += len(x)
    if chunk:
        chunks.append(chunk)

    for ci, ch in enumerate(chunks):
        for attempt in range(4):
            try:
                res = _request(ch, sl, tl)
                if len(res) != len(ch):
                    raise ValueError("length mismatch %d vs %d" % (len(res), len(ch)))
                for a, b in zip(ch, res):
                    _cache["%s>%s::%s" % (sl, tl, a)] = b
                break
            except Exception as e:  # noqa: BLE001
                if attempt == 3:
                    # last resort: one by one
                    for one in ch:
                        for k in range(3):
                            try:
                                r = _request([one], sl, tl)[0]
                                _cache["%s>%s::%s" % (sl, tl, one)] = r
                                break
                            except Exception:  # noqa: BLE001
                                time.sleep(1.5 * (k + 1))
                        else:
                            _cache["%s>%s::%s" % (sl, tl, one)] = one
                else:
                    time.sleep(1.5 * (attempt + 1))
        if ci % 10 == 0:
            save_cache()
            print("  mt %s→%s: chunk %d/%d" % (sl, tl, ci + 1, len(chunks)), flush=True)
    save_cache()
    return {x: _cache.get("%s>%s::%s" % (sl, tl, x), x) for x in items}


# ------------------------------------------------------------------ glossary
def fix(s):
    """Terminology / brand normalisation applied after machine translation."""
    if not s:
        return s
    s = re.sub(r"[\u200b-\u200f\ufeff\u00ad]", "", s)
    reps = [
        # brand / person (never translated)
        (r"比特(循环|周期)实验室", "BT Cycle Lab"),
        (r"比特(循环|周期)实验室", "BT Cycle Lab"),
        (r"金智勇|金致勇|金志勇", "Kim Chiyong"),
        (r"BT\s*自行车", "BT Cycle"),
        (r"自行车", "周期"),
        (r"运营商", "运营者"),
        (r"BT\s*循环", "BT Cycle"),
        (r"BT\s*周期", "BT Cycle"),
        (r"BT\s*Cycles?", "BT Cycle"),
        (r"BTCYCLE", "BTCYCLE"),
        # crypto terms
        (r"高级泡菜|泡菜高级|泡菜溢价|泡菜保险费", "泡菜溢价"),
        (r"迈耶倍数|梅耶尔倍数|Mayer\s*Multiple|Mayer\s*倍数|迈耶多重", "梅耶倍数"),
        (r"MVRV\s*Z[\s\-–]*Score", "MVRV Z分数"),
        (r"MVRV\s*Z\s*[-–]?\s*(分数|得分)", "MVRV Z分数"),
        (r"Pi\s*Cycle\s*Top", "Pi周期顶部"),
        (r"Pi\s*Cycle", "Pi周期"),
        (r"普埃尔", "Puell"),
        (r"仪表板", "仪表盘"),
        (r"实时直播", "实时"),
        (r"直播", "实时"),
        (r"现货\s*ETF", "现货ETF"),
        # machine-translation slips
        (r"循环", "周期"),
        (r"风俗", "自定义"),
        (r"熊积累", "熊市积累"),
        (r"保持架", "持有者"),
        (r"外汇储备", "交易所储备"),
        (r"兑换代币", "交易所代币"),
        (r"费率限制", "速率限制"),
        (r"种子词|种子短语", "助记词"),
        (r"蜡烛", "K线"),
        (r"贸易", "交易"),
        (r"替代品\.me|替代\.me|另类\.me", "alternative.me"),
        (r"(?:硬币|金币)", "币"),
        (r"令牌", "代币"),
        (r"现金周转", "现金流"),
        (r"顶峰", "顶部"),
        (r"销售评论|卖出回顾|卖出评论", "考虑卖出"),
        (r"修剪", "减仓"),
        (r"·手表", "·观望"),
        (r"便宜·买区", "便宜·买入区"),
        (r"过热·小心", "过热·警惕"),
        (r"——保费和", "——溢价和"),
        (r"无明确保费", "无明确溢价"),
        (r"收集 中立", "积累 中立"),
        (r"·贴现/", "·折价/"),
        (r"表示折扣", "表示折价"),
        (r"经期后 · DRIP on", "期末 · 股息再投资开启"),
        (r"(\d+) of 6 绿色", r"\1/6 项绿色"),
        (r"(数) of 6 green", r"\1/6"),
    ]
    for a, b in reps:
        s = re.sub(a, b, s)
    if s.strip() in ("接触", "顶峰"):
        s = {"接触": "联系我们", "顶峰": "顶部"}[s.strip()]
    # bare ampersands -> entity (HTML text safety)
    s = re.sub(r"&(?![A-Za-z][A-Za-z0-9]*;|#\d+;|#x[0-9a-fA-F]+;)", "&amp;", s)
    return s


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


TAG_RE = re.compile(r"<[^>]+>")
WORD_PROTECT = {"ATH": "ATH", "MDD": "MDD", "NUPL": "NUPL", "SOPR": "SOPR", "ETF": "ETF"}
DOMAIN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9.\-]*\.(me|com|org|io|net|space|kr|co)$")


def raw_zh(src):
    return _cache.get("en>zh-CN::%s" % src, src)


def zh_seg(src):
    """Translate one segment inner HTML.  When the whole-segment translation did not keep
    the inline tags in place, translate the text nodes only and keep tags untouched."""
    v = fix(raw_zh(src))
    if TAG_RE.findall(src) == TAG_RE.findall(v):
        return v
    parts = re.split(r"(<[^>]+>)", src)
    cores = []
    for p in parts:
        if p and not TAG_RE.fullmatch(p) and LETTER.search(p):
            c = norm(p)
            if c not in WORD_PROTECT and not DOMAIN.match(c):
                cores.append(c)
    if cores:
        mt(cores)
    out = []
    for p in parts:
        if not p:
            continue
        if TAG_RE.fullmatch(p) or not LETTER.search(p):
            out.append(p)
            continue
        lead = p[: len(p) - len(p.lstrip())]
        trail = p[len(p.rstrip()):]
        c = norm(p)
        if c in WORD_PROTECT:
            tr = WORD_PROTECT[c]
        elif DOMAIN.match(c):
            tr = c
        else:
            tr = fix(raw_zh(c))
        out.append(lead + tr + trail)
    return "".join(out)


def en_pages():
    out = []
    for base, dirs, fs in os.walk(os.path.join(ROOT, "en")):
        dirs[:] = [d for d in dirs if d != "assets"]
        for f in sorted(fs):
            if f.endswith(".html"):
                out.append(os.path.relpath(os.path.join(base, f), ROOT).replace(os.sep, "/"))
    return sorted(out)


def page_key(rel):
    return rel[:-5].replace("/", "__")


ATTR_KEYS = [
    ("title", None),
    ("meta:description", ("name", "description")),
    ("meta:keywords", ("name", "keywords")),
    ("meta:og:title", ("property", "og:title")),
    ("meta:og:description", ("property", "og:description")),
    ("meta:twitter:title", ("name", "twitter:title")),
    ("meta:twitter:description", ("name", "twitter:description")),
]


def esc_attr(s):
    return (s.replace("&", "&amp;").replace('"', "&quot;")
             .replace("<", "&lt;").replace(">", "&gt;"))


def get_attrs(text):
    out = {}
    m = re.search(r"<title>(.*?)</title>", text, re.S)
    if m:
        out["title"] = html.unescape(m.group(1)).strip()
    for key, meta in ATTR_KEYS[1:]:
        kind, name = meta
        m = re.search(r'<meta\s+%s="%s"\s+content="([^"]*)"' % (kind, re.escape(name)), text)
        if m:
            out[key] = html.unescape(m.group(1)).strip()
    return out


def ld_strings(text):
    vals = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', text, re.S):
        try:
            data = json.loads(m.group(1))
        except Exception:  # noqa: BLE001
            continue

        def walk(o):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k in ("@type", "@context", "@id", "url", "inLanguage", "item", "target",
                             "image", "logo", "urlTemplate"):
                        continue
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
            elif isinstance(o, str):
                vals.append(o)
        walk(data)
    return vals


def skip_ld(v):
    if not LETTER.search(v):
        return True
    if v in LD_SKIP_VALUES:
        return True
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
        return True
    if v in ("BT Cycle", "Chiyong Kim", "Kim Chiyong"):
        return True
    if v == "BT Cycle operator":
        return False
    return False


LD_OVERRIDE = {
    "김치용": "Chiyong Kim",
    "BT Cycle operator": "BT Cycle 运营者",
    "BitCycleLab operator": "BitCycleLab 运营者",
    "Operator, BT Cycle": "BT Cycle 运营者",
    "Mayer Multiple bands": "梅耶倍数区间",
    "Halving cycle tracks and the Fear & Greed gauge": "减半周期走势与恐惧与贪婪指数",
    "10-day return and 24-hour move": "10日回报与24小时涨跌",
    "DRIP on/off comparison": "股息再投资（DRIP）开启/关闭对比",
    "What does DRIP change?": "DRIP 会改变什么？",
    "Yield comparison at 3–6%": "3–6% 收益率对比",
    "200-week MA and 4-year SMA heat strip": "200周MA与4年SMA热力带",
    "Copy the receiving address from your wallet": "从钱包复制收款地址",
    "Four-stage cycle clock": "四阶段周期时钟",
    "Cycle multiple targets": "周期倍数目标",
    "An exchange account": "一个交易所账户",
    "Who had the best return?": "谁的回报最高？",
    "When should I re-enter after selling?": "卖出后何时重新买入？",
    "How do I check today's Fear & Greed reading?": "如何查看今天的恐惧与贪婪指数读数？",
    "Why is a small test transfer necessary?": "为什么小额测试转账是必要的？",
    "What multiple marks a top?": "什么倍数标志着顶部？",
    "Should I just buy the top of this list?": "我应该只买这份榜单的第一名吗？",
    "Why does the index never reach 90 at a top?": "为什么该指数在顶部从未达到 90？",
    "Divide into ...": "…",
}

# Schema.org enum values and other non-prose strings that must stay as they are.
LD_SKIP_VALUES = {
    "FinanceApplication", "Web", "USD", "KRW", "PT30M", "Offer", "ListItem", "SearchAction",
    "WebSite", "SoftwareApplication", "FAQPage", "Question", "Answer", "Article",
    "BreadcrumbList", "Person", "Organization", "True", "False",
}


def main():
    pages = en_pages()
    page_segs, page_attrs, page_ld = {}, {}, {}
    seg_counter = Counter()
    attr_values = []
    ld_values = []
    for rel in pages:
        raw = open(os.path.join(ROOT, rel), encoding="utf-8").read()
        text = strip_lang_switch(raw)
        segs = [norm(s["inner"]) for s in segments(text)]
        page_segs[rel] = segs
        seg_counter.update(segs)
        page_attrs[rel] = get_attrs(text)
        for k, v in re.findall(r'\b(alt|aria-label|placeholder)="([^"]*)"', text):
            if v and LETTER.search(html.unescape(v)):
                attr_values.append(v)
        page_ld[rel] = ld_strings(text)
        ld_values += page_ld[rel]

    seg_unique = [s for s in seg_counter if seg_counter[s] == 1]
    seg_shared = [s for s in seg_counter if seg_counter[s] > 1]
    attr_unique = list(dict.fromkeys(attr_values))
    ld_unique = [v for v in dict.fromkeys(ld_values) if not skip_ld(v) or v in LD_OVERRIDE]
    print("pages %d | segments %d (unique %d shared %d) | attrs %d | ld %d"
          % (len(pages), len(seg_counter), len(seg_unique), len(seg_shared), len(attr_unique), len(ld_unique)))

    # ---- translate (everything at once so the endpoint batches well)
    todo = list(seg_unique) + list(seg_shared) + [html.unescape(v) for v in attr_unique if v not in LD_OVERRIDE] \
        + [v for rel in pages for v in page_attrs[rel].values()] \
        + [v for v in ld_unique if v not in LD_OVERRIDE]
    mt(todo)
    zh_of = zh_seg

    os.makedirs(TRANS, exist_ok=True)
    os.makedirs(os.path.join(TRANS, "js"), exist_ok=True)

    shared = {s: zh_of(s) for s in seg_shared}
    alts = {}
    for v in attr_unique:
        src = html.unescape(v)
        alts[v] = esc_attr(html.unescape(fix(raw_zh(src)))) if v not in LD_OVERRIDE else LD_OVERRIDE[v]


    for rel in pages:
        key = page_key(rel)
        page = {s: zh_of(s) for s in page_segs[rel] if seg_counter[s] == 1}
        attrs = {}
        for k, v in page_attrs[rel].items():
            attrs[k] = esc_attr(html.unescape(fix(raw_zh(v))))
        ld = {}
        for v in page_ld[rel]:
            if v in LD_OVERRIDE:
                ld[v] = LD_OVERRIDE[v]
            elif not skip_ld(v):
                ld[v] = fix(raw_zh(v))
        out = ["# -*- coding: utf-8 -*-",
               '"""중국어 간체 %s — 원문: %s."""' % (rel, rel), ""]
        out.append("PAGE = " + json.dumps(page, ensure_ascii=False, indent=1))
        if attrs:
            out.append("")
            out.append("ATTRS = " + json.dumps(attrs, ensure_ascii=False, indent=1))
        if ld:
            out.append("")
            out.append("LD = " + json.dumps(ld, ensure_ascii=False, indent=1))
        out.append("")
        open(os.path.join(TRANS, key + ".py"), "w", encoding="utf-8").write("\n".join(out))

    posts_path = os.path.join(TRANS, "_posts.json")
    posts = json.load(open(posts_path, encoding="utf-8")) if os.path.exists(posts_path) else []
    shared_src = ["# -*- coding: utf-8 -*-",
                  '"""중국어 간체 공통 항목: alt/aria-label/placeholder 와 모든 페이지에 반복되는 문구."""', "",
                  "ALTS = " + json.dumps(alts, ensure_ascii=False, indent=1), "",
                  "# 세그먼트 밖에 있는 CTA-box 제목 등 (영문 원문 정규식 → 중국어)",
                  "POST_GLOBAL = " + json.dumps([tuple(x) for x in posts], ensure_ascii=False, indent=1), "",
                  "SHARED = " + json.dumps(shared, ensure_ascii=False, indent=1), ""]
    open(os.path.join(TRANS, "_shared.py"), "w", encoding="utf-8").write("\n".join(shared_src))
    print("written trans/zh: %d page files" % len(pages))


if __name__ == "__main__":
    main()
