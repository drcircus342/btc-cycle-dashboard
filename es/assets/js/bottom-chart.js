/* ==========================================================================
   bottom-chart.js — '지금 낙폭은 과거 저점과 얼마나 닮았나' 차트
   · 역대 고점 이후의 낙폭 궤적(주봉 종가)을 겹쳐 그린다.
   · 지금 사이클은 실시간 현재가까지 이어 붙인다.
   · 역대 저점이 만들어진 360~410일 구간을 띠와 배지로 강조하고,
     그 바닥을 만든 위기 사건(마운트곡스·BCH 해시전쟁·FTX·루나)과 지금 사이클 진행 중에 닥친
     사건(AI·양자 암호 공포)을 세로 점선 핀으로 표시한다.
   ========================================================================== */
(function () {
  "use strict";

    /* @@BC-TX@@ */
  var TX = {
    title: "¿Cuánto se parece esta caída a los suelos pasados?",
    legendNow: "Ahora (desde el máximo de oct 2025)",
    legendBand: "Ventana de suelos pasados",
    yLabel: "Caída desde el máximo",
    xLabel: "Días tras el máximo",
    bandLabel: "Suelos históricos: 360-410 d",
    bandShort: "360–410 d",
    evTitle: "Qué formó el suelo",
    ev: {
      gox: { name: "Colapso de Mt. Gox", meta: "Quiebra de feb 2014 (+{d}d) · Suelo {b}d" },
      bch: { name: "Guerra de hash de BCH", meta: "Nov 2018 (+{d}d) · Coincheck ene 2018 · Suelo {b}d" },
      ftx: { name: "Colapso de FTX y Luna", meta: "Nov 2022 FTX (+{d}d) · Luna en may · Suelo {b}d" },
      aiq: { name: "Miedo cripto por IA y cuántica", meta: "Aviso de la NSA en dic 2026 (+{d}d) · En curso" }
    },
    days: "d",
    bottom: "Mínimo",
    nowLabel: "Ahora",
    lowSoFar: "Mínimo hasta ahora",
    current: "En curso",
    fail: "No se pudieron cargar los datos de precio.",
    note: "Eje horizontal: días tras el máximo. Eje vertical: caída desde ese máximo, en cierres semanales. Los mínimos intradía de la tabla (2018 -84.2%, 2022 -77.6%) pueden diferir unas décimas. El ciclo 2014-15 se dibuja solo en las semanas alrededor de su mínimo, porque la serie semanal de aquí empieza el 2015-01-04. Las líneas verticales discontinuas 1-3 marcan los eventos de crisis que formaron el suelo de cada ciclo; la línea 4 marca el evento que golpeó a este ciclo mientras sigue en curso.",
    aria: "trayectorias de caída tras los techos de ciclos pasados, con los eventos de crisis que formaron cada suelo marcados"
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
  var CURRENT = { key: "now", peak: "2025-10-06", peakUsd: 126080, label: "", color: "#f7931a" };
  var MAX_DAY = 470;

  /* 각 사이클의 바닥을 만든 위기 사건 + 지금 사이클 진행 중 사건 (고점 이후 일수는 아래에서 계산) */
  var EVENTS = [
    { key: "gox", cyc: "c15", date: "2014-02-24" },
    { key: "bch", cyc: "c18", date: "2018-11-15" },
    { key: "ftx", cyc: "c22", date: "2022-11-11" },
    /* ④ 2026-12-03 NSA 양자내성암호 조기 전환 권고 + 빅테크 8사 공동성명·AI 암호 해독 루머로
       사흘간 30% 넘게 급락(12/05 저점 약 $40,906). 지금 사이클(주황색 선) 위에 표시한다. */
    { key: "aiq", cyc: "now", date: "2026-12-03" }
  ];

  var WEEKS = [];

  function dayOf(s) { return Date.parse(s + "T00:00:00Z") / 86400000; }

  /* SVG 문자열 폭 추정 — 한글은 글자폭 ≈ 글자크기, 숫자·기호는 그보다 좁다. */
  function textWidth(str, size) {
    var w = 0;
    for (var i = 0; i < str.length; i++) {
      var ch = str.charAt(i);
      if (ch.charCodeAt(0) < 128) {
        w += ch === " " ? size * 0.3 : (/[0-9]/.test(ch) ? size * 0.56 : size * 0.52);
      } else {
        w += size * 1.0;
      }
    }
    return w;
  }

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

  /* 그 날짜와 가장 가까운 궤적 점 (10일 넘게 떨어져 있으면 표시하지 않는다) */
  function nearPoint(pts, d) {
    var best = null, gap = 11;
    pts.forEach(function (p) {
      var g = Math.abs(p.x - d);
      if (g < gap) { gap = g; best = p; }
    });
    return best;
  }

  function render(width) {
    if (!WEEKS.length) return;
    var series = build();
    if (!series.length) return;

    var W = Math.max(280, width);
    var narrow = W < 560;
    var H = narrow ? 300 : 380;
    var pad = { l: narrow ? 42 : 50, r: narrow ? 12 : 18, t: narrow ? 50 : 56, b: 30 };

    var minY = 0;
    series.forEach(function (s) { if (s.low.y < minY) minY = s.low.y; });
    var loY = Math.floor((minY - 5) / 10) * 10;
    var hiY = 0;

    function X(x) { return pad.l + (x / MAX_DAY) * (W - pad.l - pad.r); }
    function Y(y) { return pad.t + (1 - (y - loY) / (hiY - loY)) * (H - pad.t - pad.b); }

    var s = [];
    s.push('<svg viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="' + C.esc(TX.aria) + '">');

    /* ---------- 역대 저점 360~410일 띠 (음영 + 좌우 경계 점선) ---------- */
    var bTop = pad.t, bBot = H - pad.b;
    var bx0 = X(360), bx1 = X(410);
    s.push('<rect x="' + bx0.toFixed(1) + '" y="' + bTop + '" width="' + (bx1 - bx0).toFixed(1) +
      '" height="' + (bBot - bTop) + '" fill="#22c55e" opacity="0.18"/>');
    [bx0, bx1].forEach(function (bx) {
      s.push('<line x1="' + bx.toFixed(1) + '" y1="' + bTop + '" x2="' + bx.toFixed(1) + '" y2="' + bBot +
        '" stroke="#4ade80" stroke-width="1.6" stroke-dasharray="4 3" opacity="0.85"/>');
    });

    /* ---------- y 눈금 ---------- */
    for (var yv = hiY; yv >= loY + 0.001; yv -= 25) {
      var y = Y(yv);
      s.push('<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) +
        '" stroke="' + (yv === 0 ? "#2b3a50" : "#161f2e") + '" stroke-width="1"/>');
      s.push('<text x="' + (pad.l - 8) + '" y="' + (y + 4).toFixed(1) + '" font-size="11" text-anchor="end">' + yv + "%</text>");
    }

    /* ---------- x 눈금 ---------- */
    [0, 90, 180, 270, 360, 450].forEach(function (d) {
      if (d > MAX_DAY) return;
      var x = X(d);
      s.push('<line x1="' + x.toFixed(1) + '" y1="' + pad.t + '" x2="' + x.toFixed(1) + '" y2="' + (H - pad.b) +
        '" stroke="#141d2d" stroke-width="1"/>');
      s.push('<text x="' + x.toFixed(1) + '" y="' + (H - pad.b + 17) + '" font-size="11" text-anchor="middle">' + d + "</text>");
    });

    /* ---------- 선 ---------- */
    var nowText = null;
    series.forEach(function (o) {
      var isNow = o.c === CURRENT;
      var d = "";
      o.pts.forEach(function (p, i) {
        d += (i ? " L" : "M") + X(p.x).toFixed(1) + " " + Y(p.y).toFixed(1);
      });
      s.push('<path d="' + d + '" fill="none" stroke="' + o.c.color + '" stroke-width="' + (isNow ? 2.8 : 1.9) +
        '" stroke-linejoin="round" stroke-linecap="round" opacity="' + (isNow ? 1 : 0.85) + '"/>');
      /* 저점 표시 — 라벨은 지금 사이클에만 붙이고, 사건 점선에 가리지 않게 맨 나중에 그린다 */
      s.push('<circle cx="' + X(o.low.x).toFixed(1) + '" cy="' + Y(o.low.y).toFixed(1) + '" r="' + (isNow ? 4.2 : 3.2) +
        '" fill="' + o.c.color + '"/>');
      if (isNow) {
        nowText = { x: X(o.low.x) - 12, y: Y(o.low.y) - 14, color: o.c.color,
          s: TX.nowLabel + " " + o.low.y.toFixed(1) + "%" };
      }
    });

    /* ---------- 위기 사건 마커 (세로 점선 + 번호 핀) ---------- */
    var byKey = {};
    series.forEach(function (o) { byKey[o.c.key] = o; });
    EVENTS.forEach(function (ev, i) {
      var o = byKey[ev.cyc];
      if (!o) return;
      var d = dayOf(ev.date) - dayOf(o.c.peak);
      if (d < 0 || d > MAX_DAY) return;
      var x = X(d);
      var hit = nearPoint(o.pts, d);
      s.push('<line x1="' + x.toFixed(1) + '" y1="' + (pad.t + 20) + '" x2="' + x.toFixed(1) + '" y2="' + bBot +
        '" stroke="' + o.c.color + '" stroke-width="1.2" stroke-dasharray="2 4" opacity="0.6"/>');
      if (hit) {
        s.push('<circle cx="' + x.toFixed(1) + '" cy="' + Y(hit.y).toFixed(1) + '" r="3.1" fill="' + o.c.color +
          '" stroke="#0d121c" stroke-width="1.2"/>');
      }
      s.push('<circle cx="' + x.toFixed(1) + '" cy="' + (pad.t + 11) + '" r="' + (narrow ? 7 : 8.4) + '" fill="#0b1220" stroke="' + o.c.color +
        '" stroke-width="1.8"/>');
      s.push('<text x="' + x.toFixed(1) + '" y="' + (pad.t + (narrow ? 14.2 : 14.6)) + '" font-size="' + (narrow ? 9.2 : 9.8) + '" font-weight="700" text-anchor="middle" style="fill:' +
        o.c.color + '">' + (i + 1) + "</text>");
    });

    /* ---------- 360~410일 배지 (띠 위, 마커와 겹치지 않게 띠 바로 위에 둔다) ---------- */
    var pTxt = TX.bandLabel;
    var pSize = narrow ? 10.5 : 12;
    var pW = textWidth(pTxt, pSize) + (narrow ? 18 : 24);
    var pH = narrow ? 19 : 23;
    var pCx = (bx0 + bx1) / 2;
    var pX = Math.min(Math.max(pad.l, pCx - pW / 2), W - pad.r - pW);
    var pY = pad.t - pH - 7;
    s.push('<rect x="' + pX.toFixed(1) + '" y="' + pY.toFixed(1) + '" width="' + pW.toFixed(1) + '" height="' + pH +
      '" rx="' + (pH / 2).toFixed(1) + '" fill="#12351f" stroke="#4ade80" stroke-width="1.3"/>');
    s.push('<text x="' + (pX + pW / 2).toFixed(1) + '" y="' + (pY + pH / 2 + pSize * 0.36).toFixed(1) +
      '" font-size="' + pSize + '" font-weight="700" text-anchor="middle" style="fill:#d9fbe6">' + C.esc(pTxt) + "</text>");

    /* ---------- 지금 저점 라벨 (사건 점선·핀보다 위에 그려 글자가 가리지 않게) ---------- */
    if (nowText) {
      s.push('<text x="' + nowText.x.toFixed(1) + '" y="' + nowText.y.toFixed(1) + '" font-size="11" text-anchor="end" style="fill:' +
        nowText.color + '" stroke="#0d121c" stroke-width="3" paint-order="stroke" stroke-linejoin="round">' +
        C.esc(nowText.s) + "</text>");
    }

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
      html += '<span class="lg"><i style="background:rgba(74,222,128,0.55);border:1px dashed #4ade80"></i>' + C.esc(TX.legendBand) + "</span>";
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

    /* 위기 사건 칩 (차트의 번호 핀과 같은 색·번호) */
    var evWrap = document.getElementById("bcEvents");
    if (evWrap) {
      var h3 = '<span class="bc-ev-title">' + C.esc(TX.evTitle) + "</span>";
      EVENTS.forEach(function (ev, i) {
        var o = byKey[ev.cyc];
        if (!o) return;
        var meta = (TX.ev && TX.ev[ev.key]) || { name: ev.key, meta: "" };
        /* 발생 시점(고점 후 +OO일)과 사이클 저점일(저점 OOO일)을 한 줄에서 구분해 보여 준다 */
        var line = String(meta.meta || "")
          .replace("{d}", Math.round(dayOf(ev.date) - dayOf(o.c.peak)))
          .replace("{b}", Math.round(o.low.x));
        h3 += '<span class="bc-ev"><i style="background:' + o.c.color + '">' + (i + 1) + "</i><b>" +
          C.esc(meta.name) + '</b><span class="bc-ev-m">' + C.esc(line) + "</span></span>";
      });
      evWrap.innerHTML = h3;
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
