/*============================================================================== sma50-deriv.js — 50 周移动平均线分化和价格突破 直观的收益验证 · 50W SMA 一阶导数（斜率%/周）连续 2 周 +/- 转换 → 买入/卖出信号 · 价格 50W SMA 向上/向下突破 vs 50W 差异化 vs 简单持有累计资产曲线（2015 年至今） · 第二次差异化（4 周平滑加速%p/周）→ 及早发现放缓 =================================================================================================*/
(function () {
  "use strict";

  var C = window.BCChart;
  var D = window.BtcData;
  if (!C) return;

  var lang = String(document.documentElement.lang || "ko").toLowerCase().slice(0, 2);
  var I18N = {
    zh: {
      buy: "买入 · 上升趋势",
      sell: "卖出 · 现金等待",
      early: "缓慢下降·观看",
      sma50: "50W SMA",
      d1: "一阶导数（斜率）",
      d2: "第二导数（加速）",
      price: "比特币价格（对数）",
      buyPin: "斜坡购买",
      sellPin: "斜坡销售",
      perWeek: "%/周",
      ppPerWeek: "每周/每周",
      noteBuy: "50W SMA 斜率已连续 2 周以上保持正值，确认了宏观上升趋势。",
      noteSell: "50W SMA 斜率为负。从历史上看，在二阶导数转正之前持有现金更为安全。",
      noteEarly: "斜率仍然为负，但二阶导数（加速度）变为正值——看跌势头正在放缓。",
      verifyTitle: "120D Cross 与 50W Cross 与 50W 衍生产品与混合产品 — 增长 10,000 美元",
      verifySub: "2015 年 1 月以来的股票曲线（平线 = 在熊市期间安全持有现金）",
      winLabel: "胜率",
      sHybrid: "⚡ 120D + 50W Accel Hybrid（回报和防守第一）",
      sHybridDesc: "当收盘价高于 120 天 SMA 时买入，该 SMA 正在上涨，且 50 W SMA 二阶导数（加速）为正。收盘价低于 120 天 SMA 或距峰值 -25% 的追踪止损时退出——快速进出。",
      sCross1: "售价50W Cross（二防）",
      sCross1Desc: "在 50W SMA 上方买入，在下方卖出。防守稳固（-68.6%），交易较少，锯齿状温和。",
      sCross120: "价格120D Cross（2号回归）",
      sCross120Desc: "~17W SMA。非常快的进入和高回报（第二），但需要频繁交易，50% 的洗盘率。",
      sDeriv2: "50W SMA 衍生产品",
      sDeriv2Desc: "以 2 周 50W 斜率翻转买入/卖出。进入2-3个月后，自2015年以来胜率100%。",
      sHold: "买入并持有",
      sHoldDesc: "坚持每个周期。没有时间错误，但遭受了 -77% 至 -84% 的全面回撤。",
      wins: "瓦",
      losses: "L",
      mddLabel: "最大回撤",
      nowLabel: "现在",
      posCash: "现金",
      posBtc: "比特币",
      recentTitle: "近期交易（2020 年至今）",
      recentCross: "价格50W十字",
      recentDeriv: "50W衍生品",
      recentHybrid: "混合（120D + 50W 加速）",
      holdingNow: "打开"
        }
  };
  var T = I18N.zh;

  var DATA = null;
  var LIVE_USD = null;

  function $(id) { return document.getElementById(id); }

  function runBacktest(dates, prices, maArr, d1, startIdx, mode, d2) {
    var state = mode === "hold" ? "BTC" : "CASH";
    var cash = mode === "hold" ? 0 : 10000;
    var btc = mode === "hold" ? 10000 / prices[startIdx] : 0;
    var trades = [], entryP = prices[startIdx], entryD = dates[startIdx];
    var curve = [], peak = 10000, mdd = 0, peakP = 0;

    for (var i = startIdx; i < prices.length; i++) {
      if (mode === "cross") {
        if (maArr[i] && maArr[i - 1]) {
          if (state === "CASH" && prices[i] > maArr[i] && prices[i - 1] <= maArr[i - 1]) {
            btc = cash / prices[i]; cash = 0; state = "BTC"; entryP = prices[i]; entryD = dates[i];
          } else if (state === "BTC" && prices[i] < maArr[i] && prices[i - 1] >= maArr[i - 1]) {
            cash = btc * prices[i];
            trades.push({ ed: entryD, ep: entryP, xd: dates[i], xp: prices[i], ret: (prices[i] / entryP - 1) * 100 });
            btc = 0; state = "CASH";
          }
        }
      } else if (mode === "deriv2") {
        if (state === "CASH" && d1[i] > 0 && d1[i - 1] > 0 && d1[i - 2] <= 0) {
          btc = cash / prices[i]; cash = 0; state = "BTC"; entryP = prices[i]; entryD = dates[i];
        } else if (state === "BTC" && d1[i] < 0 && d1[i - 1] < 0 && d1[i - 2] >= 0) {
          cash = btc * prices[i];
          trades.push({ ed: entryD, ep: entryP, xd: dates[i], xp: prices[i], ret: (prices[i] / entryP - 1) * 100 });
          btc = 0; state = "CASH";
        }
      } else if (mode === "hybrid") {
        /* Hybrid: buy when close > 120D(17W) SMA and SMA is rising and 50W 2nd derivative > 0.
           Sell when close crosses below the 120D SMA or falls 25% from the peak close since entry. */
        if (state === "CASH") {
          if (i > 0 && maArr[i] && maArr[i - 1] && prices[i] > maArr[i] && maArr[i] > maArr[i - 1] && d2[i] > 0) {
            btc = cash / prices[i]; cash = 0; state = "BTC"; entryP = prices[i]; entryD = dates[i]; peakP = prices[i];
          }
        } else {
          if (prices[i] > peakP) peakP = prices[i];
          var crossDn = maArr[i] && maArr[i - 1] && prices[i] < maArr[i] && prices[i - 1] >= maArr[i - 1];
          if (crossDn || (prices[i] / peakP - 1) <= -0.25) {
            cash = btc * prices[i];
            trades.push({ ed: entryD, ep: entryP, xd: dates[i], xp: prices[i], ret: (prices[i] / entryP - 1) * 100 });
            btc = 0; state = "CASH"; peakP = 0;
          }
        }
      }
      var eq = cash + btc * prices[i];
      if (eq > peak) peak = eq;
      var dd = (eq / peak - 1) * 100;
      if (dd < mdd) mdd = dd;
      curve.push(eq);
    }
    var finalVal = curve[curve.length - 1];
    if (state === "BTC" && mode !== "hold") {
      trades.push({ ed: entryD, ep: entryP, xd: null, xp: prices[prices.length - 1], ret: (prices[prices.length - 1] / entryP - 1) * 100 });
    }
    var wins = trades.filter(function (t) { return t.ret > 0; }).length;
    return {
      finalVal: finalVal,
      mult: finalVal / 10000,
      mdd: mdd,
      wins: wins,
      losses: trades.length - wins,
      total: trades.length,
      state: state,
      curve: curve,
      trades: trades
    };
  }

  function compute(livePrice) {
    if (!DATA || !DATA.series) return null;
    var dates = DATA.series.d.slice();
    var prices = DATA.series.p.slice();
    if (livePrice && livePrice > 0) prices[prices.length - 1] = livePrice;
    var n = prices.length;
    var sma17 = new Array(n), sma50 = new Array(n), d1 = new Array(n), d1s = new Array(n), d2 = new Array(n);
    var i;
    for (i = 16; i < n; i++) {
      var s17 = 0;
      for (var k17 = i - 16; k17 <= i; k17++) s17 += prices[k17];
      sma17[i] = s17 / 17;
    }
    for (i = 49; i < n; i++) {
      var sum = 0;
      for (var j = i - 49; j <= i; j++) sum += prices[j];
      sma50[i] = sum / 50;
    }
    for (i = 50; i < n; i++) d1[i] = (sma50[i] / sma50[i - 1] - 1) * 100;
    for (i = 53; i < n; i++) d1s[i] = (d1[i] + d1[i - 1] + d1[i - 2] + d1[i - 3]) / 4;
    for (i = 54; i < n; i++) d2[i] = d1s[i] - d1s[i - 1];

    var state = "CASH", signals = [];
    for (i = 52; i < n; i++) {
      if (state === "CASH" && d1[i] > 0 && d1[i - 1] > 0 && d1[i - 2] <= 0) {
        state = "BTC";
        signals.push({ idx: i, type: "buy", date: dates[i], price: prices[i] });
      } else if (state === "BTC" && d1[i] < 0 && d1[i - 1] < 0 && d1[i - 2] >= 0) {
        state = "CASH";
        signals.push({ idx: i, type: "sell", date: dates[i], price: prices[i] });
      }
    }

    var btStart = 0;
    for (i = 0; i < n; i++) { if (dates[i] >= "2015-01-01") { btStart = i; break; } }
    var cross120 = runBacktest(dates, prices, sma17, d1, btStart, "cross");
    var cross1 = runBacktest(dates, prices, sma50, d1, btStart, "cross");
    var deriv2 = runBacktest(dates, prices, sma50, d1, btStart, "deriv2");
    var hybrid = runBacktest(dates, prices, sma17, d1, btStart, "hybrid", d2);
    var hold = runBacktest(dates, prices, sma50, d1, btStart, "hold");

    return {
      dates: dates, prices: prices, sma50: sma50, d1: d1, d2: d2,
      state: state, signals: signals, btStart: btStart,
      lastPrice: prices[n - 1], lastSma: sma50[n - 1], lastD1: d1[n - 1], lastD2: d2[n - 1],
      bt: { cross120: cross120, cross1: cross1, deriv2: deriv2, hybrid: hybrid, hold: hold }
    };
  }

  function updateKPIs(res) {
    if (!res) return;
    var badge = $("sma50SignalBadge");
    var note = $("sma50SignalNote");
    var isBuy = res.state === "BTC";
    var isEarly = !isBuy && res.lastD2 > 0;
    if (badge) {
      badge.textContent = isBuy ? T.buy : (isEarly ? T.early : T.sell);
      badge.className = "badge " + (isBuy ? "is-green" : (isEarly ? "is-yellow" : "is-red"));
    }
    if (note) {
      note.textContent = isBuy ? T.noteBuy : (isEarly ? T.noteEarly : T.noteSell);
    }
    var elSma = $("sma50CurVal"), elD1 = $("sma50CurD1"), elD2 = $("sma50CurD2");
    if (elSma) elSma.textContent = "$" + Math.round(res.lastSma).toLocaleString("en-US");
    if (elD1) {
      elD1.textContent = (res.lastD1 >= 0 ? "+" : "") + res.lastD1.toFixed(2) + T.perWeek;
      elD1.className = "v " + (res.lastD1 >= 0 ? "up" : "down");
    }
    if (elD2) {
      elD2.textContent = (res.lastD2 >= 0 ? "+" : "") + res.lastD2.toFixed(2) + T.ppPerWeek;
      elD2.className = "v " + (res.lastD2 >= 0 ? "up" : "down");
    }
  }

  function fmtVal(v) {
    if (v >= 1e6) return "$" + (v / 1e6).toFixed(2) + "M";
    if (v >= 1e3) return "$" + Math.round(v / 1e3).toLocaleString("en-US") + "K";
    return "$" + Math.round(v).toLocaleString("en-US");
  }

  function renderVerifyChart(res, W) {
    var dates = res.dates.slice(res.btStart);
    var c120 = res.bt.cross120.curve, c1 = res.bt.cross1.curve, d2 = res.bt.deriv2.curve, h = res.bt.hold.curve, hyb = res.bt.hybrid.curve;
    var n = dates.length;
    var compact = W < 540;
    var H = compact ? 220 : 270;
    var pad = { l: compact ? 48 : 60, r: 16, t: 16, b: 26 };

    var maxEq = 10000;
    for (var i = 0; i < n; i++) {
      if (c120[i] > maxEq) maxEq = c120[i];
      if (c1[i] > maxEq) maxEq = c1[i];
      if (d2[i] > maxEq) maxEq = d2[i];
      if (h[i] > maxEq) maxEq = h[i];
      if (hyb[i] > maxEq) maxEq = hyb[i];
    }
    var minLog = Math.log10(5000), maxLog = Math.log10(maxEq * 1.4);
    function X(idx) { return pad.l + (idx / (n - 1)) * (W - pad.l - pad.r); }
    function Y(v) {
      var lv = Math.log10(Math.max(5000, v));
      return pad.t + (1 - (lv - minLog) / (maxLog - minLog)) * (H - pad.t - pad.b);
    }

    var svg = ['<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="资产曲线对比">'];
    [10000, 100000, 1000000, 5000000].forEach(function (tv) {
      if (tv > maxEq * 1.3) return;
      var y = Y(tv);
      var lbl = tv >= 1e6 ? "$" + (tv / 1e6) + "M" : "$" + (tv / 1e3) + "K";
      svg.push('<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) + '" stroke="#1e293b" stroke-width="1"/>');
      svg.push('<text x="' + (pad.l - 7) + '" y="' + (y + 3.5).toFixed(1) + '" font-size="10.5" fill="#94a3b8" text-anchor="end">' + lbl + '</text>');
    });

    var lastYr = "";
    for (i = 0; i < n; i++) {
      var yr = dates[i].slice(0, 4);
      if (yr !== lastYr) {
        lastYr = yr;
        var xy = X(i);
        svg.push('<line x1="' + xy.toFixed(1) + '" y1="' + pad.t + '" x2="' + xy.toFixed(1) + '" y2="' + (H - pad.b) + '" stroke="#172030" stroke-width="1"/>');
        if (!compact || Number(yr) % 2 === 0) {
          svg.push('<text x="' + xy.toFixed(1) + '" y="' + (H - 8) + '" font-size="10.5" fill="#94a3b8" text-anchor="middle">' + yr + '</text>');
        }
      }
    }

    function poly(arr, col, width, dash) {
      var p = "";
      for (var k = 0; k < arr.length; k++) {
        p += (k === 0 ? "M" : " L") + X(k).toFixed(1) + " " + Y(arr[k]).toFixed(1);
      }
      svg.push('<path d="' + p + '" fill="none" stroke="' + col + '" stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : '') + '/>');
    }
    poly(h, "#64748b", "1.4", "4 3");
    poly(d2, "#22c55e", "2.1");
    poly(c1, "#38bdf8", "2.1");
    poly(c120, "#f59e0b", "2.2");
    poly(hyb, "#a78bfa", "2.5");

    svg.push('</svg>');
    return svg.join("");
  }

  function renderVerify(res, W) {
    var sec = $("sma50-deriv");
    if (!sec) return;
    var wrap = sec.querySelector(".wrap");
    if (!wrap) return;

    var box = $("sma50VerifyBox");
    if (!box) {
      box = document.createElement("div");
      box.id = "sma50VerifyBox";
      box.className = "card";
      box.style.marginTop = "18px";
      wrap.appendChild(box);
    }

    var c120 = res.bt.cross120, c1 = res.bt.cross1, d2 = res.bt.deriv2, h = res.bt.hold, hyb = res.bt.hybrid;
    var cards = [
      { title: T.sHybrid, col: "#a78bfa", desc: T.sHybridDesc, d: hyb, rec: hyb.wins + T.wins + " " + hyb.losses + T.losses },
      { title: T.sCross120, col: "#f59e0b", desc: T.sCross120Desc, d: c120, rec: c120.wins + T.wins + " " + c120.losses + T.losses },
      { title: T.sCross1, col: "#38bdf8", desc: T.sCross1Desc, d: c1, rec: c1.wins + T.wins + " " + c1.losses + T.losses },
      { title: T.sDeriv2, col: "#22c55e", desc: T.sDeriv2Desc, d: d2, rec: d2.wins + T.wins + " " + d2.losses + T.losses },
      { title: T.sHold, col: "#94a3b8", desc: T.sHoldDesc, d: h, rec: "—" }
    ];

    var cardsHtml = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin-top:14px;">';
    cards.forEach(function (c) {
      var st = c.d.state === "BTC" ? T.posBtc : T.posCash;
      var wr = c.d.total > 0 ? Math.round(c.d.wins / c.d.total * 100) + "%" : "—";
      cardsHtml += '<div style="padding:14px;border-radius:10px;background:#0b1220;border:1px solid ' + (c.col === "#a78bfa" ? "#a78bfa" : "#1e293b") + ';">' +
        '<div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:6px;">' +
        '<span style="font-weight:700;color:' + c.col + ';font-size:0.92rem;line-height:1.3;">' + C.esc(c.title) + '</span>' +
        '<span style="flex:none;font-size:0.78rem;padding:2px 8px;border-radius:99px;background:#162032;color:#cbd5e1;">' + C.esc(st) + '</span>' +
        '</div>' +
        '<div style="font-size:1.35rem;font-weight:800;font-family:monospace;color:#f8fafc;">' + fmtVal(c.d.finalVal) + ' <span style="font-size:0.9rem;color:#22c55e;">(×' + Math.round(c.d.mult) + ')</span></div>' +
        '<div style="font-size:0.82rem;color:#94a3b8;margin:6px 0;">' + C.esc(T.mddLabel) + ': <strong style="color:#f87171;">' + c.d.mdd.toFixed(1) + '%</strong>' +
        (c.d.total > 0 ? ' · ' + C.esc(T.winLabel) + ' <strong style="color:#e2e8f0;">' + wr + '</strong> (' + C.esc(c.rec) + ')' : '') + '</div>' +
        '<p class="small muted mb-0" style="line-height:1.45;">' + C.esc(c.desc) + '</p>' +
        '</div>';
    });
    cardsHtml += '</div>';

    function tradeChips(trades) {
      return trades.slice(-4).map(function (tr) {
        var col = tr.ret >= 0 ? "#22c55e" : "#ef4444";
        var ed = tr.ed.slice(2, 7).replace("-", ".");
        var xd = tr.xd ? tr.xd.slice(2, 7).replace("-", ".") : T.holdingNow;
        return '<span style="display:inline-block;padding:4px 8px;margin:3px 4px 3px 0;border-radius:6px;background:#0f172a;border:1px solid #1e293b;font-size:0.8rem;">' +
          ed + '→' + xd + ' <strong style="color:' + col + ';">' + (tr.ret >= 0 ? "+" : "") + Math.round(tr.ret) + '%</strong></span>';
      }).join("");
    }

    var recentHtml = '<div style="margin-top:16px;padding-top:14px;border-top:1px solid #1e293b;">' +
      '<div style="font-size:0.88rem;font-weight:700;margin-bottom:8px;">' + C.esc(T.recentTitle) + '</div>' +
      '<div style="margin-bottom:6px;"><span style="font-size:0.82rem;color:#a78bfa;font-weight:600;margin-right:6px;">' + C.esc(T.recentHybrid) + ':</span>' + tradeChips(hyb.trades) + '</div>' +
      '<div style="margin-bottom:6px;"><span style="font-size:0.82rem;color:#f59e0b;font-weight:600;margin-right:6px;">' + C.esc(T.sCross120) + ':</span>' + tradeChips(c120.trades) + '</div>' +
      '<div style="margin-bottom:6px;"><span style="font-size:0.82rem;color:#38bdf8;font-weight:600;margin-right:6px;">' + C.esc(T.recentCross) + ':</span>' + tradeChips(c1.trades) + '</div>' +
      '<div><span style="font-size:0.82rem;color:#22c55e;font-weight:600;margin-right:6px;">' + C.esc(T.recentDeriv) + ':</span>' + tradeChips(d2.trades) + '</div>' +
      '</div>';

    box.innerHTML =
      '<h3 style="margin:0 0 4px;">' + C.esc(T.verifyTitle) + '</h3>' +
      '<p class="small muted" style="margin:0 0 10px;">' + C.esc(T.verifySub) + '</p>' +
      '<div class="chart-box">' + renderVerifyChart(res, W) + '</div>' +
      '<div class="cyc-legend" style="margin-top:6px;">' +
      '<span class="lg"><i style="background:#a78bfa"></i>' + C.esc(T.sHybrid) + '</span>' +
      '<span class="lg"><i style="background:#f59e0b"></i>' + C.esc(T.sCross120) + '</span>' +
      '<span class="lg"><i style="background:#38bdf8"></i>' + C.esc(T.sCross1) + '</span>' +
      '<span class="lg"><i style="background:#22c55e"></i>' + C.esc(T.sDeriv2) + '</span>' +
      '<span class="lg"><i style="background:#64748b"></i>' + C.esc(T.sHold) + '</span>' +
      '</div>' +
      cardsHtml + recentHtml;
  }

  function renderChart(host, W) {
    var res = compute(LIVE_USD);
    if (!res) return;
    updateKPIs(res);
    renderVerify(res, W);

    var startIdx = 0;
    for (var k = 0; k < res.dates.length; k++) {
      if (res.dates[k] >= "2014-01-01") { startIdx = k; break; }
    }

    var n = res.dates.length - startIdx;
    var compact = W < 540;
    var H = compact ? 340 : 410;
    var pad = { l: compact ? 44 : 58, r: 16, t: 18, b: 28 };
    var topH = Math.round((H - pad.t - pad.b) * 0.56);
    var gap = 20;
    var botTop = pad.t + topH + gap;
    var botH = H - pad.b - botTop;

    function X(i) { return pad.l + ((i - startIdx) / (n - 1)) * (W - pad.l - pad.r); }

    var minLog = Math.log10(150), maxLog = Math.log10(180000);
    function Yp(p) {
      var lp = Math.log10(Math.max(100, p));
      var ratio = (lp - minLog) / (maxLog - minLog);
      return pad.t + (1 - Math.max(0, Math.min(1, ratio))) * topH;
    }

    var d1Min = -4.5, d1Max = 8.5;
    function Yd(v) {
      var ratio = (Math.max(d1Min, Math.min(d1Max, v)) - d1Min) / (d1Max - d1Min);
      return botTop + (1 - ratio) * botH;
    }

    var svg = [];
    svg.push('<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="BTC 50周SMA与一阶导数">');

    [1000, 10000, 100000].forEach(function (pv) {
      var y = Yp(pv);
      svg.push('<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) + '" stroke="#1e293b" stroke-width="1"/>');
      svg.push('<text x="' + (pad.l - 7) + '" y="' + (y + 3.5).toFixed(1) + '" font-size="10.5" fill="#94a3b8" text-anchor="end">$' + (pv >= 1000 ? (pv / 1000) + 'K' : pv) + '</text>');
    });

    var lastY = "";
    for (var i = startIdx; i < res.dates.length; i++) {
      var yr = res.dates[i].slice(0, 4);
      if (yr !== lastY) {
        lastY = yr;
        var xy = X(i);
        svg.push('<line x1="' + xy.toFixed(1) + '" y1="' + pad.t + '" x2="' + xy.toFixed(1) + '" y2="' + (H - pad.b) + '" stroke="#172030" stroke-width="1"/>');
        if (!compact || Number(yr) % 2 === 0) {
          svg.push('<text x="' + xy.toFixed(1) + '" y="' + (H - 8) + '" font-size="10.5" fill="#94a3b8" text-anchor="middle">' + yr + '</text>');
        }
      }
    }

    var pathP = "", pathS = "";
    for (i = startIdx; i < res.dates.length; i++) {
      var px = X(i).toFixed(1);
      pathP += (i === startIdx ? "M" : " L") + px + " " + Yp(res.prices[i]).toFixed(1);
      if (res.sma50[i]) {
        pathS += (pathS === "" ? "M" : " L") + px + " " + Yp(res.sma50[i]).toFixed(1);
      }
    }
    svg.push('<path d="' + pathP + '" fill="none" stroke="#f7931a" stroke-width="1.5" opacity="0.85"/>');
    svg.push('<path d="' + pathS + '" fill="none" stroke="#38bdf8" stroke-width="2.0"/>');

    res.signals.forEach(function (sig) {
      if (sig.idx < startIdx) return;
      var sx = X(sig.idx).toFixed(1);
      var sy = Yp(sig.price).toFixed(1);
      var col = sig.type === "buy" ? "#22c55e" : "#ef4444";
      svg.push('<line x1="' + sx + '" y1="' + pad.t + '" x2="' + sx + '" y2="' + (H - pad.b) + '" stroke="' + col + '" stroke-width="1" stroke-dasharray="2 3" opacity="0.55"/>');
      svg.push('<circle cx="' + sx + '" cy="' + sy + '" r="4" fill="' + col + '" stroke="#0f172a" stroke-width="1.2"/>');
    });

    var y0 = Yd(0);
    svg.push('<line x1="' + pad.l + '" y1="' + y0.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y0.toFixed(1) + '" stroke="#64748b" stroke-width="1"/>');
    svg.push('<text x="' + (pad.l - 7) + '" y="' + (y0 + 3.5).toFixed(1) + '" font-size="10.5" fill="#94a3b8" text-anchor="end">0%</text>');

    var pathD1 = "";
    for (i = startIdx; i < res.dates.length; i++) {
      var val = res.d1[i] || 0;
      var dx = X(i).toFixed(1), dy = Yd(val).toFixed(1);
      pathD1 += (i === startIdx ? "M" : " L") + dx + " " + dy;
    }
    svg.push('<path d="' + pathD1 + '" fill="none" stroke="#cbd5e1" stroke-width="1.3"/>');

    for (i = startIdx + 1; i < res.dates.length; i++) {
      var v0 = res.d1[i - 1] || 0, v1 = res.d1[i] || 0;
      var col = v1 >= 0 ? "rgba(34,197,94,0.32)" : "rgba(239,68,68,0.32)";
      var x0 = X(i - 1).toFixed(1), x1 = X(i).toFixed(1);
      svg.push('<polygon points="' + x0 + ',' + y0.toFixed(1) + ' ' + x0 + ',' + Yd(v0).toFixed(1) + ' ' + x1 + ',' + Yd(v1).toFixed(1) + ' ' + x1 + ',' + y0.toFixed(1) + '" fill="' + col + '"/>');
    }

    svg.push('<text x="' + (W - pad.r) + '" y="' + (botTop + 10) + '" font-size="10" fill="#94a3b8" text-anchor="end">' + C.esc(T.d1) + '</text>');
    svg.push('</svg>');
    host.innerHTML = svg.join("");

    var legend = $("sma50DerivLegend");
    if (legend) {
      legend.innerHTML =
        '<span class="lg"><i style="background:#f7931a"></i>' + C.esc(T.price) + '</span>' +
        '<span class="lg"><i style="background:#38bdf8"></i>' + C.esc(T.sma50) + '</span>' +
        '<span class="lg"><i style="background:#22c55e"></i>' + C.esc(T.buyPin) + '</span>' +
        '<span class="lg"><i style="background:#ef4444"></i>' + C.esc(T.sellPin) + '</span>';
    }
  }

  function boot() {
    var host = $("sma50DerivChart");
    if (!host) return;
    C.watch(host, function (w) {
      if (!w || w < 140) return;
      renderChart(host, w);
    });
    if (D && D.on) {
      D.on(function () {
        var d = D.state.data;
        if (d && d.usd && d.usd !== LIVE_USD) {
          LIVE_USD = d.usd;
          if (host.clientWidth >= 140) renderChart(host, host.clientWidth);
        }
      });
    }
  }

  C.fetchJson(C.dataUrl("assets/data/cycle-metrics.json"))
    .then(function (j) {
      DATA = j;
      boot();
    })
    .catch(function () {});
})();
