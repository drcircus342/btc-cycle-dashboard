/* ==========================================================================
   dashboard.js — 메인 대시보드
   1) 실시간 시세 표시   2) MDD 계산기   3) 피보나치 계산기
   4) 저점 체크리스트(localStorage)   5) 역대 사이클 표의 현재 행 갱신
   ========================================================================== */
(function () {
  "use strict";

  var D = window.BTCData;
  if (!D) return;

  /* 현재 사이클(2025-10 고점 이후) 관측 최저가. 더 낮은 저점이 나오면 갱신. */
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

  /* ---------------------------------------------------------------- 1. 시세 */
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
      ui.athMdd.className = "stat-value " + signClass(d.athChange);
    }
    if (ui.athDate) ui.athDate.textContent = D.fmtDate(d.athDate) + " 고점";
    if (ui.athDays) {
      var days = D.daysBetween(d.athDate);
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

  /* 지표별 해설 가이드 (영문판은 build-en-js.py가 ../guides/로 바꾼다) */
  var GUIDE_BASE = "guides/";
  var GUIDE_LABEL = "해설";

  /* ------------------------------------------------------- 4. 저점 체크리스트 */
  var CHECK_KEY = "btccycle.checklist.v1";
  var ITEMS = [
    { id: "mdd", title: "고점 대비 MDD -70% 이상", desc: "역대 약세장 저점은 대부분 -75~-87% 구간이었습니다. 현재 낙폭을 위 계산기로 확인하세요.", guide: "bitcoin-mdd-bear-market.html" },
    { id: "puell", title: "Puell Multiple 0.5 이하", desc: "채굴자 수익이 1년 평균의 절반 아래로 떨어진 항복 구간. 과거 바닥권에서 자주 관측됐습니다.", guide: "puell-multiple.html" },
    { id: "pi", title: "Pi Cycle Bottom 신호 발생", desc: "150일 지수이동평균(EMA)이 471일 단순이동평균(SMA)×0.745 아래로 교차하는 순간. 과거 데이터 기반 지표이며 이후 추가 하락이 발생할 수 있습니다.", guide: "pi-cycle-bottom.html" },
    { id: "ma200w", title: "200주 이동평균선 이탈 또는 근접", desc: "장기 추세선 아래로 내려간 구간은 과거 저점 국면에서 자주 관측됐습니다. 다만 이후 더 밑도는 경우도 있었습니다.", guide: "200-week-moving-average.html" },
    { id: "fear", title: "공포·탐욕지수 10 이하 (극단적 공포)", desc: "대중 심리가 극단으로 얼어붙은 상태. 역발상 지표로 참고됩니다.", guide: "fear-greed-index.html" },
    { id: "mvrv", title: "MVRV Z-Score 0 이하", desc: "시가총액이 실현시가총액 아래로 내려간 상태. 온체인 기준 과거 저평가 구간에서 관측됐습니다.", guide: "mvrv-z-score.html" },
    { id: "cycle", title: "4년 사이클상 고점 후 12~14개월 경과", desc: "반감기 사이클에서 저점은 고점 후 12~14개월에 형성되는 경우가 많았습니다.", guide: "halving-cycle-timing.html" }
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
        'placeholder="현재 수치·출처·판단을 메모하세요 (이 브라우저에만 저장)">' +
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
      if (done === 0) msg = "아직 체크한 항목이 없습니다. 지표를 확인하며 하나씩 표시해 보세요.";
      else if (done <= 2) msg = "충족 항목이 적습니다. 아직 과거 바닥과 비슷한 조건이라고 보기 어려운 구간입니다.";
      else if (done <= 4) msg = "일부 지표가 과거 바닥 범위와 겹칩니다. 다른 지표가 함께 켜지는지 확인할 구간입니다.";
      else msg = "과거 기준으로는 바닥권에서 자주 나온 조합입니다. 다만 지표는 미래를 보장하지 않습니다.";
      verdict.textContent = msg;
    }
  }

  on($("checkReset"), "click", function () {
    if (!window.confirm("체크 표시와 메모를 모두 지울까요? (이 브라우저에만 저장된 내용입니다)")) return;
    checkState = {};
    saveCheck();
    buildChecklist();
  });

  /* --------------------------------------------------- 5. 역대 사이클 표 갱신 */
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
  buildChecklist();  calcMdd();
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
