/*=============================================================================== Bottom-chart.js — “当前跌势与过去低点有多相似”图表 · 覆盖自前一个高点以来的跌势轨迹（主要收盘价）。 · 当前周期持续到实时当前价格。 · 创造历史最低点的 360-410 天期间用带和徽章突出显示，创造底部的危机事件（Mount Gox、BCH 算力战争、FTX、Luna）和当前周期中发生的事件（AI、量子密码学恐惧）用垂直虚线图钉表示。 ===============================================================================*/
(function () {
  "use strict";

    /* @@BC-TX@@ */
  var TX = {
    title: "这次回撤距离过去的底部有多近？",
    legendNow: "现在（从 2025 年 10 月高点开始）",
    legendBand: "过去底部窗口",
    yLabel: "从高位回撤",
    xLabel: "高点后几天",
    bandLabel: "历史底部：360–410d",
    bandShort: "360–410 d",
    evTitle: "底部是什么形成的",
    ev: {
      gox: { name: "Mt. Gox 崩溃", meta: "2014 年 2 月破产 (+{d}d) · 底部 {b}d" },
      bch: { name: "BCH算力大战", meta: "2018 年 11 月 (+{d}d) · Coincheck 2018 年 1 月 · 底部 {b}d" },
      ftx: { name: "FTX 和 Luna 崩溃", meta: "2022 年 11 月 FTX (+{d}d) · 五月露娜 · 底部 {b}d" },
      aiq: { name: "AI·量子加密恐惧", meta: "2026 年 12 月 NSA 警告 (+{d}d) · 持续" }
    },
    days: "d",
    bottom: "低的",
    nowLabel: "现在",
    lowSoFar: "迄今为止较低",
    current: "进行中",
    fail: "无法加载价格数据。",
    note: "横轴：高点后的天数。纵轴：每周收盘时从该高点回撤。该表的盘中低点（2018 年 -84.2%，2022 年 -77.6%）可能相差十分之几。 2014-15 周期仅绘制其低点附近的几周，因为此处的每周系列从 2015 年 1 月 4 日开始。垂直虚线1-3标记了形成每个周期底部的危机事件；第 4 行标记了在该周期仍在进行时触发该周期的事件。",
    aria: "过去周期高点之后的回撤路径，形成每个底部的危机事件都被标记出来"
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

  /*造成每个周期底部的危机事件 + 当前处于周期中的事件（下面计算自峰值以来的天数）*/
  var EVENTS = [
    { key: "gox", cyc: "c15", date: "2014-02-24" },
    { key: "bch", cyc: "c18", date: "2018-11-15" },
    { key: "ftx", cyc: "c22", date: "2022-11-11" },
    /*④ 2026-12-03 NSA 建议尽早转用抗量子加密+8 大科技公司联合声明及 AI 解密传闻，三天内暴跌超 30%（12/05 低位约 40,906 美元）。在当前周期上方标记（橙色线）。*/
    { key: "aiq", cyc: "now", date: "2026-12-03" }
  ];

  var WEEKS = [];

  function dayOf(s) { return Date.parse(s + "T00:00:00Z") / 86400000; }

  /*SVG 字符串宽度估计 - 在韩语中，字符宽度 ≈ 字符大小，数字和符号比它窄。*/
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

  /*距离该日期最近的轨迹点（超过10天则不显示）*/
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

    /*---------- 历史最低点 360-410 日线（阴影+左右虚线） ----------*/
    var bTop = pad.t, bBot = H - pad.b;
    var bx0 = X(360), bx1 = X(410);
    s.push('<rect x="' + bx0.toFixed(1) + '" y="' + bTop + '" width="' + (bx1 - bx0).toFixed(1) +
      '" height="' + (bBot - bTop) + '" fill="#22c55e" opacity="0.18"/>');
    [bx0, bx1].forEach(function (bx) {
      s.push('<line x1="' + bx.toFixed(1) + '" y1="' + bTop + '" x2="' + bx.toFixed(1) + '" y2="' + bBot +
        '" stroke="#4ade80" stroke-width="1.6" stroke-dasharray="4 3" opacity="0.85"/>');
    });

    /*---------- y 比例 ----------*/
    for (var yv = hiY; yv >= loY + 0.001; yv -= 25) {
      var y = Y(yv);
      s.push('<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) +
        '" stroke="' + (yv === 0 ? "#2b3a50" : "#161f2e") + '" stroke-width="1"/>');
      s.push('<text x="' + (pad.l - 8) + '" y="' + (y + 4).toFixed(1) + '" font-size="11" text-anchor="end">' + yv + "%</text>");
    }

    /*---------- x 比例 ----------*/
    [0, 90, 180, 270, 360, 450].forEach(function (d) {
      if (d > MAX_DAY) return;
      var x = X(d);
      s.push('<line x1="' + x.toFixed(1) + '" y1="' + pad.t + '" x2="' + x.toFixed(1) + '" y2="' + (H - pad.b) +
        '" stroke="#141d2d" stroke-width="1"/>');
      s.push('<text x="' + x.toFixed(1) + '" y="' + (H - pad.b + 17) + '" font-size="11" text-anchor="middle">' + d + "</text>");
    });

    /*-  -  -  -  -  线  -  -  -  -  - */
    var nowText = null;
    series.forEach(function (o) {
      var isNow = o.c === CURRENT;
      var d = "";
      o.pts.forEach(function (p, i) {
        d += (i ? " L" : "M") + X(p.x).toFixed(1) + " " + Y(p.y).toFixed(1);
      });
      s.push('<path d="' + d + '" fill="none" stroke="' + o.c.color + '" stroke-width="' + (isNow ? 2.8 : 1.9) +
        '" stroke-linejoin="round" stroke-linecap="round" opacity="' + (isNow ? 1 : 0.85) + '"/>');
      /*标记低点 - 仅标记当前周期，并将其绘制在最后，以免遮挡虚线事件线。*/
      s.push('<circle cx="' + X(o.low.x).toFixed(1) + '" cy="' + Y(o.low.y).toFixed(1) + '" r="' + (isNow ? 4.2 : 3.2) +
        '" fill="' + o.c.color + '"/>');
      if (isNow) {
        nowText = { x: X(o.low.x) - 12, y: Y(o.low.y) - 14, color: o.c.color,
          s: TX.nowLabel + " " + o.low.y.toFixed(1) + "%" };
      }
    });

    /*---------- 危机事件标记（垂直虚线+数字图钉） ----------*/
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

    /*---------- 360~410 天徽章（放置在带子上，不与标记重叠，位于带子上方） ----------*/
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

    /*---------- 当前低点标签（在事件虚线/引脚上方绘制，以便文本不会被遮挡） ----------*/
    if (nowText) {
      s.push('<text x="' + nowText.x.toFixed(1) + '" y="' + nowText.y.toFixed(1) + '" font-size="11" text-anchor="end" style="fill:' +
        nowText.color + '" stroke="#0d121c" stroke-width="3" paint-order="stroke" stroke-linejoin="round">' +
        C.esc(nowText.s) + "</text>");
    }

    s.push("</svg>");
    host.innerHTML = s.join("");

    /*传奇*/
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

    /*低点总结*/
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

    /*危机事件芯片（与图表上的数字图钉颜色/数字相同）*/
    var evWrap = document.getElementById("bcEvents");
    if (evWrap) {
      var h3 = '<span class="bc-ev-title">' + C.esc(TX.evTitle) + "</span>";
      EVENTS.forEach(function (ev, i) {
        var o = byKey[ev.cyc];
        if (!o) return;
        var meta = (TX.ev && TX.ev[ev.key]) || { name: ev.key, meta: "" };
        /*它在一行中显示了发生时间（峰值后 +OO 天）和周期波谷日期（低点后 +OO 天）。*/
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
