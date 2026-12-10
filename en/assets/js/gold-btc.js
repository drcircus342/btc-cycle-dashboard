/* ==========================================================================
   gold-btc.js — 금 × 비트코인 관계로 보는 고점 예측 (#gold-btc)
   1) 금 선행 → 비트코인 후행 시차: 사이클별 시차 막대 + 중간값 + 현재 진행 타임라인
   2) BTC/Gold 비율(온스): 사이클 고점 궤적 + 목표 비율 → 예상 고점 가격
   3) 금 시가총액 대비 비트코인 점유율: 목표 점유율 → 예상 가격·상승 배수
   · 금 가격: CoinGecko PAX Gold(실패 시 Tether Gold) 공개 API → 실패하면 기준값
   · 비트코인 가격·시총: btc-data.js(CoinGecko)의 공유 상태를 그대로 쓴다
   · 시차·경과일은 브라우저의 오늘 날짜(new Date)로 매번 다시 계산한다
   외부 라이브러리 없이 동작합니다.
   ========================================================================== */
(function () {
  "use strict";

  var host = document.getElementById("gbChart");
  if (!host) return;

  var C = window.BCChart || null;
  var BCN = window.BCNum || null;
  var D = window.BTCData || null;
  var LANG = String(document.documentElement.lang || "ko").toLowerCase().indexOf("en") === 0 ? "en" : "ko";

    /* @@GB-TX@@ */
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
    lagAria: "Bar chart of the days from each cycle's gold high to bitcoin's high, with the median marked",
    lagAxis: "days",
    lagDays: "{d} days",
    lagMonths: "about {m} months",
    lagMoShort: "{m} mo",
    lagUnderMonth: "under a month",
    lagGold: "Gold {d}",
    lagMedian: "median {d} days",
    progAria: "Timeline of the days since gold's all-time high, on the same scale as the median past lag",
    progNow: "now +{d} days",
    progNowNew: "new high today",
    progMedian: "median {d} days",
    progLine: "{d} days since gold's high · {p}% of the {m}-day median",
    progLeft: " · {r} days (about {x} months) left to the median",
    progOver: " · {r} days past the median",
    progCrossed: "The gold price you entered is above the record, so today is used as the starting point.",
    progPct: "{p}% of the median",
    goldVsHigh: "{p} vs the record"
  };
  /* @@GB-TX-END@@ */

  var FALLBACK_GOLD = 3752;                 /* 2026-12-10 CoinGecko PAX Gold */
  var GOLD_OZ = 216000 * 32150.7466;        /* 지상 금 216,000톤 → 트로이온스(약 69.4억 온스) */
  var BTC_SUPPLY = 20.12e6;                 /* 2026-12 시가총액 ÷ 가격으로 확인한 유통량 */
  var ATH = 126080;                         /* 2025-10-06 사상 최고가 */

  /* 과거 고점 당시 비율(온스) — 고점 당시 비트코인·금 가격으로 계산한 근사값 */
  var PEAKS = [
    { label: "2017.12", ratio: 15.6 },
    { label: "2021.11", ratio: 36.3 },
    { label: "2025.10", ratio: 31.8 }
  ];
  var PEAK2021 = 36.3;
  var PEAK2017 = 15.6;

  /* 금 고점 → BTC 고점 시차: 확인된 역사 날짜만 쓴다.
     2011.09.06 금 $1,921(당시 사상 최고) → 2013.12.04 BTC $1,163(첫 $1,000 돌파 고점)
     2016.07.06 금 $1,366(2016년 고점)      → 2017.12.17 BTC $19,783
     2020.08.06 금 $2,075(사상 최고)        → 2021.11.10 BTC $69,000
     2025.10.03 금 $3,909(당시 사상 최고)   → 2025.10.06 BTC $126,080 */
  var LAG = [
    { cy: "2011–13", g: "2011-09-06", gUsd: 1921, b: "2013-12-04", bUsd: 1163 },
    { cy: "2016–17", g: "2016-07-06", gUsd: 1366, b: "2017-12-17", bUsd: 19783 },
    { cy: "2020–21", g: "2020-08-06", gUsd: 2075, b: "2021-11-10", bUsd: 69000 },
    { cy: "2024–25", g: "2025-10-03", gUsd: 3909, b: "2025-10-06", bUsd: 126080 }
  ];

  /* 금의 가장 최근 사상 최고(종가) — 진행 막대의 기준일 */
  var GOLD_HIGH = { d: "2026-01-29", usd: 5478 };
  var MONTH = 30.44;        /* 평균 한 달(일) */
  var LAG_MAX = 900;        /* 시차 축 상한(일) */

  var state = {
    gold: FALLBACK_GOLD,
    goldStatus: "ref",          /* live | ref | manual */
    goldAt: null,
    ratio: 30,
    share: 10,
    btc: 48406,
    supply: BTC_SUPPLY,
    ath: ATH,
    chartW: 0,
    lagW: 0,
    progW: 0
  };

  /* ---------- 도우미 ---------- */
  function $(id) { return document.getElementById(id); }
  function setText(id, t) { var el = $(id); if (el) el.textContent = t; }
  function on(el, ev, fn) { if (el) el.addEventListener(ev, fn); }
  function isNum(v) { return typeof v === "number" && isFinite(v); }
  function num(v, fb) {
    var n = BCN ? BCN.parse(v, NaN) : parseFloat(String(v === null || v === undefined ? "" : v).replace(/,/g, ""));
    return isNum(n) ? n : fb;
  }
  function int(v) { return Math.round(v).toLocaleString("en-US"); }
  function usd(v) { return isNum(v) ? "$" + int(v) : "—"; }
  function moneyShort(v) {
    if (!isNum(v)) return "—";
    var a = Math.abs(v);
    if (a >= 1e12) return "$" + (v / 1e12).toFixed(2) + "T";
    if (a >= 1e9) return "$" + (v / 1e9).toFixed(0) + "B";
    if (a >= 1e6) return "$" + (v / 1e6).toFixed(0) + "M";
    return usd(v);
  }
  function fmtRatio(v) { return isNum(v) ? (Math.abs(v - Math.round(v)) < 0.05 ? String(Math.round(v)) : v.toFixed(1)) : "—"; }
  function signedPct(v, base) {
    if (!isNum(v) || !isNum(base) || base <= 0) return "—";
    var p = (v / base - 1) * 100;
    var d = Math.abs(p) >= 100 ? 0 : 1;
    return (p > 0 ? "+" : "") + p.toFixed(d) + "%";
  }
  function eokWords(v) {
    var man = Math.round(v / 10000);
    var eok = Math.floor(man / 10000);
    var rest = man % 10000;
    if (eok === 0) return man.toLocaleString("ko-KR") + "만 원";
    return eok.toLocaleString("ko-KR") + "억 " + (rest ? rest.toLocaleString("ko-KR") + "만 " : "") + "원";
  }
  function krwLine(v) {
    if (LANG === "en" || !isNum(v)) return "";
    var rate = window.FX && window.FX.get ? window.FX.get().rate : 1321;
    if (!isNum(rate) || rate <= 0) return "";
    return eokWords(v * rate);
  }
  function stamp(ts) {
    var d = ts ? new Date(ts * 1000) : new Date();
    if (isNaN(d.getTime())) d = new Date();
    var p = function (n) { return String(n).padStart(2, "0"); };
    return (d.getMonth() + 1) + "." + p(d.getDate()) + " " + p(d.getHours()) + ":" + p(d.getMinutes());
  }
  function ratioNow() { return state.gold > 0 ? state.btc / state.gold : NaN; }
  function goldCap() { return GOLD_OZ * state.gold; }
  function btcCap() { return state.supply * state.btc; }

  /* ---------- 날짜 도우미 (UTC 자정 기준으로 일수만 센다) ---------- */
  function pad2(n) { return (n < 10 ? "0" : "") + n; }
  function utc(s) {
    var p = String(s).split("-");
    return Date.UTC(+p[0], +p[1] - 1, +p[2]);
  }
  function dayDiff(a, b) { return Math.round((utc(b) - utc(a)) / 86400000); }
  function dateDots(s) {
    var p = String(s).split("-");
    return p[0] + "." + pad2(+p[1]) + "." + pad2(+p[2]);
  }
  function todayStr() {
    var d = new Date();
    return d.getFullYear() + "-" + pad2(d.getMonth() + 1) + "-" + pad2(d.getDate());
  }
  function median(nums) {
    var a = nums.slice().sort(function (x, y) { return x - y; });
    var n = a.length;
    if (!n) return NaN;
    return n % 2 ? a[(n - 1) / 2] : (a[n / 2 - 1] + a[n / 2]) / 2;
  }
  function monthsOf(days) {
    if (days < 30) return TX.lagUnderMonth;
    return TX.lagMonths.replace("{m}", (days / MONTH).toFixed(1));
  }
  /* 차트 축 아래에는 짧은 표기(26.9개월)만 쓴다 */
  function monthsShort(days) {
    if (days < 30) return TX.lagUnderMonth;
    return TX.lagMoShort.replace("{m}", (days / MONTH).toFixed(1));
  }

  (function initLag() {
    LAG.forEach(function (r) { r.days = dayDiff(r.g, r.b); });
  })();
  var MEDIAN = median(LAG.map(function (r) { return r.days; }));

  /* 금 신고가 이후 오늘까지의 진행 상태 — 사용자가 신고가를 넘는 금값을 넣으면 기준일을 오늘로 본다 */
  function progress() {
    var crossed = isNum(state.gold) && state.gold > GOLD_HIGH.usd;
    var base = crossed ? todayStr() : GOLD_HIGH.d;
    var days = Math.max(0, dayDiff(base, todayStr()));
    return {
      crossed: crossed,
      base: base,
      days: days,
      pct: MEDIAN > 0 ? days / MEDIAN : NaN,
      left: MEDIAN - days
    };
  }

  /* ---------- 금 시세 표기 ---------- */
  function paintGold(rewrite) {
    var badge = $("gbGoldBadge");
    var src = $("gbGoldSrc");
    var inp = $("gbGoldOz");
    if (badge) {
      badge.className = "badge" + (state.goldStatus === "live" ? " badge-up" : "") +
        (state.goldStatus === "manual" ? " badge-btc" : "");
      badge.textContent = state.goldStatus === "live" ? TX.badgeLive :
        state.goldStatus === "manual" ? TX.badgeManual : TX.badgeRef;
    }
    if (src) {
      src.textContent = state.goldStatus === "live"
        ? TX.srcLive.replace("{t}", stamp(state.goldAt))
        : state.goldStatus === "manual"
          ? TX.srcManual
          : TX.srcRef.replace("{p}", usd(FALLBACK_GOLD));
    }
    /* 콤마 입력(BCNum)이 걸린 뒤에는 소수점까지 그대로, 그 전(type=number)에는 숫자만 넣는다. */
    if (inp && rewrite) inp.value = String(Math.round(state.gold * 100) / 100);
  }

  /* ---------- ② 비율 ---------- */
  function renderNow() {
    var now = ratioNow();
    setText("gbRatioNow", isNum(now) ? now.toFixed(1) : "—");
    var hint = "";
    if (isNum(now)) {
      if (now > PEAK2021) hint = TX.hintAbove;
      else if (now < PEAK2017) hint = TX.hintBelow2017;
      else hint = TX.hintBelow.replace("{p}", Math.round(now / PEAK2021 * 100));
    }
    setText("gbRatioHint", hint);
    setText("gbRowNow", isNum(now) ? now.toFixed(1) + " oz" : "—");
    setText("gbRowNowSub", "BTC " + usd(state.btc) + " · " + TX.goldWord + " " + usd(state.gold));
    setText("gbFormula", TX.formula.replace("{btc}", usd(state.btc))
      .replace("{gold}", usd(state.gold)).replace("{r}", isNum(now) ? now.toFixed(1) : "—"));
  }

  function renderTarget() {
    setText("gbRatioTarget", fmtRatio(state.ratio));
    var price = state.ratio * state.gold;
    setText("gbTargetPrice", usd(price));
    var parts = [];
    var k = krwLine(price);
    if (k) parts.push(k);
    parts.push(TX.vsNow.replace("{p}", signedPct(price, state.btc)));
    parts.push(TX.vsAth.replace("{n}", usd(state.ath)).replace("{p}", signedPct(price, state.ath)));
    setText("gbTargetSub", parts.join(" · "));
  }

  /* ---------- ③ 점유율 ---------- */
  function markShareChips() {
    var chips = document.querySelectorAll("#gbSharePresets .gb-chip");
    for (var i = 0; i < chips.length; i++) {
      var v = parseFloat(chips[i].getAttribute("data-share"));
      chips[i].classList.toggle("is-active", isNum(v) && Math.abs(v - state.share) < 0.01);
    }
  }

  function renderShare() {
    var gc = goldCap();
    var bc = btcCap();
    var share = gc > 0 ? bc / gc * 100 : NaN;

    setText("gbGoldCap", moneyShort(gc));
    setText("gbBtcCap", moneyShort(bc));
    setText("gbShareNow", isNum(share) ? share.toFixed(share < 1 ? 2 : 1) + "%" : "—");

    var bar = $("gbShareBar");
    if (bar) bar.style.width = isNum(share) ? Math.min(100, Math.max(0, share)).toFixed(1) + "%" : "0%";

    setText("gbShareHint", isNum(share) ? TX.shareHint.replace("{p}", Math.round(share / 9.5 * 100)) : "");

    setText("gbShareTarget", fmtRatio(state.share));
    var price = gc * state.share / 100 / state.supply;
    setText("gbSharePrice", isNum(price) ? usd(price) : "—");
    var sub = [];
    var k = krwLine(price);
    if (k) sub.push(k);
    if (isNum(price) && state.btc > 0) {
      var x = price / state.btc;
      sub.push(TX.shareVsNow.replace("{n}", usd(state.btc)).replace("{x}", "×" + (x < 10 ? x.toFixed(2) : x.toFixed(1))));
    }
    setText("gbShareSub", sub.join(" · "));

    var supplyEl = $("gbSupply");
    if (supplyEl) {
      supplyEl.textContent = LANG === "en"
        ? (state.supply / 1e6).toFixed(2) + "M"
        : Math.round(state.supply / 1e4).toLocaleString("ko-KR") + TX.supplyUnit;
    }

    renderShareTable(gc);
    markShareChips();
  }

  function renderShareTable(gc) {
    var body = document.querySelector("#gbShareTable tbody");
    if (!body) return;
    var rows = [10, 15, 25, 50, 100];
    var html = rows.map(function (g) {
      var price = gc * g / 100 / state.supply;
      var x = state.btc > 0 ? price / state.btc : NaN;
      var hl = Math.abs(g - state.share) < 0.01 ? ' class="is-picked"' : "";
      return "<tr" + hl + "><td>" + g + "%</td><td class=\"mono\">" + usd(price) + "</td><td class=\"mono\">" +
        (isNum(x) ? "×" + (x < 10 ? x.toFixed(2) : x.toFixed(1)) : "—") + "</td></tr>";
    });
    body.innerHTML = html.join("");
  }

  /* ---------- ① 시차: 요약 수치 띠 ---------- */
  function renderLagStats() {
    var p = progress();
    var sorted = LAG.slice().sort(function (a, b) { return a.days - b.days; });
    var lo = sorted[0];
    var hi = sorted[sorted.length - 1];

    setText("gbMedianDays", TX.lagDays.replace("{d}", int(MEDIAN)));
    setText("gbMedianMonths", monthsOf(MEDIAN));
    setText("gbMinDays", TX.lagDays.replace("{d}", int(lo.days)));
    setText("gbMinCycle", lo.cy);
    setText("gbMaxDays", TX.lagDays.replace("{d}", int(hi.days)));
    setText("gbMaxCycle", hi.cy);
    setText("gbNowDays", p.crossed ? TX.progNowNew : TX.lagDays.replace("{d}", int(p.days)));
    setText("gbNowPct", isNum(p.pct) ? TX.progPct.replace("{p}", Math.round(p.pct * 100)) : "—");
  }

  /* ---------- ① 시차: 사이클별 목록 ---------- */
  function renderLagList() {
    var el = $("gbLagList");
    if (!el || !C) return;
    el.innerHTML = LAG.map(function (r) {
      return '<li><span class="cy">' + C.esc(r.cy) + '</span>' +
        '<span class="dt">' + C.esc(TX.lagGold.replace("{d}", dateDots(r.g))) + " " + usd(r.gUsd) +
        "<em>→ BTC " + dateDots(r.b) + " " + usd(r.bUsd) + "</em></span>" +
        "<b>" + C.esc(TX.lagDays.replace("{d}", int(r.days))) +
        "<small>" + C.esc(monthsOf(r.days)) + "</small></b></li>";
    }).join("");
  }

  /* ---------- ① 시차: 사이클별 막대 + 중간값 ---------- */
  function renderLagChart() {
    var box = $("gbLagChart");
    var W = state.lagW;
    if (!box || !W || !C) return;
    var narrow = W < 560;
    var H = narrow ? 216 : 272;
    var pad = { l: narrow ? 22 : 30, r: narrow ? 8 : 12, t: 26, b: narrow ? 46 : 44 };
    var base = pad.t + (H - pad.t - pad.b);
    var inner = W - pad.l - pad.r;
    var slot = inner / LAG.length;
    var bw = Math.min(narrow ? 26 : 42, slot * 0.46);
    var s = [];

    function Y(v) { return pad.t + (1 - Math.min(1, Math.max(0, v / LAG_MAX))) * (H - pad.t - pad.b); }

    s.push('<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + C.esc(TX.lagAria) + '">');

    /* 가로 눈금 */
    [0, 300, 600, 900].forEach(function (v) {
      if (v > LAG_MAX) return;
      var y = Y(v);
      s.push('<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) +
        '" stroke="#1a2436" stroke-width="1"/>');
      s.push('<text x="' + (pad.l - 5) + '" y="' + (y + 3.5).toFixed(1) + '" font-size="9.5" text-anchor="end" style="fill:#6b7c93">' + v + '</text>');
    });
    s.push('<text x="' + (pad.l - 5) + '" y="' + (pad.t - 11) + '" font-size="9.5" text-anchor="end" style="fill:#6b7c93">' + C.esc(TX.lagAxis) + '</text>');

    /* 막대 */
    LAG.forEach(function (r, i) {
      var cx = pad.l + slot * (i + 0.5);
      var h = Math.max(3, base - Y(r.days));
      var y = base - h;
      s.push('<rect x="' + (cx - bw / 2).toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + bw.toFixed(1) +
        '" height="' + h.toFixed(1) + '" rx="4" fill="#f5c451" opacity="0.75"/>');
      s.push('<text x="' + cx.toFixed(1) + '" y="' + (y - 7).toFixed(1) + '" font-size="' + (narrow ? 10.5 : 11.5) +
        '" font-weight="700" text-anchor="middle" style="fill:#ffd98a">' + C.esc(TX.lagDays.replace("{d}", int(r.days))) + '</text>');
      s.push('<text x="' + cx.toFixed(1) + '" y="' + (base + 15) + '" font-size="' + (narrow ? 10 : 11) +
        '" font-weight="700" text-anchor="middle" style="fill:#c7d3e3">' + C.esc(r.cy) + '</text>');
      s.push('<text x="' + cx.toFixed(1) + '" y="' + (base + 28) + '" font-size="9.5" text-anchor="middle" style="fill:#6b7c93">' +
        C.esc(monthsShort(r.days)) + '</text>');
    });

    /* 중간값 기준선 — 글자는 선 아래에 붙여 막대 수치와 겹치지 않게 한다 */
    var my = Y(MEDIAN);
    var mLabel = TX.lagMedian.replace("{d}", int(MEDIAN));
    var mw = C.measure(mLabel, 10.5, 700) + 10;
    s.push('<line x1="' + pad.l + '" y1="' + my.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + my.toFixed(1) +
      '" stroke="#f7931a" stroke-width="1.4" stroke-dasharray="6 5"/>');
    s.push('<rect x="' + (W - pad.r - mw).toFixed(1) + '" y="' + (my + 2).toFixed(1) + '" width="' + mw.toFixed(1) +
      '" height="14" rx="4" fill="#0d121c" opacity="0.9"/>');
    s.push('<text x="' + (W - pad.r) + '" y="' + (my + 13).toFixed(1) + '" font-size="10.5" font-weight="700" text-anchor="end" style="fill:#f7931a">' +
      C.esc(mLabel) + '</text>');

    s.push("</svg>");
    box.innerHTML = s.join("");
  }

  /* ---------- ① 시차: 지금 진행 타임라인 ---------- */
  function renderProgChart() {
    var box = $("gbProgChart");
    var W = state.progW;
    if (!box || !W || !C) return;
    var p = progress();
    var narrow = W < 560;
    var H = narrow ? 138 : 150;
    var pad = { l: 16, r: 16 };
    var inner = W - pad.l - pad.r;
    var ty = narrow ? 90 : 98;
    var th = narrow ? 14 : 16;
    var s = [];

    function X(v) { return pad.l + Math.min(1, Math.max(0, v / LAG_MAX)) * inner; }
    function anchor(x, w) {
      /* 라벨이 그림 밖으로 나가지 않게 정렬만 바꾼다 */
      if (x - w / 2 < 4) return ["start", x];
      if (x + w / 2 > W - 4) return ["end", x];
      return ["middle", x];
    }
    function label(txt, x, y, size, color, weight) {
      var a = anchor(x, C.measure(txt, size, weight || 700));
      return '<text x="' + a[1].toFixed(1) + '" y="' + y + '" font-size="' + size + '" font-weight="' + (weight || 700) +
        '" text-anchor="' + a[0] + '" style="fill:' + color + '">' + C.esc(txt) + '</text>';
    }

    s.push('<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + C.esc(TX.progAria) + '">');

    /* 트랙 */
    s.push('<rect x="' + pad.l + '" y="' + (ty - th / 2) + '" width="' + inner + '" height="' + th +
      '" rx="' + (th / 2) + '" fill="#0b1220" stroke="#1e2a3f" stroke-width="1"/>');

    /* 경과 구간 */
    var nx = X(p.days);
    var fw = Math.max(th, nx - pad.l);
    s.push('<rect x="' + pad.l + '" y="' + (ty - th / 2) + '" width="' + fw.toFixed(1) + '" height="' + th +
      '" rx="' + (th / 2) + '" fill="#38bdf8" opacity="0.5"/>');

    /* 눈금 */
    [0, 300, 600, 900].forEach(function (v) {
      var x = X(v);
      s.push('<line x1="' + x.toFixed(1) + '" y1="' + (ty + th / 2) + '" x2="' + x.toFixed(1) + '" y2="' + (ty + th / 2 + 5) +
        '" stroke="#2c3d5a" stroke-width="1"/>');
      s.push('<text x="' + x.toFixed(1) + '" y="' + (ty + th / 2 + 18) + '" font-size="9.5" text-anchor="middle" style="fill:#6b7c93">' + v + '</text>');
    });

    /* 중간값 기준선 */
    var mx = X(MEDIAN);
    s.push('<line x1="' + mx.toFixed(1) + '" y1="' + (ty - th / 2 - 9) + '" x2="' + mx.toFixed(1) + '" y2="' + (ty + th / 2 + 9) +
      '" stroke="#f7931a" stroke-width="1.6" stroke-dasharray="5 4"/>');
    s.push(label(TX.progMedian.replace("{d}", int(MEDIAN)), mx, ty - th / 2 - 15, narrow ? 10 : 10.5, "#f7931a"));

    /* 지금 마커 */
    s.push('<line x1="' + nx.toFixed(1) + '" y1="20" x2="' + nx.toFixed(1) + '" y2="' + (ty - th / 2 - 2) +
      '" stroke="rgba(56,189,248,0.55)" stroke-width="1" stroke-dasharray="3 3"/>');
    s.push(label(p.crossed ? TX.progNowNew : TX.progNow.replace("{d}", int(p.days)), nx, 14, narrow ? 10.5 : 11.5, "#7dd3fc"));
    s.push('<circle cx="' + nx.toFixed(1) + '" cy="' + ty + '" r="' + (narrow ? 6.5 : 7.5) +
      '" fill="#38bdf8" stroke="#080b12" stroke-width="2"/>');

    s.push("</svg>");
    box.innerHTML = s.join("");
  }

  /* ---------- ① 시차: 진행 수치·금/BTC 현재값 ---------- */
  function renderProgFacts() {
    var p = progress();
    var line = TX.progLine.replace("{d}", int(p.days)).replace("{m}", int(MEDIAN))
      .replace("{p}", isNum(p.pct) ? Math.round(p.pct * 100) : "—");
    if (p.crossed) line = TX.progCrossed;
    else if (p.left >= 0) line += TX.progLeft.replace("{r}", int(p.left)).replace("{x}", (p.left / MONTH).toFixed(1));
    else line += TX.progOver.replace("{r}", int(-p.left));
    setText("gbProgLine", line);

    setText("gbProgGold", usd(state.gold));
    var gv = state.gold / GOLD_HIGH.usd - 1;
    setText("gbProgGoldSub", isNum(gv) ? TX.goldVsHigh.replace("{p}", (gv > 0 ? "+" : "") + (gv * 100).toFixed(1) + "%") : "—");

    setText("gbProgBtc", usd(state.btc));
    var bv = state.ath > 0 ? state.btc / state.ath - 1 : NaN;
    setText("gbProgBtcSub", isNum(bv) ? TX.goldVsHigh.replace("{p}", (bv > 0 ? "+" : "") + (bv * 100).toFixed(1) + "%") : "—");
  }

  /* ---------- ② 차트 ---------- */
  function renderChart() {
    var W = state.chartW;
    if (!W || !C) return;
    var narrow = W < 560;
    var H = narrow ? 232 : 296;
    var pad = { l: narrow ? 26 : 34, r: narrow ? 8 : 12, t: 30, b: 32 };
    var now = ratioNow();
    var target = isNum(state.ratio) ? state.ratio : 0;
    var bars = PEAKS.concat([{ label: TX.nowBar, ratio: isNum(now) ? now : 0, isNow: true }]);
    var top = Math.max.apply(null, bars.map(function (b) { return b.ratio; }).concat([target, 10]));
    var maxV = top * 1.18;

    function Y(v) { return pad.t + (1 - v / maxV) * (H - pad.t - pad.b); }

    var inner = W - pad.l - pad.r;
    var slot = inner / bars.length;
    var bw = Math.min(narrow ? 30 : 44, slot * 0.5);
    var s = [];

    s.push('<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + C.esc(TX.aria) + '">');

    /* 가로 눈금 + 단위 */
    C.ticksFromZero(maxV, 4).forEach(function (v) {
      if (v <= 0 || v > maxV) return;
      var y = Y(v);
      s.push('<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) +
        '" stroke="#1a2436" stroke-width="1"/>');
      s.push('<text x="' + (pad.l - 6) + '" y="' + (y + 3.5).toFixed(1) + '" font-size="10" text-anchor="end">' + v + '</text>');
    });
    s.push('<text x="' + (pad.l - 6) + '" y="' + (pad.t - 13) + '" font-size="9.5" text-anchor="end" style="fill:#6b7c93">oz</text>');

    /* 막대 */
    var tops = [];
    var base = Y(0);
    bars.forEach(function (b, i) {
      var cx = pad.l + slot * (i + 0.5);
      var y = Y(b.ratio);
      var color = b.isNow ? "#38bdf8" : "#f7931a";
      var labelColor = b.isNow ? "#7dd3fc" : "#ffc983";
      s.push('<rect x="' + (cx - bw / 2).toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + bw.toFixed(1) +
        '" height="' + Math.max(0, base - y).toFixed(1) + '" rx="5" fill="' + color + '" opacity="' + (b.isNow ? "0.95" : "0.7") + '"/>');
      s.push('<text x="' + cx.toFixed(1) + '" y="' + (y - 7).toFixed(1) + '" font-size="' + (narrow ? 10.5 : 12) +
        '" font-weight="700" text-anchor="middle" style="fill:' + labelColor + '">' + b.ratio.toFixed(1) + '</text>');
      s.push('<text x="' + cx.toFixed(1) + '" y="' + (H - pad.b + 16) + '" font-size="' + (narrow ? 10 : 11) +
        '" text-anchor="middle">' + C.esc(b.label) + '</text>');
      tops.push([cx, y]);
    });

    /* 고점 궤적(점선) */
    if (tops.length > 1) {
      var d = tops.map(function (p, i) { return (i ? " L" : "M") + p[0].toFixed(1) + " " + p[1].toFixed(1); }).join("");
      s.push('<path d="' + d + '" fill="none" stroke="#f7931a" stroke-width="1.4" stroke-dasharray="3 4" opacity="0.45"/>');
    }

    /* 목표 비율 기준선 */
    if (target > 0) {
      var ty2 = Y(target);
      s.push('<line x1="' + pad.l + '" y1="' + ty2.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + ty2.toFixed(1) +
        '" stroke="#f5c451" stroke-width="1.4" stroke-dasharray="6 5" opacity="0.9"/>');
      s.push('<text x="' + (W - pad.r) + '" y="' + (ty2 - 6).toFixed(1) + '" font-size="10.5" text-anchor="end" style="fill:#f5c451">' +
        C.esc(TX.targetLine.replace("{n}", fmtRatio(target))) + '</text>');
    }

    s.push("</svg>");
    host.innerHTML = s.join("");
  }

  function renderLegend() {
    var lg = $("gbLegend");
    if (!lg || !C) return;
    lg.innerHTML = '<span class="lg"><i style="background:#f7931a;opacity:.7"></i>' + C.esc(TX.legendPeak) + "</span>" +
      '<span class="lg"><i style="background:#38bdf8"></i>' + C.esc(TX.legendNow) + "</span>" +
      '<span class="lg"><i style="border-top:2px dashed #f5c451;width:14px;height:0;border-radius:0;background:transparent"></i>' +
      C.esc(TX.legendTarget) + "</span>";
  }

  /* ---------- 전체 다시 그리기 ---------- */
  function renderAll() {
    renderLagStats();
    renderLagList();
    renderLagChart();
    renderProgChart();
    renderProgFacts();
    renderNow();
    renderTarget();
    renderShare();
    renderChart();
  }

  /* ---------- 금 시세 조회 ---------- */
  function loadGold() {
    if (!window.fetch) return;
    var url = "https://api.coingecko.com/api/v3/simple/price?ids=pax-gold,tether-gold&vs_currencies=usd&include_last_updated_at=true";
    var ctrl = window.AbortController ? new AbortController() : null;
    var timer = ctrl ? setTimeout(function () { ctrl.abort(); }, 9000) : null;
    var opts = { headers: { accept: "application/json" }, cache: "no-store" };
    if (ctrl) opts.signal = ctrl.signal;
    fetch(url, opts)
      .then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
      .then(function (j) {
        var p = j && (j["pax-gold"] || j["tether-gold"]);
        var v = p && p.usd;
        if (!isNum(v) || v <= 0) throw new Error("no gold quote");
        /* 사용자가 직접 고친 값은 실시간 값이 와도 덮어쓰지 않는다. */
        if (state.goldStatus === "manual") return;
        state.gold = Math.round(v * 100) / 100;
        state.goldAt = p.last_updated_at || null;
        state.goldStatus = "live";
        paintGold(true);
        renderAll();
      })
      .catch(function () { /* 기준값 유지 */ })
      .finally(function () { if (timer) clearTimeout(timer); });
  }

  /* ---------- 비트코인 시세(btc-data.js) 반영 ---------- */
  function syncBtc() {
    var d = (D && D.state && D.state.data) || {};
    if (isNum(d.usd) && d.usd > 0) state.btc = d.usd;
    if (isNum(d.athUsd) && d.athUsd > 0) state.ath = d.athUsd;
    if (isNum(d.marketCapUsd) && d.marketCapUsd > 0 && isNum(d.usd) && d.usd > 0) {
      var supply = d.marketCapUsd / d.usd;
      if (supply > 18e6 && supply < 21.5e6) state.supply = supply;
    }
    renderAll();
  }

  /* ---------- 연결 ---------- */
  var initial = (D && D.state && D.state.data) || {};
  if (isNum(initial.usd) && initial.usd > 0) state.btc = initial.usd;
  if (isNum(initial.athUsd) && initial.athUsd > 0) state.ath = initial.athUsd;

  /* 금 가격 직접 입력 */
  var goldInput = $("gbGoldOz");
  on(goldInput, "input", function () {
    var v = num(goldInput.value, NaN);
    if (!isNum(v) || v <= 0) return;
    state.gold = v;
    state.goldStatus = "manual";
    paintGold(false);
    renderAll();
  });
  on(goldInput, "blur", function () {
    var v = num(goldInput.value, NaN);
    if (!isNum(v) || v <= 0) {
      state.gold = FALLBACK_GOLD;
      state.goldStatus = "ref";
      paintGold(true);
      renderAll();
      return;
    }
    state.gold = v;
  });

  /* 목표 비율 */
  document.addEventListener("change", function (e) {
    var t = e.target;
    if (!t || t.name !== "gbRatio") return;
    var custom = t.value === "custom";
    var box = $("gbRatioCustom");
    if (box) {
      box.hidden = !custom;
      if (custom) {
        if (!num(box.value, NaN)) box.value = String(state.ratio);
        box.focus();
        box.select && box.select();
      }
    }
    if (custom) {
      var v = num(box ? box.value : "", NaN);
      if (isNum(v) && v > 0) state.ratio = v;
    } else {
      var n = parseFloat(t.value);
      if (isNum(n) && n > 0) state.ratio = n;
    }
    renderTarget();
    renderChart();
  });
  on($("gbRatioCustom"), "input", function (e) {
    var v = num(e.target.value, NaN);
    if (!isNum(v) || v <= 0) return;
    state.ratio = v;
    renderTarget();
    renderChart();
  });

  /* 목표 점유율 */
  var presets = $("gbSharePresets");
  on(presets, "click", function (e) {
    var btn = e.target && e.target.closest ? e.target.closest(".gb-chip") : null;
    if (!btn || !presets.contains(btn)) return;
    var v = parseFloat(btn.getAttribute("data-share"));
    if (!isNum(v) || v <= 0) return;
    state.share = v;
    var box = $("gbShareCustom");
    if (box) box.value = "";
    renderShare();
  });
  on($("gbShareCustom"), "input", function (e) {
    var v = num(e.target.value, NaN);
    if (!isNum(v) || v <= 0 || v > 500) return;
    state.share = v;
    renderShare();
  });

  /* ---------- 시작 ---------- */
  renderLegend();
  paintGold(true);
  renderAll();
  if (C) {
    C.watch(host, function (w) {
      state.chartW = w;
      renderChart();
    });
    C.watch($("gbLagChart"), function (w) {
      state.lagW = w;
      renderLagChart();
    });
    C.watch($("gbProgChart"), function (w) {
      state.progW = w;
      renderProgChart();
    });
  }
  if (D && D.on) D.on(syncBtc);
  loadGold();
})();
