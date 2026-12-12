/* ==========================================================================
   sns-share.js — share a result as an Instagram · Threads · Facebook image
   1) Draws PNGs in two formats with HTML5 Canvas.
      · 1080×1080 square — Instagram feed and Threads (large type)
      · 1200×630 wide — Facebook link shares and general sharing
   2) 'Compartir imagen' — where the Web Share API accepts files (iPhone, Android), opens the OS
      share sheet so the image goes straight to the Instagram, Threads or Facebook app; on a
      desktop browser it saves the 1:1 PNG, copies the caption and says so.
   3) 'Publicar en Threads' saves the 1:1 PNG and opens the threads.net composer;
      'Compartir en Facebook' opens sharer.php and 'Copiar pie de foto' writes the clipboard.
   Figures are read from what each tool already rendered on screen; nothing is sent to a server.
   ========================================================================== */
(function () {
  "use strict";

    /* @@SNS-TX@@ */
  var TX = {
    brand: "BT Cycle",
    brandSub: "BTCYCLE",
    site: "bitcyclelab.com",
    barTitle: "Comparte este resultado como imagen",
    barHint: "Publícalo directamente en Instagram, Threads o Facebook",
    sizeBadge: "1080×1080 · 1200×630",
    actShare: "Compartir imagen",
    actSquare: "Guardar 1:1 para Instagram",
    actWide: "Guardar ancho",
    actThreads: "Publicar en Threads",
    actFacebook: "Compartir en Facebook",
    actCaption: "Copiar pie de foto",
    noteReady: "Espera a que carguen las cifras e inténtalo otra vez.",
    noteFail: "No se pudo crear la imagen. Inténtalo en un momento.",
    noteShareOk: "Se abrió el menú de compartir: elige Instagram, Threads o Facebook.",
    noteShareFallback: "Imagen guardada y pie de foto copiado. Pega ambos en Instagram o Threads.",
    noteSquare: "Imagen 1:1 guardada (1080×1080).",
    noteWide: "Imagen ancha guardada (1200×630).",
    noteThreads: "Imagen 1:1 guardada. Adjúntala a la publicación de Threads que acaba de abrirse.",
    noteThreadsBlocked: "Se bloqueó la ventana nueva. El pie de foto está copiado: pégalo en la app de Threads.",
    noteFacebook: "Se abrió la ventana de compartir de Facebook.",
    noteFbBlocked: "Se bloqueó la ventana nueva. El enlace está copiado: pégalo en Facebook.",
    noteCopy: "Pie de foto y hashtags copiados.",
    noteCopyFail: "Se bloqueó la copia. Selecciona las cifras en pantalla y cópialas a mano.",
    asOf: "As of",
    tz: "local time",
    rowsTitle: "Cifras clave",
    bestPrefix: "Máximo: ",
    bestSuffix: "",
    lblPrice: "Precio de BTC",
    lblMdd: "Desde el ATH (MDD)",
    lblAth: "Máximo histórico",
    lblMa: "Múltiplo de la MM de 200 semanas",
    lblTarget: "Techo proyectado",
    lblVsAth: "Desde el ATH",
    lblProgress: "Progreso del halving",
    lblDday: "Días restantes",
    lblEst: "Fecha estimada",
    lblSince: "4th halving",
    lblBlock: "Altura de bloque",
    lblGoal: "Objetivo/mes",
    lblAsset: "Cartera en 10 años",
    lblMonthly: "Mensual en ese año",
    lblDominance: "Dominancia de BTC",
    peakLowCoverage: "Introduce 4 o más métricas para ver una puntuación",
    peakLowMain: "Insuficiente",
    kinds: {
      bottom: {
        label: "Puntuación de similitud con el suelo de Bitcoin",
        rowsTitle: "Ahora",
        caveat: "No es una probabilidad estadística ni una señal de compra",
        hash: "#Bitcoin #BTC #Crypto #BottomSignal",
        head: "[BT Cycle] Similitud con el suelo {main}/100 · {band}",
        detail: "BTC {price} · {mdd} desde el ATH · ATH {ath}"
      },
      peak: {
        label: "Puntuación de sobrecalentamiento de Bitcoin",
        rowsTitle: "Ahora",
        caveat: "Puntuación de sobrecalentamiento, no una probabilidad",
        hash: "#Bitcoin #BTC #Crypto #BitcoinTop",
        head: "[BT Cycle] Sobrecalentamiento {main}/100 · {band}",
        detail: "MM de 200 semanas {ma} · techo proyectado {target} · ahora {price}"
      },
      halving: {
        label: "Días para el 5.º halving",
        rowsTitle: "Métricas del ciclo",
        caveat: "Basado en la fecha estimada; la real se mueve con los tiempos de bloque",
        hash: "#Bitcoin #Halving #BTC #Crypto",
        head: "[BT Cycle] D-{main} para el 5.º halving · {progress}",
        detail: "Est. {est} · 4.º halving {since} · {phase}"
      },
      strategies: {
        label: "Mejor rentabilidad del backtest",
        rowsTitle: "Rentabilidad por estrategia",
        caveat: "Simulación histórica simplificada · sin comisiones ni impuestos",
        hash: "#Bitcoin #Backtest #BTC #Crypto",
        head: "[BT Cycle] Mejor backtest {main}% · {band}",
        detail: "{period}"
      },
      cashflow: {
        label: "Principal necesario para el objetivo de flujo de caja",
        rowsTitle: "Resultado de la simulación",
        caveat: "Solo ilustrativo, no es asesoramiento de inversión",
        hash: "#Bitcoin #Cashflow #Dividend #Crypto",
        head: "[BT Cycle] {goal} al mes · principal {main}",
        detail: "{label} {asset} · {monthly} al mes"
      },
      altcoins: {
        label: "Dominancia de Bitcoin y líderes a 10 días",
        rowsTitle: "Mejores rentabilidades a 10 días",
        caveat: "Alto riesgo · volatilidad extrema · no es asesoramiento de inversión",
        band: "10-day gainers {up}",
        hash: "#Altcoins #BitcoinDominance #Crypto",
        head: "[BT Cycle] Dominancia de BTC {main} · top 10d {top}",
        detail: "mediana 10d {median} · mejor 10d {best}"
      }
    }
  };
  /* @@SNS-TX-END@@ */

  var SITE_URL = "https://www.bitcyclelab.com";
  var FONT_STACK = '"Pretendard","Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic","Noto Sans CJK KR",system-ui,-apple-system,sans-serif';
  var SIZE = { square: [1080, 1080], wide: [1200, 630] };

  function $(id) { return document.getElementById(id); }
  function txt(id) {
    var el = $(id);
    return el ? String(el.textContent || "").replace(/\s+/g, " ").trim() : "";
  }
  function isNum(v) { return typeof v === "number" && isFinite(v); }
  function clamp(n, a, b) { return n < a ? a : n > b ? b : n; }
  function pad2(n) { return String(n).padStart(2, "0"); }
  function numOf(s) {
    var m = String(s == null ? "" : s).replace(/,/g, "").match(/-?\d+(\.\d+)?/);
    return m ? parseFloat(m[0]) : null;
  }
  function usd(v) {
    if (!isNum(v)) return "—";
    return "$" + Math.round(v).toLocaleString("en-US");
  }
  function pct(v, d) {
    if (!isNum(v)) return "—";
    return (v > 0 ? "+" : "") + Number(v).toFixed(d === undefined ? 1 : d) + "%";
  }
  function fmt(tpl, map) {
    return String(tpl).replace(/\{(\w+)\}/g, function (m, k) {
      return map[k] === undefined || map[k] === null || map[k] === "" ? "—" : String(map[k]);
    });
  }
  function stamp(d) {
    return d.getFullYear() + "." + pad2(d.getMonth() + 1) + "." + pad2(d.getDate()) +
      " " + pad2(d.getHours()) + ":" + pad2(d.getMinutes());
  }
  /* map a score (0-100) to a colour
     · overheat score (no rev): higher is red, lower is green
     · bottom similarity score (rev=true): red at 0 through green at 100 */
  function toneOfScore(s, rev) {
    var stops = rev
      ? [[0, [239, 68, 68]], [25, [249, 115, 22]], [50, [250, 204, 21]], [75, [132, 204, 22]], [100, [34, 197, 94]]]
      : [[0, [34, 197, 94]], [25, [132, 204, 22]], [50, [250, 204, 21]], [75, [249, 115, 22]], [100, [239, 68, 68]]];
    s = clamp(isNum(s) ? s : 0, 0, 100);
    for (var i = 1; i < stops.length; i++) {
      if (s <= stops[i][0]) {
        var a = stops[i - 1], b = stops[i];
        var t = (s - a[0]) / (b[0] - a[0] || 1);
        return "rgb(" + Math.round(a[1][0] + (b[1][0] - a[1][0]) * t) + "," +
          Math.round(a[1][1] + (b[1][1] - a[1][1]) * t) + "," +
          Math.round(a[1][2] + (b[1][2] - a[1][2]) * t) + ")";
      }
    }
    return rev ? "rgb(34,197,94)" : "rgb(239,68,68)";
  }
  function pageUrl() {
    var p = location.pathname.replace(/\/index\.html$/, "/");
    if (!/^\//.test(p)) p = "/" + p.replace(/^\.\//, "");
    return SITE_URL + p;
  }
  function finish(card, kind) {
    var K = TX.kinds[kind];
    card.kind = kind;
    card.at = card.at || new Date();
    card.stamp = stamp(card.at);
    card.url = pageUrl();
    card.site = TX.site;
    card.title = card.title || K.label;
    card.caveat = card.caveat || K.caveat;
    card.hash = K.hash;
    card.rowsTitle = card.rowsTitle || K.rowsTitle;
    card.tone = card.tone || "#f7931a";
    card.rows = (card.rows || []).filter(function (r) { return r && r.label; });
    card.head = fmt(K.head, card.map || {});
    card.detail = fmt(K.detail, card.map || {});
    return card;
  }

  /* ---------------------------------------------------------------- per-page data */
  function cardBottom() {
    var B = window.BTCBottom;
    if (!B || !B.state || !B.state.v) return null;
    var score = typeof B.total === "function" ? B.total() : null;
    if (!isNum(score)) return null;
    var v = B.state.v;
    var band = B.state.bandName || "";
    var mdd = isNum(v.mdd) ? v.mdd.toFixed(1) + "%" : "—";
    return finish({
      title: TX.kinds.bottom.label,
      main: String(Math.round(score)),
      unit: "/ 100",
      band: band,
      tone: toneOfScore(score, true),
      gauge: { pct: clamp(score, 0, 100), kind: "score", rev: true },
      rows: [
        { label: TX.lblPrice, value: usd(v.price) },
        { label: TX.lblMdd, value: mdd, tone: "neg" },
        { label: TX.lblAth, value: usd(v.ath) }
      ],
      map: { main: Math.round(score), band: band, price: usd(v.price), mdd: mdd, ath: usd(v.ath) },
      at: B.state.updatedAt || null
    }, "bottom");
  }

  function cardPeak() {
    var score = numOf(txt("pkScore"));
    var band = txt("pkVerdict");
    if (!isNum(score) || !band) return null;
    /* When the page hides the score (under four filled metrics), the image does not show it either. */
    var card = document.querySelector(".pk-score-card");
    var lowCov = !!(card && card.classList.contains("is-lowcov"));
    if (lowCov) {
      var maInp = $("ind-ma");
      var maNow = maInp && maInp.value !== "" ? (parseFloat(maInp.value) || 0).toFixed(2) + "×" : "—";
      var gapNow = txt("pkAthGap");
      return finish({
        title: TX.kinds.peak.label,
        main: TX.peakLowMain,
        unit: "",
        band: TX.peakLowCoverage,
        tone: "#eab308",
        gauge: null,
        rows: [
          { label: TX.lblMa, value: maNow },
          { label: TX.lblTarget, value: txt("multTargetUsd") },
          { label: TX.lblProgress, value: txt("pkProgress") },
          { label: TX.lblVsAth, value: gapNow, tone: gapNow.charAt(0) === "-" ? "neg" : "pos" }
        ],
        map: { main: TX.peakLowMain, band: TX.peakLowCoverage, ma: maNow,
               target: txt("multTargetUsd"), price: txt("pkPriceUsd") }
      }, "peak");
    }
    var maEl = $("ind-ma");
    var ma = maEl && maEl.value !== "" ? parseFloat(maEl.value) : null;
    if (!isNum(ma)) ma = null;
    var price = txt("pkPriceUsd");
    var target = txt("multTargetUsd");
    var progress = txt("pkProgress");
    var vsAth = txt("pkAthGap");
    return finish({
      title: TX.kinds.peak.label,
      main: String(Math.round(score)),
      unit: "/ 100",
      band: band,
      tone: toneOfScore(score),
      gauge: { pct: clamp(score, 0, 100), kind: "score" },
      rows: [
        { label: TX.lblMa, value: ma === null ? "—" : ma.toFixed(2) + "×" },
        { label: TX.lblTarget, value: target },
        { label: TX.lblProgress, value: progress },
        { label: TX.lblVsAth, value: vsAth, tone: vsAth.charAt(0) === "-" ? "neg" : "pos" }
      ],
      map: { main: Math.round(score), band: band, ma: ma === null ? "—" : ma.toFixed(2) + "×", target: target, price: price }
    }, "peak");
  }

  function cardHalving() {
    var days = txt("hvDaysNum");
    var progress = txt("hvProgress");
    if (!days || !progress || progress.indexOf("%") < 0) return null;
    var est = txt("hvEstDate");
    var since = txt("hvSinceDays");
    var months = txt("hvSinceMonths");
    var phase = txt("hvPhaseNow");
    var prog = numOf(progress);
    return finish({
      title: TX.kinds.halving.label,
      main: days,
      unit: "days",
      band: phase,
      tone: "#f7931a",
      gauge: { pct: isNum(prog) ? clamp(prog, 0, 100) : 0, kind: "bar" },
      rows: [
        { label: TX.lblDday, value: "D-" + days + " · " + est },
        { label: TX.lblProgress, value: progress },
        { label: TX.lblSince, value: since + (months ? " · " + months : "") },
        { label: TX.lblEst, value: est }
      ],
      map: { main: days, progress: progress, est: est, since: since + (months ? " (" + months + ")" : ""), phase: phase }
    }, "halving");
  }

  function cardStrategies() {
    var bt = window.BTCBacktest;
    if (!bt || !bt.ready || typeof bt.results !== "function") return null;
    var all = (bt.results() || []).filter(function (r) { return r && isNum(r.ret); });
    if (!all.length) return null;
    var sorted = all.slice().sort(function (a, b) { return b.ret - a.ret; });
    var best = sorted[0];
    var period = txt("btRangeSummary");
    var rows = sorted.slice(0, 3).map(function (r) {
      return {
        label: r.name,
        sub: "CAGR " + (isNum(r.cagr) ? pct(r.cagr) : "—") + " · MDD " + (isNum(r.mdd) ? r.mdd.toFixed(1) + "%" : "—"),
        value: pct(r.ret),
        tone: r.ret >= 0 ? "pos" : "neg"
      };
    });
    return finish({
      title: TX.kinds.strategies.label,
      main: (best.ret >= 0 ? "+" : "") + best.ret.toFixed(1),
      unit: "%",
      band: TX.bestPrefix + best.name + TX.bestSuffix,
      tone: best.ret >= 0 ? "#22c55e" : "#ef4444",
      rows: rows,
      map: { main: (best.ret >= 0 ? "+" : "") + best.ret.toFixed(1), band: TX.bestPrefix + best.name + TX.bestSuffix, period: period }
    }, "strategies");
  }

  function cardCashflow() {
    var principal = txt("needPrincipal");
    var asset = txt("endAsset");
    if (!principal || principal === "—" || !asset || asset === "—") return null;
    var goal = txt("goalMonthlyOut");
    var assetLabel = txt("endAssetLabel") || TX.lblAsset;
    var rowLabel = assetLabel.length > 20 ? TX.lblAsset : assetLabel;
    var monthly = txt("endMonthly");
    var goalTitle = txt("goalTitle");
    var loading = !goalTitle || goalTitle.indexOf("…") >= 0;
    return finish({
      title: TX.kinds.cashflow.label,
      main: principal,
      unit: "",
      band: loading ? "" : goalTitle,
      tone: "#f7931a",
      rows: [
        { label: TX.lblGoal, value: goal },
        { label: rowLabel, value: asset },
        { label: TX.lblMonthly, value: monthly }
      ],
      map: { main: principal, goal: goal, asset: asset, label: assetLabel, monthly: monthly }
    }, "cashflow");
  }

  function cardAltcoins() {
    var A = window.BTCAlts;
    if (!A || !A.state || !A.state.coins || !A.state.coins.length) return null;
    var coins = A.state.coins.slice(0, 30);
    var withRet = coins.filter(function (c) { return c && isNum(c.ch10); })
      .sort(function (a, b) { return b.ch10 - a.ch10; });
    var dom = A.state.dom;
    if (!isNum(dom) && !withRet.length) return null;
    var rows = withRet.slice(0, 3).map(function (c) {
      return {
        label: c.sym ? String(c.sym).toUpperCase() : "—",
        sub: c.name || "",
        value: pct(c.ch10),
        tone: c.ch10 >= 0 ? "pos" : "neg"
      };
    });
    var top3 = withRet.slice(0, 3).map(function (c) { return String(c.sym || "").toUpperCase(); }).join(" · ");
    var median = txt("altKpiMedian");
    var best = txt("altKpiBest");
    return finish({
      title: TX.kinds.altcoins.label,
      main: isNum(dom) ? dom.toFixed(1) : "—",
      unit: "%",
      band: txt("altKpiUp") ? fmt(TX.kinds.altcoins.band, { up: txt("altKpiUp") }) : "",
      tone: "#f7931a",
      rows: rows,
      map: { main: isNum(dom) ? dom.toFixed(1) + "%" : "—", top: top3 || "—", median: median, best: best },
      at: A.state.updatedAt || null
    }, "altcoins");
  }

  var GETTERS = {
    bottom: cardBottom,
    peak: cardPeak,
    halving: cardHalving,
    strategies: cardStrategies,
    cashflow: cardCashflow,
    altcoins: cardAltcoins
  };

  function cardFor(kind) {
    var g = GETTERS[kind];
    if (!g) return null;
    try { return g(); } catch (e) { return null; }
  }

  /* ---------------------------------------------------------------- caption */
  function captionOf(card) {
    return [
      card.head,
      card.detail,
      TX.asOf + " " + card.stamp + " " + TX.tz + " · " + card.caveat,
      card.url,
      card.hash
    ].filter(function (s) { return s && s !== "—"; }).join("\n");
  }

  /* ---------------------------------------------------------------- canvas drawing */
  function roundRect(ctx, x, y, w, h, r) {
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }
  function setFont(ctx, weight, size) {
    ctx.font = weight + " " + size + "px " + FONT_STACK;
  }
  function fitFont(ctx, text, maxW, weight, size, min) {
    var s = size;
    while (s > min) {
      setFont(ctx, weight, s);
      if (ctx.measureText(text).width <= maxW) break;
      s -= 2;
    }
    setFont(ctx, weight, s);
    return s;
  }
  function ellipsis(ctx, text, maxW, weight, size) {
    setFont(ctx, weight, size);
    if (ctx.measureText(text).width <= maxW) return text;
    var t = String(text);
    while (t.length > 1 && ctx.measureText(t + "…").width > maxW) t = t.slice(0, -1);
    return t + "…";
  }
  function wrapLines(ctx, text, maxW, weight, size, maxLines) {
    setFont(ctx, weight, size);
    var words = String(text).split(" ");
    var lines = [], cur = "";
    for (var i = 0; i < words.length; i++) {
      var next = cur ? cur + " " + words[i] : words[i];
      if (ctx.measureText(next).width <= maxW || !cur) cur = next;
      else { lines.push(cur); cur = words[i]; }
    }
    if (cur) lines.push(cur);
    if (lines.length > maxLines) {
      var kept = lines.slice(0, maxLines);
      kept[maxLines - 1] = ellipsis(ctx, kept[maxLines - 1] + " " + lines[maxLines], maxW, weight, size);
      return kept;
    }
    return lines;
  }
  function valueColor(card, row) {
    if (row.tone === "neg") return "#fca5a5";
    if (row.tone === "pos") return "#86efac";
    if (row.quiet) return "#c3cfdf";
    return "#e8eef7";
  }

  function paintBase(ctx, W, H, card) {
    var bg = ctx.createLinearGradient(0, 0, W, H);
    bg.addColorStop(0, "#080b12");
    bg.addColorStop(1, "#0f1726");
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, W, H);

    var glow = ctx.createRadialGradient(W * 0.12, H * 0.06, 10, W * 0.12, H * 0.06, W * 0.55);
    glow.addColorStop(0, "rgba(247,147,26,0.16)");
    glow.addColorStop(1, "rgba(247,147,26,0)");
    ctx.fillStyle = glow;
    ctx.fillRect(0, 0, W, H);

    var glow2 = ctx.createRadialGradient(W, H, 10, W, H, W * 0.6);
    glow2.addColorStop(0, "rgba(56,189,248,0.10)");
    glow2.addColorStop(1, "rgba(56,189,248,0)");
    ctx.fillStyle = glow2;
    ctx.fillRect(0, 0, W, H);

    ctx.textBaseline = "alphabetic";
    ctx.textAlign = "left";
    return card;
  }

  function paintBrand(ctx, W, pad, y, size) {
    ctx.textAlign = "left";
    ctx.fillStyle = "#f7931a";
    setFont(ctx, 800, size);
    ctx.fillText(TX.brand, pad, y);
    var bw = ctx.measureText(TX.brand).width;
    ctx.fillStyle = "#5f7288";
    setFont(ctx, 700, Math.round(size * 0.58));
    ctx.fillText(TX.brandSub, pad + bw + Math.round(size * 0.4), y - Math.round(size * 0.06));
    ctx.fillStyle = "#8fa3bb";
    setFont(ctx, 600, Math.round(size * 0.66));
    ctx.textAlign = "right";
    ctx.fillText(TX.site, W - pad, y - Math.round(size * 0.02));
    ctx.textAlign = "left";
  }

  function paintBand(ctx, card, x, y, size, maxW) {
    if (!card.band) return;
    var label = card.band;
    var s = size;
    setFont(ctx, 700, s);
    var tw = ctx.measureText(label).width;
    var padX = Math.round(s * 0.62);
    if (maxW && tw + padX * 2 > maxW) {
      while (s > 18) {
        s -= 2;
        padX = Math.round(s * 0.62);
        setFont(ctx, 700, s);
        tw = ctx.measureText(label).width;
        if (tw + padX * 2 <= maxW) break;
      }
    }
    var h = Math.round(s * 1.9);
    var w = tw + padX * 2;
    ctx.fillStyle = "rgba(255,255,255,0.05)";
    roundRect(ctx, x, y, w, h, h / 2);
    ctx.fill();
    ctx.strokeStyle = card.tone;
    ctx.globalAlpha = 0.45;
    ctx.lineWidth = 2;
    ctx.stroke();
    ctx.globalAlpha = 1;
    ctx.fillStyle = card.tone;
    setFont(ctx, 700, s);
    ctx.fillText(label, x + padX, y + h / 2 + s * 0.36);
    return { w: w, h: h };
  }

  function paintGauge(ctx, card, x, y, w, h, labelSize) {
    var g = card.gauge;
    if (!g) return y;
    var c = clamp(g.pct || 0, 0, 100);
    if (g.kind === "score") {
      var grad = ctx.createLinearGradient(x, 0, x + w, 0);
      /* g.rev: bottom similarity scoreboard — red at 0 through green at 100 */
      var keys = g.rev
        ? ["#ef4444", "#f97316", "#facc15", "#84cc16", "#22c55e"]
        : ["#22c55e", "#84cc16", "#facc15", "#f97316", "#ef4444"];
      grad.addColorStop(0, keys[0]);
      grad.addColorStop(0.25, keys[1]);
      grad.addColorStop(0.5, keys[2]);
      grad.addColorStop(0.75, keys[3]);
      grad.addColorStop(1, keys[4]);
      ctx.fillStyle = grad;
    } else {
      ctx.fillStyle = "rgba(255,255,255,0.10)";
    }
    roundRect(ctx, x, y, w, h, h / 2);
    ctx.fill();
    if (g.kind !== "score") {
      ctx.fillStyle = card.tone;
      roundRect(ctx, x, y, Math.max(h, w * c / 100), h, h / 2);
      ctx.fill();
    }
    var px = x + w * c / 100;
    ctx.fillStyle = "#ffffff";
    roundRect(ctx, px - Math.max(2, h * 0.22), y - h * 0.6, Math.max(4, h * 0.44), h * 2.2, h * 0.3);
    ctx.fill();
    if (labelSize) {
      ctx.fillStyle = "#6b7c93";
      setFont(ctx, 600, labelSize);
      ctx.textAlign = "left";
      ctx.fillText("0", x, y + h + labelSize * 1.5);
      ctx.textAlign = "center";
      ctx.fillText("50", x + w / 2, y + h + labelSize * 1.5);
      ctx.textAlign = "right";
      ctx.fillText("100", x + w, y + h + labelSize * 1.5);
      ctx.textAlign = "left";
    }
    return y + h + (labelSize ? labelSize * 2.2 : 0);
  }

  function paintRows(ctx, card, x, y, w, h, opt) {
    var rows = card.rows.slice(0, opt.maxRows || 4);
    if (!rows.length) return;
    var scale = rows.length >= 4 ? 0.88 : 1;
    var labelSize = Math.round(opt.labelSize * scale);
    var subSize = Math.round(opt.subSize * scale);
    var valueSize = Math.round(opt.valueSize * scale);
    ctx.fillStyle = "rgba(255,255,255,0.035)";
    roundRect(ctx, x, y, w, h, opt.radius || 24);
    ctx.fill();
    ctx.strokeStyle = "rgba(255,255,255,0.08)";
    ctx.lineWidth = 2;
    ctx.stroke();

    var padX = opt.padX;
    var top = y + opt.padY;
    if (card.rowsTitle) {
      ctx.fillStyle = "#6b7c93";
      setFont(ctx, 700, opt.titleSize);
      ctx.fillText(card.rowsTitle, x + padX, top + opt.titleSize);
      top += opt.titleSize + opt.titleGap;
    }
    var avail = (y + h - opt.padY) - top;
    var rh = avail / rows.length;
    for (var i = 0; i < rows.length; i++) {
      var r = rows[i];
      var cy = top + rh * i;
      var labelW = Math.round(w * (opt.labelRatio || 0.46));
      var label = ellipsis(ctx, r.label, labelW, 600, labelSize);
      var base = cy + rh * 0.44;
      ctx.fillStyle = "#93a3b8";
      setFont(ctx, 600, labelSize);
      ctx.fillText(label, x + padX, base);
      if (r.sub) {
        var sub = ellipsis(ctx, r.sub, labelW + Math.round(w * 0.1), 600, subSize);
        ctx.fillStyle = "#6b7c93";
        setFont(ctx, 600, subSize);
        ctx.fillText(sub, x + padX, base + subSize * 1.5);
      }
      var valMax = w - padX * 2 - labelW - 10;
      var raw = String(r.value);
      var vSize = fitFont(ctx, raw, valMax, 800, valueSize, Math.max(15, Math.round(valueSize * 0.68)));
      var v = ellipsis(ctx, raw, valMax, 800, vSize);
      ctx.fillStyle = valueColor(card, r);
      ctx.textAlign = "right";
      ctx.fillText(v, x + w - padX, base + vSize * 0.05);
      ctx.textAlign = "left";
      if (i < rows.length - 1) {
        ctx.fillStyle = "rgba(255,255,255,0.06)";
        ctx.fillRect(x + padX, cy + rh - 1, w - padX * 2, 2);
      }
    }
  }

  function paintFoot(ctx, card, W, H, pad, mainSize, noteSize) {
    ctx.textAlign = "left";
    ctx.fillStyle = "#f7931a";
    setFont(ctx, 800, mainSize);
    ctx.fillText(TX.site, pad, H - pad * 0.62);
    ctx.textAlign = "right";
    ctx.fillStyle = "#7f8fa6";
    setFont(ctx, 600, noteSize);
    ctx.fillText(TX.asOf + " " + card.stamp + " " + TX.tz, W - pad, H - pad * 0.62);
    ctx.textAlign = "left";
  }

  function mainCap(text, big, mid, small) {
    var n = String(text || "").length;
    return n <= 3 ? big : n <= 5 ? mid : small;
  }

  function drawSquare(card) {
    var W = SIZE.square[0], H = SIZE.square[1], pad = 72;
    var c = document.createElement("canvas");
    c.width = W;
    c.height = H;
    var ctx = c.getContext("2d");
    if (!ctx) return null;
    paintBase(ctx, W, H, card);

    /* header */
    paintBrand(ctx, W, pad, 104, 44);
    ctx.fillStyle = "rgba(255,255,255,0.07)";
    ctx.fillRect(pad, 138, W - pad * 2, 2);

    /* title */
    var titleSize = 46;
    var lines = wrapLines(ctx, card.title, W - pad * 2, 700, titleSize, 2);
    ctx.fillStyle = "#e8eef7";
    setFont(ctx, 700, titleSize);
    var ty = 198 + titleSize * 0.78;
    for (var i = 0; i < lines.length; i++) {
      ctx.fillText(lines[i], pad, ty + i * titleSize * 1.24);
    }
    var titleBottom = ty + (lines.length - 1) * titleSize * 1.24;

    /* the big figure */
    var unitSize = 46;
    setFont(ctx, 800, 120);
    var unitW = card.unit ? (setFont(ctx, 700, unitSize), ctx.measureText(card.unit).width) : 0;
    var mainMax = W - pad * 2 - unitW - 24;
    var cap = mainCap(card.main, 190, 166, 146);
    setFont(ctx, 800, cap);
    var mainSize = fitFont(ctx, card.main, mainMax, 800, cap, 84);
    var heroTop = titleBottom + 34;
    var baseline = heroTop + mainSize * 0.8;
    /* nudge up so the figure stays on one line */
    ctx.fillStyle = card.tone;
    ctx.fillText(card.main, pad, baseline);
    var mainW = ctx.measureText(card.main).width;
    if (card.unit) {
      ctx.fillStyle = "#7f93aa";
      setFont(ctx, 700, unitSize);
      ctx.fillText(card.unit, pad + mainW + 20, baseline - 8);
    }

    /* zone badge */
    var pillY = baseline + Math.max(36, mainSize * 0.34);
    var pill = paintBand(ctx, card, pad, pillY, 34, W - pad * 2);
    var bandBottom = pill ? pillY + pill.h : baseline + 10;

    /* gauge — with four rows, draw it thin and without ticks to leave room for the table */
    var many = card.rows.length >= 4;
    var gaugeBottom = bandBottom;
    if (card.gauge) {
      var ticks = card.gauge.kind === "score" && !many ? 22 : 0;
      gaugeBottom = paintGauge(ctx, card, pad, bandBottom + (many ? 26 : ticks ? 44 : 34), W - pad * 2, 16, ticks);
    }

    /* figures panel */
    var panelTop = gaugeBottom + (many ? 26 : 38);
    var panelBottom = H - 150;
    if (panelBottom - panelTop < 150) panelTop = panelBottom - 150;
    paintRows(ctx, card, pad, panelTop, W - pad * 2, panelBottom - panelTop, {
      padX: 34, padY: 22, radius: 26,
      titleSize: 22, titleGap: 26,
      labelSize: 30, subSize: 20, valueSize: 40, labelRatio: 0.44
    });

    /* caveat */
    ctx.fillStyle = "#8fa3bb";
    fitFont(ctx, "※ " + card.caveat, W - pad * 2, 600, 25, 19);
    ctx.fillText("※ " + card.caveat, pad, H - 112);

    paintFoot(ctx, card, W, H, pad, 34, 22);
    return c;
  }

  function drawWide(card) {
    var W = SIZE.wide[0], H = SIZE.wide[1], pad = 64;
    var c = document.createElement("canvas");
    c.width = W;
    c.height = H;
    var ctx = c.getContext("2d");
    if (!ctx) return null;
    paintBase(ctx, W, H, card);

    paintBrand(ctx, W, pad, 82, 34);

    /* title */
    var titleSize = 40;
    var lines = wrapLines(ctx, card.title, 560, 700, titleSize, 2);
    ctx.fillStyle = "#e8eef7";
    setFont(ctx, 700, titleSize);
    ctx.fillText(lines[0] || "", pad, 168);
    if (lines[1]) ctx.fillText(lines[1], pad, 168 + titleSize * 1.2);
    ctx.fillStyle = "#8fa3bb";
    ctx.fillRect(pad, 168 + (lines.length > 1 ? titleSize * 1.2 : 0) + 20, 96, 4);

    /* the big figure */
    var panelX = 690, panelW = W - pad - panelX;
    var unitSize = 38;
    var unitW = 0;
    if (card.unit) { setFont(ctx, 700, unitSize); unitW = ctx.measureText(card.unit).width; }
    var mainMax = panelX - pad - unitW - 30;
    var cap = mainCap(card.main, 176, 150, 130);
    setFont(ctx, 800, cap);
    var mainSize = fitFont(ctx, card.main, mainMax, 800, cap, 60);
    var baseline = 400;
    ctx.fillStyle = card.tone;
    setFont(ctx, 800, mainSize);
    ctx.fillText(card.main, pad, baseline);
    var mainW = ctx.measureText(card.main).width;
    if (card.unit) {
      ctx.fillStyle = "#7f93aa";
      setFont(ctx, 700, unitSize);
      ctx.fillText(card.unit, pad + mainW + 16, baseline - 6);
    }

    /* zone badge */
    var pillY = baseline + Math.max(28, mainSize * 0.22);
    var pill = paintBand(ctx, card, pad, pillY, 30, panelX - pad - 24);
    var bandBottom = pill ? pillY + pill.h : baseline;

    /* caveat */
    ctx.fillStyle = "#8fa3bb";
    fitFont(ctx, "※ " + card.caveat, panelX - pad - 20, 600, 22, 17);
    ctx.fillText("※ " + card.caveat, pad, bandBottom + 40);

    /* gauge */
    if (card.gauge && bandBottom + 40 < 512) {
      paintGauge(ctx, card, pad, H - 82, W - pad * 2, 12, 0);
    }

    /* figures panel */
    var rowsH = card.rows.length >= 3 ? 340 : 260;
    paintRows(ctx, card, panelX, 196, panelW, rowsH, {
      padX: 28, padY: 22, radius: 22,
      titleSize: 20, titleGap: 14,
      labelSize: 21, subSize: 16, valueSize: 32, labelRatio: 0.58, maxRows: 3
    });

    paintFoot(ctx, card, W, H, pad, 24, 19);
    return c;
  }

  function draw(card, mode) {
    if (!card) return null;
    return mode === "wide" ? drawWide(card) : drawSquare(card);
  }

  /* ---------------------------------------------------------------- saving and sharing */
  function fileName(card, mode) {
    var d = card.at || new Date();
    return "bitcyclelab-" + card.kind + "-" + (mode === "wide" ? "1200x630" : "1080x1080") + "-" +
      d.getFullYear() + pad2(d.getMonth() + 1) + pad2(d.getDate()) + "-" + pad2(d.getHours()) + pad2(d.getMinutes()) + ".png";
  }
  function download(canvas, name) {
    var a = document.createElement("a");
    a.href = canvas.toDataURL("image/png");
    a.download = name;
    a.rel = "noopener";
    document.body.appendChild(a);
    a.click();
    setTimeout(function () {
      if (a.parentNode) a.parentNode.removeChild(a);
    }, 1000);
  }
  /* build the File synchronously so navigator.share can run inside the user gesture. */
  function fileOf(canvas, name) {
    try {
      var url = canvas.toDataURL("image/png");
      var b64 = url.split(",")[1];
      var bin = atob(b64);
      var u8 = new Uint8Array(bin.length);
      for (var i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);
      return new File([u8], name, { type: "image/png" });
    } catch (e) { return null; }
  }
  /* copy: try the modern async API first, then fall back to a hidden textarea + execCommand. */
  function copyText(text, done, fail) {
    done = done || function () {};
    fail = fail || function () {};
    var legacy = function () {
      try {
        var ta = document.createElement("textarea");
        ta.value = text;
        ta.setAttribute("readonly", "");
        ta.style.position = "fixed";
        ta.style.top = "-1000px";
        ta.style.opacity = "0";
        document.body.appendChild(ta);
        ta.select();
        var ok = document.execCommand("copy");
        document.body.removeChild(ta);
        ok ? done() : fail();
      } catch (e) { fail(); }
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      try {
        navigator.clipboard.writeText(text).then(done).catch(legacy);
        return;
      } catch (e) { /* fall through to the fallback below */ }
    }
    legacy();
  }

  /* Open a new tab. Passing noopener to window.open returns a null handle, which cannot be
     told apart from a blocked popup, so the opener is cut after opening instead. */
  function openExternal(url) {
    var w = window.open(url, "_blank");
    if (w) {
      try { w.opener = null; } catch (e) { /* cross-origin: ignore */ }
    }
    return w;
  }

  /* ---------------------------------------------------------------- the share bar */
  function mount(box, kind) {
    if (box.getAttribute("data-sns-ready") === "1") return;
    box.setAttribute("data-sns-ready", "1");
    box.className = box.className || "sns-share";
    if (box.className.indexOf("sns-share") < 0) box.className += " sns-share";
    box.innerHTML = "";

    var head = document.createElement("div");
    head.className = "sns-share-head";
    var tt = document.createElement("div");
    tt.className = "sns-share-title";
    var strong = document.createElement("strong");
    strong.textContent = TX.barTitle;
    var hint = document.createElement("span");
    hint.textContent = TX.barHint;
    tt.appendChild(strong);
    tt.appendChild(hint);
    var badge = document.createElement("span");
    badge.className = "sns-share-badge";
    badge.textContent = TX.sizeBadge;
    head.appendChild(tt);
    head.appendChild(badge);

    var btns = document.createElement("div");
    btns.className = "sns-share-btns";
    var acts = [
      ["share", TX.actShare, "btn-primary"],
      ["square", TX.actSquare, ""],
      ["wide", TX.actWide, ""],
      ["threads", TX.actThreads, ""],
      ["facebook", TX.actFacebook, ""],
      ["caption", TX.actCaption, ""]
    ];
    for (var i = 0; i < acts.length; i++) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "btn btn-sm sns-btn" + (acts[i][2] ? " " + acts[i][2] : "");
      b.setAttribute("data-act", acts[i][0]);
      b.textContent = acts[i][1];
      btns.appendChild(b);
    }

    var note = document.createElement("div");
    note.className = "sns-share-note";
    note.setAttribute("role", "status");
    note.setAttribute("aria-live", "polite");

    box.appendChild(head);
    box.appendChild(btns);
    box.appendChild(note);

    function say(msg, ok) {
      note.textContent = msg;
      note.className = "sns-share-note" + (ok === true ? " is-ok" : ok === false ? " is-err" : "");
    }
    function ready() {
      var card = cardFor(kind);
      if (!card) { say(TX.noteReady, false); return null; }
      return card;
    }
    function save(mode) {
      var card = ready();
      if (!card) return;
      var canvas = draw(card, mode);
      if (!canvas) { say(TX.noteFail, false); return; }
      download(canvas, fileName(card, mode));
      say(mode === "wide" ? TX.noteWide : TX.noteSquare, true);
    }
    function share() {
      var card = ready();
      if (!card) return;
      var canvas = draw(card, "square");
      if (!canvas) { say(TX.noteFail, false); return; }
      var file = fileOf(canvas, fileName(card, "square"));
      var canFiles = false;
      try {
        canFiles = !!(file && navigator.share && navigator.canShare && navigator.canShare({ files: [file] }));
      } catch (e) { canFiles = false; }
      if (!canFiles) { fallback(card, canvas); return; }
      var payload = { files: [file], text: captionOf(card) };
      try {
        navigator.share(payload).then(function () {
          say(TX.noteShareOk, true);
        }).catch(function (err) {
          if (err && (err.name === "AbortError" || err.name === "NotAllowedError")) return;
          fallback(card, canvas);
        });
      } catch (e) {
        fallback(card, canvas);
      }
    }
    function fallback(card, canvas) {
      download(canvas, fileName(card, "square"));
      copyText(captionOf(card));
      say(TX.noteShareFallback, true);
    }
    function threads() {
      var card = ready();
      if (!card) return;
      var canvas = draw(card, "square");
      if (!canvas) { say(TX.noteFail, false); return; }
      download(canvas, fileName(card, "square"));
      var url = "https://www.threads.net/intent/post?text=" + encodeURIComponent(captionOf(card));
      var w = openExternal(url);
      if (!w) {
        copyText(captionOf(card));
        say(TX.noteThreadsBlocked, false);
        return;
      }
      say(TX.noteThreads, true);
    }
    function facebook() {
      var card = ready();
      if (!card) return;
      var url = "https://www.facebook.com/sharer/sharer.php?u=" + encodeURIComponent(card.url);
      var w = openExternal(url);
      if (!w) {
        copyText(card.url);
        say(TX.noteFbBlocked, false);
        return;
      }
      say(TX.noteFacebook, true);
    }
    function caption() {
      var card = ready();
      if (!card) return;
      copyText(captionOf(card),
        function () { say(TX.noteCopy, true); },
        function () { say(TX.noteCopyFail, false); });
    }

    btns.addEventListener("click", function (e) {
      var btn = e.target && e.target.closest ? e.target.closest("button[data-act]") : null;
      if (!btn) return;
      var act = btn.getAttribute("data-act");
      if (act === "share") share();
      else if (act === "square") save("square");
      else if (act === "wide") save("wide");
      else if (act === "threads") threads();
      else if (act === "facebook") facebook();
      else if (act === "caption") caption();
    });
  }

  function init() {
    var boxes = document.querySelectorAll("[data-sns]");
    for (var i = 0; i < boxes.length; i++) {
      var kind = boxes[i].getAttribute("data-sns");
      if (GETTERS[kind]) mount(boxes[i], kind);
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }

  /* for QA and debugging (checking the canvas from a headless browser) */
  window.BTCSns = {
    kinds: Object.keys(GETTERS),
    card: cardFor,
    caption: function (kind) { var c = cardFor(kind); return c ? captionOf(c) : ""; },
    png: function (kind, mode) {
      var c = cardFor(kind);
      var canvas = c ? draw(c, mode === "wide" ? "wide" : "square") : null;
      return canvas ? canvas.toDataURL("image/png") : null;
    },
    size: function (kind, mode) {
      var c = cardFor(kind);
      var canvas = c ? draw(c, mode === "wide" ? "wide" : "square") : null;
      return canvas ? [canvas.width, canvas.height] : null;
    }
  };
})();
