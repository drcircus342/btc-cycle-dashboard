/* ==========================================================================
   halving-window.js — 반감기 −500일 ~ +500일 가격 변화 비교 차트 (halving.html)
   · 반감기 500일 전 주봉 종가를 1.0배로 두고 1,000일 창을 사이클별로 겹친다.
   · 선이 반감기 지점에서 닿는 값 = 500일 전 → 반감기 배수,
     오른쪽 끝 값 = 500일 전 → 500일 후 전체 배수.
   · 2·3·4차는 assets/data/btc-history.json 주봉 종가. 1차는 공개 주봉이 없어
     반감기 가격과 고점만 참고 문구로 남긴다.
   ========================================================================== */
(function () {
  "use strict";

  var C = window.BCChart;
  if (!C) return;

  var host = document.getElementById("hvWinChart");
  if (!host) return;

    /* @@TX3@@ */
  var TX = {
    halving: "Halving",
    axisNote: "500 días antes = 1.0x",
    from500: "500 días antes → halving",
    toAfter: "Halving → 500 días después",
    totalRow: "500 días antes → 500 días después",
    h1: "1.º (nov 2012)",
    legend1: "1.º (nov 2012): sin datos semanales, no se dibuja; halving $12.35 → techo $1,163 (94x)",
    cycleName: function (n) { return ({ 2: "2nd", 3: "3rd", 4: "4th" })[n] || n + "th"; },
    daysShort: " d",
    fail: "No se pudieron cargar los datos de precio.",
    note: "El eje vertical es el múltiplo sobre el cierre semanal 500 días antes de cada halving, fijado en 1.0x. Las marcas de 500 días usan el cierre semanal más cercano (dentro de 4 días), y el valor del halving es el cierre semanal justo antes del halving, como en la tabla de arriba. La 4.ª línea llega a +500 días (sep 2025).",
    aria: "Precio en los 500 días anteriores y posteriores a cada halving, rebasado a 1.0x 500 días antes"
  };
  /* @@TX3-END@@ */

  var CYCLES = [
    { n: 2, date: "2016-07-09", color: "#f7931a" },
    { n: 3, date: "2020-05-11", color: "#38bdf8" },
    { n: 4, date: "2024-04-20", color: "#b7a3fb" }
  ];
  var WIN = 500;
  var Y_MIN = 0.8;
  var Y_MAX = 42;
  var CARD_BG = "#111828";

  var WEEKS = [];

  function day(s) { return Date.parse(s + "T00:00:00Z") / 86400000; }

  /* 그날에 가장 가까운 주봉 */
  function nearestWeek(t) {
    var best = null, bd = Infinity;
    for (var i = 0; i < WEEKS.length; i++) {
      var d = Math.abs(day(WEEKS[i].w) - t);
      if (d < bd) { bd = d; best = WEEKS[i]; }
    }
    return best;
  }

  /* 반감기 당일 또는 그 직전 주봉 (= 사이클 표의 반감기 가격) */
  function weekBefore(t) {
    var best = null;
    for (var i = 0; i < WEEKS.length; i++) {
      if (day(WEEKS[i].w) <= t) best = WEEKS[i];
    }
    return best;
  }

  function mult(v) {
    if (!isFinite(v)) return "—";
    var s = v >= 100 ? v.toFixed(0) : v.toFixed(2).replace(/\.?0+$/, "");
    return "×" + s;
  }

  function usd(v) {
    if (!isFinite(v)) return "—";
    var a = Math.abs(v);
    if (a >= 1000) return "$" + Math.round(v).toLocaleString("en-US");
    if (a >= 10) return "$" + (Math.round(v * 10) / 10).toFixed(1);
    return "$" + v.toFixed(2);
  }

  function dstr(s) { return s.replace(/-/g, "."); }

  function build() {
    var out = [];
    CYCLES.forEach(function (c) {
      var p0 = day(c.date);
      var s0 = nearestWeek(p0 - WIN);
      var mid = weekBefore(p0);
      var e0 = nearestWeek(p0 + WIN);
      if (!s0 || !mid || !e0) return;
      var base = s0.c;
      var pts = [];
      WEEKS.forEach(function (w) {
        var d = day(w.w) - p0;
        if (d <= -WIN || d >= WIN) return;
        if (w.w === s0.w || w.w === e0.w) return;
        pts.push({ x: d, y: w.c / base });
      });
      pts.unshift({ x: -WIN, y: 1 });
      pts.push({ x: WIN, y: e0.c / base });
      /* 반감기 지점도 선 위에 정확히 올린다 */
      var hasMid = pts.some(function (p) { return p.x === 0; });
      if (!hasMid) {
        pts.push({ x: 0, y: mid.c / base });
        pts.sort(function (a, b) { return a.x - b.x; });
      }
      out.push({
        c: c,
        pts: pts,
        start: s0,
        mid: mid,
        end: e0,
        base: base,
        m1: mid.c / base,
        m2: e0.c / base,
        m3: e0.c / mid.c
      });
    });
    return out;
  }

  function render(width) {
    if (!WEEKS.length) return;
    var series = build();
    if (!series.length) return;

    var W = Math.max(280, width);
    var narrow = W < 560;
    var H = narrow ? 320 : 340;
    var pad = { l: narrow ? 34 : 44, r: narrow ? 12 : 16, t: 20, b: 30 };
    var plotW = W - pad.l - pad.r;
    var plotH = H - pad.t - pad.b;

    function X(x) { return pad.l + (x + WIN) / (WIN * 2) * plotW; }
    function Y(v) {
      var a = Math.log(Math.max(v, Y_MIN)) - Math.log(Y_MIN);
      var b = Math.log(Y_MAX) - Math.log(Y_MIN);
      return pad.t + (1 - a / b) * plotH;
    }

    var fs = narrow ? 9.5 : 10.5;
    var halo = ' paint-order="stroke" stroke="' + CARD_BG + '" stroke-width="4.2" stroke-linejoin="round"';
    var s = [];
    s.push('<svg viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="' + C.esc(TX.aria) + '">');

    /* y 눈금 */
    [1, 2, 3, 5, 10, 20, 40].forEach(function (t) {
      var y = Y(t);
      s.push('<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) +
        '" stroke="' + (t === 1 ? "#3a4a63" : "#161f2e") + '" stroke-width="1"/>');
      s.push('<text x="' + (pad.l - 7) + '" y="' + (y + 4).toFixed(1) + '" font-size="' + fs + '" text-anchor="end">' + t + "×</text>");
    });

    /* x 눈금 */
    [-500, -250, 0, 250, 500].forEach(function (d) {
      var x = X(d);
      var anchor = d === 500 ? "end" : "middle";
      s.push('<line x1="' + x.toFixed(1) + '" y1="' + pad.t + '" x2="' + x.toFixed(1) + '" y2="' + (H - pad.b) +
        '" stroke="#141d2d" stroke-width="1"/>');
      s.push('<text x="' + (anchor === "end" ? x + 5 : x).toFixed(1) + '" y="' + (H - pad.b + 16) + '" font-size="' + fs + '" text-anchor="' + anchor + '">' +
        (d === 0 ? TX.halving : (d > 0 ? "+" : "−") + Math.abs(d) + (narrow ? "" : TX.daysShort)) + "</text>");
    });

    /* 1.0배 기준선 · 반감기 기준선 */
    var x0 = X(0);
    s.push('<line x1="' + x0.toFixed(1) + '" y1="' + pad.t + '" x2="' + x0.toFixed(1) + '" y2="' + (H - pad.b) +
      '" stroke="#f7931a" stroke-width="1" stroke-dasharray="4 4" opacity="0.55"/>');
    s.push('<line x1="' + pad.l + '" y1="' + Y(1).toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + Y(1).toFixed(1) +
      '" stroke="#5b6b82" stroke-width="1" stroke-dasharray="2 5" opacity="0.7"/>');
    s.push('<text x="' + (pad.l + 4) + '" y="' + (pad.t + 2) + '" font-size="' + (narrow ? 8.5 : 9.5) + '" fill="#6b7c93">' +
      C.esc(TX.axisNote) + "</text>");

    /* 2~4차 실데이터 */
    series.forEach(function (o) {
      var d = C.path(o.pts, X, Y);
      s.push('<path d="' + d + '" fill="none" stroke="' + o.c.color + '" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/>');
      /* 시작 · 반감기 · +500일 지점 */
      [[-WIN, 1], [0, o.m1], [WIN, o.m2]].forEach(function (m, i) {
        s.push('<circle cx="' + X(m[0]).toFixed(1) + '" cy="' + Y(m[1]).toFixed(1) + '" r="' + (i === 0 ? 2.6 : i === 1 ? 3 : 3.4) +
          '" fill="' + (i === 1 ? CARD_BG : o.c.color) + '" stroke="' + o.c.color + '" stroke-width="' + (i === 1 ? 2 : 0) + '"/>');
      });
    });

    /* +500일 전체 배수 라벨 */
    series.forEach(function (o) {
      s.push('<text x="' + (X(WIN) - 8).toFixed(1) + '" y="' + (Y(o.m2) - 12).toFixed(1) + '" font-size="' + (narrow ? 10.5 : 11.5) +
        '" font-weight="800" text-anchor="end" style="fill:' + o.c.color + '"' + halo + '>' + mult(o.m2) + "</text>");
    });

    /* 반감기 지점(= 500일 전 → 반감기) 배수 라벨 — 좌우로 엇갈려 겹치지 않게 */
    series.forEach(function (o, i) {
      var left = i !== 1;
      s.push('<text x="' + (x0 + (left ? -7 : 7)).toFixed(1) + '" y="' + (Y(o.m1) + 3.5).toFixed(1) +
        '" font-size="' + (narrow ? 9 : 10) + '" font-weight="700" text-anchor="' + (left ? "end" : "start") +
        '" style="fill:' + o.c.color + '"' + halo + '>' + mult(o.m1) + "</text>");
    });

    s.push("</svg>");
    host.innerHTML = s.join("");

    /* 범례 */
    var legend = document.getElementById("hwLegend");
    if (legend) {
      var html = "";
      series.forEach(function (o) {
        html += '<span class="lg"><i style="background:' + o.c.color + '"></i>' + TX.cycleName(o.c.n) + " (" +
          dstr(o.c.date) + ")</span>";
      });
      html += '<span class="lg"><i style="background:transparent;border:1.5px dashed #94a3b8"></i>' +
        C.esc(TX.legend1) + "</span>";
      legend.innerHTML = html;
    }

    /* 사이클별 요약 카드 */
    var sums = document.getElementById("hwSums");
    if (sums) {
      var h = "";
      series.forEach(function (o) {
        h += '<div class="card hw-sum">' +
          '<div class="hw-sum-h"><i style="background:' + o.c.color + '"></i><b>' + TX.cycleName(o.c.n) +
          '</b><span>' + dstr(o.c.date) + "</span></div>" +
          '<div class="hw-sum-row"><div class="l"><span class="k">' + C.esc(TX.from500) + '</span><span class="p">' +
          usd(o.start.c) + " → " + usd(o.mid.c) + '</span></div><span class="v">' + mult(o.m1) + "</span></div>" +
          '<div class="hw-sum-row"><div class="l"><span class="k">' + C.esc(TX.toAfter) + '</span><span class="p">' +
          usd(o.mid.c) + " → " + usd(o.end.c) + '</span></div><span class="v">' + mult(o.m3) + "</span></div>" +
          '<div class="hw-sum-row is-total"><div class="l"><span class="k">' + C.esc(TX.totalRow) + '</span><span class="p">' +
          usd(o.start.c) + " → " + usd(o.end.c) + '</span></div><span class="v" style="color:' + o.c.color + '">' +
          mult(o.m2) + "</span></div>" +
          "</div>";
      });
      sums.innerHTML = h;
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
