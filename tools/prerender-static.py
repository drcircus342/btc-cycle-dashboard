#!/usr/bin/env python3
"""정적 값 사전 렌더 — 크롤러·자바스크립트 없는 방문자에게도 최신 값이 보이게 한다.

역할
  1) assets/data/cycle-metrics.json·altcoins-snapshot.json에서 기준값을 읽는다.
  2) index·bottom·peak·halving(한·영)의 초기 HTML 숫자와 기준 시각을 같은 값으로 다시 쓴다.
  3) altcoins.html의 TOP 30 표·카드·KPI를 스냅샷으로 정적으로 채운다(JS가 없어도 표가 보임).

실행
    python3 tools/prerender-static.py            # 쓰기
    python3 tools/prerender-static.py --check    # 바뀔 내용만 확인

GitHub Actions(.github/workflows/refresh-data.yml)가 데이터 갱신 뒤 이 스크립트를 실행하고 커밋하면
Vercel이 다시 배포한다. 기준일은 실행일(한국 시간)이며, 가격은 cycle-metrics.json의 최신 일봉 종가다.

· GitHub Actions 에서 실행될 때는(그리고 워크플로가 정식 스텝으로 갱신하는 경우가 아닐 때만)
  수동 스냅샷 3종(btc-history·gold-btc-cycles·st-*)을 tools/refresh-manual-snapshots.py 로 함께 갱신한다.
  (워크플로 파일은 GitHub App workflows 권한이 없어 push 로 고칠 수 없어 이 자리에 붙였다)
"""
import datetime as dt
import json
import math
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECK = "--check" in sys.argv

CYCLE = json.load(open(os.path.join(ROOT, "assets/data/cycle-metrics.json"), encoding="utf-8"))
ALT = json.load(open(os.path.join(ROOT, "assets/data/altcoins-snapshot.json"), encoding="utf-8"))

KST = dt.timezone(dt.timedelta(hours=9))
NOW = dt.datetime.now(KST)
TODAY = NOW.date()
AS_OF = dt.date.fromisoformat(CYCLE["now"]["date"])          # 시세 기준일(최신 일봉)
ATH_DATE = dt.date(2025, 10, 6)
H4 = dt.date(2024, 4, 20)
H5 = dt.date(2028, 5, 16)
FX = ALT.get("fx_usd_krw") or 1323

PRICE = CYCLE["now"]["price"]
ATH = 126080
MDD = (PRICE / ATH - 1) * 100
RECOVER = (ATH / PRICE - 1) * 100
KRW = round(PRICE * FX)
R200 = CYCLE["now"]["ratio200w"]
MAYER = CYCLE["now"]["mayer"]
Z = CYCLE["now"]["z"]
MVRV = CYCLE["now"]["mvrv"]
PI = CYCLE["now"]["piSpread"]
MA200W = CYCLE["now"]["ma1400"]
DAYS_ATH = (TODAY - ATH_DATE).days
DAYS_H4 = (TODAY - H4).days
MONTHS_H4 = DAYS_H4 / 30.44
DAYS_H5 = (H5 - TODAY).days
PROGRESS = round(DAYS_H4 / 1458 * 100)

# 사이트 공통 기준 표기
KO_REF = f"{AS_OF:%Y.%m.%d} 종가"
EN_REF = f"{AS_OF:%b} {AS_OF.day}, {AS_OF.year} close"
KO_STAMP = f"기준 데이터(마지막 성공값) · {KO_REF} 기준"
EN_STAMP = f"Reference data (last successful value) · {EN_REF}"
ES_MON = ["", "ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
DE_REF = f"{AS_OF:%d.%m.%Y} Schluss"
ES_REF = f"{AS_OF.day} {ES_MON[AS_OF.month]} {AS_OF.year} cierre"
JA_REF = f"{AS_OF.year}年{AS_OF.month}月{AS_OF.day}日 終値"
ZH_REF = f"{AS_OF.year} 年 {AS_OF.month} 月 {AS_OF.day} 日收盘"
REF = {"ko": KO_REF, "en": EN_REF, "de": DE_REF, "ja": JA_REF, "es": ES_REF, "zh": ZH_REF}
STAMP = {"ko": KO_STAMP, "en": EN_STAMP,
         "de": f"Referenzdaten (letzter bestätigter Wert) · Stand {DE_REF}",
         "ja": f"基準データ（最後に取得できた値）・{JA_REF}時点",
         "es": f"Datos de referencia (último valor correcto) · cierre del {ES_REF}",
         "zh": f"参考数据（最后成功值） · {ZH_REF}"}
L10N = {
    "ko": {"marcap": "시가총액", "fdv": "FDV", "circ": "유통", "h24": "24시간", "d10": "10일",
           "vsath": "고점 대비", "trend": "10일 흐름", "days": "일", "month": "개월",
           "monthsuf": "개월차", "upof30": "30개 중", "domworse": "높을수록 알트에 불리"},
    "en": {"marcap": "Market cap", "fdv": "FDV", "circ": "circ", "h24": "24h", "d10": "10d",
           "vsath": "vs ATH", "trend": "10-day trend", "days": "days", "month": "months",
           "monthsuf": "month", "upof30": "up out of 30", "domworse": "higher is worse for altcoins"},
    "de": {"marcap": "Marktkapitalisierung", "fdv": "FDV", "circ": "Umlauf", "h24": "24 Std.", "d10": "10 Tage",
           "vsath": "vs. ATH", "trend": "10-Tage-Trend", "days": "Tage", "month": "Monate",
           "monthsuf": "Monat", "upof30": "im Plus von 30", "domworse": "höher ist schlechter für Altcoins"},
    "ja": {"marcap": "時価総額", "fdv": "FDV", "circ": "流通", "h24": "24時間", "d10": "10日",
           "vsath": "高値比", "trend": "10日の推移", "days": "日", "month": "か月",
           "monthsuf": "か月目", "upof30": "30銘柄中", "domworse": "高いほどアルトに不利"},
    "es": {"marcap": "Capitalización", "fdv": "FDV", "circ": "circ", "h24": "24 h", "d10": "10 d",
           "vsath": "vs ATH", "trend": "tendencia a 10 días", "days": "días", "month": "meses",
           "monthsuf": "mes", "upof30": "suben de 30", "domworse": "cuanto más alta, peor para las altcoins"},
    "zh": {"marcap": "市值", "fdv": "FDV", "circ": "流通", "h24": "24 小时", "d10": "10 天",
           "vsath": "较历史高点", "trend": "10 日趋势", "days": "天", "month": "个月",
           "monthsuf": "个月", "upof30": "30 个中", "domworse": "越高对山寨币越不利"},
}


def days_txt(n, lang):
    if lang == "ko":
        return f"{n:,}일"
    if lang == "ja":
        return f"{n:,}日"
    return f"{n:,} " + LANG_DAYS[lang]


LANG_DAYS = {"en": "days", "de": "Tage", "ja": "日", "es": "días", "zh": "天"}


def fx_line(lang):
    if lang == "ko":
        return f"1달러 = {FX:,.0f}원 · CoinGecko 시세 기준 · {KO_REF} 기준"
    if lang == "de":
        return f"1 USD = {FX:,.0f} ₩ · laut CoinGecko-Kursen · Stand {DE_REF}"
    if lang == "ja":
        return f"1ドル = {FX:,.0f}ウォン・CoinGeckoのレート・{JA_REF}時点"
    if lang == "es":
        return f"₩{FX:,.0f} por USD · cotizaciones de CoinGecko · cierre del {ES_REF}"
    if lang == "zh":
        return f"每美元 ₩{FX:,.0f} · 来自 CoinGecko 报价 · {ZH_REF}"
    return f"₩{FX:,.0f} per USD · from CoinGecko quotes · {EN_REF}"


def won(n):
    return f"₩{n:,.0f}"


def usd(n):
    return f"${n:,.0f}"


# ---------------------------------------------------------------- HTML 조각
def esc(s):
    return (str("" if s is None else s)
            .replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;").replace("'", "&#39;"))


def fmt_pct(v, digits=2):
    if v is None:
        return "—"
    return ("+" if v > 0 else "") + f"{v:.{digits}f}%"


def fmt_usd(v):
    if v is None:
        return "—"
    a = abs(v)
    d = 0 if a >= 1000 else 2 if a >= 10 else 3 if a >= 0.1 else 4 if a >= 0.001 else 6 if a >= 1e-5 else 8
    return "$" + f"{v:,.{d}f}"


def fmt_cap(v):
    if v is None:
        return "—"
    if v >= 1e12:
        return f"${v/1e12:.2f}T"
    if v >= 1e9:
        return f"${v/1e9:.1f}B"
    if v >= 1e6:
        return f"${v/1e6:.0f}M"
    return f"${v/1e3:,.0f}K"


def cls(v):
    return "" if v is None else "up" if v > 0 else "down" if v < 0 else ""


def spark_svg(series, label):
    pts = [p for p in series if p is not None]
    if len(pts) < 2:
        return ""
    mn, mx = min(pts), max(pts)
    W, H, P = 96, 28, 3
    span = (mx - mn) or 1
    step = (W - P * 2) / (len(pts) - 1)
    d = ""
    for j, v in enumerate(pts):
        x = P + step * j
        y = H - P - ((v - mn) / span) * (H - P * 2)
        d += ("L" if j else "M") + f"{x:.1f} {y:.1f}"
    lx_, ly_ = P + step * (len(pts) - 1), H - P - ((pts[-1] - mn) / span) * (H - P * 2)
    direction = "up" if pts[-1] >= pts[0] else "down"
    return ('<span class="alt-spark ' + direction + '"><svg width="96" height="28" viewBox="0 0 96 28" role="img" aria-label="'
            + label + '"><path class="ln" d="' + d + '"/><circle class="dot-end" cx="%.1f" cy="%.1f" r="1.9"/></svg></span>'
            % (lx_, ly_))


RISK = {"meme": {"ko": "밈·고변동", "en": "meme · high vol", "de": "Meme · hohe Vola", "ja": "ミーム・高変動", "es": "meme · alta volatilidad", "zh": "迷因·高波动"},
        "low-liq": {"ko": "유동성 낮음", "en": "thin liquidity", "de": "geringe Liquidität", "ja": "流動性が薄い", "es": "liquidez baja", "zh": "流动性低"},
        "high": {"ko": "고위험", "en": "high risk", "de": "hohes Risiko", "ja": "高リスク", "es": "alto riesgo", "zh": "高风险"}}

# 중국어판 altcoin 표시 이름(코인명 · 분류) — 영문 이름·분류를 그대로 쓰지 않기 위한 짧은 사전
ALT_ZH = {
    "ETH": "以太坊 · L1 · 智能合约", "BNB": "币安币 · L1 · 交易所链", "XRP": "瑞波币 · L1 · 支付",
    "SOL": "Solana · L1 · 高吞吐量链", "TRX": "波场 · L1 · TRON", "HYPE": "Hyperliquid · L1 · 链上交易所",
    "ZEC": "Zcash · 隐私币", "LEO": "LEO Token · 交易所代币", "DOGE": "狗狗币 · Meme · 原创",
    "XMR": "门罗币 · 隐私币", "LINK": "Chainlink · 预言机 · 数据", "ADA": "艾达币 · L1 · Cardano",
    "XLM": "Stellar · L1 · 支付", "BCH": "比特币现金 · L1 · 比特币分叉", "LTC": "莱特币 · 支付 · 比特币分叉",
    "NEAR": "NEAR Protocol · L1 · AI 友好链", "CC": "Canton · 机构链", "UNI": "Uniswap · DeFi · DEX",
    "AVAX": "Avalanche · L1 · 子网", "SUI": "Sui · L1 · Move 语言", "GRAM": "Gram（前 Toncoin）· L1 · Telegram 生态",
    "HBAR": "Hedera · L1 · 企业级哈希图", "TAO": "Bittensor · AI · 去中心化训练", "SHIB": "柴犬币 · Meme",
    "QNT": "Quant · 基础设施 · 互操作性", "CRO": "Cronos · L1 · Crypto.com 链", "ENA": "Ethena · DeFi · 合成美元",
    "PEPE": "Pepe · Meme", "OKB": "OKB · 交易所代币 · OKX", "VVV": "Venice Token · AI · Venice",
}


def alt_rows(lang):
    out = []
    for i, c in enumerate(ALT["coins"][:30]):
        rank = c.get("rank") or i + 1
        label = c["category_label"] if lang == "ko" else (c.get("category_label_en") or c["category_label"])
        risk = c.get("risk")
        badge = ""
        if risk:
            t = RISK.get(risk, RISK["high"])[lang]
            badge = '<span class="alt-badge%s">%s</span>' % (" is-meme" if risk == "meme" else "", t)
        price = c.get("price")
        cap = c.get("market_cap")
        fdv = c.get("fdv")
        ch10 = c.get("change_10d")
        ch24 = c.get("change_24h")
        ath_chg = c.get("ath_change")
        cap_parts = ['<span class="num">' + fmt_cap(cap) + "</span>"]
        if fdv and cap:
            ratio = cap / fdv * 100
            cap_parts.append('<span class="alt-cap-sub">FDV ' + fmt_cap(fdv)
                             + ("" if ratio >= 99.5 else (" · " + L10N[lang]["circ"] + " %d%%") % round(ratio))
                             + "</span>")
        series = [p.get("p") for p in (c.get("spark") or [])]
        out.append(
            '<tr class="%s">' % ("is-top3" if rank <= 3 else "")
            + '<td><span class="alt-rank">%d</span></td>' % rank
            + '<td><div class="alt-coin-cell"><span class="alt-tick" aria-hidden="true">%s</span>' % esc(c["symbol"][:4])
            + '<span><span class="alt-nm">%s %s</span>' % (esc(c["symbol"]), badge)
            + '<span class="alt-sub">%s</span></span></div></td>' % esc(
                ALT_ZH.get(c["symbol"]) or (c["name"] + " · " + label) if lang == "zh" else c["name"] + " · " + label)
            + '<td class="num">%s</td>' % fmt_usd(price)
            + "<td>" + "".join(cap_parts) + "</td>"
            + '<td class="num %s">%s</td>' % (cls(ch10), fmt_pct(ch10))
            + '<td class="num %s">%s</td>' % (cls(ch24), fmt_pct(ch24))
            + '<td class="num %s">%s</td>' % ("down" if ath_chg is not None and ath_chg < -80 else "",
                                               fmt_pct(ath_chg, 1))
            + "<td>" + spark_svg(series, L10N[lang]["trend"]) + "</td>"
            + "</tr>")
    return "\n".join(out)


def alt_cards(lang):
    out = []
    t_cap, t_fdv, t_circ = L10N[lang]["marcap"], L10N[lang]["fdv"], L10N[lang]["circ"]
    for i, c in enumerate(ALT["coins"][:30]):
        rank = c.get("rank") or i + 1
        label = c["category_label"] if lang == "ko" else (c.get("category_label_en") or c["category_label"])
        risk = c.get("risk")
        badge = ""
        if risk:
            t = RISK.get(risk, RISK["high"])[lang]
            badge = '<span class="alt-badge%s">%s</span>' % (" is-meme" if risk == "meme" else "", t)
        cap, fdv = c.get("market_cap"), c.get("fdv")
        series = [p.get("p") for p in (c.get("spark") or [])]
        ath_chg = c.get("ath_change")
        out.append(
            '<div class="alt-card"><div class="alt-card-top">'
            + '<span class="alt-rank">%d</span>' % rank
            + '<span class="alt-card-id"><b>%s</b><span>%s%s</span></span>' % (
                esc(c["symbol"]),
                esc(ALT_ZH.get(c["symbol"]) or (c["name"] + " · " + label) if lang == "zh" else c["name"] + " · " + label),
                badge)
            + '<span class="alt-card-price">%s</span></div>' % fmt_usd(c.get("price"))
            + '<div class="alt-card-mid"><span class="alt-cat-line">%s %s%s</span>%s</div>'
              % (t_cap, fmt_cap(cap), (" · " + t_fdv + " " + fmt_cap(fdv)) if fdv else "",
                 spark_svg(series, L10N[lang]["trend"]))
            + '<div class="alt-card-bot">'
            + '<span>' + L10N[lang]["d10"] + '<b class="%s">%s</b></span>' % (cls(c.get("change_10d")), fmt_pct(c.get("change_10d")))
            + '<span>' + L10N[lang]["h24"] + '<b class="%s">%s</b></span>' 
              % (cls(c.get("change_24h")), fmt_pct(c.get("change_24h")))
            + '<span>%s<b>%s</b></span>' % (t_cap, fmt_cap(cap))
            + '<span>%s<b class="%s">%s</b></span>' % (L10N[lang]["vsath"],
                                                        "down" if ath_chg is not None and ath_chg < 0 else "",
                                                        fmt_pct(ath_chg, 0))
            + "</div></div>")
    return "\n".join(out)


def kpis():
    coins = ALT["coins"][:30]
    vals = [c["change_10d"] for c in coins if c.get("change_10d") is not None]
    vals.sort()
    med = None
    if vals:
        n = len(vals)
        med = vals[(n - 1) // 2] if n % 2 else (vals[n // 2 - 1] + vals[n // 2]) / 2
    up = sum(1 for v in vals if v > 0)
    best = max(coins, key=lambda c: c["change_10d"] if c.get("change_10d") is not None else -999)
    return {
        "up": f"{up} / {len(vals)}" if vals else "—",
        "median": fmt_pct(med),
        "median_cls": cls(med),
        "best": fmt_pct(best.get("change_10d")),
        "best_cls": cls(best.get("change_10d")),
        "best_sym": best["symbol"],
        "dom": f"{ALT['btc_dominance']:.1f}%" if ALT.get("btc_dominance") else "—",
        "dom2": f"{ALT['btc_dominance']:.2f}%" if ALT.get("btc_dominance") else "—",
    }


# ---------------------------------------------------------------- 패치 도구
def set_span(html, el_id, text, tag=None):
    """id가 붙은 요소의 안쪽 텍스트를 바꾼다(안에 다른 태그가 없는 경우)."""
    pat = re.compile(r'(<([a-zA-Z0-9]+)\b[^>]*\bid="%s"[^>]*>)(.*?)(</\2>)' % re.escape(el_id), re.S)
    new, n = pat.subn(lambda m: m.group(1) + text + m.group(4), html)
    if not n:
        print(f"  ! id not found: {el_id}")
    return new


def set_left(html, el_id, val, prop="left"):
    """id가 붙은 요소의 인라인 style 안 left/width 퍼센트 값을 바꾼다."""
    pat = re.compile(r'(id="%s"[^>]*?style="[^"]*?%s:\s*)[0-9.]+%%' % (re.escape(el_id), prop))
    out, n = pat.subn(lambda m: m.group(1) + f"{val:.1f}%", html)
    if not n:
        print(f"  ! style '{prop}' not found: {el_id}")
    return out


def set_text(html, old, new, count=0):
    if old not in html:
        print(f"  ! text not found: {old[:60]!r}")
        return html
    return html.replace(old, new, count) if count else html.replace(old, new)


def patch_altcoins(path, lang):
    s = open(path, encoding="utf-8").read()
    s = re.sub(r'(<tbody id="altRows">)(.*?)(</tbody>)', lambda m: m.group(1) + "\n" + alt_rows(lang) + "\n          " + m.group(3), s, flags=re.S)
    s = re.sub(r'(<div class="alt-cards" id="altCards">)(.*?)(</div>\s*\n\s*<div class="table-note">)',
               lambda m: m.group(1) + "\n" + alt_cards(lang) + "\n      " + m.group(3), s, flags=re.S)
    k = kpis()
    basis_iso = ALT.get("basis_date", "")
    b = dt.date.fromisoformat(basis_iso) if basis_iso else None
    ko = lang == "ko"
    s = set_span(s, "altBasisNote", (f"{b:%Y-%m-%d}" if b else "—"), "span")
    basis_txt = "—"
    if b:
        basis_txt = {"ko": f"{b:%Y-%m-%d} 일봉", "en": f"{b:%b} {b.day}, {b.year} close",
                     "de": f"{b.day}. {b.month}. {b.year} Schluss", "ja": f"{b.year}年{b.month}月{b.day}日 終値",
                     "es": f"cierre del {b.day} {ES_MON[b.month]} {b.year}",
                     "zh": f"{b.year} 年 {b.month} 月 {b.day} 日收盘"}[lang]
    s = set_span(s, "altBasisFact", basis_txt)
    s = set_span(s, "altKpiUp", k["up"])
    s = set_span(s, "altKpiUpSub", L10N[lang]["upof30"])
    s = set_span(s, "altKpiMedian", k["median"])
    s = set_span(s, "altKpiBest", k["best"])
    s = set_span(s, "altKpiBestSub", k["best_sym"])
    s = set_span(s, "altKpiDom", k["dom"])
    s = set_span(s, "altKpiDomSub", L10N[lang]["domworse"])
    s = set_span(s, "altDomValue", k["dom2"])
    s = set_span(s, "altStatusText", {"ko": f"기준 데이터 · {ALT.get('as_of_utc')} 갱신 · 저장된 스냅샷",
                                      "en": f"Saved snapshot · updated {ALT.get('as_of_utc')}",
                                      "de": f"Gespeicherter Snapshot · aktualisiert {ALT.get('as_of_utc')}",
                                      "ja": f"保存されたスナップショット・{ALT.get('as_of_utc')} 更新",
                                      "es": f"Instantánea guardada · actualizada {ALT.get('as_of_utc')}",
                                      "zh": f"已保存快照 · 更新于 {ALT.get('as_of_utc')}"}[lang])
    s = set_span(s, "fxSource", fx_line(lang))
    open(path, "w", encoding="utf-8").write(s)
    return len(ALT["coins"][:30])


# 상단 3개 박스(지금 사이클 위치·반감기 타임라인·파워법칙 대비)의 정적 값.
# JS(cycle-charts.js paintTop)와 같은 기준·같은 식으로 계산한다.
CYC_BAND = CYCLE["now"]["band"]
CYC_MODEL = CYCLE["now"]["model"]
CYC_LOW = CYCLE["now"]["low"]
CYC_RTREND = CYCLE["now"]["ratioTrend"]
CYC_RLOW = CYCLE["now"]["ratioLow"]
CYC_SPAN = 1458
CYC_LOW_USD = 40832          # 이번 사이클 최저(장중, 2026-12-05)
CYC_LOW_ISO = "2026-12-05"


def _lv_band(b):
    return 0 if b < 2 else (1 if b < 4 else 3)


def _lv_gt2(v, a, b):
    return 0 if v < a else (1 if v < b else 3)


def _lv_gt3(v, a, b, c):
    return 0 if v <= a else (1 if v < b else (2 if v < c else 3))


def _logx(r):
    lo, hi = math.log10(0.2), math.log10(2.5)
    v = (math.log10(max(r, 0.0001)) - lo) / (hi - lo) * 100
    return max(2.0, min(97.0, v))


def patch_cycle_top(s, lang):
    """index.html·en/de/ja index 상단 3개 박스의 초기값을 최신 데이터로 다시 쓴다."""
    ko = lang == "ko"
    lv = [
        _lv_band(CYC_BAND),
        _lv_gt2(R200, 1, 2),
        _lv_gt3(MAYER, 0.8, 2.4, 2.4),
        _lv_gt3(Z, 0.5, 2, 3),
        _lv_gt2(PI, 0, 10),
    ]
    avg = sum(lv) / len(lv)
    green = lv.count(0)
    ZONE = {
        "ko": ["바닥·저평가 구간", "저평가~중립 구간", "중립 구간", "매도 검토 구간", "과열 구간"],
        "en": ["Bottom · cheap zone", "Cheap to neutral", "Neutral zone", "Sell-review zone", "Overheated zone"],
        "de": ["Boden · günstige Zone", "Günstig bis neutral", "Neutral", "Verkauf prüfen", "Überhitzt"],
        "ja": ["底値 · 割安ゾーン", "割安〜中立", "中立", "売却検討ゾーン", "過熱ゾーン"],
        "es": ["Suelo · zona barata", "Barato a neutral", "Zona neutral", "Zona de revisar venta", "Zona de sobrecalentamiento"],
        "zh": ["底部 · 廉价区", "廉价至中性", "中性区", "考虑卖出区", "过热区"],
    }
    U6 = {"ko": "6개 지표 중 초록 {0} · 공포·탐욕 확인 중", "en": "{0} of 6 green · loading Fear & Greed",
          "de": "{0} von 6 grün · Fear &amp; Greed lädt", "ja": "6つ中{0}つが緑 · 恐怖強欲指数を読み込み中",
          "es": "{0} de 6 en verde · cargando Miedo y Codicia",
          "zh": "6 个指标中 {0} 个绿色 · 正在加载恐惧与贪婪"}
    NOWT = {"ko": "{0:,}일 · {1}%", "en": "{0:,} days · {1}%", "de": "{0:,} Tage · {1}%", "ja": "{0:,}日 · {1}%", "es": "{0:,} días · {1}%",
            "zh": "{0:,}天 · {1}%"}
    MULT = {"ko": "배", "en": "x", "de": "×", "ja": "倍", "es": "×", "zh": "倍"}
    WHERE = {
        "ko": ("지지선 아래", "지지선~추세선 사이", "추세선 위", "과열권"),
        "en": ("below the Low line", "between Low and trend", "above the trend line", "overheated"),
        "de": ("unter der Low-Linie", "zwischen Low und Trend", "über der Trendlinie", "überhitzt"),
        "ja": ("サポート線の下", "サポート線とトレンド線の間", "トレンド線の上", "過熱圏"),
        "es": ("por debajo de la línea Low", "entre Low y la tendencia", "por encima de la línea de tendencia", "sobrecalentado"),
        "zh": ("低于支撑线", "支撑线与趋势线之间", "趋势线之上", "过热区"),
    }
    LOWL = {"ko": "지지선 {0:.2f}배", "en": "Low {0:.2f}x", "de": "Low {0:.2f}×", "ja": "サポート線 {0:.2f}倍", "es": "Low {0:.2f}x", "zh": "支撑线 {0:.2f}倍"}
    MODL = {"ko": "추세선 1.00배", "en": "Trend 1.00x", "de": "Trend 1.00×", "ja": "トレンド線 1.00倍", "es": "Tendencia 1.00x", "zh": "趋势线 1.00倍"}
    LOWD = {"ko": "%Y.%m.%d", "en": "%b %-d, %Y", "de": "%d.%m.%Y", "ja": "%Y年%-m月%-d日", "es": "d MMM YYYY", "zh": "%Y年%-m月%-d日"}
    txt = ZONE[lang]
    css = ["green", "green", "yellow", "orange", "red"]
    i = 0 if avg < 0.5 else 1 if avg < 1.25 else 2 if avg < 1.75 else 3 if avg < 2.5 else 4
    s = re.sub(r'(<div class="cyc-pos-badge)( is-[a-z]+)?"?( id="posBadge")',
               lambda m: m.group(1) + " is-" + css[i] + '"' + m.group(3), s, count=1)
    s = set_span(s, "posBadge", txt[i])
    s = set_span(s, "posBadgeSub", U6[lang].format(green))
    s = set_left(s, "posPin", 12.5 + avg * 25)

    since_x = DAYS_H4 / CYC_SPAN * 100
    peak_x = (ATH_DATE - H4).days / CYC_SPAN * 100
    s = set_left(s, "tlFill", since_x, "width")
    s = set_left(s, "tlNow", since_x)
    s = set_left(s, "tlNowLb", since_x)
    s = set_left(s, "tlPeakTick", peak_x)
    s = set_left(s, "tlPeakLb", peak_x)
    s = set_span(s, "tlNowText", NOWT[lang].format(DAYS_H4, PROGRESS))

    low_mult = CYC_LOW / CYC_MODEL
    s = set_left(s, "plPin", _logx(CYC_RTREND))
    s = set_left(s, "plLowMark", _logx(low_mult))
    s = set_left(s, "plModelMark", _logx(1))
    s = set_span(s, "plRatio", f"{CYC_RTREND:.2f}" + MULT[lang])
    w = WHERE[lang]
    where = w[0] if CYC_RLOW < 1 else (w[1] if CYC_RTREND < 1 else (w[2] if CYC_RTREND < 1.6 else w[3]))
    s = set_span(s, "plWhere", where)
    s = set_span(s, "plLowMark", LOWL[lang].format(low_mult))
    s = set_span(s, "plModelMark", MODL[lang])
    s = set_span(s, "plModel", fmt_usd(CYC_MODEL))
    s = set_span(s, "plLow", fmt_usd(CYC_LOW))
    s = set_span(s, "posMa200w", f"{R200:.2f}" + MULT[lang])

    # 지지선·추세선까지 남은 거리
    if PRICE > 0:
        up_low = (CYC_LOW / PRICE - 1) * 100
        up_model = (CYC_MODEL / PRICE - 1) * 100
        s = set_span(s, "plUpLow", f"{up_low:+.0f}%")
        s = set_span(s, "plUpModel", f"{up_model:+.0f}%")

    # 이번 사이클 최저(사이트 공통 기준값 40,832 · 2026-12-05)와 고점 대비 낙폭.
    # 더 낮은 값이 찍히면 그 값이 최저가 된다(cycle-charts.js paintTop과 같은 규칙).
    low_p = min(CYC_LOW_USD, PRICE)
    low_iso = f"{TODAY:%Y-%m-%d}" if low_p < CYC_LOW_USD else CYC_LOW_ISO
    low_dt = dt.date.fromisoformat(low_iso)
    s = set_span(s, "tlLow", usd(low_p))
    s = set_span(s, "tlLowDate", {"ko": f"{low_dt:%Y.%m.%d}", "en": f"{low_dt:%b} {low_dt.day}, {low_dt.year}",
                                  "de": f"{low_dt:%d.%m.%Y}", "ja": f"{low_dt.year}年{low_dt.month}月{low_dt.day}日",
                                  "es": f"{low_dt.day} {ES_MON[low_dt.month]} {low_dt.year}",
                                  "zh": f"{low_dt.year} 年 {low_dt.month} 月 {low_dt.day} 日"}[lang])
    s = set_span(s, "tlLowMdd", f"{(low_p / ATH - 1) * 100:+.1f}%".replace("-", "−"))
    return s


# ---------------------------------------------------------------- 1개월 전 수치
# 6개 신호등 카드 맨 아래 줄 — cycle-metrics.json의 monthAgo(30일 전) 그때 수치와 신호등 점.
# cycle-charts.js의 monthLine()·paintDiffs()와 같은 마크업을 쓴다.
MONTH_LABEL = {"ko": "1개월 전", "en": "1m ago", "de": "Vormonat", "ja": "1か月前", "es": "Hace 1 mes", "zh": "1个月前"}
MONTH_UNIT = {"ko": "배", "en": "×", "de": "×", "ja": "倍", "es": "×", "zh": "倍"}


def lv_band(band):
    if band is None:
        return None
    return "green" if band < 2 else ("yellow" if band < 4 else "red")


def lv_200w(r):
    return None if r is None else ("green" if r < 1 else ("yellow" if r < 2 else "red"))


def lv_mayer(v):
    return None if v is None else ("green" if v <= 0.8 else ("yellow" if v < 2.4 else "red"))


def lv_z(v):
    if v is None:
        return None
    return "green" if v <= 0.5 else ("yellow" if v < 2 else ("orange" if v < 3 else "red"))


def lv_pi(v):
    return None if v is None else ("green" if v < 0 else ("yellow" if v < 10 else "red"))


def set_month_ago(html, el_id, text, lv, label):
    """카드 맨 아래 줄을 '1개월 전 + 신호등 점 + 그때 수치'로 바꾼다.
    이 span은 카드(<a>)의 마지막 요소라 </span></a>까지를 경계로 삼아 안쪽 span을 안전하게 갈아 끼운다."""
    if text is None:
        inner, cls = "—", "cyc-sum-d"
    else:
        inner = '<span class="cyc-dl">%s</span><i class="cyc-dot"></i>%s' % (label, text)
        cls = "cyc-sum-d" + ((" is-" + lv) if lv else "")
    pat = re.compile(r'<span class="cyc-sum-d[^"]*" id="%s">.*?</span>(\s*</a>)' % re.escape(el_id), re.S)
    out, n = pat.subn(lambda m: '<span class="%s" id="%s">%s</span>%s' % (cls, el_id, inner, m.group(1)), html, count=1)
    if not n:
        print(f"  ! month-ago span not found: {el_id}")
    return out


def patch_diffs(s, lang):
    m1 = CYCLE.get("monthAgo")
    if not m1:
        print("  ! monthAgo missing in cycle-metrics.json")
        return s
    label, unit = MONTH_LABEL[lang], MONTH_UNIT[lang]

    def num(v, dp, u=""):
        return None if v is None else f"{v:.{dp}f}" + u

    rows = [
        ("diffBand", num(m1.get("ratioTrend"), 2, unit), lv_band(m1.get("band"))),
        ("diffMa200w", num(m1.get("ratio200w"), 2, unit), lv_200w(m1.get("ratio200w"))),
        ("diffMayer", num(m1.get("mayer"), 2, unit), lv_mayer(m1.get("mayer"))),
        ("diffZ", num(m1.get("z"), 2), lv_z(m1.get("z"))),
        # 상단 카드 sumPi와 같은 정수 % (예: -49.5% → -50%)
        ("diffPi", None if m1.get("piSpread") is None else f"{m1['piSpread']:.0f}%", lv_pi(m1.get("piSpread"))),
    ]
    for el_id, text, lv in rows:
        s = set_month_ago(s, el_id, text, lv, label)
    return s



# ---------------------------------------------------------------- 50주선 미분 정적값
# sma50-deriv.js와 같은 식(주간 표본 series로 50주선·1차/2차 미분·신호 상태)을 미리 계산해
# 자바스크립트가 없어도 상단 배지·KPI·해설이 실제 값으로 보이게 한다.
def _sma50_calc():
    pr = CYCLE["series"]["p"]
    n = len(pr)
    ma = [None] * n
    d1 = [None] * n
    d1s = [None] * n
    d2 = [None] * n
    for i in range(49, n):
        ma[i] = sum(pr[i - 49:i + 1]) / 50.0
    for i in range(50, n):
        d1[i] = (ma[i] / ma[i - 1] - 1) * 100
    for i in range(53, n):
        d1s[i] = sum(d1[i - k] for k in range(4)) / 4.0
    for i in range(54, n):
        d2[i] = d1s[i] - d1s[i - 1]
    state = "CASH"
    for i in range(52, n):
        if state == "CASH" and d1[i] > 0 and d1[i - 1] > 0 and d1[i - 2] <= 0:
            state = "BTC"
        elif state == "BTC" and d1[i] < 0 and d1[i - 1] < 0 and d1[i - 2] >= 0:
            state = "CASH"
    return ma[-1], d1[-1], d2[-1], state


SMA50_VAL, SMA50_D1, SMA50_D2, SMA50_STATE = _sma50_calc()
SMA50_T = {
    "ko": {"buy": "매수 · 상승 추세", "sell": "매도 · 현금 대기", "early": "하락 둔화 · 조기 관찰",
           "perWeek": "%/주", "ppPerWeek": "%p/주",
           "noteBuy": "50주선 기울기가 2주 연속 플러스(+)입니다. 대세 상승 추세가 유지되고 있습니다.",
           "noteSell": "50주선 기울기가 마이너스(-)입니다. 2차 미분이 플러스로 꺾일 때까지 현금 대기가 유리한 구간입니다.",
           "noteEarly": "1차 미분은 아직 마이너스(-)지만 2차 미분(가속도)이 플러스(+)로 꺾여 하락 둔화가 시작됐습니다."},
    "en": {"buy": "BUY · Uptrend", "sell": "SELL · Cash Wait", "early": "Slowing Drop · Watch",
           "perWeek": "%/wk", "ppPerWeek": "pp/wk",
           "noteBuy": "The 50W SMA slope has stayed positive for 2+ weeks, confirming a macro uptrend.",
           "noteSell": "The 50W SMA slope is negative. Historically safer to hold cash until the 2nd derivative turns positive.",
           "noteEarly": "Slope is still negative, but 2nd derivative (acceleration) turned positive — bearish momentum is slowing."},
    "de": {"buy": "KAUFEN · Aufwärtstrend", "sell": "VERKAUFEN · Cash", "early": "Verlangsamung · Fokus",
           "perWeek": "%/W", "ppPerWeek": "Pp/W",
           "noteBuy": "Die 50W-SMA-Steigung ist seit 2+ Wochen positiv — Makro-Aufwärtstrend bestätigt.",
           "noteSell": "Die 50W-SMA-Steigung ist negativ. Historisch sicherer, Bargeld zu halten, bis die 2. Ableitung dreht.",
           "noteEarly": "Steigung noch negativ, aber die 2. Ableitung dreht ins Plus — der Abwärtsdruck lässt nach."},
    "ja": {"buy": "買い · 上昇トレンド", "sell": "売り · 現金待機", "early": "下落鈍化 · 注目",
           "perWeek": "%/週", "ppPerWeek": "pt/週",
           "noteBuy": "50週線の傾きが2週連続プラスです。大局的な上昇トレンドが維持されています。",
           "noteSell": "50週線の傾きがマイナスです。2次微分がプラスに転じるまで現金待機が有利な局面です。",
           "noteEarly": "傾きはまだマイナスですが、2次微分（加速度）がプラスに転じ、下落の勢いが鈍化しています。"},
    "es": {"buy": "COMPRAR · Alcista", "sell": "VENDER · Efectivo", "early": "Frenando caída · Ojo",
           "perWeek": "%/sem", "ppPerWeek": "pp/sem",
           "noteBuy": "La pendiente de la SMA de 50 semanas lleva 2+ semanas en positivo, confirmando tendencia alcista.",
           "noteSell": "La pendiente es negativa. Históricamente conviene esperar en efectivo hasta que gire la 2.ª derivada.",
           "noteEarly": "La pendiente sigue negativa, pero la 2.ª derivada pasó a positivo: la caída pierde fuerza."},
    "zh": {"buy": "买入 · 上升趋势", "sell": "卖出 · 现金观望", "early": "跌势放缓 · 观察",
           "perWeek": "%/周", "ppPerWeek": "%p/周",
           "noteBuy": "50周线斜率已连续2周为正，宏观上升趋势得到确认。",
           "noteSell": "50周线斜率为负。在二阶导数转正之前，历史上现金观望更有利。",
           "noteEarly": "斜率仍为负，但二阶导数（加速度）已转正——下跌动能正在减弱。"},
}
BAND_BELOW_T = {
    "ko": "지금 밴드: 지지선(Low) 아래", "en": "Band: below Low", "de": "Band: unter Low",
    "ja": "帯: Low 未満", "es": "Banda: bajo Low", "zh": "当前区间：低于支撑线",
}
FNG_LABEL_T = {"ko": "극단적 공포", "en": "Extreme fear", "de": "Extreme Angst",
               "ja": "極度の恐怖", "es": "Miedo extremo", "zh": "极度恐惧"}
FNG_TAG_T = {"ko": "공포", "en": "Fear", "de": "Angst", "ja": "恐怖", "es": "Miedo", "zh": "恐惧"}


def patch_sma50(s, lang):
    t = SMA50_T[lang]
    is_buy = SMA50_STATE == "BTC"
    is_early = (not is_buy) and SMA50_D2 > 0
    badge_txt = t["buy"] if is_buy else (t["early"] if is_early else t["sell"])
    badge_cls = "is-green" if is_buy else ("is-yellow" if is_early else "is-red")
    note_txt = t["noteBuy"] if is_buy else (t["noteEarly"] if is_early else t["noteSell"])
    s = re.sub(r'<span class="badge[^"]*" id="sma50SignalBadge">.*?</span>',
               '<span class="badge ' + badge_cls + '" id="sma50SignalBadge">' + esc(badge_txt) + '</span>', s, count=1)
    s = set_span(s, "sma50CurVal", usd(SMA50_VAL))
    d1_txt = ("+" if SMA50_D1 >= 0 else "") + f"{SMA50_D1:.2f}" + esc(t["perWeek"])
    d2_txt = ("+" if SMA50_D2 >= 0 else "") + f"{SMA50_D2:.2f}" + esc(t["ppPerWeek"])
    s = set_span(s, "sma50CurD1", d1_txt)
    s = set_span(s, "sma50CurD2", d2_txt)
    s = set_span(s, "sma50SignalNote", esc(note_txt))
    return s


def patch_index(path, lang):
    s = open(path, encoding="utf-8").read()
    ko = lang == "ko"
    s = set_span(s, "btcUsd", usd(PRICE))
    s = set_span(s, "btcKrw", won(KRW))
    s = set_span(s, "athMdd", f"{MDD:.1f}%")
    s = set_span(s, "athDays", days_txt(DAYS_ATH, lang))
    s = set_span(s, "cycDays", days_txt(DAYS_H4, lang))
    s = set_span(s, "cycToHalving", days_txt(DAYS_H5, lang))
    s = set_span(s, "cycHalvingPct", f"{PROGRESS}%")
    zunit = "배" if ko else ("倍" if lang == "zh" else "×")
    s = set_span(s, "sumMa200w", f"{R200:.2f}{zunit}")
    s = set_span(s, "sumMayer", f"{MAYER:.2f}{zunit}")
    s = set_span(s, "sumZ", f"{Z:.2f}")
    s = set_span(s, "sumMvrv", f"{MVRV:.2f}")
    s = set_span(s, "sumPi", f"{PI:.0f}%")
    s = set_span(s, "athUsd", usd(ATH))
    s = set_span(s, "sumBandVal", f"{CYC_RTREND:.2f}{zunit}")
    btxt = BAND_BELOW_T[lang] if CYC_BAND < 0 else (
        "지금 밴드: " if lang == "ko" else ("Band: " if lang == "en" else ("Band: " if lang == "de" else ("帯: " if lang == "ja" else ("Banda: " if lang == "es" else "当前区间："))))) + (
        CYCLE["rainbow"]["bandsEn"][CYC_BAND] if lang == "en" else CYCLE["rainbow"]["bands"][CYC_BAND])
    s = set_span(s, "sumBand", btxt)
    s = set_span(s, "bandChip", btxt)
    s = set_span(s, "sumFng", f"{FNG_REF:.0f} · {FNG_LABEL_T[lang]}")
    s = set_span(s, "tagFng", FNG_TAG_T[lang])
    s = patch_sma50(s, lang)
    s = set_span(s, "dataStatusText", STAMP[lang])
    s = set_span(s, "cycSrcDate", {"ko": f"{AS_OF:%Y.%m.%d}", "en": f"{AS_OF:%b} {AS_OF.day}, {AS_OF.year}",
                                   "de": f"{AS_OF.day}. {AS_OF.month}. {AS_OF.year}",
                                   "ja": f"{AS_OF.year}年{AS_OF.month}月{AS_OF.day}日",
                                   "es": f"{AS_OF.day} {ES_MON[AS_OF.month]} {AS_OF.year}",
                                   "zh": f"{AS_OF.year} 年 {AS_OF.month} 月 {AS_OF.day} 日"}[lang])
    # 4차 반감기 궤적의 끝 일수 — 데이터 최신일(AS_OF) 기준. cycle-charts.js가 같은 값으로 덮어쓴다.
    cyc_pos = (AS_OF - H4).days
    s = set_span(s, "cycPos", {
        "ko": f"{cyc_pos}일", "en": str(cyc_pos), "de": str(cyc_pos), "ja": str(cyc_pos),
        "es": str(cyc_pos), "zh": f"第 {cyc_pos}"}[lang])
    s = patch_cycle_top(s, lang)
    s = patch_diffs(s, lang)
    s = patch_flow(s, lang)
    s = re.sub(r'(data-cyc-badge="ma200w">).*?(</)', lambda m: m.group(1) + f"{R200:.2f}{zunit}" + m.group(2), s)
    s = re.sub(r'(data-cyc-badge="mayer">).*?(</)', lambda m: m.group(1) + f"{MAYER:.2f}{zunit}" + m.group(2), s)
    s = re.sub(r'(data-cyc-badge="z">).*?(</)', lambda m: m.group(1) + f"{Z:.2f}" + m.group(2), s)
    open(path, "w", encoding="utf-8").write(s)


# ---------------------------------------------------------------- 실시간 수급 3종
# #market-flow 카드(코인베이스·김치 프리미엄·현물 ETF 순유입)의 정적 초기값.
# 숫자·배지·한 줄 해석·막대 그래프를 flow-charts.js와 같은 규칙으로 미리 그려 둔다.
try:
    FLOW = json.load(open(os.path.join(ROOT, "assets/data/flow-metrics.json"), encoding="utf-8"))
except Exception:  # noqa: BLE001
    FLOW = {}

FLOW_MON = {
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "es": ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"],
}

FLOW_L10N = {
    "ko": {
        "tagCbUp": "미국 매수 우위", "tagCbDown": "미국 매도 우위", "tagCbFlat": "거의 없음",
        "tagKiHot": "한국 과열 주의", "tagKiUp": "한국 수요 우위", "tagKiFlat": "거의 없음",
        "tagKiNeg": "역프리미엄",
        "tagEtfIn": "{n}일 연속 순유입", "tagEtfIn1": "순유입",
        "tagEtfOut": "{n}일 연속 순유출", "tagEtfOut1": "순유출", "tagEtfFlat": "보합",
        "noteCbUp": "미국 기관·개인이 글로벌 시세보다 더 비싸게 사고 있어요.",
        "noteCbDown": "미국 쪽이 더 싸게 거래돼요 — 미국 수요가 약하다는 신호예요.",
        "noteCbFlat": "미국과 글로벌 시세가 거의 같아요. 뚜렷한 수급 신호가 없어요.",
        "noteKiHot": "한국이 글로벌 환산가보다 {v} 비싸요. 3% 이상은 단기 과열 신호로 읽습니다.",
        "noteKiUp": "한국에서 글로벌 환산가보다 {v} 비싸게 거래되고 있어요.",
        "noteKiFlat": "한국과 글로벌 가격이 거의 같아요 — 프리미엄이 사실상 사라졌어요.",
        "noteKiNeg": "한국이 글로벌 환산가보다 {v} 싸요 — 국내 수요가 식었다는 뜻이에요.",
        "noteEtfIn": "최근 5일 합계 {a} 순유입이에요. 펀드 자금이 다시 들어오는 중입니다.",
        "noteEtfOut": "최근 5일 합계 {a} 순유출이에요. 펀드 자금이 빠져나가고 있어요.",
        "noteEtfMix": "최근 5일 합계 {a} — 유입과 유출이 섞여 있어요.",
        "footCb": "5일 평균 {a}{s} · 30일 중 {n}일 프리미엄",
        "footKi": "5일 평균 {a}{s} · 30일 최고 {h}",
        "streakPos": "{n}일 연속 플러스", "streakNeg": "{n}일 연속 마이너스",
        "footEtf": "30일 누적 {a} · 30일 중 {n}일 순유입",
        "prev": "전일 대비 · 어제 {p} → 오늘 {v}",
        "readAvg": "{n}일 평균 {a}",
        "today": "오늘",
        "asOf": "기준 {d}", "etfDate": "ETF {e}", "pp": "%p",
    },
    "en": {
        "tagCbUp": "US buyers paying up", "tagCbDown": "US sellers in control", "tagCbFlat": "No clear premium",
        "tagKiHot": "Korea overheated", "tagKiUp": "Korean demand ahead", "tagKiFlat": "Almost no premium",
        "tagKiNeg": "Korea discount",
        "tagEtfIn": "{n} days of inflows", "tagEtfIn1": "Net inflow",
        "tagEtfOut": "{n} days of outflows", "tagEtfOut1": "Net outflow", "tagEtfFlat": "Flat",
        "noteCbUp": "US institutions and individuals are paying more than the global price.",
        "noteCbDown": "US traders are paying less than the global price — a sign that US demand is weak.",
        "noteCbFlat": "The US price is in line with the global price — no strong signal either way.",
        "noteKiHot": "Korea is {v} above the FX-converted global price. Above 3% has usually marked short-term overheating.",
        "noteKiUp": "Korea is trading {v} above the FX-converted global price.",
        "noteKiFlat": "Korea trades in line with the global price — the retail premium has all but gone.",
        "noteKiNeg": "Korea is {v} below the FX-converted global price — domestic demand has cooled.",
        "noteEtfIn": "{a} net inflow over the last 5 trading days — fund money is coming back in.",
        "noteEtfOut": "{a} net outflow over the last 5 trading days — fund money is leaving.",
        "noteEtfMix": "{a} over the last 5 trading days — inflows and outflows are mixed.",
        "footCb": "5-day average {a}{s} · {n} of 30 days at a premium",
        "footKi": "5-day average {a}{s} · 30-day high {h}",
        "streakPos": "{n} days positive", "streakNeg": "{n} days negative",
        "footEtf": "30-day total {a} · {n} of 30 days net inflows",
        "prev": "vs yesterday · {p} → {v}",
        "readAvg": "{n}-day average {a}",
        "today": "today",
        "asOf": "as of {d}", "etfDate": "ETF {e}", "pp": "%p",
    },
    "de": {
        "tagCbUp": "US-Käufer zahlen mehr", "tagCbDown": "US-Verkäufer am Drücker", "tagCbFlat": "Kein klares Premium",
        "tagKiHot": "Korea überhitzt", "tagKiUp": "Koreanische Nachfrage vorn", "tagKiFlat": "Fast kein Premium",
        "tagKiNeg": "Korea-Discount",
        "tagEtfIn": "{n} Tage Zuflüsse", "tagEtfIn1": "Nettozufluss",
        "tagEtfOut": "{n} Tage Abflüsse", "tagEtfOut1": "Nettoabfluss", "tagEtfFlat": "Unverändert",
        "noteCbUp": "US-Institutionen und Privatanleger zahlen mehr als den Weltmarktpreis.",
        "noteCbDown": "US-Händler zahlen weniger als den Weltmarktpreis — ein Zeichen schwacher US-Nachfrage.",
        "noteCbFlat": "Der US-Preis entspricht dem Weltmarktpreis — kein klares Signal.",
        "noteKiHot": "Korea liegt {v} über dem umgerechneten Weltmarktpreis. Über 3% galt meist als kurzfristige Überhitzung.",
        "noteKiUp": "Korea handelt {v} über dem umgerechneten Weltmarktpreis.",
        "noteKiFlat": "Korea handelt auf Weltmarktniveau — das Retail-Premium ist praktisch verschwunden.",
        "noteKiNeg": "Korea liegt {v} unter dem umgerechneten Weltmarktpreis — die Inlandsnachfrage ist abgekühlt.",
        "noteEtfIn": "{a} Nettozufluss in den letzten 5 Handelstagen — Fondsgelder fließen wieder hinein.",
        "noteEtfOut": "{a} Nettoabfluss in den letzten 5 Handelstagen — Fondsgelder fließen ab.",
        "noteEtfMix": "{a} in den letzten 5 Handelstagen — Zu- und Abflüsse gemischt.",
        "footCb": "5-Tage-Schnitt {a}{s} · {n} von 30 Tagen mit Premium",
        "footKi": "5-Tage-Schnitt {a}{s} · 30-Tage-Hoch {h}",
        "streakPos": "{n} Tage im Plus", "streakNeg": "{n} Tage im Minus",
        "footEtf": "30-Tage-Summe {a} · {n} von 30 Tagen mit Zufluss",
        "prev": "ggü. gestern · {p} → {v}",
        "readAvg": "{n}-Tage-Schnitt {a}",
        "today": "heute",
        "asOf": "Stand {d}", "etfDate": "ETF {e}", "pp": "%p",
    },
    "ja": {
        "tagCbUp": "米国の買い優勢", "tagCbDown": "米国の売り優勢", "tagCbFlat": "プレミアムなし",
        "tagKiHot": "韓国は過熱", "tagKiUp": "韓国の需要が上回る", "tagKiFlat": "プレミアムほぼなし",
        "tagKiNeg": "韓国ディスカウント",
        "tagEtfIn": "{n}日連続の純流入", "tagEtfIn1": "純流入",
        "tagEtfOut": "{n}日連続の純流出", "tagEtfOut1": "純流出", "tagEtfFlat": "横ばい",
        "noteCbUp": "米国の機関・個人が世界価格より高く買っています。",
        "noteCbDown": "米国は世界価格より安く取引されています。米国の需要が弱いというサインです。",
        "noteCbFlat": "米国価格は世界価格とほぼ同じで、強いシグナルはありません。",
        "noteKiHot": "韓国は為替換算した世界価格より{v}高い水準です。3%超は短期的な過熱のサインとされてきました。",
        "noteKiUp": "韓国は為替換算した世界価格より{v}高く取引されています。",
        "noteKiFlat": "韓国は世界価格とほぼ同じ水準で、個人需要のプレミアムはほぼ消えました。",
        "noteKiNeg": "韓国は為替換算した世界価格より{v}安い水準で、国内需要が冷えています。",
        "noteEtfIn": "直近5営業日で{a}の純流入。ファンド資金が戻っています。",
        "noteEtfOut": "直近5営業日で{a}の純流出。ファンド資金が出ていっています。",
        "noteEtfMix": "直近5営業日で{a}。流入と流出が混在しています。",
        "footCb": "5日平均 {a}{s} · 30日中{n}日がプレミアム",
        "footKi": "5日平均 {a}{s} · 30日高値 {h}",
        "streakPos": "{n}日連続プラス", "streakNeg": "{n}日連続マイナス",
        "footEtf": "30日累計 {a} · 30日中{n}日が純流入",
        "prev": "前日比 · {p} → {v}",
        "readAvg": "{n}日平均 {a}",
        "today": "今日",
        "asOf": "{d} 時点", "etfDate": "ETF {e}", "pp": "%p",
    },
    "es": {
        "tagCbUp": "Compradores de EE. UU. pagan más", "tagCbDown": "Vendedores de EE. UU. dominan",
        "tagCbFlat": "Sin prima clara",
        "tagKiHot": "Corea sobrecalentada", "tagKiUp": "Demanda coreana por delante", "tagKiFlat": "Casi sin prima",
        "tagKiNeg": "Descuento en Corea",
        "tagEtfIn": "{n} días de entradas", "tagEtfIn1": "Entrada neta",
        "tagEtfOut": "{n} días de salidas", "tagEtfOut1": "Salida neta", "tagEtfFlat": "Sin cambios",
        "noteCbUp": "Las instituciones y los particulares de EE. UU. pagan más que el precio global.",
        "noteCbDown": "En EE. UU. se paga menos que el precio global: señal de demanda débil.",
        "noteCbFlat": "El precio en EE. UU. está alineado con el global: ninguna señal clara.",
        "noteKiHot": "Corea cotiza {v} por encima del precio global convertido. Más del 3% suele señalar sobrecalentamiento a corto plazo.",
        "noteKiUp": "Corea cotiza {v} por encima del precio global convertido.",
        "noteKiFlat": "Corea cotiza en línea con el precio global: la prima minorista casi ha desaparecido.",
        "noteKiNeg": "Corea cotiza {v} por debajo del precio global convertido: la demanda local se ha enfriado.",
        "noteEtfIn": "{a} de entrada neta en los últimos 5 días de negociación: el dinero de los fondos vuelve.",
        "noteEtfOut": "{a} de salida neta en los últimos 5 días de negociación: el dinero de los fondos sale.",
        "noteEtfMix": "{a} en los últimos 5 días de negociación: entradas y salidas mezcladas.",
        "footCb": "Media de 5 días {a}{s} · {n} de 30 días con prima",
        "footKi": "Media de 5 días {a}{s} · máximo de 30 días {h}",
        "streakPos": "{n} días en positivo", "streakNeg": "{n} días en negativo",
        "footEtf": "Total de 30 días {a} · {n} de 30 días con entrada",
        "prev": "vs ayer · {p} → {v}",
        "readAvg": "Media de {n} días {a}",
        "today": "hoy",
        "asOf": "al {d}", "etfDate": "ETF {e}", "pp": "p.p.",
    },
    "zh": {
        "tagCbUp": "美国买家推动溢价", "tagCbDown": "美国卖家主导", "tagCbFlat": "无明确溢价",
        "tagKiHot": "韩国溢价过热", "tagKiUp": "韩国需求领先", "tagKiFlat": "几乎没有溢价",
        "tagKiNeg": "韩国折价",
        "tagEtfIn": "{n} 天净流入", "tagEtfIn1": "净流入",
        "tagEtfOut": "{n} 天净流出", "tagEtfOut1": "净流出", "tagEtfFlat": "持平",
        "noteCbUp": "美国机构和个人支付的价格高于全球价格。",
        "noteCbDown": "美国交易价格低于全球价格——说明美国需求偏弱。",
        "noteCbFlat": "美国价格与全球价格基本一致，没有明显的方向信号。",
        "noteKiHot": "韩国价格比按汇率换算的全球价格高 {v}。高于 3% 通常被视为短期过热信号。",
        "noteKiUp": "韩国价格比按汇率换算的全球价格高 {v}。",
        "noteKiFlat": "韩国与全球价格基本一致——溢价几乎消失。",
        "noteKiNeg": "韩国价格比按汇率换算的全球价格低 {v}——说明国内需求降温。",
        "noteEtfIn": "最近 5 个交易日合计净流入 {a}，基金资金正在回流。",
        "noteEtfOut": "最近 5 个交易日合计净流出 {a}，基金资金正在流出。",
        "noteEtfMix": "最近 5 个交易日合计 {a}，流入与流出参半。",
        "footCb": "5 天平均 {a}{s} · 30 天中 {n} 天溢价",
        "footKi": "5 天平均 {a}{s} · 30 天最高 {h}",
        "streakPos": "{n} 天连续为正", "streakNeg": "{n} 天连续为负",
        "footEtf": "30 天累计 {a} · 30 天中 {n} 天净流入",
        "prev": "较昨日 · {p} → {v}",
        "readAvg": "{n} 天平均 {a}",
        "today": "今天",
        "asOf": "截至 {d}", "etfDate": "ETF {e}", "pp": "%p",
    },
}

MINUS = "−"


def flow_date(iso, lang):
    if not iso:
        return ""
    d = dt.date.fromisoformat(iso)
    if lang == "en":
        return f"{FLOW_MON['en'][d.month - 1]} {d.day}, {d.year}"
    if lang == "es":
        return f"{d.day} {FLOW_MON['es'][d.month - 1]} {d.year}"
    if lang == "de":
        return f"{d:%d.%m.%Y}"
    if lang == "ja":
        return f"{d.year}年{d.month}月{d.day}日"
    if lang == "zh":
        return f"{d.year} 年 {d.month} 月 {d.day} 日"
    return f"{d:%Y.%m.%d}"


def flow_pct(v):
    if v is None:
        return "—"
    s = "+" if v > 0 else (MINUS if v < 0 else "")
    return f"{s}{abs(v):.2f}%"


def flow_usd(m):
    if m is None:
        return "—"
    a = abs(m)
    s = "+" if m > 0 else (MINUS if m < 0 else "")
    if a >= 1000:
        return f"{s}${a / 1000:.1f}B"
    return f"{s}${round(a):,}M"


def flow_val(v, unit):
    return flow_usd(v) if unit == "usd" else flow_pct(v)


def flow_abs(v, unit, tx):
    a = abs(v)
    s = "+" if v > 0 else (MINUS if v < 0 else "")
    if unit == "usd":
        return f"{s}${a / 1000:.1f}B" if a >= 1000 else f"{s}${round(a):,}M"
    return f"{s}{a:.2f}" + tx["pp"]


def flow_zero(v, unit):
    return abs(v) < (0.5 if unit == "usd" else 0.005)


def flow_delta(d, unit, tx):
    if d is None or flow_zero(d, unit):
        return "— " + ("$0M" if unit == "usd" else "0.00" + tx["pp"])
    return ("▲ " if d > 0 else "▼ ") + flow_abs(d, unit, tx)


def flow_streak(m, tx):
    """며칠째 같은 부호인지 — 프리미엄 카드 요약줄에 붙인다."""
    st = m.get("streak") or 0
    if st < 2:
        return ""
    t = tx["streakPos"] if (m.get("latest") or 0) > 0 else tx["streakNeg"]
    return " · " + t.replace("{n}", str(st))


def flow_desc(key, m, unit, tx):
    """flow-charts.js의 describe()와 같은 판단·같은 문자열."""
    v = m.get("latest")
    av = f"{abs(v):.1f}%"
    out = {"val": flow_val(v, unit)}
    if key == "coinbase":
        up, dn = v >= 0.05, v <= -0.05
        out["tag"] = tx["tagCbUp"] if up else (tx["tagCbDown"] if dn else tx["tagCbFlat"])
        out["tagcls"] = "green" if up else ("red" if dn else "yellow")
        out["note"] = tx["noteCbUp"] if up else (tx["noteCbDown"] if dn else tx["noteCbFlat"])
        out["foot"] = tx["footCb"].replace("{a}", flow_val(m.get("avg5"), unit)).replace("{n}", str(m.get("upDays30"))) \
            .replace("{s}", flow_streak(m, tx))
    elif key == "kimchi":
        hot, ahead, neg = v >= 3, v >= 0.5, v < -0.5
        out["tag"] = tx["tagKiHot"] if hot else (tx["tagKiUp"] if ahead else (tx["tagKiNeg"] if neg else tx["tagKiFlat"]))
        out["tagcls"] = "orange" if hot else ("green" if ahead else ("red" if neg else "yellow"))
        out["note"] = (tx["noteKiHot"] if hot else (tx["noteKiUp"] if ahead else
                        (tx["noteKiNeg"] if neg else tx["noteKiFlat"]))).replace("{v}", av)
        out["foot"] = tx["footKi"].replace("{a}", flow_val(m.get("avg5"), unit)).replace("{h}", flow_val(m.get("max30"), unit)) \
            .replace("{s}", flow_streak(m, tx))
    else:
        st = m.get("streak") or 0
        inflow, outflow = v > 0, v < 0
        if inflow:
            out["tag"] = tx["tagEtfIn"].replace("{n}", str(st)) if st >= 2 else tx["tagEtfIn1"]
        elif outflow:
            out["tag"] = tx["tagEtfOut"].replace("{n}", str(st)) if st >= 2 else tx["tagEtfOut1"]
        else:
            out["tag"] = tx["tagEtfFlat"]
        out["tagcls"] = "green" if inflow else ("red" if outflow else "yellow")
        s5 = m.get("sum5") or 0
        tpl = tx["noteEtfMix"] if abs(s5) < 1 else (tx["noteEtfIn"] if s5 > 0 else tx["noteEtfOut"])
        out["note"] = tpl.replace("{a}", flow_usd(s5))
        out["foot"] = tx["footEtf"].replace("{a}", flow_usd(m.get("sum30"))).replace("{n}", str(m.get("upDays30")))
    out["valcls"] = "flat" if flow_zero(v, unit) else ("up" if v > 0 else "down")
    out["deltatxt"] = flow_delta(m.get("delta"), unit, tx)
    dl = m.get("delta")
    out["deltacls"] = "flat" if dl is None or flow_zero(dl, unit) else ("up" if dl > 0 else "down")
    prev = m.get("prev")
    out["prev"] = "" if prev is None else tx["prev"].replace("{p}", flow_val(prev, unit)).replace("{v}", out["val"])
    out["read"] = tx["readAvg"].replace("{n}", str(m.get("days"))).replace("{a}", flow_val(m.get("avg30"), unit))
    return out


def flow_svg(m, unit, tx):
    """0선을 가운데 둔 양방향 막대(플러스 위 초록 · 마이너스 아래 빨강)."""
    W, H, top, bot, left, right = 320, 106, 11, 17, 3, 40
    vals, dates = m.get("values") or [], m.get("dates") or []
    n = len(vals)
    if not n:
        return ""
    max_abs = max(abs(v) for v in vals) or (100 if unit == "usd" else 0.1)
    max_abs *= 1.08
    pw, ph = W - left - right, H - top - bot
    zero = top + ph / 2
    step = pw / n
    bw = min(9, max(2.4, step * 0.62))
    parts = ['<svg viewBox="0 0 %d %d" width="100%%" height="%d" class="cyc-svg" aria-hidden="true" focusable="false">' % (W, H, H)]
    parts.append('<rect x="%.1f" y="%d" width="%.1f" height="%.1f" fill="rgba(232,238,248,.055)" rx="2"/>'
                 % (left + (n - 1) * step, top, step, ph))
    parts.append('<line x1="%d" y1="%.1f" x2="%.1f" y2="%.1f" stroke="rgba(148,163,184,.42)" stroke-width="1"/>'
                 % (left, zero, left + pw, zero))
    for i, v in enumerate(vals):
        x = left + i * step + (step - bw) / 2
        h = max(1.3, abs(v) / max_abs * (ph / 2))
        y = zero - h if v >= 0 else zero
        last = i == n - 1
        parts.append('<rect class="flow-bar" data-i="%d" x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="1.1" fill="%s" fill-opacity="%s"%s/>'
                     % (i, x, y, bw, h, "#22c55e" if v >= 0 else "#ef4444", ".98" if last else ".7",
                        ' stroke="#e8eef8" stroke-width=".85"' if last else ""))
    tx0 = left + pw + 4
    parts.append('<text x="%.1f" y="%d" fill="#6b7c93" font-size="8.5">%s</text>'
                 % (tx0, top + 4, esc(flow_val(max_abs, unit))))
    parts.append('<text x="%.1f" y="%.1f" fill="#4b5a70" font-size="8.5">0</text>' % (tx0, zero + 9))
    parts.append('<text x="%.1f" y="%d" fill="#6b7c93" font-size="8.5">%s</text>'
                 % (tx0, H - bot + 2, esc(flow_val(-max_abs, unit))))
    parts.append('<text x="%d" y="%d" fill="#6b7c93" font-size="9">%s</text>'
                 % (left, H - 3, esc(dates[0][5:7] + "." + dates[0][8:10])))
    lastlbl = tx["today"] if m.get("provisional") else (dates[-1][5:7] + "." + dates[-1][8:10])
    parts.append('<text x="%.1f" y="%d" text-anchor="end" fill="#93a3b8" font-size="9" font-weight="700">%s</text>'
                 % (left + pw, H - 3, esc(lastlbl)))
    parts.append("</svg>")
    return "".join(parts)


def set_flow_cls(html, el_id, base, cls, text):
    cls_attr = base + ((" is-" + cls) if cls else "")
    pat = re.compile(r'<span class="[^"]*" id="%s">.*?</span>' % re.escape(el_id), re.S)
    out, n = pat.subn('<span class="%s" id="%s">%s</span>' % (cls_attr, el_id, text), html, count=1)
    if not n:
        print(f"  ! flow span not found: {el_id}")
    return out


def set_flow_chart(html, el_id, svg):
    pat = re.compile(r'(<div class="flow-chart" id="%s"[^>]*>).*?(</div>)' % re.escape(el_id), re.S)
    out, n = pat.subn(lambda m: m.group(1) + svg + m.group(2), html, count=1)
    if not n:
        print(f"  ! flow chart not found: {el_id}")
    return out


def patch_flow(s, lang):
    if not FLOW:
        print("  ! flow-metrics.json not found — #market-flow static values kept")
        return s
    tx = FLOW_L10N[lang]
    for key, short, unit in (("coinbase", "Cb", "pct"), ("kimchi", "Ki", "pct"), ("etf", "Etf", "usd")):
        m = FLOW.get(key)
        if not m or m.get("latest") is None:
            continue
        d = flow_desc(key, m, unit, tx)
        s = set_flow_cls(s, "flow%sVal" % short, "flow-val", d["valcls"], d["val"])
        s = set_flow_cls(s, "flow%sDelta" % short, "flow-delta", d["deltacls"], d["deltatxt"])
        s = set_flow_cls(s, "flow%sTag" % short, "flow-tag", d["tagcls"], esc(d["tag"]))
        s = set_span(s, "flow%sPrev" % short, esc(d["prev"]))
        s = set_span(s, "flow%sNote" % short, esc(d["note"]))
        s = set_span(s, "flow%sFoot" % short, esc(d["foot"]))
        s = set_flow_chart(s, "flow%sChart" % short, flow_svg(m, unit, tx))
    dates = [FLOW.get(k, {}).get("latestDate") for k in ("coinbase", "kimchi")]
    dates = sorted(x for x in dates if x)
    etf_date = (FLOW.get("etf") or {}).get("latestDate")
    if dates:
        txt = tx["asOf"].replace("{d}", flow_date(dates[-1], lang))
        if etf_date:
            txt += " · " + tx["etfDate"].replace("{e}", flow_date(etf_date, lang))
        s = set_span(s, "flowAsOf", esc(txt))
    return s


def patch_bottom(path, lang):
    s = open(path, encoding="utf-8").read()
    ko = lang == "ko"
    s = set_span(s, "btcUsd", usd(PRICE))
    s = set_span(s, "btcKrw", won(KRW))
    s = set_span(s, "athMdd", f"{MDD:.2f}%")
    s = set_span(s, "athDays", days_txt(DAYS_ATH, lang))
    s = set_span(s, "dataStatusText", STAMP[lang])
    s = set_span(s, "athRefAt", REF[lang])
    s = set_span(s, "bsUpdated", {"ko": f"{NOW:%Y.%m.%d %H:%M} 갱신", "en": "updated " + NOW.strftime("%b %d, %H:%M"),
                                  "de": "aktualisiert " + NOW.strftime("%d.%m., %H:%M"),
                                  "ja": NOW.strftime("%m/%d %H:%M") + " 更新",
                                  "es": "actualizado " + NOW.strftime("%d/%m, %H:%M"),
                                  "zh": f"于 {NOW.month} 月 {NOW.day} 日 {NOW:%H:%M}"}[lang])
    s = set_span(s, "bsFresh", STAMP[lang])
    s = set_span(s, "cycleRefAt", REF[lang])
    s = set_span(s, "fxSource", fx_line(lang))
    s = set_span(s, "mddRecover", f"+{RECOVER:.1f}%")
    s = s.replace("$48,406", usd(PRICE)).replace("₩63,949,594", won(KRW))
    s = s.replace("$48,406 → −61.6%", f"{usd(PRICE)} → {MDD:.1f}%".replace("-", "−"))
    s = re.sub(r"\$[\d,]+ → −[\d.]+%, recovery \+[\d.]+%", f"{usd(PRICE)} → {MDD:.1f}%, recovery +{RECOVER:.1f}%", s)
    # 지표 카드 두 개(200주선·Mayer)의 정적 값 — 라벨 뒤 첫 값만 바꾼다.
    def card_val(text, label, value):
        pat = re.compile(r'(' + re.escape(label) + r'.{0,400}?<span class="bs-ind-val">)([^<]*)(</span>)', re.S)
        out, n = pat.subn(lambda m: m.group(1) + value + m.group(3), text, count=1)
        if not n:
            print("  ! indicator card not found:", label)
        return out

    LBL = {
        "ko": (["200주 이동평균 배수"], f"{R200:.2f}배", ["Mayer Multiple (200일선 배수)"], f"{MAYER:.2f}배"),
        "en": (["200-week moving average multiple"], f"{R200:.2f}×", ["Mayer Multiple (200-day MA)"], f"{MAYER:.2f}×"),
        "de": (["Vielfaches des 200-Wochen-Durchschnitts", "200-Wochen-Durchschnitt"], f"{R200:.2f}×",
               ["Mayer Multiple (200-Tage-MA)"], f"{MAYER:.2f}×"),
        "ja": (["200週移動平均の倍率", "200週移動平均"], f"{R200:.2f}倍",
               ["マイヤー・マルチプル（200日MA）", "マイヤー・マルチプル"], f"{MAYER:.2f}倍"),
        "es": (["Múltiplo de la media móvil de 200 semanas", "media móvil de 200 semanas"], f"{R200:.2f}×",
               ["Mayer Multiple (MM de 200 días)"], f"{MAYER:.2f}×"),
        "zh": (["200周均线倍数", "200 周均线倍数"], f"{R200:.2f}×",
               ["梅耶倍数（200日MA）", "梅耶倍数"], f"{MAYER:.2f}×"),
    }
    m1, v1, m2, v2 = LBL[lang]
    for cand in m1:
        if cand in s:
            s = card_val(s, cand, v1)
            break
    for cand in m2:
        if cand in s:
            s = card_val(s, cand, v2)
            break
    s = s.replace("-61.6%", f"{MDD:.1f}%").replace("-61.61%", f"{MDD:.2f}%")
    open(path, "w", encoding="utf-8").write(s)


def patch_peak(path, lang):
    s = open(path, encoding="utf-8").read()
    ko = lang == "ko"
    s = set_span(s, "pkSinceAth", str(DAYS_ATH))
    s = set_span(s, "pkPriceUsd", usd(PRICE))
    krw_txt = (f"{won(KRW)} · 1달러 {FX:,.0f}원" if ko else
               f"{won(KRW)} · 每美元 ₩{FX:,.0f}" if lang == "zh" else
               f"{won(KRW)} · ₩{FX:,.0f} per USD")
    s = set_span(s, "pkPriceKrw", krw_txt)
    s = set_span(s, "pkAthGap", f"{MDD:.1f}%")
    s = set_span(s, "pkRecover", f"+{RECOVER:.1f}%")
    s = set_span(s, "pkStatusText", STAMP[lang])
    s = set_span(s, "fxSource", fx_line(lang))
    s = patch_peak_indicators(s, ko, lang)
    s = s.replace("0 이하 저평가 · 4 이상 과열 · 7 이상 극단 과열", "0 이하 저평가 · 2~3 분할 매도 검토 · 3 이상 강한 과열")
    s = s.replace("Below 0 undervalued · 4+ overheated · 7+ extreme", "Below 0 undervalued · 2–3 consider staged selling · 3+ strongly overheated")
    open(path, "w", encoding="utf-8").write(s)


# ---------------------------------------------------------------- peak 과열 점수(자동 7종)
# peak.js와 같은 식으로 7종(MVRV Z · Puell · Pi Cycle · 200주선 · NUPL · 공포·탐욕 기준값 · 펀딩비)을
# 계산해 자바스크립트가 없어도 7/7종 점수가 보이게 한다. FNG_REF는 peak.js의 FNG_FALLBACK과 같은 값.
FNG_REF = 5
PI_RATIO = 1 + PI / 100.0
PUELL = CYCLE["now"].get("puell")
PUELL_DATE = CYCLE["now"].get("puellDate") or ""
NUPL = CYCLE["now"].get("nupl")
FUNDING = CYCLE["now"].get("fundingRatePct")
PEAK_W = {"mvrv": 20, "puell": 14, "pi": 14, "ma": 14, "nupl": 14, "fng": 12, "funding": 12}
PEAK_ORDER = ["mvrv", "puell", "pi", "ma", "fng", "nupl", "funding"]
PEAK_NOW = {"mvrv": Z, "puell": PUELL, "pi": PI_RATIO, "ma": R200,
            "nupl": NUPL, "fng": FNG_REF, "funding": FUNDING}
PEAK_SCORE = {
    "mvrv": lambda v: (v + 1) / 8 * 100,
    "puell": lambda v: (v - 0.4) / 4.1 * 100,
    "pi": lambda v: (v - 0.4) / 0.6 * 100,
    "ma": lambda v: (v - 0.5) / 4 * 100,
    "nupl": lambda v: (v + 0.2) / 1.1 * 100,
    "fng": lambda v: (v - 10) / 80 * 100,
    "funding": lambda v: (v + 0.02) / 0.1 * 100,
}
PEAK_BANDS = [
    (25, "is-1", "저점·축적 구간", "과열 신호가 거의 없습니다. 지금은 고점보다 바닥을 논의하는 구간에 가깝습니다.",
     "Bottom / accumulation", "Almost no overheating signals. This looks closer to a bottom debate than a top."),
    (45, "is-2", "중립·상승 구간", "일부 지표가 데워지고 있습니다. 아직 고점 신호라고 보기는 이릅니다.",
     "Neutral / advancing", "Some indicators are warming up. Too early to call it a top signal."),
    (65, "is-3", "과열 진입", "과열 조합이 만들어지는 중입니다. 분할 매도 계획을 점검할 구간입니다.",
     "Overheating begins", "An overheated combination is forming. Time to review your staged selling plan."),
    (101, "is-4", "고점 경계", "역대 고점에서 관측된 과열 조합과 비슷합니다. 다만 고점을 확정하는 신호는 아닙니다.",
     "Top warning zone", "Similar to the overheated combinations seen at past peaks — but not a confirmation of a top."),
]

# 언어별 정적 문구(지표 카드·점수 카드·기준 표). peak.js의 화면 문구와 같은 값을 쓴다.
PEAK_TXT = {
    "ko": {"pts": "점", "auto_ph": "자동 조회", "auto_tag": "자동",
           "coverage": "반영 {n}/7종 · 미입력 {miss}종은 계산 제외",
           "warn": "{n}/7 지표 반영 — 과거 7개 지표 점수와 직접 비교 불가",
           "badge": "자동 {n}종 · 입력 0종 · 미입력 {miss}종", "minn": "{n}/7종"},
    "en": {"pts": " pts", "auto_ph": "auto", "auto_tag": "Auto",
           "coverage": "Using {n}/7 · {miss} not set, excluded",
           "warn": "Partial: {n}/7 metrics — not directly comparable to historical 7-metric peaks",
           "badge": "Auto {n} · entered 0 · not set {miss}", "minn": "{n}/7 metrics"},
    "de": {"pts": " Pkt.", "auto_ph": "automatisch", "auto_tag": "Auto",
           "coverage": "Verwendet {n}/7 · {miss} nicht gesetzt, ausgeschlossen",
           "warn": "Teilweise: {n}/7 Kennzahlen — nicht direkt vergleichbar mit historischen Hochs aus 7 Kennzahlen",
           "badge": "Auto {n} · eingegeben 0 · nicht gesetzt {miss}", "minn": "{n}/7 Kennzahlen"},
    "ja": {"pts": "点", "auto_ph": "自動", "auto_tag": "自動",
           "coverage": "反映 {n}/7 · 未入力 {miss} は計算から除外",
           "warn": "一部: {n}/7指標 — 過去の天井（7指標）と直接は比較できません",
           "badge": "自動 {n} · 入力 0 · 未入力 {miss}", "minn": "{n}/7指標"},
    "es": {"pts": " pts", "auto_ph": "auto", "auto_tag": "Auto",
           "coverage": "Usando {n}/7 · {miss} sin definir, excluidos",
           "warn": "Parcial: {n}/7 métricas — no comparable directamente con los techos históricos de 7 métricas",
           "badge": "Auto {n} · introducido 0 · sin definir {miss}", "minn": "{n}/7 métricas"},
    "zh": {"pts": "分", "auto_ph": "自动", "auto_tag": "自动",
           "coverage": "计入 {n}/7项 · 未输入 {miss}项已排除",
           "warn": "已计入 {n}/7项指标 — 无法与历史7项指标峰值直接比较",
           "badge": "自动 {n}项 · 输入 0项 · 未设 {miss}项", "minn": "{n}/7项"},
}
PEAK_BAND_TXT = {
    "de": {
        "band_25": ("Boden / Akkumulation", "Fast keine Überhitzungssignale. Das sieht eher nach einer Bodendebatte aus als nach einem Top."),
        "band_45": ("Neutral / voranschreitend", "Einige Indikatoren ziehen an. Zu früh, um von einem Top-Signal zu sprechen."),
        "band_65": ("Überhitzung beginnt", "Eine überhitzte Kombination bildet sich. Zeit, den Plan für stufenweises Verkaufen zu prüfen."),
        "band_101": ("Top-Warnzone", "Ähnlich den überhitzten Kombinationen früherer Hochs — aber keine Bestätigung eines Tops."),
    },
    "ja": {
        "band_25": ("底値 / 積立", "過熱シグナルはほとんどありません。今は天井よりも底値を議論する局面に近い状態です。"),
        "band_45": ("中立 / 上昇", "一部の指標が温まってきています。天井シグナルと呼ぶにはまだ早いです。"),
        "band_65": ("過熱入り", "過熱の組み合わせが形成されつつあります。段階的な売却計画を見直す局面です。"),
        "band_101": ("天井警戒", "過去の天井で見られた過熱の組み合わせに近い状態です。ただし天井を確定するシグナルではありません。"),
    },
    "es": {
        "band_25": ("Suelo / acumulación", "Casi ninguna señal de sobrecalentamiento. Esto se parece más a un debate de suelo que de techo."),
        "band_45": ("Neutral / avanzando", "Algunos indicadores se están calentando. Es pronto para llamarlo señal de techo."),
        "band_65": ("Empieza el sobrecalentamiento", "Se está formando una combinación sobrecalentada. Es momento de revisar tu plan de venta por etapas."),
        "band_101": ("Zona de aviso de techo", "Similar a las combinaciones sobrecalentadas de techos pasados, pero no una confirmación de techo."),
    },
    "zh": {
        "band_25": ("底部 / 积累", "几乎没有过热信号。这看起来更接近底部辩论而不是顶部辩论。"),
        "band_45": ("中性 / 前进", "一些指标正在回暖。现在称其为顶部信号还为时过早。"),
        "band_65": ("开始过热", "一个过热的组合正在形成。是时候审查您的分阶段销售计划了。"),
        "band_101": ("顶部警戒区", "与过去峰值时看到的过热组合类似，但不是顶部的确认。"),
    },
}
for _b in PEAK_BANDS:
    PEAK_TXT["ko"]["band_" + str(_b[0])] = (_b[2], _b[3])
    PEAK_TXT["en"]["band_" + str(_b[0])] = (_b[4], _b[5])
    PEAK_TXT["de"]["band_" + str(_b[0])] = PEAK_BAND_TXT["de"]["band_" + str(_b[0])]
    PEAK_TXT["ja"]["band_" + str(_b[0])] = PEAK_BAND_TXT["ja"]["band_" + str(_b[0])]
    PEAK_TXT["es"]["band_" + str(_b[0])] = PEAK_BAND_TXT["es"]["band_" + str(_b[0])]
    PEAK_TXT["zh"]["band_" + str(_b[0])] = PEAK_BAND_TXT["zh"]["band_" + str(_b[0])]


def clampv(n, a, b):
    return a if n < a else b if n > b else n


def peak_score():
    sc = {k: clampv(PEAK_SCORE[k](PEAK_NOW[k]), 0, 100)
          for k in PEAK_ORDER if PEAK_NOW[k] is not None}
    weight = sum(PEAK_W[k] for k in sc)
    total = round(sum(sc[k] * PEAK_W[k] / 100 for k in sc) * 100 / weight, 1)
    return sc, total


def set_attr(s, elem_id, attr, value):
    return re.sub(r'(id="%s"[^>]*?%s=")[^"]*(")' % (re.escape(elem_id), attr),
                  lambda m: m.group(1) + value + m.group(2), s, count=1)


def set_text(s, elem_id, text):
    return re.sub(r'(id="%s"[^>]*>)[^<]*' % re.escape(elem_id),
                  lambda m: m.group(1) + text, s, count=1)


def patch_peak_indicators(s, ko, lang=None):
    """peak 지표 카드·점수 카드·기준 표의 정적 값을 7종 모두의 최신 값으로 다시 쓴다."""
    lang = lang or ("ko" if ko else "en")
    ko = lang == "ko"
    sc, total = peak_score()
    score = str(int(round(total)))
    n = len(sc)
    band = next(b for b in PEAK_BANDS if total < b[0])
    band_name, band_desc = PEAK_TXT[lang]["band_" + str(band[0])]
    dot = f"{AS_OF:%Y.%m.%d}"
    puell_dot = dt.date.fromisoformat(PUELL_DATE) if PUELL_DATE else AS_OF
    annual = (FUNDING * 3 * 365) if FUNDING is not None else 0.0

    # 지표별 (입력값 표기, 자동값 안내문)
    vals = {}
    vals["mvrv"] = (f"{Z:.2f}", {
        "ko": f"자동 조회 {Z:.2f} (MVRV Z-Score) · {dot} 종가 기준",
        "en": f"Auto {Z:.2f} (MVRV Z-Score) · {dot} close",
        "de": f"Autom. Wert {Z:.2f} (MVRV Z-Score) · Schluss {DE_REF}",
        "ja": f"自動取得 {Z:.2f}（MVRV Zスコア）・{JA_REF}",
        "es": f"Auto {Z:.2f} (MVRV Z-Score) · cierre del {ES_REF}",
        "zh": f"自动 {Z:.2f}（MVRV Z分数）· {ZH_REF}",
    }[lang])
    if PUELL is not None:
        vals["puell"] = (f"{PUELL:.2f}", {
            "ko": f"자동 조회 {PUELL:.2f} (Puell) · 채굴자 수익 ÷ 직전 365일 평균 · {puell_dot:%Y.%m.%d} 기준",
            "en": f"Auto {PUELL:.2f} (Puell) · miner revenue ÷ prior 365-day mean · {puell_dot:%Y.%m.%d} data",
            "de": f"Autom. Wert {PUELL:.2f} (Puell) · Miner-Erlös ÷ Durchschnitt der letzten 365 Tage · Stand {puell_dot:%d.%m.%Y}",
            "ja": f"自動取得 {PUELL:.2f}（Puell）・採掘者の収益 ÷ 直近365日平均・{puell_dot.year}年{puell_dot.month}月{puell_dot.day}日時点",
            "es": f"Auto {PUELL:.2f} (Puell) · ingresos de mineros ÷ media de los 365 días previos · datos a {puell_dot.day} {ES_MON[puell_dot.month]} {puell_dot.year}",
            "zh": f"自动 {PUELL:.2f}（Puell）· 矿工收入 ÷ 过去365天平均 · {puell_dot.year} 年 {puell_dot.month} 月 {puell_dot.day} 日数据",
        }[lang])
    vals["pi"] = (f"{PI_RATIO:.2f}", {
        "ko": f"자동 조회 {PI_RATIO:.2f} · Pi 스프레드 {PI:.1f}% · {dot} 종가 기준",
        "en": f"Auto {PI_RATIO:.2f} · Pi spread {PI:.1f}% · {dot} close",
        "de": f"Autom. Wert {PI_RATIO:.2f} · Pi-Spanne {PI:.1f}% · Schluss {DE_REF}",
        "ja": f"自動取得 {PI_RATIO:.2f}・Piスプレッド {PI:.1f}%・{JA_REF}",
        "es": f"Auto {PI_RATIO:.2f} · diferencial Pi {PI:.1f}% · cierre del {ES_REF}",
        "zh": f"自动 {PI_RATIO:.2f} · Pi 价差 {PI:.1f}% · {ZH_REF}",
    }[lang])
    vals["ma"] = (f"{R200:.2f}", {
        "ko": f"200주선 ${MA200W:,.0f} · 자동 계산(CoinMetrics 1,400일선) · 3배 이상 과열",
        "en": f"200-week MA ${MA200W:,.0f} · computed (CoinMetrics 1,400-day) · 3× or more = overheated",
        "de": f"200-Wochen-MA ${MA200W:,.0f} · berechnet (CoinMetrics 1,400 Tage) · 3× oder mehr = überhitzt",
        "ja": f"200週移動平均 ${MA200W:,.0f}・自動計算（CoinMetrics 1,400日）・3倍以上で過熱",
        "es": f"MM de 200 semanas ${MA200W:,.0f} · calculado (CoinMetrics, 1.400 días) · 3× o más = sobrecalentado",
        "zh": f"200 周均线 ${MA200W:,.0f} · 自动计算（CoinMetrics 1,400天）· 3× 或以上 = 过热",
    }[lang])
    if NUPL is not None:
        vals["nupl"] = (f"{NUPL:.3f}", {
            "ko": f"자동 조회 {NUPL:.3f} (NUPL = 1 − 1/MVRV) · {dot} 종가 기준",
            "en": f"Auto {NUPL:.3f} (NUPL = 1 − 1/MVRV) · {dot} close",
            "de": f"Autom. Wert {NUPL:.3f} (NUPL = 1 − 1/MVRV) · Schluss {DE_REF}",
            "ja": f"自動取得 {NUPL:.3f}（NUPL = 1 − 1/MVRV）・{JA_REF}",
            "es": f"Auto {NUPL:.3f} (NUPL = 1 − 1/MVRV) · cierre del {ES_REF}",
            "zh": f"自动 {NUPL:.3f}（NUPL = 1 − 1/MVRV）· {ZH_REF}",
        }[lang])
    if FUNDING is not None:
        vals["funding"] = (f"{FUNDING:.4f}", {
            "ko": f"자동 조회 {FUNDING:.4f}% (OKX 8시간) · 연환산 {annual:.1f}%",
            "en": f"Auto {FUNDING:.4f}% (OKX 8h) · {annual:.1f}% annualized",
            "de": f"Autom. Wert {FUNDING:.4f}% (OKX 8h) · {annual:.1f}% p. a.",
            "ja": f"自動取得 {FUNDING:.4f}%（OKX 8時間）・年率 {annual:.1f}%",
            "es": f"Auto {FUNDING:.4f}% (OKX 8 h) · {annual:.1f}% anualizado",
            "zh": f"自动 {FUNDING:.4f}%（OKX 8小时）· 年化 {annual:.1f}%",
        }[lang])

    for ind_id, (val, hint) in vals.items():
        pts = f"{sc[ind_id] * PEAK_W[ind_id] / 100:.1f} / {PEAK_W[ind_id]}" + PEAK_TXT[lang]["pts"]
        s = set_attr(s, f"ind-{ind_id}", "value", val)
        s = set_attr(s, f"rng-{ind_id}", "value", val)
        s = set_attr(s, f"ind-{ind_id}", "placeholder", PEAK_TXT[lang]["auto_ph"])
        s = set_text(s, f"pts-{ind_id}", pts)
        s = set_attr(s, f"bar-{ind_id}", "style", f"width:{sc[ind_id]:.1f}%")
        s = set_text(s, f"hint-{ind_id}", hint)
        # 자동 지표는 '자동' 태그와 빈 카드 아님으로 되돌린다.
        s = re.sub(r'<span class="pk-tag[^"]*" data-tag="%s">[^<]*</span>' % ind_id,
                   '<span class="pk-tag pk-tag-auto" data-tag="%s">%s</span>' %
                   (ind_id, PEAK_TXT[lang]["auto_tag"]), s, count=1)
        s = re.sub(r'<div class="pk-ind is-empty" data-ind="%s">' % ind_id,
                   '<div class="pk-ind" data-ind="%s">' % ind_id, s, count=1)
    s = set_text(s, "auto-ma", (f"자동값 {R200:.2f}배" if ko else
                                f"Auto {R200:.2f}×" if lang == "en" else
                                f"Auto {R200:.2f}×" if lang == "de" else
                                f"Auto {R200:.2f}×" if lang == "es" else
                                f"自动 {R200:.2f}×" if lang == "zh" else f"自動 {R200:.2f}倍"))

    # 점수 카드(정적 값)
    s = set_text(s, "pkScore", score)
    s = set_attr(s, "pkMeterPin", "style", f"left:{score}%")
    s = set_text(s, "pkCoverage", PEAK_TXT[lang]["coverage"].format(n=n, miss=7 - n))
    s = re.sub(r'<p class="pk-coverage-warn[^"]*" id="pkCoverageWarn"',
               '<p class="pk-coverage-warn%s" id="pkCoverageWarn"' % ("" if n <= 3 else ""), s, count=1)
    s = set_text(s, "pkCoverageWarn", PEAK_TXT[lang]["warn"].format(n=n))
    s = set_text(s, "pkSourceBadge", PEAK_TXT[lang]["badge"].format(n=n, miss=7 - n))
    s = re.sub(r'<div class="pk-verdict [^"]*" id="pkVerdict">[^<]*</div>',
               '<div class="pk-verdict %s" id="pkVerdict">%s</div>' % (band[1], band_name), s, count=1)
    s = set_text(s, "pkScoreDesc", band_desc)
    s = set_text(s, "pkRefScoreNow", score)
    s = set_text(s, "pkScoreMinN", PEAK_TXT[lang]["minn"].format(n=n))
    # 7/7이면 부분 반영 경고를 숨긴다.
    if n >= 7:
        s = re.sub(r'(<p class="pk-coverage-warn[^"]*" id="pkCoverageWarn"[^>]*?)( hidden)?(>)',
                   r'\1 hidden\3', s, count=1)
        s = re.sub(r'<div class="card pk-score-card is-lowcov"', '<div class="card pk-score-card"', s, count=1)

    # 기준 표의 '이 페이지' 열을 지표 순서대로 다시 쓴다.
    fmt = {"mvrv": f"{Z:.2f}", "puell": f"{PUELL:.2f}" if PUELL is not None else "—",
           "pi": f"{PI_RATIO:.2f}", "ma": (f"{R200:.1f}배" if ko else f"{R200:.1f}×"),
           "fng": f"{FNG_REF:.0f}", "nupl": f"{NUPL:.3f}" if NUPL is not None else "—",
           "funding": f"{FUNDING:.4f}%" if FUNDING is not None else "—"}

    def ref_rows(m):
        rows = m.group(2).split("</tr>")
        out = []
        k = 0
        for r in rows:
            if "<td" not in r:
                out.append(r)
                continue
            ind = PEAK_ORDER[k] if k < len(PEAK_ORDER) else None
            k += 1
            if ind is None:
                out.append(r)
                continue
            r = re.sub(r'<td>(?:(?!</td>).)*</td>\s*$',
                       "<td><strong>%s</strong></td>" % fmt[ind], r, flags=re.S)
            out.append(r)
        return m.group(1) + "</tr>".join(out) + m.group(3)

    s = re.sub(r'(<tbody id="pkRefBody">)(.*?)(</tbody>)', ref_rows, s, count=1, flags=re.S)
    return s


def patch_halving(path, lang):
    s = open(path, encoding="utf-8").read()
    ko = lang == "ko"
    s = set_span(s, "hvDaysNum", f"{DAYS_H5:,}" if ko else f"{DAYS_H5:,}")
    s = set_span(s, "hvEstDate", f"{H5:%Y.%m.%d}")
    s = set_span(s, "hvExDate", f"{H5:%Y.%m.%d}")
    s = set_span(s, "hvExDday", f"D-{DAYS_H5:,}")
    s = set_span(s, "hvSinceDays", days_txt(DAYS_H4, lang))
    s = set_span(s, "hvSinceMonths", {"ko": f"{MONTHS_H4:.1f}개월차", "en": f"month {MONTHS_H4:.1f}",
                                      "de": f"Monat {MONTHS_H4:.1f}", "ja": f"{MONTHS_H4:.1f}か月目",
                                      "es": f"mes {MONTHS_H4:.1f}", "zh": f"第 {MONTHS_H4:.1f} 个月"}[lang])
    s = set_span(s, "hvNowMonth", {"ko": f"{MONTHS_H4:.1f}개월", "en": f"{MONTHS_H4:.1f} months",
                                   "de": f"{MONTHS_H4:.1f} Monate", "ja": f"{MONTHS_H4:.1f}か月",
                                   "es": f"{MONTHS_H4:.1f} meses", "zh": f"{MONTHS_H4:.1f} 个月"}[lang])
    s = set_span(s, "cycNow", {"ko": f"{MONTHS_H4:.1f}개월차", "en": f"{MONTHS_H4:.1f} months",
                               "de": f"{MONTHS_H4:.1f} Monate", "ja": f"{MONTHS_H4:.1f}か月",
                               "es": f"{MONTHS_H4:.1f} meses", "zh": f"{MONTHS_H4:.1f} 个月"}[lang])
    s = set_span(s, "hvBlockEst", {"ko": "2028.04.13 · D-491 (블록 보정)", "en": "2028.04.13 · D-491 (block-adjusted)",
                                   "de": "13.04.2028 · D-491 (blockkorrigiert)", "ja": "2028.04.13 · D-491（ブロック補正）",
                                   "es": "2028.04.13 · D-491 (ajustado por bloques)", "zh": "2028.04.13 · D-491（区块调整）"}[lang])
    s = s.replace("현재 낙폭</span><span class=\"down\">-67.6%", "사이클 최저가 기준 낙폭</span><span class=\"down\">-67.6%")
    s = s.replace(">Current drawdown<", ">Drawdown at cycle low<")
    s = s.replace("963일 · 약 31.6개월", f"{DAYS_H4:,}일 · 약 {MONTHS_H4:.1f}개월")
    s = s.replace("963 days · 31.6 months", f"{DAYS_H4:,} days · {MONTHS_H4:.1f} months")
    s = s.replace("963 days (31.6 months)", f"{DAYS_H4:,} days ({MONTHS_H4:.1f} months)")
    s = s.replace("959일, 약 31.5개월째", f"{DAYS_H4:,}일, 약 {MONTHS_H4:.1f}개월째")
    s = s.replace("959 days, about 31.5 months", f"{DAYS_H4:,} days, about {MONTHS_H4:.1f} months")
    open(path, "w", encoding="utf-8").write(s)


def refresh_manual_snapshots_in_ci():
    """GitHub Actions(refresh-data.yml)에서만: 수동 스냅샷 3종(btc-history·gold-btc-cycles·st-*)도 이 실행에서 갱신한다.
    · 로컬 실행(python3 tools/prerender-static.py)이나 --check 에서는 아무 것도 하지 않는다.
    · 워크플로가 정식 스텝으로 갱신하는 경우(BCL_SNAPSHOT_STEPS=1)에는 건너뛴다.
    · 실패해도 예외를 밖으로 내지 않는다(실패한 파일은 기존 사본이 남는다)."""
    if CHECK or os.environ.get("GITHUB_ACTIONS") != "true":
        return
    if os.environ.get("BCL_SNAPSHOT_STEPS") == "1":
        return
    import subprocess
    try:
        subprocess.run([sys.executable, os.path.join(ROOT, "tools", "refresh-manual-snapshots.py")],
                       cwd=ROOT, check=False)
    except Exception as e:  # noqa: BLE001
        print("snapshot refresh skipped:", e, file=sys.stderr)


def main():
    refresh_manual_snapshots_in_ci()
    print(f"기준: {AS_OF} 종가 · 실행일 {TODAY} · BTC {PRICE} · USD/KRW {FX}")
    patch_altcoins(os.path.join(ROOT, "altcoins.html"), "ko")
    patch_altcoins(os.path.join(ROOT, "en/altcoins.html"), "en")
    patch_index(os.path.join(ROOT, "index.html"), "ko")
    patch_index(os.path.join(ROOT, "en/index.html"), "en")
    patch_bottom(os.path.join(ROOT, "bottom.html"), "ko")
    patch_bottom(os.path.join(ROOT, "en/bottom.html"), "en")
    patch_peak(os.path.join(ROOT, "peak.html"), "ko")
    patch_peak(os.path.join(ROOT, "en/peak.html"), "en")
    patch_halving(os.path.join(ROOT, "halving.html"), "ko")
    patch_halving(os.path.join(ROOT, "en/halving.html"), "en")
    for code in ("de", "ja", "es", "zh"):
        patch_altcoins(os.path.join(ROOT, code, "altcoins.html"), code)
        patch_index(os.path.join(ROOT, code, "index.html"), code)
        patch_bottom(os.path.join(ROOT, code, "bottom.html"), code)
        patch_peak(os.path.join(ROOT, code, "peak.html"), code)
        patch_halving(os.path.join(ROOT, code, "halving.html"), code)
    print("done")


if __name__ == "__main__":
    main()
