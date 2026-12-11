/* ==========================================================================
   dashboard.js — 메인 대시보드
   1) 실시간 시세 표시   2) MDD 계산기   3) 피보나치 계산기
   4) 역대 사이클 표의 현재 행 갱신
   ========================================================================== */
(function () {
  "use strict";

  var D = window.BTCData;
  if (!D) return;

  /* 현재 사이클(2025-10 고점 이후) 관측 최저가. 더 낮은 저점이 나오면 갱신. */
  var CYCLE = {
    peakUsd: 126080,
    peakDate: "2025-10-06",
    lowUsd: 40832,
    lowDate: "2026-12-05"
  };

  var $ = function (id) { return document.getElementById(id); };
  var on = function (el, ev, fn) { if (el) el.addEventListener(ev, fn); };
  var LANG = String(document.documentElement.lang || "ko").toLowerCase().indexOf("en") === 0 ? "en" : "ko";

  /* 환율은 fx.js의 공유 캐시에서 읽는다(고점·알트코인 페이지와 같은 값). */
  function fxRate() {
    var f = window.FX ? window.FX.get() : null;
    return (f && f.rate) || D.state.data.usdKrw || 1326;
  }

  /* ---------------------------------------------------------------- 1. 시세 */
  var ui = {
    usd: $("btcUsd"), krw: $("btcKrw"), change: $("btcChange"),
    athUsd: $("athUsd"), athMdd: $("athMdd"), athDate: $("athDate"), athDays: $("athDays"),
    marketCap: $("marketCap"), volume24h: $("volume24h"), high24h: $("high24h"), low24h: $("low24h"),
    status: $("dataStatus"), statusText: $("dataStatusText"),
    refresh: $("refreshBtn")
  };

  function signClass(v) { return v > 0 ? "up" : v < 0 ? "down" : ""; }

  /* 경과일은 한국 시간 날짜 기준으로 센다(정적 값·반감기 페이지와 같은 날짜가 되도록). */
  function kstDaysSince(iso) {
    var t = Date.parse(iso);
    if (!isFinite(t)) return null;
    var day = function (ms) { return Math.floor((ms + 9 * 3600000) / 86400000); };
    return day(Date.now()) - day(t);
  }

  function renderPrice(state) {
    var d = state.data;

    if (ui.usd) ui.usd.textContent = D.fmtUsd(d.usd);
    if (ui.krw) ui.krw.textContent = D.fmtKrw(d.krw);
    if (ui.change) {
      ui.change.textContent = D.fmtPct(d.change24h) + " (24시간)";
      ui.change.className = "badge " + (d.change24h >= 0 ? "badge-up" : "badge-down");
    }
    if (ui.badge24h) {
      ui.badge24h.textContent = D.fmtPct(d.change24h);
      ui.badge24h.className = "stat-value " + signClass(d.change24h);
    }
    if (ui.athUsd) ui.athUsd.textContent = D.fmtUsd(d.athUsd);
    if (ui.athMdd) {
      ui.athMdd.textContent = D.fmtPct(d.athChange);
      /* 카드마다 미리 붙어 있는 클래스(stat-value 등)를 지우지 않고 색만 바꾼다. */
      ui.athMdd.classList.remove("up", "down");
      var ac = signClass(d.athChange);
      if (ac) ui.athMdd.classList.add(ac);
    }
    if (ui.athDate) ui.athDate.textContent = D.fmtDate(d.athDate) + " 고점";
    if (ui.athDays) {
      var days = kstDaysSince(d.athDate);
      ui.athDays.textContent = days !== null ? days + "일" : "—";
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


    /* 계산기 기본값은 실시간 값으로만 채운다(사용자가 입력한 값은 덮지 않음) */
    fillDefaults(state);
    updateCycleRow(state);
  }

  if (ui.refresh) {
    ui.refresh.addEventListener("click", function () {
      ui.refresh.disabled = true;
      ui.refresh.textContent = "불러오는 중…";
      D.load().finally(function () {
        ui.refresh.disabled = false;
        ui.refresh.textContent = "↻ 새로고침";
      });
    });
  }

  /* --------------------------------------------------------- 2. MDD 계산기 */
  var mdd = { peak: $("mddPeak"), trough: $("mddTrough"), out: $("mddResult"),
    abs: $("mddAbs"), recover: $("mddRecover"), fill: $("mddGaugeFill"),
    ratio: $("mddRatio"), useLive: $("mddUseLive"), cycle: $("mddCycle") };

  function parseNum(el) {
    if (!el) return NaN;
    var raw = String(el.value || "").replace(/[,\s$₩원]/g, "");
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
    if (mdd.ratio) mdd.ratio.textContent = (trough / peak).toFixed(3) + "배";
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

  /* 지난 사이클 값을 입력칸에 넣어 비교 */
  var CYCLE_PRESETS = {
    "2013": { peak: 1163, low: 152 },
    "2017": { peak: 19783, low: 3122 },
    "2021": { peak: 69000, low: 15476 },
    "now": { peak: 126080, low: 40832 }
  };
  on(mdd.cycle, "change", function () {
    var p = CYCLE_PRESETS[mdd.cycle.value];
    if (!p) return;
    if (mdd.peak) mdd.peak.value = p.peak;
    if (mdd.trough) mdd.trough.value = p.low;
    calcMdd();
    fireCalc("mdd");
  });

  /* --------------------------------------------------- 3. 피보나치 계산기 */
  var fib = { high: $("fibHigh"), low: $("fibLow"), mode: $("fibMode"),
    rows: $("fibRows"), note: $("fibNote"), swap: $("fibSwap") };
  var RATIOS = [0.236, 0.382, 0.5, 0.618, 0.786];

  function renderFib() {
    var high = parseNum(fib.high);
    var low = parseNum(fib.low);
    if (!fib.rows) return;
    if (!(high > 0) || !(low > 0) || high <= low) {
      fib.rows.innerHTML = '<p class="small muted">고점과 저점을 입력하면 가격대가 계산됩니다. (고점 &gt; 저점)</p>';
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
        "<small>" + D.fmtKrw(price * rate) + " · 현재가 대비 " + (diff > 0 ? "+" : "") + diff.toFixed(1) + "%</small></span>" +
        "</div>";
      if (golden) { /* 황금 구간은 색으로만 구분 */ }
    });
    fib.rows.innerHTML = html;

    if (fib.note) {
      var lvl382 = mode === "rebound" ? low + range * 0.382 : high - range * 0.382;
      var lvl618 = mode === "rebound" ? low + range * 0.618 : high - range * 0.618;
      fib.note.innerHTML = mode === "rebound"
        ? "저점 " + D.fmtUsd(low) + "에서 반등할 때 <strong>0.382 지점 " + D.fmtUsd(lvl382) + "</strong>과 <strong>0.618 지점 " + D.fmtUsd(lvl618) + "</strong>이 1차·2차 목표가로 자주 언급됩니다."
        : "고점 " + D.fmtUsd(high) + "에서 밀릴 때 <strong>0.382 지지선 " + D.fmtUsd(lvl382) + "</strong>, <strong>0.618 지지선 " + D.fmtUsd(lvl618) + "</strong>을 참고합니다.";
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

  /* --------------------------------------------------- 4. 역대 사이클 표 갱신 */
  function updateCycleRow(state) {
    var d = state.data;
    var low = Math.min(CYCLE.lowUsd, d.usd, d.low24h || d.usd);
    var pct = (low - CYCLE.peakUsd) / CYCLE.peakUsd * 100;
    /* 저점이 오늘 갱신됐는지, 과거 관측치인지에 따라 고점→저점 기간의 끝을 정한다. */
    var isToday = d.usd > 0 && Math.abs(low - d.usd) < 1;
    var days = (!isToday && low === CYCLE.lowUsd)
      ? D.daysBetween(CYCLE.peakDate, CYCLE.lowDate)
      : D.daysBetween(CYCLE.peakDate);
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
      elLowDate.textContent = isToday
        ? (LANG === "en" ? "current price" : "현재가")
        : D.fmtDate(CYCLE.lowDate + "T00:00:00+09:00");
    }
  }

  /* --------------------------------------------------- 기본값 채우기 */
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

  /* --------------------------------------------------- GA4 이벤트 */
  var evTimer = null, evLast = 0;
  function fireCalc(name) {
    var now = Date.now();
    if (now - evLast > 1200) {
      evLast = now;
      try {
        document.dispatchEvent(new CustomEvent("bc:calc", {
          detail: { tool: "bottom-dashboard", calculator: name, action: "submit" }
        }));
      } catch (e) { /* 구형 브라우저 */ }
    }
    if (evTimer) clearTimeout(evTimer);
    evTimer = setTimeout(function () {
      try {
        document.dispatchEvent(new CustomEvent("bc:calc", {
          detail: { tool: "bottom-dashboard", calculator: name, action: "result" }
        }));
      } catch (e) { /* 구형 브라우저 */ }
    }, 1800);
  }
  document.addEventListener("input", function (e) {
    var id = e.target && e.target.id;
    if (id === "mddPeak" || id === "mddTrough") fireCalc("mdd");
    else if (id === "fibHigh" || id === "fibLow") fireCalc("fibonacci");
  });

  /* 시작 */
  calcMdd();
  renderFib();
  D.on(renderPrice);

  /* 시세를 받아오지 못했을 때 1분 뒤 자동으로 한 번 더 시도한다. */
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
