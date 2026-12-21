/*=========================================================================== Cycle-charts.js — 周期仪表盘 (index.html / en/index.html) 6 种图表 1) 彩虹图 2) 200 周线/4 年热图 3) Mayer 多波段 4) MVRV Z分数 5) Pi周期顶部 6) 周期轨迹 + 恐惧、贪婪· 数据：assets/data/cycle-metrics.json（CoinMetrics 社区日报 → 每周示例） · 对于实时价格，请添加 btc-data.js 值作为最后一个点。 ===============================================================================*/
(function () {
  "use strict";

  var C = window.BCChart;
  if (!C) return;

    /* @@CYC-TX@@ */
  var TX = {
    band: "区间：{b}",
    bandBelow: "低于低线",
    bandAbove: "红顶上方",
    bandSub: "{r}x 模型 · {l}x 低线",
    legendLow: "低点·支撑",
    legendModel: "幂律回归",
    h1: "H1", h2: "H2", h3: "H3", h4: "H4", h5: "H5（预计）",
    lvCheap: "便宜", lvNeutral: "中性", lvHot: "过热", lvFear: "恐惧", lvGreed: "贪婪",
    bandTag: "彩虹",
    trendNote: "{r}x 幂律模型",
    ma200wNote2: "价格 ÷ 200 周（1,400 天）平均值",
    ma200w: "{r}x 200 周移动平均线",
    ma200wNote: "价格 ÷ 200 周（1,400 天）平均值",
    maHeatLegend: "与 200 周移动平均线相比",
    mayer: "梅耶倍数 {v}x",
    mayerNote: "价格 ÷ 200 天 MA · 低于 0.8 便宜，高于 2.4 过热",
    z: "MVRV Z {v}",
    zNote: "低于 0 表示市值 &lt; 已实现上限（未实现损失）",
    zSellLine: "2.0 考虑卖出",
    zHotLine: "3.0过热",
    lvSell: "卖",
    pi: "111 天 {v}",
    piNote: "{p} 与 350 天 × 2",
    piSignal: "峰值信号",
    fng: "恐惧与贪婪 {v}",
    fngNote: "{l} · 0（极度恐惧）到 100（极度贪婪）",
    monthAgo: "1个月前",
    legendPrice: "比特币价格",
    legendMa200w: "200 周移动平均线 (1,400 天)",
    legendSma1458: "4 年 MA（1,458 天）",
    legendMayer: "梅耶倍数",
    legendZ: "MVRV Z分数",
    legendPi111: "111 天移动平均线",
    legendPi350: "350 天 × 2",
    legendBand: "与 200 周相比",
    over: "3+ · 严重过热",
    cheap: "0.8 以下便宜",
    hot: "2.4 以上过热",
    now: "现在",
    daysToHalving: "距离下一次减半还有 {d} 天",
    pos: "将 4 年周期的 {n} +{d} 天减半 · {p}%",
    cycleLegend: "减半 {l}",
    cyclePeak: "峰值{m}x",
    fail: "无法加载图表数据。请重新加载。",
    src: "来源 CoinMetrics 社区 · 截至 {d}",
    redrawAria: "比特币周期图",
    day: "天",
    years: "年",
    year: "年",
    rank: "每周收盘价低于 {p}%",
    x: "x",
    price: "价格",
    /* top three boxes — cycle position */
    posKeyGreen: "底部·廉价区",
    posKeyCheap: "便宜到中性",
    posKeyNeutral: "中立区",
    posKeySell: "考虑卖出区",
    posKeyHot: "过热区",
    posSub: "{g}/6 项绿色 · {r} 项考虑卖出或过热",
    posSubPending: "{g}/6 项绿色 · 正在加载恐惧与贪婪",
    tlNow: "{d} 天 · {p}%",
    plBelow: "低于低线",
    plIn: "低点和趋势之间",
    plAbove: "趋势线上方",
    plHot: "过热",
    plMarkLow: "低{v}x",
    plMarkModel: "趋势{v}x"
  };
  /* @@CYC-TX-END@@ */

  var DATA = null;
  var S = null;
  var T = null;          /*日期时间戳数组*/
  var D = window.BTCData;

  var BAND_COLORS = ["#1d4ed8", "#0ea5e9", "#22c55e", "#84cc16", "#eab308",
    "#f59e0b", "#f97316", "#ef4444", "#b91c1c"];

  var EN = true;

  var CYCLE_EN = ["第1次", "第2次", "第3次", "第4次"];

  function cycleLabel(c, idx) {
    return EN && CYCLE_EN[idx] ? CYCLE_EN[idx] : c.label;
  }

  function parseD(s) { return Date.parse(s + "T00:00:00Z"); }
  function lastT() { return T[T.length - 1]; }

  function fmtNum(v, d) {
    if (!isFinite(v)) return "—";
    return Number(v).toFixed(d === undefined ? 1 : d);
  }

  function svgOpen(w, h, label) {
    return '<svg viewBox="0 0 ' + w + " " + h + '" width="100%" height="' + h +
      '" role="img" aria-label="' + C.esc(label || TX.redrawAria) + '" class="cyc-svg">';
  }

  function axes(o) {
    var s = "";
    /*横轴：年份*/
    var y0 = new Date(o.t0).getUTCFullYear();
    var y1 = new Date(o.t1).getUTCFullYear();
    var step = o.w < 520 ? 4 : 2;
    for (var y = y0; y <= y1; y++) {
      if (y % step !== 0) continue;
      var t = parseD(y + "-01-01");
      if (t < o.t0 || t > o.t1) continue;
      var x = o.X(t);
      s += '<line x1="' + x.toFixed(1) + '" y1="' + o.m.t + '" x2="' + x.toFixed(1) + '" y2="' + (o.h - o.m.b) + '" stroke="rgba(148,163,184,.13)" stroke-width="1"/>';
      s += '<text x="' + x.toFixed(1) + '" y="' + (o.h - o.m.b + 15) + '" fill="#8290a8" font-size="10.5" text-anchor="middle">' + y + "</text>";
    }
    return s;
  }

  function yTicksLog(o, ticks) {
    var s = "";
    ticks.forEach(function (v) {
      if (v < o.vmin || v > o.vmax) return;
      var y = o.Y(v);
      s += '<line x1="' + o.m.l + '" y1="' + y.toFixed(1) + '" x2="' + (o.w - o.m.r) + '" y2="' + y.toFixed(1) + '" stroke="rgba(148,163,184,.12)" stroke-width="1"/>';
      s += '<text x="' + (o.m.l - 6) + '" y="' + (y + 3.5).toFixed(1) + '" fill="#8290a8" font-size="10.5" text-anchor="end">' + C.usdShort(v) + "</text>";
    });
    return s;
  }

  function linePath(pts, X, Y) {
    var d = "", pen = false;
    for (var i = 0; i < pts.length; i++) {
      var v = pts[i][1];
      if (v === null || v === undefined || !isFinite(v)) { pen = false; continue; }
      d += (pen ? " L" : " M") + X(pts[i][0]).toFixed(1) + " " + Y(v).toFixed(1);
      pen = true;
    }
    return d;
  }

  function makeLog(t0, t1, vmin, vmax, o) {
    var lmin = Math.log10(vmin), lmax = Math.log10(vmax);
    return {
      t0: t0, t1: t1, vmin: vmin, vmax: vmax, m: o.m, w: o.w, h: o.h,
      X: function (t) { return o.m.l + (t - t0) / (t1 - t0) * (o.w - o.m.l - o.m.r); },
      Y: function (v) { return o.m.t + (lmax - Math.log10(Math.max(v, vmin))) / (lmax - lmin) * (o.h - o.m.t - o.m.b); }
    };
  }

  function makeLin(t0, t1, vmin, vmax, o) {
    return {
      t0: t0, t1: t1, vmin: vmin, vmax: vmax, m: o.m, w: o.w, h: o.h,
      X: function (t) { return o.m.l + (t - t0) / (t1 - t0) * (o.w - o.m.l - o.m.r); },
      Y: function (v) { return o.m.t + (vmax - v) / (vmax - vmin) * (o.h - o.m.t - o.m.b); }
    };
  }

  function pts(key) {
    var out = [];
    for (var i = 0; i < T.length; i++) out.push([T[i], S[key][i]]);
    return out;
  }

  /*-------------------------------------------------- 1.幂律彩虹*/
  /*模型：log10(P) = a + b·log10（自创世以来的天数）。带边界是同一型号在时间轴上移动的价格（最低=−27个月，紫色顶部−9，蓝色+9，绿色+27，黄色+45，橙色+63，红色+81个月）。它不是固定区间乘以价格倍数。*/
  var RC = ["#8b5cf6", "#2563eb", "#22c55e", "#eab308", "#f97316", "#ef4444"];

  function plDays(t) {
    return (t - parseD(DATA.rainbow.genesis)) / 86400000 + 1;
  }
  function plModel(t) {
    return Math.pow(10, DATA.rainbow.a + DATA.rainbow.b * Math.log10(plDays(t)));
  }
  function plShift(t, months) {
    return Math.pow(10, DATA.rainbow.a + DATA.rainbow.b * Math.log10(plDays(t) + months * DATA.rainbow.monthDays));
  }
  function plEdges() {
    return [DATA.rainbow.lowMonths].concat(DATA.rainbow.bandMonths);
  }

  function bandLabel(i) {
    if (i < 0) return TX.bandBelow;
    var list = ["紫色", "蓝色", "绿色", "黄色", "橙色", "红色"];
    return list[i] || TX.bandAbove;
  }

  function renderRainbow(host, w) {
    var h = w < 520 ? 300 : 420;
    var m = { l: w < 520 ? 40 : 54, r: 12, t: w < 520 ? 20 : 24, b: 22 };
    var o = { w: w, h: h, m: m };
    var t0 = parseD(DATA.rainbow.xStart), t1 = parseD(DATA.rainbow.xEnd);
    var edges = plEdges();
    var vmin = 1;
    var vmax = plShift(t1, edges[edges.length - 1]) * 1.3;
    var g = makeLog(t0, t1, vmin, vmax, o);
    var clip = "rbclip";
    var s = svgOpen(w, h, TX.legendModel) + '<defs><clipPath id="' + clip + '"><rect x="' + m.l + '" y="' + m.t + '" width="' + (w - m.l - m.r) + '" height="' + (h - m.t - m.b) + '"/></clipPath></defs>';

    s += '<g clip-path="url(#' + clip + ')">';
    for (var b = 0; b < edges.length - 1; b++) {
      var top = [], bot = [];
      for (var t = t0; t <= t1 + 86400000; t += 7 * 86400000) {
        var tx = Math.min(t, t1);
        var x = g.X(tx);
        top.push(x.toFixed(1) + " " + g.Y(plShift(tx, edges[b + 1])).toFixed(1));
        bot.push(x.toFixed(1) + " " + g.Y(plShift(tx, edges[b])).toFixed(1));
      }
      s += '<polygon points="' + top.join(",") + "," + bot.reverse().join(",") +
        '" fill="' + RC[b] + '" fill-opacity="0.9"/>';
    }

    /*幂律回归线*/
    var modelPath = "";
    for (var tt = t0; tt <= t1 + 86400000; tt += 7 * 86400000) {
      var mx = Math.min(tt, t1);
      modelPath += (modelPath ? " L" : "M") + g.X(mx).toFixed(1) + " " + g.Y(plModel(mx)).toFixed(1);
    }
    s += '<path d="' + modelPath + '" fill="none" stroke="#ffe08a" stroke-width="1.2" stroke-opacity=".95"/>';

    /*支撑（低）——带的底部边界*/
    var lowPath = "";
    for (var lt = t0; lt <= t1 + 86400000; lt += 7 * 86400000) {
      var lx = Math.min(lt, t1);
      lowPath += (lowPath ? " L" : "M") + g.X(lx).toFixed(1) + " " + g.Y(plShift(lx, edges[0])).toFixed(1);
    }
    s += '<path d="' + lowPath + '" fill="none" stroke="#c4b5fd" stroke-width="1.5"/>';

    /*实际价格 — 仅在 2013 年之后描述*/
    var pricePts = pts("p").filter(function (p) { return p[0] >= t0; });
    s += '<path d="' + linePath(pricePts, g.X, g.Y) + '" fill="none" stroke="#0b0f17" stroke-width="3.4" stroke-opacity=".5"/>';
    s += '<path d="' + linePath(pricePts, g.X, g.Y) + '" fill="none" stroke="#ffffff" stroke-width="1.7"/>';

    /*半衰期垂直虚线*/
    ["2012-11-28", "2016-07-09", "2020-05-11", "2024-04-20", "2028-05-16"].forEach(function (d, i) {
      var ht = parseD(d);
      if (ht < t0 || ht > t1) return;
      var hx = g.X(ht);
      s += '<line x1="' + hx.toFixed(1) + '" y1="' + m.t + '" x2="' + hx.toFixed(1) + '" y2="' + (h - m.b) + '" stroke="#e2e8f0" stroke-width="1" stroke-dasharray="3 4" stroke-opacity=".5"/>';
    });

    s += "</g>";
    s += axes(g);
    s += yTicksLog(g, [1, 10, 100, 1000, 10000, 100000, 1000000]);

    /*半衰期标签 — 放置在上边距，因此不会与价格线或 Y 轴重叠*/
    [TX.h1, TX.h2, TX.h3, TX.h4, TX.h5].forEach(function (label, i) {
      var ht = parseD(["2012-11-28", "2016-07-09", "2020-05-11", "2024-04-20", "2028-05-16"][i]);
      if (ht < t0 || ht > t1) return;
      var hx = g.X(ht);
      var cw = Math.max(label.length * 8.2 + 10, 26);
      var bx = Math.min(Math.max(hx - cw / 2, m.l - 6), w - m.r - cw + 6);
      s += '<g><rect x="' + bx.toFixed(1) + '" y="2" width="' + cw.toFixed(1) + '" height="14" rx="7" fill="#1e293b" fill-opacity=".92" stroke="#94a3b8" stroke-opacity=".45"/>' +
        '<text x="' + (bx + cw / 2).toFixed(1) + '" y="12.3" fill="#cbd5e1" font-size="9" font-weight="700" text-anchor="middle">' + C.esc(label) + "</text></g>";
    });

    /*当前位置*/
    var pn = DATA.now.price, tn = lastT();
    s += '<circle cx="' + g.X(tn).toFixed(1) + '" cy="' + g.Y(pn).toFixed(1) + '" r="4.5" fill="#fff" stroke="#0b0f17" stroke-width="2"/>';
    s += "</svg>";
    host.innerHTML = s;

    setText("bandChip", TX.band.replace("{b}", bandLabel(DATA.now.band)));
    setText("bandChipSub", TX.bandSub.replace("{r}", DATA.now.ratioTrend.toFixed(2)).replace("{l}", DATA.now.ratioLow.toFixed(2)));
    var lg = document.getElementById("rainbowLegend");
    if (lg) {
      var html = "";
      for (var i = edges.length - 2; i >= 0; i--) {
        html += '<span class="cyc-lg' + (i === DATA.now.band ? " is-on" : "") + '"><i style="background:' + RC[i] + '"></i>' + C.esc(bandLabel(i)) + "</span>";
      }
      html += '<span class="cyc-lg' + (DATA.now.band < 0 ? " is-on" : "") + '"><i style="background:#c4b5fd;height:3px;border-radius:2px"></i>' + C.esc(TX.legendLow) + "</span>";
      html += '<span class="cyc-lg"><i style="background:#ffe08a;height:3px;border-radius:2px"></i>' + C.esc(TX.legendModel) + "</span>";
      html += '<span class="cyc-lg"><i style="background:#ffffff;height:3px;border-radius:2px"></i>' + C.esc(TX.legendPrice) + "</span>";
      lg.innerHTML = html;
    }
  }

  /*-------------------------------------------------- 2. 200周线/4年线热力图*/
  function ratioColor(r) {
    if (r >= 2.0) return "#ef4444";
    if (r >= 1.3) return "#f97316";
    if (r >= 1.0) return "#facc15";
    if (r >= 0.85) return "#a3e635";
    if (r >= 0.7) return "#22c55e";
    return "#0ea5e9";
  }

  function renderMaHeat(host, w) {
    var h = w < 470 ? 240 : 330;
    var m = { l: w < 470 ? 40 : 52, r: 12, t: 12, b: 40 };
    var o = { w: w, h: h, m: m };
    var g = makeLog(parseD("2011-06-01"), lastT(), 1, 200000, o);
    var s = svgOpen(w, h);

    /*200主线下方阴影部分*/
    var under = [];
    for (var i = 0; i < T.length; i++) {
      var p = S.p[i], q = S.ma1400[i];
      under.push([T[i], (p && q && p < q) ? p : null]);
    }
    s += axes(g);
    s += yTicksLog(g, [1, 10, 100, 1000, 10000, 100000]);
    s += '<path d="' + linePath(under, g.X, g.Y) + '" fill="none" stroke="#0ea5e9" stroke-width="2.6" stroke-opacity=".35"/>';
    s += '<path d="' + linePath(pts("ma1400"), g.X, g.Y) + '" fill="none" stroke="#e2e8f0" stroke-width="1.6"/>';
    s += '<path d="' + linePath(pts("sma1458"), g.X, g.Y) + '" fill="none" stroke="#38bdf8" stroke-width="1.3" stroke-dasharray="5 4"/>';
    s += '<path d="' + linePath(pts("p"), g.X, g.Y) + '" fill="none" stroke="#f7931a" stroke-width="1.15" stroke-opacity=".9"/>';

    /*每月加热带*/
    var stripY = h - 11, stripH = 9;
    var monthStart = null, lastP = null, lastQ = null;
    var cells = [];
    for (var j = 0; j < T.length; j++) {
      var d = new Date(T[j]);
      var key = d.getUTCFullYear() * 100 + d.getUTCMonth();
      if (monthStart === null) monthStart = { x: T[j], key: key };
      if (key !== monthStart.key) {
        cells.push({ x0: monthStart.x, key: monthStart.key, p: lastP, q: lastQ });
        monthStart = { x: T[j], key: key };
      }
      lastP = S.p[j]; lastQ = S.ma1400[j];
    }
    cells.push({ x0: monthStart.x, key: monthStart.key, p: lastP, q: lastQ });
    for (var k = 0; k < cells.length - 1; k++) {
      var c0 = cells[k], c1 = cells[k + 1];
      if (!c0.p || !c0.q) continue;
      var x0 = g.X(c0.x0), x1 = g.X(c1.x0);
      s += '<rect x="' + x0.toFixed(1) + '" y="' + stripY + '" width="' + Math.max(x1 - x0 - 0.6, 0.7).toFixed(1) +
        '" height="' + stripH + '" fill="' + ratioColor(c0.p / c0.q) + '" fill-opacity=".9"/>';
    }

    var cx = g.X(lastT()), cy = g.Y(S.p[S.p.length - 1]);
    s += '<circle cx="' + cx.toFixed(1) + '" cy="' + cy.toFixed(1) + '" r="3.6" fill="#f7931a"/>';
    s += "</svg>";
    host.innerHTML = s;

    var lg = document.getElementById("maHeatLegend");
    if (lg) {
      var bands = [[0.7, "#0ea5e9", "~0.7"], [0.85, "#22c55e", "0.7~0.85"], [1.0, "#a3e635", "0.85~1.0"],
        [1.3, "#facc15", "1.0~1.3"], [2.0, "#f97316", "1.3~2.0"], [99, "#ef4444", "2.0~"]];
      lg.innerHTML = '<span class="cyc-lg"><b>' + C.esc(TX.maHeatLegend) + "</b></span>" + bands.map(function (b) {
        return '<span class="cyc-lg"><i style="background:' + b[1] + '"></i>' + b[2] + "</span>";
      }).join("");
    }
  }

  /* --------------------------------------------------- 3. Mayer Multiple */
  function renderMayer(host, w) {
    var h = w < 470 ? 240 : 320;
    var m = { l: w < 470 ? 34 : 44, r: 12, t: 12, b: 22 };
    var o = { w: w, h: h, m: m };
    var g = makeLin(parseD("2012-01-01"), lastT(), 0, 6, o);
    var s = svgOpen(w, h);
    s += '<rect x="' + m.l + '" y="' + g.Y(0.8).toFixed(1) + '" width="' + (w - m.l - m.r) + '" height="' + (g.Y(0) - g.Y(0.8)).toFixed(1) + '" fill="#22c55e" fill-opacity=".10"/>';
    s += '<rect x="' + m.l + '" y="' + g.Y(2.4).toFixed(1) + '" width="' + (w - m.l - m.r) + '" height="' + (g.Y(1.5) - g.Y(2.4)).toFixed(1) + '" fill="#f59e0b" fill-opacity=".13"/>';
    s += '<rect x="' + m.l + '" y="' + m.t + '" width="' + (w - m.l - m.r) + '" height="' + (g.Y(2.4) - m.t).toFixed(1) + '" fill="#ef4444" fill-opacity=".13"/>';
    s += axes(g);
    [0, 1, 2, 3, 4, 5, 6].forEach(function (v) {
      var y = g.Y(v);
      s += '<line x1="' + m.l + '" y1="' + y.toFixed(1) + '" x2="' + (w - m.r) + '" y2="' + y.toFixed(1) + '" stroke="rgba(148,163,184,.12)"/>';
      s += '<text x="' + (m.l - 5) + '" y="' + (y + 3.5).toFixed(1) + '" fill="#8290a8" font-size="10.5" text-anchor="end">' + v.toFixed(1) + "</text>";
    });
    [[0.8, TX.cheap], [2.4, TX.hot]].forEach(function (b) {
      var y = g.Y(b[0]);
      s += '<line x1="' + m.l + '" y1="' + y.toFixed(1) + '" x2="' + (w - m.r) + '" y2="' + y.toFixed(1) + '" stroke="#cbd5e1" stroke-opacity=".45" stroke-dasharray="4 4"/>';
      s += '<text x="' + (w - m.r - 2) + '" y="' + (y - 4).toFixed(1) + '" fill="#94a3b8" font-size="9.5" text-anchor="end">' + C.esc(b[1]) + "</text>";
    });
    s += '<path d="' + linePath(pts("mayer"), g.X, function (v) { return g.Y(Math.min(v, 6)); }) + '" fill="none" stroke="#f7931a" stroke-width="1.4"/>';
    var vNow = S.mayer[S.mayer.length - 1];
    s += '<circle cx="' + g.X(lastT()).toFixed(1) + '" cy="' + g.Y(Math.min(vNow, 6)).toFixed(1) + '" r="3.8" fill="#f7931a" stroke="#0b0f17" stroke-width="1.6"/>';
    s += '<text x="' + (w - m.r - 2) + '" y="' + (g.Y(Math.min(vNow, 6)) + 14).toFixed(1) + '" fill="#f7931a" font-size="11" font-weight="700" text-anchor="end">' + vNow.toFixed(2) + "</text>";
    s += "</svg>";
    host.innerHTML = s;
  }

  /* ------------------------------------------------------- 4. MVRV Z-Score */
  /*范围（共识标准）：0或更少绿色（低估/底部）·0~2中性·2~3橙色（考虑卖出/分割利润）·3或更多红色（强烈过热）该点是每个半衰期中每日Z（zLows）最低的一天。*/
  var Z_PIN = "#4ade80";

  function zSeries() {
    var out = [];
    var zd = DATA.zDaily;
    if (zd && zd.v) {
      if (zd.start) {
        /*连续天数：开始日期 + 第 i 天（省略日期数组以减少 JSON 大小）*/
        var t0z = parseD(zd.start);
        for (var i = 0; i < zd.v.length; i++) out.push([t0z + i * 86400000, zd.v[i]]);
      } else if (zd.d) {
        for (var j = 0; j < zd.d.length; j++) out.push([parseD(zd.d[j]), zd.v[j]]);
      }
      if (out.length) return out;
    }
    return pts("z");
  }

  function pinLabel(low) {
    var t = parseD(low.d);
    var d = new Date(t);
    var yy = String(d.getUTCFullYear()).slice(2);
    var sameYear = d.getUTCFullYear() === new Date(lastT()).getUTCFullYear();
    return "'" + yy + (sameYear ? "." + ("0" + (d.getUTCMonth() + 1)).slice(-2) : "") + " " + Number(low.z).toFixed(2);
  }

  function renderZ(host, w) {
    var h = w < 470 ? 240 : 320;
    var m = { l: w < 470 ? 34 : 44, r: 12, t: 12, b: 22 };
    var o = { w: w, h: h, m: m };
    var g = makeLin(parseD("2011-01-01"), lastT(), -1.5, 10.5, o);
    var s = svgOpen(w, h);
    var x0 = m.l, x1 = w - m.r, yBot = h - m.b;
    var fs = w < 470 ? 8.4 : 9.4;

    /*间隔明暗：3个或更多红色，2至3个橙色，0个或更少绿色*/
    s += '<rect x="' + x0 + '" y="' + m.t + '" width="' + (x1 - x0) + '" height="' + (g.Y(3) - m.t).toFixed(1) + '" fill="#ef4444" fill-opacity=".14"/>';
    s += '<rect x="' + x0 + '" y="' + g.Y(3).toFixed(1) + '" width="' + (x1 - x0) + '" height="' + (g.Y(2) - g.Y(3)).toFixed(1) + '" fill="#f59e0b" fill-opacity=".15"/>';
    s += '<rect x="' + x0 + '" y="' + g.Y(0).toFixed(1) + '" width="' + (x1 - x0) + '" height="' + (yBot - g.Y(0)).toFixed(1) + '" fill="#22c55e" fill-opacity=".13"/>';

    /*部分标签由图表下方的图例 (#mvrvLegend) 进行解释。在图表中，仅将2.0·3.0基线标签放置在右侧。*/
    s += axes(g);
    [-1, 0, 2, 3, 4, 6, 8, 10].forEach(function (v) {
      var y = g.Y(v);
      var hot = v === 2 || v === 3;
      var stroke = v === 0 ? "rgba(226,232,240,.4)" : (v === 2 ? "rgba(251,191,36,.65)" : (v === 3 ? "rgba(248,113,113,.65)" : "rgba(148,163,184,.12)"));
      s += '<line x1="' + x0 + '" y1="' + y.toFixed(1) + '" x2="' + x1 + '" y2="' + y.toFixed(1) + '" stroke="' + stroke + '"' + (v === 0 || hot ? ' stroke-dasharray="4 4"' : "") + "/>";
      s += '<text x="' + (m.l - 5) + '" y="' + (y + 3.5).toFixed(1) + '" fill="#8290a8" font-size="10.5" text-anchor="end">' + v + "</text>";
    });
    /*2.0·3.0基线标签（右）*/
    var narrow = w < 470;
    s += '<text x="' + (x1 - 3) + '" y="' + (g.Y(2) - 5).toFixed(1) + '" fill="#fbbf24" font-size="' + fs + '" text-anchor="end" stroke="#0b0f17" stroke-width="2.6" stroke-opacity=".85" paint-order="stroke">' + C.esc(narrow ? "2.0" : TX.zSellLine) + "</text>";
    s += '<text x="' + (x1 - 3) + '" y="' + (g.Y(3) - 5).toFixed(1) + '" fill="#f87171" font-size="' + fs + '" text-anchor="end" stroke="#0b0f17" stroke-width="2.6" stroke-opacity=".85" paint-order="stroke">' + C.esc(narrow ? "3.0" : TX.zHotLine) + "</text>";

    /*该曲线显示每日值（代表每周样本中的低点）。*/
    var zr = zSeries();
    s += '<path d="' + linePath(zr, g.X, function (v) { return g.Y(Math.min(Math.max(v, -1.5), 10.5)); }) + '" fill="none" stroke="#60a5fa" stroke-width="1.5"/>';

    /*每个周期最低的 Z 引脚*/
    (DATA.zLows || []).forEach(function (low) {
      var t = parseD(low.d);
      if (!isFinite(t) || t < g.t0 || t > g.t1) return;
      var px = g.X(t), py = g.Y(Math.max(low.z, -1.5));
      var right = px > x1 - 64;
      s += '<circle cx="' + px.toFixed(1) + '" cy="' + py.toFixed(1) + '" r="3.7" fill="' + Z_PIN + '" stroke="#0b0f17" stroke-width="1.6"/>';
      s += '<text x="' + (right ? px - 6 : px).toFixed(1) + '" y="' + (py + fs + 5).toFixed(1) + '" fill="' + Z_PIN + '" font-size="' + fs + '" font-weight="700" text-anchor="' + (right ? "end" : "middle") + '">' + C.esc(pinLabel(low)) + "</text>";
    });

    var zn = S.z[S.z.length - 1];
    s += '<circle cx="' + g.X(lastT()).toFixed(1) + '" cy="' + g.Y(Math.min(zn, 10.5)).toFixed(1) + '" r="3.8" fill="#60a5fa" stroke="#0b0f17" stroke-width="1.6"/>';
    s += '<text x="' + (x1 - 2) + '" y="' + (g.Y(Math.min(zn, 10.5)) - 8).toFixed(1) + '" fill="#93c5fd" font-size="11" font-weight="700" text-anchor="end">' + zn.toFixed(2) + "</text>";
    s += "</svg>";
    host.innerHTML = s;
  }

  /* --------------------------------------------------------- 5. Pi Cycle */
  function renderPi(host, w) {
    var h = w < 470 ? 250 : 330;
    var m = { l: w < 470 ? 40 : 52, r: 12, t: 12, b: 22 };
    var o = { w: w, h: h, m: m };
    var g = makeLog(parseD("2011-06-01"), lastT(), 1, 300000, o);
    var s = svgOpen(w, h);
    s += axes(g);
    s += yTicksLog(g, [1, 10, 100, 1000, 10000, 100000]);
    s += '<path d="' + linePath(pts("p"), g.X, g.Y) + '" fill="none" stroke="#94a3b8" stroke-width="1" stroke-opacity=".8"/>';
    s += '<path d="' + linePath(pts("pi350x2"), g.X, g.Y) + '" fill="none" stroke="#ef4444" stroke-width="1.7"/>';
    s += '<path d="' + linePath(pts("pi111"), g.X, g.Y) + '" fill="none" stroke="#f7931a" stroke-width="1.7"/>';

    var upIdx = 0;
    DATA.piCross.forEach(function (c) {
      if (c.type !== "up") return;
      var t = parseD(c.d);
      if (t < g.t0) return;
      var x = g.X(t);
      var yy = (upIdx++ % 2) ? 24 : 42;
      s += '<line x1="' + x.toFixed(1) + '" y1="' + m.t + '" x2="' + x.toFixed(1) + '" y2="' + (h - m.b) + '" stroke="#ef4444" stroke-width="1" stroke-dasharray="3 4" stroke-opacity=".55"/>';
      var cw = 44;
      s += '<g><rect x="' + (x - cw / 2).toFixed(1) + '" y="' + yy + '" width="' + cw + '" height="15" rx="7.5" fill="#7f1d1d" fill-opacity=".85"/>' +
        '<text x="' + x.toFixed(1) + '" y="' + (yy + 10.8) + '" fill="#fecaca" font-size="8.6" text-anchor="middle">' + c.d.slice(0, 7) + "</text></g>";
    });
    s += "</svg>";
    host.innerHTML = s;
  }

  /*-------------------------------------------------- 6.周期轨迹对比*/
  function renderCycles(host, w) {
    var h = w < 520 ? 250 : 330;
    var m = { l: w < 520 ? 38 : 48, r: 22, t: 12, b: 24 };
    var o = { w: w, h: h, m: m };
    var g = makeLog(0, 1458, 0.3, 200, { w: w, h: h, m: m });
    var cycClip = "cycclip";
    /*x 是“自半衰期以来的天数”，因此使用天数而不是时间戳。*/
    g.X = function (d) { return m.l + d / 1458 * (w - m.l - m.r); };
    var s = svgOpen(w, h) + '<defs><clipPath id="' + cycClip + '"><rect x="' + m.l + '" y="' + m.t + '" width="' + (w - m.l - m.r) + '" height="' + (h - m.t - m.b) + '"/></clipPath></defs>';
    [0.5, 1, 2, 5, 10, 20, 50, 100].forEach(function (v) {
      var y = g.Y(v);
      s += '<line x1="' + m.l + '" y1="' + y.toFixed(1) + '" x2="' + (w - m.r) + '" y2="' + y.toFixed(1) + '" stroke="rgba(148,163,184,.12)"/>';
      s += '<text x="' + (m.l - 5) + '" y="' + (y + 3.5).toFixed(1) + '" fill="#8290a8" font-size="10.5" text-anchor="end">' + v + "x</text>";
    });
    [0, 365, 730, 1095, 1458].forEach(function (d) {
      var x = g.X(d);
      s += '<line x1="' + x.toFixed(1) + '" y1="' + m.t + '" x2="' + x.toFixed(1) + '" y2="' + (h - m.b) + '" stroke="rgba(148,163,184,.10)"/>';
      var yr = d === 0 ? "0" : (Math.abs(d - Math.round(d / 365) * 365) < 5 ? String(Math.round(d / 365)) : (d / 365).toFixed(1)) + TX.year;
      s += '<text x="' + x.toFixed(1) + '" y="' + (h - m.b + 15) + '" fill="#8290a8" font-size="10.5" text-anchor="middle">' + yr + "</text>";
    });
    s += '<g clip-path="url(#' + cycClip + ')">';
    var COLORS = ["#475569", "#64748b", "#38bdf8", "#f7931a"];
    DATA.cycles.forEach(function (c, idx) {
      var color = COLORS[idx] || "#94a3b8";
      var last = idx === DATA.cycles.length - 1;
      var d = "";
      for (var i = 0; i < c.d.length; i++) d += (i ? " L" : " M") + g.X(c.d[i]).toFixed(1) + " " + g.Y(c.v[i]).toFixed(1);
      s += '<path d="' + d + '" fill="none" stroke="' + color + '" stroke-width="' + (last ? 2.4 : 1.5) + '" stroke-opacity="' + (last ? 1 : 0.75) + '"/>';
      if (last) {
        var lx = g.X(c.d[c.d.length - 1]), ly = g.Y(c.v[c.v.length - 1]);
        s += '<circle cx="' + lx.toFixed(1) + '" cy="' + ly.toFixed(1) + '" r="4" fill="#f7931a" stroke="#0b0f17" stroke-width="1.6"/>';
        s += '<text x="' + Math.min(lx + 7, w - 46).toFixed(1) + '" y="' + (ly + 13).toFixed(1) + '" fill="#f7931a" font-size="10.5" font-weight="700">' + c.v[c.v.length - 1].toFixed(2) + "x</text>";
      }
    });
    s += "</g></svg>";
    host.innerHTML = s;

    var lg = document.getElementById("cycleLegend");
    if (lg) {
      lg.innerHTML = DATA.cycles.map(function (c, i) {
        var peak = Math.max.apply(null, c.v);
        return '<span class="cyc-lg' + (i === DATA.cycles.length - 1 ? " is-on" : "") + '"><i style="background:' + (COLORS[i] || "#94a3b8") + '"></i>' +
          C.esc(TX.cycleLegend.replace("{l}", cycleLabel(c, i))) + " · " + C.esc(TX.cyclePeak.replace("{m}", peak >= 10 ? Math.round(peak) : peak.toFixed(1))) + "</span>";
      }).join("");
    }
  }

  /*------------------------------------------------------------------ 恐惧/贪婪量表*/
  function renderFng(host, value, label) {
    var w = Math.max(Math.min(host.clientWidth || 220, 260), 180);
    var h = 128;
    var cx = w / 2, cy = h - 18, r = Math.min(w * 0.36, 92);
    var colors = ["#ef4444", "#f97316", "#facc15", "#a3e635", "#22c55e"];
    var s = svgOpen(w, h, TX.fng);
    for (var i = 0; i < 5; i++) {
      var a0 = Math.PI + i * Math.PI / 5, a1 = Math.PI + (i + 1) * Math.PI / 5 - 0.02;
      var x0 = cx + r * Math.cos(a0), y0 = cy + r * Math.sin(a0);
      var x1 = cx + r * Math.cos(a1), y1 = cy + r * Math.sin(a1);
      s += '<path d="M' + x0.toFixed(1) + " " + y0.toFixed(1) + " A" + r + " " + r + " 0 0 1 " + x1.toFixed(1) + " " + y1.toFixed(1) +
        '" fill="none" stroke="' + colors[i] + '" stroke-width="10" stroke-opacity=".85"/>';
    }
    var val = isFinite(value) ? Math.max(0, Math.min(100, value)) : 0;
    var ang = Math.PI + val / 100 * Math.PI;
    var nx = cx + (r - 8) * Math.cos(ang), ny = cy + (r - 8) * Math.sin(ang);
    s += '<line x1="' + cx + '" y1="' + cy + '" x2="' + nx.toFixed(1) + '" y2="' + ny.toFixed(1) + '" stroke="#e2e8f0" stroke-width="2.4" stroke-linecap="round"/>';
    s += '<circle cx="' + cx + '" cy="' + cy + '" r="3.6" fill="#e2e8f0"/>';
    s += '<text x="' + cx + '" y="' + (cy - 44) + '" fill="#fff" font-size="30" font-weight="800" text-anchor="middle">' + (isFinite(value) ? Math.round(value) : "—") + "</text>";
    s += '<text x="' + cx + '" y="' + (cy - 24) + '" fill="#94a3b8" font-size="10.5" text-anchor="middle">' + C.esc(label || "") + "</text>";
    s += '<text x="' + (cx - r - 2) + '" y="' + (cy + 12) + '" fill="#8290a8" font-size="9" text-anchor="middle">0</text>';
    s += '<text x="' + (cx + r + 2) + '" y="' + (cy + 12) + '" fill="#8290a8" font-size="9" text-anchor="middle">100</text>';
    s += "</svg>";
    host.innerHTML = s;
  }

  /*--------------------------------------------------------------------------- 填写数字*/
  function setText(id, v) {
    var el = document.getElementById(id);
    if (el) el.textContent = v;
  }

  function setBadge(name, v) {
    var list = document.querySelectorAll('[data-cyc-badge="' + name + '"]');
    for (var i = 0; i < list.length; i++) list[i].textContent = v;
  }

  /*---------------------------------------------------------------------------------- 交通灯*/
  /*标准（韩国和英国通用）：彩虹功率法则带支持线~蓝绿·绿·黄·黄·橙~红·红与200主线相比小于1.0倍绿色·1.0至2.0倍黄色·超过2.0倍红色迈尔倍数0.8倍或更少绿色·0.8至2.4倍黄色·2.4倍或更多红色MVRV Z分数 0.5倍或更少绿色· 0.5~2.0 黄色 · 2.0~3.0 橙色（考虑出售） · 3.0 以上 红色 Pi 周期差异小于 0% 绿色 · 0~10% 黄色 · 10% 以上 红色 恐惧/贪婪指数 25 以下 绿色（极度恐惧） · 25~75 黄色 · 75 以上 红色（极度贪婪）*/
  var LEVEL_TEXT = { green: "lvCheap", yellow: "lvNeutral", orange: "lvSell", red: "lvHot" };

  var LIGHTS = {};        /* tile id → green/yellow/orange/red, read by the composite gauge on top */

  function setLight(tileId, tagId, lv, textKey) {
    LIGHTS[tileId] = lv;
    var el = document.getElementById(tileId);
    if (el) {
      el.classList.remove("is-green", "is-yellow", "is-orange", "is-red");
      el.classList.add("is-" + lv);
      el.setAttribute("data-light", lv);
    }
    setText(tagId, textKey ? TX[textKey] : "");
  }

  function bandLevel(band) {
    if (band < 2) return "green";
    return band < 4 ? "yellow" : "red";
  }

  function paintSignals(n) {
    setLight("tile-rainbow", "tagRainbow", bandLevel(n.band), LEVEL_TEXT[bandLevel(n.band)]);
    var lvMa = n.ratio200w < 1 ? "green" : (n.ratio200w < 2 ? "yellow" : "red");
    setLight("tile-ma200w", "tagMa200w", lvMa, LEVEL_TEXT[lvMa]);
    var lvMayer = n.mayer <= 0.8 ? "green" : (n.mayer < 2.4 ? "yellow" : "red");
    setLight("tile-mayer", "tagMayer", lvMayer, LEVEL_TEXT[lvMayer]);
    var lvZ = n.z <= 0.5 ? "green" : (n.z < 2 ? "yellow" : (n.z < 3 ? "orange" : "red"));
    setLight("tile-mvrv", "tagZ", lvZ, LEVEL_TEXT[lvZ]);
    var lvPi = n.piSpread < 0 ? "green" : (n.piSpread < 10 ? "yellow" : "red");
    setLight("tile-pi", "tagPi", lvPi, LEVEL_TEXT[lvPi]);
  }

  /*登陆日和经过的天数均按今天 (KST) 计算，而不是数据库日期。 halfing.html 与倒计时相同的标准。*/
  function kstTodayMs() {
    var d = new Date(Date.now() + 9 * 3600000);
    return Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate());
  }
  function daysTo(utcMs) { return Math.round((utcMs - kstTodayMs()) / 86400000); }

  /*摘要图块的价格倍数是根据屏幕上显示的实时价格重新计算的（以确保其不偏离数据的收盘价）。*/
  var LIVE = { usd: null };
  function view(n) {
    var p = LIVE.usd && LIVE.usd > 0 ? LIVE.usd : n.price;
    var v = {};
    for (var k in n) if (Object.prototype.hasOwnProperty.call(n, k)) v[k] = n[k];
    v.price = p;
    if (n.ma1400) v.ratio200w = p / n.ma1400;
    if (n.ma200) v.mayer = p / n.ma200;
    if (n.model) v.ratioTrend = p / n.model;
    if (n.low) v.ratioLow = p / n.low;
    return v;
  }

  /* the numbers a month ago (30 days) and the light they showed — the last line of the six cards.
     Label + traffic-light dot + that day's value. The dot colour uses the same rules as the live cards. */
  function numText(v, dp, unit) {
    if (v === null || v === undefined || !isFinite(v)) return null;
    return v.toFixed(dp) + (unit || "");
  }

  function monthLine(id, text, lv) {
    var el = document.getElementById(id);
    if (!el) return;
    if (!text) {
      el.textContent = "—";
      el.className = "cyc-sum-d";
      return;
    }
    el.className = "cyc-sum-d" + (lv ? " is-" + lv : "");
    el.innerHTML = '<span class="cyc-dl">' + C.esc(TX.monthAgo) + '</span><i class="cyc-dot"></i>' + C.esc(text);
  }

  /* traffic-light levels — exactly the rules paintSignals uses */
  function maLevel(r) { return r < 1 ? "green" : (r < 2 ? "yellow" : "red"); }
  function mayerLevel(v) { return v <= 0.8 ? "green" : (v < 2.4 ? "yellow" : "red"); }
  function zLevel(v) { return v <= 0.5 ? "green" : (v < 2 ? "yellow" : (v < 3 ? "orange" : "red")); }
  function piLevel(v) { return v < 0 ? "green" : (v < 10 ? "yellow" : "red"); }
  function fngLevel(v) { return v <= 25 ? "green" : (v < 75 ? "yellow" : "red"); }

  function paintDiffs() {
    var m = DATA && DATA.monthAgo;
    if (!m) return;
    monthLine("diffBand", numText(m.ratioTrend, 2, TX.x), isFinite(m.band) ? bandLevel(m.band) : null);
    monthLine("diffMa200w", numText(m.ratio200w, 2, TX.x), isFinite(m.ratio200w) ? maLevel(m.ratio200w) : null);
    monthLine("diffMayer", numText(m.mayer, 2, TX.x), isFinite(m.mayer) ? mayerLevel(m.mayer) : null);
    monthLine("diffZ", numText(m.z, 2, ""), isFinite(m.z) ? zLevel(m.z) : null);
    monthLine("diffPi", numText(m.piSpread, 0, "%"), isFinite(m.piSpread) ? piLevel(m.piSpread) : null);
  }

  function paintSummary() {
    var n = view(DATA.now);
    var sinceDays = -daysTo(Date.UTC(2024, 3, 20));      /*第四次减半 2024-04-20*/
    var toHalving = daysTo(Date.UTC(2028, 4, 16));       /*第五次减半 2028-05-16*/

    setText("cycDays", sinceDays.toLocaleString(EN ? "en-US" : "ko-KR") + TX.day);
    setText("cycHalvingPct", Math.round(sinceDays / 1458 * 100) + "%");
    setText("cycToHalving", toHalving.toLocaleString(EN ? "en-US" : "ko-KR") + TX.day);

    setText("sumBand", TX.band.replace("{b}", bandLabel(n.band)));
    setText("sumBandVal", n.ratioTrend.toFixed(2) + TX.x);
    setText("sumMa200w", n.ratio200w.toFixed(2) + TX.x);
    setText("sumMayer", n.mayer.toFixed(2) + TX.x);
    setText("sumZ", n.z.toFixed(2));
    setText("sumPi", n.piSpread.toFixed(0) + "%");
    setBadge("ma200w", n.ratio200w.toFixed(2) + TX.x);
    setBadge("mayer", n.mayer.toFixed(2) + TX.x);
    setBadge("z", n.z.toFixed(2));
    setBadge("pi", n.piSpread.toFixed(0) + "%");
    setText("sumMvrv", n.mvrv.toFixed(2));
    setText("cycSrcDate", DATA.meta.lastDate.replace(/-/g, "."));
    /* Fill #cycPos (4th-cycle track end day) from the latest data date so the static text never goes stale. */
    (function () {
      var cp = document.getElementById("cycPos");
      if (!cp) return;
      var lastMs = parseD(String(DATA.meta.lastDate));
      var posDays = Math.round((lastMs - Date.UTC(2024, 3, 20)) / 86400000);
      if (isFinite(posDays) && posDays >= 0) cp.textContent = "第 " + posDays;
    })();
    paintDiffs();

    var pct = 0, cnt = 0;
    for (var i = 0; i < S.p.length; i++) {
      if (S.p[i] <= n.price) pct++;
      cnt++;
    }
    setText("sumBandPct", TX.rank.replace("{p}", String(100 - Math.round(pct / cnt * 100))));

    paintSignals(n);
    paintTop(n);
  }

  /* -------------------------------------- top three boxes (cycle position) */
  /* 1) average the six traffic lights as 0–3 and place it on the four-zone gauge
     2) 4th halving -> last peak -> now -> 5th halving timeline
     3) price vs the power law trend line and Low line (log axis, 0.2x–2.5x) */
  var LV_VAL = { green: 0, yellow: 1, orange: 2, red: 3 };
  var PL_LO = 0.2, PL_HI = 2.5;      /* power law gauge axis: multiple of the model (log) */
  var H4_MS = Date.UTC(2024, 3, 20); /* 4th halving 2024-04-20 */
  var PEAK_MS = Date.UTC(2025, 9, 6);/* this cycle peak 2025-10-06 */
  var PEAK_USD = 126080;             /* peak price (site-wide reference) */
  /* this cycle low (site-wide reference); a lower live price takes its place. */
  var CYC_LOW_USD = 40832;
  var CYC_LOW_ISO = "2026-12-05";
  var CYC_SPAN = 1458;               /* the site-wide four-year cycle length */

  function logX(r) {
    var lo = Math.log(PL_LO) / Math.LN10, hi = Math.log(PL_HI) / Math.LN10;
    var v = (Math.log(Math.max(r, 0.0001)) / Math.LN10 - lo) / (hi - lo) * 100;
    return Math.max(2, Math.min(97, v));
  }

  function setLeft(id, v) {
    var el = document.getElementById(id);
    if (el) el.style.left = v.toFixed(1) + "%";
  }

  function setWidth(id, v) {
    var el = document.getElementById(id);
    if (el) el.style.width = v.toFixed(1) + "%";
  }

  function usdText(v) {
    if (!isFinite(v)) return "—";
    if (D && D.fmtUsd) return D.fmtUsd(v);
    return "$" + Math.round(v).toLocaleString("en-US");
  }

  /* render a UTC data date (YYYY.MM.DD on the Korean pages, "2026 年 12 月 5 日" here) */
  function dateText(ms) {
    var d = new Date(ms);
    return d.toLocaleDateString("zh-CN", { month: "short", day: "numeric", year: "numeric", timeZone: "UTC" });
  }

  function pctText(v) {
    if (!isFinite(v)) return "—";
    return (v > 0 ? "+" : "") + Math.round(v) + "%";
  }

  function paintTop(n) {
    /* 1 · composite position */
    var keys = ["tile-rainbow", "tile-ma200w", "tile-mayer", "tile-mvrv", "tile-pi", "tile-fng"];
    var sum = 0, known = 0, cnt = { green: 0, yellow: 0, orange: 0, red: 0 };
    keys.forEach(function (k) {
      var lv = LIGHTS[k];
      if (!lv || !(lv in LV_VAL)) return;
      sum += LV_VAL[lv]; known++; cnt[lv]++;
    });
    if (known) {
      var avg = sum / known;
      var st = avg < 0.5 ? ["green", "posKeyGreen"]
        : avg < 1.25 ? ["green", "posKeyCheap"]
        : avg < 1.75 ? ["yellow", "posKeyNeutral"]
        : avg < 2.5 ? ["orange", "posKeySell"]
        : ["red", "posKeyHot"];
      var badge = document.getElementById("posBadge");
      if (badge) {
        badge.textContent = TX[st[1]];
        badge.className = "cyc-pos-badge is-" + st[0];
      }
      setText("posBadgeSub", known < keys.length
        ? TX.posSubPending.replace("{g}", String(cnt.green))
        : TX.posSub.replace("{g}", String(cnt.green)).replace("{r}", String(cnt.orange + cnt.red)));
      setLeft("posPin", 12.5 + avg * 25);
    }

    /* 2 · halving timeline + this cycle low (site-wide reference) */
    var since = -daysTo(H4_MS);
    var nowX = Math.max(2, Math.min(99, since / CYC_SPAN * 100));
    var peakX = Math.max(2, Math.min(99, -daysTo(PEAK_MS) / CYC_SPAN * 100));
    setWidth("tlFill", nowX);
    setLeft("tlNow", nowX);
    setLeft("tlNowLb", nowX);
    setLeft("tlPeakTick", peakX);
    setLeft("tlPeakLb", peakX);
    setText("tlNowText", TX.tlNow
      .replace("{d}", since.toLocaleString("en-US"))
      .replace("{p}", String(Math.round(since / CYC_SPAN * 100))));
    var lowP = n.price && n.price > 0 ? Math.min(CYC_LOW_USD, n.price) : CYC_LOW_USD;
    setText("tlLow", usdText(lowP));
    setText("tlLowDate", lowP < CYC_LOW_USD ? dateText(kstTodayMs()) : dateText(parseD(CYC_LOW_ISO)));
    setText("tlLowMdd", ((lowP / PEAK_USD - 1) * 100).toFixed(1).replace("-", "−") + "%");

    /* 3 · price vs the power law trend line and Low line */
    var lowMult = (n.low && n.model) ? n.low / n.model : 0.47;
    setLeft("plPin", logX(n.ratioTrend));
    setLeft("plLowMark", logX(lowMult));
    setLeft("plModelMark", logX(1));
    setText("plRatio", n.ratioTrend.toFixed(2) + TX.x);
    setText("plWhere", n.ratioLow < 1 ? TX.plBelow
      : n.ratioTrend < 1 ? TX.plIn
      : n.ratioTrend < 1.6 ? TX.plAbove : TX.plHot);
    setText("plLowMark", TX.plMarkLow.replace("{v}", lowMult.toFixed(2)));
    setText("plModelMark", TX.plMarkModel.replace("{v}", "1.00"));
    setText("plModel", usdText(n.model));
    setText("plLow", usdText(n.low));
    setText("posMa200w", n.ratio200w.toFixed(2) + TX.x);
    if (n.price > 0) {
      /* distance from the current price up to the Low line and the trend line */
      setText("plUpLow", pctText((n.low / n.price - 1) * 100));
      setText("plUpModel", pctText((n.model / n.price - 1) * 100));
    }
  }

  /* --------------------------------------------------------------- fear & greed */
  var FNG_LABEL = {
    ko: {
      "极度恐惧": "极度恐惧", "恐惧": "恐怖", "中性": "中立性",
      "贪婪": "贪婪", "极度贪婪": "极度贪婪"
    },
    en: { "Extreme Fear": "极度恐惧", "Fear": "恐惧", "Neutral": "中立", "Greed": "贪婪", "Extreme Greed": "极度贪婪" }
  };

  var fngState = { v: NaN, label: "" };

  function paintFng() {
    var host = document.getElementById("fngGauge");
    if (host) renderFng(host, fngState.v, fngState.label);
  }

  function loadFng() {
    if (!document.getElementById("fngGauge")) return;
    var lang = "en";
    paintFng();
    fetch("https://api.alternative.me/fng/?limit=32", { cache: "no-store" })
      .then(function (r) { return r.json(); })
      .then(function (j) {
        var d = j && j.data && j.data[0];
        if (!d) return;
        /* the value 30 days ago (index 30) and the light it showed, for the last line */
        var d30 = j.data[30];
        if (d30) {
          var v30 = Number(d30.value);
          monthLine("diffFng", isFinite(v30) ? String(v30) : null, isFinite(v30) ? fngLevel(v30) : null);
        }
        fngState.v = Number(d.value);
        fngState.label = (FNG_LABEL[lang] || FNG_LABEL.ko)[d.value_classification] || d.value_classification;
        var lv = fngState.v <= 25 ? "green" : (fngState.v < 75 ? "yellow" : "red");
        setLight("tile-fng", "tagFng", lv, lv === "green" ? "lvFear" : (lv === "yellow" ? "lvNeutral" : "lvGreed"));
        paintFng();
        setText("sumFng", fngState.v + " · " + fngState.label);
        setText("fngNote", TX.fngNote.replace("{l}", fngState.label));
        /* once Fear & Greed arrives, redraw the composite gauge with all six signals */
        if (DATA && DATA.now) paintTop(view(DATA.now));
      })
      .catch(function () { /*将仪表留空。*/ });
  }

  /*-  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  开始*/
  function draw() {
    var jobs = [
      ["rainbowChart", renderRainbow],
      ["maHeatChart", renderMaHeat],
      ["mayerChart", renderMayer],
      ["mvrvChart", renderZ],
      ["piChart", renderPi],
      ["cycleChart", renderCycles]
    ];
    jobs.forEach(function (j) {
      var host = document.getElementById(j[0]);
      if (!host) return;
      C.watch(host, function (w) {
        /*如果在布局之前以 0 到几十 px 的宽度绘制，您将得到一个负矩形 - 跳过它。*/
        if (!w || w < 140) return;
        j[1](host, w);
      });
    });
    var fng = document.getElementById("fngGauge");
    if (fng) {
      C.watch(fng, function () { paintFng(); });
    }
  }

  var LAST_USD = null;
  function LW_USD_CHANGED(usd) {
    if (!usd || Math.abs((LAST_USD || 0) - usd) < 0.01) return false;
    LAST_USD = usd;
    return true;
  }

  function boot() {
    paintSummary();
    draw();
    loadFng();
    if (D && D.on) {
      D.on(function () {
        /*当实时价格到来时，汇总图块的乘数和排名会以相同的价格重新计算。*/
        var d = D.state.data;
        LIVE.usd = d && d.usd;
        setText("cycLiveMdd", d.athChange ? d.athChange.toFixed(1) + "%" : "—");
        if (LW_USD_CHANGED(d.usd)) paintSummary();
      });
    }
    if (D && D.load) D.load();
  }

  C.fetchJson(C.dataUrl("assets/data/cycle-metrics.json"))
    .then(function (j) {
      DATA = j;
      S = j.series;
      T = S.d.map(parseD);
      boot();
    })
    .catch(function () {
      ["rainbowChart", "maHeatChart", "mayerChart", "mvrvChart", "piChart", "cycleChart"].forEach(function (id) {
        var el = document.getElementById(id);
        if (el) el.innerHTML = '<p class="small muted mb-0">' + C.esc(TX.fail) + "</p>";
      });
    });
})();
