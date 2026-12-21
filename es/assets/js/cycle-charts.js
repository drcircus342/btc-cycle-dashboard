/* ==========================================================================
   cycle-charts.js — 사이클 대시보드(index.html / en/index.html) 차트 6종
   1) 레인보우 차트        2) 200주선·4년선 히트맵   3) Mayer Multiple 밴드
   4) MVRV Z-Score         5) Pi Cycle Top          6) 사이클 궤적 + 공포·탐욕
   · 데이터: assets/data/cycle-metrics.json (CoinMetrics Community 일별 → 주간 표본)
   · 실시간 가격은 btc-data.js 값을 마지막 점으로 덧붙인다.
   ========================================================================== */
(function () {
  "use strict";

  var C = window.BCChart;
  if (!C) return;

    /* @@CYC-TX@@ */
  var TX = {
    band: "Banda: {b}",
    bandBelow: "por debajo de la línea Low",
    bandAbove: "por encima del techo rojo",
    bandSub: "{r}x el modelo · {l}x la línea Low",
    legendLow: "Low · soporte",
    legendModel: "Regresión de ley de potencia",
    h1: "H1", h2: "H2", h3: "H3", h4: "H4", h5: "H5 (est.)",
    lvCheap: "Barato", lvNeutral: "Neutral", lvHot: "Caliente", lvFear: "Miedo", lvGreed: "Codicia",
    bandTag: "Arcoíris",
    trendNote: "{r}x el modelo de ley de potencia",
    ma200wNote2: "Precio ÷ media de 200 semanas (1.400 días)",
    ma200w: "{r}x la MM de 200 semanas",
    ma200wNote: "Precio ÷ media de 200 semanas (1.400 días)",
    maHeatLegend: "frente a la MM de 200 semanas",
    mayer: "Mayer {v}x",
    mayerNote: "Precio ÷ MM de 200 días · por debajo de 0.8 barato, por encima de 2.4 sobrecalentado",
    z: "MVRV Z {v}",
    zNote: "Por debajo de 0 significa capitalización < capitalización realizada (pérdidas latentes)",
    zSellLine: "2.0 revisar venta",
    zHotLine: "3.0 sobrecalentado",
    lvSell: "Vender",
    pi: "111 días {v}",
    piNote: "{p} frente a 350 días × 2",
    piSignal: "Señal de techo",
    fng: "Miedo y Codicia {v}",
    fngNote: "{l} · 0 (miedo extremo) a 100 (codicia extrema)",
    monthAgo: "Hace 1 mes",
    legendPrice: "Precio de BTC",
    legendMa200w: "MM de 200 semanas (1.400 d)",
    legendSma1458: "MM de 4 años (1.458 d)",
    legendMayer: "Mayer Multiple",
    legendZ: "MVRV Z-Score",
    legendPi111: "MM de 111 días",
    legendPi350: "350 días × 2",
    legendBand: "frente a 200 semanas",
    over: "3+ · muy sobrecalentado",
    cheap: "Barato por debajo de 0.8",
    hot: "Caliente por encima de 2.4",
    now: "Ahora",
    daysToHalving: "{d} días para el siguiente halving",
    pos: "Halving {n} +{d} días · {p}% del ciclo de 4 años",
    cycleLegend: "Halving {l}",
    cyclePeak: "techo {m}x",
    fail: "No se pudieron cargar los datos del gráfico. Recarga la página.",
    src: "Fuente CoinMetrics Community · a {d}",
    redrawAria: "gráfico del ciclo de Bitcoin",
    day: " días",
    years: "a",
    year: "a",
    rank: "El {p}% más bajo de todos los cierres semanales",
    x: "x",
    price: "Precio",
    /* top three boxes — cycle position */
    posKeyGreen: "Suelo · zona barata",
    posKeyCheap: "Barato a neutral",
    posKeyNeutral: "Zona neutral",
    posKeySell: "Zona de revisar venta",
    posKeyHot: "Zona de sobrecalentamiento",
    posSub: "{g} de 6 en verde · {r} en revisar venta o sobrecalentado",
    posSubPending: "{g} de 6 en verde · cargando Miedo y Codicia",
    tlNow: "{d} días · {p}%",
    plBelow: "por debajo de la línea Low",
    plIn: "entre Low y la tendencia",
    plAbove: "por encima de la línea de tendencia",
    plHot: "sobrecalentado",
    plMarkLow: "Low {v}x",
    plMarkModel: "Tendencia {v}x"
  };
  /* @@CYC-TX-END@@ */

  var DATA = null;
  var S = null;
  var T = null;          /* 날짜 타임스탬프 배열 */
  var D = window.BTCData;

  var BAND_COLORS = ["#1d4ed8", "#0ea5e9", "#22c55e", "#84cc16", "#eab308",
    "#f59e0b", "#f97316", "#ef4444", "#b91c1c"];

  var EN = true;

  var CYCLE_EN = ["1.º", "2.º", "3.º", "4.º"];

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
    /* 가로 눈금: 연도 */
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

  /* -------------------------------------------------- 1. 파워법칙 레인보우 */
  /* 모델: log10(P) = a + b·log10(제네시스부터 경과일). 밴드 경계는 같은 모델을
     시간축에서 이동한 가격이다(Low = −27개월, 퍼플 상단 −9, 블루 +9, 그린 +27,
     옐로 +45, 오렌지 +63, 레드 +81개월). 가격 배수를 곱한 고정 밴드가 아니다. */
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
    var list = ["Morado", "Azul", "Verde", "Amarillo", "Naranja", "Rojo"];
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

    /* 파워법칙 회귀선 */
    var modelPath = "";
    for (var tt = t0; tt <= t1 + 86400000; tt += 7 * 86400000) {
      var mx = Math.min(tt, t1);
      modelPath += (modelPath ? " L" : "M") + g.X(mx).toFixed(1) + " " + g.Y(plModel(mx)).toFixed(1);
    }
    s += '<path d="' + modelPath + '" fill="none" stroke="#ffe08a" stroke-width="1.2" stroke-opacity=".95"/>';

    /* 지지선(Low) — 밴드 맨 아래 경계 */
    var lowPath = "";
    for (var lt = t0; lt <= t1 + 86400000; lt += 7 * 86400000) {
      var lx = Math.min(lt, t1);
      lowPath += (lowPath ? " L" : "M") + g.X(lx).toFixed(1) + " " + g.Y(plShift(lx, edges[0])).toFixed(1);
    }
    s += '<path d="' + lowPath + '" fill="none" stroke="#c4b5fd" stroke-width="1.5"/>';

    /* 실제 가격 — 2013년 이후만 그린다 */
    var pricePts = pts("p").filter(function (p) { return p[0] >= t0; });
    s += '<path d="' + linePath(pricePts, g.X, g.Y) + '" fill="none" stroke="#0b0f17" stroke-width="3.4" stroke-opacity=".5"/>';
    s += '<path d="' + linePath(pricePts, g.X, g.Y) + '" fill="none" stroke="#ffffff" stroke-width="1.7"/>';

    /* 반감기 세로 점선 */
    ["2012-11-28", "2016-07-09", "2020-05-11", "2024-04-20", "2028-05-16"].forEach(function (d, i) {
      var ht = parseD(d);
      if (ht < t0 || ht > t1) return;
      var hx = g.X(ht);
      s += '<line x1="' + hx.toFixed(1) + '" y1="' + m.t + '" x2="' + hx.toFixed(1) + '" y2="' + (h - m.b) + '" stroke="#e2e8f0" stroke-width="1" stroke-dasharray="3 4" stroke-opacity=".5"/>';
    });

    s += "</g>";
    s += axes(g);
    s += yTicksLog(g, [1, 10, 100, 1000, 10000, 100000, 1000000]);

    /* 반감기 라벨 — 상단 여백에 배치해 가격선·Y축과 겹치지 않게 한다 */
    [TX.h1, TX.h2, TX.h3, TX.h4, TX.h5].forEach(function (label, i) {
      var ht = parseD(["2012-11-28", "2016-07-09", "2020-05-11", "2024-04-20", "2028-05-16"][i]);
      if (ht < t0 || ht > t1) return;
      var hx = g.X(ht);
      var cw = Math.max(label.length * 8.2 + 10, 26);
      var bx = Math.min(Math.max(hx - cw / 2, m.l - 6), w - m.r - cw + 6);
      s += '<g><rect x="' + bx.toFixed(1) + '" y="2" width="' + cw.toFixed(1) + '" height="14" rx="7" fill="#1e293b" fill-opacity=".92" stroke="#94a3b8" stroke-opacity=".45"/>' +
        '<text x="' + (bx + cw / 2).toFixed(1) + '" y="12.3" fill="#cbd5e1" font-size="9" font-weight="700" text-anchor="middle">' + C.esc(label) + "</text></g>";
    });

    /* 현재 위치 */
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

  /* ----------------------------------------- 2. 200주선·4년선 히트맵 */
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

    /* 200주선 아래 구간 음영 */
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

    /* 월별 히트 스트립 */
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
  /* 구간(합의 기준): 0 이하 초록(저평가·바닥권) · 0~2 중립
     · 2~3 주황(매도 검토·분할 익절) · 3 이상 빨강(강한 과열)
     점은 각 반감기 사이클에서 일별 Z가 가장 낮았던 날(zLows)이다. */
  var Z_PIN = "#4ade80";

  function zSeries() {
    var out = [];
    var zd = DATA.zDaily;
    if (zd && zd.v) {
      if (zd.start) {
        /* 연속 일별: 시작일 + i일 (JSON 크기를 줄이려고 날짜 배열을 생략) */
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

    /* 구간 음영: 3 이상 빨강 · 2~3 주황 · 0 이하 초록 */
    s += '<rect x="' + x0 + '" y="' + m.t + '" width="' + (x1 - x0) + '" height="' + (g.Y(3) - m.t).toFixed(1) + '" fill="#ef4444" fill-opacity=".14"/>';
    s += '<rect x="' + x0 + '" y="' + g.Y(3).toFixed(1) + '" width="' + (x1 - x0) + '" height="' + (g.Y(2) - g.Y(3)).toFixed(1) + '" fill="#f59e0b" fill-opacity=".15"/>';
    s += '<rect x="' + x0 + '" y="' + g.Y(0).toFixed(1) + '" width="' + (x1 - x0) + '" height="' + (yBot - g.Y(0)).toFixed(1) + '" fill="#22c55e" fill-opacity=".13"/>';

    /* 구간 라벨은 차트 아래 범례(#mvrvLegend)가 설명한다. 차트 안에는
       2.0·3.0 기준선 라벨만 오른쪽에 둔다. */
    s += axes(g);
    [-1, 0, 2, 3, 4, 6, 8, 10].forEach(function (v) {
      var y = g.Y(v);
      var hot = v === 2 || v === 3;
      var stroke = v === 0 ? "rgba(226,232,240,.4)" : (v === 2 ? "rgba(251,191,36,.65)" : (v === 3 ? "rgba(248,113,113,.65)" : "rgba(148,163,184,.12)"));
      s += '<line x1="' + x0 + '" y1="' + y.toFixed(1) + '" x2="' + x1 + '" y2="' + y.toFixed(1) + '" stroke="' + stroke + '"' + (v === 0 || hot ? ' stroke-dasharray="4 4"' : "") + "/>";
      s += '<text x="' + (m.l - 5) + '" y="' + (y + 3.5).toFixed(1) + '" fill="#8290a8" font-size="10.5" text-anchor="end">' + v + "</text>";
    });
    /* 2.0 · 3.0 기준선 라벨(오른쪽) */
    var narrow = w < 470;
    s += '<text x="' + (x1 - 3) + '" y="' + (g.Y(2) - 5).toFixed(1) + '" fill="#fbbf24" font-size="' + fs + '" text-anchor="end" stroke="#0b0f17" stroke-width="2.6" stroke-opacity=".85" paint-order="stroke">' + C.esc(narrow ? "2.0" : TX.zSellLine) + "</text>";
    s += '<text x="' + (x1 - 3) + '" y="' + (g.Y(3) - 5).toFixed(1) + '" fill="#f87171" font-size="' + fs + '" text-anchor="end" stroke="#0b0f17" stroke-width="2.6" stroke-opacity=".85" paint-order="stroke">' + C.esc(narrow ? "3.0" : TX.zHotLine) + "</text>";

    /* 곡선은 일별 값(주간 표본에서 빠지는 저점을 그대로 보여 준다) */
    var zr = zSeries();
    s += '<path d="' + linePath(zr, g.X, function (v) { return g.Y(Math.min(Math.max(v, -1.5), 10.5)); }) + '" fill="none" stroke="#60a5fa" stroke-width="1.5"/>';

    /* 각 사이클 최저 Z 핀 */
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

  /* ------------------------------------------------- 6. 사이클 궤적 비교 */
  function renderCycles(host, w) {
    var h = w < 520 ? 250 : 330;
    var m = { l: w < 520 ? 38 : 48, r: 22, t: 12, b: 24 };
    var o = { w: w, h: h, m: m };
    var g = makeLog(0, 1458, 0.3, 200, { w: w, h: h, m: m });
    var cycClip = "cycclip";
    /* x는 '반감기 이후 일수'라 타임스탬프 대신 일수를 그대로 쓴다 */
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

  /* ------------------------------------------------------ 공포·탐욕 게이지 */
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

  /* -------------------------------------------------------------- 숫자 채우기 */
  function setText(id, v) {
    var el = document.getElementById(id);
    if (el) el.textContent = v;
  }

  function setBadge(name, v) {
    var list = document.querySelectorAll('[data-cyc-badge="' + name + '"]');
    for (var i = 0; i < list.length; i++) list[i].textContent = v;
  }

  /* ------------------------------------------------------------ 신호등 */
  /* 기준(한·영 공통):
     레인보우 파워법칙 밴드  지지선~블루 초록 · 그린·옐로 노랑 · 오렌지~레드 빨강
     200주선 대비           1.0배 미만 초록 · 1.0~2.0배 노랑 · 2.0배 이상 빨강
     Mayer Multiple         0.8배 이하 초록 · 0.8~2.4배 노랑 · 2.4배 이상 빨강
     MVRV Z-Score           0.5 이하 초록 · 0.5~2.0 노랑 · 2.0~3.0 주황(매도 검토) · 3.0 이상 빨강
     Pi Cycle 이격          0% 미만 초록 · 0~10% 노랑 · 10% 이상 빨강
     공포·탐욕 지수         25 이하 초록(극단적 공포) · 25~75 노랑 · 75 이상 빨강(극단적 탐욕) */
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

  /* D-day·경과일은 데이터 기준일이 아니라 오늘(KST)로 센다. halving.html 카운트다운과 같은 기준. */
  function kstTodayMs() {
    var d = new Date(Date.now() + 9 * 3600000);
    return Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate());
  }
  function daysTo(utcMs) { return Math.round((utcMs - kstTodayMs()) / 86400000); }

  /* 요약 타일의 가격 배수는 화면에 보이는 실시간 가격으로 다시 계산한다(데이터 종가와 어긋나지 않게). */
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
    var sinceDays = -daysTo(Date.UTC(2024, 3, 20));      /* 4차 반감기 2024-04-20 */
    var toHalving = daysTo(Date.UTC(2028, 4, 16));       /* 5차 반감기 2028-05-16 */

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
      if (isFinite(posDays) && posDays >= 0) cp.textContent = String(posDays);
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

  /* render a UTC data date (YYYY.MM.DD on the Korean pages, "5 dic 2026" here) */
  function dateText(ms) {
    var d = new Date(ms);
    return d.toLocaleDateString("es-ES", { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" });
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
      "Miedo extremo": "극단적 공포", "Miedo": "공포", "Neutral": "중립",
      "Codicia": "탐욕", "Codicia extrema": "극단적 탐욕"
    },
    en: { "Extreme Fear": "Miedo extremo", "Fear": "Miedo", "Neutral": "Neutral", "Greed": "Codicia", "Extreme Greed": "Codicia extrema" }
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
      .catch(function () { /* 게이지는 빈 상태로 둔다 */ });
  }

  /* ------------------------------------------------------------------ 시작 */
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
        /* 레이아웃 전 0~수십 px 너비로 그리면 음수 rect가 생긴다 — 건너뛴다 */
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
        /* 실시간 가격이 오면 요약 타일의 배수·랭크도 같은 가격으로 다시 계산한다. */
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
