/* ==========================================================================
   dashboard.js — main dashboard
   1) live price   2) drawdown calculator   3) Fibonacci calculator
   4) bottom checklist (localStorage)   5) current-cycle row in the history table
   ========================================================================== */
(function () {
  "use strict";

  var D = window.BTCData;
  if (!D) return;

  /* Lowest observed price of the current cycle (after the Oct 2025 peak). Update if a lower low prints. */
  var CYCLE = {
    peakUsd: 126080,
    peakDate: "2025-10-06",
    lowUsd: 46159,
    lowDate: "2026-12-08"
  };

  var $ = function (id) { return document.getElementById(id); };
  var on = function (el, ev, fn) { if (el) el.addEventListener(ev, fn); };
  var LANG = String(document.documentElement.lang || "ko").toLowerCase().indexOf("en") === 0 ? "en" : "ko";

  /* 환율은 fx.js의 공유 캐시에서 읽는다(고점·알트코인 페이지와 같은 값). */
  function fxRate() {
    var f = window.FX ? window.FX.get() : null;
    return (f && f.rate) || D.state.data.usdKrw || 1321;
  }

  /* ---------------------------------------------------------------- 1. price */
  var ui = {
    usd: $("btcUsd"), krw: $("btcKrw"), change: $("btcChange"),
    athUsd: $("athUsd"), athMdd: $("athMdd"), athDate: $("athDate"), athDays: $("athDays"),
    marketCap: $("marketCap"), volume24h: $("volume24h"), high24h: $("high24h"), low24h: $("low24h"),
    status: $("dataStatus"), statusText: $("dataStatusText"),
    refresh: $("refreshBtn")
  };

  function signClass(v) { return v > 0 ? "up" : v < 0 ? "down" : ""; }

  function renderPrice(state) {
    var d = state.data;

    if (ui.usd) ui.usd.textContent = D.fmtUsd(d.usd);
    if (ui.krw) ui.krw.textContent = "24h range " + D.fmtUsd(d.low24h) + " – " + D.fmtUsd(d.high24h);
    if (ui.change) {
      ui.change.textContent = D.fmtPct(d.change24h) + " (24h)";
      ui.change.className = "badge " + (d.change24h >= 0 ? "badge-up" : "badge-down");
    }
    if (ui.badge24h) {
      ui.badge24h.textContent = D.fmtPct(d.change24h);
      ui.badge24h.className = "stat-value " + signClass(d.change24h);
    }
    if (ui.athUsd) ui.athUsd.textContent = D.fmtUsd(d.athUsd);
    if (ui.athMdd) {
      ui.athMdd.textContent = D.fmtPct(d.athChange);
      ui.athMdd.className = "stat-value " + signClass(d.athChange);
    }
    if (ui.athDate) ui.athDate.textContent = D.fmtDate(d.athDate) + " peak";
    if (ui.athDays) {
      var days = D.daysBetween(d.athDate);
      ui.athDays.textContent = days !== null ? days + " days" : "—";
    }
    if (ui.marketCap) ui.marketCap.textContent = "$" + (d.marketCapUsd / 1e9).toFixed(1) + "B";
    if (ui.volume24h) ui.volume24h.textContent = "$" + (d.volume24hUsd / 1e9).toFixed(1) + "B";
    if (ui.high24h) ui.high24h.textContent = D.fmtUsd(d.high24h);
    if (ui.low24h) ui.low24h.textContent = D.fmtUsd(d.low24h);
    var fx = $("fxHint");
    if (fx) fx.textContent = Math.round(fxRate()).toLocaleString("ko-KR");
    if (window.FX && window.FX.paint) window.FX.paint("fxSource");

    if (ui.status) {
      var si = D.statusInfo ? D.statusInfo(state, LANG) : null;
      ui.status.className = si && si.live ? "dot" : "dot stale";
      if (ui.statusText && si) ui.statusText.textContent = si.text;
      var rd = $("athRefAt");
      if (rd) rd.textContent = D.fmtDate(d.fetchedAt, true);
    }


    /* only seed the calculators with live values; never overwrite user input */
    fillDefaults(state);
    updateCycleRow(state);
  }

  if (ui.refresh) {
    ui.refresh.addEventListener("click", function () {
      ui.refresh.disabled = true;
      ui.refresh.textContent = "Loading…";
      D.load().finally(function () {
        ui.refresh.disabled = false;
        ui.refresh.textContent = "↻ Refresh";
      });
    });
  }

  /* --------------------------------------------------------- 2. drawdown calculator */
  var mdd = { peak: $("mddPeak"), trough: $("mddTrough"), out: $("mddResult"),
    abs: $("mddAbs"), recover: $("mddRecover"), fill: $("mddGaugeFill"),
    ratio: $("mddRatio"), useLive: $("mddUseLive"), cycle: $("mddCycle") };

  function parseNum(el) {
    if (!el) return NaN;
    var raw = String(el.value || "").replace(/[,\s$]/g, "");
    var v = parseFloat(raw);
    return isFinite(v) ? v : NaN;
  }

  function calcMdd() {
    var peak = parseNum(mdd.peak);
    var trough = parseNum(mdd.trough);
    if (!(peak > 0) || !(trough > 0) || peak <= 0) {
      if (mdd.out) mdd.out.textContent = "—";
      return;
    }
    var pct = (trough - peak) / peak * 100;
    if (mdd.out) {
      mdd.out.textContent = pct.toFixed(1) + "%";
      mdd.out.className = "result-big is-down";
    }
    if (mdd.abs) mdd.abs.textContent = D.fmtUsd(peak - trough);
    if (mdd.recover) mdd.recover.textContent = peak > trough ? "+" + ((peak / trough - 1) * 100).toFixed(1) + "%" : "0%";
    if (mdd.ratio) mdd.ratio.textContent = (trough / peak).toFixed(3) + "×";
    if (mdd.fill) mdd.fill.style.width = Math.max(0, Math.min(100, Math.abs(pct))) + "%";
  }

  on(mdd.peak, "input", calcMdd);
  on(mdd.trough, "input", calcMdd);
  on(mdd.useLive, "click", function () {
    var d = D.state.data;
    if (mdd.peak) mdd.peak.value = Math.round(d.athUsd);
    if (mdd.trough) mdd.trough.value = Math.round(d.usd);
    calcMdd();
    fireCalc("mdd");
  });

  /* load a past cycle into the inputs */
  var CYCLE_PRESETS = {
    "2013": { peak: 1163, low: 152 },
    "2017": { peak: 19783, low: 3122 },
    "2021": { peak: 69000, low: 15476 },
    "now": { peak: 126080, low: 46159 }
  };
  on(mdd.cycle, "change", function () {
    var p = CYCLE_PRESETS[mdd.cycle.value];
    if (!p) return;
    if (mdd.peak) mdd.peak.value = p.peak;
    if (mdd.trough) mdd.trough.value = p.low;
    calcMdd();
    fireCalc("mdd");
  });

  /* --------------------------------------------------- 3. Fibonacci calculator */
  var fib = { high: $("fibHigh"), low: $("fibLow"), mode: $("fibMode"),
    rows: $("fibRows"), note: $("fibNote"), swap: $("fibSwap") };
  var RATIOS = [0.236, 0.382, 0.5, 0.618, 0.786];

  function renderFib() {
    var high = parseNum(fib.high);
    var low = parseNum(fib.low);
    if (!fib.rows) return;
    if (!(high > 0) || !(low > 0) || high <= low) {
      fib.rows.innerHTML = '<p class="small muted">Enter a high and a low to calculate levels (high &gt; low).</p>';
      return;
    }
    var mode = fib.mode ? fib.mode.value : "rebound";
    var range = high - low;
    var cur = D.state.data.usd;
    var rate = fxRate();
    var html = "";

    RATIOS.forEach(function (r) {
      var price = mode === "rebound" ? low + range * r : high - range * r;
      var diff = ((price - cur) / cur) * 100;
      var golden = r === 0.618 || r === 0.382;
      html += '<div class="fib-row' + (r === 0.618 ? " is-golden" : "") + '">' +
        '<span class="lvl' + (r === 0.618 ? " is-golden" : "") + '">' + r.toFixed(3) + "</span>" +
        '<span class="bar" style="width:' + Math.round(r * 100) + '%"></span>' +
        '<span class="price">' + D.fmtUsd(price) +
        "<small>" + (diff > 0 ? "+" : "") + diff.toFixed(1) + "% vs now</small></span>" +
        "</div>";
      if (golden) { /* the golden levels are distinguished by color only */ }
    });
    fib.rows.innerHTML = html;

    if (fib.note) {
      var lvl382 = mode === "rebound" ? low + range * 0.382 : high - range * 0.382;
      var lvl618 = mode === "rebound" ? low + range * 0.618 : high - range * 0.618;
      fib.note.innerHTML = mode === "rebound"
        ? "From the low of " + D.fmtUsd(low) + ", the <strong>0.382 level at " + D.fmtUsd(lvl382) + "</strong> and the <strong>0.618 level at " + D.fmtUsd(lvl618) + "</strong> are the commonly cited first and second upside targets."
        : "From the high of " + D.fmtUsd(high) + ", watch the <strong>0.382 support at " + D.fmtUsd(lvl382) + "</strong> and the <strong>0.618 support at " + D.fmtUsd(lvl618) + "</strong>.";
    }
  }

  on(fib.high, "input", renderFib);
  on(fib.low, "input", renderFib);
  on(fib.mode, "change", renderFib);
  on(fib.swap, "click", function () {
    var mode = fib.mode.value === "rebound" ? "support" : "rebound";
    fib.mode.value = mode;
    renderFib();
  });

  /* guide link for each indicator (the English guides live under /en/guides/) */
  var GUIDE_BASE = "/en/guides/";
  var GUIDE_LABEL = "Guide";

  /* ------------------------------------------------------- 4. bottom checklist */
  var CHECK_KEY = "btccycle.checklist.v1";
  var ITEMS = [
    { id: "mdd", title: "Drawdown from ATH at -70% or deeper", desc: "Past bear-market lows mostly formed between -75% and -87%. Check the current drawdown with the calculator above.", guide: "bitcoin-mdd-bear-market.html" },
    { id: "puell", title: "Puell Multiple at 0.5 or below", desc: "Miner revenue falls below half of its one-year average — a capitulation zone often seen near past lows.", guide: "puell-multiple.html" },
    { id: "pi", title: "Pi Cycle Bottom signal fires", desc: "The 150-day EMA crosses below 0.745 × the 471-day SMA. A past-data indicator: a deeper decline can still follow the signal.", guide: "pi-cycle-bottom.html" },
    { id: "ma200w", title: "Price at or below the 200-week moving average", desc: "Trading below the long-term trend line has often been observed near past lows — but price has also undercut it further.", guide: "200-week-moving-average.html" },
    { id: "fear", title: "Fear & Greed Index at 10 or below (extreme fear)", desc: "Crowd sentiment is frozen. Commonly used as a contrarian reference.", guide: "fear-greed-index.html" },
    { id: "mvrv", title: "MVRV Z-Score at 0 or below", desc: "Market cap sits below realized cap — a reading observed at past on-chain lows.", guide: "mvrv-z-score.html" },
    { id: "cycle", title: "12–14 months since the cycle peak", desc: "In halving cycles, lows have often formed 12–14 months after the high.", guide: "halving-cycle-timing.html" }
  ];
  var checkState = loadCheck();

  function loadCheck() {
    try {
      var raw = localStorage.getItem(CHECK_KEY);
      var obj = raw ? JSON.parse(raw) : null;
      return obj && typeof obj === "object" ? obj : {};
    } catch (e) { return {}; }
  }

  function saveCheck() {
    try { localStorage.setItem(CHECK_KEY, JSON.stringify(checkState)); } catch (e) {}
  }

  function buildChecklist() {
    var host = $("checklist");
    if (!host) return;
    var html = "";
    ITEMS.forEach(function (item) {
      var st = checkState[item.id] || {};
      html += '<div class="check-item' + (st.done ? " is-done" : "") + '" data-item="' + item.id + '">' +
        '<label class="check-head">' +
        '<input type="checkbox" data-check="' + item.id + '"' + (st.done ? " checked" : "") + ">" +
        '<span><span class="check-title">' + item.title + '</span>' +
        '<span class="check-desc">' + item.desc + '</span></span>' +
        "</label>" +
        '<a class="check-guide" href="' + GUIDE_BASE + item.guide + '">' + GUIDE_LABEL + ' →</a>' +
        '<div class="check-body"><textarea class="input" data-memo="' + item.id + '" rows="2" ' +
        'placeholder="Add the current reading, source and your call (saved in this browser only)">' +
        escapeHtml(st.memo || "") + "</textarea></div>" +
        "</div>";
    });
    host.innerHTML = html;

    host.addEventListener("change", function (e) {
      var id = e.target.getAttribute("data-check");
      if (!id) return;
      checkState[id] = checkState[id] || {};
      checkState[id].done = e.target.checked;
      e.target.closest(".check-item").classList.toggle("is-done", e.target.checked);
      saveCheck();
      updateScore();
    });

    host.addEventListener("input", function (e) {
      var id = e.target.getAttribute("data-memo");
      if (!id) return;
      checkState[id] = checkState[id] || {};
      checkState[id].memo = e.target.value;
      saveCheck();
    });

    updateScore();
  }

  function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function updateScore() {
    var done = 0;
    ITEMS.forEach(function (i) { if (checkState[i.id] && checkState[i.id].done) done++; });
    var total = ITEMS.length;
    var pct = Math.round((done / total) * 100);
    var score = $("checkScore");
    var ring = $("checkRing");
    var verdict = $("checkVerdict");
    if (score) score.textContent = done + " / " + total;
    if (ring) ring.style.setProperty("--p", pct);
    if (verdict) {
      var msg;
      if (done === 0) msg = "Nothing checked yet. Work through the indicators one at a time.";
      else if (done <= 2) msg = "Few conditions met. Still hard to call these past-bottom-like conditions.";
      else if (done <= 4) msg = "Some indicators overlap the range seen at past lows. Check whether others fire too.";
      else msg = "A combination often seen near past lows — but no indicator set guarantees the future.";
      verdict.textContent = msg;
    }
  }

  on($("checkReset"), "click", function () {
    if (!window.confirm("Clear all checkmarks and notes? (Stored only in this browser.)")) return;
    checkState = {};
    saveCheck();
    buildChecklist();
  });

  /* --------------------------------------------------- 5. current-cycle table row */
  function updateCycleRow(state) {
    var d = state.data;
    var low = Math.min(CYCLE.lowUsd, d.usd, d.low24h || d.usd);
    var pct = (low - CYCLE.peakUsd) / CYCLE.peakUsd * 100;
    var days = D.daysBetween(CYCLE.peakDate);
    var elPct = $("cycleMdd");
    var elDays = $("cycleDays");
    var elLow = $("cycleLowPrice");
    var elLowDate = $("cycleLowDate");
    if (elPct) {
      elPct.textContent = pct.toFixed(1) + "%";
      elPct.className = signClass(pct);
    }
    if (elDays) {
      elDays.textContent = LANG === "en" ? days + " days (ongoing)" : days + "일 (진행 중)";
    }
    var elRef = $("cycleRefAt");
    if (elRef) elRef.textContent = D.fmtDate(d.fetchedAt, true);
    if (elLow) elLow.textContent = D.fmtUsd(low);
    if (elLowDate) {
      /* 사이클 저점이 오늘 갱신됐는지, 과거 관측치인지 구분해 보여 준다. */
      var isToday = d.usd > 0 && Math.abs(low - d.usd) < 1;
      elLowDate.textContent = isToday
        ? (LANG === "en" ? "current price" : "현재가")
        : D.fmtDate(CYCLE.lowDate + "T00:00:00+09:00");
    }
  }

  /* --------------------------------------------------- seed defaults */
  var defaultsFilled = false;  function fillDefaults(state) {
    if (defaultsFilled) return;
    var d = state.data;
    if (mdd.peak && !mdd.peak.value) mdd.peak.value = Math.round(d.athUsd);
    if (mdd.trough && !mdd.trough.value) mdd.trough.value = Math.round(d.usd);
    if (fib.high && !fib.high.value) fib.high.value = Math.round(d.athUsd);
    if (fib.low && !fib.low.value) fib.low.value = Math.round(CYCLE.lowUsd);
    defaultsFilled = true;
    calcMdd();
    renderFib();
  }

  /* --------------------------------------------------- GA4 events */
  var evTimer = null, evLast = 0;
  function fireCalc(name) {
    var now = Date.now();
    if (now - evLast > 1200) {
      evLast = now;
      try {
        document.dispatchEvent(new CustomEvent("bc:calc", {
          detail: { tool: "bottom-dashboard", calculator: name, action: "submit" }
        }));
      } catch (e) { /* old browsers */ }
    }
    if (evTimer) clearTimeout(evTimer);
    evTimer = setTimeout(function () {
      try {
        document.dispatchEvent(new CustomEvent("bc:calc", {
          detail: { tool: "bottom-dashboard", calculator: name, action: "result" }
        }));
      } catch (e) { /* old browsers */ }
    }, 1800);
  }
  document.addEventListener("input", function (e) {
    var id = e.target && e.target.id;
    if (id === "mddPeak" || id === "mddTrough") fireCalc("mdd");
    else if (id === "fibHigh" || id === "fibLow") fireCalc("fibonacci");
  });

  /* start */
  buildChecklist();  calcMdd();
  renderFib();
  D.on(renderPrice);

  /* retry once after a minute if the price could not be fetched */
  var retryTimer = null;
  D.on(function (state) {
    if (state.status === "live" || retryTimer) return;
    retryTimer = setTimeout(function () {
      retryTimer = null;
      D.load();
    }, 60000);
  });

  D.load();
})();
