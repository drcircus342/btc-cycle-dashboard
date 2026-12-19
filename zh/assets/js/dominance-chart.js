/*=============================================================================================== dominance-chart.js — 山寨币页面“比特币主导地位”趋势图 · assets/data/btc-dominance.json (CoinMarketCap 每周样本，2013.04~) · 以上 60% = 比特币主导部分，如下45% = Alt流通部分显示为带状·当前值在页面上实时显示链接优势（CoinGecko·CoinPaprika）到指导文本=================================================================================================*/
(function () {
  "use strict";

  var C = window.BCChart;
  if (!C) return;

  var host = document.getElementById("domChart");
  if (!host) return;

    /* @@TX2@@ */
  var TX = {
    legendLine: "比特币占据主导地位",
    legendHot: "60%+ · 比特币占据主导地位",
    legendCold: "45%-·山寨币轮换",
    hiLabel: "比特币占主导地位 60%+",
    loLabel: "山寨币旋转 45%-",
    lowMark: "创历史新低",
    now: "现在",
    live: "现场统治力",
    fail: "无法加载优势数据。",
    note: "CoinMarketCap 的每周样本（2013 年 4 月起，每 7 天）。上面的实时图来自 CoinGecko（CoinPaprika 作为后备）；币宇宙不同，因此两者可能相差2-3分。",
    aria: "2013年至今比特币占据主导地位"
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

    /*部分带*/
    s.push('<rect x="' + pad.l + '" y="' + Y(100).toFixed(1) + '" width="' + (W - pad.l - pad.r) + '" height="' +
      (Y(60) - Y(100)).toFixed(1) + '" fill="#f7931a" opacity="0.07"/>');
    s.push('<rect x="' + pad.l + '" y="' + Y(45).toFixed(1) + '" width="' + (W - pad.l - pad.r) + '" height="' +
      (Y(10) - Y(45)).toFixed(1) + '" fill="#38bdf8" opacity="0.07"/>');

    /*y 尺度*/
    [20, 40, 60, 80].forEach(function (v) {
      var y = Y(v);
      s.push('<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) +
        '" stroke="#1a2436" stroke-width="1"/>');
      s.push('<text x="' + (pad.l - 7) + '" y="' + (y + 4).toFixed(1) + '" font-size="11" text-anchor="end">' + v + "%</text>");
    });
    /*60/45 基线*/
    [60, 45].forEach(function (v) {
      var y = Y(v);
      s.push('<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) +
        '" stroke="' + (v === 60 ? "#f7931a" : "#38bdf8") + '" stroke-width="1" stroke-dasharray="4 4" opacity="0.5"/>');
    });
    s.push('<text x="' + (pad.l + 4) + '" y="' + (Y(60) - 5).toFixed(1) + '" font-size="10.5" style="fill:#f7931a" opacity="0.85">' +
      C.esc(narrow ? "60%+" : TX.hiLabel) + "</text>");
    s.push('<text x="' + (pad.l + 4) + '" y="' + (Y(45) + 13).toFixed(1) + '" font-size="10.5" style="fill:#38bdf8" opacity="0.85">' +
      C.esc(narrow ? "45%-" : TX.loLabel) + "</text>");

    /*x 比例*/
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

    /*线+面积*/
    var d = "", area = "";
    DATA.forEach(function (pt, i) {
      var x = X(Date.parse(pt[0] + "T00:00:00Z")).toFixed(1), y = Y(pt[1]).toFixed(1);
      d += (i ? " L" : "M") + x + " " + y;
    });
    area = d + " L" + X(tMax).toFixed(1) + " " + (H - pad.b) + " L" + X(tMin).toFixed(1) + " " + (H - pad.b) + " Z";
    s.push('<path d="' + area + '" fill="url(#domArea)"/>');
    s.push('<path d="' + d + '" fill="none" stroke="#f7931a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>');

    /*有史以来最低（替代季节）*/
    var low = DATA[0];
    DATA.forEach(function (p) { if (p[1] < low[1]) low = p; });
    var lx = X(Date.parse(low[0] + "T00:00:00Z")), ly = Y(low[1]);
    s.push('<circle cx="' + lx.toFixed(1) + '" cy="' + ly.toFixed(1) + '" r="3.6" fill="#38bdf8"/>');
    s.push('<text x="' + (lx + 7).toFixed(1) + '" y="' + (ly + 14).toFixed(1) + '" font-size="10.5" style="fill:#7dd3fc">' +
      C.esc(TX.lowMark) + " " + low[1].toFixed(1) + "% (" + low[0].slice(2).replace(/-/g, ".") + ")</text>");

    /*最后一点*/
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
      /*当实时统治到来时，通知中会写明。*/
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
