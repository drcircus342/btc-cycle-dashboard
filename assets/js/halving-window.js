/* ==========================================================================
   halving-window.js — 반감기 −500일 ~ +500일 가격 변화 비교 차트 (halving.html)
   · 반감기 당일을 1.0배로 두고 1,000일 창을 사이클별로 겹친다.
   · 2·3·4차는 assets/data/btc-history.json 주봉 종가, 1차는 공개 주봉이 없어
     반감기 가격과 고점(2013.12)만 점선으로 표시한다.
   ========================================================================== */
(function () {
  "use strict";

  var C = window.BCChart;
  if (!C) return;

  var host = document.getElementById("hvWinChart");
  if (!host) return;

  /* @@TX3@@ */
  var TX = {
    halving: "반감기",
    before: "반감기 전",
    after: "반감기 후",
    peak: "고점",
    h1: "1차 (2012.11)",
    legend1: "1차 (2012.11) — 주봉 없음, 반감기 $12.35 → 고점 $1,163",
    tail: "+500일",
    cycleWord: "차",
    daysShort: "일",
    fail: "가격 데이터를 불러오지 못했습니다.",
    note: "모든 선은 반감기 직전 주봉 종가를 1.0배로 맞췄습니다. 1차 사이클은 공개 주봉 데이터가 없어 반감기 가격($12.35)과 고점($1,163, 반감기 +371일)만 점선으로 이었습니다. 4차 선은 반감기 +500일(2025.09)까지이고, 그 뒤인 지금(2026.12)은 위의 사이클 표에서 볼 수 있습니다.",
    aria: "반감기 전 500일부터 후 500일까지 사이클별 가격 변화를 겹쳐 비교하는 차트"
  };
  /* @@TX3-END@@ */

  var CYCLES = [
    { n: 2, date: "2016-07-09", base: 658.27, color: "#f7931a" },
    { n: 3, date: "2020-05-11", base: 8731.17, color: "#38bdf8" },
    { n: 4, date: "2024-04-20", base: 65749, color: "#b7a3fb" }
  ];
  var FIRST = { date: "2012-11-28", base: 12.35, peak: 1163, peakDays: 371, color: "#94a3b8" };
  var WIN = 500;

  var WEEKS = [];

  function day(s) { return Date.parse(s + "T00:00:00Z") / 86400000; }

  function build() {
    var out = [];
    CYCLES.forEach(function (c) {
      var p0 = day(c.date);
      var pts = [];
      WEEKS.forEach(function (w) {
        var d = day(w.w) - p0;
        if (d < -WIN || d > WIN) return;
        pts.push({ x: d, y: w.c / c.base });
      });
      if (pts.length) out.push({ c: c, pts: pts });
    });
    return out;
  }

  function render(width) {
    if (!WEEKS.length) return;
    var series = build();
    if (!series.length) return;

    var W = Math.max(280, width);
    var narrow = W < 560;
    var H = narrow ? 260 : 340;
    var pad = { l: narrow ? 36 : 46, r: narrow ? 10 : 14, t: 20, b: 30 };
    var yMin = 0.2, yMax = 128;

    function X(x) { return pad.l + (x + WIN) / (WIN * 2) * (W - pad.l - pad.r); }
    function Y(v) {
      var a = Math.log(Math.max(v, yMin)) - Math.log(yMin);
      var b = Math.log(yMax) - Math.log(yMin);
      return pad.t + (1 - a / b) * (H - pad.t - pad.b);
    }

    var s = [];
    s.push('<svg viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="' + C.esc(TX.aria) + '">');

    /* y 눈금 */
    [0.25, 0.5, 1, 2, 4, 8, 16, 32, 64, 128].forEach(function (t) {
      var y = Y(t);
      s.push('<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) +
        '" stroke="' + (t === 1 ? "#3a4a63" : "#161f2e") + '" stroke-width="1"/>');
      s.push('<text x="' + (pad.l - 7) + '" y="' + (y + 4).toFixed(1) + '" font-size="10.5" text-anchor="end">' + t + "×</text>");
    });

    /* x 눈금 */
    [-500, -250, 0, 250, 500].forEach(function (d) {
      var x = X(d);
      s.push('<line x1="' + x.toFixed(1) + '" y1="' + pad.t + '" x2="' + x.toFixed(1) + '" y2="' + (H - pad.b) +
        '" stroke="#141d2d" stroke-width="1"/>');
      s.push('<text x="' + x.toFixed(1) + '" y="' + (H - pad.b + 16) + '" font-size="10.5" text-anchor="middle">' +
        (d === 0 ? TX.halving : (d > 0 ? "+" : "") + d + (narrow ? "" : TX.daysShort)) + "</text>");
    });

    /* 반감기 기준선 */
    var x0 = X(0);
    s.push('<line x1="' + x0.toFixed(1) + '" y1="' + pad.t + '" x2="' + x0.toFixed(1) + '" y2="' + (H - pad.b) +
      '" stroke="#f7931a" stroke-width="1" stroke-dasharray="4 4" opacity="0.55"/>');
    s.push('<line x1="' + pad.l + '" y1="' + Y(1).toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + Y(1).toFixed(1) +
      '" stroke="#5b6b82" stroke-width="1" stroke-dasharray="2 5" opacity="0.7"/>');

    /* 1차 — 반감기 가격 → 고점만 점선 */
    var fx0 = X(0), fy0 = Y(1), fx1 = X(FIRST.peakDays), fy1 = Y(FIRST.peak / FIRST.base);
    s.push('<path d="M' + fx0.toFixed(1) + " " + fy0.toFixed(1) + " L" + fx1.toFixed(1) + " " + fy1.toFixed(1) +
      '" fill="none" stroke="' + FIRST.color + '" stroke-width="1.6" stroke-dasharray="6 5" opacity="0.9"/>');
    s.push('<circle cx="' + fx1.toFixed(1) + '" cy="' + fy1.toFixed(1) + '" r="3" fill="none" stroke="' + FIRST.color + '" stroke-width="1.5"/>');
    s.push('<text x="' + (fx1 - 6).toFixed(1) + '" y="' + (fy1 - 10).toFixed(1) +
      '" font-size="10.5" text-anchor="end" style="fill:#b6c2d3">' +
      C.esc(TX.h1) + " " + Math.round(FIRST.peak / FIRST.base) + "×</text>");

    /* 2~4차 실데이터 */
    series.forEach(function (o) {
      var d = "";
      o.pts.forEach(function (p, i) {
        d += (i ? " L" : "M") + X(p.x).toFixed(1) + " " + Y(p.y).toFixed(1);
      });
      s.push('<path d="' + d + '" fill="none" stroke="' + o.c.color + '" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/>');
      var last = o.pts[o.pts.length - 1];
      s.push('<circle cx="' + X(last.x).toFixed(1) + '" cy="' + Y(last.y).toFixed(1) + '" r="3.2" fill="' + o.c.color + '"/>');
      if (last.x >= WIN - 8) {
        s.push('<text x="' + (X(last.x) - 6).toFixed(1) + '" y="' + (Y(last.y) - 8).toFixed(1) +
          '" font-size="10.5" text-anchor="end" style="fill:' + o.c.color + '">' + last.y.toFixed(2) + "×</text>");
      }
    });

    s.push("</svg>");
    host.innerHTML = s.join("");

    var legend = document.getElementById("hwLegend");
    if (legend) {
      var html = "";
      series.forEach(function (o) {
        var last = o.pts[o.pts.length - 1];
        html += '<span class="lg"><i style="background:' + o.c.color + '"></i>' + o.c.n + TX.cycleWord + " (" +
          o.c.date.slice(0, 7).replace("-", ".") + ") <b>$" + Math.round(o.c.base).toLocaleString("en-US") +
          " → " + TX.tail + " " + last.y.toFixed(2) + "×</b></span>";
      });
      html += '<span class="lg"><i style="background:transparent;border:1.5px dashed #94a3b8"></i>' +
        C.esc(TX.legend1) + "</span>";
      legend.innerHTML = html;
    }
    var note = document.getElementById("hwNote");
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
})();
