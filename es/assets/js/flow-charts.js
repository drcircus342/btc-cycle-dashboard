/* ==========================================================================
   flow-charts.js — 마켓 플로우 카드 3종 (index.html / en/index.html #market-flow)
   1) 코인베이스 프리미엄   2) 김치 프리미엄   3) 미국 현물 ETF 순유입
   · 데이터: assets/data/flow-metrics.json (tools/build-flow-metrics.py)
   · 접속할 때 코인베이스·바이낸스·업비트 현재가를 한 번만 가볍게 받아
     두 프리미엄의 오늘 값을 보정한다. 실패하면 저장된 값 그대로 표시한다.
   · 막대는 0선을 가운데 두고 오른쪽이 위(프리미엄·순유입), 아래가 마이너스.
   ========================================================================== */
(function () {
  "use strict";

  var C = window.BCChart;
  if (!C) return;
  var SEC = document.getElementById("market-flow");
  if (!SEC) return;

  /* @@FLOW-TX@@ */
  var TX = {
    tagCbUp: "Compradores de EE. UU. pagan más",
    tagCbDown: "Vendedores de EE. UU. dominan",
    tagCbFlat: "Sin prima clara",
    tagKiHot: "Corea sobrecalentada",
    tagKiUp: "Demanda coreana por delante",
    tagKiFlat: "Casi sin prima",
    tagKiNeg: "Descuento en Corea",
    tagEtfIn: "{n} días de entradas",
    tagEtfIn1: "Entrada neta",
    tagEtfOut: "{n} días de salidas",
    tagEtfOut1: "Salida neta",
    tagEtfFlat: "Sin cambios",
    noteCbUp: "Las instituciones y los particulares de EE. UU. pagan más que el precio global.",
    noteCbDown: "En EE. UU. se paga menos que el precio global: señal de demanda débil.",
    noteCbFlat: "El precio en EE. UU. está alineado con el global: ninguna señal clara.",
    noteKiHot: "Corea cotiza {v} por encima del precio global convertido. Más del 3% suele señalar sobrecalentamiento a corto plazo.",
    noteKiUp: "Corea cotiza {v} por encima del precio global convertido.",
    noteKiFlat: "Corea cotiza en línea con el precio global: la prima minorista casi ha desaparecido.",
    noteKiNeg: "Corea cotiza {v} por debajo del precio global convertido: la demanda local se ha enfriado.",
    noteEtfIn: "{a} de entrada neta en los últimos 5 días de negociación: el dinero de los fondos vuelve.",
    noteEtfOut: "{a} de salida neta en los últimos 5 días de negociación: el dinero de los fondos sale.",
    noteEtfMix: "{a} en los últimos 5 días de negociación: entradas y salidas mezcladas.",
    footCb: "Media de 5 días {a}{s} · {n} de 30 días con prima",
    footKi: "Media de 5 días {a}{s} · máximo de 30 días {h}",
    streakPos: "{n} días en positivo",
    streakNeg: "{n} días en negativo",
    footEtf: "Total de 30 días {a} · {n} de 30 días con entrada",
    prev: "vs ayer · {p} → {v}",
    prevLive: "vs ayer · {p} → {v} (en vivo)",
    readAvg: "Media de {n} días {a}",
    readPoint: "{d} · {v} · {dd}",
    today: "hoy",
    live: "en vivo",
    etfDate: "ETF {d}",
    asOf: "al {d}",
    pp: "p.p.",
    fail: "No se pudieron cargar los datos de flujo. Recarga la página."
  };
  /* @@FLOW-TX-END@@ */

  var METRICS = [
    { key: "coinbase", id: "Cb", unit: "pct", live: true },
    { key: "kimchi", id: "Ki", unit: "pct", live: true },
    { key: "etf", id: "Etf", unit: "usd", live: false }
  ];

  function el(id) { return document.getElementById(id); }
  function txt(id, s) { var e = el(id); if (e) e.textContent = s; }
  function setCls(id, base, cls) { var e = el(id); if (e) e.className = base + (cls ? " is-" + cls : ""); }
  function sign(v) { return v > 0 ? "up" : v < 0 ? "down" : "flat"; }
  function isZero(v, unit) { return Math.abs(v) < (unit === "usd" ? 0.5 : 0.005); }

  function pctText(v) {
    if (v === null || v === undefined || !isFinite(v)) return "—";
    return (v > 0 ? "+" : v < 0 ? "−" : "") + Math.abs(v).toFixed(2) + "%";
  }

  function usdText(m) {
    if (m === null || m === undefined || !isFinite(m)) return "—";
    var a = Math.abs(m), s = m > 0 ? "+" : (m < 0 ? "−" : "");
    if (a >= 1000) return s + "$" + (a / 1000).toFixed(1) + "B";
    return s + "$" + Math.round(a).toLocaleString("en-US") + "M";
  }

  function valText(v, unit) { return unit === "usd" ? usdText(v) : pctText(v); }

  function deltaText(d, unit) {
    if (d === null || d === undefined || !isFinite(d) || isZero(d, unit)) {
      return "— " + (unit === "usd" ? "$0M" : "0.00" + TX.pp);
    }
    var a = Math.abs(d), sign = d > 0 ? "+" : "−";
    var s = unit === "usd"
      ? (a >= 1000 ? "$" + (a / 1000).toFixed(1) + "B" : "$" + Math.round(a).toLocaleString("en-US") + "M")
      : a.toFixed(2) + TX.pp;
    return (d > 0 ? "▲ " : "▼ ") + sign + s;
  }

  function dLabel(iso) { return iso ? iso.slice(5, 7) + "." + iso.slice(8, 10) : ""; }

  /* 며칠째 같은 부호인지 — 프리미엄 카드의 요약줄에 붙인다 */
  function streakTxt(m) {
    var st = m.streak || 0;
    if (st < 2) return "";
    var t = m.latest > 0 ? TX.streakPos : TX.streakNeg;
    return " · " + t.replace("{n}", st);
  }

  /* ------------------------------------------------------------- 카드 문구 */
  function describe(key, m, unit) {
    var v = m.latest, out = {};
    var av = Math.abs(v).toFixed(1) + "%";
    if (key === "coinbase") {
      var up = v >= 0.05, dn = v <= -0.05;
      out.tag = up ? TX.tagCbUp : dn ? TX.tagCbDown : TX.tagCbFlat;
      out.tagCls = up ? "green" : dn ? "red" : "yellow";
      out.note = up ? TX.noteCbUp : dn ? TX.noteCbDown : TX.noteCbFlat;
      out.foot = TX.footCb.replace("{a}", valText(m.avg5, unit)).replace("{n}", m.upDays30)
        .replace("{s}", streakTxt(m));
    } else if (key === "kimchi") {
      var hot = v >= 3, ahead = v >= 0.5, neg = v < -0.5;
      out.tag = hot ? TX.tagKiHot : ahead ? TX.tagKiUp : neg ? TX.tagKiNeg : TX.tagKiFlat;
      out.tagCls = hot ? "orange" : ahead ? "green" : neg ? "red" : "yellow";
      out.note = (hot ? TX.noteKiHot : ahead ? TX.noteKiUp : neg ? TX.noteKiNeg : TX.noteKiFlat).replace("{v}", av);
      out.foot = TX.footKi.replace("{a}", valText(m.avg5, unit)).replace("{h}", valText(m.max30, unit))
        .replace("{s}", streakTxt(m));
    } else {
      var st = m.streak || 0, inflow = v > 0, outflow = v < 0;
      out.tag = inflow ? (st >= 2 ? TX.tagEtfIn.replace("{n}", st) : TX.tagEtfIn1)
        : outflow ? (st >= 2 ? TX.tagEtfOut.replace("{n}", st) : TX.tagEtfOut1) : TX.tagEtfFlat;
      out.tagCls = inflow ? "green" : outflow ? "red" : "yellow";
      var s5 = m.sum5;
      out.note = (isZero(s5, "usd") ? TX.noteEtfMix : s5 > 0 ? TX.noteEtfIn : TX.noteEtfOut)
        .replace("{a}", usdText(s5));
      out.foot = TX.footEtf.replace("{a}", usdText(m.sum30)).replace("{n}", m.upDays30);
    }
    out.valCls = isZero(v, unit) ? "flat" : sign(v);
    out.deltaTxt = deltaText(m.delta, unit);
    out.deltaCls = (m.delta === null || m.delta === undefined) ? "flat" : isZero(m.delta, unit) ? "flat" : sign(m.delta);
    out.prevTxt = (m.prev === null || m.prev === undefined) ? ""
      : (m.live ? TX.prevLive : TX.prev).replace("{p}", valText(m.prev, unit)).replace("{v}", valText(v, unit));
    out.read = TX.readAvg.replace("{n}", m.days).replace("{a}", valText(m.avg30, unit));
    return out;
  }

  /* ------------------------------------------------------------- 막대 그래프 */
  function bars(m, unit) {
    var W = 320, H = 106, top = 11, bot = 17, left = 3, right = 40;
    var vals = m.values || [], dates = m.dates || [];
    var n = vals.length;
    if (!n) return "";
    var maxAbs = 0, i;
    for (i = 0; i < n; i++) maxAbs = Math.max(maxAbs, Math.abs(vals[i]));
    if (!(maxAbs > 0)) maxAbs = unit === "usd" ? 100 : 0.1;
    maxAbs *= 1.08;
    var pw = W - left - right, ph = H - top - bot, zero = top + ph / 2;
    var step = pw / n, bw = Math.min(9, Math.max(2.4, step * 0.62));
    var s = '<svg viewBox="0 0 ' + W + " " + H + '" width="100%" height="' + H +
      '" class="cyc-svg" aria-hidden="true" focusable="false">';
    s += '<rect x="' + (left + (n - 1) * step).toFixed(1) + '" y="' + top + '" width="' + step.toFixed(1) +
      '" height="' + ph.toFixed(1) + '" fill="rgba(232,238,248,.055)" rx="2"/>';
    s += '<line x1="' + left + '" y1="' + zero.toFixed(1) + '" x2="' + (left + pw).toFixed(1) +
      '" y2="' + zero.toFixed(1) + '" stroke="rgba(148,163,184,.42)" stroke-width="1"/>';
    for (i = 0; i < n; i++) {
      var v = vals[i];
      var x = left + i * step + (step - bw) / 2;
      var h = Math.abs(v) / maxAbs * (ph / 2);
      if (h < 1.3) h = 1.3;
      var y = v >= 0 ? zero - h : zero;
      var last = i === n - 1;
      s += '<rect class="flow-bar" data-i="' + i + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) +
        '" width="' + bw.toFixed(1) + '" height="' + h.toFixed(1) + '" rx="1.1" fill="' +
        (v >= 0 ? "#22c55e" : "#ef4444") + '" fill-opacity="' + (last ? ".98" : ".7") + '"' +
        (last ? ' stroke="#e8eef8" stroke-width=".85"' : "") + '/>';
    }
    /* 눈금: 위·아래 최대값과 0 */
    var sc = valText(maxAbs, unit), scN = valText(-maxAbs, unit);
    s += '<text x="' + (left + pw + 4).toFixed(1) + '" y="' + (top + 4) + '" fill="#6b7c93" font-size="8.5">' + C.esc(sc) + "</text>";
    s += '<text x="' + (left + pw + 4).toFixed(1) + '" y="' + (zero + 9).toFixed(1) + '" fill="#4b5a70" font-size="8.5">0</text>';
    s += '<text x="' + (left + pw + 4).toFixed(1) + '" y="' + (H - bot + 2) + '" fill="#6b7c93" font-size="8.5">' + C.esc(scN) + "</text>";
    /* 날짜: 왼쪽 첫날 · 오른쪽 최근일(오늘이면 '오늘') */
    s += '<text x="' + left + '" y="' + (H - 3) + '" fill="#6b7c93" font-size="9">' + C.esc(dLabel(dates[0])) + "</text>";
    s += '<text x="' + (left + pw).toFixed(1) + '" y="' + (H - 3) + '" text-anchor="end" fill="#93a3b8" font-size="9" font-weight="700">' +
      C.esc(m.provisional || m.live ? TX.today : dLabel(dates[n - 1])) + "</text>";
    return s + "</svg>";
  }

  function drawChart(mt, m) {
    var host = el("flow" + mt.id + "Chart");
    if (!host) return;
    host.innerHTML = bars(m, mt.unit);
    var svg = host.querySelector("svg");
    var read = el("flow" + mt.id + "Read");
    if (!svg || !read) return;
    var base = TX.readAvg.replace("{n}", m.days).replace("{a}", valText(m.avg30, mt.unit));
    read.textContent = base;
    function show(e) {
      var t = e.target;
      var i = t && t.getAttribute ? t.getAttribute("data-i") : null;
      if (i === null) return;
      i = parseInt(i, 10);
      var v = m.values[i], p = i > 0 ? m.values[i - 1] : null;
      var dd = p === null ? "" : deltaText(v - p, mt.unit);
      read.textContent = TX.readPoint.replace("{d}", dLabel(m.dates[i]))
        .replace("{v}", valText(v, mt.unit)).replace("{dd}", dd).replace(" ·  · ", " · ");
    }
    svg.addEventListener("pointermove", show);
    svg.addEventListener("pointerdown", show);
    svg.addEventListener("pointerleave", function () { read.textContent = base; });
    svg.addEventListener("pointerup", function () { read.textContent = base; });
  }

  function paint(mt, m) {
    if (!m || m.latest === undefined) return;
    var o = describe(mt.key, m, mt.unit);
    var pre = "flow" + mt.id;
    txt(pre + "Val", valText(m.latest, mt.unit));
    setCls(pre + "Val", "flow-val", o.valCls);
    txt(pre + "Delta", o.deltaTxt);
    setCls(pre + "Delta", "flow-delta", o.deltaCls);
    txt(pre + "Prev", o.prevTxt);
    txt(pre + "Tag", o.tag);
    setCls(pre + "Tag", "flow-tag", o.tagCls);
    txt(pre + "Note", o.note);
    txt(pre + "Foot", o.foot);
    var read = el(pre + "Read");
    if (read) read.textContent = o.read;
    drawChart(mt, m);
  }

  /* --------------------------------------------------- 실시간 프리미엄 보정 */
  function getJSON(url) {
    return fetch(url, { cache: "no-store" }).then(function (r) {
      if (!r.ok) throw new Error(r.status);
      return r.json();
    });
  }

  function applyLive(m, v, today) {
    if (!m || !isFinite(v)) return false;
    if (m.latestDate === today) {
      m.values[m.values.length - 1] = Math.round(v * 1000) / 1000;
    } else {
      m.dates.push(today);
      m.values.push(Math.round(v * 1000) / 1000);
      m.days = m.values.length;
    }
    m.latest = Math.round(v * 1000) / 1000;
    m.latestDate = today;
    m.provisional = true;
    m.live = true;
    if (m.prev !== null && m.prev !== undefined) m.delta = Math.round((m.latest - m.prev) * 1000) / 1000;
    return true;
  }

  /* 같은 방문 안에서 페이지를 옮겨 다닐 때 같은 시세를 다시 받지 않는다
     (업비트 공개 API는 호출 제한이 있어 429가 날 수 있다). */
  var CACHE_KEY = "bcFlowLive1";

  function cachedPrices() {
    try {
      var raw = window.sessionStorage.getItem(CACHE_KEY);
      if (!raw) return null;
      var o = JSON.parse(raw);
      return (o && Date.now() - o.t < 600000) ? o : null;
    } catch (e) { return null; }
  }

  function keepPrices(px) {
    try {
      window.sessionStorage.setItem(CACHE_KEY, JSON.stringify({
        t: Date.now(), cb: px.cb, bn: px.bn, up: px.up
      }));
    } catch (e) { /* 저장할 수 없는 브라우저 */ }
  }

  function liveOverlay(data) {
    var px = cachedPrices();
    if (px) { applyPrices(data, px); return; }
    var live = { cb: null, bn: null, up: null };
    var jobs = [
      getJSON("https://api.exchange.coinbase.com/products/BTC-USD/ticker")
        .then(function (t) { live.cb = parseFloat(t.price); }, function () { }),
      getJSON("https://data-api.binance.vision/api/v3/ticker/price?symbol=BTCUSDT")
        .then(function (t) { live.bn = parseFloat(t.price); }, function () { }),
      getJSON("https://api.upbit.com/v1/ticker?markets=KRW-BTC")
        .then(function (t) { live.up = parseFloat(t[0].trade_price); }, function () { })
    ];
    Promise.all(jobs).then(function () {
      keepPrices(live);          /* 실패해도 10분간은 다시 부르지 않는다 */
      applyPrices(data, live);
    });
  }

  function applyPrices(data, px) {
    var today = new Date().toISOString().slice(0, 10);
    var fx = data.kimchi && data.kimchi.fx ? data.kimchi.fx.usdkrw : null;
    var cb = METRICS[0], ki = METRICS[1];
    if (px.cb && px.bn && applyLive(data.coinbase, (px.cb / px.bn - 1) * 100, today)) {
      paint(cb, data.coinbase);
      var chip = el("flowCbLive");
      if (chip) { chip.hidden = false; chip.textContent = TX.live; }
    }
    if (px.up && px.bn && fx && applyLive(data.kimchi, (px.up / (px.bn * fx) - 1) * 100, today)) {
      paint(ki, data.kimchi);
      var chip2 = el("flowKiLive");
      if (chip2) { chip2.hidden = false; chip2.textContent = TX.live; }
    }
  }

  /* ------------------------------------------------------------------ 시작 */
  var LANG = String(document.documentElement.lang || "ko").slice(0, 2).toLowerCase();
  var MON = {
    en: ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    es: ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
  };

  function fmtDate(iso) {
    if (!iso) return "";
    var y = iso.slice(0, 4), m = parseInt(iso.slice(5, 7), 10), d = parseInt(iso.slice(8, 10), 10);
    if (LANG === "en") return MON.en[m - 1] + " " + d + ", " + y;
    if (LANG === "es") return d + " " + MON.es[m - 1] + " " + y;
    if (LANG === "de") return (d < 10 ? "0" : "") + d + "." + (m < 10 ? "0" : "") + m + "." + y;
    if (LANG === "ja") return y + "年" + m + "月" + d + "日";
    return y + "." + (m < 10 ? "0" : "") + m + "." + (d < 10 ? "0" : "") + d;
  }

  function asOfText(iso, etfIso) {
    if (!iso) return "";
    return TX.asOf.replace("{d}", fmtDate(iso)) +
      (etfIso ? " · " + TX.etfDate.replace("{d}", fmtDate(etfIso)) : "");
  }

  C.fetchJson(C.dataUrl("assets/data/flow-metrics.json")).then(function (data) {
    data = data || {};
    METRICS.forEach(function (mt) { paint(mt, data[mt.key]); });
    var asof = el("flowAsOf");
    if (asof) {
      var dates = [data.coinbase, data.kimchi]
        .filter(function (m) { return m && m.latestDate; })
        .map(function (m) { return m.latestDate; })
        .sort();
      if (dates.length) asof.textContent = asOfText(dates[dates.length - 1], data.etf && data.etf.latestDate);
    }
    liveOverlay(data);
  }, function () {
    txt("flowSrc", TX.fail);
  });
})();
