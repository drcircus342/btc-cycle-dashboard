#!/usr/bin/env python3
"""Build the English JavaScript bundles in en/assets/js from the Korean sources.

The Korean pages keep their own scripts untouched. Each English file is the Korean
source with UI strings replaced by English equivalents (plus USD-only formatting
where the Korean code formatted KRW). Run this after changing the Korean scripts:

    python3 tools/build-en-js.py
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "assets", "js")
DST = os.path.join(ROOT, "en", "assets", "js")


def apply(src, pairs, label):
    out = src
    for ko, en in pairs:
        if ko not in out:
            print(f"  ! [{label}] pattern not found: {ko[:60]!r}")
        out = out.replace(ko, en)
    return out


def write(name, text):
    os.makedirs(DST, exist_ok=True)
    path = os.path.join(DST, name)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    left = [ln for ln in text.splitlines() if re.search(r"[\uac00-\ud7a3]", ln)]
    print(f"{name}: {len(text.splitlines())} lines, {len(left)} lines with Hangul")
    for ln in left[:12]:
        print("   ", ln.strip()[:120])


# ---------------------------------------------------------------- common.js
def build_common():
    with open(os.path.join(SRC, "common.js"), encoding="utf-8") as fh:
        write("common.js", fh.read())


# ---------------------------------------------------------------- btc-data.js
BTC_DATA = [
    ('throw new Error("가격 필드를 찾지 못함")', 'throw new Error("price field missing")'),
    ('''  /* 큰 원화 금액은 '억/만' 단위를 함께 보여 준다. */
  function fmtKrwShort(v) {
    if (v === null || v === undefined || !isFinite(v)) return "—";
    var eok = Math.floor(v / 100000000);
    var man = Math.round((v % 100000000) / 10000);
    if (eok >= 1) return eok.toLocaleString("ko-KR") + "억 " + (man ? man.toLocaleString("ko-KR") + "만" : "") + "원";
    return man.toLocaleString("ko-KR") + "만원";
  }''',
     '''  /* Compact USD amount: $1.7B, $12.4M, $950K. */
  function fmtKrwShort(v) {
    if (v === null || v === undefined || !isFinite(v)) return "—";
    var n = Math.abs(v);
    if (n >= 1e12) return "$" + (v / 1e12).toFixed(1) + "T";
    if (n >= 1e9) return "$" + (v / 1e9).toFixed(1) + "B";
    if (n >= 1e6) return "$" + (v / 1e6).toFixed(1) + "M";
    if (n >= 1e3) return "$" + Math.round(v / 1e3) + "K";
    return "$" + Math.round(v);
  }'''),
    ('if (min < 1) return "방금 전";', 'if (min < 1) return "just now";'),
    ('if (min < 60) return min + "분 전";', 'if (min < 60) return min + " min ago";'),
    ('if (hr < 24) return hr + "시간 전";', 'if (hr < 24) return hr + " hr ago";'),
    ('return Math.floor(hr / 24) + "일 전";', 'return Math.floor(hr / 24) + " days ago";'),
    ("/* 마지막 확인 기준값", "/* Last confirmed snapshot"),
]


def build_btc_data():
    with open(os.path.join(SRC, "btc-data.js"), encoding="utf-8") as fh:
        write("btc-data.js", apply(fh.read(), BTC_DATA, "btc-data"))


# ---------------------------------------------------------------- dashboard.js
DASH = [
    ('ui.change.textContent = D.fmtPct(d.change24h) + " (24시간)";',
     'ui.change.textContent = D.fmtPct(d.change24h) + " (24h)";'),
    ('if (ui.krw) ui.krw.textContent = D.fmtKrw(d.krw);',
     'if (ui.krw) ui.krw.textContent = "24h range " + D.fmtUsd(d.low24h) + " – " + D.fmtUsd(d.high24h);'),
    ('if (ui.athDate) ui.athDate.textContent = D.fmtDate(d.athDate) + " 고점";',
     'if (ui.athDate) ui.athDate.textContent = D.fmtDate(d.athDate) + " peak";'),
    ('ui.athDays.textContent = days !== null ? days + "일" : "—";',
     'ui.athDays.textContent = days !== null ? days + " days" : "—";'),
    ('var days = kstDaysSince(d.athDate);', 'var days = kstDaysSince(d.athDate);'),
    ('/* 경과일은 한국 시간 날짜 기준으로 센다(정적 값·반감기 페이지와 같은 날짜가 되도록). */',
     '/* days elapsed are counted on the Korean calendar date (matches the static values) */'),
    ('ui.refresh.textContent = "불러오는 중…";', 'ui.refresh.textContent = "Loading…";'),
    ('ui.refresh.textContent = "↻ 새로고침";', 'ui.refresh.textContent = "↻ Refresh";'),
    ('if (mdd.ratio) mdd.ratio.textContent = (trough / peak).toFixed(3) + "배";',
     'if (mdd.ratio) mdd.ratio.textContent = (trough / peak).toFixed(3) + "×";'),
    ('''      fib.rows.innerHTML = '<p class="small muted">고점과 저점을 입력하면 가격대가 계산됩니다. (고점 &gt; 저점)</p>';''',
     '''      fib.rows.innerHTML = '<p class="small muted">Enter a high and a low to calculate levels (high &gt; low).</p>';'''),
    ('''    var cur = D.state.data.usd;
    var rate = fxRate();
    var html = "";''',
     '''    var cur = D.state.data.usd;
    var rate = fxRate();
    var html = "";'''),
    ('''        "<small>" + D.fmtKrw(price * rate) + " · 현재가 대비 " + (diff > 0 ? "+" : "") + diff.toFixed(1) + "%</small></span>" +''',
     '''        "<small>" + (diff > 0 ? "+" : "") + diff.toFixed(1) + "% vs now</small></span>" +'''),
    ('''        ? "저점 " + D.fmtUsd(low) + "에서 반등할 때 <strong>0.382 지점 " + D.fmtUsd(lvl382) + "</strong>과 <strong>0.618 지점 " + D.fmtUsd(lvl618) + "</strong>이 1차·2차 목표가로 자주 언급됩니다."
        : "고점 " + D.fmtUsd(high) + "에서 밀릴 때 <strong>0.382 지지선 " + D.fmtUsd(lvl382) + "</strong>, <strong>0.618 지지선 " + D.fmtUsd(lvl618) + "</strong>을 참고합니다.";''',
     '''        ? "From the low of " + D.fmtUsd(low) + ", the <strong>0.382 level at " + D.fmtUsd(lvl382) + "</strong> and the <strong>0.618 level at " + D.fmtUsd(lvl618) + "</strong> are the commonly cited first and second upside targets."
        : "From the high of " + D.fmtUsd(high) + ", watch the <strong>0.382 support at " + D.fmtUsd(lvl382) + "</strong> and the <strong>0.618 support at " + D.fmtUsd(lvl618) + "</strong>.";'''),
    ('{ id: "mdd", title: "고점 대비 MDD -70% 이상", desc: "역대 약세장 저점은 대부분 -75~-87% 구간이었습니다. 현재 낙폭을 위 계산기로 확인하세요.", guide: "bitcoin-mdd-bear-market.html" }',
     '{ id: "mdd", title: "Drawdown from ATH at -70% or deeper", desc: "Past bear-market lows mostly formed between -75% and -87%. Check the current drawdown with the calculator above.", guide: "bitcoin-mdd-bear-market.html" }'),
    ('{ id: "puell", title: "Puell Multiple 0.5 이하", desc: "채굴자 수익이 1년 평균의 절반 아래로 떨어진 항복 구간. 과거 바닥권에서 자주 관측됐습니다.", guide: "puell-multiple.html" }',
     '{ id: "puell", title: "Puell Multiple at 0.5 or below", desc: "Miner revenue falls below half of its one-year average — a capitulation zone often seen near past lows.", guide: "puell-multiple.html" }'),
    ('{ id: "pi", title: "Pi Cycle Bottom 신호 발생", desc: "150일 지수이동평균(EMA)이 471일 단순이동평균(SMA)×0.745 아래로 교차하는 순간. 과거 데이터 기반 지표이며 이후 추가 하락이 발생할 수 있습니다.", guide: "pi-cycle-bottom.html" }',
     '{ id: "pi", title: "Pi Cycle Bottom signal fires", desc: "The 150-day EMA crosses below 0.745 × the 471-day SMA. A past-data indicator: a deeper decline can still follow the signal.", guide: "pi-cycle-bottom.html" }'),
    ('{ id: "ma200w", title: "200주 이동평균선 이탈 또는 근접", desc: "장기 추세선 아래로 내려간 구간은 과거 저점 국면에서 자주 관측됐습니다. 다만 이후 더 밑도는 경우도 있었습니다.", guide: "200-week-moving-average.html" }',
     '{ id: "ma200w", title: "Price at or below the 200-week moving average", desc: "Trading below the long-term trend line has often been observed near past lows — but price has also undercut it further.", guide: "200-week-moving-average.html" }'),
    ('{ id: "fear", title: "공포·탐욕지수 10 이하 (극단적 공포)", desc: "대중 심리가 극단으로 얼어붙은 상태. 역발상 지표로 참고됩니다.", guide: "fear-greed-index.html" }',
     '{ id: "fear", title: "Fear & Greed Index at 10 or below (extreme fear)", desc: "Crowd sentiment is frozen. Commonly used as a contrarian reference.", guide: "fear-greed-index.html" }'),
    ('{ id: "mvrv", title: "MVRV Z-Score 0 이하", desc: "시가총액이 실현시가총액 아래로 내려간 상태. 온체인 기준 과거 저평가 구간에서 관측됐습니다.", guide: "mvrv-z-score.html" }',
     '{ id: "mvrv", title: "MVRV Z-Score at 0 or below", desc: "Market cap sits below realized cap — a reading observed at past on-chain lows.", guide: "mvrv-z-score.html" }'),
    ('{ id: "cycle", title: "4년 사이클상 고점 후 12~14개월 경과", desc: "반감기 사이클에서 저점은 고점 후 12~14개월에 형성되는 경우가 많았습니다.", guide: "halving-cycle-timing.html" }',
     '{ id: "cycle", title: "12–14 months since the cycle peak", desc: "In halving cycles, lows have often formed 12–14 months after the high.", guide: "halving-cycle-timing.html" }'),
    ('    /* 저점이 오늘 갱신됐는지, 과거 관측치인지에 따라 고점→저점 기간의 끝을 정한다. */',
     '    /* the peak-to-low span ends at the low date when the low is a past observation */'),
    ('var GUIDE_BASE = "guides/";', 'var GUIDE_BASE = "/en/guides/";'),
    ('var GUIDE_LABEL = "해설";', 'var GUIDE_LABEL = "Guide";'),
    ("/* 지표별 해설 가이드 (영문판은 build-en-js.py가 ../guides/로 바꾼다) */", "/* guide link for each indicator (the English guides live under /en/guides/) */"),
    ('현재 수치·출처·판단을 메모하세요 (이 브라우저에만 저장)',
     'Add the current reading, source and your call (saved in this browser only)'),
    ('if (done === 0) msg = "아직 체크한 항목이 없습니다. 지표를 확인하며 하나씩 표시해 보세요.";',
     'if (done === 0) msg = "Nothing checked yet. Work through the indicators one at a time.";'),
    ('else if (done <= 2) msg = "충족 항목이 적습니다. 아직 과거 바닥과 비슷한 조건이라고 보기 어려운 구간입니다.";',
     'else if (done <= 2) msg = "Few conditions met. Still hard to call these past-bottom-like conditions.";'),
    ('else if (done <= 4) msg = "일부 지표가 과거 바닥 범위와 겹칩니다. 다른 지표가 함께 켜지는지 확인할 구간입니다.";',
     'else if (done <= 4) msg = "Some indicators overlap the range seen at past lows. Check whether others fire too.";'),
    ('else msg = "과거 기준으로는 바닥권에서 자주 나온 조합입니다. 다만 지표는 미래를 보장하지 않습니다.";',
     'else msg = "A combination often seen near past lows — but no indicator set guarantees the future.";'),
    ('if (!window.confirm("체크 표시와 메모를 모두 지울까요? (이 브라우저에만 저장된 내용입니다)")) return;',
     'if (!window.confirm("Clear all checkmarks and notes? (Stored only in this browser.)")) return;'),
]


def build_dashboard():
    with open(os.path.join(SRC, "dashboard.js"), encoding="utf-8") as fh:
        write("dashboard.js", apply(fh.read(), DASH, "dashboard"))






# ---------------------------------------------------------------- peak.js
PEAK = [
    # helpers
    ('''  function krw(v) {
    if (!isNum(v)) return "—";
    return "₩" + Math.round(v).toLocaleString("ko-KR");
  }
  function krwShort(v) {
    if (!isNum(v)) return "—";
    var man = Math.round(v / 10000);
    var eok = Math.floor(man / 10000);
    var rest = man % 10000;
    if (eok === 0) return man.toLocaleString("ko-KR") + "만 원";
    return eok.toLocaleString("ko-KR") + "억 " + (rest ? rest.toLocaleString("ko-KR") + "만 " : "") + "원";
  }''',
     '''  function krw(v) {
    if (!isNum(v)) return "—";
    return "$" + Math.round(v).toLocaleString("en-US");
  }
  function krwShort(v) {
    if (!isNum(v)) return "—";
    var n = Math.abs(v);
    if (n >= 1e9) return "$" + (v / 1e9).toFixed(1) + "B";
    if (n >= 1e6) return "$" + (v / 1e6).toFixed(1) + "M";
    if (n >= 1e3) return "$" + Math.round(v / 1e3) + "K";
    return "$" + Math.round(v);
  }'''),
    # indicator definitions
    ('  var CYCLE_URL = "assets/data/cycle-metrics.json";', '  var CYCLE_URL = "../assets/data/cycle-metrics.json";'),
    ('applyMa(ma, "자동 계산(CoinMetrics 1,400일선)", true);', 'applyMa(ma, "computed (CoinMetrics 1,400-day)", true);'),
    ('/* 200주 이동평균·MVRV Z-Score·Pi Cycle 비율은 사이트 공통 데이터',
     '/* The 200-week MA, MVRV Z-Score and Pi Cycle ratio use the site data'),
    ('     (cycle-metrics.json, CoinMetrics 일봉·실현시총 기준)를 먼저 쓴다.',
     '     (cycle-metrics.json, CoinMetrics daily closes / realised cap) first.'),
    ('     대시보드·바닥 페이지와 같은 값이 되고, 200주선만 실패하면 Coinbase 일봉으로 직접 계산한다. */',
     '     This keeps it equal to the dashboard and bottom pages; if the 200-week MA is missing it computes from Coinbase daily candles. */'),
    ('// cycle-metrics.json의 최신 일봉 날짜 (YYYY-MM-DD)',
     '// latest daily close date in cycle-metrics.json (YYYY-MM-DD)'),
    ('/* 자동 조회 지표는 마지막으로 확인된 값(2026-12-10 기준)을 먼저 채우고, 조회가 끝나면 덮어쓴다.',
     '/* Auto indicators start from the last confirmed values (2026-12-10) and are overwritten once the fetch returns.'),
    ('     4종이 바로 채워져 첫 화면에서도 4/7종 점수가 보인다. */',
     '     With four filled in, the first paint already shows the 4/7 score. */'),
    ('      · Puell·NUPL·펀딩비: 무료 API가 없어 직접 입력',
     '      · Puell, NUPL, funding: no free API, entered by hand'),
    ('   1) 과열 지표 7종 가중 합산 → 과열 점수(0~100) + 구간 판정',
     '   1) Seven overheat indicators → weighted overheat score (0~100) and band'),

# ---- placeholder
    ('guide: "0 이하 저평가 · 2~3 분할 매도 검토 · 3 이상 강한 과열",', 'guide: "Below 0 undervalued · 2–3 consider staged selling · 3+ overheated",'),
    ('>원리</a> · <a href="https://www.bitcoinmagazinepro.com/charts/mvrv-zscore/"', '>How it works</a> · <a href="https://www.bitcoinmagazinepro.com/charts/mvrv-zscore/"'),
    ('<a href="guides/mvrv-z-score.html">', '<a href="guides/">'),
    ('guide: "0.5 이하 항복 · 4 이상 과열",', 'guide: "0.5 or below capitulation · 4+ overheated",'),
    ('>원리</a> · <a href="https://www.bitcoinmagazinepro.com/charts/puell-multiple/"', '>How it works</a> · <a href="https://www.bitcoinmagazinepro.com/charts/puell-multiple/"'),
    ('name: "Pi Cycle Top 비율",', 'name: "Pi Cycle Top ratio",'),
    ('guide: "111일선 ÷ (350일선×2) · 1.0 이상이면 신호",', 'guide: "111-day ÷ (350-day × 2) · 1.0 or above = signal",'),
    ('>원리</a> · <a href="https://www.bitcoinmagazinepro.com/charts/pi-cycle-top-indicator/"', '>How it works</a> · <a href="https://www.bitcoinmagazinepro.com/charts/pi-cycle-top-indicator/"'),
    ('<a href="guides/pi-cycle-bottom.html">', '<a href="guides/">'),
    ('name: "200주선 대비 배수",', 'name: "Price vs 200-week MA",'),
    ('guide: "가격 ÷ 200주 이동평균 · 3배 이상 과열",', 'guide: "Price ÷ 200-week moving average · 3× or more = overheated",'),
    ('>원리</a>\',', '>How it works</a>\','),
    ('name: "공포·탐욕지수",', 'name: "Fear & Greed Index",'),
    ('guide: "0~100 · 80 이상 극단적 탐욕",', 'guide: "0–100 · 80+ extreme greed",'),
    ('>원리</a> · <a href="https://alternative.me/crypto/fear-and-greed-index/"', '>How it works</a> · <a href="https://alternative.me/crypto/fear-and-greed-index/"'),
    ('<a href="guides/fear-greed-index.html">', '<a href="guides/">'),
    ('<a href="guides/puell-multiple.html">', '<a href="guides/">'),
    ('name: "NUPL (장기보유자 수익성)",', 'name: "NUPL (long-term holder profit)",'),
    ('guide: "0 이하 항복 · 0.75 이상 과열 (LTH-SOPR도 같은 방향)",', 'guide: "0 or below capitulation · 0.75+ overheated (LTH-SOPR tends to agree)",'),
    ('>값 확인</a>\'', '>Check value</a>\''),
    ('name: "선물 펀딩비 (8시간)",', 'name: "Futures funding (8h)",'),
    ('guide: "0.05% 이상이면 롱 과열 · 연환산 50% 수준",', 'guide: "0.05%+ means long overheating · ~50% annualized",'),
    # bands
    ('{ max: 25, cls: "is-1", name: "저점·축적 구간", desc: "과열 신호가 거의 없습니다. 지금은 고점보다 바닥을 논의하는 구간에 가깝습니다." }',
     '{ max: 25, cls: "is-1", name: "Bottom / accumulation", desc: "Almost no overheating signals. This looks closer to a bottom debate than a top." }'),
    ('{ max: 45, cls: "is-2", name: "중립·상승 구간", desc: "일부 지표가 데워지고 있습니다. 아직 고점 신호라고 보기는 이릅니다." }',
     '{ max: 45, cls: "is-2", name: "Neutral / advancing", desc: "Some indicators are warming up. Too early to call it a top signal." }'),
    ('{ max: 65, cls: "is-3", name: "과열 진입", desc: "과열 조합이 만들어지는 중입니다. 분할 매도 계획을 점검할 구간입니다." }',
     '{ max: 65, cls: "is-3", name: "Overheating begins", desc: "An overheated combination is forming. Time to review your staged selling plan." }'),
    ('{ max: 101, cls: "is-4", name: "고점 경계", desc: "역대 고점에서 관측된 과열 조합과 비슷합니다. 다만 고점을 확정하는 신호는 아닙니다." }',
     '{ max: 101, cls: "is-4", name: "Top warning zone", desc: "Similar to the overheated combinations seen at past peaks — but not a confirmation of a top." }'),
    # indicator UI
    ('has ? "입력됨" : "미입력 · 계산 제외"', 'has ? "Entered" : "Not set · excluded"'),
    ('(has ? (state.liveAuto[ind.id] ? "자동" : "기준값") : "자동 조회")', '(has ? (state.liveAuto[ind.id] ? "Auto" : "Reference") : "Auto")'),
    ('placeholder="\' + (ind.auto ? "자동 조회" : "미입력") + \'"', 'placeholder="\' + (ind.auto ? "auto" : "not set") + \'"'),
    ('(has ? "0 / " + ind.w + "점" : "계산 제외")', '(has ? "0 / " + ind.w + " pts" : "excluded")'),
    (': "계산 제외");', ': "excluded");'),
    ('\'<span class="muted">미입력</span>\'', '\'<span class="muted">not set</span>\''),
    ("' 값\">'", "' value\">'"),
    ("' 조절\">'", "' adjust\">'"),
    ('>기여도</span>', '>Contribution</span>'),
    ("자동값</button>", "Use auto</button>"),
    ('pts.toFixed(1) + " / " + ind.w + "점"', 'pts.toFixed(1) + " / " + ind.w + " pts"'),
    ('v.toFixed(1) + "배"', 'v.toFixed(1) + "×"'),
    # fng labels
    ('''    var map = {
      "Extreme Fear": "극단적 공포",
      "Fear": "공포",
      "Neutral": "중립",
      "Greed": "탐욕",
      "Extreme Greed": "극단적 탐욕"
    };
    return map[cls] || cls || "";''',
     '''    return cls || "";'''),
    ('btn.textContent = "자동값 " + formatInd(ind, value);', 'btn.textContent = "Auto " + formatInd(ind, value);'),
    ('setTag(ind.id, "직접 입력", "");', 'setTag(ind.id, "Manual", "");'),
    ('setTag(ind.id, "미입력 · 계산 제외", "pk-tag-empty");', 'setTag(ind.id, "Not set · excluded", "pk-tag-empty");'),
    ('setTag(ind.id, state.liveAuto[ind.id] ? "자동" : "기준값", state.liveAuto[ind.id] ? "pk-tag-auto" : "");',
     'setTag(ind.id, state.liveAuto[ind.id] ? "Auto" : "Reference", state.liveAuto[ind.id] ? "pk-tag-auto" : "");'),
    ('setTag(id, state.manual[id] ? "직접 입력" : (state.liveAuto[id] ? "자동" : "기준값"),\n      state.manual[id] ? "" : (state.liveAuto[id] ? "pk-tag-auto" : ""));',
     'setTag(id, state.manual[id] ? "Manual" : (state.liveAuto[id] ? "Auto" : "Reference"),\n      state.manual[id] ? "" : (state.liveAuto[id] ? "pk-tag-auto" : ""));'),
    ('      · 200주선 배수·MVRV Z-Score·Pi Cycle 비율: 사이트 공통 데이터',
     '      · 200W MA multiple, MVRV Z-Score, Pi Cycle ratio: site data'),
    ('        (assets/data/cycle-metrics.json, CoinMetrics 일봉·실현시총 기준) 자동 반영',
     '        (assets/data/cycle-metrics.json, CoinMetrics daily closes / realised cap) applied automatically'),
    ('"자동 조회 " + Number(z).toFixed(2) + " (MVRV Z-Score)"', '"Auto " + Number(z).toFixed(2) + " (MVRV Z-Score)"'),
    ('"자동 조회 " + Number(ratio).toFixed(2) +', '"Auto " + Number(ratio).toFixed(2) +'),
    ('" · Pi 스프레드 " + spread.toFixed(1) + "%"', '" · Pi spread " + spread.toFixed(1) + "%"'),
    ('refDateLabel() ? " · " + refDateLabel() + " 종가 기준" : ""', 'refDateLabel() ? " · " + refDateLabel() + " close" : ""'),
    ('"자동 동기화 기준값 " + MVZ_FALLBACK + " · 직접 고칠 수 있습니다"',
     '"Auto-synced reference " + MVZ_FALLBACK + " · editable"'),
    ('"자동 동기화 기준값 " + PI_RATIO_FALLBACK + " · 직접 고칠 수 있습니다"',
     '"Auto-synced reference " + PI_RATIO_FALLBACK + " · editable"'),
    ('"자동 " + autoOk + "종 · 입력 " + manual + "종 · 미입력 " + (IND.length - total) + "종"',
     '"Auto " + autoOk + " · entered " + manual + " · not set " + (IND.length - total)'),
    ('"자동 조회 " + v + " (" + koreanFng(d.value_classification) + ") · " +\n          (at.getMonth() + 1) + "월 " + at.getDate() + "일 기준"',
     '"Auto · " + v + " (" + koreanFng(d.value_classification) + ") · " +\n          (at.getMonth() + 1) + "/" + at.getDate()'),
    ('"자동 동기화 · 기준값 5 (2026.12.09)"', '"Auto-synced · reference value 5 (2026.12.09)"'),
    ('setTag("fng", "기준값", "");', 'setTag("fng", "Reference", "");'),
    ('applyMa(cached.ma, "자동 계산(저장값)", true);', 'applyMa(cached.ma, "computed (cached)", true);'),
    ('applyMa(MA_FALLBACK, "기준 데이터 반영 (자동 동기화)", false);', 'applyMa(MA_FALLBACK, "Reference data synced", false);'),
    ('throw new Error("일봉 부족 " + keys.length);', 'throw new Error("not enough daily candles " + keys.length);'),
    ('throw new Error("주봉 부족 " + last200.length);', 'throw new Error("not enough weekly candles " + last200.length);'),
    ('applyMa(ma, "자동 계산(Coinbase 일봉)", true);', 'applyMa(ma, "computed from Coinbase daily candles", true);'),
    ('applyMa(MA_FALLBACK, "자동 계산 실패 · 최근 확인값", false);', 'applyMa(MA_FALLBACK, "Reference data synced", false);'),
    ('btn.textContent = "자동값 " + round(multiple, 2) + "배";', 'btn.textContent = "Auto " + round(multiple, 2) + "×";'),
    ('hint.textContent = "200주선 " + usd(ma) + " · " + how + " · 3배 이상 과열";', 'hint.textContent = "200-week MA " + usd(ma) + " · " + how + " · 3× or more = overheated";'),
    ('setTag("ma", state.liveAuto.ma ? "자동" : "기준값", state.liveAuto.ma ? "pk-tag-auto" : "");', 'setTag("ma", state.liveAuto.ma ? "Auto" : "Reference", state.liveAuto.ma ? "pk-tag-auto" : "");'),
    # price block
    # multiple
    ('setText("multTargetKrw", krw(target * state.fx) + " · " + krwShort(target * state.fx));',
     'setText("multTargetKrw", mult.toFixed(1) + "× the cycle low");'),
    ('mult.toFixed(1) + "배"', 'mult.toFixed(1) + "×"'),
    ('"이번 사이클 저점 (" + usd(CYCLE_LOW) + ")"', '"This cycle low (" + usd(CYCLE_LOW) + ")"'),
    ('"목표 " + usd(target) + " · 남은 상승 " + pct(upside, 0)', '"Target " + usd(target) + " · upside " + pct(upside, 0)'),
    ('title = "보수적 시나리오";', 'title = "Conservative scenario";'),
    ('desc = "저점 대비 " + mult.toFixed(1) + "배. 역대 배수(8~567배)보다 크게 낮게 잡은 값입니다.";',
     'desc = mult.toFixed(1) + "× the low — far below historical multiples (8× to 567×).";'),
    ('title = "기본 시나리오";', 'title = "Base scenario";'),
    ('desc = "저점 대비 " + mult.toFixed(1) + "배. 최근 사이클 8.1배의 절반 이하를 가정했습니다.";',
     'desc = mult.toFixed(1) + "× the low — half or less of the 8.1× multiple of the last cycle.";'),
    ('title = "강세 시나리오";', 'title = "Bull scenario";'),
    ('desc = "저점 대비 " + mult.toFixed(1) + "배. 배수 감소 추세를 거스르는 가정입니다.";',
     'desc = mult.toFixed(1) + "× the low — an assumption that breaks the shrinking-multiple trend.";'),
    # fibonacci
    ('host.innerHTML = \'<p class="small muted">고점이 저점보다 커야 계산됩니다. 값을 확인해 주세요.</p>\';',
     'host.innerHTML = \'<p class="small muted">The high must be greater than the low. Please check the values.</p>\';'),
    ('''          '<span class="price">' + usd(price) +
            "<small>" + krw(price * state.fx) + "</small>" +
          "</span>" +''',
     '''          '<span class="price">' + usd(price) +
            "<small>" + pct(up, 1) + "</small>" +
          "</span>" +'''),
    ('''    setText("fibNote", "1.618(황금률) 지점은 " + usd(goldenPrice) + "(" + krwShort(goldenPrice * state.fx) +
      ")입니다. 확장 목표는 추세가 이어질 때 참고하는 값이고, 도달을 보장하지 않습니다.");''',
     '''    setText("fibNote", "The 1.618 (golden ratio) level is " + usd(goldenPrice) +
      ". Extension targets are reference levels when a trend continues; they are not guaranteed to be reached.");'''),
    # exit simulator
    ('{ no: "1차", price:', '{ no: "T1", price:'),
    ('{ no: "2차", price:', '{ no: "T2", price:'),
    ('{ no: "3차", price:', '{ no: "T3", price:'),
    ('''        "<td>" + usd(c.price) + ' <span class="tiny muted">' + krwShort(c.price * state.fx) + "</span></td>" +
        "<td>" + c.sold.toFixed(4) + " BTC</td>" +
        "<td>" + usd(c.got) + "</td>" +
        "<td>" + krw(c.got * state.fx) + "</td>" +''',
     '''        "<td>" + usd(c.price) + "</td>" +
        "<td>" + c.sold.toFixed(4) + " BTC</td>" +
        "<td>" + usd(c.got) + "</td>" +'''),
    ('setText("exitTotalKrw", krw(totalUsd * state.fx) + " · " + krwShort(totalUsd * state.fx));',
     'setText("exitTotalKrw", soldQty > 0 ? "avg " + usd(avg) : "—");'),
    ('''      note.innerHTML = "세 단계 비중의 합은 <strong>" + sumW.toFixed(0) + "%</strong>입니다. " +
        (sumW < 100 ? "남은 " + (100 - sumW).toFixed(0) + "%는 계속 보유합니다." :
         sumW > 100 ? "100%를 넘어 남은 물량보다 많이 매도하는 계산이 됩니다." : "전량 매도하는 계산입니다.");''',
     '''      note.innerHTML = "The three weights add up to <strong>" + sumW.toFixed(0) + "%</strong>. " +
        (sumW < 100 ? "The remaining " + (100 - sumW).toFixed(0) + "% stays invested." :
         sumW > 100 ? "Above 100% — this sells more than you hold." : "This sells the whole position.");'''),
    ('''      ? "평균 " + usd(avg) + "에 " + (soldQty / (qty || 1) * 100).toFixed(0) + "% 매도"
      : "목표가와 비중을 넣어 주세요");''',
     '''      ? "Sell " + (soldQty / (qty || 1) * 100).toFixed(0) + "% at an average of " + usd(avg)
      : "Enter targets and weights");'''),
    ('''      ? "매도 비중 합계가 100%를 넘습니다. 초과분은 잔여 수량에서 잘라 계산했습니다."
      : "목표가에 모두 닿았을 때 기준입니다. 도달하지 못하면 실제 회수금은 줄어듭니다.");''',
     '''      ? "The weights exceed 100%; the excess was capped at your remaining quantity."
      : "Assumes every target is hit. If they are not, actual proceeds will be lower.");'''),
    ("    /* 반영 지표가 4종 미만이면 점수 숫자를 숨기고 안내 문구를 보여 준다(오해 방지). */",
     "    /* Below four filled indicators, hide the number and show guidance instead. */"),
    ('n + "/" + IND.length + "종"', 'n + "/" + IND.length + " metrics"'),
]


def build_peak():
    with open(os.path.join(SRC, "peak.js"), encoding="utf-8") as fh:
        write("peak.js", apply(fh.read(), PEAK, "peak"))





# ---------------------------------------------------------------- backtest.js
BACKTEST = [
    ('currency: "krw",', 'currency: "usd",'),
    ('preset: "cycle2020",', 'preset: "all",'),
    ('    initial: 10000000,\n    monthly: 500000,', '    initial: 10000,\n    monthly: 500,'),
    ('var DATA_URL = "assets/data/btc-history.json";', 'var DATA_URL = "../assets/data/btc-history.json";'),
    ('"btc.bt.settings.v1"', '"btc.bt.settings.v1.en"'),
    ('return Math.round(v).toLocaleString("ko-KR");', 'return Math.round(v).toLocaleString("en-US");'),
    ('''  function fmtKrwShort(v) {
    var abs = Math.abs(v);
    if (abs >= 100000000) {
      var eok = Math.floor(abs / 100000000);
      var man = Math.round((abs % 100000000) / 10000);
      return (v < 0 ? "-" : "") + "₩" + eok.toLocaleString("ko-KR") + "억" + (man ? " " + man.toLocaleString("ko-KR") + "만" : "");
    }
    var m = Math.round(abs / 10000);
    return (v < 0 ? "-" : "") + "₩" + m.toLocaleString("ko-KR") + "만";
  }''',
     '''  function fmtKrwShort(v) {
    var abs = Math.abs(v);
    var sign = v < 0 ? "-" : "";
    if (abs >= 1e9) return sign + "$" + (abs / 1e9).toFixed(1) + "B";
    if (abs >= 1e6) return sign + "$" + (abs / 1e6).toFixed(1) + "M";
    if (abs >= 1e3) return sign + "$" + Math.round(abs / 1e3) + "K";
    return sign + "$" + Math.round(abs);
  }'''),
    # strategy definitions
    ('name: "단순 적립·보유",', 'name: "Plain DCA & hold",'),
    ('tag: "벤치마크",', 'tag: "Benchmark",'),
    ('rule: "매월 받은 돈 전액을 그 자리에서 매수하고 팔지 않습니다.",', 'rule: "Buys the full monthly contribution at that week\'s close and never sells.",'),
    ('name: "세일러형 적립",', 'name: "Saylor-style accumulation",'),
    ('tag: "무매도 축적",', 'tag: "No selling",'),
    ('rule: "평시엔 월 적립액의 70%만 매수해 현금을 쌓고, 전고점 대비 -30%에서 150%, -50%에서 200%로 적립을 늘립니다. 매도는 하지 않습니다.",',
     'rule: "Buys only 70% of the monthly amount in normal weeks and keeps the rest in cash; raises buying to 150% at -30% from the all-time high and 200% at -50%. Never sells.",'),
    ('name: "코웬형 밴드 매매",', 'name: "Cowen-style risk bands",'),
    ('tag: "200주선·낙폭",', 'tag: "200W MA · drawdown",'),
    ('rule: "200주선 이하 또는 전고점 대비 -50% 이하에서 현금 전액 매수, 200주선 2.5배 이상에서 매월 보유의 30%씩 익절합니다.",',
     'rule: "Buys all cash at or below the 200-week MA or at -50% from the all-time high; sells 30% of the position each month at 2.5× the 200-week MA or above.",'),
    ('name: "플랜B형 바닥·상단",', 'name: "PlanB-style floor and ceiling",'),
    ('tag: "200주선·반감기",', 'tag: "200W MA · halving",'),
    ('rule: "200주선 이하에서 현금 전액 매수, 반감기 1년 뒤부터 200주선 2.2배 이상에서 매월 보유의 25%씩 익절합니다.",',
     'rule: "Buys all cash below the 200-week MA; from one year after the halving, sells 25% of the position each month at 2.2× the 200-week MA or above.",'),
    ('name: "브란트형 추세·손절",', 'name: "Brandt-style trend and stop",'),
    ('tag: "50주선 돌파",', 'tag: "50W MA breakout",'),
    ('rule: "50주선을 위로 돌파하면 현금의 60%로 진입하고, 보유 중 최고가에서 -20% 내려오면 전량 매도한 뒤 다음 돌파를 기다립니다.",',
     'rule: "Enters with 60% of cash on a break above the 50-week MA; sells everything at -20% from the position high and waits for the next breakout.",'),
    ('name: "헤이즈·팔형 모멘텀",', 'name: "Hayes/Pal-style momentum",'),
    ('tag: "사이클 모멘텀",', 'tag: "Cycle momentum",'),
    ('rule: "50주선 위에서는 현금 전액 매수, 50주선 아래로 내려가면 평가금액의 30%만 남기고 현금 70%로 방어합니다.",',
     'rule: "Buys all cash above the 50-week MA; below it, keeps only 30% of equity value invested and holds 70% in cash.",'),
    ('name: "내 전략",', 'name: "My strategy",'),
    ('tag: "직접 설정",', 'tag: "Custom",'),
    # custom rule text
    ('if (c.buyMode === "always") buy = "매월 전액 매수";', 'if (c.buyMode === "always") buy = "buy every month";'),
    ('else if (c.buyMode === "dd") buy = "전고점 대비 -" + c.buyVal + "% 이하 매수";', 'else if (c.buyMode === "dd") buy = "buy at -" + c.buyVal + "% or deeper from the ATH";'),
    ('else buy = "200주선 " + c.buyVal + "배 이하 매수";', 'else buy = "buy at or below " + c.buyVal + "× the 200-week MA";'),
    ('if (c.sellMode === "none") sell = "매도 없음";', 'if (c.sellMode === "none") sell = "no selling";'),
    ('else if (c.sellMode === "target") sell = "수익 +" + c.sellVal + "%에서 20%씩 익절";', 'else if (c.sellMode === "target") sell = "sell 20% each month after +" + c.sellVal + "% total return";'),
    ('else if (c.sellMode === "ma") sell = "200주선 " + c.sellVal + "배 이상 25%씩 익절";', 'else if (c.sellMode === "ma") sell = "sell 25% each month at " + c.sellVal + "× the 200-week MA or above";'),
    ('else sell = "보유 최고가 -" + c.sellVal + "%에서 전량 손절";', 'else sell = "sell everything at -" + c.sellVal + "% from the position high";'),
    # table
    ('b.textContent = "최고 수익률";', 'b.textContent = "Best return";'),
    ('"기간 누적 수익률"', '"Total return over the period"'),
    ('"연평균 복리 수익률"', '"Compound annual growth rate"'),
    ('"납입 시점 영향을 뺀 단위가치 기준 최대 낙폭"', '"Max drawdown of unit value (removes contribution timing)"'),
    ('r.cashWeight.toFixed(0) + "%", "최종 현금 비중"', 'r.cashWeight.toFixed(0) + "%", "Final cash weight"'),
    ('r.buys + " / " + r.sells, "매수 횟수 / 매도 횟수"', 'r.buys + " / " + r.sells, "Buys / sells"'),
    ('''      els.tableNote.textContent = "기간 " + fmtYm(ctx.start) + "~" + fmtYm(ctx.end) +
        " · " + ctx.months.length + "개월 · 비트코인 " + fmtMoney(p0, cur) + " → " + fmtMoney(p1, cur) +
        " · 전략 MDD는 납입 시점 영향을 뺀 단위가치 기준 최대 낙폭입니다(평가금액 낙폭과 다름). 수수료·세금은 0으로 가정했습니다.";''',
     '''      els.tableNote.textContent = "Period " + fmtYm(ctx.start) + " – " + fmtYm(ctx.end) +
        " · " + ctx.months.length + " months · Bitcoin " + fmtMoney(p0, cur) + " → " + fmtMoney(p1, cur) +
        " · Strategy MDD is measured on unit value, so contribution timing is removed (unlike account-value drawdown). Fees and taxes assumed at 0.";'''),
    ('''      els.rangeSummary.textContent = fmtYm(ctx.start) + " ~ " + fmtYm(ctx.end) + " · " +
        ctx.months.length + "개월 · 총 투자원금 " + fmtMoneyFull(results[0] ? results[0].invested : 0, cur);''',
     '''      els.rangeSummary.textContent = fmtYm(ctx.start) + " – " + fmtYm(ctx.end) + " · " +
        ctx.months.length + " months · total invested " + fmtMoneyFull(results[0] ? results[0].invested : 0, cur);'''),
    ('empty.textContent = "차트에 표시할 전략을 하나 이상 켜 주세요.";', 'empty.textContent = "Turn on at least one strategy to draw the chart.";'),
    ('"aria-label": "전략별 누적 수익률 추이 선 그래프"', '"aria-label": "Line chart of cumulative return by strategy"'),
    # kpis
    ('{ k: "기준일 종가", v: fmtMoneyFull(price, cur) },', '{ k: "Close on the date", v: fmtMoneyFull(price, cur) },'),
    ('{ k: "전고점 대비", v: fmtPct(w.d, 1), cls: w.d < 0 ? "bt-down" : "bt-up" },', '{ k: "From ATH", v: fmtPct(w.d, 1), cls: w.d < 0 ? "bt-down" : "bt-up" },'),
    ('{ k: "200주선", v: maPrice ? fmtMoneyFull(maPrice, cur) : "—" },', '{ k: "200-week MA", v: maPrice ? fmtMoneyFull(maPrice, cur) : "—" },'),
    ('{ k: "200주선 배수", v: w.m200 ? (w.c / w.m200).toFixed(2) + "배" : "—" },', '{ k: "vs 200-week MA", v: w.m200 ? (w.c / w.m200).toFixed(2) + "×" : "—" },'),
    ('{ k: "사이클 저점 대비", v: w.l ? (w.c / w.l).toFixed(2) + "배" : "—" }', '{ k: "vs cycle low", v: w.l ? (w.c / w.l).toFixed(2) + "×" : "—" }'),
    ('note.textContent = WEEKS[WEEKS.length - 1].w.replace(/-/g, ".") + " 주봉 종가 기준 · 전고점은 이 기간의 최고 주봉 종가, 사이클 저점은 전고점 이후 최저 주봉 종가";',
     'note.textContent = "Weekly close of " + WEEKS[WEEKS.length - 1].w + " · ATH = highest weekly close in the data, cycle low = lowest weekly close after that high";'),
    ('els.status.textContent = "실데이터 " + META.firstDate.slice(0, 4) + "~" + META.lastDate.replace(/-/g, ".") + " · " + META.rows + "주";',
     'els.status.textContent = "Real data " + META.firstDate.slice(0, 4) + "–" + META.lastDate.replace(/-/g, ".") + " · " + META.rows + " weeks";'),
    # custom controls
    ('els.customName.textContent = state.custom.name || "내 전략";', 'els.customName.textContent = state.custom.name || "My strategy";'),
    ('if (c.buyMode === "always") return "받은 돈을 매월 그대로 매수합니다.";', 'if (c.buyMode === "always") return "Buys the whole monthly contribution every month.";'),
    ('if (c.buyMode === "dd") return "전고점 대비 -" + c.buyVal + "% 이하일 때만 현금 전액을 매수합니다.";', 'if (c.buyMode === "dd") return "Buys all cash only at -" + c.buyVal + "% or deeper from the all-time high.";'),
    ('return "200주선의 " + c.buyVal + "배 이하일 때만 현금 전액을 매수합니다.";', 'return "Buys all cash only at or below " + c.buyVal + "× the 200-week MA.";'),
    ('if (c.sellMode === "none") return "한 번 산 뒤 팔지 않고 보유합니다.";', 'if (c.sellMode === "none") return "Buys and holds without selling.";'),
    ('if (c.sellMode === "target") return "누적 수익률이 +" + c.sellVal + "%를 넘으면 매월 보유의 20%씩 익절합니다.";', 'if (c.sellMode === "target") return "Sells 20% of the position each month once total return passes +" + c.sellVal + "%.";'),
    ('if (c.sellMode === "ma") return "200주선의 " + c.sellVal + "배 이상이면 매월 보유의 25%씩 익절합니다.";', 'if (c.sellMode === "ma") return "Sells 25% of the position each month at " + c.sellVal + "× the 200-week MA or above.";'),
    ('return "보유 중 최고가에서 -" + c.sellVal + "% 내려오면 전량 매도하고, 매수 조건이 다시 맞을 때 재진입합니다.";', 'return "Sells everything at -" + c.sellVal + "% from the position high, then re-enters when the buy rule is met again.";'),
    ('getCustomName: function () { return state.custom.name || "내 전략"; },', 'getCustomName: function () { return state.custom.name || "My strategy"; },'),
    ('els.customNote.textContent = "‘" + (state.custom.name || "내 전략") + "’의 백테스트 규칙을 적용했습니다. 매수·매도 기준을 바꾸면 결과가 바로 다시 계산됩니다.";',
     'els.customNote.textContent = "Applied the backtest rules for \\u2018" + (state.custom.name || "My strategy") + "\\u2019. Change the buy or sell rule and the result recalculates immediately.";'),
    ('els.status.textContent = "이 브라우저에서는 시뮬레이터를 쓸 수 없습니다";', 'els.status.textContent = "This browser cannot run the simulator";'),
    ('"내 전략"', '"My strategy"'),
    ('return withMonth === false ? y + "년" : y + "." + m;', 'return withMonth === false ? String(y) : y + "." + m;'),
    ('r.name + " 차트에 표시"', 'r.name + ": show on chart"'),
    ('empty.textContent = "차트에 표시할 전략을 하나 이상 켜 주세요.";', 'empty.textContent = "Turn on at least one strategy to draw the chart.";'),
    ('throw new Error("데이터 형식 오류");', 'throw new Error("invalid data format");'),
    ('throw new Error("사용 가능한 주봉이 없습니다");', 'throw new Error("no usable weekly data");'),
    ('els.status.textContent = "가격 데이터를 불러오지 못했습니다";', 'els.status.textContent = "Could not load the price data";'),
    ('''          td.textContent = "과거 가격 데이터를 불러오지 못했습니다(" + (err && err.message ? err.message : "알 수 없는 오류") +
            "). 새로고침하거나 잠시 뒤 다시 시도해 주세요.";''',
     '''          td.textContent = "Could not load the historical price data (" + (err && err.message ? err.message : "unknown error") +
            "). Refresh the page or try again in a moment.";'''),
]


def build_backtest():
    with open(os.path.join(SRC, "backtest.js"), encoding="utf-8") as fh:
        write("backtest.js", apply(fh.read(), BACKTEST, "backtest"))


# ---------------------------------------------------------------- strategies.js
STRATEGIES = [
    ('"btc.st.mine.v1"', '"btc.st.mine.v1.en"'),
    ('"btc.st.cmp.v1"', '"btc.st.cmp.v1.en"'),
    ('hodl: "장기 보유·성장",', 'hodl: "Long-term growth",'),
    ('macro: "매크로 유동성",', 'macro: "Macro liquidity",'),
    ('onchain: "온체인·사이클",', 'onchain: "On-chain cycle",'),
    ('chart: "차트·리스크",', 'chart: "Chart & risk",'),
    ('var SHORT = { hodl: "장기 보유", macro: "매크로 유동성", onchain: "온체인·사이클", chart: "차트·리스크" };',
     'var SHORT = { hodl: "Long-term", macro: "Macro", onchain: "On-chain", chart: "Chart" };'),
    ('var BT_BUY = { always: "항상 적립", dd: "전고점 대비 -{v}% 이하 매수", ma: "200주선 {v}배 이하 매수" };',
     'var BT_BUY = { always: "always accumulate", dd: "buy at -{v}% from ATH", ma: "buy at {v}× 200W MA" };'),
    ('var BT_SELL = { none: "매도 없음", target: "수익 +{v}%에서 20%씩 익절", ma: "200주선 {v}배 이상 25%씩 익절", trail: "보유 최고가 -{v}% 손절" };',
     'var BT_SELL = { none: "no selling", target: "sell 20% at +{v}%", ma: "sell 25% at {v}× MA", trail: "stop at -{v}% from high" };'),
    ('msg("시뮬레이터를 아직 불러오지 못했습니다. 잠시 뒤 다시 시도해 주세요.", true);',
     'msg("The simulator is not ready yet. Please try again in a moment.", true);'),
    ('msg("백테스트 시뮬레이터에서 ‘" + (name || "내 전략") + "’ 규칙을 적용했습니다.");',
     'msg("Applied the \\u2018" + (name || "My strategy") + "\\u2019 rules in the backtester.");'),
    ('s.origin === "shared" ? "공유 링크로 받은 전략" : "내가 추가한 전략"', 's.origin === "shared" ? "Shared with you" : "Added by you"'),
    ('el("span", "badge badge-btc", "공유받음")', 'el("span", "badge badge-btc", "Shared")'),
    ('makeBlock("buy", "핵심 매수 기준", s.buy)', 'makeBlock("buy", "Buy rule", s.buy)'),
    ('makeBlock("sell", "매도·리스크 관리", s.sell)', 'makeBlock("sell", "Sell & risk rule", s.sell)'),
    ('makeBlock("ind", "참고 지표", s.ind)', 'makeBlock("ind", "Indicators", s.ind)'),
    ('s.name + " 전략을 비교에 담기"', 's.name + ": add to comparison"'),
    ('el("span", null, "비교에 담기")', 'el("span", null, "Compare")'),
    ('el("button", "btn btn-sm", "시뮬레이터에서 보기")', 'el("button", "btn btn-sm", "Open in simulator")'),
    ('el("button", "btn btn-sm", "내 보드에 저장")', 'el("button", "btn btn-sm", "Save to my board")'),
    ('msg("공유받은 전략을 내 보드에 저장했습니다.");', 'msg("Saved the shared strategy to your board.");'),
    ('el("button", "st-mine-del", "삭제")', 'el("button", "st-mine-del", "Delete")'),
    ('msg("전략을 삭제했습니다.");', 'msg("Strategy deleted.");'),
    ('el("button", null, "삭제")', 'el("button", null, "Delete")'),
    ('boardCount.textContent = cards.length + "개 전략";', 'boardCount.textContent = cards.length + " strategies";'),
    ('var label = f === "all" ? "전체" : (TYPES[f] || "전체");', 'var label = f === "all" ? "All" : (TYPES[f] || "All");'),
    ('filterNote.appendChild(document.createTextNode("개 전략 표시 중"));', 'filterNote.appendChild(document.createTextNode("\\u00A0strategies shown"));'),
    ('msg("비교는 최대 " + MAX_CMP + "개까지 담을 수 있습니다.", true);', 'msg("You can compare up to " + MAX_CMP + " strategies.", true);'),
    ('{ k: "매수 기준", field: "buy" },', '{ k: "Buy rule", field: "buy" },'),
    ('{ k: "매도·리스크", field: "sell" },', '{ k: "Sell & risk", field: "sell" },'),
    ('{ k: "참고 지표", field: "ind" },', '{ k: "Indicators", field: "ind" },'),
    ('{ k: "강점", field: "pro" },', '{ k: "Strengths", field: "pro" },'),
    ('{ k: "약점", field: "con" },', '{ k: "Weaknesses", field: "con" },'),
    ('c.dataset.name || "이름 없음"', 'c.dataset.name || "Untitled"'),
    ('cmpHint.textContent = "전략별로 위아래에 펼쳐집니다.";', 'cmpHint.textContent = "Strategies are stacked vertically.";'),
    ('cmpHint.textContent = "좌우로 넘기면 " + compareIds.length + "개 전략을 함께 볼 수 있습니다 →";', 'cmpHint.textContent = "Swipe sideways to see all " + compareIds.length + " strategies →";'),
    ('buy: String(obj.b || "").slice(0, 500) || "작성자가 매수 조건을 비워 두었습니다.",', 'buy: String(obj.b || "").slice(0, 500) || "The author left the buy rule blank.",'),
    ('sell: String(obj.s || "").slice(0, 500) || "작성자가 매도 조건을 비워 두었습니다.",', 'sell: String(obj.s || "").slice(0, 500) || "The author left the sell rule blank.",'),
    ('msg("전략 이름을 입력해 주세요.", true);', 'msg("Please enter a strategy name.", true);'),
    ('msg("매수 조건을 입력해 주세요.", true);', 'msg("Please enter a buy rule.", true);'),
    ('msg("매도·손절 조건을 입력해 주세요.", true);', 'msg("Please enter a sell or stop rule.", true);'),
    ('msg("공유 링크를 읽지 못했습니다. 링크가 잘리지 않았는지 확인해 주세요.", true);', 'msg("Could not read the shared link. Check that it was not cut off.", true);'),
    ('msg("공유받은 전략을 보드 맨 위에 표시했습니다. 아래 백테스트 시뮬레이터에도 같은 규칙을 적용했습니다.");', 'msg("Shared strategy shown at the top of the board. The same rules were applied in the backtester below.");'),
    ('msg("공유받은 전략을 보드 맨 위에 표시했습니다.");', 'msg("Shared strategy shown at the top of the board.");'),
    ('msg("전략은 최대 " + MAX_MINE + "개까지 저장할 수 있습니다. 하나를 지우고 다시 추가해 주세요.", true);', 'msg("You can save up to " + MAX_MINE + " strategies. Delete one and try again.", true);'),
    ('msg("보드에 추가했습니다. 이어서 \'공유 링크 복사\'를 누르면 방금 만든 전략 링크가 만들어집니다.");', 'msg("Added to the board. Press \'Copy share link\' to create a link for this strategy.");'),
    ('msg("공유 링크를 복사했습니다. 아래 주소를 그대로 보내세요.");', 'msg("Share link copied. Send the address below.");'),
    ('msg("링크를 만들었습니다. 아래 주소를 직접 복사해 주세요.", true);', 'msg("Link created. Please copy the address below manually.", true);'),
    ('msg("복사했습니다.");', 'msg("Copied.");'),
    ('msg("복사가 막혔습니다. 주소를 길게 눌러 직접 복사해 주세요.", true);', 'msg("Copy was blocked. Press and hold the address to copy it.", true);'),
    ('"장기 보유"', '"Long-term"'),
    ('"매크로 유동성"', '"Macro liquidity"'),
    ('"온체인·사이클"', '"On-chain cycle"'),
    ('"차트·리스크"', '"Chart & risk"'),
    ('"백테스트 규칙 · "', '"Backtest rules · "'),
    ('"약점"', '"Weaknesses"'),
    ('''  var ACC = {
    open: "자세히 보기 ▾",
    close: "접기 ▴",
    expandAll: "모두 펼치기",
    collapseAll: "모두 접기",
    ariaOpen: "상세 내용 펼치기",
    ariaClose: "상세 내용 접기"
  };''', '''  var ACC = {
    open: "View details ▾",
    close: "Collapse ▴",
    expandAll: "Expand all",
    collapseAll: "Collapse all",
    ariaOpen: "Show the full strategy",
    ariaClose: "Hide the full strategy"
  };'''),
]


def build_strategies():
    with open(os.path.join(SRC, "strategies.js"), encoding="utf-8") as fh:
        write("strategies.js", apply(fh.read(), STRATEGIES, "strategies"))





# ---------------------------------------------------------------- bottom-score.js
# All on-screen copy lives in one TX block, so the English build swaps that block.
BOTTOM_TX = '''  var TX = {
    ind: {
      mdd:    { name: "Drawdown from ATH (MDD)", desc: "How far price sits below the peak. Past bottoms: -75% to -87%", src: "CoinGecko", guide: "bitcoin-mdd-bear-market.html" },
      ma200w: { name: "200-week moving average multiple", desc: "Price ÷ 200W MA. Below 1× is a reading often seen near past lows", src: "Coinbase daily", guide: "200-week-moving-average.html" },
      mayer:  { name: "Mayer Multiple (200-day MA)", desc: "Price ÷ 200D MA. Above 2.4× overheated, below 0.8× undervalued", src: "Coinbase daily", guide: "200-week-moving-average.html" },
      fng:    { name: "Fear & Greed Index", desc: "Crowd sentiment. A higher score at extreme fear of 10 or below", src: "alternative.me", guide: "" },
      hash:   { name: "Mining hashrate (vs 1-year high)", desc: "A shrinking network is a miner-capitulation signal", src: "mempool.space", guide: "" },
      diff:   { name: "Difficulty adjustment (estimated)", desc: "Negative means miners are leaving", src: "mempool.space", guide: "" },
      volume: { name: "Capitulation volume (30d ÷ 1-year average)", desc: "A surge above average marks forced selling", src: "Coinbase daily", guide: "" },
      dom:    { name: "BTC dominance", desc: "Bitcoin's share of total market cap (reference weight)", src: "CoinGecko", guide: "" }
    },
    bands: [
      { max: 20, cls: "b1", name: "Overheated · near a top", desc: "Low score. Indicators still sit near peak readings." },
      { max: 40, cls: "b2", name: "Early correction", desc: "The decline has started, but few indicators match past lows yet." },
      { max: 60, cls: "b3", name: "Neutral · watching", desc: "Only some indicators are in the range seen at past lows. Worth watching a little longer." },
      { max: 80, cls: "b4", name: "Approaching a bottom", desc: "Several indicators are close to the readings seen at past lows." },
      { max: 101, cls: "b5", name: "Similar to past bottom conditions", desc: "Deep drawdown, extreme fear and a break below the moving averages overlap — though no signal set confirms a bottom." }
    ],
    fng: { "Extreme Fear": "Extreme fear", "Fear": "Fear", "Neutral": "Neutral", "Greed": "Greed", "Extreme Greed": "Extreme greed" },
    ui: {
      loading: "Syncing indicators…",
      live: "Live · {d}",
      partial: "Partly live · {d} (live {n}/{t} sources) · the rest is reference data (last successful value)",
      offline: "Reference data (last successful value) · {d}",
      countdown: "{s}",
      updatedLabel: "—",
      stale: "reference",
      pts: "{p} / {w} pts",
      badge: "Auto-synced",
      mult: "×",
      hash: "{a} EH/s · {p}% of the 1-year high",
      diff: "{v}% (est.)",
      fngSep: " · ",
      justNow: "just now",
      minAgo: "{n} min ago",
      hourAgo: "{n} h ago",
      dayAgo: "{n} d ago",
      scoreTitle: "Bottom similarity score",
      guide: "Guide",
      srcName: { price: "price", candles: "moving averages · volume", fng: "Fear & Greed", net: "hashrate", dom: "dominance" },
      freshAll: "Live · {d} updated",
      freshPart: "Partly live · {d} (live {n}/{t} sources) · the rest is reference data (last successful value)",
      freshOff: "Reference data (last successful value) · {d}"
    }
  };
'''

BOTTOM = [
    ("/* ---------- 문구 ----------", "/* ---------- copy ----------"),
    ("/* ---------- 화면 ----------", "/* ---------- render ----------"),
    ("/* ---------- 데이터 신선도 ---------- */", "/* ---------- data freshness ---------- */"),
    ("/* 지표 항목에서 연결할 가이드 경로 (영문판은 build-en-js.py가 ../guides/로 바꾼다) */",
     "/* guide paths for each indicator row (the English guides live under /en/guides/) */"),
    ('var GUIDE_BASE = "guides/";', 'var GUIDE_BASE = "/en/guides/";'),
    ("/* ---------- 실패 시 기준값 (2026-12-09 18:13 KST 실측) ---------- */",
     "/* ---------- fallback values (measured 2026-12-09 18:13 KST) ---------- */"),
    ("/* ---------- 지표 모델 (가중치 합계 100) ---------- */",
     "/* ---------- indicator model (weights sum to 100) ---------- */"),
    ("/* ---------- 색 (0=빨강 #ef4444 → 50=노랑 → 100=녹색 #22c55e) ----------",
     "/* ---------- colors (0 = red #ef4444 → 50 = yellow → 100 = green #22c55e) ----------"),
    ("     점수가 높을수록 과거 바닥에 가깝다는 뜻이므로 100점 쪽이 녹색이다. */",
     "     A higher score means closer to a past bottom, so 100 is the green end. */"),
    ("/* ---------- 총점 ---------- */", "/* ---------- total score ---------- */"),
    ("/* ---------- 저장/복원 ---------- */", "/* ---------- save / restore ---------- */"),
    ("/* 저장 공간 부족·사생활 보호 모드: 무시 */", "/* storage full or private mode: ignore */"),
    ("/* ---------- 시각 표시 ---------- */", "/* ---------- time labels ---------- */"),
    ("/* 기준 데이터 반영 문구에 쓰는 날짜(일 단위) */", "/* date (day only) used in the reference-data line */"),
    ("/* ---------- 화면 ---------- */", "/* ---------- render ---------- */"),
    ("/* ---------- 네트워크 ---------- */", "/* ---------- network ---------- */"),
    ("/* 도미넌스: CoinGecko가 호출 제한에 걸리면 CoinPaprika로 한 번 더 시도한다. */",
     "/* dominance: if CoinGecko is rate limited, try CoinPaprika once more */"),
    ("/* 시세는 무료 API 호출 한도를 지키려고 2분에 한 번만 다시 받는다.\n       실패한 직후에는 3분간 기다렸다가 재시도한다. */",
     "/* refresh the price every two minutes to stay inside the free API budget.\n       After a failure, wait three minutes before trying again. */"),
    ("/* Coinbase 일봉 캐시 (200주선·200일선·거래량을 한 번에 계산) */",
     "/* Coinbase daily-candle cache (200W MA, 200D MA and volume in one pass) */"),
    ("/* peak.js가 같은 200주선을 다시 받지 않도록 캐시를 함께 남긴다 */",
     "/* leave the cache where peak.js can reuse the same 200-week MA */"),
    ("/* 한 구간이 실패해도 나머지로 계산한다 */", "/* one failed window still leaves the rest to compute with */"),
    ('throw new Error("일봉 부족 " + keys.length);', 'throw new Error("not enough daily candles " + keys.length);'),
    ('throw new Error("이동평균 부족");', 'throw new Error("not enough data for moving averages");'),
    ("/* ---------- 시세(btc-data.js) ---------- */", "/* ---------- price (btc-data.js) ---------- */"),
    ("/* ---------- 갱신 ---------- */", "/* ---------- refresh ---------- */"),
    ("/* 개별 로더가 자체 처리 */", "/* each loader handles its own failure */"),
    ("/* ---------- 카운트다운 ---------- */", "/* ---------- countdown ---------- */"),
    ("/* ---------- 시작 ---------- */", "/* ---------- start ---------- */"),
    ("/* dashboard.js가 먼저 시세를 부르므로, 시세 요청이 겹치지 않도록 조금 기다렸다 시작한다. */",
     "/* dashboard.js already requests the price, so wait briefly to avoid a duplicate call */"),
    ("/* QA·디버깅용 */", "/* for QA and debugging */"),
    ("/* peak.js와 200주선 캐시를 공유 */", "/* share the 200-week MA cache with peak.js */"),
    ("bottom-score.js — 저점 유사도 점수 0~100점 점수판 (실시간 온체인·시장 지표)",
     "bottom-score.js — 0–100 bottom-probability scoreboard (live on-chain and market data)"),
    ("1) 지표 8종을 0~100점으로 환산해 가중 합산 → 저점 유사도 점수(0=빨강 ~ 100=녹색)",
     "1) eight indicators mapped to 0–100 and weighted → bottom score (0 = red, 100 = green)"),
    ("2) 데이터 출처 (브라우저에서 직접 호출, CORS 허용 확인)",
     "2) data sources (called straight from the browser, CORS verified)"),
    ("3) 60초 자동 갱신 + '지금 새로고침' 버튼, 마지막 갱신 시각 표시",
     "3) refreshes every 60 seconds, plus a refresh button and the last update time"),
    ("4) 실패한 지표는 마지막 확인값(캐시)으로 대체하고 화면에 표시",
     "4) a failed indicator falls back to its last confirmed value and says so on screen"),
    ("4) 분할 익절 시뮬레이터", "4) staged profit-taking simulator"),
    ("외부 라이브러리 없이 동작합니다.", "No external libraries."),
    ("· CoinGecko  — 시세·사상 최고가·도미넌스", "· CoinGecko  — price, all-time high, dominance"),
    ("· alternative.me — 공포·탐욕지수", "· alternative.me — Fear & Greed Index"),
    ("· mempool.space — 해시레이트(1년)·채굴 난이도 조정", "· mempool.space — hashrate (1 year) and difficulty adjustment"),
    ("· Coinbase   — 일봉 1,500일 (200주선·200일선·거래량)", "· Coinbase   — 1,500 daily candles (200W MA, 200D MA, volume)"),
    ("영문 페이지(en/)는 tools/build-en-js.py가 이 TX 블록을 영어판으로 바꾼다. */",
     "The English build (en/) swaps this TX block for the English copy. */"),
    ("} catch (e) { /* 무시 */ }", "} catch (e) { /* ignore */ }"),
]


def build_bottom():
    with open(os.path.join(SRC, "bottom-score.js"), encoding="utf-8") as fh:
        src = fh.read()
    m = re.search(r"  var TX = \{.*?\n  \};\n", src, re.S)
    if not m:
        print("  ! [bottom-score] TX block not found")
        return
    out = src[:m.start()] + BOTTOM_TX + src[m.end():]
    write("bottom-score.js", apply(out, BOTTOM, "bottom-score"))


# ---------------------------------------------------------------- halving.js
HALVING = [
    # header + constants
    ("halving.js — 반감기 · 4년 사이클 투자 (halving.html)",
     "halving.js — halving and 4-year cycle (halving.html)"),
    ("   · 실시간 반감기 카운트다운 (mempool.space 블록 높이)",
     "   · live halving countdown (mempool.space block height)"),
    ("   · 4년 사이클 시계 · 역대 반감기 정규화 차트 · 사이클 전략 시뮬레이터",
     "   · 4-year cycle clock · normalized halving chart · cycle strategy simulator"),
    ("   · 데이터: assets/data/btc-history.json (Bitstamp BTC/USD 주봉 종가 · ECB USD/KRW)",
     "   · data: assets/data/btc-history.json (Bitstamp BTC/USD weekly closes · ECB USD/KRW)"),
    ("   · 모든 계산은 브라우저에서만 수행합니다. 서버로 아무것도 보내지 않습니다.",
     "   · everything is computed in the browser. Nothing is sent to a server."),
    ('var DATA_URL = "assets/data/btc-history.json";', 'var DATA_URL = "../assets/data/btc-history.json";'),
    ('var STORE = "btc.hv.settings.v1";', 'var STORE = "btc.hv.settings.v1.en";'),
    ("/* ---------------------------------------------------------------- 상수 */",
     "/* ---------------------------------------------------------------- constants */"),
    ("/* 4차 반감기 블록 */", "/* 4th halving block */"),
    ("/* 5차 반감기 블록 */", "/* 5th halving block */"),
    ("/* 5차 반감기 블록 보상 (BTC) */", "/* 5th halving block reward (BTC) */"),
    ("/* 10분 */", "/* ten minutes */"),
    ("""  /* 반감기 이력: 가격은 반감기 직전 주봉 종가(Bitstamp), 1차는 공식 역사 수치.
     고점·저점·MDD는 index.html·peak.html과 같은 장중 기준 값입니다. */""",
     """  /* Halving history: price is the weekly close just before the halving (Bitstamp); the first is the official
     historical figure. Peak, low and MDD use the same intraday values as index.html and peak.html. */"""),
    ('priceNote: "역사 수치"', 'priceNote: "historical"'),
    ('priceNote: "2016-07-03 주봉"', 'priceNote: "2016-07-03 weekly"'),
    ('priceNote: "2020-05-10 주봉"', 'priceNote: "2020-05-10 weekly"'),
    ('priceNote: "2024-04-14 주봉"', 'priceNote: "2024-04-14 weekly"'),
    ("/* 4년 사이클 4단계 (개월) */", "/* four phases of the 4-year cycle (months) */"),
    ('name: "① 축적 · 상승"', 'name: "Accrual & advance"'),
    ('desc: "반감기 직후. 공급 감소가 가격에 반영되기 시작하고, 신고가를 향해 완만하게 오르는 구간입니다."',
     'desc: "Right after the halving. The supply cut starts to show up in price and the market climbs slowly toward new highs."'),
    ('name: "② 고점 과열 · 분할 익절"', 'name: "Overheating · staged selling"'),
    ('desc: "역대 고점이 나온 구간(12.2~18.0개월). 과열 지표가 켜지고, 분할 매도 계획을 실행하는 시기입니다."',
     'desc: "Every past peak landed here (12.2–18.0 months). Heat indicators turn on and staged selling plans get executed."'),
    ('name: "③ 약세장 · 저점 형성"', 'name: "Bear market · bottom forming"'),
    ('desc: "고점에서 1년 남짓 하락해 저점을 만드는 구간. 역대 저점은 고점 후 363~406일에 나왔습니다."',
     'desc: "About a year of decline after the peak while the low forms. Past lows came 363–406 days after the high."'),
    ('name: "④ 회복 · 다음 반감기"', 'name: "Recovery · next halving"'),
    ('desc: "저점에서 반등해 다음 반감기를 준비하는 구간. 다음 반감기 6개월 전부터 새 사이클이 시작됩니다."',
     'desc: "Price recovers and the next halving comes into view. The new cycle starts about six months before it."'),
    ("/* ---------------------------------------------------------------- 상태 */",
     "/* ---------------------------------------------------------------- state */"),
    ("""  var opts = {
    preset: "switch",
    currency: "krw",
    initial: 10000000,
    monthly: 500000,""",
     """  var opts = {
    preset: "switch",
    currency: "usd",
    initial: 10000,
    monthly: 500,"""),
    ("/* ---------------------------------------------------------------- 도우미 */",
     "/* ---------------------------------------------------------------- helpers */"),
    # KRW formatting for English readers (compact ₩)
    ('''  function fmtKrwShort(v) {
    if (!isNum(v)) return "—";
    var abs = Math.abs(v);
    var sign = v < 0 ? "-" : "";
    if (abs >= 100000000) {
      var eok = Math.floor(abs / 100000000);
      var man = Math.round((abs % 100000000) / 10000);
      return sign + "₩" + eok.toLocaleString("ko-KR") + "억" + (man ? " " + man.toLocaleString("ko-KR") + "만" : "") + "원";
    }
    var m = Math.round(abs / 10000);
    return sign + "₩" + m.toLocaleString("ko-KR") + "만원";
  }''',
     '''  function fmtKrwShort(v) {
    if (!isNum(v)) return "—";
    var abs = Math.abs(v);
    var sign = v < 0 ? "-" : "";
    if (abs >= 1e12) return sign + "₩" + (abs / 1e12).toFixed(1) + "T";
    if (abs >= 1e9) return sign + "₩" + (abs / 1e9).toFixed(1) + "B";
    if (abs >= 1e6) return sign + "₩" + (abs / 1e6).toFixed(1) + "M";
    if (abs >= 1e3) return sign + "₩" + Math.round(abs / 1e3).toLocaleString("en-US") + "K";
    return sign + "₩" + Math.round(abs).toLocaleString("en-US");
  }'''),
    ('return "₩" + Math.round(v).toLocaleString("ko-KR");', 'return "₩" + Math.round(v).toLocaleString("en-US");'),
    ('n.toLocaleString("ko-KR", { minimumFractionDigits: d, maximumFractionDigits: d })',
     'n.toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d })'),
    ("/* 반감기 날짜 → 대상 날짜의 경과 개월(달력 기준) */",
     "/* calendar months between the halving date and a target date */"),
    ("/* ---------------------------------------------------------------- 실시간 카운트다운 */",
     "/* ---------------------------------------------------------------- live countdown */"),
    ("/* 날짜는 한국 시간(KST) 기준으로 센다 */", "/* count days in KST */"),
    ('setText("hvDays", fmtInt(estDays) + "일");', 'setText("hvDays", fmtInt(estDays) + " days");'),
    ('setText("hvSinceDays", fmtInt(daysSince) + "일");', 'setText("hvSinceDays", fmtInt(daysSince) + " days");'),
    ('setText("hvSinceMonths", monthsSince.toFixed(1) + "개월차");', 'setText("hvSinceMonths", monthsSince.toFixed(1) + " months");'),
    ('setText("hvAvgBlock", (live ? avgMin.toFixed(2) : "10.00") + "분");', 'setText("hvAvgBlock", (live ? avgMin.toFixed(2) : "10.00") + " min");'),
    ('setText("hvNowMonth", monthsSince.toFixed(1) + "개월");', 'setText("hvNowMonth", monthsSince.toFixed(1) + " months");'),
    ('setText("hvPhaseRange", "+" + ph.from + "~" + ph.to + "개월 구간");', 'setText("hvPhaseRange", "months " + ph.from + "–" + ph.to);'),
    ("/* 사이클 시계 */", "/* cycle clock */"),
    ('setText("cycNow", monthsSince.toFixed(1) + "개월차");', 'setText("cycNow", monthsSince.toFixed(1) + " months after the halving");'),
    ('textContent = monthsSince.toFixed(1) + "개월차";', 'textContent = monthsSince.toFixed(1) + " months";'),
    ("/* ---------------------------------------------------------------- 정규화 사이클 차트 */",
     "/* ---------------------------------------------------------------- normalized cycle chart */"),
    ("/* 표의 기준가와 동일하게 맞춘다 */", "/* match the price shown in the table */"),
    ('label: h.n + "차 (" + fmtDateKo(h.date) + ")",',
     'label: (["", "", "2nd", "3rd", "4th"][h.n] || h.n + "th") + " (" + fmtDateKo(h.date) + ")",'),
    ('short: h.n + "차",', 'short: (["", "", "2nd", "3rd", "4th"][h.n] || h.n + "th"),'),
    ('host.innerHTML = \'<p class="small muted">가격 데이터를 불러오지 못했습니다.</p>\';',
     'host.innerHTML = \'<p class="small muted">Could not load the price data.</p>\';'),
    ('aria-label="역대 반감기 이후 가격 흐름을 반감기 당일 1.0배로 맞춘 비교 차트"',
     'aria-label="Price paths after the last three halvings, each normalized to 1.0× at the halving"'),
    ("/* y 눈금 */", "/* y ticks */"),
    ("/* x 눈금 */", "/* x ticks */"),
    ('if (t === 36) lab = "+36개월";', 'if (t === 36) lab = "+36 mo";'),
    ("/* 반감기 기준선 */", "/* halving baseline */"),
    ('fill="#f7931a">반감기</text>', 'fill="#f7931a">Halving</text>'),
    ("/* 선 */", "/* lines */"),
    ("/* 마지막 값 라벨 */", "/* last-value label */"),
    ("' → 주봉 최고 '", "' → weekly max '"),
    ('''      note.textContent = (log ? "세로축은 로그 눈금입니다. " : "세로축은 선형 눈금입니다. ") +
        "모든 선은 반감기 직전 주봉 종가를 1.0×로 맞췄고, ○ 표시는 그 사이클의 주봉 최고 배수입니다. 4차는 진행 중이라 현재(2026-12-08)까지만 그려집니다.";''',
     '''      note.textContent = (log ? "The vertical axis is logarithmic. " : "The vertical axis is linear. ") +
        "Every line starts at 1.0× on the weekly close before its halving; the circle marks that cycle's highest weekly multiple. The 4th cycle is still running, so it stops today (2026-12-08).";'''),
    ("/* 0부터 시작하는 눈금: 위쪽 끝을 깔끔한 값으로 맞춘다 */",
     "/* ticks starting at zero: round the top of the axis to a clean value */"),
    ("/* ---------------------------------------------------------------- 시뮬레이터 */",
     "/* ---------------------------------------------------------------- simulator */"),
    ('id: "switch", name: "사이클 스위칭", tag: "저점 매수 · 고점 매도",',
     'id: "switch", name: "Cycle switch", tag: "buy lows · sell highs",'),
    ('rule: "반감기 +24~36개월(저점 구간)과 다음 반감기 6개월 전(+42~47개월)에 적립금을 매수하고, 반감기 +15~18개월에 4개월로 나눠 전량 매도한 뒤 현금으로 대기합니다.",',
     'rule: "Buys with contributions during months 24–36 after the halving (the low window) and during the six months before the next halving (months 42–47), then sells everything in four tranches across months 15–18 and waits in cash.",'),
    ('id: "bear", name: "약세장 집중 매집", tag: "매도 없음",',
     'id: "bear", name: "Bear accumulation", tag: "never sells",'),
    ('rule: "반감기 +18~36개월 구간에만 매수하고 팔지 않습니다. 나머지 기간에 들어온 적립금은 현금으로 쌓입니다.",',
     'rule: "Buys only during months 18–36 after the halving and never sells. Contributions that arrive outside that window pile up as cash.",'),
    ('id: "dca", name: "단순 적립식 (DCA)", tag: "벤치마크",',
     'id: "dca", name: "Plain DCA", tag: "benchmark",'),
    ('rule: "매달 들어온 적립금을 그 달 마지막 주봉 종가에 전액 매수하고 팔지 않습니다.",',
     'rule: "Buys the whole monthly contribution at that month\'s last weekly close and never sells.",'),
    ('id: "custom", name: "직접 설정", tag: "슬라이더",',
     'id: "custom", name: "Custom", tag: "sliders",'),
    ('''      ? "반감기 +" + S + "개월에 전량 매도"
      : "다음 반감기 +" + S + "개월에 전량 매도";''',
     '''      ? "sell everything at month " + S + " after the halving"
      : "sell everything at month " + S + " of the next halving cycle";'''),
    ('var t = "반감기 +" + B + "개월부터 매수해 " + when + ". 매도 뒤에는 다시 +" + B + "개월을 기다립니다.";',
     'var t = "Start buying at month " + B + " after the halving and " + when + ". After selling, wait for month " + B + " again.";'),
    ('t += " 지금 사이클 기준으로는 " + fmtDateKo(buyFrom) + "부터 매수, " + fmtDateKo(sellAt) + "에 매도입니다.";',
     't += " In the current cycle that means buying from " + fmtDateKo(buyFrom) + " and selling on " + fmtDateKo(sellAt) + ".";'),
    ('name: strat.id === "custom" ? "직접 설정" : strat.name,', 'name: strat.id === "custom" ? "Custom" : strat.name,'),
    ('tag: strat.id === "custom" ? (opts.B + "→" + opts.S + "개월") : strat.tag,',
     'tag: strat.id === "custom" ? (opts.B + "→" + opts.S + " mo") : strat.tag,'),
    ('setText("hvSimTrades", r.buys + "회 매수 · " + r.sells + "회 매도");',
     'setText("hvSimTrades", r.buys + " buys · " + r.sells + " sells");'),
    ('setText("hvSimYears", SIM.years.toFixed(1) + "년 (" + fmtDateKo(SIM.firstDate) + "~" + fmtDateKo(SIM.lastDate) + ")");',
     'setText("hvSimYears", SIM.years.toFixed(1) + " years (" + fmtDateKo(SIM.firstDate) + " – " + fmtDateKo(SIM.lastDate) + ")");'),
    ("/* 표 */", "/* table */"),
    ('(x.id === "custom" ? "매수 +" + opts.B + "개월 · 매도 +" + opts.S + "개월" : x.tag)',
     '(x.id === "custom" ? "buy +" + opts.B + " mo · sell +" + opts.S + " mo" : x.tag)'),
    ('aria-label="전략별 투입 원금 대비 평가금액 배수 비교 차트"',
     'aria-label="Portfolio value multiple of each strategy compared with the money invested"'),
    ("/* 연도 눈금 */", "/* year ticks */"),
    ("/* 1.0× 기준선 */", "/* 1.0× baseline */"),
    ('text-anchor="end">투입 원금 대비 배수</text>', 'text-anchor="end">Value ÷ money invested</text>'),
    ('''    note.textContent = "세로축은 그 시점까지 투입한 원금 대비 평가금액 배수입니다. " +
        "네 전략 모두 같은 초기 원금과 월 적립액을 받으며, 다른 점은 그 돈을 언제 사고팔았는지뿐입니다.";''',
     '''    note.textContent = "The vertical axis is portfolio value divided by the money invested up to that point. " +
        "All four strategies receive the same initial capital and monthly contribution; only the timing of buys and sells differs.";'''),
    ("/* ---------------------------------------------------------------- 설정 */",
     "/* ---------------------------------------------------------------- settings */"),
    ("/* 저장 불가 시 무시 */", "/* ignore when storage is unavailable */"),
    ('} catch (e) { /* 무시 */ }', '} catch (e) { /* ignore */ }'),
    ('unitLabels[u].textContent = opts.currency === "usd" ? "달러" : "원";',
     'unitLabels[u].textContent = opts.currency === "usd" ? "USD" : "KRW";'),
    ('unitLabels[u].textContent = cur === "usd" ? "달러" : "원";',
     'unitLabels[u].textContent = cur === "usd" ? "USD" : "KRW";'),
    ("/* ---------------------------------------------------------------- 시작 */",
     "/* ---------------------------------------------------------------- boot */"),
    ('setText("hvSimRule", "이 브라우저에서는 시뮬레이터를 쓸 수 없습니다.");',
     'setText("hvSimRule", "This browser cannot run the simulator.");'),
    ('throw new Error("데이터 형식 오류")', 'throw new Error("unexpected data format")'),
    ('throw new Error("사용 가능한 주봉이 없습니다")', 'throw new Error("no usable weekly candles")'),
    ("  /* 달력 기준 5차 반감기 예상일(4차 + 1,458일). 모든 페이지의 D-day·예상일 표기가 이 값을 쓴다.",
     "  /* Calendar-based date of the 5th halving (4th + 1,458 days). Every page uses this for D-day and the estimate."),
    ("     블록 높이로 보정한 추정일은 별도 줄(hvBlockEst)에 표기한다. */",
     "     The block-height adjusted estimate is shown on a separate line (hvBlockEst). */"),
    ("    /* 주 표기(D-day·예상일)는 달력 기준 2028-05-16 하나로 통일한다. */",
     "    /* The headline D-day and date use the calendar date 2028-05-16. */"),
    ("    /* 블록 높이·최근 평균 블록 시간으로 보정한 추정일은 별도 줄에 함께 적는다. */",
     "    /* The block-height and average-block-time estimate is shown on its own line. */"),
    ('" (블록 보정)"', '" (block-adjusted)"'),
    ("/* 구형 브라우저 */", "/* old browsers */"),
    ('setText("hvSimRule", "과거 가격 데이터를 불러오지 못했습니다. 새로고침하거나 잠시 뒤 다시 시도해 주세요.");',
     'setText("hvSimRule", "Could not load the historical price data. Reload or try again in a moment.");'),
    ("host.innerHTML = '<p class=\"small muted\">과거 가격 데이터를 불러오지 못했습니다.</p>';",
     "host.innerHTML = '<p class=\"small muted\">Could not load the historical price data.</p>';"),
    ("/* QA·디버깅용 */", "/* for QA and debugging */"),
]


def build_halving():
    with open(os.path.join(SRC, "halving.js"), encoding="utf-8") as fh:
        write("halving.js", apply(fh.read(), HALVING, "halving"))



# ---------------------------------------------------------------- altcoins.js
ALT_STR_EN = '''  var STR = {
    lang: "en",
    snap: "../assets/data/altcoins-snapshot.json",
    loading: "Loading prices…",
    live: "Live",
    snapshot: "Saved snapshot",
    updated: "updated",
    basis: "Close 10 days ago",
    liveFail: "reference data synced",
    empty: "No coins match these filters",
    up: "up out of 30",
    median: "median",
    best: "Top gainer",
    domHigh: "higher is worse for altcoins",
    fdv: "FDV",
    circ: "circulating",
    rank: "Rank",
    price: "Price",
    cap: "Market cap",
    d10: "10d",
    d1: "24h",
    ath: "vs ATH",
    spark: "10-day trend",
    riskMeme: "meme · high vol",
    riskHigh: "high risk",
    riskLowLiq: "thin liquidity",
    trJo: "T",
    trEok: "B",
    trMan: "M",
    won: "KRW",
    noBasis: "no baseline",
    pending: "{n} awaiting 10-day price"
  };'''

ALT_KRW_EN = '''  function fmtKrwPrice(v) {
    if (!isNum(v)) return "—";
    var k = v * (S.fx || 0);
    if (!k) return "—";
    if (k < 1) return "₩" + k.toLocaleString("en-US", { maximumFractionDigits: 4 });
    if (k < 10) return "₩" + k.toLocaleString("en-US", { maximumFractionDigits: 2 });
    return "₩" + Math.round(k).toLocaleString("en-US");
  }
  function fmtKrwCap(v) {
    if (!isNum(v)) return "—";
    var k = v * (S.fx || 0);
    if (!k) return "—";
    if (k >= 1e12) return "₩" + (k / 1e12).toFixed(1) + "T";
    if (k >= 1e9) return "₩" + (k / 1e9).toFixed(1) + "B";
    return "₩" + Math.round(k / 1e6) + "M";
  }'''

ALT_EXTRA = [
    ("altcoins.js — 알트코인 시총 TOP 30 · 최근 10일 수익률 (altcoins.html)",
     "altcoins.js — altcoin top 30 by market cap and 10-day return (altcoins.html)"),
    ("· 스냅샷(assets/data/altcoins-snapshot.json)을 먼저 그려 두고,",
     "· renders the snapshot (assets/data/altcoins-snapshot.json) first, then"),
    ("  CoinGecko markets 1회 호출로 실시간 시총 순위·가격을 덮어쓴다(429 회피).",
     "  overwrites rank and price from a single CoinGecko markets call (avoids 429s)."),
    ("· 10일 수익률 = 실시간 가격 ÷ 스냅샷의 10일 전 일봉 종가 − 1",
     "· 10-day return = live price / snapshot close 10 days ago - 1"),
    ("· 모든 계산은 브라우저에서만 수행합니다. 서버로 아무것도 보내지 않습니다.",
     "· every calculation runs in the browser; nothing is sent to a server."),
    ("/* ---------------- 화면 문구 ---------------- */", "/* ---------------- UI strings ---------------- */"),
    ("/* ---------------- 제외 규칙 (스냅샷과 같은 기준) ---------------- */",
     "/* ---------------- exclusions (same rules as the snapshot) ---------------- */"),
    ("/* ---------------- 상태 ---------------- */", "/* ---------------- state ---------------- */"),
    ("/* ---------------- 숫자 포맷 ---------------- */", "/* ---------------- number formats ---------------- */"),
    ("/* 데이터 소스마다 다른 티커 표기를 스냅샷 기준으로 맞춘다. */",
     "/* map ticker spellings that differ between data sources onto the snapshot rows */"),
    ("/* 스냅샷에 없는 코인이 실시간 상위 30위로 들어오면 기준가 없이 표에 남긴다. */",
     "/* a coin that enters the live top 30 without a snapshot row stays in the table with no baseline */"),
    ("기타 · 분류 없음", "Other"),
    ("/* 원화 표기: 1조 이상은 조, 1억 이상은 억, 그 아래는 만 단위. */",
     "/* KRW notation: full won amounts with thousands separators. */"),
    ("/* ---------------- 스파크라인 ---------------- */", "/* ---------------- sparkline ---------------- */"),
    ("/* ---------------- 스냅샷 → 코인 레코드 ---------------- */",
     "/* ---------------- snapshot to coin records ---------------- */"),
    ("/* ---------------- 실시간 데이터 ---------------- */", "/* ---------------- live data ---------------- */"),
    ("/* ---------------- 렌더 ---------------- */", "/* ---------------- render ---------------- */"),
    ("/* ---------------- 이벤트 ---------------- */", "/* ---------------- events ---------------- */"),
    ("/* ---------------- 시작 ---------------- */", "/* ---------------- boot ---------------- */"),
    ("/* 실시간 시세는 한 번의 호출로. 실패해도 스냅샷 화면은 그대로 둔다. */",
     "/* live prices in a single call; if it fails, keep the snapshot on screen */"),
    ('(STR.lang === "en" ? "daily close" : "일봉")', '"daily close"'),
    ('"데이터를 불러오지 못했습니다. 잠시 뒤 새로고침해 주세요."',
     '"Could not load the dataset. Please refresh in a moment."'),
    ("/* QA·디버깅용 */", "/* QA and debugging */"),
]


def build_altcoins():
    with open(os.path.join(SRC, "altcoins.js"), encoding="utf-8") as fh:
        src = fh.read()
    src = re.sub(r"/\* @@ALT-STR@@ \*/.*?/\* @@ALT-STR-END@@ \*/", lambda _m: ALT_STR_EN, src, flags=re.S)
    src = re.sub(r"/\* @@ALT-KRW@@ \*/.*?/\* @@ALT-KRW-END@@ \*/", lambda _m: ALT_KRW_EN, src, flags=re.S)
    write("altcoins.js", apply(src, ALT_EXTRA, "altcoins"))


# ---------------------------------------------------------------- sns-share.js
# All on-screen copy, captions and hashtags sit in one TX block between markers,
# so the English build swaps the whole block.
SNS_TX = '''  /* @@SNS-TX@@ */
  var TX = {
    brand: "BT Cycle",
    brandSub: "BTCYCLE",
    site: "bitcyclelab.com",
    barTitle: "Share this result as an image",
    barHint: "Post it straight to Instagram, Threads or Facebook",
    sizeBadge: "1080×1080 · 1200×630",
    actShare: "Share image",
    actSquare: "Save 1:1 for Instagram",
    actWide: "Save wide",
    actThreads: "Post to Threads",
    actFacebook: "Share on Facebook",
    actCaption: "Copy caption",
    noteReady: "Wait for the numbers to load, then try again.",
    noteFail: "Could not build the image. Please try again in a moment.",
    noteShareOk: "Share sheet opened — pick Instagram, Threads or Facebook.",
    noteShareFallback: "Image saved and caption copied. Paste both into Instagram or Threads.",
    noteSquare: "Saved the 1:1 image (1080×1080).",
    noteWide: "Saved the wide image (1200×630).",
    noteThreads: "1:1 image saved. Attach it to the Threads post that just opened.",
    noteThreadsBlocked: "The new window was blocked. The caption is copied — paste it in the Threads app.",
    noteFacebook: "Facebook share window opened.",
    noteFbBlocked: "The new window was blocked. The link is copied — paste it into Facebook.",
    noteCopy: "Caption and hashtags copied.",
    noteCopyFail: "Copy was blocked. Select the numbers on screen and copy them manually.",
    asOf: "As of",
    tz: "local time",
    rowsTitle: "Key figures",
    bestPrefix: "Top: ",
    bestSuffix: "",
    lblPrice: "BTC price",
    lblMdd: "From ATH (MDD)",
    lblAth: "All-time high",
    lblMa: "200W MA multiple",
    lblTarget: "Projected peak",
    lblVsAth: "From ATH",
    lblProgress: "Halving progress",
    lblDday: "Days left",
    lblEst: "Est. date",
    lblSince: "4th halving",
    lblBlock: "Block height",
    lblGoal: "Target/month",
    lblAsset: "Portfolio in 10y",
    lblMonthly: "Monthly that year",
    lblDominance: "BTC dominance",
    peakLowCoverage: "Enter 4+ metrics to show a score",
    peakLowMain: "Not enough",
    kinds: {
      bottom: {
        label: "Bitcoin bottom similarity score",
        rowsTitle: "Now",
        caveat: "Not a statistical probability or buy signal",
        hash: "#Bitcoin #BTC #Crypto #BottomSignal",
        head: "[BT Cycle] Bottom similarity {main}/100 · {band}",
        detail: "BTC {price} · {mdd} from ATH · ATH {ath}"
      },
      peak: {
        label: "Bitcoin overheat score",
        rowsTitle: "Now",
        caveat: "Overheating score, not a probability",
        hash: "#Bitcoin #BTC #Crypto #BitcoinTop",
        head: "[BT Cycle] Overheating score {main}/100 · {band}",
        detail: "200W MA {ma} · projected peak {target} · now {price}"
      },
      halving: {
        label: "Days to the 5th halving",
        rowsTitle: "Cycle metrics",
        caveat: "Based on the estimated date; the real date moves with block times",
        hash: "#Bitcoin #Halving #BTC #Crypto",
        head: "[BT Cycle] D-{main} to the 5th halving · {progress}",
        detail: "Est. {est} · 4th halving {since} · {phase}"
      },
      strategies: {
        label: "Best backtest return",
        rowsTitle: "Return by strategy",
        caveat: "Simplified historical simulation · no fees or tax",
        hash: "#Bitcoin #Backtest #BTC #Crypto",
        head: "[BT Cycle] Best backtest {main}% · {band}",
        detail: "{period}"
      },
      cashflow: {
        label: "Principal needed for the cashflow goal",
        rowsTitle: "Simulation result",
        caveat: "Illustration only, not investment advice",
        hash: "#Bitcoin #Cashflow #Dividend #Crypto",
        head: "[BT Cycle] {goal} a month · principal {main}",
        detail: "{label} {asset} · {monthly} a month"
      },
      altcoins: {
        label: "Bitcoin dominance and 10-day leaders",
        rowsTitle: "Top 10-day returns",
        caveat: "High risk · extreme volatility · not investment advice",
        band: "10-day gainers {up}",
        hash: "#Altcoins #BitcoinDominance #Crypto",
        head: "[BT Cycle] BTC dominance {main} · top 10d {top}",
        detail: "10d median {median} · 10d best {best}"
      }
    }
  };
  /* @@SNS-TX-END@@ */
'''

SNS = [
    ("sns-share.js — 결과값을 인스타그램 · 스레드 · 페이스북 이미지로 공유",
     "sns-share.js — share a result as an Instagram · Threads · Facebook image"),
    ("   1) HTML5 Canvas로 두 규격의 PNG를 그립니다.",
     "   1) Draws PNGs in two formats with HTML5 Canvas."),
    ("      · 1080×1080 정사각형 — 인스타그램 피드 · 스레드용(큰 글씨)",
     "      · 1080×1080 square — Instagram feed and Threads (large type)"),
    ("      · 1200×630 가로형 — 페이스북 링크 · 일반 공유용",
     "      · 1200×630 wide — Facebook link shares and general sharing"),
    ("   2) '이미지 공유' — Web Share API가 파일 공유를 지원하면(iPhone·Android 등) OS 공유 시트를",
     "   2) 'Share image' — where the Web Share API accepts files (iPhone, Android), opens the OS"),
    ("      열어 인스타·스레드·페북 앱으로 바로 보내고, 지원하지 않는 PC 브라우저에서는",
     "      share sheet so the image goes straight to the Instagram, Threads or Facebook app; on a"),
    ("      1:1 PNG 저장 + 캡션 복사로 대체한 뒤 안내 문구를 띄웁니다.",
     "      desktop browser it saves the 1:1 PNG, copies the caption and says so."),
    ("   3) '스레드 올리기'는 1:1 PNG를 저장한 뒤 threads.net 글쓰기 창을 열고,",
     "   3) 'Post to Threads' saves the 1:1 PNG and opens the threads.net composer;"),
    ("      '페이스북 공유'는 sharer.php, '캡션 복사'는 클립보드에 넣습니다.",
     "      'Share on Facebook' opens sharer.php and 'Copy caption' writes the clipboard."),
    ("   페이지별 수치는 각 도구가 이미 화면에 그린 값에서 읽으며, 서버로 보내는 데이터는 없습니다.",
     "   Figures are read from what each tool already rendered on screen; nothing is sent to a server."),
    ("  /* 점수(0~100)를 색으로\n     · 고점 과열 점수(rev 없음): 높을수록 빨강, 낮을수록 초록\n     · 저점 유사도 점수(rev=true): 0점 빨강 → 100점 초록 */",
     "  /* map a score (0-100) to a colour\n     · overheat score (no rev): higher is red, lower is green\n     · bottom similarity score (rev=true): red at 0 through green at 100 */"),
    ("      /* g.rev: 저점 유사도 점수판 — 0점 빨강에서 100점 초록 */",
     "      /* g.rev: bottom similarity scoreboard — red at 0 through green at 100 */"),
    ("  /* ---------------------------------------------------------------- 페이지별 데이터 */",
     "  /* ---------------------------------------------------------------- per-page data */"),
    ("  /* ---------------------------------------------------------------- 캡션 */",
     "  /* ---------------------------------------------------------------- caption */"),
    ("  /* ---------------------------------------------------------------- 캔버스 그리기 */",
     "  /* ---------------------------------------------------------------- canvas drawing */"),
    ("  /* ---------------------------------------------------------------- 저장 · 공유 */",
     "  /* ---------------------------------------------------------------- saving and sharing */"),
    ("  /* ---------------------------------------------------------------- 공유 바 */",
     "  /* ---------------------------------------------------------------- the share bar */"),
    ("  /* QA·디버깅용 (헤드리스 브라우저에서 캔버스 결과를 확인할 때) */",
     "  /* for QA and debugging (checking the canvas from a headless browser) */"),
    ("  /* 파일 객체를 동기로 만들어 사용자 제스처 안에서 곧바로 navigator.share를 부를 수 있게 한다. */",
     "  /* build the File synchronously so navigator.share can run inside the user gesture. */"),
    ("    /* 머리글 */", "    /* header */"),
    ("    /* 제목 */", "    /* title */"),
    ("    /* 큰 수치 */", "    /* the big figure */"),
    ("    /* 수치가 한 줄에 들어가도록 위로 조금 올린다 */", "    /* nudge up so the figure stays on one line */"),
    ("    /* 구간 배지 */", "    /* zone badge */"),
    ("    /* 게이지 — 수치 줄이 4개면 눈금 없이 얇게 그려 아래 표에 자리를 준다 */",
     "    /* gauge — with four rows, draw it thin and without ticks to leave room for the table */"),
    ("    /* 게이지 */", "    /* gauge */"),
    ("    /* 수치 상자 */", "    /* figures panel */"),
    ("    /* 주의 문구 */", "    /* caveat */"),
    ('      unit: "블록",', '      unit: "blocks",'),
    ("    /* 화면에서 점수를 숨긴 상태(반영 지표 4종 미만)면 이미지에도 숫자를 넣지 않는다. */",
     "    /* When the page hides the score (under four filled metrics), the image does not show it either. */"),
    ('      unit: "일",', '      unit: "days",'),
    ("    } catch (e) { /* 아래 대체 경로 */ }", "    } catch (e) { /* fall through to the fallback below */ }"),
    ("  /* 클립보드 복사: 최신 API를 먼저 쓰고, 막히면 예전 방식(textarea + execCommand)으로 내려간다. */",
     "  /* copy: try the modern async API first, then fall back to a hidden textarea + execCommand. */"),
    ("      } catch (e) { /* 아래 대체 경로 */ }", "      } catch (e) { /* fall through */ }"),
    ("""  /* 새 창으로 연다. window.open에 noopener를 넘기면 창 핸들이 null로 돌아와
     팝업 차단과 구분할 수 없으므로, 연 뒤에 opener를 끊는다. */""",
     """  /* Open a new tab. Passing noopener to window.open returns a null handle, which cannot be
     told apart from a blocked popup, so the opener is cut after opening instead. */"""),
    ("    try { w.opener = null; } catch (e) { /* 크로스 오리진: 무시 */ }",
     "    try { w.opener = null; } catch (e) { /* cross-origin: ignore */ }"),
]


def build_sns():
    with open(os.path.join(SRC, "sns-share.js"), encoding="utf-8") as fh:
        src = fh.read()
    src = re.sub(r"/\* @@SNS-TX@@ \*/.*?/\* @@SNS-TX-END@@ \*/",
                 lambda _m: SNS_TX.strip("\n"), src, flags=re.S)
    write("sns-share.js", apply(src, SNS, "sns-share"))


# ---------------------------------------------------------------- comments
# The English bundles keep the same structure as the Korean sources; these
# replacements translate the comments so the source stays readable in English.
COMMENTS = [
    ("common.js — 공통 UI (모바일 메뉴, 현재 연도, 현재 페이지 표시)", "common.js — shared UI (mobile menu, current year, current page)"),
    ("/* 모바일 메뉴 토글 */", "/* mobile menu toggle */"),
    ("/* 연도 */", "/* year */"),
    ("/* 현재 페이지 표시 */", "/* highlight the current page */"),
    ("/* 외부 링크 새 창 */", "/* external links */"),
    ("btc-data.js — 비트코인 시세 데이터 로더 (의존성 없음)", "btc-data.js — Bitcoin price loader (no dependencies)"),
    ("- CoinGecko 무료 공개 API를 브라우저에서 직접 호출 (서버·DB 불필요)", "- Calls the public CoinGecko API directly from the browser (no server or DB)"),
    ("- 실패 시: 마지막 성공 캐시 → 내장 기준값 순으로 대체하고 화면에 명시", "- On failure: last successful cache, then the built-in snapshot, and says so on screen"),
    ("API가 막히거나 첫 방문자가 오프라인이어도 계산기는 이 값으로 동작한다. */", "If the API is blocked or the first visitor is offline, the calculators still work with this snapshot. */"),
    ("// 3일 지난 캐시는 쓰지 않음", "// ignore caches older than 3 days"),
    ("// 1분 이내 값은 네트워크 호출 없이 재사용", "// reuse a value fetched within the last minute"),
    ("/* CoinGecko 무료(Demo) API 키. 비워 두면 키 없이 호출한다(호출 제한이 더 빡빡함).", "/* Optional CoinGecko demo API key. Empty means keyless calls (tighter rate limit)."),
    ("키를 넣는 방법은 README 5장 참고. */", "See README section 5 for how to set it. */"),
    ("/* 저장 공간 부족·사생활 보호 모드: 무시 */", "/* storage full or private mode: ignore */"),
    ("/* CoinGecko markets 응답(USD)과 simple/price 응답(KRW)을 하나로 합친다. */", "/* merge the CoinGecko markets (USD) and simple/price (KRW) responses */"),
    ("/* 구형 브라우저 */", "/* old browsers */"),
    ("/* 1분 이내에 받아 둔 값이 있으면 그대로 쓴다(무료 API 호출 제한 보호) */", "/* reuse a value fetched within the last minute to protect the free rate limit */"),
    ("/* 무료 API의 순간적인 429·타임아웃은 한 번만 더 시도한다 */", "/* retry once on a transient 429 or timeout */"),
    ("/* ---------- 포맷 도우미 ---------- */", "/* ---------- formatters ---------- */"),
    ("dashboard.js — 메인 대시보드", "dashboard.js — main dashboard"),
    ("1) 실시간 시세 표시   2) MDD 계산기   3) 피보나치 계산기", "1) live price   2) drawdown calculator   3) Fibonacci calculator"),
    ("4) 저점 체크리스트(localStorage)   5) 역대 사이클 표의 현재 행 갱신", "4) bottom checklist (localStorage)   5) current-cycle row in the history table"),
    ("/* 현재 사이클(2025-10 고점 이후) 관측 최저가. 더 낮은 저점이 나오면 갱신. */", "/* Lowest observed price of the current cycle (after the Oct 2025 peak). Update if a lower low prints. */"),
    ("/* ---------------------------------------------------------------- 1. 시세 */", "/* ---------------------------------------------------------------- 1. price */"),
    ("/* 계산기 기본값은 실시간 값으로만 채운다(사용자가 입력한 값은 덮지 않음) */", "/* only seed the calculators with live values; never overwrite user input */"),
    ("/* 데이터가 아예 없거나(fallback), 마지막 확인값이 30분을 넘긴 경우만 경고를 띄운다. */", "/* warn only when there is no data (fallback) or the last value is over 30 minutes old */"),
    ("/* --------------------------------------------------------- 2. MDD 계산기 */", "/* --------------------------------------------------------- 2. drawdown calculator */"),
    ("/* 지난 사이클 값을 입력칸에 넣어 비교 */", "/* load a past cycle into the inputs */"),
    ("/* --------------------------------------------------- 3. 피보나치 계산기 */", "/* --------------------------------------------------- 3. Fibonacci calculator */"),
    ("/* 황금 구간은 색으로만 구분 */", "/* the golden levels are distinguished by color only */"),
    ("/* ------------------------------------------------------- 4. 저점 체크리스트 */", "/* ------------------------------------------------------- 4. bottom checklist */"),
    ("/* --------------------------------------------------- 5. 역대 사이클 표 갱신 */", "/* --------------------------------------------------- 5. current-cycle table row */"),
    ("/* --------------------------------------------------- 기본값 채우기 */", "/* --------------------------------------------------- seed defaults */"),
    ("/* 시작 */", "/* start */"),
    ("/* 시세를 받아오지 못했을 때 1분 뒤 자동으로 한 번 더 시도한다. */", "/* retry once after a minute if the price could not be fetched */"),
    ("peak.js — 비트코인 고점 예측 대시보드", "peak.js — Bitcoin peak dashboard"),
    ("· 입력되지 않은 지표는 계산에서 빼고, 남은 지표 가중치로 100점 만점 환산", "· indicators left empty are excluded; remaining weights are rescaled to 100"),
    ("// 2026-12-09 Coinbase 일봉으로 계산한 200주선(주봉 종가 평균)", "// 200-week MA from Coinbase daily candles (weekly closes), as of 2026-12-09"),
    ("score: 값을 0~100 과열 점수로 환산 (음수·초과는 자름)", "score: maps the value to a 0–100 overheat score (clipped at both ends)"),
    ("w: 가중치 (합계 100)", "w: weight (sums to 100)"),
    ("/* v1은 미입력 지표에 기본값을 채워 저장했으므로 지표 값은 버리고 계산기 입력만 살린다. */", "/* v1 stored made-up defaults for unset indicators, so drop stored indicator values and keep only calculator inputs. */"),
    ("// 자동 조회로 받은 값 (버튼에 표시)", "// values fetched automatically (shown on the button)"),
    ("// 자동 조회에 성공한 지표 (실패·미시도는 최근 확인값으로 표시)", "// indicators fetched successfully (failures show as the last confirmed value)"),
    ("// 사용자가 직접 고친 지표", "// indicators the user edited"),
    ("// 현재 지표 값", "// current indicator values"),
    ("/* 자동 조회 지표는 마지막으로 확인된 값(2026-12-08)을 먼저 채우고, 조회가 끝나면 덮어쓴다. */", "/* auto indicators start from the last confirmed snapshot (2026-12-09) and are overwritten once the fetch returns. */"),
    ("/* 미입력 지표는 계산에서 제외, 입력된 지표만 남은 가중치로 100점 만점 환산 */", "/* unset indicators are excluded; entered ones are rescaled to a 100-point total */"),
    ("1) 과열 지표 7종 가중 합산 → 고점 근접 확률(0~100) + 구간 판정", "1) weighted score from 7 indicators → 0–100 overheat score + zone"),
    ("· 공포·탐욕지수: alternative.me 공개 API 자동 조회", "· Fear & Greed: fetched from the public alternative.me API"),
    ("· 200주선 배수: Coinbase 일봉 1,400일로 200주 이동평균 자동 계산", "· 200-week MA multiple: computed from 1,400 Coinbase daily candles"),
    ("· MVRV·Puell·Pi Cycle·NUPL·펀딩비: 무료 API가 없어 직접 입력", "· MVRV, Puell, Pi Cycle, NUPL, funding: no free API, so enter them yourself"),
    ("2) 사이클 상승 배수 시뮬레이터", "2) cycle multiple simulator"),
    ("3) 피보나치 확장 목표가", "3) Fibonacci extension targets"),
    ("외부 라이브러리 없이 동작합니다.", "No external libraries."),
    ("// 2026-12-08 Coinbase 일봉으로 계산한 200주선(주봉 종가 평균)", "// 200-week MA from Coinbase daily candles as of 2026-12-08 (average of weekly closes)"),
    ("/* ---------- 유틸 ---------- */", "/* ---------- utilities ---------- */"),
    ("/* ---------- 지표 모델 ----------", "/* ---------- indicator model ----------"),
    ("score: 값을 0~100 과열 점수로 환산 (음수·초과는 자름)", "score: map a value to a 0–100 overheating score (clamped)"),
    ("w: 가중치 (합계 100)", "w: weight (sums to 100)"),
    ("// 200주선 (자동 계산값)", "// 200-week MA (computed)"),
    ("// 자동 조회로 받은 값 (버튼에 표시)", "// values received automatically (shown on the button)"),
    ("// 사용자가 직접 고친 지표", "// indicators edited by the user"),
    ("// 현재 지표 값", "// current indicator values"),
    ("/* ---------- 저장/복원 ---------- */", "/* ---------- save / restore ---------- */"),
    ("/* 저장 불가 환경: 무시 */", "/* storage unavailable: ignore */"),
    ("/* ---------- 지표 UI ---------- */", "/* ---------- indicator UI ---------- */"),
    ("/* ---------- 자동 조회 ---------- */", "/* ---------- automatic fetching ---------- */"),
    ("/* Coinbase 공개 일봉(최대 300개)을 5번 나눠 받아 200주 이동평균을 만든다.", "/* Fetch Coinbase daily candles (300 max) in five windows to build the 200-week MA."),
    ("공개 API에 부담을 주지 않도록 한 번에 하나씩, 120ms 간격으로 받는다. */", "One window at a time, 120ms apart, to stay light on the public API. */"),
    ("/* 한 구간이 실패해도 나머지로 계산한다 */", "/* one failed window still leaves the rest to compute with */"),
    ("/* 주봉 종가(7일 간격)로 바꿔 마지막 200개 평균 = 200주 이동평균 */", "/* take every 7th close and average the last 200 = 200-week MA */"),
    ("/* ---------- 시세 반영 ---------- */", "/* ---------- price updates ---------- */"),
    ("/* ---------- 2. 사이클 상승 배수 ---------- */", "/* ---------- 2. cycle multiple ---------- */"),
    ("/* ---------- 3. 피보나치 확장 ---------- */", "/* ---------- 3. Fibonacci extension ---------- */"),
    ("/* ---------- 4. 분할 익절 ---------- */", "/* ---------- 4. staged exits ---------- */"),
    ("/* ---------- 이벤트 연결 ---------- */", "/* ---------- wiring ---------- */"),
    ("backtest.js — 전략 백테스팅 시뮬레이터 (strategies.html)", "backtest.js — strategy backtester (strategies.html)"),
    ("· 데이터: assets/data/btc-history.json", "· data: assets/data/btc-history.json"),
    ("(Bitstamp BTC/USD 일봉 → 주봉 종가, ECB USD/KRW, tools/build-btc-history.py 로 생성)", "(Bitstamp BTC/USD daily → weekly closes, ECB USD/KRW, built by tools/build-btc-history.py)"),
    ("· 모든 계산은 브라우저에서만 수행합니다. 서버로 아무것도 보내지 않습니다.", "· every calculation runs in the browser; nothing is sent to a server."),
    ("/* ---------------------------------------------------------------- 데이터 */", "/* ---------------------------------------------------------------- data */"),
    ("// ISO 문자열 배열 (이진 탐색용)", "// ISO date strings (for binary search)"),
    ("/* ---------------------------------------------------------------- 상태 */", "/* ---------------------------------------------------------------- state */"),
    ("/* ---------------------------------------------------------------- 전략 정의", "/* ---------------------------------------------------------------- strategies"),
    ("각 전략은 월 1회(그 달 첫 주 종가) 판단합니다.", "Each strategy decides once a month, at the first weekly close of that month."),
    ("step(s) 의 s: {btc, cash, p, wk, prev, monthAmt, invested, buy(), sellFrac(), sellAmount(), total()} */", "s: {btc, cash, p, wk, prev, monthAmt, invested, buy(), sellFrac(), sellAmount(), total()} */"),
    ("/* ---------------------------------------------------------------- 도우미 */", "/* ---------------------------------------------------------------- helpers */"),
    ("/* 직전 판단 주 이후 지금까지 50주선을 위로 돌파한 주가 있었는지(주봉 기준) */", "/* did any week close above the 50-week MA since the last decision? */"),
    ("/* ---------------------------------------------------------------- 설정 저장 */", "/* ---------------------------------------------------------------- settings */"),
    ("/* 저장 불가 시 무시 */", "/* ignore when storage is unavailable */"),
    ("/* 무시 */", "/* ignore */"),
    ("/* ---------------------------------------------------------------- 기간 */", "/* ---------------------------------------------------------------- period */"),
    ("/* ---------------------------------------------------------------- 시뮬레이션 */", "/* ---------------------------------------------------------------- simulation */"),
    ("/* 마지막 주(오늘) 평가 — 매매 없이 가치만 기록 */", "/* value the last week (today) without trading */"),
    ("/* ---------------------------------------------------------------- 렌더: 표 */", "/* ---------------------------------------------------------------- render: table */"),
    ("/* ---------------------------------------------------------------- 렌더: 차트 */", "/* ---------------------------------------------------------------- render: chart */"),
    ("/* 가로 눈금 */", "/* horizontal grid */"),
    ("/* 세로 눈금(연도) */", "/* vertical grid (years) */"),
    ("/* 선 */", "/* lines */"),
    ("/* 0% 기준선 강조 */", "/* emphasise the 0% line */"),
    ("/* 호버 커서 */", "/* hover cursor */"),
    ("/* ---------------------------------------------------------------- 렌더: 범례 */", "/* ---------------------------------------------------------------- render: legend */"),
    ("/* ---------------------------------------------------------------- 전체 렌더 */", "/* ---------------------------------------------------------------- render all */"),
    ("/* ---------------------------------------------------------------- 컨트롤 동기화 */", "/* ---------------------------------------------------------------- sync controls */"),
    ("/* ---------------------------------------------------------------- 이벤트 */", "/* ---------------------------------------------------------------- events */"),
    ("/* ---------------------------------------------------------------- 외부 API (내 전략·공유 링크 연동) */", "/* ---------------------------------------------------------------- external API (my strategy / share links) */"),
    ("strategies.js — 전략 비교 보드 (필터 · 나란히 비교 · 내 전략 · 공유 링크)", "strategies.js — strategy board (filters, comparison, my strategies, share links)"),
    ("저장 위치: 이 브라우저의 localStorage. 서버로 보내지 않습니다.", "Storage: this browser's localStorage only. Never sent to a server."),
    ("/* ---------- 작은 도우미 ---------- */", "/* ---------- helpers ---------- */"),
    ("/* ---------- 내 전략 저장소 ---------- */", "/* ---------- my strategies store ---------- */"),
    ("/* ---------- 백테스트 규칙(내 전략 ↔ 시뮬레이터 연결) ---------- */", "/* ---------- backtest rules (link to the simulator) ---------- */"),
    ("/* ---------- 카드 만들기 (내 전략·공유 전략) ---------- */", "/* ---------- build cards (mine and shared) ---------- */"),
    ("/* ---------- 내 전략 목록 ---------- */", "/* ---------- my strategy list ---------- */"),
    ("/* ---------- 필터 ---------- */", "/* ---------- filters ---------- */"),
    ("/* ---------- 비교 ---------- */", "/* ---------- comparison ---------- */"),
    ("/* 머리글 */", "/* header */"),
    ("/* ---------- 공유 링크 ---------- */", "/* ---------- share links ---------- */"),
    ("/* 화면 폭이 바뀌면 비교 레이아웃을 다시 그립니다(데스크톱 표 ↔ 모바일 목록) */", "/* redraw the comparison on resize (desktop table vs mobile list) */"),
    ("var raw = String(el.value || \"\").replace(/[,\\s$₩원]/g, \"\");", "var raw = String(el.value || \"\").replace(/[,\\s$]/g, \"\");"),
    ("시작", "start"),
    ("이벤트", "events"),
    ("/* ---------- 카드 접기/펼치기 (아코디언) ---------- */", "/* ---------- collapse / expand cards (accordion) ---------- */"),
    ("/* 내 전략·공유받은 전략은 바로 보고 싶은 카드이므로 펼친 채로 둔다. */", "/* the visitor's own and shared strategies open straight away */"),
    ("/* 카드 머리글이나 '자세히 보기' 버튼을 누르면 상세 내용을 접고 편다. */", "/* clicking the card header or the toggle opens and closes the details */"),
    ("/* 다시 그리기 전에 보드에 올라간 내 전략 카드를 먼저 지운다(중복 방지) */", "/* drop the mine cards already on the board before redrawing (no duplicates) */"),
    ("/* 일반 공백은 인라인 요소 앞에서 사라져 보이므로 줄바꿈 없는 공백을 쓴다 */", "/* a plain space disappears before an inline element, so use a no-break space */"),
]


def translate_comments_all():
    for name in ("common.js", "btc-data.js", "dashboard.js", "peak.js", "backtest.js", "strategies.js"):
        path = os.path.join(DST, name)
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        text = apply(text, COMMENTS, "comments:" + name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        left = [ln for ln in text.splitlines() if re.search(r"[\uac00-\ud7a3]", ln)]
        print(f"{name}: {len(left)} comment lines left in Korean")



# ---------------------------------------------------------------- new chart modules (2026-12-10)
# Each new script keeps its copy in one marker block; the English build swaps the whole block
# and fixes the data paths for /en/ pages.
def swap_block(src, marker, block):
    pat = re.compile(r"/\* @@" + marker + r"@@ \*/.*?/\* @@" + marker + r"-END@@ \*/", re.S)
    if not pat.search(src):
        print(f"  ! [{marker}] block not found")
        return src
    return pat.sub(lambda _m: block.strip("\n"), src, count=1)


PRICE_TX = """  /* @@TX1@@ */
  var TX = {
    tabCycle: "This cycle",
    tabAll: "All 11 years",
    legendNow: "Now",
    legendAth: "All-time high",
    legendArea: "Weekly close",
    nowLabel: "Now",
    athLabel: "All-time high",
    fromAth: "From ATH",
    fail: "Could not load the price data. Please reload.",
    aria: "Bitcoin weekly closes with the current price marked by a dashed line"
  };
  /* @@TX1-END@@ */"""

BOTTOM_CHART_TX = """  /* @@BC-TX@@ */
  var TX = {
    title: "How close is this drawdown to past bottoms?",
    legendNow: "Now (from the Oct 2025 high)",
    legendBand: "Past bottom window",
    yLabel: "Drawdown from the high",
    xLabel: "Days after the high",
    bandLabel: "Historic bottoms: 360–410d",
    bandShort: "360–410 d",
    evTitle: "What formed the bottom",
    ev: {
      gox: { name: "Mt. Gox collapse", meta: "Feb 2014 bankruptcy (+{d}d) · Bottom {b}d" },
      bch: { name: "BCH hash war", meta: "Nov 2018 (+{d}d) · Coincheck Jan 2018 · Bottom {b}d" },
      ftx: { name: "FTX and Luna collapse", meta: "Nov 2022 FTX (+{d}d) · May Luna · Bottom {b}d" },
      aiq: { name: "AI·Quantum Crypto Fear", meta: "Dec 2026 NSA warning (+{d}d) · Ongoing" }
    },
    days: "d",
    bottom: "Low",
    nowLabel: "Now",
    lowSoFar: "Low so far",
    current: "In progress",
    fail: "Could not load the price data.",
    note: "Horizontal axis: days after the high. Vertical axis: drawdown from that high, on weekly closes. The table's intraday lows (2018 -84.2%, 2022 -77.6%) can differ by a few tenths. The 2014-15 cycle is drawn only for the weeks around its low, because the weekly series here starts on 2015-01-04. The dotted vertical lines 1-3 mark the crisis events that formed each cycle's bottom; line 4 marks the event that hit this cycle while it is still in progress.",
    aria: "Drawdown paths after past cycle highs, with the crisis events that formed each bottom marked"
  };
  /* @@BC-TX-END@@ */"""

DOM_TX = """  /* @@TX2@@ */
  var TX = {
    legendLine: "BTC dominance",
    legendHot: "60%+ · Bitcoin dominance",
    legendCold: "45%- · altcoin rotation",
    hiLabel: "Bitcoin-dominant 60%+",
    loLabel: "Altcoin rotation 45%-",
    lowMark: "Record low",
    now: "Now",
    live: "Live dominance",
    fail: "Could not load the dominance data.",
    note: "Weekly sample from CoinMarketCap (Apr 2013 onward, every 7 days). The live figure above comes from CoinGecko (CoinPaprika as a fallback); the coin universe differs, so the two can be 2-3 points apart.",
    aria: "Bitcoin dominance from 2013 to now"
  };
  /* @@TX2-END@@ */"""

HALVING_WIN_TX = """  /* @@TX3@@ */
  var TX = {
    halving: "Halving",
    axisNote: "500 days before = 1.0x",
    from500: "500 days before → halving",
    toAfter: "Halving → 500 days after",
    totalRow: "500 days before → 500 days after",
    h1: "1st (Nov 2012)",
    legend1: "1st (Nov 2012) - no weekly data, so not drawn; halving $12.35 → peak $1,163 (94x)",
    cycleName: function (n) { return ({ 2: "2nd", 3: "3rd", 4: "4th" })[n] || n + "th"; },
    daysShort: " d",
    fail: "Could not load the price data.",
    note: "The vertical axis is the multiple over the weekly close 500 days before each halving, set to 1.0x. The 500-day marks use the nearest weekly close (within 4 days), and the halving value is the weekly close just before the halving, as in the table above. The 4th line runs to +500 days (Sep 2025).",
    aria: "Price across the 500 days before and after each halving, rebased to 1.0x 500 days before"
  };
  /* @@TX3-END@@ */"""

COMIC_TX = """  /* @@PCX-TX@@ */
  var TX = {
    brand: "BT Cycle",
    brandSub: "BTCYCLE",
    site: "bitcyclelab.com",
    stampTag: "TIMECAPSULE - to future me",
    stampDate: "{d} prediction",
    title: "The next peak through cycle multiples",
    lowLabel: "Cycle low",
    multLabel: "Multiple",
    targetLabel: "Projected peak",
    nowLabel: "Price now",
    unitTimes: "x",
    caveat: "Just for fun - not investment advice, no guarantee",
    previewHint: "Change the multiple and the scene and speech bubble change with it.",
    bubble1: ["Take it easy.", "Seatbelt first.", "1.5x or less"],
    bubble2: ["This cycle's target", "is here!", "1.5-2.5x zone"],
    bubble3: ["To the moon!", "New high territory", "2.5-4x zone"],
    bubble4: ["A time capsule", "for the pilgrimage", "above 4x"],
    tierName1: "Calm zone",
    tierName2: "Hopeful zone",
    tierName3: "Strong zone",
    tierName4: "Moonshot zone",
    sfx1: "bump",
    sfx2: "whoosh",
    sfx3: "boom!",
    sfx4: "space!",
    captionTitle: "The next peak through cycle multiples",
    captionBubble1: "Take it easy. Seatbelt first.",
    captionBubble2: "This cycle's target is here!",
    captionBubble3: "To the moon - new high territory",
    captionBubble4: "A time capsule for the pilgrimage",
    upLabel: "Upside",
    hashtags: "#Bitcoin #BTC #BitcoinTop #TimeCapsule #BTCYCLE",
    noteReady: "Wait for the numbers to load, then try again.",
    noteFail: "Could not build the image. Please try again in a moment.",
    noteSquare: "Saved the 1:1 comic (1080x1080).",
    noteWide: "Saved the wide comic (1200x630).",
    noteShareOk: "Share sheet opened - pick Instagram, Threads or Facebook.",
    noteShareFallback: "Comic saved and caption copied. Paste both into Instagram or Threads.",
    noteThreads: "1:1 comic saved. Attach it to the Threads post that just opened.",
    noteThreadsBlocked: "The new window was blocked. The caption is copied - paste it in the Threads app.",
    noteFacebook: "Facebook share window opened.",
    noteFbBlocked: "The new window was blocked. The link is copied - paste it into Facebook.",
    noteCopy: "Caption copied.",
    noteCopyFail: "Copy was blocked. Select the numbers on screen and copy them manually."
  };
  /* @@PCX-TX-END@@ */"""

GOLD_TX = """  /* @@GB-TX@@ */
  var TX = {
    badgeLive: "Live",
    badgeRef: "Reference data",
    badgeManual: "Manual",
    srcLive: "Live CoinGecko PAX Gold quote · {t}. Edit it if you like.",
    srcRef: "No live quote, so the last checked value {p} (2026.12.10) is used. Edit it if you like.",
    srcManual: "Calculated from the gold price you entered. Reload to try the live quote again.",
    nowBar: "Now",
    legendPeak: "Past peaks",
    legendNow: "Now",
    legendTarget: "Target ratio",
    targetLine: "Target {n} oz",
    aria: "Bar chart of the BTC/gold ratio at the 2017, 2021 and 2025 peaks and now, in ounces",
    hintBelow: "The ratio now is {p}% of the November 2021 peak (36.3 oz).",
    hintBelow2017: "The ratio now is even lower than at the 2017 peak (15.6 oz).",
    hintAbove: "The ratio now is above the November 2021 peak of 36.3 oz — more expensive against gold than at any past peak.",
    vsNow: "{p} vs now",
    vsAth: "{p} vs the all-time high of {n}",
    goldWord: "gold",
    shareHint: "Even at past peaks bitcoin held about 9-10% of gold's market value (about 10% in Nov 2021, about 9% in Oct 2025). Now it is {p}% of that.",
    shareVsNow: "{x} the current price of {n}",
    formula: "Ratio = {btc} ÷ {gold} = {r} oz",
    supplyUnit: "M",
    lagDays: "{d} days",
    lagMonths: "about {m} months",
    lagUnderMonth: "under a month",
    lagGold: "Gold {d}",
    progPct: "{p}% of the median",
    goldVsHigh: "{p} vs the record",
    nowHead: "<b>{d} days</b> since gold's record <b>{g}</b> ({gd}) — <b>{p}%</b> of the past median lag of <b>{m} days</b> (about {mo} months), <b>{r} days</b> to go",
    nowHeadOver: "<b>{d} days</b> since gold's record <b>{g}</b> ({gd}) — <b>{r} days</b> past the past median lag of <b>{m} days</b>",
    nowHeadNew: "Gold is above its record today, so today is used as day 0.",
    progMedianMark: "median {d} days",
    cycleHead: "Gold and bitcoin prices — each cycle overlaid",
    legendGold: "Gold price",
    legendBtc: "Bitcoin price",
    legendLag: "Lag",
    tabNow: "now",
    cycleAria: "Gold and bitcoin price curves for the {cy} cycle: gold high {gd}, bitcoin high {bd}, a lag of {d} days",
    cycleLine: "<b>{cy}</b> · gold high {gd} {gp} → bitcoin high {bd} {bp} · <b>lag {d} days</b> (about {mo} months)",
    cycleLineNow: "<b>{cy}</b> · gold high {gd} {gp} → bitcoin high {bd} {bp} · <b>lag {d} days</b> · <b>+{e} days</b> since gold's record ({ah})",
    goldPeak: "Gold high {p}",
    btcPeak: "BTC high {p}",
    goldHigh: "Record {d}",
    bandDays: "{d} days",
    bandLong: "{d} days · about {m} months",
    bandBoth: "Gold {g} → BTC {b} · {d} days",
    nowMark: "now {d} days",
    projMark: "median {d} days → {date}",
    axisGold: "Gold $",
    axisBtc: "BTC $",
    noData: "Could not load the price data. Please reload."
  };
  /* @@GB-TX-END@@ */"""

CYCLE_TX = """  /* @@CYC-TX@@ */
  var TX = {
    band: "Band: {b}",
    bandBelow: "below the Low line",
    bandAbove: "above the Red top",
    bandSub: "{r}x the model · {l}x the Low line",
    legendLow: "Low · support",
    legendModel: "Power law regression",
    h1: "H1", h2: "H2", h3: "H3", h4: "H4", h5: "H5 (est.)",
    lvCheap: "Cheap", lvNeutral: "Neutral", lvHot: "Hot", lvFear: "Fear", lvGreed: "Greed",
    bandTag: "Rainbow",
    trendNote: "{r}x the power law model",
    ma200wNote2: "Price ÷ 200-week (1,400-day) average",
    ma200w: "{r}x the 200-week MA",
    ma200wNote: "Price ÷ 200-week (1,400-day) average",
    maHeatLegend: "vs the 200-week MA",
    mayer: "Mayer {v}x",
    mayerNote: "Price ÷ 200-day MA · below 0.8 cheap, above 2.4 overheated",
    z: "MVRV Z {v}",
    zNote: "Below 0 means market cap < realized cap (unrealized losses)",
    zSellLine: "2.0 sell review",
    zHotLine: "3.0 overheated",
    lvSell: "Sell",
    pi: "111-day {v}",
    piNote: "{p} vs 350-day × 2",
    piSignal: "Peak signal",
    fng: "Fear & Greed {v}",
    fngNote: "{l} · 0 (extreme fear) to 100 (extreme greed)",
    monthAgo: "1m ago",
    legendPrice: "BTC price",
    legendMa200w: "200-week MA (1,400d)",
    legendSma1458: "4-year MA (1,458d)",
    legendMayer: "Mayer Multiple",
    legendZ: "MVRV Z-Score",
    legendPi111: "111-day MA",
    legendPi350: "350-day × 2",
    legendBand: "vs 200-week",
    over: "3+ · heavily overheated",
    cheap: "Cheap below 0.8",
    hot: "Hot above 2.4",
    now: "Now",
    daysToHalving: "{d} days to the next halving",
    pos: "Halving {n} +{d} days · {p}% of the 4-year cycle",
    cycleLegend: "Halving {l}",
    cyclePeak: "peak {m}x",
    fail: "Could not load the chart data. Please reload.",
    src: "Source CoinMetrics Community · as of {d}",
    redrawAria: "Bitcoin cycle chart",
    day: " days",
    years: "yr",
    year: "yr",
    rank: "Lower {p}% of all weekly closes",
    x: "x",
    price: "Price",
    /* top three boxes — cycle position */
    posKeyGreen: "Bottom · cheap zone",
    posKeyCheap: "Cheap to neutral",
    posKeyNeutral: "Neutral zone",
    posKeySell: "Sell-review zone",
    posKeyHot: "Overheated zone",
    posSub: "{g} of 6 green · {r} in sell review or overheated",
    posSubPending: "{g} of 6 green · loading Fear & Greed",
    tlNow: "{d} days · {p}%",
    plBelow: "below the Low line",
    plIn: "between Low and trend",
    plAbove: "above the trend line",
    plHot: "overheated",
    plMarkLow: "Low {v}x",
    plMarkModel: "Trend {v}x"
  };
  /* @@CYC-TX-END@@ */"""

WB_TX = """  /* @@WB-TX@@ */
  var TX = {
    /* shared */
    unitMan: "% of today",
    yearUnit: "y",
    nowShort: "Now",
    fail: "Could not load the data. Please reload.",
    srcWeekly: "Source: CoinMetrics Community weekly closes · as of {d}",
    /* 01 purchasing power */
    cashTitle: "Purchasing power of $1,000",
    cashSub: "{r}% a year · {y} years",
    cashAria: "Line chart of the real value of $1,000 falling to {v}% over {y} years at {r}% annual inflation",
    cashEnd: "{v}%",
    cashLoss: "−{p}% purchasing power",
    keepPower: "Earn over {r}% a year",
    keepPowerSub: "after tax · assumption",
    capK: "Bitcoin supply cap",
    capV: "21 million",
    capS: "{v}M issued so far ({p}%)",
    multTitle: "How much more supply after the same period?",
    multSub: "Supply multiple after {y} years · today = 1.0x",
    multAria: "Bar chart of supply growth over {y} years for cash at {r}%, gold at 1.7% and bitcoin",
    multCash: "Cash",
    multGold: "Gold",
    multBtc: "Bitcoin",
    multCashSub: "{r}% a year assumed",
    multGoldSub: "~1.7% mined a year (est.)",
    multBtcSub: "fixed cap · issuance falling",
    multX: "{v}x",
    /* 02 radar */
    radarAria: "Radar chart comparing cash, gold, real estate and bitcoin on scarcity, portability, divisibility, verifiability and seizure resistance",
    axScarcity: "Scarcity",
    axPortable: "Portability",
    axDivisible: "Divisibility",
    axVerifiable: "Verifiability",
    axSeizure: "Seizure resistance",
    asCash: "Cash",
    asGold: "Gold",
    asRE: "Real estate",
    asBtc: "Bitcoin",
    /* 03 halving */
    rewardTitle: "The block reward halves every 4 years",
    rewardSub: "Bars = reward per block (BTC) · dashed = issuance rate (%)",
    rewardAria: "Step chart of the block reward falling from 50 to 0.78 BTC and the annual issuance rate falling from 12.5% to 0.2%",
    rewardY: "BTC / block",
    rateY: "Issuance rate (%)",
    supplyTitle: "Issuance converges on 21 million",
    supplySub: "Started 2009 · cap reached around 2140",
    supplyAria: "Chart of cumulative bitcoin issuance from 2009 converging on 21 million by 2140",
    supplyY: "Cumulative supply",
    supplyCap: "21 million cap",
    supplyNow: "{v}M issued",
    supplyEnd: "2140 · {v}M",
    /* 04 simulator */
    simTitle: "Principal vs value",
    simSub: "Weekly closes · {a} to {b}",
    simAria: "Chart of principal and value when {m} is contributed monthly from {a} to {b}",
    simPrincipal: "Principal",
    simValue: "Value",
    simPnl: "Return",
    simBtc: "Bitcoin held",
    simAvg: "Average cost",
    simLump: "Same money invested at the start",
    simLumpDiff: "DCA ahead by {v}",
    simLumpDiffMinus: "Lump sum ahead by {v}",
    simBuys: "Purchases",
    simBuysV: "{n}",
    simMonths: "Period",
    simMonthsV: "{n} months",
    simErr: "Could not load price data, so the simulator cannot calculate. Please reload.",
    dca: "DCA",
    lump: "Lump sum"
  };
  /* @@WB-TX-END@@ */"""

NEW_MODULES = [
    ("price-chart.js", "TX1", PRICE_TX),
    ("bottom-chart.js", "BC-TX", BOTTOM_CHART_TX),
    ("dominance-chart.js", "TX2", DOM_TX),
    ("halving-window.js", "TX3", HALVING_WIN_TX),
    ("peak-comic.js", "PCX-TX", COMIC_TX),
    ("gold-btc.js", "GB-TX", GOLD_TX),
    ("cycle-charts.js", "CYC-TX", CYCLE_TX),
    ("why-bitcoin.js", "WB-TX", WB_TX),
]


def build_new_modules():
    for name, marker, block in NEW_MODULES:
        with open(os.path.join(SRC, name), encoding="utf-8") as fh:
            src = fh.read()
        out = swap_block(src, marker, block)
        write(name, out)

# ---------------------------------------------------------------- why-bitcoin.js
# why-bitcoin.js는 문구(TX)뿐 아니라 주석까지 영문으로 바꾼다.
WB_COMMENTS = [
    ("""   why-bitcoin.js — 비트코인 입문 페이지(why-bitcoin.html) 4개 섹션
   01 법정화폐 구매력 vs 비트코인 공급 상한   (슬라이더 → 곡선·막대)
   02 현금·금·부동산·비트코인 레이더 비교     (5축 · 자산 토글)
   03 반감기 계단 · 누적 발행량 수렴
   04 적립식 체감 시뮬레이터                  (assets/data/cycle-metrics.json 주간 종가)
   · 모든 그림은 외부 라이브러리 없이 SVG로 그린다(BCChart 공용 도우미 사용).
   · 문구는 아래 TX 블록에서만 바꾼다. tools/build-en-js.py가 이 블록을 영문으로 바꿔
     en/assets/js/why-bitcoin.js를 만든다.""",
     """   why-bitcoin.js — the Why Bitcoin page (en/why-bitcoin.html), four sections
   01 fiat purchasing power vs a fixed bitcoin supply  (slider -> curve / bars)
   02 cash, gold, real estate and bitcoin radar chart  (five axes, asset toggles)
   03 halving steps and the convergence of issuance
   04 monthly-buying simulator                          (assets/data/cycle-metrics.json weekly closes)
   · Every chart is hand-drawn SVG with the shared BCChart helpers; no chart library.
   · Wording lives only in the TX block below. tools/build-en-js.py swaps it for English
     and writes en/assets/js/why-bitcoin.js."""),
    ("공통 */", "shared */"),
    ("/* 금액: 원화는 억·만 단위, 영문은 달러 */", "/* Amounts: won in 억/만 units for Korean, dollars for English */"),
    ("""비트코인 발행 일정
     · 21만 블록(약 4년)마다 보상이 절반. 실제 반감기 날짜는 알려진 값을 쓰고,
       그 뒤는 21만 블록 ÷ 하루 144블록(약 4년) 간격으로 이어 붙인다.
     · 이론값이다. 실제 발행량은 블록 생성 간격에 따라 조금씩 다르다. */""",
     """bitcoin issuance schedule
     · The reward halves every 210,000 blocks (about four years). Known halving dates
       are used as anchors; later eras repeat at 210,000 blocks / 144 blocks a day.
     · Theoretical: actual issuance varies with block timing. */"""),
    ("/* 그 시점까지 발행된 총량(BTC) */", "/* cumulative issuance (BTC) up to that moment */"),
    ("01 · 구매력과 공급", "01 · purchasing power and supply"),
    ("/* 같은 기간에 공급량이 몇 배가 되는지 — 현금 · 금 · 비트코인 */", "/* supply multiple over the same period — cash, gold, bitcoin */"),
    ("""02 · 4대 자산 레이더 (10점 만점 · 운영자의 상대 평가)
     why-bitcoin.html의 표 숫자와 같아야 한다.""",
     """02 · four-asset radar (out of 10, the operator's relative rating)
     Must match the numbers in the en/why-bitcoin.html table."""),
    ("/* 모두 끄지는 않는다 */", "/* never let every layer switch off */"),
    ("03 · 반감기 계단과 누적 발행량", "03 · halving steps and cumulative issuance"),
    ("/* 상한(21) 위로 여유를 둬 점선이 보이게 한다 */", "/* headroom above the cap (21) so the dashed line stays visible */"),
    ("/* 지금 */", "/* now */"),
    ("04 · 적립식 체감 시뮬레이터 (cycle-metrics.json 주간 종가)", "04 · monthly-buying simulator (weekly closes from cycle-metrics.json)"),
    ("/* 내장 기준값 */", "/* built-in fallback */"),
    ("/* 표시 통화 기준 */", "/* in the display currency */"),
    ("/* 구형 브라우저 */", "/* older browsers */"),
    ("/* 범례: 겹치지 않게 끝값 라벨 대신 선 두 개를 위쪽에 표시한다 */", "/* legend: two swatches at the top instead of end labels that would collide */"),
]


def build_why_bitcoin():
    path = os.path.join(DST, "why-bitcoin.js")
    with open(path, encoding="utf-8") as fh:
        src = fh.read()
    for ko, en in WB_COMMENTS:
        if ko not in src:
            print(f"  ! [comments:why-bitcoin.js] pattern not found: {ko[:50]!r}")
        src = src.replace(ko, en)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(src)
    left = [ln for ln in src.splitlines() if re.search(r"[\uac00-\ud7a3]", ln)]
    print(f"why-bitcoin.js: {len(left)} Korean lines left (dead Korean branches in money()/labels)")


if __name__ == "__main__":
    build_common()
    build_btc_data()
    build_dashboard()
    build_peak()
    build_backtest()
    build_strategies()
    build_bottom()
    build_sns()
    build_halving()
    build_altcoins()
    build_new_modules()
    translate_comments_all()
    build_why_bitcoin()
