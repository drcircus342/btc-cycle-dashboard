/* ==========================================================================
   sma50-deriv.js — 50주 이동평균선 1차·2차 미분 사이클 신호 (index.html #sma50-deriv)
   · 50W SMA 1차 미분(기울기 %/주) 2주 연속 +/- 전환 → 매수/매도 신호
   · 2차 미분(4주 평활 가속도 %p/주) → 하락 둔화 조기 포착
   · 데이터: assets/data/cycle-metrics.json + BtcData 실시간 가격
   ========================================================================== */
(function () {
  "use strict";

  var C = window.BCChart;
  var D = window.BtcData;
  if (!C) return;

  var lang = String(document.documentElement.lang || "ko").toLowerCase().slice(0, 2);
  var I18N = {
    ko: {
      buy: "매수 · 상승 추세",
      sell: "매도 · 현금 대기",
      early: "하락 둔화 · 조기 관찰",
      sma50: "50주선",
      d1: "1차 미분 (기울기)",
      d2: "2차 미분 (가속도)",
      price: "BTC 가격 (로그)",
      buyPin: "매수 전환",
      sellPin: "매도 전환",
      perWeek: "%/주",
      ppPerWeek: "%p/주",
      noteBuy: "50주선 기울기가 2주 연속 플러스(+)입니다. 대세 상승 추세가 유지되고 있습니다.",
      noteSell: "50주선 기울기가 마이너스(-)입니다. 2차 미분이 플러스로 꺾일 때까지 현금 대기가 유리한 구간입니다.",
      noteEarly: "1차 미분은 아직 마이너스(-)지만 2차 미분(가속도)이 플러스(+)로 꺾여 하락 둔화가 시작됐습니다."
    },
    en: {
      buy: "BUY · Uptrend",
      sell: "SELL · Cash Wait",
      early: "Slowing Drop · Watch",
      sma50: "50W SMA",
      d1: "1st Deriv (Slope)",
      d2: "2nd Deriv (Accel)",
      price: "BTC Price (Log)",
      buyPin: "Buy Cross",
      sellPin: "Sell Cross",
      perWeek: "%/wk",
      ppPerWeek: "pp/wk",
      noteBuy: "The 50W SMA slope has stayed positive for 2+ weeks, confirming a macro uptrend.",
      noteSell: "The 50W SMA slope is negative. Historically safer to hold cash until the 2nd derivative turns positive.",
      noteEarly: "Slope is still negative, but 2nd derivative (acceleration) turned positive — bearish momentum is slowing."
    },
    de: {
      buy: "KAUFEN · Aufwärtstrend",
      sell: "VERKAUFEN · Cash",
      early: "Verlangsamung · Fokus",
      sma50: "50W-SMA",
      d1: "1. Ableitung (Steigung)",
      d2: "2. Ableitung (Beschl.)",
      price: "BTC-Preis (Log)",
      buyPin: "Kaufsignal",
      sellPin: "Verkaufssignal",
      perWeek: "%/W",
      ppPerWeek: "Pp/W",
      noteBuy: "Die 50W-SMA-Steigung ist seit 2+ Wochen positiv — Makro-Aufwärtstrend bestätigt.",
      noteSell: "Die 50W-SMA-Steigung ist negativ. Historisch sicherer, Bargeld zu halten, bis die 2. Ableitung dreht.",
      noteEarly: "Steigung noch negativ, aber die 2. Ableitung dreht ins Plus — der Abwärtsdruck lässt nach."
    },
    ja: {
      buy: "買い · 上昇トレンド",
      sell: "売り · 現金待機",
      early: "下落鈍化 · 注目",
      sma50: "50週線",
      d1: "1次微分 (傾き)",
      d2: "2次微分 (加速度)",
      price: "BTC価格 (対数)",
      buyPin: "買い転換",
      sellPin: "売り転換",
      perWeek: "%/週",
      ppPerWeek: "pt/週",
      noteBuy: "50週線の傾きが2週連続プラスです。大局的な上昇トレンドが維持されています。",
      noteSell: "50週線の傾きがマイナスです。2次微分がプラスに転じるまで現金待機が有利な局面です。",
      noteEarly: "傾きはまだマイナスですが、2次微分（加速度）がプラスに転じ、下落の勢いが鈍化しています。"
    },
    es: {
      buy: "COMPRAR · Alcista",
      sell: "VENDER · Efectivo",
      early: "Frenando caída · Ojo",
      sma50: "SMA 50S",
      d1: "1.ª deriv. (Pendiente)",
      d2: "2.ª deriv. (Acel.)",
      price: "Precio BTC (Log)",
      buyPin: "Cruce compra",
      sellPin: "Cruce venta",
      perWeek: "%/sem",
      ppPerWeek: "pp/sem",
      noteBuy: "La pendiente de la SMA de 50 semanas lleva 2+ semanas en positivo, confirmando tendencia alcista.",
      noteSell: "La pendiente es negativa. Históricamente conviene esperar en efectivo hasta que gire la 2.ª derivada.",
      noteEarly: "La pendiente sigue negativa, pero la 2.ª derivada pasó a positivo: la caída pierde fuerza."
    }
  };
  var T = I18N[lang] || I18N.ko;

  var DATA = null;
  var LIVE_USD = null;

  function $(id) { return document.getElementById(id); }

  function compute(livePrice) {
    if (!DATA || !DATA.series) return null;
    var dates = DATA.series.d.slice();
    var prices = DATA.series.p.slice();
    if (livePrice && livePrice > 0) {
      prices[prices.length - 1] = livePrice;
    }
    var n = prices.length;
    var sma50 = new Array(n);
    var d1 = new Array(n);
    var d1s = new Array(n);
    var d2 = new Array(n);
    var i;
    for (i = 49; i < n; i++) {
      var sum = 0;
      for (var j = i - 49; j <= i; j++) sum += prices[j];
      sma50[i] = sum / 50;
    }
    for (i = 50; i < n; i++) {
      d1[i] = (sma50[i] / sma50[i - 1] - 1) * 100;
    }
    for (i = 53; i < n; i++) {
      d1s[i] = (d1[i] + d1[i - 1] + d1[i - 2] + d1[i - 3]) / 4;
    }
    for (i = 54; i < n; i++) {
      d2[i] = d1s[i] - d1s[i - 1];
    }

    var state = "CASH";
    var signals = [];
    for (i = 52; i < n; i++) {
      if (state === "CASH" && d1[i] > 0 && d1[i - 1] > 0 && d1[i - 2] <= 0) {
        state = "BTC";
        signals.push({ idx: i, type: "buy", date: dates[i], price: prices[i] });
      } else if (state === "BTC" && d1[i] < 0 && d1[i - 1] < 0 && d1[i - 2] >= 0) {
        state = "CASH";
        signals.push({ idx: i, type: "sell", date: dates[i], price: prices[i] });
      }
    }

    return {
      dates: dates,
      prices: prices,
      sma50: sma50,
      d1: d1,
      d2: d2,
      state: state,
      signals: signals,
      lastPrice: prices[n - 1],
      lastSma: sma50[n - 1],
      lastD1: d1[n - 1],
      lastD2: d2[n - 1]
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
    var elSma = $("sma50CurVal");
    var elD1 = $("sma50CurD1");
    var elD2 = $("sma50CurD2");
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

  function renderChart(host, W) {
    var res = compute(LIVE_USD);
    if (!res) return;
    updateKPIs(res);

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
    svg.push('<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="BTC 50W SMA & 1st Derivative">');

    // Grid price
    [1000, 10000, 100000].forEach(function (pv) {
      var y = Yp(pv);
      svg.push('<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) + '" stroke="#1e293b" stroke-width="1"/>');
      svg.push('<text x="' + (pad.l - 7) + '" y="' + (y + 3.5).toFixed(1) + '" font-size="10.5" fill="#94a3b8" text-anchor="end">$' + (pv >= 1000 ? (pv / 1000) + 'K' : pv) + '</text>');
    });

    // Year grid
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

    // Price & SMA50 paths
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

    // Buy/Sell signal pins
    res.signals.forEach(function (sig) {
      if (sig.idx < startIdx) return;
      var sx = X(sig.idx).toFixed(1);
      var sy = Yp(sig.price).toFixed(1);
      var col = sig.type === "buy" ? "#22c55e" : "#ef4444";
      svg.push('<line x1="' + sx + '" y1="' + pad.t + '" x2="' + sx + '" y2="' + (H - pad.b) + '" stroke="' + col + '" stroke-width="1" stroke-dasharray="2 3" opacity="0.55"/>');
      svg.push('<circle cx="' + sx + '" cy="' + sy + '" r="4" fill="' + col + '" stroke="#0f172a" stroke-width="1.2"/>');
    });

    // 1st Derivative zero line + area
    var y0 = Yd(0);
    svg.push('<line x1="' + pad.l + '" y1="' + y0.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y0.toFixed(1) + '" stroke="#64748b" stroke-width="1"/>');
    svg.push('<text x="' + (pad.l - 7) + '" y="' + (y0 + 3.5).toFixed(1) + '" font-size="10.5" fill="#94a3b8" text-anchor="end">0%</text>');

    var pathD1 = "";
    for (i = startIdx; i < res.dates.length; i++) {
      var val = res.d1[i] || 0;
      var dx = X(i).toFixed(1);
      var dy = Yd(val).toFixed(1);
      pathD1 += (i === startIdx ? "M" : " L") + dx + " " + dy;
    }
    svg.push('<path d="' + pathD1 + '" fill="none" stroke="#cbd5e1" stroke-width="1.3"/>');

    // Color segments for d1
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
