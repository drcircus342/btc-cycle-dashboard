/* ==========================================================================
   backtest.js — strategy backtester (strategies.html)
   · data: assets/data/btc-history.json
     (Bitstamp BTC/USD daily → weekly closes, ECB USD/KRW, built by tools/build-btc-history.py)
   · every calculation runs in the browser; nothing is sent to a server.
   ========================================================================== */
(function () {
  "use strict";

  var DATA_URL = "../assets/data/btc-history.json";
  var STORE = "btc.bt.settings.v1.en";

  var COLORS = {
    bench: "#93a3b8",
    saylor: "#f7931a",
    cowen: "#22c55e",
    planb: "#a78bfa",
    brandt: "#ef4444",
    hayes: "#38bdf8",
    custom: "#ec4899"
  };

  /* ---------------------------------------------------------------- data */
  var WEEKS = [];      // [{w,c,a,d,m50,m200,l,x}]
  var META = null;
  var WEEK_DATES = []; // ISO date strings (for binary search)

  /* ---------------------------------------------------------------- state */
  var state = {
    preset: "all",
    start: "",
    end: "",
    currency: "usd",
    scale: "linear",
    initial: 10000,
    monthly: 500,
    custom: { name: "Mi estrategia", include: true, buyMode: "dd", buyVal: 30, sellMode: "trail", sellVal: 20 },
    visible: {}
  };
  var money = { krw: { initial: 10000000, monthly: 500000 }, usd: { initial: 10000, monthly: 500 } };

  var els = {};
  var results = [];
  var viewStart = null;
  var viewEnd = null;

  /* ---------------------------------------------------------------- strategies
     Each strategy decides once a month, at the first weekly close of that month.
     s: {btc, cash, p, wk, prev, monthAmt, invested, buy(), sellFrac(), sellAmount(), total()} */
  var STRATS = [
    {
      id: "bench",
      name: "DCA simple y mantener",
      tag: "Referencia",
      rule: "Compra toda la aportación mensual al cierre de esa semana y nunca vende.",
      step: function (s) { s.buy(s.cash); }
    },
    {
      id: "saylor",
      name: "Acumulación estilo Saylor",
      tag: "Sin vender",
      rule: "Compra solo el 70% del importe mensual en semanas normales y guarda el resto en efectivo; sube la compra al 150% a -30% del máximo histórico y al 200% a -50%. Nunca vende.",
      step: function (s) {
        var mult = s.wk.d <= -50 ? 2 : (s.wk.d <= -30 ? 1.5 : 0.7);
        s.buy(s.monthAmt * mult);
      }
    },
    {
      id: "cowen",
      name: "Bandas de riesgo estilo Cowen",
      tag: "MM de 200 semanas · caída",
      rule: "Compra todo el efectivo a o por debajo de la MM de 200 semanas o a -50% del máximo histórico; vende el 30% de la posición cada mes a 2.5× la MM de 200 semanas o más.",
      step: function (s) {
        var m = s.wk.m200;
        var mult = m ? s.wk.c / m : null;
        if ((m && s.wk.c <= m) || s.wk.d <= -50) s.buy(s.cash);
        else if (mult !== null && mult >= 2.5) s.sellFrac(0.3);
      }
    },
    {
      id: "planb",
      name: "Suelo y techo estilo PlanB",
      tag: "MM de 200 semanas · halving",
      rule: "Compra todo el efectivo por debajo de la MM de 200 semanas; desde un año después del halving, vende el 25% de la posición cada mes a 2.2× la MM de 200 semanas o más.",
      step: function (s) {
        var m = s.wk.m200;
        var mult = m ? s.wk.c / m : null;
        if (m && s.wk.c <= m) { s.buy(s.cash); return; }
        if (mult !== null && mult >= 2.2 && weeksSinceHalving(s.wk.w) >= 52) s.sellFrac(0.25);
      }
    },
    {
      id: "brandt",
      name: "Tendencia y stop estilo Brandt",
      tag: "ruptura de la MM de 50 semanas",
      rule: "Entra con el 60% del efectivo en una ruptura sobre la MM de 50 semanas; vende todo a -20% desde el máximo de la posición y espera la siguiente ruptura.",
      step: function (s) {
        if (s.btc > 0) {
          if (s.wk.c > s.peak) s.peak = s.wk.c;
          if (s.wk.c <= s.peak * 0.8) { s.sellFrac(1); s.peak = 0; }
          return;
        }
        if (crossedAbove50(s.prevWi, s.wi)) {
          s.buy(s.cash * 0.6);
          s.peak = s.wk.c;
        }
      }
    },
    {
      id: "hayes",
      name: "Momentum estilo Hayes/Pal",
      tag: "Momentum del ciclo",
      rule: "Compra todo el efectivo por encima de la MM de 50 semanas; por debajo, mantiene solo el 30% del valor invertido y el 70% en efectivo.",
      step: function (s) {
        var m = s.wk.m50;
        if (!m) return;
        if (s.wk.c > m) { s.buy(s.cash); return; }
        var equity = s.btc * s.p;
        var target = (equity + s.cash) * 0.3;
        if (equity > target) s.sellAmount(equity - target);
      }
    },
    {
      id: "custom",
      name: "Mi estrategia",
      tag: "Personalizado",
      rule: "",
      step: function (s) {
        var c = s.cfg;
        var m = s.wk.m200;
        var buyOk = false;
        if (c.buyMode === "always") buyOk = true;
        else if (c.buyMode === "dd") buyOk = s.wk.d <= -c.buyVal;
        else if (c.buyMode === "ma") buyOk = !!(m && s.wk.c <= m * c.buyVal);
        if (buyOk) s.buy(s.cash);

        if (c.sellMode === "none" || s.btc <= 0) return;
        if (c.sellMode === "trail") {
          if (s.wk.c > s.peak) s.peak = s.wk.c;
          if (s.wk.c <= s.peak * (1 - c.sellVal / 100)) { s.sellFrac(1); s.peak = 0; }
        } else if (c.sellMode === "target") {
          var inv = s.invested;
          var ret = inv > 0 ? (s.total() / inv - 1) * 100 : 0;
          if (ret >= c.sellVal) s.sellFrac(0.2);
        } else if (c.sellMode === "ma") {
          if (m && s.wk.c / m >= c.sellVal) s.sellFrac(0.25);
        }
      }
    }
  ];

  /* ---------------------------------------------------------------- helpers */
  function $(id) { return document.getElementById(id); }
  function pad2(n) { return String(n).padStart ? String(n).padStart(2, "0") : (n < 10 ? "0" + n : String(n)); }
  function clamp(v, a, b) { return v < a ? a : (v > b ? b : v); }
  function isNum(v) { return typeof v === "number" && isFinite(v); }

  function fmtInt(v) {
    if (!isNum(v)) return "—";
    return Math.round(v).toLocaleString("en-US");
  }
  function fmtMoney(v, currency) {
    if (!isNum(v)) return "—";
    if (currency === "usd") {
      return "$" + Math.round(v).toLocaleString("en-US");
    }
    return fmtKrwShort(v);
  }
  function fmtMoneyFull(v, currency) {
    if (!isNum(v)) return "—";
    if (currency === "usd") return "$" + Math.round(v).toLocaleString("en-US");
    return "₩" + Math.round(v).toLocaleString("ko-KR");
  }
  function fmtKrwShort(v) {
    var abs = Math.abs(v);
    var sign = v < 0 ? "-" : "";
    if (abs >= 1e9) return sign + "$" + (abs / 1e9).toFixed(1) + "B";
    if (abs >= 1e6) return sign + "$" + (abs / 1e6).toFixed(1) + "M";
    if (abs >= 1e3) return sign + "$" + Math.round(abs / 1e3) + "K";
    return sign + "$" + Math.round(abs);
  }
  function fmtPct(v, digits) {
    if (!isNum(v)) return "—";
    var d = digits === undefined ? 1 : digits;
    return (v > 0 ? "+" : "") + v.toFixed(d) + "%";
  }
  function priceOf(wk, currency) {
    if (!wk) return null;
    return currency === "krw" ? wk.c * (wk.x || 0) : wk.c;
  }

  /* did any week close above the 50-week MA since the last decision? */
  function crossedAbove50(fromWi, toWi) {
    if (toWi === null || toWi === undefined || toWi < 1) return false;
    var start = (fromWi === null || fromWi === undefined) ? toWi : fromWi + 1;
    if (start < 1) start = 1;
    for (var j = start; j <= toWi; j++) {
      var a = WEEKS[j - 1], b = WEEKS[j];
      if (a.m50 && b.m50 && a.c <= a.m50 && b.c > b.m50) return true;
    }
    return false;
  }
  function weeksSinceHalving(dateStr) {
    if (!META || !META.halvings) return 999;
    var t = Date.parse(dateStr + "T00:00:00Z");
    var best = -1;
    META.halvings.forEach(function (h) {
      var ht = Date.parse(h + "T00:00:00Z");
      if (ht <= t) best = Math.max(best, ht);
    });
    if (best < 0) return 999;
    return Math.floor((t - best) / (7 * 86400000));
  }
  function firstWeekIndexOnOrAfter(dateStr) {
    var lo = 0, hi = WEEK_DATES.length - 1, ans = -1;
    while (lo <= hi) {
      var mid = (lo + hi) >> 1;
      if (WEEK_DATES[mid] >= dateStr) { ans = mid; hi = mid - 1; }
      else lo = mid + 1;
    }
    return ans;
  }
  function lastWeekIndexOnOrBefore(dateStr) {
    var lo = 0, hi = WEEK_DATES.length - 1, ans = -1;
    while (lo <= hi) {
      var mid = (lo + hi) >> 1;
      if (WEEK_DATES[mid] <= dateStr) { ans = mid; lo = mid + 1; }
      else hi = mid - 1;
    }
    return ans;
  }
  function ymOf(dateStr) { return dateStr.slice(0, 7); }
  function addMonths(ym, n) {
    var y = parseInt(ym.slice(0, 4), 10);
    var m = parseInt(ym.slice(5, 7), 10) - 1 + n;
    y += Math.floor(m / 12);
    m = ((m % 12) + 12) % 12;
    return y + "-" + pad2(m + 1);
  }
  function monthsBetween(a, b) {
    var out = [];
    var cur = a;
    var guard = 0;
    while (cur <= b && guard++ < 600) { out.push(cur); cur = addMonths(cur, 1); }
    return out;
  }
  function fmtYm(ym, withMonth) {
    if (!ym) return "—";
    var y = ym.slice(0, 4), m = ym.slice(5, 7);
    return withMonth === false ? String(y) : y + "." + m;
  }

  /* ---------------------------------------------------------------- settings */
  function saveSettings() {
    try {
      localStorage.setItem(STORE, JSON.stringify({
        preset: state.preset, start: state.start, end: state.end,
        currency: state.currency, scale: state.scale, money: money, custom: state.custom, visible: state.visible
      }));
    } catch (e) { /* ignore when storage is unavailable */ }
  }
  function loadSettings() {
    try {
      var raw = localStorage.getItem(STORE);
      if (!raw) return;
      var o = JSON.parse(raw);
      if (!o || typeof o !== "object") return;
      if (o.money && o.money.krw && o.money.usd) money = o.money;
      if (o.currency === "usd" || o.currency === "krw") state.currency = o.currency;
      if (o.scale === "log" || o.scale === "linear") state.scale = o.scale;
      if (typeof o.preset === "string") state.preset = o.preset;
      if (typeof o.start === "string") state.start = o.start;
      if (typeof o.end === "string") state.end = o.end;
      if (o.custom && typeof o.custom === "object") {
        ["name", "include", "buyMode", "buyVal", "sellMode", "sellVal"].forEach(function (k) {
          if (o.custom[k] !== undefined) state.custom[k] = o.custom[k];
        });
      }
      if (o.visible && typeof o.visible === "object") state.visible = o.visible;
    } catch (e) { /* ignore */ }
  }

  /* ---------------------------------------------------------------- period */
  function dataRange() {
    return { first: ymOf(WEEKS[0].w), last: ymOf(WEEKS[WEEKS.length - 1].w) };
  }
  function resolveRange() {
    var r = dataRange();
    var end = r.last;
    var start;
    switch (state.preset) {
      case "y1": start = addMonths(end, -11); break;
      case "bear2022": start = "2022-11"; break;
      case "cycle2020": start = "2020-05"; break;
      case "peak2017": start = "2017-12"; break;
      case "custom": start = state.start || r.first; end = state.end || r.last; break;
      default: start = r.first;
    }
    if (start < r.first) start = r.first;
    if (end > r.last) end = r.last;
    if (start > end) start = end;
    return { start: start, end: end };
  }

  /* ---------------------------------------------------------------- simulation */
  function makeSim(cfg) {
    var s = {
      btc: 0, cash: 0, invested: 0, units: 0, nav: 1, peakNav: 0, mdd: 0,
      peak: 0, buys: 0, sells: 0, p: 0, wk: null, prev: null, monthAmt: 0, cfg: cfg
    };
    s.total = function () { return s.btc * s.p + s.cash; };
    s.buy = function (amount) {
      if (!(amount > 0) || !(s.p > 0)) return;
      var a = Math.min(amount, s.cash);
      if (a <= 1e-9) return;
      s.btc += a / s.p;
      s.cash -= a;
      s.buys++;
    };
    s.sellFrac = function (f) {
      if (!(s.btc > 0) || !(f > 0) || !(s.p > 0)) return;
      var q = s.btc * Math.min(1, f);
      if (q <= 0) return;
      s.btc -= q;
      s.cash += q * s.p;
      s.sells++;
    };
    s.sellAmount = function (amt) {
      if (!(amt > 0) || !(s.p > 0) || !(s.btc > 0)) return;
      var q = Math.min(s.btc, amt / s.p);
      if (q <= 0) return;
      s.btc -= q;
      s.cash += q * s.p;
      s.sells++;
    };
    return s;
  }

  function runStrategy(strat, ctx) {
    var cfg = strat.id === "custom" ? state.custom : null;
    var s = makeSim(cfg);
    var points = [];
    var prevTicked = null;
    var prevWi = null;

    function tick(wi, contrib, trade) {
      var wk = WEEKS[wi];
      s.wk = wk;
      s.wi = wi;
      s.prevWi = prevWi;
      s.prev = prevTicked;
      s.p = priceOf(wk, state.currency);

      if (contrib > 0) {
        if (s.units <= 0) {
          s.units = contrib;
          s.nav = 1;
          s.peakNav = 1;
        } else {
          var navBefore = s.total() / s.units;
          if (navBefore > 0) s.units += contrib / navBefore;
        }
        s.cash += contrib;
        s.invested += contrib;
      }

      if (trade !== false) strat.step(s);

      var v = s.total();
      var nav = s.units > 0 ? v / s.units : 1;
      if (nav > s.peakNav) s.peakNav = nav;
      var dd = s.peakNav > 0 ? (nav / s.peakNav - 1) * 100 : 0;
      if (dd < s.mdd) s.mdd = dd;
      points.push({ d: wk.w, ret: s.invested > 0 ? (v / s.invested - 1) * 100 : 0, v: v });
      prevTicked = wk;
      prevWi = wi;
    }

    ctx.months.forEach(function (ym, k) {
      var wi = ctx.monthWeekIdx[k];
      if (wi === null || wi === undefined) return;
      s.monthAmt = (k === 0 && ctx.initial > 0) ? ctx.initial : ctx.monthly;
      tick(wi, k === 0 ? (ctx.initial > 0 ? ctx.initial : ctx.monthly) : ctx.monthly, true);
    });

    /* value the last week (today) without trading */
    if (ctx.finalIdx >= 0 && ctx.finalIdx > ctx.lastMonthIdx) {
      tick(ctx.finalIdx, 0, false);
    }

    var finalV = s.btc * s.p + s.cash;
    var years = (Date.parse(WEEKS[ctx.finalIdx].w) - Date.parse(WEEKS[ctx.firstIdx].w)) / (365.25 * 86400000);
    var ret = s.invested > 0 ? finalV / s.invested - 1 : 0;
    var cagr = (years > 0.08 && s.invested > 0 && finalV > 0) ? Math.pow(finalV / s.invested, 1 / years) - 1 : null;

    return {
      id: strat.id,
      name: strat.id === "custom" ? (state.custom.name || "Mi estrategia") : strat.name,
      tag: strat.tag,
      rule: strat.id === "custom" ? customRuleText() : strat.rule,
      color: COLORS[strat.id] || "#93a3b8",
      points: points,
      invested: s.invested,
      finalValue: finalV,
      profit: finalV - s.invested,
      ret: ret * 100,
      cagr: cagr === null ? null : cagr * 100,
      mdd: s.mdd,
      cash: s.cash,
      cashWeight: finalV > 0 ? (s.cash / finalV) * 100 : 0,
      btc: s.btc,
      buys: s.buys,
      sells: s.sells,
      months: ctx.months.length,
      years: years
    };
  }

  function buildContext() {
    var r = resolveRange();
    var months = monthsBetween(r.start, r.end);
    var firstIdx = firstWeekIndexOnOrAfter(months[0] + "-01");
    if (firstIdx < 0) firstIdx = WEEKS.length - 1;
    var monthWeekIdx = months.map(function (ym) {
      var i = firstWeekIndexOnOrAfter(ym + "-01");
      return i < 0 ? null : i;
    });
    var lastMonthIdx = monthWeekIdx[monthWeekIdx.length - 1];
    if (lastMonthIdx === null) lastMonthIdx = firstIdx;
    var finalIdx = WEEKS.length - 1;
    var lastDayOfEnd = endOfMonth(r.end);
    var endIdx = lastWeekIndexOnOrBefore(lastDayOfEnd);
    if (endIdx < 0) endIdx = WEEKS.length - 1;
    if (endIdx > finalIdx) endIdx = finalIdx;

    return {
      start: r.start,
      end: r.end,
      months: months,
      monthWeekIdx: monthWeekIdx,
      firstIdx: firstIdx,
      finalIdx: endIdx,
      lastMonthIdx: lastMonthIdx,
      initial: state.initial,
      monthly: state.monthly
    };
  }
  function endOfMonth(ym) {
    var y = parseInt(ym.slice(0, 4), 10);
    var m = parseInt(ym.slice(5, 7), 10);
    var d = new Date(Date.UTC(y, m, 0));
    return d.toISOString().slice(0, 10);
  }

  function customRuleText() {
    var c = state.custom;
    var buy;
    if (c.buyMode === "always") buy = "comprar cada mes";
    else if (c.buyMode === "dd") buy = "comprar a -" + c.buyVal + "% o más desde el ATH";
    else buy = "comprar a o por debajo de " + c.buyVal + "× la MM de 200 semanas";
    var sell;
    if (c.sellMode === "none") sell = "sin vender";
    else if (c.sellMode === "target") sell = "vender 20% cada mes tras +" + c.sellVal + "% de rentabilidad total";
    else if (c.sellMode === "ma") sell = "vender 25% cada mes a " + c.sellVal + "× la MM de 200 semanas o más";
    else sell = "vender todo a -" + c.sellVal + "% desde el máximo de la posición";
    return buy + " · " + sell;
  }

  /* ---------------------------------------------------------------- render: table */
  function renderTable(ctx) {
    var body = els.rows;
    if (!body) return;
    body.innerHTML = "";

    var best = results.reduce(function (a, b) { return (!a || b.ret > a.ret) ? b : a; }, null);
    var cur = state.currency;

    results.forEach(function (r) {
      var tr = document.createElement("tr");
      if (r.id === "custom") tr.className = "bt-row-custom";
      if (best && r.id === best.id) tr.classList.add("is-best");

      var td0 = document.createElement("td");
      var nm = document.createElement("strong");
      nm.textContent = r.name;
      td0.appendChild(nm);
      if (best && r.id === best.id) {
        var b = document.createElement("span");
        b.className = "badge badge-up bt-best";
        b.textContent = "Mejor rentabilidad";
        td0.appendChild(b);
      }
      var rule = document.createElement("span");
      rule.className = "bt-rule";
      rule.textContent = r.rule;
      td0.appendChild(rule);
      tr.appendChild(td0);

      function cell(text, title, cls) {
        var td = document.createElement("td");
        td.textContent = text;
        if (title) td.title = title;
        if (cls) td.className = cls;
        return td;
      }
      tr.appendChild(cell(fmtMoney(r.invested, cur), fmtMoneyFull(r.invested, cur)));
      tr.appendChild(cell(fmtMoney(r.finalValue, cur), fmtMoneyFull(r.finalValue, cur)));
      tr.appendChild(cell(fmtMoney(r.profit, cur), fmtMoneyFull(r.profit, cur), r.profit >= 0 ? "bt-up" : "bt-down"));
      tr.appendChild(cell(fmtPct(r.ret, 1), "Rentabilidad total del periodo", r.ret >= 0 ? "bt-up" : "bt-down"));
      tr.appendChild(cell(r.cagr === null ? "—" : fmtPct(r.cagr, 1), "Tasa de crecimiento anual compuesta"));
      tr.appendChild(cell(fmtPct(r.mdd, 1), "Caída máxima del valor de la unidad (elimina el efecto del momento de aportar)", "bt-down"));
      tr.appendChild(cell(r.cashWeight.toFixed(0) + "%", "Peso final del efectivo"));
      tr.appendChild(cell(r.buys + " / " + r.sells, "Compras / ventas"));
      body.appendChild(tr);
    });

    if (els.tableNote) {
      var first = WEEKS[ctx.firstIdx];
      var last = WEEKS[ctx.finalIdx];
      var p0 = priceOf(first, cur);
      var p1 = priceOf(last, cur);
      els.tableNote.textContent = "Periodo " + fmtYm(ctx.start) + " – " + fmtYm(ctx.end) +
        " · " + ctx.months.length + " meses · Bitcoin " + fmtMoney(p0, cur) + " → " + fmtMoney(p1, cur) +
        " · El MDD de la estrategia se mide sobre el valor de la unidad, así que se elimina el efecto del momento de aportar (a diferencia de la caída del valor de la cuenta). Comisiones e impuestos supuestos en 0.";
    }
    if (els.rangeSummary) {
      els.rangeSummary.textContent = fmtYm(ctx.start) + " – " + fmtYm(ctx.end) + " · " +
        ctx.months.length + " meses · total invertido " + fmtMoneyFull(results[0] ? results[0].invested : 0, cur);
    }
  }

  /* ---------------------------------------------------------------- render: chart */
  function svgEl(name, attrs) {
    var n = document.createElementNS("http://www.w3.org/2000/svg", name);
    if (attrs) Object.keys(attrs).forEach(function (k) { n.setAttribute(k, attrs[k]); });
    return n;
  }

  function niceMax(v) {
    if (!(v > 0)) return 1;
    var exp = Math.pow(10, Math.floor(Math.log(v) / Math.LN10));
    var f = v / exp;
    var cands = [1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10];
    for (var i = 0; i < cands.length; i++) {
      if (f <= cands[i] + 1e-9) return cands[i] * exp;
    }
    return 10 * exp;
  }

  function niceStep(v) {
    if (!(v > 0)) return 1;
    var exp = Math.pow(10, Math.floor(Math.log(v) / Math.LN10));
    var f = v / exp;
    var cands = [1, 2, 2.5, 5, 10];
    for (var i = 0; i < cands.length; i++) {
      if (f <= cands[i] + 1e-9) return cands[i] * exp;
    }
    return 10 * exp;
  }

  function renderChart() {
    var box = els.chart;
    if (!box) return;
    box.innerHTML = "";
    if (!results.length) return;

    var series = results.filter(function (r) { return state.visible[r.id] !== false && r.points.length; });
    if (!series.length) {
      var empty = document.createElement("p");
      empty.className = "bt-chart-empty";
      empty.textContent = "Activa al menos una estrategia para dibujar el gráfico.";
      box.appendChild(empty);
      if (els.tip) els.tip.hidden = true;
      return;
    }

    var W = Math.max(280, Math.round(box.clientWidth || 680));
    var narrow = W < 520;
    var H = narrow ? 250 : 340;
    var pad = { l: narrow ? 40 : 54, r: narrow ? 20 : 24, t: 14, b: narrow ? 28 : 32 };
    var pw = W - pad.l - pad.r;
    var ph = H - pad.t - pad.b;

    var n = series[0].points.length;
    var lo = 0, hi = 0;
    series.forEach(function (s) {
      s.points.forEach(function (p) {
        if (p.ret < lo) lo = p.ret;
        if (p.ret > hi) hi = p.ret;
      });
    });
    if (hi < 1) hi = 1;

    var logMode = state.scale === "log";
    var tMin, tMax, ticks = [];
    if (logMode) {
      var rMin = Math.max(0.02, 1 + (lo - Math.abs(lo) * 0.06) / 100);
      var rMax = Math.max(1.02, 1 + (hi + hi * 0.06) / 100);
      tMin = Math.log(rMin) / Math.LN10;
      tMax = Math.log(rMax) / Math.LN10;
      var cands = [];
      for (var e = -2; e <= 4; e++) {
        [1, 2, 5].forEach(function (mm) { cands.push(mm * Math.pow(10, e)); });
      }
      var picked = cands.filter(function (r) { return r >= rMin * 0.999 && r <= rMax * 1.001; });
      if (picked.length > 6) picked = picked.filter(function (r) { return String(r)[0] !== "2"; });
      if (picked.length > 6) picked = picked.filter(function (r) { return String(r)[0] !== "5"; });
      picked.forEach(function (r) { ticks.push({ v: (r - 1) * 100 }); });
      if (!ticks.length) ticks = [{ v: 0 }];
    } else {
      var yMax = niceMax(hi * 1.06);
      var yMin = -niceMax(Math.abs(lo) * 1.06);
      if (yMin === 0) yMin = -1;
      var step = niceStep((yMax - yMin) / 4);
      var startTick = Math.ceil(yMin / step) * step;
      for (var tk = startTick; tk <= yMax + step * 0.001; tk += step) ticks.push({ v: tk });
      if (!ticks.length) ticks = [{ v: 0 }];
      tMin = yMin;
      tMax = yMax;
    }

    var svg = svgEl("svg", {
      viewBox: "0 0 " + W + " " + H,
      width: "100%",
      height: String(H),
      role: "img",
      "aria-label": "Gráfico de líneas de la rentabilidad acumulada por estrategia"
    });

    function xOf(i) { return pad.l + (n === 1 ? pw / 2 : (pw * i) / (n - 1)); }
    function T(v) {
      if (!logMode) return v;
      var r = Math.max(0.01, 1 + v / 100);
      return Math.log(r) / Math.LN10;
    }
    function yOf(v) { return pad.t + ph - ((T(v) - tMin) / (tMax - tMin)) * ph; }
    function yClamp(v) { return clamp(yOf(v), pad.t, pad.t + ph); }

    /* horizontal grid */
    ticks.forEach(function (tk) {
      var y = yOf(tk.v);
      svg.appendChild(svgEl("line", {
        x1: pad.l, y1: y, x2: pad.l + pw, y2: y,
        stroke: Math.abs(tk.v) < 1e-6 ? "#2c3d5a" : "#1a2436", "stroke-width": 1
      }));
      var t = svgEl("text", { x: pad.l - 6, y: y + 4, "text-anchor": "end", "font-size": narrow ? 9 : 10.5 });
      t.textContent = Math.round(tk.v) + "%";
      svg.appendChild(t);
    });

    /* vertical grid (years) */
    var yearsSeen = {};
    var yearStep = n > 90 ? 2 : 1;
    var lastYearLabel = null;
    for (var k = 0; k < n; k++) {
      var yv = series[0].points[k].d.slice(0, 4);
      if (yearsSeen[yv]) continue;
      yearsSeen[yv] = true;
      if (lastYearLabel !== null && (parseInt(yv, 10) - lastYearLabel) < yearStep) continue;
      lastYearLabel = parseInt(yv, 10);
      svg.appendChild(svgEl("line", {
        x1: xOf(k), y1: pad.t, x2: xOf(k), y2: pad.t + ph, stroke: "#141d2e", "stroke-width": 1
      }));
      var xt = svgEl("text", {
        x: xOf(k), y: pad.t + ph + (narrow ? 15 : 18), "text-anchor": "middle", "font-size": narrow ? 9 : 10.5
      });
      xt.textContent = yv;
      svg.appendChild(xt);
    }

    /* lines */
    series.forEach(function (s) {
      var d = "";
      s.points.forEach(function (p, idx) {
        d += (idx === 0 ? "M" : "L") + xOf(idx).toFixed(1) + " " + yClamp(p.ret).toFixed(1) + " ";
      });
      svg.appendChild(svgEl("path", {
        d: d.trim(), fill: "none", stroke: s.color, "stroke-width": s.id === "bench" ? 2.4 : 2,
        "stroke-linejoin": "round", "stroke-linecap": "round", opacity: s.id === "bench" ? 0.85 : 1
      }));
      var lastP = s.points[n - 1];
      svg.appendChild(svgEl("circle", {
        cx: xOf(n - 1), cy: yClamp(lastP.ret), r: 3,
        fill: s.color, stroke: "#0b1220", "stroke-width": 1.5
      }));
    });

    /* emphasise the 0% line */
    if (T(0) > tMin && T(0) < tMax) {
      svg.appendChild(svgEl("line", {
        x1: pad.l, y1: yOf(0), x2: pad.l + pw, y2: yOf(0),
        stroke: "#38506f", "stroke-width": 1.2, "stroke-dasharray": "4 4"
      }));
    }

    /* hover cursor */
    var cursor = svgEl("line", {
      x1: 0, y1: pad.t, x2: 0, y2: pad.t + ph, stroke: "#7d8ea3", "stroke-width": 1, opacity: 0
    });
    svg.appendChild(cursor);

    var overlay = svgEl("rect", {
      x: pad.l, y: pad.t, width: Math.max(1, pw), height: Math.max(1, ph),
      fill: "transparent", style: "cursor:crosshair"
    });
    svg.appendChild(overlay);

    box.appendChild(svg);

    var tip = els.tip;
    function hideTip() { if (tip) tip.hidden = true; cursor.setAttribute("opacity", "0"); }

    function showAt(clientX) {
      if (!tip) return;
      var rect = svg.getBoundingClientRect();
      var scale = rect.width / W;
      var xIn = (clientX - rect.left) / scale;
      var idx = n === 1 ? 0 : Math.round(((xIn - pad.l) / pw) * (n - 1));
      idx = clamp(idx, 0, n - 1);
      var cx = xOf(idx);
      cursor.setAttribute("x1", cx);
      cursor.setAttribute("x2", cx);
      cursor.setAttribute("opacity", "1");

      var rows = series.map(function (s) {
        return { name: s.name, color: s.color, ret: s.points[idx] ? s.points[idx].ret : null, v: s.points[idx] ? s.points[idx].v : null };
      }).sort(function (a, b) { return (b.ret || 0) - (a.ret || 0); });

      var date = series[0].points[idx] ? series[0].points[idx].d : "";
      var html = "<strong>" + date.replace(/-/g, ".") + "</strong>";
      rows.forEach(function (r) {
        html += '<span class="bt-tip-row"><i style="background:' + r.color + '"></i>' +
          '<em>' + r.name + "</em><b>" + fmtPct(r.ret, 1) + "</b></span>";
      });
      tip.innerHTML = html;
      tip.hidden = false;

      var wrapRect = els.chartWrap.getBoundingClientRect();
      var px = rect.left - wrapRect.left + cx * scale;
      var tw = tip.offsetWidth;
      var left = px + 14;
      if (left + tw > wrapRect.width - 4) left = px - tw - 14;
      tip.style.left = Math.max(4, left) + "px";
      tip.style.top = Math.max(4, rect.top - wrapRect.top + 8) + "px";
    }

    overlay.addEventListener("pointermove", function (e) { showAt(e.clientX); });
    overlay.addEventListener("pointerdown", function (e) { showAt(e.clientX); });
    overlay.addEventListener("pointerleave", hideTip);
    if (tip) tip.hidden = true;
  }

  /* ---------------------------------------------------------------- render: legend */
  function renderLegend() {
    var box = els.legend;
    if (!box) return;
    box.innerHTML = "";
    results.forEach(function (r) {
      var lb = document.createElement("label");
      lb.className = "bt-lg";
      var cb = document.createElement("input");
      cb.type = "checkbox";
      cb.checked = state.visible[r.id] !== false;
      cb.setAttribute("aria-label", r.name + ": mostrar en el gráfico");
      cb.addEventListener("change", function () {
        state.visible[r.id] = cb.checked;
        saveSettings();
        renderChart();
      });
      var i = document.createElement("i");
      i.style.background = r.color;
      var sp = document.createElement("span");
      sp.textContent = r.name;
      lb.appendChild(cb);
      lb.appendChild(i);
      lb.appendChild(sp);
      box.appendChild(lb);
    });
  }

  function renderKpis() {
    var box = els.kpis;
    if (!box || !WEEKS.length) return;
    box.innerHTML = "";
    var w = WEEKS[WEEKS.length - 1];
    var cur = state.currency;
    var price = priceOf(w, cur);
    var maPrice = w.m200 ? (cur === "krw" ? w.m200 * w.x : w.m200) : null;
    var items = [
      { k: "Cierre en la fecha", v: fmtMoneyFull(price, cur) },
      { k: "Desde el ATH", v: fmtPct(w.d, 1), cls: w.d < 0 ? "bt-down" : "bt-up" },
      { k: "MM de 200 semanas", v: maPrice ? fmtMoneyFull(maPrice, cur) : "—" },
      { k: "frente a la MM de 200 semanas", v: w.m200 ? (w.c / w.m200).toFixed(2) + "×" : "—" },
      { k: "frente al mínimo del ciclo", v: w.l ? (w.c / w.l).toFixed(2) + "×" : "—" }
    ];
    items.forEach(function (it) {
      var d = document.createElement("div");
      d.className = "bt-kpi";
      var k = document.createElement("span");
      k.className = "k";
      k.textContent = it.k;
      var v = document.createElement("span");
      v.className = "v" + (it.cls ? " " + it.cls : "");
      v.textContent = it.v;
      d.appendChild(k);
      d.appendChild(v);
      box.appendChild(d);
    });
    var note = document.createElement("p");
    note.className = "bt-kpi-note";
    note.textContent = "Cierre semanal de " + WEEKS[WEEKS.length - 1].w + " · ATH = cierre semanal más alto de los datos, mínimo del ciclo = cierre semanal más bajo tras ese máximo";
    box.appendChild(note);
  }

  /* ---------------------------------------------------------------- render all */
  function renderAll() {
    if (!WEEKS.length) return;
    var ctx = buildContext();
    viewStart = ctx.start;
    viewEnd = ctx.end;

    var list = STRATS.filter(function (s) { return s.id !== "custom" || state.custom.include; });
    results = list.map(function (s) { return runStrategy(s, ctx); });

    renderLegend();
    renderChart();
    renderTable(ctx);
    renderKpis();

    if (els.status) {
      els.status.textContent = "Datos reales " + META.firstDate.slice(0, 4) + "–" + META.lastDate.replace(/-/g, ".") + " · " + META.rows + " semanas";
    }
    if (els.lastDate) els.lastDate.textContent = META.lastDate.replace(/-/g, ".");
    if (els.lastDate2) els.lastDate2.textContent = META.lastDate.replace(/-/g, ".");
  }

  /* ---------------------------------------------------------------- sync controls */
  function syncControls() {
    if (els.preset) els.preset.value = state.preset;
    if (els.rangeFields) els.rangeFields.hidden = state.preset !== "custom";
    if (els.start && state.start) els.start.value = state.start;
    if (els.end && state.end) els.end.value = state.end;

    Array.prototype.forEach.call(document.querySelectorAll('input[name="btCur"]'), function (r) {
      r.checked = r.value === state.currency;
    });
    Array.prototype.forEach.call(document.querySelectorAll('input[name="btScale"]'), function (r) {
      r.checked = r.value === state.scale;
    });
    if (els.initial) els.initial.value = fmtInt(state.initial);
    if (els.monthly) els.monthly.value = fmtInt(state.monthly);

    if (els.customInclude) els.customInclude.checked = !!state.custom.include;
    if (els.customName) els.customName.textContent = state.custom.name || "Mi estrategia";
    if (els.buyMode) els.buyMode.value = state.custom.buyMode;
    if (els.sellMode) els.sellMode.value = state.custom.sellMode;
    syncValControls();
  }

  function syncValControls() {
    var c = state.custom;
    var buyCfg = valConfig("buy", c.buyMode);
    var sellCfg = valConfig("sell", c.sellMode);
    if (els.buyValField) els.buyValField.hidden = c.buyMode === "always";
    if (els.sellValField) els.sellValField.hidden = c.sellMode === "none";

    if (els.buyVal && buyCfg) els.buyVal.value = c.buyVal;
    if (els.buyRange && buyCfg) {
      els.buyRange.min = buyCfg.min; els.buyRange.max = buyCfg.max; els.buyRange.step = buyCfg.step;
      els.buyRange.value = clamp(c.buyVal, buyCfg.min, buyCfg.max);
    }
    if (els.sellVal && sellCfg) els.sellVal.value = c.sellVal;
    if (els.sellRange && sellCfg) {
      els.sellRange.min = sellCfg.min; els.sellRange.max = sellCfg.max; els.sellRange.step = sellCfg.step;
      els.sellRange.value = clamp(c.sellVal, sellCfg.min, sellCfg.max);
    }
    if (els.buyHelp) els.buyHelp.textContent = buyHelpText();
    if (els.sellHelp) els.sellHelp.textContent = sellHelpText();
  }

  function valConfig(kind, mode) {
    if (kind === "buy") {
      if (mode === "dd") return { min: 5, max: 90, step: 5 };
      if (mode === "ma") return { min: 0.5, max: 3, step: 0.1 };
      return null;
    }
    if (mode === "target") return { min: 10, max: 900, step: 10 };
    if (mode === "ma") return { min: 1, max: 5, step: 0.1 };
    if (mode === "trail") return { min: 5, max: 90, step: 5 };
    return null;
  }
  function buyHelpText() {
    var c = state.custom;
    if (c.buyMode === "always") return "Compra toda la aportación mensual cada mes.";
    if (c.buyMode === "dd") return "Compra todo el efectivo solo a -" + c.buyVal + "% o más desde el máximo histórico.";
    return "Compra todo el efectivo solo a o por debajo de " + c.buyVal + "× la MM de 200 semanas.";
  }
  function sellHelpText() {
    var c = state.custom;
    if (c.sellMode === "none") return "Compra y mantiene sin vender.";
    if (c.sellMode === "target") return "Vende el 20% de la posición cada mes cuando la rentabilidad total supera +" + c.sellVal + "%.";
    if (c.sellMode === "ma") return "Vende el 25% de la posición cada mes a " + c.sellVal + "× the 200-week MA or above.";
    return "Vende todo a -" + c.sellVal + "% desde el máximo de la posición y vuelve a entrar cuando se cumple de nuevo la regla de compra.";
  }

  /* ---------------------------------------------------------------- events */
  function bind() {
    var moneyTimer = null;
    if (els.preset) {
      els.preset.addEventListener("change", function () {
        state.preset = els.preset.value;
        if (state.preset === "custom") {
          var r = dataRange();
          if (!state.start) state.start = r.first;
          if (!state.end) state.end = r.last;
        }
        syncControls();
        saveSettings();
        renderAll();
      });
    }
    if (els.start) {
      els.start.addEventListener("change", function () {
        state.start = els.start.value || state.start;
        renderAll(); saveSettings();
      });
    }
    if (els.end) {
      els.end.addEventListener("change", function () {
        state.end = els.end.value || state.end;
        renderAll(); saveSettings();
      });
    }

    Array.prototype.forEach.call(document.querySelectorAll('input[name="btCur"]'), function (r) {
      r.addEventListener("change", function () {
        if (!r.checked) return;
        money[state.currency] = { initial: state.initial, monthly: state.monthly };
        state.currency = r.value;
        state.initial = money[r.value].initial;
        state.monthly = money[r.value].monthly;
        syncControls();
        saveSettings();
        renderAll();
      });
    });

    Array.prototype.forEach.call(document.querySelectorAll('input[name="btScale"]'), function (r) {
      r.addEventListener("change", function () {
        if (!r.checked) return;
        state.scale = r.value === "log" ? "log" : "linear";
        saveSettings();
        renderChart();
      });
    });

    [["initial", els.initial], ["monthly", els.monthly]].forEach(function (pair) {
      var key = pair[0], input = pair[1];
      if (!input) return;
      input.addEventListener("input", function () {
        var v = parseInt(String(input.value).replace(/[^\d]/g, ""), 10);
        state[key] = isNaN(v) ? 0 : v;
        clearTimeout(moneyTimer);
        moneyTimer = setTimeout(function () { if (WEEKS.length) renderAll(); }, 350);
      });
      input.addEventListener("blur", function () {
        input.value = fmtInt(state[key]);
        money[state.currency][key] = state[key];
        saveSettings();
        renderAll();
      });
    });

    if (els.customInclude) {
      els.customInclude.addEventListener("change", function () {
        state.custom.include = els.customInclude.checked;
        saveSettings();
        renderAll();
      });
    }
    if (els.buyMode) {
      els.buyMode.addEventListener("change", function () {
        state.custom.buyMode = els.buyMode.value;
        var cfg = valConfig("buy", state.custom.buyMode);
        if (cfg) {
          if (state.custom.buyMode === "ma" && state.custom.buyVal > 3) state.custom.buyVal = 1;
          if (state.custom.buyMode === "dd" && state.custom.buyVal < 5) state.custom.buyVal = 30;
        }
        syncValControls();
        saveSettings();
        renderAll();
      });
    }
    if (els.sellMode) {
      els.sellMode.addEventListener("change", function () {
        state.custom.sellMode = els.sellMode.value;
        if (state.custom.sellMode === "target" && state.custom.sellVal < 10) state.custom.sellVal = 100;
        if (state.custom.sellMode === "ma" && (state.custom.sellVal < 1 || state.custom.sellVal > 5)) state.custom.sellVal = 2.5;
        if (state.custom.sellMode === "trail" && state.custom.sellVal > 90) state.custom.sellVal = 20;
        syncValControls();
        saveSettings();
        renderAll();
      });
    }

    [["buy", els.buyVal, els.buyRange], ["sell", els.sellVal, els.sellRange]].forEach(function (t) {
      var kind = t[0], num = t[1], rng = t[2];
      function apply(v) {
        var cfg = valConfig(kind, kind === "buy" ? state.custom.buyMode : state.custom.sellMode);
        if (!cfg) return;
        var parsed = parseFloat(v);
        if (isNaN(parsed)) return;
        parsed = clamp(parsed, cfg.min, cfg.max);
        parsed = Math.round(parsed / cfg.step) * cfg.step;
        parsed = Math.round(parsed * 100) / 100;
        if (kind === "buy") state.custom.buyVal = parsed; else state.custom.sellVal = parsed;
        if (num) num.value = parsed;
        if (rng) rng.value = parsed;
        if (els.buyHelp) els.buyHelp.textContent = buyHelpText();
        if (els.sellHelp) els.sellHelp.textContent = sellHelpText();
        saveSettings();
        renderAll();
      }
      if (rng) rng.addEventListener("input", function () { apply(rng.value); });
      if (num) num.addEventListener("change", function () { apply(num.value); });
    });

    var t = null;
    window.addEventListener("resize", function () {
      clearTimeout(t);
      t = setTimeout(function () { renderChart(); }, 180);
    });
  }

  /* ---------------------------------------------------------------- external API (my strategy / share links) */
  function applyParams(bt, name, opts) {
    if (!bt || typeof bt !== "object") return false;
    var buyModes = { always: 1, dd: 1, ma: 1 };
    var sellModes = { none: 1, target: 1, ma: 1, trail: 1 };
    if (buyModes[bt.buyMode]) state.custom.buyMode = bt.buyMode;
    if (sellModes[bt.sellMode]) state.custom.sellMode = bt.sellMode;
    if (isNum(bt.buyVal)) state.custom.buyVal = clamp(bt.buyVal, 0.1, 900);
    if (isNum(bt.sellVal)) state.custom.sellVal = clamp(bt.sellVal, 0.1, 900);
    state.custom.include = true;
    if (name && String(name).trim()) state.custom.name = String(name).trim().slice(0, 40);

    syncControls();
    saveSettings();
    if (WEEKS.length) renderAll();

    if (els.customNote) {
      els.customNote.hidden = false;
      els.customNote.textContent = "Se aplicaron las reglas del backtest de «" + (state.custom.name || "Mi estrategia") + "». Cambia la regla de compra o de venta y el resultado se recalcula al instante.";
    }
    if (opts && opts.scroll && els.section && els.section.scrollIntoView) {
      els.section.scrollIntoView({ behavior: "smooth", block: "start" });
    }
    return true;
  }

  function getParams() {
    var c = state.custom;
    return { buyMode: c.buyMode, buyVal: c.buyVal, sellMode: c.sellMode, sellVal: c.sellVal };
  }

  /* ---------------------------------------------------------------- start */
  function init() {
    els = {
      section: $("backtest"),
      status: $("btDataBadge"),
      preset: $("btPreset"),
      rangeFields: $("btRangeFields"),
      start: $("btStart"),
      end: $("btEnd"),
      initial: $("btInitial"),
      monthly: $("btMonthly"),
      customInclude: $("btCustomInclude"),
      customName: $("btCustomName"),
      buyMode: $("btBuyMode"),
      buyVal: $("btBuyVal"),
      buyRange: $("btBuyRange"),
      buyValField: $("btBuyValField"),
      buyHelp: $("btBuyHelp"),
      sellMode: $("btSellMode"),
      sellVal: $("btSellVal"),
      sellRange: $("btSellRange"),
      sellValField: $("btSellValField"),
      sellHelp: $("btSellHelp"),
      customNote: $("btCustomNote"),
      legend: $("btLegend"),
      kpis: $("btKpis"),
      chart: $("btChartBox"),
      chartWrap: $("btChartWrap"),
      tip: $("btTip"),
      rows: $("btRows"),
      tableNote: $("btTableNote"),
      rangeSummary: $("btRangeSummary"),
      lastDate: $("btLastDate"),
      lastDate2: $("btLastDate2")
    };
    if (!els.section) return;

    loadSettings();

    window.BTCBacktest = {
      applyParams: applyParams,
      getParams: getParams,
      getCustomName: function () { return state.custom.name || "Mi estrategia"; },
      ready: false,
      hasData: function () { return WEEKS.length > 0; },
      results: function () { return results; }
    };

    if (!window.fetch) {
      if (els.status) els.status.textContent = "Este navegador no puede ejecutar el simulador";
      return;
    }

    fetch(DATA_URL, { cache: "no-cache" })
      .then(function (res) {
        if (!res.ok) throw new Error("HTTP " + res.status);
        return res.json();
      })
      .then(function (data) {
        if (!data || !data.weeks || !data.weeks.length) throw new Error("invalid data format");
        META = data.meta || {};
        WEEKS = data.weeks.filter(function (w) {
          return w && typeof w.w === "string" && isNum(w.c) && isNum(w.x);
        });
        WEEK_DATES = WEEKS.map(function (w) { return w.w; });
        if (!WEEKS.length) throw new Error("no usable weekly data");

        var r = dataRange();
        if (state.preset === "custom") {
          if (!state.start || state.start < r.first) state.start = r.first;
          if (!state.end || state.end > r.last || state.end < state.start) state.end = r.last;
        }
        if (!state.end) state.end = r.last;

        syncControls();
        bind();
        renderAll();
        window.BTCBacktest.ready = true;
        try {
          document.dispatchEvent(new CustomEvent("btc:backtest-ready"));
        } catch (e) { /* old browsers */ }
      })
      .catch(function (err) {
        if (els.status) els.status.textContent = "No se pudieron cargar los datos de precio";
        if (els.rows) {
          els.rows.innerHTML = "";
          var tr = document.createElement("tr");
          var td = document.createElement("td");
          td.colSpan = 9;
          td.className = "bt-error";
          td.textContent = "No se pudieron cargar los datos históricos de precio (" + (err && err.message ? err.message : "unknown error") +
            "). Actualiza la página o inténtalo en un momento.";
          tr.appendChild(td);
          els.rows.appendChild(tr);
        }
        if (window.console && console.warn) console.warn("[backtest]", err);
      });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
