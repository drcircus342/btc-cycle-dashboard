/* ==========================================================================
   cashflow.js (EN) — Monthly dividend & cashflow goal calculator
   1) Reverse-engineer the principal needed for a target monthly cashflow
      (tax rate is configurable, default 15%)
   2) Year-by-year projection with SVG chart and table
   3) Inputs saved in localStorage (this browser only)
   No external libraries. USD only.
   ========================================================================== */
(function () {
  "use strict";

  var STORE_KEY = "btcycle.cashflow.v1.en";
  var SVG_NS = "http://www.w3.org/2000/svg";

  /* ---------- helpers ---------- */
  function $(id) { return document.getElementById(id); }
  function setText(id, text) { var el = $(id); if (el) el.textContent = text; }
  function clampNum(raw, min, max, fallback) {
    var n = parseFloat(String(raw).replace(/[,\s$]/g, ""));
    if (!isFinite(n)) return fallback;
    if (n < min) return min;
    if (n > max) return max;
    return n;
  }
  function money(n) {
    if (!isFinite(n)) return "—";
    var neg = n < 0;
    return (neg ? "−" : "") + "$" + Math.round(Math.abs(n)).toLocaleString("en-US");
  }
  function shortMoney(n) {
    if (!isFinite(n)) return "—";
    var neg = n < 0;
    var a = Math.abs(n);
    var s;
    if (a >= 1e9) s = "$" + (a / 1e9).toFixed(a >= 1e10 ? 0 : 2) + "B";
    else if (a >= 1e6) s = "$" + (a / 1e6).toFixed(a >= 1e7 ? 0 : 2) + "M";
    else if (a >= 1e3) s = "$" + Math.round(a / 1e3) + "K";
    else s = "$" + Math.round(a);
    return (neg ? "−" : "") + s;
  }
  function pctText(n, d) {
    if (!isFinite(n)) return "—";
    return (n > 0 ? "+" : "") + n.toFixed(d === undefined ? 1 : d) + "%";
  }
  function niceMax(v) {
    if (!isFinite(v) || v <= 0) return 1;
    var exp = Math.floor(Math.log(v) / Math.LN10);
    var base = Math.pow(10, exp);
    var f = v / base;
    var step = f <= 1 ? 1 : f <= 2 ? 2 : f <= 2.5 ? 2.5 : f <= 5 ? 5 : 10;
    return step * base;
  }
  function svgEl(name, attrs) {
    var el = document.createElementNS(SVG_NS, name);
    if (attrs) {
      for (var k in attrs) {
        if (Object.prototype.hasOwnProperty.call(attrs, k)) el.setAttribute(k, attrs[k]);
      }
    }
    return el;
  }

  /* ---------- tax ---------- */
  function taxRate() {
    var el = $("taxRate");
    var v = el ? parseFloat(el.value) : 15;
    if (!isFinite(v) || v < 0) v = 0;
    if (v > 60) v = 60;
    return v / 100;
  }

  function readTaxMode() {
    var net = $("taxNet");
    return net && net.checked ? "net" : "gross";
  }

  /* ---------- account / tax presets (US investors) ---------- */
  var PRESETS = {
    ltcg: {
      rate: "15",
      note: "Langfristige Kapitalgewinne: 15% Bundessteuer, die Mitte der Spanne 0/15/20% für Assets, die länger als ein Jahr gehalten werden."
    },
    stcg: {
      rate: "24",
      note: "Kurzfristige Kapitalgewinne: Gewinne sind ordentliches Einkommen. 24% ist ein Beispiel für eine mittlere Stufe; Ihr eigener Grenzsteuersatz entscheidet."
    },
    k401: {
      rate: "22",
      note: "401(k): Im Konto wird nichts besteuert. Auszahlungen sind ordentliches Einkommen, daher stehen 22% als Platzhalter für die später fällige Steuer."
    },
    roth: {
      rate: "0",
      note: "Roth IRA: Qualifizierte Auszahlungen sind steuerfrei, der Cashflow wird also nicht erneut besteuert."
    },
    dividend: {
      rate: "15",
      target: "3000",
      yield: "4",
      note: "US-Dividenden-ETF: 3.000 $ pro Monat nach Steuern, 4% Rendite, steuerpflichtiges Konto mit 15%."
    }
  };

  function checkedPreset() {
    var nodes = document.querySelectorAll('input[name="taxPreset"]');
    for (var i = 0; i < nodes.length; i++) {
      if (nodes[i].checked) return nodes[i].value;
    }
    return "";
  }

  function setPreset(key, silent) {
    var p = PRESETS[key];
    if (!p) return;
    if ($("taxRate")) $("taxRate").value = p.rate;
    if (p.target && $("targetUsd")) $("targetUsd").value = p.target;
    if (p.yield && $("yieldNum")) {
      $("yieldNum").value = p.yield;
      if ($("yieldRange")) $("yieldRange").value = p.yield;
    }
    var note = $("presetNote");
    if (note) note.textContent = p.note;
    markPresetButtons(key);
    if (!silent) update();
  }

  function markPresetButtons(key) {
    var nodes = document.querySelectorAll('input[name="taxPreset"]');
    for (var i = 0; i < nodes.length; i++) {
      nodes[i].checked = (nodes[i].value === key);
    }
  }

  /* A hand-edited rate no longer belongs to any preset. */
  function clearPresetSelection() {
    var nodes = document.querySelectorAll('input[name="taxPreset"]');
    for (var i = 0; i < nodes.length; i++) nodes[i].checked = false;
    var note = $("presetNote");
    if (note) note.textContent = "Eigener Satz: Das Steuerfeld unten setzen Sie selbst.";
  }

  /* ---------- model ---------- */
  /**
   * Monthly contributions, asset compounds monthly.
   * Annual dividend = average monthly asset x yield, summed; tax applied; optional DRIP.
   */
  function simulate(startUsd, monthlyUsd, yieldPct, growthPct, years, drip) {
    var asset = startUsd;
    var y = yieldPct / 100;
    var g = Math.pow(1 + growthPct / 100, 1 / 12) - 1;
    var rate = taxRate();
    var rows = [];
    for (var i = 1; i <= years; i++) {
      var divGross = 0;
      for (var m = 0; m < 12; m++) {
        asset += monthlyUsd;
        var before = asset;
        asset = asset * (1 + g);
        divGross += ((before + asset) / 2) * y / 12;
      }
      var divNet = divGross * (1 - rate);
      if (drip) asset += divNet;
      rows.push({ year: i, asset: asset, divGross: divGross, divNet: divNet, monthly: divNet / 12 });
    }
    return rows;
  }

  var state = { chartRows: null, chartGoal: 0 };

  /* ---------- 1. reverse calculator ---------- */
  function calcReverse() {
    var targetMonthly = clampNum($("targetUsd").value, 100, 10000000, 5000);
    var yieldPct = clampNum($("yieldNum").value, 1, 15, 4);
    var isNet = readTaxMode() === "net";
    var rate = taxRate();

    var annualTarget = targetMonthly * 12;
    var annualGross, annualNet;

    if (isNet) {
      annualNet = annualTarget;
      annualGross = rate < 1 ? annualNet / (1 - rate) : annualNet;
    } else {
      annualGross = annualTarget;
      annualNet = annualGross * (1 - rate);
    }
    var tax = annualGross - annualNet;
    var principal = annualGross / (yieldPct / 100);

    setText("needPrincipal", shortMoney(principal));
    setText("needPrincipalSub", money(principal));
    setText("annualGross", money(annualGross));
    setText("taxAmount", money(tax));
    setText("annualNet", money(annualNet));
    setText("monthlyNet", money(annualNet / 12));

    var multiple = annualTarget > 0 ? principal / annualTarget : 0;
    setText("multipleOut", multiple.toFixed(1) + "×");
    setText("dailyOut", money(annualNet / 365));

    renderCompare(yieldPct, isNet, targetMonthly);

    return {
      targetMonthly: targetMonthly,
      yieldPct: yieldPct,
      isNet: isNet,
      goalMonthlyNet: annualNet / 12,
      principal: principal
    };
  }

  function renderCompare(currentYield, isNet, targetMonthly) {
    var body = $("compareBody");
    if (!body) return;
    var rate = taxRate();
    var rows = [
      { y: 3, tag: "Konservativ" },
      { y: 4, tag: "Basisszenario" },
      { y: 5, tag: "Ausgewogen" },
      { y: 6, tag: "Hohe Rendite" }
    ];
    var base = null;
    var frag = document.createDocumentFragment();

    rows.forEach(function (r) {
      var monthlyNet = isNet ? targetMonthly : targetMonthly * (1 - rate);
      var annualNet = monthlyNet * 12;
      var annualGross = isNet ? (rate < 1 ? annualNet / (1 - rate) : annualNet) : targetMonthly * 12;
      var principal = annualGross / (r.y / 100);
      if (r.y === 4) base = principal;

      var tr = document.createElement("tr");
      if (Math.abs(r.y - currentYield) < 0.05) tr.className = "is-current";

      var th = document.createElement("td");
      th.innerHTML = "<strong>" + r.y + ".0%</strong> <span class=\"tiny muted\">" + r.tag + "</span>";

      var p = document.createElement("td");
      p.innerHTML = "<strong>" + shortMoney(principal) + "</strong>";

      var g = document.createElement("td");
      g.textContent = money(annualGross);

      var n = document.createElement("td");
      n.textContent = money(annualNet);

      var d = document.createElement("td");
      d.className = "diff-cell";
      d.setAttribute("data-base", String(principal));

      tr.appendChild(th);
      tr.appendChild(p);
      tr.appendChild(g);
      tr.appendChild(n);
      tr.appendChild(d);
      frag.appendChild(tr);
    });

    body.innerHTML = "";
    body.appendChild(frag);

    var cells = body.querySelectorAll(".diff-cell");
    for (var i = 0; i < cells.length; i++) {
      var val = parseFloat(cells[i].getAttribute("data-base"));
      var delta = val - base;
      if (Math.abs(delta) < 1) {
        cells[i].innerHTML = "<span class=\"badge badge-btc\">base</span>";
      } else {
        cells[i].textContent = (delta > 0 ? "+" : "−") + shortMoney(Math.abs(delta));
        cells[i].className = "diff-cell " + (delta > 0 ? "down" : "up");
      }
    }
  }

  /* ---------- 2. projection ---------- */
  function calcSim(reverse) {
    var startUsd = clampNum($("startUsd").value, 0, 1000000000, 50000);
    var monthlyUsd = clampNum($("monthlyUsd").value, 0, 10000000, 2000);
    var simYield = clampNum($("simYieldNum").value, 1, 15, 4);
    var growth = clampNum($("growthRate").value, 0, 15, 5);
    var years = Math.round(clampNum($("yearsNum").value, 1, 30, 10));
    var drip = !($("dripOff") && $("dripOff").checked);

    var goalMonthly = reverse.goalMonthlyNet;

    var rows = simulate(startUsd, monthlyUsd, simYield, growth, years, drip);
    var rowsOff = simulate(startUsd, monthlyUsd, simYield, growth, years, false);

    var last = rows[rows.length - 1];
    var lastOff = rowsOff[rowsOff.length - 1];

    setText("endAssetLabel", "Prognostiziertes Portfolio nach " + years + " Jahre");
    setText("endAsset", shortMoney(last.asset));
    setText("endAssetSub", money(last.asset));
    setText("endDivGross", money(last.divGross));
    setText("endMonthly", money(last.monthly));
    setText("goalMonthlyOut", money(goalMonthly));

    var onEnd = simulate(startUsd, monthlyUsd, simYield, growth, years, true)[years - 1].asset;
    var offEnd = lastOff.asset;
    var diff = onEnd - offEnd;
    var pct = offEnd > 0 ? (diff / offEnd) * 100 : 0;
    setText("dripEffect", (drip ? "" : "mit DRIP ") +
      (diff >= 0 ? "+" : "−") + shortMoney(Math.abs(diff)) +
      " (" + (diff >= 0 ? "+" : "−") + Math.abs(pct).toFixed(0) + "%)");
    setText("dripOnOut", shortMoney(onEnd));
    setText("dripOffOut", shortMoney(offEnd));
    setText("dripGapOut", (diff >= 0 ? "+" : "−") + shortMoney(Math.abs(diff)));

    var horizon = Math.max(years, 40);
    var extended = horizon > years
      ? simulate(startUsd, monthlyUsd, simYield, growth, horizon, drip)
      : rows;
    var reachYear = 0;
    for (var i = 0; i < extended.length; i++) {
      if (extended[i].monthly >= goalMonthly) { reachYear = extended[i].year; break; }
    }
    renderGoal(reachYear, years, goalMonthly);

    state.chartRows = rows;
    state.chartGoal = goalMonthly;
    drawChart(rows, goalMonthly);
    renderTable(rows, goalMonthly);
  }

  function renderGoal(reachYear, years, goalMonthly) {
    var banner = $("goalBanner");
    var title = $("goalTitle");
    var desc = $("goalDesc");
    if (!banner || !title || !desc) return;

    banner.className = "goal-banner";
    if (reachYear === 0) {
      banner.className = "goal-banner is-no";
      title.textContent = "Das Ziel wird nicht erreicht";
      desc.textContent = "Unter diesen Annahmen erreicht der monatliche Cashflow nicht " + money(goalMonthly) +
        " sogar nach 40 Jahren. Erhöhen Sie die Einzahlung, verlängern Sie den Zeitraum oder passen Sie die Rendite an.";
    } else if (reachYear <= years) {
      banner.className = "goal-banner is-ok";
      title.textContent = "Ziel erreicht im Jahr " + reachYear;
      desc.textContent = "Der monatliche Cashflow nach Steuern übersteigt " + money(goalMonthly) +
        " im Jahr " + reachYear + ", inside your " + years + "-year window.";
    } else {
      banner.className = "goal-banner is-no";
      title.textContent = "Erreicht etwa im Jahr " + reachYear + " (außerhalb des Zeitraums)";
      desc.textContent = "Nicht innerhalb von " + years + " Jahren. Unter denselben Annahmen erreicht er " +
        money(goalMonthly) + " im Jahr " + reachYear + ". Verlängern Sie den Zeitraum, um es in der Tabelle zu sehen.";
    }
  }

  function renderTable(rows, goalMonthly) {
    var body = $("simTableBody");
    if (!body) return;
    var frag = document.createDocumentFragment();
    var reached = false;

    rows.forEach(function (r) {
      var tr = document.createElement("tr");
      var hit = !reached && r.monthly >= goalMonthly;
      if (hit) { reached = true; tr.className = "is-current"; }

      var c1 = document.createElement("td");
      c1.textContent = "Jahr " + r.year;
      var c2 = document.createElement("td");
      c2.textContent = shortMoney(r.asset);
      var c3 = document.createElement("td");
      c3.textContent = money(r.divGross);
      var c4 = document.createElement("td");
      c4.textContent = money(r.monthly);
      var c5 = document.createElement("td");
      if (hit) c5.innerHTML = "<span class=\"badge badge-up\">reached</span>";
      else c5.innerHTML = "<span class=\"tiny muted\">" + Math.round((r.monthly / goalMonthly) * 100) + "%</span>";

      tr.appendChild(c1);
      tr.appendChild(c2);
      tr.appendChild(c3);
      tr.appendChild(c4);
      tr.appendChild(c5);
      frag.appendChild(tr);
    });

    body.innerHTML = "";
    body.appendChild(frag);
  }

  /* ---------- 3. SVG chart ---------- */
  function drawChart(rows, goalMonthly) {
    var box = $("cfChartBox");
    if (!box || !rows || !rows.length) return;

    box.innerHTML = "";
    var W = Math.max(280, Math.round(box.clientWidth || 640));
    var narrow = W < 470;
    var n = rows.length;
    var H = narrow ? 250 : 310;
    var pad = { l: narrow ? 46 : 62, r: narrow ? 46 : 62, t: 16, b: narrow ? 30 : 34 };
    var pw = W - pad.l - pad.r;
    var ph = H - pad.t - pad.b;
    if (pw < 60 || ph < 60) return;

    var maxAsset = 0, maxMonthly = 0;
    rows.forEach(function (r) {
      if (r.asset > maxAsset) maxAsset = r.asset;
      if (r.monthly > maxMonthly) maxMonthly = r.monthly;
    });
    var aMax = niceMax(maxAsset || 1);
    var mMax = niceMax(Math.max(maxMonthly, goalMonthly * 1.1, 1));

    var svg = svgEl("svg", {
      viewBox: "0 0 " + W + " " + H,
      width: "100%",
      height: String(H),
      role: "img",
      "aria-label": "Balken zeigen den Portfoliowert am Jahresende, die Linie den monatlichen Cashflow nach Steuern"
    });

    var defs = svgEl("defs", null);
    var grad = svgEl("linearGradient", { id: "cfBarGrad", x1: "0", y1: "0", x2: "0", y2: "1" });
    grad.appendChild(svgEl("stop", { offset: "0%", "stop-color": "#f7931a" }));
    grad.appendChild(svgEl("stop", { offset: "100%", "stop-color": "#a85805" }));
    defs.appendChild(grad);
    svg.appendChild(defs);

    var ticks = 4;
    for (var i = 0; i <= ticks; i++) {
      var ratio = i / ticks;
      var yPix = pad.t + ph - ph * ratio;
      svg.appendChild(svgEl("line", {
        x1: pad.l, y1: yPix, x2: pad.l + pw, y2: yPix,
        stroke: i === 0 ? "#2a3850" : "#1a2436", "stroke-width": 1
      }));

      var tL = svgEl("text", { x: pad.l - 6, y: yPix + 4, "text-anchor": "end", "font-size": narrow ? 9 : 11 });
      tL.textContent = i === 0 ? "0" : shortMoney(aMax * ratio);
      svg.appendChild(tL);

      var tR = svgEl("text", { x: pad.l + pw + 6, y: yPix + 4, "text-anchor": "start", "font-size": narrow ? 9 : 11, fill: "#38bdf8" });
      tR.textContent = i === 0 ? "0" : shortMoney(mMax * ratio);
      svg.appendChild(tR);
    }

    var bw = pw / n;
    var barW = Math.max(2, Math.min(narrow ? 13 : 26, bw * 0.6));
    var cxList = [];

    rows.forEach(function (r, idx) {
      var cx = pad.l + bw * (idx + 0.5);
      cxList.push(cx);
      var h = ph * (r.asset / aMax);
      var rect = svgEl("rect", {
        x: cx - barW / 2,
        y: pad.t + ph - h,
        width: barW,
        height: Math.max(0.5, h),
        rx: Math.min(3, barW / 3),
        fill: "url(#cfBarGrad)"
      });
      var tt = svgEl("title", null);
      tt.textContent = "Jahr " + r.year + " portfolio " + shortMoney(r.asset);
      rect.appendChild(tt);
      svg.appendChild(rect);
    });

    var pts = rows.map(function (r, idx) {
      var x = cxList[idx];
      var y = pad.t + ph - ph * (r.monthly / mMax);
      return x.toFixed(1) + "," + y.toFixed(1);
    }).join(" ");
    svg.appendChild(svgEl("polyline", {
      points: pts, fill: "none", stroke: "#38bdf8", "stroke-width": 2,
      "stroke-linejoin": "round", "stroke-linecap": "round"
    }));
    rows.forEach(function (r, idx) {
      var cy = pad.t + ph - ph * (r.monthly / mMax);
      var c = svgEl("circle", { cx: cxList[idx], cy: cy, r: n > 20 ? 1.8 : 2.6, fill: "#0b1220", stroke: "#38bdf8", "stroke-width": 1.6 });
      var tt = svgEl("title", null);
      tt.textContent = "Jahr " + r.year + " after-tax monthly " + money(r.monthly);
      c.appendChild(tt);
      svg.appendChild(c);
    });

    if (goalMonthly > 0 && goalMonthly <= mMax) {
      var gy = pad.t + ph - ph * (goalMonthly / mMax);
      svg.appendChild(svgEl("line", {
        x1: pad.l, y1: gy, x2: pad.l + pw, y2: gy,
        stroke: "#93a3b8", "stroke-width": 1.2, "stroke-dasharray": "5 4"
      }));
      var gt = svgEl("text", { x: pad.l + 6, y: gy - 6, "text-anchor": "start", "font-size": narrow ? 9 : 10, fill: "#93a3b8" });
      gt.textContent = "target " + shortMoney(goalMonthly) + "/mo";
      svg.appendChild(gt);
    }

    var step = Math.max(1, Math.ceil(n / (narrow ? 6 : 12)));
    rows.forEach(function (r, idx) {
      if (r.year !== 1 && r.year !== n && r.year % step !== 0) return;
      var t = svgEl("text", {
        x: cxList[idx], y: pad.t + ph + (narrow ? 14 : 18),
        "text-anchor": "middle", "font-size": narrow ? 9 : 11
      });
      t.textContent = r.year;
      svg.appendChild(t);
    });

    var unit = svgEl("text", {
      x: pad.l + pw, y: H - 2, "text-anchor": "end", "font-size": narrow ? 9 : 10, fill: "#6b7c93"
    });
    unit.textContent = "Jahr";
    svg.appendChild(unit);

    box.appendChild(svg);
  }

  /* ---------- 4. save / reset ---------- */
  var FIELDS = ["targetUsd", "taxRate", "yieldNum", "startUsd", "monthlyUsd", "simYieldNum", "growthRate", "yearsNum"];

  function saveState() {
    try {
      var data = {};
      FIELDS.forEach(function (id) {
        var el = $(id);
        if (el) data[id] = el.value;
      });
      data.taxMode = readTaxMode();
      data.drip = $("dripOff") && $("dripOff").checked ? "off" : "on";
      data.preset = checkedPreset();
      localStorage.setItem(STORE_KEY, JSON.stringify(data));
      flashSaved();
    } catch (e) { /* storage unavailable: ignore */ }
  }

  var savedTimer = null;
  function flashSaved() {
    var hint = $("saveHint");
    if (!hint) return;
    hint.textContent = "Gespeichert ✓";
    hint.classList.add("is-saved");
    if (savedTimer) clearTimeout(savedTimer);
    savedTimer = setTimeout(function () {
      hint.textContent = "Automatisch in diesem Browser gespeichert";
      hint.classList.remove("is-saved");
    }, 1600);
  }

  function loadState() {
    var raw = null;
    try { raw = localStorage.getItem(STORE_KEY); } catch (e) { raw = null; }
    if (!raw) return;
    var data;
    try { data = JSON.parse(raw); } catch (e) { return; }
    if (!data || typeof data !== "object") return;

    FIELDS.forEach(function (id) {
      var el = $(id);
      if (el && data[id] != null) el.value = data[id];
    });
    if (data.taxMode === "gross" && $("taxGross")) $("taxGross").checked = true;
    if (data.taxMode === "net" && $("taxNet")) $("taxNet").checked = true;
    if (data.drip === "off" && $("dripOff")) $("dripOff").checked = true;
    if (data.preset && PRESETS[data.preset]) {
      markPresetButtons(data.preset);
      var note = $("presetNote");
      if (note) note.textContent = PRESETS[data.preset].note;
    } else if (data.preset === "") {
      clearPresetSelection();
    }
    syncPairs();
  }

  function syncPairs() {
    [["yieldRange", "yieldNum"], ["simYieldRange", "simYieldNum"], ["growthRange", "growthRate"], ["yearsRange", "yearsNum"]].forEach(function (p) {
      var r = $(p[0]), n = $(p[1]);
      if (r && n) r.value = n.value;
    });
  }

  function update() {
    saveState();
    var reverse = calcReverse();
    calcSim(reverse);
  }

  function bindPair(rangeId, numId) {
    var r = $(rangeId), n = $(numId);
    if (!r || !n) return;
    r.addEventListener("input", function () { n.value = r.value; update(); });
    n.addEventListener("input", function () {
      if (n.value !== "" && isFinite(parseFloat(n.value))) r.value = n.value;
      update();
    });
  }

  function resetTo(defaults) {
    for (var id in defaults) {
      if (Object.prototype.hasOwnProperty.call(defaults, id) && $(id)) $(id).value = defaults[id];
    }
    if ($("taxNet")) $("taxNet").checked = true;
    if ($("dripOn")) $("dripOn").checked = true;
    setPreset("ltcg", true);
    syncPairs();
    update();
  }

  function init() {
    var defaults = {
      targetUsd: "5000", taxRate: "15", yieldNum: "4", startUsd: "50000",
      monthlyUsd: "2000", simYieldNum: "4", growthRate: "5", yearsNum: "10"
    };

    loadState();

    bindPair("yieldRange", "yieldNum");
    bindPair("simYieldRange", "simYieldNum");
    bindPair("growthRange", "growthRate");
    bindPair("yearsRange", "yearsNum");

    ["targetUsd", "startUsd", "monthlyUsd", "taxRate"].forEach(function (id) {
      var el = $(id);
      if (el) el.addEventListener("input", update);
    });

    ["taxNet", "taxGross", "dripOn", "dripOff"].forEach(function (id) {
      var el = $(id);
      if (el) el.addEventListener("change", update);
    });

    var presetNodes = document.querySelectorAll('input[name="taxPreset"]');
    for (var pi = 0; pi < presetNodes.length; pi++) {
      presetNodes[pi].addEventListener("change", function (ev) {
        setPreset(ev.target.value);
      });
    }

    var rateInput = $("taxRate");
    if (rateInput) {
      rateInput.addEventListener("input", function () {
        clearPresetSelection();
      });
    }

    var preset = $("presetBtn");
    if (preset) preset.addEventListener("click", function () { resetTo(defaults); });

    var reset = $("cfReset");
    if (reset) {
      reset.addEventListener("click", function () {
        try { localStorage.removeItem(STORE_KEY); } catch (e) { /* noop */ }
        resetTo(defaults);
      });
    }

    update();

    var resizeTimer = null;
    window.addEventListener("resize", function () {
      if (resizeTimer) clearTimeout(resizeTimer);
      resizeTimer = setTimeout(function () {
        if (state.chartRows) drawChart(state.chartRows, state.chartGoal);
      }, 160);
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
