/* ==========================================================================
   gold-btc.js — 금 × 비트코인 관계로 보는 고점 예측 (#gold-btc)
   ① 금 선행 → 비트코인 후행: 지금 상황(경과일·중간값 대비·현재 금/BTC)을 맨 위에 두고,
      사이클별 금 가격 곡선과 비트코인 가격 곡선을 같은 시간축에 겹쳐 그린 차트에
      두 고점 사이의 시차를 직접 표시한다.
   ② BTC/Gold 비율(온스): 사이클 고점 궤적 + 목표 비율 → 예상 고점 가격
   ③ 금 시가총액 대비 비트코인 점유율: 목표 점유율 → 예상 가격·상승 배수
   · 과거 가격: assets/data/gold-btc-cycles.json
       금 = COMEX 금 선물(GC=F) 일별 종가, 비트코인 = 주요 거래소 평균 일별 가격 (주 단위 표본)
   · 금 현재값: CoinGecko PAX Gold(실패 시 Tether Gold) 공개 API → 실패하면 기준값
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
  var LANG = "en";

    /* @@GB-TX@@ */
  var TX = {
    badgeLive: "En vivo",
    badgeRef: "Datos de referencia",
    badgeManual: "Manual",
    srcLive: "Cotización en vivo de PAX Gold en CoinGecko · {t}. Edítala si quieres.",
    srcRef: "Sin cotización en vivo, así que se usa el último valor comprobado {p} (2026.12.10). Edítalo si quieres.",
    srcManual: "Calculado con el precio del oro que introdujiste. Recarga para probar la cotización en vivo otra vez.",
    nowBar: "Ahora",
    legendPeak: "Techos pasados",
    legendNow: "Ahora",
    legendTarget: "Ratio objetivo",
    targetLine: "Objetivo {n} oz",
    aria: "Gráfico de barras del ratio BTC/oro en los techos de 2017, 2021 y 2025 y ahora, en onzas",
    hintBelow: "El ratio ahora es el {p}% del techo de noviembre de 2021 (36.3 oz).",
    hintBelow2017: "El ratio ahora es incluso menor que en el techo de 2017 (15.6 oz).",
    hintAbove: "El ratio ahora supera el techo de 36.3 oz de noviembre de 2021: más caro frente al oro que en cualquier techo pasado.",
    vsNow: "{p} frente a ahora",
    vsAth: "{p} frente al máximo histórico de {n}",
    goldWord: "oro",
    shareHint: "Incluso en los techos pasados Bitcoin representaba un 9-10% del valor de mercado del oro (un 10% en nov 2021, un 9% en oct 2025). Ahora es el {p}% de eso.",
    shareVsNow: "{x} el precio actual de {n}",
    formula: "Ratio = {btc} ÷ {gold} = {r} oz",
    supplyUnit: "M",
    lagDays: "{d} días",
    lagMonths: "unos {m} meses",
    lagUnderMonth: "menos de un mes",
    lagGold: "Oro {d}",
    progPct: "{p}% de la mediana",
    goldVsHigh: "{p} frente al récord",
    nowHead: "<b>{d} días</b> desde el récord del oro <b>{g}</b> ({gd}): <b>{p}%</b> del desfase mediano pasado de <b>{m} días</b> (unos {mo} meses), faltan <b>{r} días</b>",
    nowHeadOver: "<b>{d} días</b> desde el récord del oro <b>{g}</b> ({gd}): <b>{r} días</b> por encima del desfase mediano pasado de <b>{m} días</b>",
    nowHeadNew: "El oro está hoy por encima de su récord, así que hoy se usa como día 0.",
    progMedianMark: "mediana {d} días",
    cycleHead: "Precios del oro y de Bitcoin, cada ciclo superpuesto",
    legendGold: "Precio del oro",
    legendBtc: "Precio de Bitcoin",
    legendLag: "Desfase",
    tabNow: "ahora",
    cycleAria: "Curvas de precio del oro y de Bitcoin del ciclo {cy}: máximo del oro {gd}, máximo de Bitcoin {bd}, un desfase de {d} días",
    cycleLine: "<b>{cy}</b> · máximo del oro {gd} {gp} → máximo de Bitcoin {bd} {bp} · <b>desfase {d} días</b> (unos {mo} meses)",
    cycleLineNow: "<b>{cy}</b> · máximo del oro {gd} {gp} → máximo de Bitcoin {bd} {bp} · <b>desfase {d} días</b> · <b>+{e} días</b> desde el récord del oro ({ah})",
    goldPeak: "Máximo del oro {p}",
    btcPeak: "Máximo de BTC {p}",
    goldHigh: "Récord {d}",
    bandDays: "{d} días",
    bandLong: "{d} días · unos {m} meses",
    bandBoth: "Oro {g} → BTC {b} · {d} días",
    nowMark: "ahora {d} días",
    projMark: "mediana {d} días → {date}",
    axisGold: "Oro $",
    axisBtc: "BTC $",
    noData: "No se pudieron cargar los datos de precio. Recarga la página."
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

  /* 금의 가장 최근 사상 최고(종가) — ① 진행 막대의 기준일 */
  var GOLD_HIGH = { d: "2026-01-29", usd: 5478 };
  var MONTH = 30.44;        /* 평균 한 달(일) */
  var DAY = 86400000;

  /* 데이터를 불러오기 전에도 화면이 비지 않도록 하는 기본값 — gold-btc-cycles.json과 같은 값 */
  var FALLBACK_CYCLES = [
    { id: "c2011", label: "2011–13", from: "2011-01-03", to: "2014-04-30", open: false,
      gp: { d: "2011-09-06", usd: 1870 }, bp: { d: "2013-12-04", usd: 1050 }, days: 820 },
    { id: "c2016", label: "2016–17", from: "2015-07-06", to: "2018-04-17", open: false,
      gp: { d: "2016-07-06", usd: 1365 }, bp: { d: "2017-12-17", usd: 19280 }, days: 529 },
    { id: "c2020", label: "2020–21", from: "2019-08-06", to: "2022-03-10", open: false,
      gp: { d: "2020-08-06", usd: 2069 }, bp: { d: "2021-11-10", usd: 66954 }, days: 461 },
    { id: "c2024", label: "2024–26", from: "2024-01-02", to: null, open: true,
      gp: { d: "2025-10-03", usd: 3909 }, bp: { d: "2025-10-06", usd: 123519 }, days: 3 }
  ];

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
    cycW: 0,
    cycle: -1,                  /* 열려 있는 사이클(기본: 지금 진행 중인 마지막 사이클) */
    ready: false,
    failed: false
  };

  var CYCLES = FALLBACK_CYCLES.slice();
  var SERIES = { gold: [], btc: [] };
  var MEDIAN = 0;

  /* ---------- 도우미 ---------- */
  function $(id) { return document.getElementById(id); }
  function setText(id, t) { var el = $(id); if (el) el.textContent = t; }
  function setHtml(id, h) { var el = $(id); if (el) el.innerHTML = h; }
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
  function axisMoney(v) {
    if (!isFinite(v)) return "";
    var a = Math.abs(v);
    if (a < 0.005) return "$0";
    if (a >= 10000) return "$" + Math.round(v / 1000) + "K";
    if (a >= 1000) return "$" + Math.round(v).toLocaleString("en-US");
    if (a >= 100) return "$" + Math.round(v);
    if (a >= 10) return "$" + v.toFixed(0);
    return "$" + v.toFixed(2);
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
    var rate = window.FX && window.FX.get ? window.FX.get().rate : 1326;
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
  function dayDiff(a, b) { return Math.round((utc(b) - utc(a)) / DAY); }
  function dateDots(s) {
    var p = String(s).split("-");
    return p[0] + "." + pad2(+p[1]) + "." + pad2(+p[2]);
  }
  function msToDay(ms) {
    var d = new Date(ms);
    return d.getUTCFullYear() + "-" + pad2(d.getUTCMonth() + 1) + "-" + pad2(d.getUTCDate());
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

  function refreshMedian() {
    MEDIAN = median(CYCLES.map(function (c) { return c.days; }));
    if (!isNum(MEDIAN) || MEDIAN <= 0) MEDIAN = 495;
  }
  refreshMedian();
  if (state.cycle < 0) state.cycle = CYCLES.length - 1;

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

  /* ==========================================================================
     ① 지금 상황 — 맨 위 요약
     ========================================================================== */
  function renderHero() {
    var p = progress();

    var head;
    if (p.crossed) {
      head = TX.nowHeadNew;
    } else if (p.left >= 0) {
      head = TX.nowHead
        .replace("{g}", usd(GOLD_HIGH.usd)).replace("{gd}", dateDots(GOLD_HIGH.d))
        .replace("{d}", int(p.days)).replace("{m}", int(MEDIAN))
        .replace("{mo}", (MEDIAN / MONTH).toFixed(1))
        .replace("{p}", isNum(p.pct) ? Math.round(p.pct * 100) : "—")
        .replace("{r}", int(p.left));
    } else {
      head = TX.nowHeadOver
        .replace("{g}", usd(GOLD_HIGH.usd)).replace("{gd}", dateDots(GOLD_HIGH.d))
        .replace("{d}", int(p.days)).replace("{m}", int(MEDIAN)).replace("{r}", int(-p.left));
    }
    setHtml("gbNowHead", head);

    var pct = isNum(p.pct) ? Math.min(1, Math.max(0, p.pct)) : 0;
    var bar = $("gbProgBar");
    if (bar) bar.style.width = (pct * 100).toFixed(1) + "%";
    var dot = $("gbProgDot");
    if (dot) dot.style.left = "calc(" + (pct * 100).toFixed(1) + "% - 6px)";
    setText("gbProgMedianMark", TX.progMedianMark.replace("{d}", int(MEDIAN)));

    setText("gbProgGold", usd(state.gold));
    var gv = state.gold / GOLD_HIGH.usd - 1;
    setText("gbProgGoldSub", isNum(gv) ? TX.goldVsHigh.replace("{p}", (gv > 0 ? "+" : "") + (gv * 100).toFixed(1) + "%") : "—");

    setText("gbProgBtc", usd(state.btc));
    var bv = state.ath > 0 ? state.btc / state.ath - 1 : NaN;
    setText("gbProgBtcSub", isNum(bv) ? TX.goldVsHigh.replace("{p}", (bv > 0 ? "+" : "") + (bv * 100).toFixed(1) + "%") : "—");
  }

  /* ---------- ① 사이클 탭 ---------- */
  function renderTabs() {
    var wrap = $("gbCycleTabs");
    if (!wrap) return;
    var labels = wrap.querySelectorAll("label");
    for (var i = 0; i < labels.length; i++) {
      var input = labels[i].querySelector("input");
      var span = labels[i].querySelector("span");
      var c = CYCLES[i];
      if (!input || !span || !c) continue;
      span.textContent = c.label + " · " + (c.open ? TX.tabNow : TX.lagDays.replace("{d}", int(c.days)));
      input.checked = i === state.cycle;
      input.setAttribute("aria-label", c.label + " " + TX.lagDays.replace("{d}", int(c.days)));
    }
  }

  function renderLagList() {
    var el = $("gbLagList");
    if (!el) return;
    var esc = C ? C.esc : function (s) { return String(s); };
    el.innerHTML = CYCLES.map(function (c) {
      return '<li><span class="cy">' + esc(c.label) + '</span>' +
        '<span class="dt">' + esc(TX.lagGold.replace("{d}", dateDots(c.gp.d))) + " " + usd(c.gp.usd) +
        "<em>→ BTC " + dateDots(c.bp.d) + " " + usd(c.bp.usd) + "</em></span>" +
        "<b>" + esc(TX.lagDays.replace("{d}", int(c.days))) +
        "<small>" + esc(monthsOf(c.days)) + "</small></b></li>";
    }).join("");
  }

  function renderCycleLine() {
    var c = CYCLES[state.cycle];
    if (!c) return;
    var esc = C ? C.esc : function (s) { return String(s); };
    var txt = TX.cycleLine
      .replace("{cy}", c.label)
      .replace("{gd}", dateDots(c.gp.d)).replace("{gp}", usd(c.gp.usd))
      .replace("{bd}", dateDots(c.bp.d)).replace("{bp}", usd(c.bp.usd))
      .replace("{d}", int(c.days)).replace("{mo}", (c.days / MONTH).toFixed(1));
    if (c.open) {
      var p = progress();
      txt = TX.cycleLineNow
        .replace("{cy}", c.label)
        .replace("{gd}", dateDots(c.gp.d)).replace("{gp}", usd(c.gp.usd))
        .replace("{bd}", dateDots(c.bp.d)).replace("{bp}", usd(c.bp.usd))
        .replace("{d}", int(c.days)).replace("{mo}", (c.days / MONTH).toFixed(1))
        .replace("{ah}", dateDots(GOLD_HIGH.d)).replace("{e}", int(p.days));
    }
    setHtml("gbCycleLine", txt);
    var el = $("gbCycleLine");
    if (el && c.open) el.className = "gb-cycle-line is-now";
    else if (el) el.className = "gb-cycle-line";
  }

  function renderLegend() {
    var lg = $("gbCycleLegend");
    if (!lg) return;
    var esc = C ? C.esc : function (s) { return String(s); };
    lg.innerHTML =
      '<span class="lg"><i style="background:#f5c451"></i>' + esc(TX.legendGold) + "</span>" +
      '<span class="lg"><i style="background:#38bdf8"></i>' + esc(TX.legendBtc) + "</span>" +
      '<span class="lg"><i style="background:rgba(245,196,81,.22);box-shadow:inset 0 0 0 1px rgba(245,196,81,.55)"></i>' +
      esc(TX.legendLag) + "</span>";
  }

  /* ---------- ① 사이클별 금·비트코인 가격 겹쳐보기 ---------- */
  function sliceSeries(rows, from, to) {
    var out = [];
    for (var i = 0; i < rows.length; i++) {
      var d = rows[i][0];
      if (d >= from && d <= to) out.push([d, rows[i][1]]);
    }
    return out;
  }

  function rangeOf(rows) {
    var lo = Infinity, hi = -Infinity, i, v;
    for (i = 0; i < rows.length; i++) {
      v = rows[i][1];
      if (!isNum(v)) continue;
      if (v < lo) lo = v;
      if (v > hi) hi = v;
    }
    if (!isFinite(lo) || !isFinite(hi)) return [0, 1];
    if (hi === lo) hi = lo * 1.1 + 1;
    var padv = (hi - lo) * 0.14;
    return [Math.max(0, lo - padv), hi + padv];
  }

  function renderCycleChart() {
    var box = $("gbCycleChart");
    var W = state.cycW;
    if (!box) return;
    if (!W || !C) return;
    var c = CYCLES[state.cycle];
    if (!c) return;
    if (!SERIES.gold.length || !SERIES.btc.length) {
      if (state.failed) box.innerHTML = '<p class="small muted">' + C.esc(TX.noData) + "</p>";
      return;
    }

    var narrow = W < 560;
    var H = narrow ? 258 : 326;
    var pad = { l: narrow ? 42 : 50, r: narrow ? 44 : 56, t: narrow ? 42 : 46, b: narrow ? 40 : 42 };
    var plotR = W - pad.r;
    var plotB = H - pad.b;
    var today = todayStr();
    var dataTo = c.open ? today : c.to;
    var x0 = utc(c.from);
    var x1 = utc(dataTo);
    var projMs = utc(GOLD_HIGH.d) + MEDIAN * DAY;
    if (c.open) x1 = Math.max(x1, projMs + 30 * DAY);
    if (x1 <= x0) x1 = x0 + 30 * DAY;

    function X(ms) { return pad.l + (ms - x0) / (x1 - x0) * (plotR - pad.l); }
    function XD(d) { return X(utc(d)); }

    var gold = sliceSeries(SERIES.gold, c.from, dataTo);
    var btc = sliceSeries(SERIES.btc, c.from, dataTo);
    if (c.open) {
      if (gold.length && gold[gold.length - 1][0] === today) gold[gold.length - 1] = [today, state.gold];
      else gold.push([today, state.gold]);
      if (btc.length && btc[btc.length - 1][0] === today) btc[btc.length - 1] = [today, state.btc];
      else btc.push([today, state.btc]);
    }

    var gR = rangeOf(gold), bR = rangeOf(btc);
    function YG(v) { return pad.t + (1 - (v - gR[0]) / (gR[1] - gR[0])) * (plotB - pad.t); }
    function YB(v) { return pad.t + (1 - (v - bR[0]) / (bR[1] - bR[0])) * (plotB - pad.t); }

    var s = [];
    var fs = narrow ? 9 : 10;          /* 축 눈금 */
    var ml = narrow ? 9.5 : 10.5;      /* 마커 라벨 */

    s.push('<svg viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="' +
      C.esc(TX.cycleAria.replace("{cy}", c.label).replace("{gd}", dateDots(c.gp.d))
        .replace("{bd}", dateDots(c.bp.d)).replace("{d}", int(c.days))) + '">');

    /* 아직 오지 않은 구간(지금 이후) — 진행 중인 사이클에만 */
    if (c.open) {
      var xNow = X(utc(today));
      s.push('<rect x="' + xNow.toFixed(1) + '" y="' + pad.t + '" width="' + Math.max(0, plotR - xNow).toFixed(1) +
        '" height="' + (plotB - pad.t) + '" fill="#0b1220" opacity="0.55"/>');
    }

    /* 눈금 값 계산 — 목표 개수에 가장 가까운 보기 좋은 간격을 고른다 */
    function niceTicks(range, target) {
      var out = [];
      var span = range[1] - range[0];
      if (!(span > 0)) return out;
      var mag = Math.pow(10, Math.floor(Math.log10(span / target)));
      var cands = [1, 2, 2.5, 5, 10].map(function (m) { return m * mag; });
      var step = cands[cands.length - 1];
      for (var i = 0; i < cands.length; i++) {
        var n = Math.floor(range[1] / cands[i]) - Math.ceil(range[0] / cands[i]) + 1;
        if (n >= 3 && n <= 6) { step = cands[i]; break; }
      }
      for (var v = Math.ceil(range[0] / step) * step; v <= range[1] + 1e-9; v += step) out.push(v);
      return out;
    }

    /* 가로 눈금 — 왼쪽 눈금선은 금 기준, 오른쪽 라벨은 비트코인 기준 */
    niceTicks(gR, narrow ? 3 : 4).forEach(function (v) {
      var y = YG(v);
      s.push('<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + plotR + '" y2="' + y.toFixed(1) +
        '" stroke="#1a2436" stroke-width="1"/>');
      s.push('<text x="' + (pad.l - 6) + '" y="' + (y + 3.2).toFixed(1) + '" font-size="' + fs +
        '" text-anchor="end" style="fill:#d8ab45">' + C.esc(axisMoney(v)) + "</text>");
    });
    niceTicks(bR, narrow ? 3 : 4).forEach(function (v) {
      var y = YB(v);
      s.push('<text x="' + (plotR + 6) + '" y="' + (y + 3.2).toFixed(1) + '" font-size="' + fs +
        '" text-anchor="start" style="fill:#5fa8d3">' + C.esc(axisMoney(v)) + "</text>");
    });

    /* 축 이름 — 좁은 화면에서는 범례로 충분하므로 생략 */
    if (!narrow) {
      s.push('<text x="' + (pad.l - 6) + '" y="' + (pad.t - 12) + '" font-size="' + fs + '" text-anchor="end" style="fill:#d8ab45">' +
        C.esc(TX.axisGold) + "</text>");
      s.push('<text x="' + (plotR + 6) + '" y="' + (pad.t - 12) + '" font-size="' + fs + '" text-anchor="start" style="fill:#5fa8d3">' +
        C.esc(TX.axisBtc) + "</text>");
    }

    /* x축 — 연 단위 눈금 */
    var ticksX = [];
    var yStart = new Date(x0).getUTCFullYear();
    for (var yy = yStart; yy <= yStart + 30; yy++) {
      var ms = Date.UTC(yy, 0, 1);
      if (ms < x0 || ms > x1) continue;
      if (ms - x0 < (x1 - x0) * 0.06) continue;
      if (x1 - ms < (x1 - x0) * 0.04) continue;
      if (c.open && ms > utc(today)) continue;
      ticksX.push(ms);
    }
    ticksX.forEach(function (ms) {
      var x = X(ms);
      s.push('<line x1="' + x.toFixed(1) + '" y1="' + plotB + '" x2="' + x.toFixed(1) + '" y2="' + (plotB + 4) +
        '" stroke="#2c3d5a" stroke-width="1"/>');
      s.push('<text x="' + x.toFixed(1) + '" y="' + (plotB + 16) + '" font-size="' + fs +
        '" text-anchor="middle" style="fill:#6b7c93">' + new Date(ms).getUTCFullYear() + "</text>");
    });

    /* 시차 구간 — 금 고점과 비트코인 고점 사이 */
    var xG = XD(c.gp.d), xB = XD(c.bp.d);
    var lo = Math.min(xG, xB), hi = Math.max(xG, xB);
    s.push('<rect x="' + lo.toFixed(1) + '" y="' + pad.t + '" width="' + Math.max(1.2, hi - lo).toFixed(1) +
      '" height="' + (plotB - pad.t) + '" fill="rgba(245,196,81,0.12)"/>');
    s.push('<line x1="' + xG.toFixed(1) + '" y1="' + pad.t + '" x2="' + xG.toFixed(1) + '" y2="' + plotB +
      '" stroke="rgba(245,196,81,0.45)" stroke-width="1" stroke-dasharray="3 3"/>');
    s.push('<line x1="' + xB.toFixed(1) + '" y1="' + pad.t + '" x2="' + xB.toFixed(1) + '" y2="' + plotB +
      '" stroke="rgba(56,189,248,0.45)" stroke-width="1" stroke-dasharray="3 3"/>');

    /* 곡선 */
    function path(rows, toY) {
      var d = "";
      for (var i = 0; i < rows.length; i++) {
        d += (i ? " L" : "M") + XD(rows[i][0]).toFixed(1) + " " + toY(rows[i][1]).toFixed(1);
      }
      return d;
    }
    s.push('<path d="' + path(btc, YB) + '" fill="none" stroke="#38bdf8" stroke-width="' + (narrow ? 1.7 : 2) +
      '" stroke-linejoin="round" stroke-linecap="round"/>');
    s.push('<path d="' + path(gold, YG) + '" fill="none" stroke="#f5c451" stroke-width="' + (narrow ? 1.7 : 2) +
      '" stroke-linejoin="round" stroke-linecap="round"/>');

    /* 라벨 배치 도우미 — 글자가 그림 밖으로 나가지 않게 정렬만 바꾼다 */
    function put(txt, x, y, size, color, weight, anchor, bounds) {
      var w = C.measure(txt, size, weight || 700);
      var loX = bounds ? bounds.l : 3;
      var hiX = bounds ? bounds.r : W - 3;
      var a = anchor || "middle";
      if (a === "middle") {
        if (x - w / 2 < loX) { a = "start"; x = loX; }
        else if (x + w / 2 > hiX) { a = "end"; x = hiX; }
      } else if (a === "start" && x + w > hiX) {
        a = "end"; x = hiX;
      } else if (a === "end" && x - w < loX) {
        a = "start"; x = loX;
      }
      s.push('<text x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" font-size="' + size +
        '" font-weight="' + (weight || 700) + '" text-anchor="' + a + '" style="fill:' + color + '">' +
        C.esc(txt) + "</text>");
      return w;
    }
    var inner = { l: pad.l + 2, r: plotR - 2 };

    /* 고점 마커 */
    var gy = YG(c.gp.usd), by = YB(c.bp.usd);
    s.push('<circle cx="' + xG.toFixed(1) + '" cy="' + gy.toFixed(1) + '" r="' + (narrow ? 4 : 4.6) +
      '" fill="#f5c451" stroke="#0b1220" stroke-width="1.6"/>');
    s.push('<circle cx="' + xB.toFixed(1) + '" cy="' + by.toFixed(1) + '" r="' + (narrow ? 4 : 4.6) +
      '" fill="#38bdf8" stroke="#0b1220" stroke-width="1.6"/>');

    /* 시차 라벨 — 두 고점 사이 위쪽. 두 고점이 거의 같은 날이면(진행 중인 사이클) 가격을 한 줄에 모아 쓴다. */
    var bandTxt;
    if (c.open) {
      bandTxt = narrow ? TX.bandDays.replace("{d}", int(c.days))
        : TX.bandBoth.replace("{g}", usd(c.gp.usd)).replace("{b}", usd(c.bp.usd)).replace("{d}", int(c.days));
    } else {
      put(TX.goldPeak.replace("{p}", usd(c.gp.usd)), xG, gy - 9, ml, "#f5c451", 700, "middle", inner);
      put(TX.btcPeak.replace("{p}", usd(c.bp.usd)), xB, by - 9, ml, "#7dd3fc", 700, "middle", inner);
      bandTxt = c.days < 30 ? TX.bandDays.replace("{d}", int(c.days))
        : TX.bandLong.replace("{d}", int(c.days)).replace("{m}", (c.days / MONTH).toFixed(1));
    }
    var midX = (xG + xB) / 2;
    var bw = C.measure(bandTxt, ml, 700);
    var bx = Math.min(Math.max(midX, pad.l + bw / 2), plotR - bw / 2);
    if (hi - lo > 12) {
      s.push('<line x1="' + lo.toFixed(1) + '" y1="' + (pad.t - 7) + '" x2="' + hi.toFixed(1) + '" y2="' + (pad.t - 7) +
        '" stroke="rgba(245,196,81,0.75)" stroke-width="1.4"/>');
      s.push('<path d="M' + lo.toFixed(1) + " " + (pad.t - 7) + " l5 -3 v6 z" + '" fill="rgba(245,196,81,0.85)"/>');
      s.push('<path d="M' + hi.toFixed(1) + " " + (pad.t - 7) + " l-5 -3 v6 z" + '" fill="rgba(245,196,81,0.85)"/>');
    }
    put(bandTxt, bx, pad.t - 12, ml, "#f5c451", 700, "middle");
    /* 진행 중인 사이클: 천장(금 사상 최고), 오늘, 중간값 예상일 */
    if (c.open) {
      var highPt = nearest(gold, GOLD_HIGH.d);
      var xHigh = XD(highPt[0]);
      var highY = YG(highPt[1]);
      s.push('<circle cx="' + xHigh.toFixed(1) + '" cy="' + highY.toFixed(1) + '" r="' + (narrow ? 3.4 : 3.9) +
        '" fill="#fde68a" stroke="#0b1220" stroke-width="1.4"/>');
      if (!narrow) {
        put(TX.goldHigh.replace("{d}", dateDots(GOLD_HIGH.d)), xHigh + 7, highY - 12, ml, "#fde68a", 700, "start", { l: pad.l + 2, r: plotR - 2 });
      }

      var xNow2 = X(utc(today));
      s.push('<line x1="' + xNow2.toFixed(1) + '" y1="' + pad.t + '" x2="' + xNow2.toFixed(1) + '" y2="' + plotB +
        '" stroke="rgba(226,234,245,0.55)" stroke-width="1" stroke-dasharray="4 3"/>');
      if (!narrow) {
        var nowTxt = TX.nowMark.replace("{d}", int(progress().days));
        var nw = C.measure(nowTxt, ml, 700);
        put(nowTxt, Math.min(xNow2, plotR - nw / 2), pad.t - 12, ml, "#e2eaf5", 700, "middle");
      }

      var xProj = X(projMs);
      s.push('<line x1="' + xProj.toFixed(1) + '" y1="' + pad.t + '" x2="' + xProj.toFixed(1) + '" y2="' + plotB +
        '" stroke="rgba(148,163,184,0.7)" stroke-width="1" stroke-dasharray="5 4"/>');
      var projTxt = TX.projMark.replace("{d}", int(MEDIAN)).replace("{date}", dateDots(msToDay(projMs)));
      put(projTxt, Math.min(xProj, plotR), H - 6, fs, "#94a3b8", 700, "end");
    }

    s.push("</svg>");
    box.innerHTML = s.join("");
  }

  /* 사이클 곡선에서 특정 날짜에 가장 가까운 표본 */
  function nearest(rows, day) {
    var best = rows[0], bestD = Infinity;
    for (var i = 0; i < rows.length; i++) {
      var d = Math.abs(dayDiff(rows[i][0], day));
      if (d < bestD) { bestD = d; best = rows[i]; }
    }
    return best;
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

  function renderLegend2() {
    var lg = $("gbLegend");
    if (!lg || !C) return;
    lg.innerHTML = '<span class="lg"><i style="background:#f7931a;opacity:.7"></i>' + C.esc(TX.legendPeak) + "</span>" +
      '<span class="lg"><i style="background:#38bdf8"></i>' + C.esc(TX.legendNow) + "</span>" +
      '<span class="lg"><i style="border-top:2px dashed #f5c451;width:14px;height:0;border-radius:0;background:transparent"></i>' +
      C.esc(TX.legendTarget) + "</span>";
  }

  /* ---------- 전체 다시 그리기 ---------- */
  function renderAll() {
    renderHero();
    renderTabs();
    renderCycleChart();
    renderCycleLine();
    renderLagList();
    renderNow();
    renderTarget();
    renderShare();
    renderChart();
  }

  /* ---------- 사이클 데이터 ---------- */
  function applyData(json) {
    if (!json || !json.cycles || !json.gold || !json.btc) return;
    CYCLES = json.cycles.map(function (c) {
      return {
        id: c.id, label: c.label, from: c.from, to: c.to, open: !!c.open,
        gp: { d: c.gp.d, usd: c.gp.usd }, bp: { d: c.bp.d, usd: c.bp.usd }, days: c.days
      };
    });
    SERIES.gold = json.gold;
    SERIES.btc = json.btc;
    refreshMedian();
    if (state.cycle < 0 || state.cycle >= CYCLES.length) state.cycle = CYCLES.length - 1;
    state.ready = true;
    renderAll();
  }

  function loadCycles() {
    if (!C || !C.fetchJson) { renderAll(); return; }
    C.fetchJson(C.dataUrl("assets/data/gold-btc-cycles.json"))
      .then(applyData)
      .catch(function () { state.failed = true; renderAll(); });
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

  /* 사이클 탭 */
  var tabs = $("gbCycleTabs");
  on(tabs, "change", function (e) {
    var t = e.target;
    if (!t || t.name !== "gbCycle") return;
    var i = -1;
    for (var k = 0; k < CYCLES.length; k++) if (CYCLES[k].id === t.value) i = k;
    if (i < 0) return;
    state.cycle = i;
    renderCycleChart();
    renderCycleLine();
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
  renderLegend2();
  renderLegend();
  paintGold(true);
  renderAll();
  if (C) {
    C.watch(host, function (w) {
      state.chartW = w;
      renderChart();
    });
    C.watch($("gbCycleChart"), function (w) {
      state.cycW = w;
      renderCycleChart();
    });
  }
  if (D && D.on) D.on(syncBtc);
  loadGold();
  loadCycles();
})();
