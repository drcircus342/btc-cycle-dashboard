/* ==========================================================================
   price-chart.js — 대시보드 상단 '가격 흐름 위의 지금 위치' · 과거 저점 비교 차트
   · assets/data/btc-history.json 주봉 종가 + 실시간 현재가(btc-data.js)
   · 현재가를 점선·마커·라벨로 강조해 고점 대비 위치를 한눈에 보여 준다.
   ========================================================================== */
(function () {
  "use strict";

  var C = window.BCChart, D = window.BTCData;
  if (!C) return;

  var host = document.getElementById("priceChart");
  if (!host) return;

    /* @@TX1@@ */
  var TX = {
    tabCycle: "Este ciclo",
    tabAll: "Los 11 años",
    legendNow: "Ahora",
    legendAth: "Máximo histórico",
    legendArea: "Cierre semanal",
    nowLabel: "Ahora",
    athLabel: "Máximo histórico",
    fromAth: "Desde el ATH",
    fail: "No se pudieron cargar los datos de precio. Recarga la página.",
    aria: "cierres semanales de Bitcoin con el precio actual marcado con línea discontinua"
  };
  /* @@TX1-END@@ */

  var HISTORY = [];
  var range = "cycle";
  var CYCLE_START = "2024-04-01";
  var ATH = { date: "2025-10-06", usd: 126080 };

  function livePrice() {
    var d = D && D.state && D.state.data;
    if (d && isFinite(d.usd) && d.usd > 0) return d;
    return null;
  }

  function series() {
    var pts = [];
    var from = range === "all" ? "0000" : CYCLE_START;
    HISTORY.forEach(function (w) {
      if (w.w < from) return;
      pts.push({ d: w.w, v: w.c });
    });
    var live = livePrice();
    if (live) {
      var today = new Date().toISOString().slice(0, 10);
      if (pts.length && pts[pts.length - 1].d >= today) pts[pts.length - 1].v = live.usd;
      else pts.push({ d: today, v: live.usd });
    }
    return pts;
  }

  function timeOf(s) { return Date.parse(s + "T00:00:00Z"); }

  function render(width) {
    if (!HISTORY.length) return;
    var pts = series();
    if (pts.length < 2) return;

    var W = Math.max(280, width);
    var narrow = W < 560;
    var H = narrow ? 236 : 320;
    var pad = { l: narrow ? 40 : 50, r: narrow ? 20 : 26, t: 20, b: 30 };
    var vMin = Infinity, vMax = 0;
    pts.forEach(function (p) { if (p.v < vMin) vMin = p.v; if (p.v > vMax) vMax = p.v; });
    if (range === "all") vMax = Math.max(vMax, ATH.usd);
    var lo = vMin * (range === "all" ? 0.7 : 0.82);
    var hi = vMax * (range === "all" ? 1.35 : 1.22);
    var tMin = timeOf(pts[0].d), tMax = timeOf(pts[pts.length - 1].d);
    if (tMax === tMin) tMax = tMin + 86400000;

    function X(t) { return pad.l + (t - tMin) / (tMax - tMin) * (W - pad.l - pad.r); }
    function Y(v) {
      var a = Math.log(Math.max(v, lo)) - Math.log(lo);
      var b = Math.log(hi) - Math.log(lo);
      return pad.t + (1 - a / b) * (H - pad.t - pad.b);
    }

    var s = [];
    s.push('<svg viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="' + C.esc(TX.aria) + '">');
    s.push('<defs><linearGradient id="pcArea" x1="0" y1="0" x2="0" y2="1">' +
      '<stop offset="0%" stop-color="#f7931a" stop-opacity="0.32"/>' +
      '<stop offset="100%" stop-color="#f7931a" stop-opacity="0"/></linearGradient></defs>');

    /* y 눈금 — 글자가 겹치지 않을 만큼만 */
    var lastY = -99;
    C.logTicks(lo, hi).forEach(function (t) {
      var y = Y(t);
      if (y < pad.t - 2 || y > H - pad.b + 2) return;
      if (lastY > -50 && Math.abs(y - lastY) < 24) return;
      lastY = y;
      s.push('<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) +
        '" stroke="#1a2436" stroke-width="1"/>');
      s.push('<text x="' + (pad.l - 8) + '" y="' + (y + 4).toFixed(1) + '" font-size="11" text-anchor="end">' +
        C.usdShort(t) + "</text>");
    });

    /* x 눈금 — 기간이 짧으면 반기, 길면 연도 */
    var y0 = new Date(tMin).getUTCFullYear(), y1 = new Date(tMax).getUTCFullYear();
    var spanYears = (tMax - tMin) / 31557600000;
    var ticksX = [];
    var pad2 = function (n) { return (n < 10 ? "0" : "") + n; };
    if (spanYears <= 3.2) {
      for (var yy = y0; yy <= y1; yy++) {
        [0, 6].forEach(function (m) {
          var tm = Date.UTC(yy, m, 1);
          if (tm >= tMin && tm <= tMax) ticksX.push({ t: tm, lab: String(yy).slice(2) + "." + pad2(m + 1) });
        });
      }
    } else {
      var stepY = Math.max(1, Math.ceil(spanYears / (narrow ? 4 : 7)));
      for (var yy2 = y0; yy2 <= y1; yy2 += stepY) {
        var t2 = Date.UTC(yy2, 0, 1);
        if (t2 >= tMin && t2 <= tMax) ticksX.push({ t: t2, lab: "'" + String(yy2).slice(2) });
      }
    }
    ticksX.forEach(function (tk) {
      var x = X(tk.t);
      s.push('<line x1="' + x.toFixed(1) + '" y1="' + pad.t + '" x2="' + x.toFixed(1) + '" y2="' + (H - pad.b) +
        '" stroke="#141d2d" stroke-width="1"/>');
      s.push('<text x="' + x.toFixed(1) + '" y="' + (H - pad.b + 17) + '" font-size="11" text-anchor="middle">' + tk.lab + "</text>");
    });

    /* 영역 + 선 */
    var dLine = "";
    pts.forEach(function (p, i) {
      dLine += (i ? " L" : "M") + X(timeOf(p.d)).toFixed(1) + " " + Y(p.v).toFixed(1);
    });
    var lastX = X(timeOf(pts[pts.length - 1].d));
    s.push('<path d="' + dLine + " L" + lastX.toFixed(1) + " " + (H - pad.b) + " L" + X(tMin).toFixed(1) + " " +
      (H - pad.b) + ' Z" fill="url(#pcArea)"/>');
    s.push('<path d="' + dLine + '" fill="none" stroke="#f7931a" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/>');

    /* 사상 최고가 마커 (전체 보기에서만) */
    if (range === "all") {
      var ax = X(timeOf(ATH.date)), ay = Y(ATH.usd);
      s.push('<line x1="' + ax.toFixed(1) + '" y1="' + (pad.t + 16) + '" x2="' + ax.toFixed(1) + '" y2="' + (ay - 6).toFixed(1) +
        '" stroke="#e8eef8" stroke-width="1" stroke-dasharray="3 4" opacity="0.35"/>');
      s.push('<circle cx="' + ax.toFixed(1) + '" cy="' + ay.toFixed(1) + '" r="4" fill="none" stroke="#e8eef8" stroke-width="1.6"/>');
      var athNearRight = ax > W * 0.72;
      s.push('<text x="' + (athNearRight ? ax - 7 : ax + 7).toFixed(1) + '" y="' + (pad.t + 12) +
        '" font-size="11" text-anchor="' + (athNearRight ? "end" : "start") + '" style="fill:#c3cfdf">' +
        C.esc(TX.athLabel) + " " + C.usd(ATH.usd) + "</text>");
    }

    /* 현재가 점선 + 마커 + 라벨 */
    var live = livePrice();
    var nowV = live ? live.usd : pts[pts.length - 1].v;
    var nowDate = live ? new Date().toISOString().slice(0, 10) : pts[pts.length - 1].d;
    var nx = X(timeOf(nowDate)), ny = Y(nowV);
    var fromAth = live && isFinite(live.athChange) ? live.athChange : (nowV / ATH.usd - 1) * 100;
    s.push('<line x1="' + pad.l + '" y1="' + ny.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + ny.toFixed(1) +
      '" stroke="#38bdf8" stroke-width="1.3" stroke-dasharray="5 5" opacity="0.8"/>');
    s.push('<circle cx="' + nx.toFixed(1) + '" cy="' + ny.toFixed(1) + '" r="10" fill="#38bdf8" opacity="0.16"/>');
    s.push('<circle cx="' + nx.toFixed(1) + '" cy="' + ny.toFixed(1) + '" r="4.4" fill="#7dd3fc" stroke="#0b1220" stroke-width="1.4"/>');

    s.push("</svg>");
    host.innerHTML = s.join("");

    /* 현재가 라벨은 HTML로 얹어 글자 폭 계산 없이도 잘리지 않게 한다. */
    var chip = document.createElement("div");
    chip.className = "pc-now-chip" + (ny < 80 ? " is-below" : "");
    chip.style.left = (nx / W * 100).toFixed(2) + "%";
    chip.style.top = (Math.max(pad.t, ny) / H * 100).toFixed(2) + "%";
    chip.innerHTML = "<b>" + C.esc(TX.nowLabel) + " " + C.esc(C.usd(nowV)) + "</b><span>" +
      C.esc(TX.fromAth) + " " + C.esc(C.pct(fromAth)) + "</span>";
    host.appendChild(chip);
  }

  var legend = document.getElementById("pcLegend");
  if (legend) {
    legend.innerHTML =
      '<span class="lg"><i class="pc-i-line"></i>' + C.esc(TX.legendArea) + "</span>" +
      '<span class="lg"><i class="pc-i-now"></i>' + C.esc(TX.legendNow) + "</span>" +
      '<span class="lg"><i class="pc-i-ath"></i>' + C.esc(TX.legendAth) + "</span>";
  }

  document.querySelectorAll("[data-pc-range]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      range = btn.getAttribute("data-pc-range") || "cycle";
      document.querySelectorAll("[data-pc-range]").forEach(function (b) {
        b.classList.toggle("is-on", b === btn);
        b.setAttribute("aria-selected", b === btn ? "true" : "false");
      });
      render(host.clientWidth || 900);
    });
  });

  C.fetchJson(C.dataUrl("assets/data/btc-history.json"))
    .then(function (j) {
      HISTORY = (j && j.weeks) || [];
      var first = HISTORY[0];
      if (first && first.w > CYCLE_START) CYCLE_START = first.w;
      C.watch(host, render);
    })
    .catch(function () {
      host.innerHTML = '<p class="small muted" style="padding:16px 4px">' + C.esc(TX.fail) + "</p>";
    });

  if (D && D.on) D.on(function () { render(host.clientWidth || 900); });
})();
