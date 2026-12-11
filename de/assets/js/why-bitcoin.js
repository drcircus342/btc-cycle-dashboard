/* ==========================================================================
   why-bitcoin.js — the Why Bitcoin page (en/why-bitcoin.html), four sections
   01 fiat purchasing power vs a fixed bitcoin supply  (slider -> curve / bars)
   02 cash, gold, real estate and bitcoin radar chart  (five axes, asset toggles)
   03 halving steps and the convergence of issuance
   04 monthly-buying simulator                          (assets/data/cycle-metrics.json weekly closes)
   · Every chart is hand-drawn SVG with the shared BCChart helpers; no chart library.
   · Wording lives only in the TX block below. tools/build-en-js.py swaps it for English
     and writes en/assets/js/why-bitcoin.js.
   ========================================================================== */
(function () {
  "use strict";

  var C = window.BCChart;
  if (!C) return;

  var EN = true;

    /* @@WB-TX@@ */
  var TX = {
    /* shared */
    unitMan: "% von heute",
    yearUnit: "y",
    nowShort: "Jetzt",
    fail: "Die Daten konnten nicht geladen werden. Bitte neu laden.",
    srcWeekly: "Quelle: CoinMetrics Community, Wochenschlusskurse · Stand {d}",
    /* 01 purchasing power */
    cashTitle: "Kaufkraft von 1.000 $",
    cashSub: "{r} % pro Jahr · {y} Jahre",
    cashAria: "Liniendiagramm vom realen Wert von 1.000 $, der bei {r} % Inflation über {y} Jahre auf {v} % fällt",
    cashEnd: "{v}%",
    cashLoss: "−{p} % Kaufkraft",
    keepPower: "Über {r} % pro Jahr erwirtschaften",
    keepPowerSub: "nach Steuern · Annahme",
    capK: "Obergrenze des Bitcoin-Angebots",
    capV: "21 Millionen",
    capS: "bisher {v} Mio. ausgegeben ({p} %)",
    multTitle: "Wie viel mehr Angebot nach demselben Zeitraum?",
    multSub: "Angebots-Multiple nach {y} Jahren · heute = 1,0×",
    multAria: "Balkendiagramm des Angebotswachstums über {y} Jahre für Bargeld mit {r} %, Gold mit 1,7 % und Bitcoin",
    multCash: "Bargeld",
    multGold: "Gold",
    multBtc: "Bitcoin",
    multCashSub: "{r} % pro Jahr angenommen",
    multGoldSub: "~1,7 % pro Jahr geschürft (geschätzt)",
    multBtcSub: "feste Obergrenze · sinkende Ausgabe",
    multX: "{v}x",
    /* 02 radar */
    radarAria: "Radar-Diagramm, das Bargeld, Gold, Immobilien und Bitcoin in Knappheit, Mobilität, Teilbarkeit, Überprüfbarkeit und Schutz vor Beschlagnahme vergleicht",
    axScarcity: "Knappheit",
    axPortable: "Mobilität",
    axDivisible: "Teilbarkeit",
    axVerifiable: "Überprüfbarkeit",
    axSeizure: "Schutz vor Beschlagnahme",
    asCash: "Bargeld",
    asGold: "Gold",
    asRE: "Immobilien",
    asBtc: "Bitcoin",
    /* 03 halving */
    rewardTitle: "Die Blockbelohnung halbiert sich alle 4 Jahre",
    rewardSub: "Balken = Belohnung pro Block (BTC) · gestrichelt = Ausgaberate (%)",
    rewardAria: "Stufendiagramm der Blockbelohnung, die von 50 auf 0,78 BTC fällt, und der Jahresausgaberate, die von 12,5 % auf 0,2 % sinkt",
    rewardY: "BTC / Block",
    rateY: "Ausgaberate (%)",
    supplyTitle: "Die Ausgabe läuft auf 21 Millionen zu",
    supplySub: "Start 2009 · Obergrenze etwa 2140 erreicht",
    supplyAria: "Diagramm der kumulierten Bitcoin-Ausgabe ab 2009, die bis 2140 auf 21 Millionen zuläuft",
    supplyY: "Kumuliertes Angebot",
    supplyCap: "Obergrenze 21 Millionen",
    supplyNow: "{v} Mio. ausgegeben",
    supplyEnd: "2140 · {v}M",
    /* 04 simulator */
    simTitle: "Einzahlungen gegen Wert",
    simSub: "Wochenschlusskurse · {a} bis {b}",
    simAria: "Diagramm von Einzahlungen und Wert bei monatlich {m} von {a} bis {b}",
    simPrincipal: "Einzahlungen",
    simValue: "Wert",
    simPnl: "Rendite",
    simBtc: "Gehaltene Bitcoin",
    simAvg: "Durchschnittskosten",
    simLump: "Dasselbe Geld am Anfang angelegt",
    simLumpDiff: "DCA liegt um {v} vorn",
    simLumpDiffMinus: "Einmalanlage liegt um {v} vorn",
    simBuys: "Käufe",
    simBuysV: "{n}",
    simMonths: "Zeitraum",
    simMonthsV: "{n} Monate",
    simErr: "Die Kurstdaten konnten nicht geladen werden, daher kann der Simulator nicht rechnen. Bitte neu laden.",
    dca: "DCA",
    lump: "Einmalanlage"
  };
  /* @@WB-TX-END@@ */

  /* ---------------------------------------------------------------- shared */
  var LOCALE = EN ? "en-US" : "ko-KR";
  var KRW = !EN;

  function el(id) { return document.getElementById(id); }
  function txt(id, s) { var e = el(id); if (e) e.textContent = s; }
  function f(v) { return Number(v).toFixed(1); }
  function nf(v, d) {
    if (!isFinite(v)) return "—";
    return Number(v).toLocaleString(LOCALE, {
      minimumFractionDigits: d || 0,
      maximumFractionDigits: d === undefined ? 0 : d
    });
  }
  function num(v, d) {
    var n = window.BCNum ? window.BCNum.parse(v, d) : parseFloat(String(v).replace(/,/g, ""));
    return isFinite(n) ? n : d;
  }
  function clamp(v, a, b) { return Math.min(b, Math.max(a, v)); }
  function rep(s, o) {
    return String(s).replace(/\{(\w+)\}/g, function (m, k) {
      return o && o[k] !== undefined && o[k] !== null ? o[k] : m;
    });
  }

  /* Amounts: won in 억/만 units for Korean, dollars for English */
  function money(v) {
    if (!isFinite(v)) return "—";
    if (!KRW) return "$" + nf(Math.round(v));
    var a = Math.abs(v);
    if (a >= 1e8) {
      var eok = Math.floor(a / 1e8);
      var man = Math.round((a - eok * 1e8) / 1e4);
      return (v < 0 ? "-" : "") + nf(eok) + "억" + (man ? " " + nf(man) + "만" : "") + " 원";
    }
    if (a >= 1e4) return (v < 0 ? "-" : "") + nf(a / 1e4, 0) + "만 원";
    return (v < 0 ? "-" : "") + nf(a) + " 원";
  }
  function axisMoney(v) {
    var a = Math.abs(v);
    if (!KRW) {
      if (a >= 1e6) return "$" + (v / 1e6).toFixed(1) + "M";
      if (a >= 1e3) return "$" + Math.round(v / 1e3) + "K";
      return "$" + Math.round(v);
    }
    if (a >= 1e8) return (v / 1e8).toFixed(1) + "억";
    if (a >= 1e4) return Math.round(v / 1e4).toLocaleString(LOCALE) + "만";
    return Math.round(v).toLocaleString(LOCALE);
  }

  function svg(w, h, aria, inner) {
    return '<svg viewBox="0 0 ' + w + " " + h + '" width="100%" height="' + h + '" role="img" aria-label="' +
      C.esc(aria) + '" style="display:block">' + inner + "</svg>";
  }
  function grid(x1, y1, x2, y2, stroke, dash) {
    return '<line x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) +
      '" stroke="' + (stroke || "rgba(148,163,184,.14)") + '" stroke-width="1"' +
      (dash ? ' stroke-dasharray="' + dash + '"' : "") + "/>";
  }
  function label(x, y, t, o) {
    o = o || {};
    return '<text x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (o.anchor || "middle") +
      '" font-size="' + (o.size || 9.5) + '" fill="' + (o.fill || (o.muted ? "#6b7c93" : "#93a3b8")) +
      '"' + (o.weight ? ' font-weight="' + o.weight + '"' : "") + (o.opacity ? ' opacity="' + o.opacity + '"' : "") + ">" +
      C.esc(t) + "</text>";
  }
  function pathFrom(pts) {
    var d = "";
    pts.forEach(function (p, i) { d += (i ? " L" : "M") + f(p.x) + " " + f(p.y); });
    return d;
  }
  function fillDefs(id, color, top) {
    return '<defs><linearGradient id="' + id + '" x1="0" y1="0" x2="0" y2="1">' +
      '<stop offset="0%" stop-color="' + color + '" stop-opacity="' + (top === undefined ? 0.26 : top) + '"/>' +
      '<stop offset="100%" stop-color="' + color + '" stop-opacity="0"/></linearGradient></defs>';
  }

  /* ------------------------------------------------- bitcoin issuance schedule
     · The reward halves every 210,000 blocks (about four years). Known halving dates
       are used as anchors; later eras repeat at 210,000 blocks / 144 blocks a day.
     · Theoretical: actual issuance varies with block timing. */
  var HALVING_DATES = ["2009-01-03", "2012-11-28", "2016-07-09", "2020-05-11", "2024-04-20", "2028-05-16"];
  var ERA_BLOCKS = 210000;
  var BLOCKS_PER_DAY = 144;
  var ERA_DAYS = ERA_BLOCKS / BLOCKS_PER_DAY;
  var DAY_MS = 86400000;

  function eraStartMs(i) {
    if (i < HALVING_DATES.length) return Date.parse(HALVING_DATES[i] + "T00:00:00Z");
    return eraStartMs(HALVING_DATES.length - 1) + (i - (HALVING_DATES.length - 1)) * ERA_DAYS * DAY_MS;
  }
  function rewardAt(i) { return 50 / Math.pow(2, i); }
  /* cumulative issuance (BTC) up to that moment */
  function supplyBtc(ms) {
    var total = 0;
    for (var i = 0; i < 40; i++) {
      var s = eraStartMs(i);
      if (ms <= s) break;
      var days = (ms - s) / DAY_MS;
      var blocks = Math.min(ERA_BLOCKS, days * BLOCKS_PER_DAY);
      total += blocks * rewardAt(i);
    }
    return total;
  }

  var NOW_MS = Date.now();

  /* ======================================================================
     01 · purchasing power and supply
     ====================================================================== */
  var S1 = { rate: 3.5, years: 10 };

  function cashValue(years, rate) {
    return 100 / Math.pow(1 + rate / 100, years);
  }

  function drawCash(w) {
    var host = el("wbCashChart");
    if (!host) return;
    var yrs = Math.max(1, Math.round(S1.years));
    var r = S1.rate;
    var h = w < 480 ? 196 : 222;
    var m = { l: 38, r: 16, t: 24, b: 26 };
    var iw = Math.max(10, w - m.l - m.r);
    var ih = h - m.t - m.b;
    var X = function (t) { return m.l + iw * (t / yrs); };
    var Y = function (v) { return m.t + ih * (1 - v / 100); };
    var s = "";

    [0, 25, 50, 75, 100].forEach(function (v) {
      s += grid(m.l, Y(v), w - m.r, Y(v), v === 0 ? "rgba(148,163,184,.28)" : null);
      s += label(m.l - 6, Y(v) + 3.4, String(v), { anchor: "end", size: 9 });
    });
    s += label(m.l + 2, m.t - 10, TX.unitMan, { anchor: "start", size: 8.5, muted: true });

    var step = yrs <= 6 ? 1 : yrs <= 12 ? 2 : yrs <= 24 ? 4 : 8;
    for (var t = 0; t <= yrs + 0.001; t += step) {
      s += label(X(t), h - m.b + 14, t === 0 ? TX.nowShort : nf(t) + TX.yearUnit, { anchor: "middle", size: 9 });
    }

    var pts = [];
    for (var i = 0; i <= 90; i++) {
      var tt = yrs * i / 90;
      pts.push({ x: X(tt), y: Y(cashValue(tt, r)) });
    }
    var d = pathFrom(pts);
    s += fillDefs("wbCashGrad", "#38bdf8");
    s += '<path d="' + d + " L" + f(X(yrs)) + " " + f(Y(0)) + " L" + f(X(0)) + " " + f(Y(0)) +
      ' Z" fill="url(#wbCashGrad)" stroke="none"/>';
    s += '<path d="' + d + '" fill="none" stroke="#38bdf8" stroke-width="2.2"/>';
    s += '<circle cx="' + f(X(0)) + '" cy="' + f(Y(100)) + '" r="3.2" fill="#7dd3fc"/>';

    var vend = cashValue(yrs, r);
    s += '<circle cx="' + f(X(yrs)) + '" cy="' + f(Y(vend)) + '" r="3.6" fill="#38bdf8"/>';
    s += label(w - m.r, Math.max(m.t + 8, Y(vend) - 8), rep(TX.cashEnd, { v: nf(vend, vend < 10 ? 1 : 0) }), {
      anchor: "end", size: 10.5, fill: "#7dd3fc", weight: 700
    });

    host.innerHTML = svg(w, h, rep(TX.cashAria, { r: nf(r, 1), y: yrs, v: nf(vend, 1) }), s);
  }

  /* supply multiple over the same period — cash, gold, bitcoin */
  var GOLD_GROWTH = 1.017;

  function drawMult(w) {
    var host = el("wbMultChart");
    if (!host) return;
    var yrs = Math.max(1, Math.round(S1.years));
    var r = S1.rate;
    var cash = Math.pow(1 + r / 100, yrs);
    var gold = Math.pow(GOLD_GROWTH, yrs);
    var btcSupply = supplyBtc(NOW_MS + yrs * 365.25 * DAY_MS) / supplyBtc(NOW_MS);
    var rows = [
      { k: TX.multCash, sub: rep(TX.multCashSub, { r: nf(r, 1) }), v: cash, color: "#38bdf8" },
      { k: TX.multGold, sub: TX.multGoldSub, v: gold, color: "#eab308" },
      { k: TX.multBtc, sub: TX.multBtcSub, v: btcSupply, color: "#f7931a" }
    ];
    var h = w < 480 ? 172 : 190;
    var m = { l: 8, r: 52, t: 10, b: 10 };
    var iw = Math.max(10, w - m.l - m.r);
    var rowH = (h - m.t - m.b) / rows.length;
    var max = Math.max(cash, gold, btcSupply) * 1.02;
    var s = "";
    rows.forEach(function (row, i) {
      var y = m.t + rowH * i;
      var barH = Math.min(18, rowH * 0.42);
      var barY = y + rowH * 0.42;
      var bw = Math.max(2, iw * (row.v / max));
      s += label(m.l, y + 11, row.k + " · " + row.sub, { anchor: "start", size: 9.5, muted: true });
      s += '<rect x="' + f(m.l) + '" y="' + f(barY) + '" width="' + f(iw) + '" height="' + f(barH) +
        '" rx="3" fill="rgba(148,163,184,.12)"/>';
      s += '<rect x="' + f(m.l) + '" y="' + f(barY) + '" width="' + f(bw) + '" height="' + f(barH) +
        '" rx="3" fill="' + row.color + '" opacity="0.9"/>';
      s += label(m.l + bw + 6, barY + barH - 4, rep(TX.multX, { v: nf(row.v, row.v < 10 ? 2 : 1) }), {
        anchor: "start", size: 10.5, fill: row.color, weight: 700
      });
    });
    host.innerHTML = svg(w, h, rep(TX.multAria, { r: nf(r, 1), y: yrs }), s);
  }

  function update1() {
    var yrs = Math.max(1, Math.round(S1.years));
    var r = S1.rate;
    var vend = cashValue(yrs, r);
    var loss = (1 - vend / 100) * 100;
    txt("wbCashValue", nf(vend, vend < 10 ? 1 : 0) + (KRW ? "만 원" : "%"));
    txt("wbCashLoss", rep(TX.cashLoss, { p: nf(loss, loss < 10 ? 1 : 0) }));
    txt("wbKeepPower", rep(TX.keepPower, { r: nf(r, 1) }));
    txt("wbCashChartTitle", TX.cashTitle);
    txt("wbCashChartSub", rep(TX.cashSub, { r: nf(r, 1), y: yrs }));
    txt("wbMultChartSub", rep(TX.multSub, { y: yrs }));

    var sup = supplyBtc(NOW_MS);
    txt("wbCapValue", KRW ? "2,100만 개" : "21 Millionen");
    txt("wbCapSub", rep(TX.capS, {
      v: KRW ? nf(sup / 1e4, 0) : nf(sup / 1e6, 0),   /* 국문 '만 개', 영문 'M' */
      p: nf(sup / 21e6 * 100, 1)
    }));

    var cashHost = el("wbCashChart");
    var multHost = el("wbMultChart");
    if (cashHost) drawCash(cashHost.clientWidth || 320);
    if (multHost) drawMult(multHost.clientWidth || 320);
  }

  function init1() {
    var rateRange = el("wbRate");
    var rateNum = el("wbRateNum");
    var yearRange = el("wbYears");
    var yearNum = el("wbYearsNum");
    if (!rateRange) return;

    function setRate(v, fromRange) {
      v = clamp(isFinite(v) ? v : 3.5, 0.5, 15);
      S1.rate = Math.round(v * 10) / 10;
      if (!fromRange) rateRange.value = S1.rate;
      if (rateNum) rateNum.value = S1.rate;
      update1();
    }
    function setYears(v, fromRange) {
      v = clamp(Math.round(isFinite(v) ? v : 10), 1, 40);
      S1.years = v;
      if (!fromRange) yearRange.value = v;
      if (yearNum) yearNum.value = v;
      update1();
    }

    rateRange.addEventListener("input", function () { setRate(num(rateRange.value, 3.5), true); });
    if (rateNum) rateNum.addEventListener("input", function () { setRate(num(rateNum.value, S1.rate), false); });
    yearRange.addEventListener("input", function () { setYears(num(yearRange.value, 10), true); });
    if (yearNum) yearNum.addEventListener("input", function () { setYears(num(yearNum.value, S1.years), false); });

    var presets = document.querySelectorAll("[data-wb-rate]");
    for (var i = 0; i < presets.length; i++) {
      presets[i].addEventListener("click", function (e) {
        var btn = e.currentTarget;
        for (var k = 0; k < presets.length; k++) presets[k].setAttribute("aria-pressed", "false");
        btn.setAttribute("aria-pressed", "true");
        setRate(num(btn.getAttribute("data-wb-rate"), 3.5), false);
      });
    }

    setRate(S1.rate, false);
    setYears(S1.years, false);
    C.watch(el("wbCashChart"), function (w) { drawCash(w); });
    C.watch(el("wbMultChart"), function (w) { drawMult(w); });
  }

  /* ======================================================================
     02 · four-asset radar (out of 10, the operator's relative rating)
     Must match the numbers in the en/why-bitcoin.html table.
     ====================================================================== */
  var AXES = [TX.axScarcity, TX.axPortable, TX.axDivisible, TX.axVerifiable, TX.axSeizure];
  var ASSETS = [
    { id: "cash", name: TX.asCash, color: "#38bdf8", scores: [2, 7, 9, 6, 1] },
    { id: "gold", name: TX.asGold, color: "#eab308", scores: [8, 5, 5, 7, 4] },
    { id: "re", name: TX.asRE, color: "#a78bfa", scores: [7, 1, 2, 4, 2] },
    { id: "btc", name: TX.asBtc, color: "#f7931a", scores: [10, 10, 10, 9, 9] }
  ];
  var shown = { cash: true, gold: true, re: true, btc: true };

  function drawRadar(w) {
    var host = el("wbRadar");
    if (!host) return;
    var h = w < 460 ? Math.round(w * 0.92) : Math.min(340, Math.round(w * 0.78));
    if (h < 260) h = 260;
    var cx = w / 2;
    var cy = h / 2 + 4;
    var R = Math.min(w * 0.34, h * 0.35);
    var n = AXES.length;
    var s = "";

    function pt(i, v) {
      var a = -Math.PI / 2 + (i * 2 * Math.PI) / n;
      var rr = R * (v / 10);
      return { x: cx + Math.cos(a) * rr, y: cy + Math.sin(a) * rr, a: a };
    }

    [2, 4, 6, 8, 10].forEach(function (ring) {
      var ringPts = [];
      for (var i = 0; i < n; i++) ringPts.push(pt(i, ring));
      s += '<polygon points="' + ringPts.map(function (p) { return f(p.x) + "," + f(p.y); }).join(" ") +
        '" fill="none" stroke="rgba(148,163,184,' + (ring === 10 ? ".28" : ".13") + ')" stroke-width="1"/>';
    });

    for (var i = 0; i < n; i++) {
      var end = pt(i, 10);
      s += grid(cx, cy, end.x, end.y, "rgba(148,163,184,.16)");
      var lp = pt(i, 10);
      var lx = cx + Math.cos(lp.a) * (R + 16);
      var ly = cy + Math.sin(lp.a) * (R + 16);
      var anchor = Math.cos(lp.a) > 0.25 ? "start" : Math.cos(lp.a) < -0.25 ? "end" : "middle";
      var dy = Math.sin(lp.a) < -0.6 ? -2 : Math.sin(lp.a) > 0.6 ? 8 : 3.4;
      var name = AXES[i];
      var parts = String(name).split(" ");
      if (parts.length > 1 && !EN) parts = [name];
      if (parts.length > 1) {
        s += label(lx, ly + dy - 5, parts[0], { anchor: anchor, size: 9.5, fill: "#c7d2e3", weight: 700 });
        s += label(lx, ly + dy + 7, parts.slice(1).join(" "), { anchor: anchor, size: 9.5, fill: "#c7d2e3", weight: 700 });
      } else {
        s += label(lx, ly + dy, name, { anchor: anchor, size: 10, fill: "#c7d2e3", weight: 700 });
      }
    }

    ASSETS.forEach(function (a) {
      if (!shown[a.id]) return;
      var poly = [];
      a.scores.forEach(function (v, i) { var p = pt(i, v); poly.push(f(p.x) + "," + f(p.y)); });
      s += '<polygon points="' + poly.join(" ") + '" fill="' + a.color + '" fill-opacity="0.13" stroke="' +
        a.color + '" stroke-width="2"/>';
      a.scores.forEach(function (v, i) {
        if (v >= 10) {
          var p = pt(i, v);
          s += '<circle cx="' + f(p.x) + '" cy="' + f(p.y) + '" r="2.6" fill="' + a.color + '"/>';
        }
      });
    });

    host.innerHTML = svg(w, h, TX.radarAria, s);
  }

  function init2() {
    var btns = document.querySelectorAll("[data-wb-asset]");
    for (var i = 0; i < btns.length; i++) {
      btns[i].addEventListener("click", function (e) {
        var b = e.currentTarget;
        var id = b.getAttribute("data-wb-asset");
        shown[id] = !shown[id];
        var any = false;
        for (var k in shown) if (shown[k]) any = true;
        if (!any) shown[id] = true;                 /* never let every layer switch off */
        b.setAttribute("aria-pressed", shown[id] ? "true" : "false");
        drawRadar(el("wbRadar").clientWidth || 320);
      });
    }
    C.watch(el("wbRadar"), function (w) { drawRadar(w); });
  }

  /* ======================================================================
     03 · halving steps and cumulative issuance
     ====================================================================== */
  var ERAS = [
    { y: 2009, reward: 50, rate: null },
    { y: 2012, reward: 25, rate: 12.5 },
    { y: 2016, reward: 12.5, rate: 4.17 },
    { y: 2020, reward: 6.25, rate: 1.79 },
    { y: 2024, reward: 3.125, rate: 0.83 },
    { y: 2028, reward: 1.5625, rate: 0.4 },
    { y: 2032, reward: 0.78125, rate: 0.2 }
  ];

  function rewardLabel(v) {
    if (v >= 1) return v % 1 ? String(v) : nf(v, 0);
    return String(Number(v.toFixed(3)));
  }

  function drawReward(w) {
    var host = el("wbRewardChart");
    if (!host) return;
    var h = w < 480 ? 214 : 240;
    var m = { l: 40, r: 34, t: 22, b: 30 };
    var iw = Math.max(20, w - m.l - m.r);
    var ih = h - m.t - m.b;
    var n = ERAS.length;
    var bw = Math.max(6, (iw / n) * 0.56);
    var lo = Math.log10(0.4), hi = Math.log10(60);
    var Y = function (v) { return m.t + ih * (1 - (Math.log10(v) - lo) / (hi - lo)); };
    var Yr = function (v) { return m.t + ih * (1 - v / 14); };
    var X = function (i) { return m.l + (iw / n) * (i + 0.5); };
    var s = "";

    [1, 5, 10, 50].forEach(function (v) {
      s += grid(m.l, Y(v), w - m.r, Y(v));
      s += label(m.l - 6, Y(v) + 3.4, String(v), { anchor: "end", size: 9 });
    });
    s += label(m.l + 2, m.t - 10, TX.rewardY, { anchor: "start", size: 8.5, muted: true });
    s += label(w - 2, m.t - 10, TX.rateY, { anchor: "end", size: 8.5, muted: true });
    [0, 5, 10].forEach(function (v) {
      s += label(w - m.r + 4, Yr(v) + 3.2, String(v), { anchor: "start", size: 8, muted: true });
    });

    var ratePts = [];
    ERAS.forEach(function (e, i) {
      var top = Y(e.reward);
      s += '<rect x="' + f(X(i) - bw / 2) + '" y="' + f(top) + '" width="' + f(bw) + '" height="' +
        f(m.t + ih - top) + '" rx="2" fill="#f7931a" opacity="' + (e.rate === null ? "1" : "0.82") + '"/>';
      var rv = rewardLabel(e.reward);
      s += label(X(i), top - 5, rv, { size: 9, fill: "#e8eef8", weight: 700 });
      s += label(X(i), h - m.b + 14, String(e.y), { size: 9 });
      if (e.rate !== null) ratePts.push({ x: X(i), y: Yr(e.rate) });
    });

    if (ratePts.length) {
      s += '<path d="' + pathFrom(ratePts) + '" fill="none" stroke="#7dd3fc" stroke-width="1.8" stroke-dasharray="4 3"/>';
      ratePts.forEach(function (p) {
        s += '<circle cx="' + f(p.x) + '" cy="' + f(p.y) + '" r="2.6" fill="#7dd3fc"/>';
      });
    }

    host.innerHTML = svg(w, h, TX.rewardAria, s);
  }

  function drawSupply2(w) {
    var host = el("wbSupply2Chart");
    if (!host) return;
    var h = w < 480 ? 214 : 240;
    var m = { l: 40, r: 16, t: 20, b: 28 };
    var iw = Math.max(20, w - m.l - m.r);
    var ih = h - m.t - m.b;
    var y0 = 2009, y1 = 2141;
    var TOP = 24;                       /* headroom above the cap (21) so the dashed line stays visible */
    var X = function (yr) { return m.l + iw * ((yr - y0) / (y1 - y0)); };
    var Y = function (v) { return m.t + ih * (1 - v / TOP); };
    var s = "";

    [0, 7, 14, 21].forEach(function (v) {
      s += grid(m.l, Y(v), w - m.r, Y(v), v === 21 ? "rgba(247,147,26,.45)" : null, v === 21 ? "5 4" : null);
      s += label(m.l - 6, Y(v) + 3.4, KRW ? (v === 0 ? "0" : nf(v * 100, 0) + "만") : (v === 0 ? "0" : v + "M"), {
        anchor: "end", size: 9
      });
    });
    s += label(m.l + 2, m.t - 10, TX.supplyY, { anchor: "start", size: 8.5, muted: true });
    s += label(w - m.r, m.t - 10, TX.supplyCap, { anchor: "end", size: 9, fill: "#f8b04d", weight: 700 });

    [2009, 2025, 2050, 2075, 2100, 2141].forEach(function (yr) {
      s += label(X(yr), h - m.b + 14, String(yr), { size: 9 });
    });

    var pts = [];
    for (var yr = y0; yr <= y1; yr += 1) {
      pts.push({ x: X(yr), y: Y(supplyBtc(Date.UTC(yr, 0, 1)) / 1e6) });
    }
    var d = pathFrom(pts);
    s += fillDefs("wbSupGrad", "#f7931a", 0.22);
    s += '<path d="' + d + " L" + f(X(y1)) + " " + f(Y(0)) + " L" + f(X(y0)) + " " + f(Y(0)) +
      ' Z" fill="url(#wbSupGrad)" stroke="none"/>';
    s += '<path d="' + d + '" fill="none" stroke="#f7931a" stroke-width="2.2"/>';

    /* now */
    var nowV = supplyBtc(NOW_MS) / 1e6;
    var nowYear = new Date(NOW_MS).getUTCFullYear() + (new Date(NOW_MS).getUTCMonth() + 0.5) / 12;
    s += '<circle cx="' + f(X(nowYear)) + '" cy="' + f(Y(nowV)) + '" r="3.4" fill="#ffd9a8"/>';
    s += label(X(nowYear) + 2, Y(nowV) - 8, rep(TX.supplyNow, { v: nf(nowV * 100, 0) }), {
      anchor: "start", size: 9.5, fill: "#ffd9a8", weight: 700
    });

    host.innerHTML = svg(w, h, TX.supplyAria, s);
  }

  function init3() {
    var sup = supplyBtc(NOW_MS);
    txt("wbNowReward", KRW ? "3,125 BTC" : "3,125 BTC");
    txt("wbNowRate", KRW ? "약 0.82% / 년" : "etwa 0,82 % / Jahr");
    txt("wbNowSupply", KRW ? nf(sup / 1e4, 0) + "만 개" : (sup / 1e6).toFixed(2) + "M");
    C.watch(el("wbRewardChart"), function (w) { drawReward(w); });
    C.watch(el("wbSupply2Chart"), function (w) { drawSupply2(w); });
  }

  /* ======================================================================
     04 · monthly-buying simulator (weekly closes from cycle-metrics.json)
     ====================================================================== */
  var SIM = null;
  var SIM_ERR = false;

  function fxRate() {
    var r = 1326;
    try {
      var o = window.FX && window.FX.get();
      if (o && isFinite(o.rate) && o.rate > 0) r = o.rate;
    } catch (e) { /* built-in fallback */ }
    return r;
  }

  function renderSim() {
    var host = el("wbSimChart");
    if (!host) return;
    if (SIM_ERR) { host.innerHTML = '<p class="small muted">' + C.esc(TX.simErr) + "</p>"; return; }
    if (!SIM) return;

    var periodEl = document.querySelector('input[name="wbPeriod"]:checked');
    var years = periodEl ? parseFloat(periodEl.value) : 5;
    var rawMonthly = num(el("wbMonthly") ? el("wbMonthly").value : 0, KRW ? 30 : 200);
    rawMonthly = Math.max(1, rawMonthly);
    var unit = KRW ? 10000 : 1;
    var rate = KRW ? fxRate() : 1;
    var monthlyDisplay = rawMonthly * unit;
    var monthlyUsd = monthlyDisplay / rate;

    var d = SIM.d, p = SIM.p;
    var lastMs = Date.parse(d[d.length - 1] + "T00:00:00Z");
    var startMs = lastMs - years * 365.25 * DAY_MS;
    var i0 = 0;
    while (i0 < d.length - 1 && Date.parse(d[i0] + "T00:00:00Z") < startMs) i0++;

    var holdings = 0, principal = 0, lastMonth = "", buys = 0, months = 0;
    var rows = [];
    for (var i = i0; i < d.length; i++) {
      var mk = d[i].slice(0, 7);
      if (mk !== lastMonth) {
        lastMonth = mk;
        holdings += monthlyUsd / p[i];
        principal += monthlyDisplay;
        buys++;
      }
      rows.push({
        t: Date.parse(d[i] + "T00:00:00Z"),
        principal: principal,
        value: holdings * p[i] * rate,
        price: p[i]
      });
    }
    months = buys;

    var last = rows[rows.length - 1];
    var first = rows[0];
    var finalValue = last.value;
    var pnl = principal > 0 ? (finalValue / principal - 1) * 100 : 0;
    var avg = holdings > 0 ? principal / holdings : 0;           /* in the display currency */
    var lumpBtc = principal / (first.price * rate);
    var lumpValue = lumpBtc * last.price * rate;
    var diff = finalValue - lumpValue;

    txt("wbPrincipal", money(principal));
    txt("wbValue", money(finalValue));
    txt("wbPnl", (pnl > 0 ? "+" : "") + nf(pnl, 1) + "%");
    var pnlEl = el("wbPnl");
    if (pnlEl) {
      pnlEl.className = "wb-result-big " + (pnl >= 0 ? "up" : "down");
    }
    txt("wbBtc", nf(holdings, holdings < 1 ? 4 : 3) + " BTC");
    txt("wbAvg", money(avg));
    txt("wbMonths", rep(TX.simMonthsV, { n: months }));
    txt("wbBuys", rep(TX.simBuysV, { n: buys }));
    txt("wbLump", money(lumpValue));
    txt("wbLumpDiff", diff >= 0 ? rep(TX.simLumpDiff, { v: money(Math.abs(diff)) })
      : rep(TX.simLumpDiffMinus, { v: money(Math.abs(diff)) }));
    txt("wbSimSub", rep(TX.simSub, { a: d[i0], b: d[d.length - 1] }));
    txt("wbSimSrc", rep(TX.srcWeekly, { d: d[d.length - 1] }));

    drawSim(host, host.clientWidth || 640, rows, monthlyDisplay);
    try {
      document.dispatchEvent(new CustomEvent("bc:calc", {
        detail: { tool: "why-bitcoin", calculator: "dca-sim", action: "result" }
      }));
    } catch (e) { /* older browsers */ }
  }

  function drawSim(host, w, rows, monthly) {
    var h = w < 520 ? 232 : 262;
    var m = { l: 46, r: 14, t: 26, b: 26 };
    var iw = Math.max(20, w - m.l - m.r);
    var ih = h - m.t - m.b;
    var t0 = rows[0].t, t1 = rows[rows.length - 1].t;
    var max = 0;
    rows.forEach(function (r) { max = Math.max(max, r.value, r.principal); });
    if (max <= 0) max = 1;
    var ticks = C.ticksFromZero(max * 1.06, 4);
    max = ticks[ticks.length - 1];
    var X = function (t) { return m.l + iw * ((t - t0) / Math.max(1, t1 - t0)); };
    var Y = function (v) { return m.t + ih * (1 - v / max); };
    var s = "";

    ticks.forEach(function (v) {
      s += grid(m.l, Y(v), w - m.r, Y(v), v === 0 ? "rgba(148,163,184,.28)" : null);
      s += label(m.l - 6, Y(v) + 3.4, axisMoney(v), { anchor: "end", size: 9 });
    });

    var y0 = new Date(t0).getUTCFullYear(), y1 = new Date(t1).getUTCFullYear();
    var step = y1 - y0 <= 3 ? 1 : y1 - y0 <= 8 ? 2 : 5;
    for (var yr = y0; yr <= y1; yr++) {
      if (yr % step !== 0) continue;
      var tx = X(Date.UTC(yr, 0, 1));
      if (tx < m.l || tx > w - m.r) continue;
      s += label(tx, h - m.b + 14, String(yr), { size: 9 });
    }

    var valuePts = rows.map(function (r) { return { x: X(r.t), y: Y(r.value) }; });
    var prinPts = rows.map(function (r) { return { x: X(r.t), y: Y(r.principal) }; });

    s += fillDefs("wbSimGrad", "#f7931a", 0.2);
    s += '<path d="' + pathFrom(valuePts) + " L" + f(X(t1)) + " " + f(Y(0)) + " L" + f(m.l) + " " + f(Y(0)) +
      ' Z" fill="url(#wbSimGrad)" stroke="none"/>';
    s += '<path d="' + pathFrom(prinPts) + '" fill="none" stroke="#93a3b8" stroke-width="1.6" stroke-dasharray="4 3"/>';
    s += '<path d="' + pathFrom(valuePts) + '" fill="none" stroke="#f7931a" stroke-width="2.1"/>';

    /* legend: two swatches at the top instead of end labels that would collide */
    s += '<rect x="' + f(m.l) + '" y="' + f(m.t - 9) + '" width="12" height="2.5" rx="1" fill="#f7931a"/>';
    s += label(m.l + 17, m.t - 5, TX.simValue, { anchor: "start", size: 9, fill: "#f8b04d" });
    var lx = m.l + 17 + C.measure(TX.simValue, 9, 600) + 16;
    s += '<rect x="' + f(lx) + '" y="' + f(m.t - 9) + '" width="12" height="2.2" rx="1" fill="#93a3b8"/>';
    s += label(lx + 17, m.t - 5, TX.simPrincipal, { anchor: "start", size: 9, fill: "#93a3b8" });

    host.innerHTML = svg(w, h, rep(TX.simAria, {
      a: new Date(t0).getUTCFullYear(), b: new Date(t1).getUTCFullYear(), m: money(monthly)
    }), s);
  }

  function init4() {
    var host = el("wbSimChart");
    if (!host) return;
    var radios = document.querySelectorAll('input[name="wbPeriod"]');
    for (var i = 0; i < radios.length; i++) radios[i].addEventListener("change", renderSim);
    var mEl = el("wbMonthly");
    if (mEl) mEl.addEventListener("input", renderSim);

    C.fetchJson(C.dataUrl("assets/data/cycle-metrics.json")).then(function (data) {
      if (!data || !data.series || !data.series.d || !data.series.p) throw new Error("series missing");
      SIM = { d: data.series.d, p: data.series.p };
      renderSim();
      C.watch(host, function () { renderSim(); });
    }).catch(function () {
      SIM_ERR = true;
      renderSim();
    });
  }

  function boot() {
    init1();
    init2();
    init3();
    init4();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
