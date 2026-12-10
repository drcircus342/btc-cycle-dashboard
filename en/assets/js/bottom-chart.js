/* ==========================================================================
   bottom-chart.js — '지금 낙폭은 과거 저점과 얼마나 닮았나' 차트
   · 역대 고점 이후의 낙폭 궤적(주봉 종가)을 겹쳐 그린다.
   · 지금 사이클은 실시간 현재가까지 이어 붙인다.
   ========================================================================== */
(function () {
  "use strict";

    /* @@BC-TX@@ */
  var TX = {
    title: "How close is this drawdown to past bottoms?",
    legendNow: "Now (from the Oct 2025 high)",
    legendBand: "Past bottom window",
    yLabel: "Drawdown from the high",
    xLabel: "Days after the high",
    bandLabel: "Past bottoms: days 360-410",
    bandShort: "360-410 d",
    days: "d",
    bottom: "Low",
    nowLabel: "Now",
    lowSoFar: "Low so far",
    current: "In progress",
    fail: "Could not load the price data.",
    note: "Horizontal axis: days after the high. Vertical axis: drawdown from that high, on weekly closes. The table's intraday lows (2018 -84.2%, 2022 -77.6%) can differ by a few tenths. The 2014-15 cycle is drawn only for the weeks around its low, because the weekly series here starts on 2015-01-04.",
    aria: "Drawdown paths after past cycle highs, overlaid for comparison"
  };
  /* @@BC-TX-END@@ */

  var C = window.BCChart, D = window.BTCData;
  if (!C) return;

  var host = document.getElementById("bottomChart");
  if (!host) return;

  var CYCLES = [
    { key: "c15", peak: "2013-12-04", peakUsd: 1163, label: "2014–15", color: "#94a3b8" },
    { key: "c18", peak: "2017-12-17", peakUsd: 19783, label: "2017–18", color: "#38bdf8" },
    { key: "c22", peak: "2021-11-10", peakUsd: 69000, label: "2021–22", color: "#a78bfa" }
  ];
  var CURRENT = { peak: "2025-10-06", peakUsd: 126080, label: "", color: "#f7931a" };
  var MAX_DAY = 470;

  var WEEKS = [];

  function dayOf(s) { return Date.parse(s + "T00:00:00Z") / 86400000; }

  function build() {
    var out = [];
    CYCLES.concat([CURRENT]).forEach(function (c) {
      var p0 = dayOf(c.peak);
      var pts = [];
      WEEKS.forEach(function (w) {
        var d = dayOf(w.w) - p0;
        if (d < 0 || d > MAX_DAY) return;
        pts.push({ x: d, y: (w.c / c.peakUsd - 1) * 100, d: w.w });
      });
      if (c === CURRENT) {
        var live = D && D.state && D.state.data;
        if (live && isFinite(live.usd) && live.usd > 0) {
          var today = new Date();
          var dd = Math.round(Date.UTC(today.getUTCFullYear(), today.getUTCMonth(), today.getUTCDate()) / 86400000 - p0);
          var y = (live.usd / c.peakUsd - 1) * 100;
          var last = pts[pts.length - 1];
          if (!last || dd > last.x + 1) pts.push({ x: dd, y: y, d: today.toISOString().slice(0, 10) });
          else { last.x = dd; last.y = y; }
        }
      }
      if (!pts.length) return;
      var low = pts[0];
      pts.forEach(function (p) { if (p.y < low.y) low = p; });
      out.push({ c: c, pts: pts, low: low });
    });
    return out;
  }

  function render(width) {
    if (!WEEKS.length) return;
    var series = build();
    if (!series.length) return;

    var W = Math.max(280, width);
    var H = W < 560 ? 260 : 340;
    var pad = { l: W < 560 ? 42 : 50, r: W < 560 ? 10 : 16, t: 18, b: 34 };

    var minY = 0;
    series.forEach(function (s) { if (s.low.y < minY) minY = s.low.y; });
    var loY = Math.floor((minY - 5) / 10) * 10;
    var hiY = 0;

    function X(x) { return pad.l + (x / MAX_DAY) * (W - pad.l - pad.r); }
    function Y(y) { return pad.t + (1 - (y - loY) / (hiY - loY)) * (H - pad.t - pad.b); }

    var s = [];
    s.push('<svg viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="' + C.esc(TX.aria) + '">');

    /* 역대 저점 형성 구간 */
    var bx0 = X(360), bx1 = X(410);
    s.push('<rect x="' + bx0.toFixed(1) + '" y="' + pad.t + '" width="' + (bx1 - bx0).toFixed(1) + '" height="' +
      (H - pad.t - pad.b) + '" fill="#22c55e" opacity="0.08"/>');
    s.push('<text x="' + ((bx0 + bx1) / 2).toFixed(1) + '" y="' + (pad.t + 12) + '" font-size="10.5" text-anchor="middle" style="fill:#4ade80" opacity="0.85">' +
      C.esc(W < 560 ? TX.bandShort : TX.bandLabel) + "</text>");

    /* y 눈금 */
    for (var yv = hiY; yv >= loY + 0.001; yv -= 25) {
      var y = Y(yv);
      s.push('<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) +
        '" stroke="' + (yv === 0 ? "#2b3a50" : "#161f2e") + '" stroke-width="1"/>');
      s.push('<text x="' + (pad.l - 8) + '" y="' + (y + 4).toFixed(1) + '" font-size="11" text-anchor="end">' + yv + "%</text>");
    }

    /* x 눈금 */
    [0, 90, 180, 270, 360, 450].forEach(function (d) {
      if (d > MAX_DAY) return;
      var x = X(d);
      s.push('<line x1="' + x.toFixed(1) + '" y1="' + pad.t + '" x2="' + x.toFixed(1) + '" y2="' + (H - pad.b) +
        '" stroke="#141d2d" stroke-width="1"/>');
      s.push('<text x="' + x.toFixed(1) + '" y="' + (H - pad.b + 17) + '" font-size="11" text-anchor="middle">' + d + "</text>");
    });


    /* 선 */
    series.forEach(function (o) {
      var isNow = o.c === CURRENT;
      var d = "";
      o.pts.forEach(function (p, i) {
        d += (i ? " L" : "M") + X(p.x).toFixed(1) + " " + Y(p.y).toFixed(1);
      });
      s.push('<path d="' + d + '" fill="none" stroke="' + o.c.color + '" stroke-width="' + (isNow ? 2.8 : 1.9) +
        '" stroke-linejoin="round" stroke-linecap="round" opacity="' + (isNow ? 1 : 0.85) + '"/>');
      /* 저점 표시 — 라벨은 지금 사이클에만 붙여 겹치지 않게 한다 */
      s.push('<circle cx="' + X(o.low.x).toFixed(1) + '" cy="' + Y(o.low.y).toFixed(1) + '" r="' + (isNow ? 4.2 : 3.2) +
        '" fill="' + o.c.color + '"/>');
      if (isNow) {
        var ly = Y(o.low.y) - 12;
        s.push('<text x="' + (X(o.low.x) - 4).toFixed(1) + '" y="' + ly.toFixed(1) + '" font-size="11" text-anchor="end" style="fill:' + o.c.color +
          '" stroke="#0d121c" stroke-width="3" paint-order="stroke" stroke-linejoin="round">' +
          C.esc(TX.nowLabel) + " " + o.low.y.toFixed(1) + "%</text>");
      }
    });

    s.push("</svg>");
    host.innerHTML = s.join("");

    /* 범례 */
    var legend = document.getElementById("bcLegend");
    if (legend) {
      var html = "";
      series.forEach(function (o) {
        var isNow = o.c === CURRENT;
        html += '<span class="lg"><i style="background:' + o.c.color + '"></i>' +
          (isNow ? C.esc(TX.legendNow) : o.c.label) +
          ' <b>' + o.low.y.toFixed(1) + "% · " + Math.round(o.low.x) + C.esc(TX.days) + "</b></span>";
      });
      html += '<span class="lg"><i style="background:rgba(34,197,94,0.35)"></i>' + C.esc(TX.legendBand) + "</span>";
      legend.innerHTML = html;
    }

    /* 저점 요약 */
    var stats = document.getElementById("bcStats");
    if (stats) {
      var h2 = "";
      series.forEach(function (o) {
        var isNow = o.c === CURRENT;
        h2 += '<div class="bc-stat' + (isNow ? " is-now" : "") + '">' +
          '<span class="bc-stat-k">' + (isNow ? C.esc(TX.current) : o.c.label) + "</span>" +
          '<span class="bc-stat-v" style="color:' + o.c.color + '">' + o.low.y.toFixed(1) + "%</span>" +
          '<span class="bc-stat-s">' + (isNow ? C.esc(TX.lowSoFar) : C.esc(TX.bottom)) + " " + Math.round(o.low.x) + C.esc(TX.days) +
          ' <span class="muted">(' + o.low.d.slice(2).replace(/-/g, ".") + ")</span></span>" +
          "</div>";
      });
      stats.innerHTML = h2;
    }
    var note = document.getElementById("bcNote");
    if (note && !note.textContent.trim()) note.textContent = TX.note;
  }

  C.fetchJson(C.dataUrl("assets/data/btc-history.json"))
    .then(function (j) {
      WEEKS = (j && j.weeks) || [];
      C.watch(host, render);
    })
    .catch(function () {
      host.innerHTML = '<p class="small muted" style="padding:16px 4px">' + C.esc(TX.fail) + "</p>";
    });

  if (D && D.on) D.on(function () { render(host.clientWidth || 900); });
})();
