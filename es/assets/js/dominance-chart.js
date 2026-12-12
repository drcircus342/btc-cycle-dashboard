/* ==========================================================================
   dominance-chart.js — 알트코인 페이지 '비트코인 도미넌스' 추이 차트
   · assets/data/btc-dominance.json (CoinMarketCap 주간 표본, 2013.04~)
   · 60% 이상 = 비트코인 독주 구간, 45% 이하 = 알트 순환매 구간을 띠로 표시
   · 지금 값은 페이지의 실시간 도미넌스(CoinGecko·CoinPaprika)를 안내 문구에 연결
   ========================================================================== */
(function () {
  "use strict";

  var C = window.BCChart;
  if (!C) return;

  var host = document.getElementById("domChart");
  if (!host) return;

    /* @@TX2@@ */
  var TX = {
    legendLine: "Dominancia de BTC",
    legendHot: "60%+ · dominancia de Bitcoin",
    legendCold: "45%- · rotación a altcoins",
    hiLabel: "Dominado por Bitcoin 60%+",
    loLabel: "Rotación a altcoins 45%-",
    lowMark: "Mínimo histórico",
    now: "Ahora",
    live: "Dominancia en vivo",
    fail: "No se pudieron cargar los datos de dominancia.",
    note: "Muestra semanal de CoinMarketCap (desde abril de 2013, cada 7 días). La cifra en vivo de arriba viene de CoinGecko (CoinPaprika como alternativa); el universo de monedas es distinto, así que las dos pueden diferir en 2-3 puntos.",
    aria: "dominancia de Bitcoin de 2013 a hoy"
  };
  /* @@TX2-END@@ */

  var DATA = [];
  var META = null;

  function render(width) {
    if (DATA.length < 2) return;
    var W = Math.max(280, width);
    var narrow = W < 560;
    var H = narrow ? 240 : 320;
    var pad = { l: narrow ? 34 : 42, r: narrow ? 12 : 16, t: 22, b: 28 };
    var tMin = Date.parse(DATA[0][0] + "T00:00:00Z");
    var tMax = Date.parse(DATA[DATA.length - 1][0] + "T00:00:00Z");

    function X(t) { return pad.l + (t - tMin) / (tMax - tMin) * (W - pad.l - pad.r); }
    function Y(v) { return pad.t + (1 - (v - 10) / 90) * (H - pad.t - pad.b); }

    var s = [];
    s.push('<svg viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="' + C.esc(TX.aria) + '">');
    s.push('<defs><linearGradient id="domArea" x1="0" y1="0" x2="0" y2="1">' +
      '<stop offset="0%" stop-color="#f7931a" stop-opacity="0.26"/>' +
      '<stop offset="100%" stop-color="#f7931a" stop-opacity="0"/></linearGradient></defs>');

    /* 구간 띠 */
    s.push('<rect x="' + pad.l + '" y="' + Y(100).toFixed(1) + '" width="' + (W - pad.l - pad.r) + '" height="' +
      (Y(60) - Y(100)).toFixed(1) + '" fill="#f7931a" opacity="0.07"/>');
    s.push('<rect x="' + pad.l + '" y="' + Y(45).toFixed(1) + '" width="' + (W - pad.l - pad.r) + '" height="' +
      (Y(10) - Y(45)).toFixed(1) + '" fill="#38bdf8" opacity="0.07"/>');

    /* y 눈금 */
    [20, 40, 60, 80].forEach(function (v) {
      var y = Y(v);
      s.push('<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) +
        '" stroke="#1a2436" stroke-width="1"/>');
      s.push('<text x="' + (pad.l - 7) + '" y="' + (y + 4).toFixed(1) + '" font-size="11" text-anchor="end">' + v + "%</text>");
    });
    /* 60 / 45 기준선 */
    [60, 45].forEach(function (v) {
      var y = Y(v);
      s.push('<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) +
        '" stroke="' + (v === 60 ? "#f7931a" : "#38bdf8") + '" stroke-width="1" stroke-dasharray="4 4" opacity="0.5"/>');
    });
    s.push('<text x="' + (pad.l + 4) + '" y="' + (Y(60) - 5).toFixed(1) + '" font-size="10.5" style="fill:#f7931a" opacity="0.85">' +
      C.esc(narrow ? "60%+" : TX.hiLabel) + "</text>");
    s.push('<text x="' + (pad.l + 4) + '" y="' + (Y(45) + 13).toFixed(1) + '" font-size="10.5" style="fill:#38bdf8" opacity="0.85">' +
      C.esc(narrow ? "45%-" : TX.loLabel) + "</text>");

    /* x 눈금 */
    var y0 = new Date(tMin).getUTCFullYear(), y1 = new Date(tMax).getUTCFullYear();
    var step = Math.max(1, Math.ceil((y1 - y0) / (narrow ? 4 : 6)));
    for (var yv = y0; yv <= y1; yv += step) {
      var t = Date.UTC(yv, 0, 1);
      if (t < tMin || t > tMax) continue;
      var x = X(t);
      s.push('<line x1="' + x.toFixed(1) + '" y1="' + pad.t + '" x2="' + x.toFixed(1) + '" y2="' + (H - pad.b) +
        '" stroke="#141d2d" stroke-width="1"/>');
      s.push('<text x="' + x.toFixed(1) + '" y="' + (H - pad.b + 17) + '" font-size="11" text-anchor="middle">' +
        "'" + String(yv).slice(2) + "</text>");
    }

    /* 선 + 영역 */
    var d = "", area = "";
    DATA.forEach(function (pt, i) {
      var x = X(Date.parse(pt[0] + "T00:00:00Z")).toFixed(1), y = Y(pt[1]).toFixed(1);
      d += (i ? " L" : "M") + x + " " + y;
    });
    area = d + " L" + X(tMax).toFixed(1) + " " + (H - pad.b) + " L" + X(tMin).toFixed(1) + " " + (H - pad.b) + " Z";
    s.push('<path d="' + area + '" fill="url(#domArea)"/>');
    s.push('<path d="' + d + '" fill="none" stroke="#f7931a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>');

    /* 역대 최저 (알트 시즌) */
    var low = DATA[0];
    DATA.forEach(function (p) { if (p[1] < low[1]) low = p; });
    var lx = X(Date.parse(low[0] + "T00:00:00Z")), ly = Y(low[1]);
    s.push('<circle cx="' + lx.toFixed(1) + '" cy="' + ly.toFixed(1) + '" r="3.6" fill="#38bdf8"/>');
    s.push('<text x="' + (lx + 7).toFixed(1) + '" y="' + (ly + 14).toFixed(1) + '" font-size="10.5" style="fill:#7dd3fc">' +
      C.esc(TX.lowMark) + " " + low[1].toFixed(1) + "% (" + low[0].slice(2).replace(/-/g, ".") + ")</text>");

    /* 마지막 점 */
    var last = DATA[DATA.length - 1];
    var nx = X(tMax), ny = Y(last[1]);
    s.push('<circle cx="' + nx.toFixed(1) + '" cy="' + ny.toFixed(1) + '" r="9" fill="#f7931a" opacity="0.16"/>');
    s.push('<circle cx="' + nx.toFixed(1) + '" cy="' + ny.toFixed(1) + '" r="4" fill="#f7931a" stroke="#0b1220" stroke-width="1.3"/>');

    s.push("</svg>");
    host.innerHTML = s.join("");

    var chip = document.createElement("div");
    chip.className = "dom-chip" + (ny < 80 ? " is-below" : "");
    chip.style.left = (nx / W * 100).toFixed(2) + "%";
    chip.style.top = (ny / H * 100).toFixed(2) + "%";
    chip.innerHTML = "<b>" + C.esc(TX.now) + " " + last[1].toFixed(1) + "%</b><span>" +
      C.esc(last[0].slice(2).replace(/-/g, ".")) + "</span>";
    host.appendChild(chip);
  }

  var legend = document.getElementById("domLegend");
  if (legend) {
    legend.innerHTML =
      '<span class="lg"><i style="background:#f7931a"></i>' + C.esc(TX.legendLine) + "</span>" +
      '<span class="lg"><i style="background:rgba(247,147,26,0.35)"></i>' + C.esc(TX.legendHot) + "</span>" +
      '<span class="lg"><i style="background:rgba(56,189,248,0.35)"></i>' + C.esc(TX.legendCold) + "</span>";
  }

  C.fetchJson(C.dataUrl("assets/data/btc-dominance.json"))
    .then(function (j) {
      META = j && j.meta;
      DATA = (j && j.weeks) || [];
      C.watch(host, render);
      /* 실시간 도미넌스가 도착하면 안내 문구에 함께 적어 준다. */
      var tries = 0;
      var t = setInterval(function () {
        tries++;
        var A = window.BTCAlts;
        var dom = A && A.state && A.state.dom;
        var note = document.getElementById("domNote");
        if (note && typeof dom === "number" && isFinite(dom) && dom > 0) {
          note.textContent = TX.note + " " + TX.live + " " + dom.toFixed(1) + "%.";
          clearInterval(t);
        } else if (tries > 20) {
          clearInterval(t);
        }
      }, 1000);
    })
    .catch(function () {
      var note = document.getElementById("domNote");
      host.innerHTML = '<p class="small muted" style="padding:16px 4px">' + C.esc(TX.fail) + "</p>";
      if (note) note.textContent = "";
    });
})();
