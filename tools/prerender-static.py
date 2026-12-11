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


RISK = {"meme": ("밈·고변동", "meme · high vol"), "low-liq": ("유동성 낮음", "thin liquidity"),
        "high": ("고위험", "high risk")}


def alt_rows(lang):
    out = []
    for i, c in enumerate(ALT["coins"][:30]):
        rank = c.get("rank") or i + 1
        label = c["category_label"] if lang == "ko" else (c.get("category_label_en") or c["category_label"])
        risk = c.get("risk")
        badge = ""
        if risk:
            t = RISK.get(risk, RISK["high"])[0 if lang == "ko" else 1]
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
                             + ("" if ratio >= 99.5 else (" · 유통 %d%%" if lang == "ko" else " · circ %d%%") % round(ratio))
                             + "</span>")
        series = [p.get("p") for p in (c.get("spark") or [])]
        out.append(
            '<tr class="%s">' % ("is-top3" if rank <= 3 else "")
            + '<td><span class="alt-rank">%d</span></td>' % rank
            + '<td><div class="alt-coin-cell"><span class="alt-tick" aria-hidden="true">%s</span>' % esc(c["symbol"][:4])
            + '<span><span class="alt-nm">%s %s</span>' % (esc(c["symbol"]), badge)
            + '<span class="alt-sub">%s · %s</span></span></div></td>' % (esc(c["name"]), esc(label))
            + '<td class="num">%s</td>' % fmt_usd(price)
            + "<td>" + "".join(cap_parts) + "</td>"
            + '<td class="num %s">%s</td>' % (cls(ch10), fmt_pct(ch10))
            + '<td class="num %s">%s</td>' % (cls(ch24), fmt_pct(ch24))
            + '<td class="num %s">%s</td>' % ("down" if ath_chg is not None and ath_chg < -80 else "",
                                               fmt_pct(ath_chg, 1))
            + "<td>" + spark_svg(series, "10일 흐름" if lang == "ko" else "10-day trend") + "</td>"
            + "</tr>")
    return "\n".join(out)


def alt_cards(lang):
    out = []
    t_cap, t_fdv, t_circ = ("시가총액", "FDV", "유통") if lang == "ko" else ("Market cap", "FDV", "circ")
    for i, c in enumerate(ALT["coins"][:30]):
        rank = c.get("rank") or i + 1
        label = c["category_label"] if lang == "ko" else (c.get("category_label_en") or c["category_label"])
        risk = c.get("risk")
        badge = ""
        if risk:
            t = RISK.get(risk, RISK["high"])[0 if lang == "ko" else 1]
            badge = '<span class="alt-badge%s">%s</span>' % (" is-meme" if risk == "meme" else "", t)
        cap, fdv = c.get("market_cap"), c.get("fdv")
        series = [p.get("p") for p in (c.get("spark") or [])]
        ath_chg = c.get("ath_change")
        out.append(
            '<div class="alt-card"><div class="alt-card-top">'
            + '<span class="alt-rank">%d</span>' % rank
            + '<span class="alt-card-id"><b>%s</b><span>%s · %s%s</span></span>' % (esc(c["symbol"]), esc(c["name"]), esc(label), badge)
            + '<span class="alt-card-price">%s</span></div>' % fmt_usd(c.get("price"))
            + '<div class="alt-card-mid"><span class="alt-cat-line">%s %s%s</span>%s</div>'
              % (t_cap, fmt_cap(cap), (" · " + t_fdv + " " + fmt_cap(fdv)) if fdv else "",
                 spark_svg(series, "10일 흐름" if lang == "ko" else "10-day trend"))
            + '<div class="alt-card-bot">'
            + '<span>10일<b class="%s">%s</b></span>' % (cls(c.get("change_10d")), fmt_pct(c.get("change_10d")))
            + '<span>24시간<b class="%s">%s</b></span>'.replace("24시간", "24h" if lang == "en" else "24시간")
              % (cls(c.get("change_24h")), fmt_pct(c.get("change_24h")))
            + '<span>%s<b>%s</b></span>' % (t_cap, fmt_cap(cap))
            + '<span>%s<b class="%s">%s</b></span>' % ("고점 대비" if lang == "ko" else "vs ATH",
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
    s = set_span(s, "altBasisFact", (f"{b:%Y-%m-%d} 일봉" if ko else f"{b:%b} {b.day}, {b.year} close") if b else "—")
    s = set_span(s, "altKpiUp", k["up"])
    s = set_span(s, "altKpiUpSub", "30개 중" if ko else "up out of 30")
    s = set_span(s, "altKpiMedian", k["median"])
    s = set_span(s, "altKpiBest", k["best"])
    s = set_span(s, "altKpiBestSub", k["best_sym"])
    s = set_span(s, "altKpiDom", k["dom"])
    s = set_span(s, "altKpiDomSub", "높을수록 알트에 불리" if ko else "higher is worse for altcoins")
    s = set_span(s, "altDomValue", k["dom2"])
    s = set_span(s, "altStatusText", (f"기준 데이터 · {ALT.get('as_of_utc')} 갱신 · 저장된 스냅샷"
                                      if ko else f"Saved snapshot · updated {ALT.get('as_of_utc')}"))
    s = set_span(s, "fxSource", (f"1달러 = {FX:,.0f}원 · CoinGecko 시세 기준 · {KO_REF} 기준" if ko
                                 else f"₩{FX:,.0f} per USD · from CoinGecko quotes · {EN_REF}"))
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


def patch_cycle_top(s, ko):
    """index.html·en/index.html 상단 3개 박스의 초기값을 최신 데이터로 다시 쓴다."""
    lv = [
        _lv_band(CYC_BAND),
        _lv_gt2(R200, 1, 2),
        _lv_gt3(MAYER, 0.8, 2.4, 2.4),
        _lv_gt3(Z, 0.5, 2, 3),
        _lv_gt2(PI, 0, 10),
    ]
    avg = sum(lv) / len(lv)
    green = lv.count(0)
    txt = ["바닥·저평가 구간", "저평가~중립 구간", "중립 구간", "매도 검토 구간", "과열 구간"] if ko else \
          ["Bottom · cheap zone", "Cheap to neutral", "Neutral zone", "Sell-review zone", "Overheated zone"]
    css = ["green", "green", "yellow", "orange", "red"]
    i = 0 if avg < 0.5 else 1 if avg < 1.25 else 2 if avg < 1.75 else 3 if avg < 2.5 else 4
    s = re.sub(r'(<div class="cyc-pos-badge)( is-[a-z]+)?"?( id="posBadge")',
               lambda m: m.group(1) + " is-" + css[i] + '"' + m.group(3), s, count=1)
    s = set_span(s, "posBadge", txt[i])
    s = set_span(s, "posBadgeSub", (f"6개 지표 중 초록 {green} · 공포·탐욕 확인 중" if ko
                                    else f"{green} of 6 green · loading Fear & Greed"))
    s = set_left(s, "posPin", 12.5 + avg * 25)

    since_x = DAYS_H4 / CYC_SPAN * 100
    peak_x = (ATH_DATE - H4).days / CYC_SPAN * 100
    s = set_left(s, "tlFill", since_x, "width")
    s = set_left(s, "tlNow", since_x)
    s = set_left(s, "tlNowLb", since_x)
    s = set_left(s, "tlPeakTick", peak_x)
    s = set_left(s, "tlPeakLb", peak_x)
    s = set_span(s, "tlNowText", f"{DAYS_H4:,}일 · {PROGRESS}%" if ko else f"{DAYS_H4:,} days · {PROGRESS}%")

    low_mult = CYC_LOW / CYC_MODEL
    s = set_left(s, "plPin", _logx(CYC_RTREND))
    s = set_left(s, "plLowMark", _logx(low_mult))
    s = set_left(s, "plModelMark", _logx(1))
    s = set_span(s, "plRatio", f"{CYC_RTREND:.2f}배" if ko else f"{CYC_RTREND:.2f}x")
    where = ("지지선 아래" if ko else "below the Low line") if CYC_RLOW < 1 else \
            (("지지선~추세선 사이" if ko else "between Low and trend") if CYC_RTREND < 1 else
             (("추세선 위" if ko else "above the trend line") if CYC_RTREND < 1.6 else
              ("과열권" if ko else "overheated")))
    s = set_span(s, "plWhere", where)
    s = set_span(s, "plLowMark", f"지지선 {low_mult:.2f}배" if ko else f"Low {low_mult:.2f}x")
    s = set_span(s, "plModelMark", "추세선 1.00배" if ko else "Trend 1.00x")
    s = set_span(s, "plModel", fmt_usd(CYC_MODEL))
    s = set_span(s, "plLow", fmt_usd(CYC_LOW))
    s = set_span(s, "posMa200w", f"{R200:.2f}배" if ko else f"{R200:.2f}x")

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
    s = set_span(s, "tlLowDate", f"{low_dt:%Y.%m.%d}" if ko else f"{low_dt:%b} {low_dt.day}, {low_dt.year}")
    s = set_span(s, "tlLowMdd", f"{(low_p / ATH - 1) * 100:+.1f}%".replace("-", "−"))
    return s


def patch_index(path, lang):
    s = open(path, encoding="utf-8").read()
    ko = lang == "ko"
    s = set_span(s, "btcUsd", usd(PRICE))
    s = set_span(s, "btcKrw", won(KRW))
    s = set_span(s, "athMdd", f"{MDD:.1f}%")
    s = set_span(s, "athDays", f"{DAYS_ATH}일" if ko else f"{DAYS_ATH} days")
    s = set_span(s, "cycDays", f"{DAYS_H4:,}일" if ko else f"{DAYS_H4:,} days")
    s = set_span(s, "cycToHalving", f"{DAYS_H5:,}일" if ko else f"{DAYS_H5:,} days")
    s = set_span(s, "cycHalvingPct", f"{PROGRESS}%")
    s = set_span(s, "sumMa200w", f"{R200:.2f}배" if ko else f"{R200:.2f}×")
    s = set_span(s, "sumMayer", f"{MAYER:.2f}배" if ko else f"{MAYER:.2f}×")
    s = set_span(s, "sumZ", f"{Z:.2f}")
    s = set_span(s, "sumMvrv", f"{MVRV:.2f}")
    s = set_span(s, "sumPi", f"{PI:.0f}%")
    s = set_span(s, "athUsd", usd(ATH))
    s = set_span(s, "dataStatusText", KO_STAMP if ko else EN_STAMP)
    s = set_span(s, "cycSrcDate", f"{AS_OF:%Y.%m.%d}" if ko else f"{AS_OF:%b} {AS_OF.day}, {AS_OF.year}")
    s = patch_cycle_top(s, ko)
    s = re.sub(r'(data-cyc-badge="ma200w">).*?(</)', lambda m: m.group(1) + (f"{R200:.2f}배" if ko else f"{R200:.2f}×") + m.group(2), s)
    s = re.sub(r'(data-cyc-badge="mayer">).*?(</)', lambda m: m.group(1) + (f"{MAYER:.2f}배" if ko else f"{MAYER:.2f}×") + m.group(2), s)
    s = re.sub(r'(data-cyc-badge="z">).*?(</)', lambda m: m.group(1) + f"{Z:.2f}" + m.group(2), s)
    open(path, "w", encoding="utf-8").write(s)


def patch_bottom(path, lang):
    s = open(path, encoding="utf-8").read()
    ko = lang == "ko"
    s = set_span(s, "btcUsd", usd(PRICE))
    s = set_span(s, "btcKrw", won(KRW))
    s = set_span(s, "athMdd", f"{MDD:.2f}%")
    s = set_span(s, "athDays", f"{DAYS_ATH}일" if ko else f"{DAYS_ATH} days")
    s = set_span(s, "dataStatusText", KO_STAMP if ko else EN_STAMP)
    s = set_span(s, "athRefAt", KO_REF if ko else EN_REF)
    s = set_span(s, "bsUpdated", f"{NOW:%Y.%m.%d %H:%M} 갱신" if ko else "updated " + NOW.strftime("%b %d, %H:%M"))
    s = set_span(s, "bsFresh", KO_STAMP if ko else EN_STAMP)
    s = set_span(s, "cycleRefAt", KO_REF if ko else EN_REF)
    s = set_span(s, "fxSource", (f"1달러 = {FX:,.0f}원 · CoinGecko 시세 기준 · {KO_REF} 기준" if ko
                                 else f"₩{FX:,.0f} per USD · from CoinGecko quotes · {EN_REF}"))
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

    if ko:
        s = card_val(s, "200주 이동평균 배수", f"{R200:.2f}배")
        s = card_val(s, "Mayer Multiple (200일선 배수)", f"{MAYER:.2f}배")
    else:
        s = card_val(s, "200-week moving average multiple", f"{R200:.2f}×")
        s = card_val(s, "Mayer Multiple (200-day MA)", f"{MAYER:.2f}×")
    s = s.replace("-61.6%", f"{MDD:.1f}%").replace("-61.61%", f"{MDD:.2f}%")
    open(path, "w", encoding="utf-8").write(s)


def patch_peak(path, lang):
    s = open(path, encoding="utf-8").read()
    ko = lang == "ko"
    s = set_span(s, "pkSinceAth", str(DAYS_ATH))
    s = set_span(s, "pkPriceUsd", usd(PRICE))
    s = set_span(s, "pkPriceKrw", (f"{won(KRW)} · 1달러 {FX:,.0f}원" if ko else f"{won(KRW)} · ₩{FX:,.0f} per USD"))
    s = set_span(s, "pkAthGap", f"{MDD:.1f}%")
    s = set_span(s, "pkRecover", f"+{RECOVER:.1f}%")
    s = set_span(s, "pkStatusText", KO_STAMP if ko else EN_STAMP)
    s = set_span(s, "fxSource", (f"1달러 = {FX:,.0f}원 · CoinGecko 시세 기준 · {KO_REF} 기준" if ko
                                 else f"₩{FX:,.0f} per USD · from CoinGecko quotes · {EN_REF}"))
    s = patch_peak_indicators(s, ko)
    s = s.replace("0 이하 저평가 · 4 이상 과열 · 7 이상 극단 과열", "0 이하 저평가 · 2~3 분할 매도 검토 · 3 이상 강한 과열")
    s = s.replace("Below 0 undervalued · 4+ overheated · 7+ extreme", "Below 0 undervalued · 2–3 consider staged selling · 3+ strongly overheated")
    open(path, "w", encoding="utf-8").write(s)


# ---------------------------------------------------------------- peak 과열 점수(자동 4종)
# peak.js와 같은 식으로 4종(MVRV Z · Pi Cycle · 200주선 · 공포·탐욕 기준값)을 계산해
# 자바스크립트가 없어도 4/7종 점수가 보이게 한다. FNG_REF는 peak.js의 FNG_FALLBACK과 같은 값.
FNG_REF = 5
PI_RATIO = 1 + PI / 100.0
PEAK_W = {"mvrv": 20, "pi": 14, "ma": 14, "fng": 12}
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


def clampv(n, a, b):
    return a if n < a else b if n > b else n


def peak_score():
    sc = {
        "mvrv": clampv((Z + 1) / 8 * 100, 0, 100),
        "pi": clampv((PI_RATIO - 0.4) / 0.6 * 100, 0, 100),
        "ma": clampv((R200 - 0.5) / 4 * 100, 0, 100),
        "fng": clampv((FNG_REF - 10) / 80 * 100, 0, 100),
    }
    total = round(sum(sc[k] * PEAK_W[k] / 100 for k in PEAK_W) * 100 / sum(PEAK_W.values()), 1)
    return sc, total


def set_attr(s, elem_id, attr, value):
    return re.sub(r'(id="%s"[^>]*?%s=")[^"]*(")' % (re.escape(elem_id), attr),
                  lambda m: m.group(1) + value + m.group(2), s, count=1)


def set_text(s, elem_id, text):
    return re.sub(r'(id="%s"[^>]*>)[^<]*' % re.escape(elem_id),
                  lambda m: m.group(1) + text, s, count=1)


def patch_peak_indicators(s, ko):
    sc, total = peak_score()
    score = str(int(round(total)))
    n = 4
    band = next(b for b in PEAK_BANDS if total < b[0])
    band_name, band_desc = (band[2], band[3]) if ko else (band[4], band[5])
    dot = f"{AS_OF:%Y.%m.%d}"

    vals = {
        "mvrv": (f"{Z:.2f}", f"자동 조회 {Z:.2f} (MVRV Z-Score) · {dot} 종가 기준" if ko else
                 f"Auto {Z:.2f} (MVRV Z-Score) · {dot} close"),
        "pi": (f"{PI_RATIO:.2f}", f"자동 조회 {PI_RATIO:.2f} · Pi 스프레드 {PI:.1f}% · {dot} 종가 기준" if ko else
               f"Auto {PI_RATIO:.2f} · Pi spread {PI:.1f}% · {dot} close"),
        "ma": (f"{R200:.2f}", f"200주선 ${MA200W:,.0f} · 자동 계산(CoinMetrics 1,400일선) · 3배 이상 과열" if ko else
               f"200-week MA ${MA200W:,.0f} · computed (CoinMetrics 1,400-day) · 3× or more = overheated"),
    }
    for ind_id, (val, hint) in vals.items():
        pts = f"{sc[ind_id] * PEAK_W[ind_id] / 100:.1f} / {PEAK_W[ind_id]}" + ("점" if ko else " pts")
        s = set_attr(s, f"ind-{ind_id}", "value", val)
        s = set_attr(s, f"rng-{ind_id}", "value", val)
        s = set_text(s, f"pts-{ind_id}", pts)
        s = set_attr(s, f"bar-{ind_id}", "style", f"width:{sc[ind_id]:.1f}%")
        s = set_text(s, f"hint-{ind_id}", hint)
    s = set_text(s, "auto-ma", (f"자동값 {R200:.2f}배" if ko else f"Auto {R200:.2f}×"))

    # 점수 카드(정적 값)
    s = set_text(s, "pkScore", score)
    s = set_attr(s, "pkMeterPin", "style", f"left:{score}%")
    s = set_text(s, "pkCoverage", (f"반영 {n}/7종 · 미입력 {7 - n}종은 계산 제외" if ko else
                                   f"Using {n}/7 · {7 - n} not set, excluded"))
    s = re.sub(r'<p class="pk-coverage-warn[^"]*" id="pkCoverageWarn"',
               '<p class="pk-coverage-warn%s" id="pkCoverageWarn"' % ("" if n > 3 else " is-strong"), s, count=1)
    s = set_text(s, "pkCoverageWarn", (f"{n}/7 지표 반영 — 과거 7개 지표 점수와 직접 비교 불가" if ko else
                                       f"Partial: {n}/7 metrics — not directly comparable to historical 7-metric peaks"))
    s = set_text(s, "pkSourceBadge", (f"자동 {n}종 · 입력 0종 · 미입력 {7 - n}종" if ko else
                                      f"Auto {n} · entered 0 · not set {7 - n}"))
    s = re.sub(r'<div class="pk-verdict [^"]*" id="pkVerdict">[^<]*</div>',
               '<div class="pk-verdict %s" id="pkVerdict">%s</div>' % (band[1], band_name), s, count=1)
    s = set_text(s, "pkScoreDesc", band_desc)
    s = set_text(s, "pkRefScoreNow", score)
    s = set_text(s, "pkScoreMinN", f"{n}/7종" if ko else f"{n}/7 metrics")

    # 기준 표(현재 열)도 같은 값으로
    s = re.sub(r'(<tr><td>(?:MVRV Z-Score|Pi Cycle Top \S+(?: ratio)?)</td>(?:<td class="muted">[^<]*</td>){3})<td>.*?</td></tr>',
               lambda m: m.group(1) + '<td><strong>%s</strong></td></tr>' % (
                   f"{Z:.2f}" if "MVRV" in m.group(1) else f"{PI_RATIO:.2f}"), s)
    return s


def patch_halving(path, lang):
    s = open(path, encoding="utf-8").read()
    ko = lang == "ko"
    s = set_span(s, "hvDaysNum", f"{DAYS_H5:,}" if ko else f"{DAYS_H5:,}")
    s = set_span(s, "hvEstDate", f"{H5:%Y.%m.%d}")
    s = set_span(s, "hvExDate", f"{H5:%Y.%m.%d}")
    s = set_span(s, "hvExDday", f"D-{DAYS_H5:,}")
    s = set_span(s, "hvSinceDays", f"{DAYS_H4:,}일" if ko else f"{DAYS_H4:,} days")
    s = set_span(s, "hvSinceMonths", f"{MONTHS_H4:.1f}개월차" if ko else f"month {MONTHS_H4:.1f}")
    s = set_span(s, "hvNowMonth", f"{MONTHS_H4:.1f}개월" if ko else f"{MONTHS_H4:.1f} months")
    s = set_span(s, "cycNow", f"{MONTHS_H4:.1f}개월차" if ko else f"{MONTHS_H4:.1f} months")
    s = set_span(s, "hvBlockEst", (f"2028.04.13 · D-491 (블록 보정)" if ko else "2028.04.13 · D-491 (block-adjusted)"))
    s = s.replace("현재 낙폭</span><span class=\"down\">-67.6%", "사이클 최저가 기준 낙폭</span><span class=\"down\">-67.6%")
    s = s.replace(">Current drawdown<", ">Drawdown at cycle low<")
    s = s.replace("963일 · 약 31.6개월", f"{DAYS_H4:,}일 · 약 {MONTHS_H4:.1f}개월")
    s = s.replace("963 days · 31.6 months", f"{DAYS_H4:,} days · {MONTHS_H4:.1f} months")
    s = s.replace("963 days (31.6 months)", f"{DAYS_H4:,} days ({MONTHS_H4:.1f} months)")
    s = s.replace("959일, 약 31.5개월째", f"{DAYS_H4:,}일, 약 {MONTHS_H4:.1f}개월째")
    s = s.replace("959 days, about 31.5 months", f"{DAYS_H4:,} days, about {MONTHS_H4:.1f} months")
    open(path, "w", encoding="utf-8").write(s)


def main():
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
    print("done")


if __name__ == "__main__":
    main()
