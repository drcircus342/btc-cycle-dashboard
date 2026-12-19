#!/usr/bin/env python3
"""Build /de/, /ja/ and /es/ pages from /en/ + translations, and unify the 4-way language switcher
plus hreflang across KO / EN / DE / JA.

Translations live in tools/i18n/trans/<lang>/:
  _shared.py   SHARED = {"Exact English segment": "<translated HTML>"}
  <page>.py    PAGE   = {7: "<translated HTML>", ...}      (segment ids per page)
               ATTRS  = {"title": "...", "meta:description": "...", ...}
               ALTS   = {"Open menu": "...", ...}
               LD     = {"English JSON-LD string": "..."}

Usage:  python3 tools/i18n/build.py [--langs de,ja,es] [--dry]
        After a build, run `python3 tools/prerender-static.py` — build rewrites de/ja pages from
        templates and would otherwise leave their static figures at the previous data reference.
"""
import argparse
import importlib.util
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from segs import segments, strip_lang_switch  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
HERE = os.path.dirname(os.path.abspath(__file__))
SEG_DIR = os.path.join(HERE, "segments")
TRANS = os.path.join(HERE, "trans")
BASE = "https://www.bitcyclelab.com"
LANGS = ["ko", "en", "de", "ja", "es", "zh"]
# hreflang attribute value when it differs from the folder code
HREFLANG = {"zh": "zh-CN"}
CFG = {
    "de": {"html": "de", "locale": "de_DE", "ld": "de-DE"},
    "ja": {"html": "ja", "locale": "ja_JP", "ld": "ja-JP"},
    "es": {"html": "es", "locale": "es_ES", "ld": "es-ES"},
    "zh": {"html": "zh-CN", "locale": "zh_CN", "ld": "zh-CN"},
}


# ---------------------------------------------------------------- helpers
def load_module(path, name):
    if not os.path.exists(path):
        return None
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def page_key(rel):
    k = rel[:-5] if rel.endswith(".html") else rel
    return k.replace("/", "__")


def logical(rel):
    """'en/guides/x.html' -> 'guides/x.html'; 'en/index.html' -> '' (site root of that lang)."""
    p = rel.split("/", 1)[1]
    if p == "index.html":
        return ""
    return p


def rel_for(lang, log):
    if log == "":
        return "index.html" if lang == "ko" else lang + "/index.html"
    return ("" if lang == "ko" else lang + "/") + log


def url_for(lang, log):
    p = rel_for(lang, log)
    # only the directory index becomes a folder URL — a page whose name merely ends
    # in "index.html" (guides/fear-greed-index.html) must stay intact.
    if p == "index.html" or p.endswith("/index.html"):
        p = p[: -len("index.html")]
    return BASE + "/" + p


def exists(lang, log):
    return os.path.exists(os.path.join(ROOT, rel_for(lang, log)))


def en_pages():
    out = []
    for base, dirs, fs in os.walk(os.path.join(ROOT, "en")):
        dirs[:] = [d for d in dirs if d != "assets"]
        for f in sorted(fs):
            if f.endswith(".html"):
                out.append(os.path.relpath(os.path.join(base, f), ROOT).replace(os.sep, "/"))
    return sorted(out)


def all_pages():
    """Every HTML page of the four language trees (repo-relative paths)."""
    out = []
    for lang in LANGS:
        root = ROOT if lang == "ko" else os.path.join(ROOT, lang)
        for base, dirs, fs in os.walk(root):
            dirs[:] = [d for d in dirs if d not in ("assets", ".git", "tools", "qa", "en", "de", "ja", "es", "zh")]
            for f in sorted(fs):
                if f.endswith(".html"):
                    out.append(os.path.relpath(os.path.join(base, f), ROOT).replace(os.sep, "/"))
    return sorted(set(out))


def lang_of(rel):
    head = rel.split("/", 1)[0]
    return head if head in ("en", "de", "ja", "es", "zh") else "ko"


def log_of(rel):
    if rel == "en/index.html" or rel == "de/index.html" or rel == "ja/index.html" or rel == "es/index.html" or rel == "zh/index.html":
        return ""
    if rel == "index.html":
        return ""
    return logical(rel) if lang_of(rel) != "ko" else rel


# ---------------------------------------------------------------- head / SEO
def rewrite_head(text, lang, log, attrs, current=None):
    cfg = CFG[lang]
    url = url_for(lang, log)
    text = re.sub(r'(<html\b[^>]*\blang=")[^"]*(")', r"\g<1>%s\g<2>" % cfg["html"], text, count=1)
    text = re.sub(r'(<link rel="canonical" href=")[^"]*(")', r"\g<1>%s\g<2>" % url, text, count=1)
    text = re.sub(r'(<meta property="og:url" content=")[^"]*(")', r"\g<1>%s\g<2>" % url, text, count=1)
    text = re.sub(r'(<meta property="og:locale" content=")[^"]*(")', r"\g<1>%s\g<2>" % cfg["locale"], text, count=1)

    # hreflang: rebuild the alternate block
    lines = []
    for code in LANGS:
        if exists(code, log) or code == current:
            lines.append('<link rel="alternate" hreflang="%s" href="%s">' % (HREFLANG.get(code, code), url_for(code, log)))
    if exists("ko", log) or current == "ko":
        lines.append('<link rel="alternate" hreflang="x-default" href="%s">' % url_for("ko", log))
    block = "\n".join(lines)
    if re.search(r'<link rel="alternate" hreflang="[^"]*"[^>]*>', text):
        text = re.sub(r'(?:[ \t]*<link rel="alternate" hreflang="[^"]*"[^>]*>\s*\n)+', block + "\n", text, count=1)
    else:
        text = text.replace('<link rel="canonical"', block + '\n<link rel="canonical"', 1)

    # JSON-LD language codes
    text = text.replace('"inLanguage": "en-US"', '"inLanguage": "%s"' % cfg["ld"])
    text = text.replace('"inLanguage": "en"', '"inLanguage": "%s"' % cfg["html"])
    return text


def rewrite_urls(text, lang):
    text = re.sub(r'"/en(/|")', lambda m: '"/%s%s' % (lang, m.group(1)), text)
    text = text.replace(BASE + "/en/", BASE + "/%s/" % lang)
    return text


def apply_ld(text, ld, lang):
    """Translate the human-readable strings inside every JSON-LD block (json-aware)."""
    cfg = CFG[lang]

    def walk(o):
        if isinstance(o, dict):
            out = {}
            for k, v in o.items():
                if k == "inLanguage":
                    out[k] = cfg["ld"] if v == "en-US" else (cfg["html"] if v == "en" else v)
                else:
                    out[k] = walk(v)
            return out
        if isinstance(o, list):
            return [walk(v) for v in o]
        if isinstance(o, str) and ld and o in ld:
            return ld[o]
        return o

    def sub(m):
        raw = m.group(1)
        try:
            data = json.loads(raw)
        except Exception:
            return m.group(0)
        return '<script type="application/ld+json">\n' + json.dumps(walk(data), ensure_ascii=False, indent=2) + '\n</script>'

    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', sub, text, flags=re.S)


def apply_alts(text, alts):
    if not alts:
        return text
    for en, tr in alts.items():
        text = text.replace('alt="%s"' % en, 'alt="%s"' % tr)
        text = text.replace('aria-label="%s"' % en, 'aria-label="%s"' % tr)
        text = text.replace('placeholder="%s"' % en, 'placeholder="%s"' % tr)
    return text


def apply_attrs(text, attrs):
    for key, val in attrs.items():
        if key == "title":
            text = re.sub(r"<title>.*?</title>", "<title>%s</title>" % val, text, count=1, flags=re.S)
        elif key.startswith("meta:"):
            name = key[5:]
            if ":" in name:
                pats = [r'(<meta\s+property="%s"\s+content=")[^"]*(")' % re.escape(name),
                        r'(<meta\s+name="%s"\s+content=")[^"]*(")' % re.escape(name)]
            else:
                pats = [r'(<meta\s+name="%s"\s+content=")[^"]*(")' % re.escape(name),
                        r'(<meta\s+property="%s"\s+content=")[^"]*(")' % re.escape(name)]
            for pat in pats:
                if re.search(pat, text):
                    text = re.sub(pat, lambda m: m.group(1) + val + m.group(2), text, count=1)
                    break
    return text


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


DEFAULT_ALLOW = set("""
btc eth usd krw fdv ath mcap etf defi dex tvl nvt sopr mvrv nupl puell cpi fomc ism gmi tga rrp
jgb mnav usdt usdc dai usde pyusd rlusd xaut paxg buidl usyc l1 l2 irp isa cagr mdd hodl
youtube google coinmetrics coingecko coinpaprika bitstamp bitmex nasdaq telegram lightning
vercel adsense gtm ga4 seo url api json html css sns pdf cex sats satoshi lth sma ema
""".split())


def residual_english(inner, allow):
    """Latin words left in a segment that are not covered by the allow list and are not
    bare tickers/abbreviations (all caps)."""
    txt = re.sub(r"<[^>]+>", " ", inner)
    words = re.findall(r"[A-Za-z][A-Za-z'\-]{2,}", txt)
    return sorted({w for w in words if w.lower() not in allow and not w.isupper()})


def apply_segments(text, page, shared, label, missing, page_str=None, allow=None):
    segs = segments(text)
    shared = {norm(k): v for k, v in shared.items()}
    out = []
    prev = 0
    for i, s in enumerate(segs, 1):
        tr = page.get(i)
        if tr is None and page_str:
            tr = page_str.get(norm(s["inner"]))
        if tr is None:
            tr = shared.get(norm(s["inner"]))
        if tr is None:
            if residual_english(s["inner"], allow or DEFAULT_ALLOW):
                missing.append(s["inner"])
            tr = s["inner"]
        out.append(text[prev:s["start"]])
        out.append(tr)
        prev = s["end"]
    out.append(text[prev:])
    return "".join(out)


# ---------------------------------------------------------------- lang switch
SWITCH_LABEL = {"ko": "Language", "en": "Language", "de": "Sprache", "ja": "言語", "es": "Idioma", "zh": "语言"}


def switch_html(lang, log):
    items = [("ko", "한국어", "KO"), ("en", "English", "EN"), ("de", "Deutsch", "DE"), ("ja", "日本語", "JA"), ("es", "Español", "ES"), ("zh", "中文", "ZH")]
    parts = []
    for code, name, short in items:
        if code != lang and not exists(code, log):
            continue
        href = url_for(code, log)
        cls = ' class="is-active"' if code == lang else ""
        cur = ' aria-current="true"' if code == lang else ""
        hl = HREFLANG.get(code, code)
        parts.append('<a href="%s" hreflang="%s" lang="%s" aria-label="%s"%s%s>%s</a>'
                     % (href, hl, hl, name, cur, cls, short))
    return '<div class="lang-switch" aria-label="%s">%s</div>' % (SWITCH_LABEL.get(lang, "Language"), "".join(parts))


def link_fallback(text, lang):
    """Links to a page that does not exist in this language yet fall back to /en/."""
    def rep(m):
        href = m.group(1)
        path, _, frag = href.partition("#")
        if not path.startswith("/%s/" % lang):
            return m.group(0)
        local = os.path.join(ROOT, path.lstrip("/"))
        if os.path.isdir(local):
            local = os.path.join(local, "index.html")
        if os.path.exists(local):
            return m.group(0)
        en = "/en/" + path[len("/%s/" % lang):]
        en_local = os.path.join(ROOT, en.lstrip("/"))
        if os.path.isdir(en_local):
            en_local = os.path.join(en_local, "index.html")
        if os.path.exists(en_local):
            return 'href="%s%s%s"' % (en, "#" if frag else "", frag)
        return m.group(0)
    return re.sub(r'href="(/[^"]+)"', rep, text)


def apply_switch(text, lang, log):
    return re.sub(r'<div class="lang-switch"[^>]*>.*?</div>', switch_html(lang, log), text, count=1, flags=re.S)


# ---------------------------------------------------------------- build one page
def build_page(lang, rel):
    src = os.path.join(ROOT, rel)
    log = logical(rel)
    raw = open(src, encoding="utf-8").read()
    text = strip_lang_switch(raw)
    key = page_key(rel)
    mod = load_module(os.path.join(TRANS, lang, key + ".py"), "%s_%s" % (lang, key))
    if mod is None:
        return None, None
    shared_mod = load_module(os.path.join(TRANS, lang, "_shared.py"), "%s_shared" % lang)
    shared = getattr(shared_mod, "SHARED", {}) if shared_mod else {}
    page = getattr(mod, "PAGE", {}) if mod else {}
    page_str = {norm(k): v for k, v in page.items() if isinstance(k, str)}
    attrs_tr = getattr(mod, "ATTRS", {}) if mod else {}
    alts_tr = dict(getattr(shared_mod, "ALTS", {}) if shared_mod else {})
    if mod:
        alts_tr.update(getattr(mod, "ALTS", {}))
    ld_tr = getattr(mod, "LD", {}) if mod else {}

    missing = []
    allow = DEFAULT_ALLOW | {w.lower() for w in (getattr(mod, "ALLOW", set()) or set())}
    text = apply_segments(text, page, shared, key, missing, page_str, allow)
    text = apply_attrs(text, attrs_tr)
    text = apply_alts(text, alts_tr)
    text = apply_ld(text, ld_tr, lang)
    text = rewrite_urls(text, lang)
    text = rewrite_head(text, lang, log, attrs_tr, current=lang)
    text = link_fallback(text, lang)
    text = apply_switch(text, lang, log)
    for pat, rep in (getattr(mod, "POST", []) or []):
        text = re.sub(pat, rep, text)
    # page-independent replacements (e.g. sidebar CTA titles that sit outside segments)
    for pair in (getattr(shared_mod, "POST_GLOBAL", []) or []):
        pat, rep = pair
        text = re.sub(pat, rep, text)
    dst = os.path.join(ROOT, rel_for(lang, log))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, "w", encoding="utf-8").write(text)
    return len(missing), missing


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--langs", default="de,ja")
    ap.add_argument("--only", default="", help="comma separated page keys to build")
    args = ap.parse_args()
    report = []
    for lang in [l for l in args.langs.split(",") if l]:
        for rel in en_pages():
            key = page_key(rel)
            if args.only and key not in args.only.split(","):
                continue
            n, missing = build_page(lang, rel)
            if n is None:
                continue
            report.append((lang, rel, n, missing))
            print("%-3s %-48s missing %3d" % (lang, rel, n))
    # write the missing-text worklist
    with open(os.path.join(HERE, "missing.txt"), "w", encoding="utf-8") as f:
        for lang, rel, n, missing in report:
            if not missing:
                continue
            f.write("== %s %s (%d)\n" % (lang, rel, n))
            for m in missing:
                f.write("   " + re.sub(r"\s+", " ", m)[:160] + "\n")
    total = sum(r[2] for r in report)
    print("missing total", total)


if __name__ == "__main__":
    main()
