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
    s = set_span(s, "athRefAt", KO_REF if ko else EN_REF)
    s = set_span(s, "dataStatusText", KO_STAMP if ko else EN_STAMP)
    s = set_span(s, "cycSrcDate", f"{AS_OF:%Y.%m.%d}" if ko else f"{AS_OF:%b} {AS_OF.day}, {AS_OF.year}")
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
    s = s.replace('id="ind-ma" type="number" inputmode="decimal" min="0.3" max="6" step="0.05" value="0.71"',
                  'id="ind-ma" type="number" inputmode="decimal" min="0.3" max="6" step="0.05" value="%.2f"' % R200)
    s = s.replace('id="rng-ma" min="0.3" max="6" step="0.05" value="0.71"',
                  'id="rng-ma" min="0.3" max="6" step="0.05" value="%.2f"' % R200)
    s = s.replace("200주선 $68,467", f"200주선 ${MA200W:,.0f}")
    s = s.replace("200-week MA $68,467", f"200-week MA ${MA200W:,.0f}")
    s = s.replace("자동값 0.71배", f"자동값 {R200:.2f}배").replace("Auto 0.71×", f"Auto {R200:.2f}×")
    s = s.replace("0 이하 저평가 · 4 이상 과열 · 7 이상 극단 과열", "0 이하 저평가 · 2~3 분할 매도 검토 · 3 이상 강한 과열")
    s = s.replace("Below 0 undervalued · 4+ overheated · 7+ extreme", "Below 0 undervalued · 2–3 consider staged selling · 3+ strongly overheated")
    open(path, "w", encoding="utf-8").write(s)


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
