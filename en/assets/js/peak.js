/* ==========================================================================
   peak.js — Bitcoin peak dashboard
   1) 과열 지표 7종 가중 합산 → 과열 점수(0~100) + 구간 판정
      · Fear & Greed: fetched from the public alternative.me API
      · 200-week MA multiple: computed from 1,400 Coinbase daily candles
      · MVRV, Puell, Pi Cycle, NUPL, funding: no free API, so enter them yourself
      · indicators left empty are excluded; remaining weights are rescaled to 100
   2) cycle multiple simulator
   3) Fibonacci extension targets
   4) overheating checklist (localStorage)
   5) staged profit-taking simulator
   No external libraries.
   ========================================================================== */
(function () {
  "use strict";

  var D = window.BTCData;

  var ATH = { usd: 126080, date: "2025-10-06" };
  var CYCLE_LOW = 46159;
  var LANG = String(document.documentElement.lang || "ko").toLowerCase().indexOf("en") === 0 ? "en" : "ko";
  /* 환율은 fx.js의 공유 캐시를 쓴다(메인·알트코인 페이지와 같은 값이 보이도록). */
  var FX_FALLBACK = window.FX ? window.FX.FALLBACK.rate : 1321;
  var MA_FALLBACK = 68467;          // 200-week MA from Coinbase daily candles (weekly closes), as of 2026-12-09
  var FNG_FALLBACK = 5;             // 2026-12-09 18:13 KST alternative.me

  var STORE = "btcycle.peak.v1";
  var STORE_CHECK = "btcycle.peakcheck.v1";
  var STORE_MA = "btcycle.ma200w.v1";
  var MA_TTL = 1000 * 60 * 60 * 24 * 3;

  /* ---------- utilities ---------- */
  function $(id) { return document.getElementById(id); }
  function setText(id, text) { var el = $(id); if (el) el.textContent = text; }
  function clamp(n, a, b) { return n < a ? a : n > b ? b : n; }
  function isNum(v) { return typeof v === "number" && isFinite(v); }
  function num(v, fb) {
    var n = parseFloat(String(v === null || v === undefined ? "" : v).replace(/[,\s]/g, ""));
    return isFinite(n) ? n : fb;
  }
  function round(n, d) {
    var p = Math.pow(10, d || 0);
    return Math.round(n * p) / p;
  }
  function usd(v) {
    if (!isNum(v)) return "—";
    return "$" + Math.round(v).toLocaleString("en-US");
  }
  function krw(v) {
    if (!isNum(v)) return "—";
    return "$" + Math.round(v).toLocaleString("en-US");
  }
  function krwShort(v) {
    if (!isNum(v)) return "—";
    var n = Math.abs(v);
    if (n >= 1e9) return "$" + (v / 1e9).toFixed(1) + "B";
    if (n >= 1e6) return "$" + (v / 1e6).toFixed(1) + "M";
    if (n >= 1e3) return "$" + Math.round(v / 1e3) + "K";
    return "$" + Math.round(v);
  }
  function pct(v, d) {
    if (!isNum(v)) return "—";
    var sign = v > 0 ? "+" : "";
    return sign + Number(v).toFixed(d === undefined ? 1 : d) + "%";
  }
  function signClass(v) { return v < 0 ? "down" : v > 0 ? "up" : ""; }
  function on(el, ev, fn) { if (el) el.addEventListener(ev, fn); }

  /* ---------- indicator model ----------
     score: maps the value to a 0–100 overheat score (clipped at both ends)
     w: weight (sums to 100)
  ------------------------------------ */
  var IND = [
    {
      id: "mvrv",
      name: "MVRV Z-Score",
      unit: "Z",
      w: 20,
      min: -1.5, max: 9, step: 0.1, dec: 1,
      def: 0,
      auto: false,
      score: function (v) { return clamp((v + 1) / 8 * 100, 0, 100); },
      guide: "Below 0 undervalued · 4+ overheated · 7+ extreme",
      src: '<a href="guides/">How it works</a> · <a href="https://www.bitcoinmagazinepro.com/charts/mvrv-zscore/" target="_blank" rel="noopener noreferrer">Check value</a>',
      peaks: [9.5, 7.4, 3.9]
    },
    {
      id: "puell",
      name: "Puell Multiple",
      unit: "×",
      w: 14,
      min: 0.2, max: 6, step: 0.1, dec: 1,
      def: 0.8,
      auto: false,
      score: function (v) { return clamp((v - 0.4) / 4.1 * 100, 0, 100); },
      guide: "0.5 or below capitulation · 4+ overheated",
      src: '<a href="guides/">How it works</a> · <a href="https://www.bitcoinmagazinepro.com/charts/puell-multiple/" target="_blank" rel="noopener noreferrer">Check value</a>',
      peaks: [5.9, 4.3, 2.4]
    },
    {
      id: "pi",
      name: "Pi Cycle Top ratio",
      unit: "",
      w: 14,
      min: 0.2, max: 1.2, step: 0.01, dec: 2,
      def: 0.45,
      auto: false,
      score: function (v) { return clamp((v - 0.4) / 0.6 * 100, 0, 100); },
      guide: "111-day ÷ (350-day × 2) · 1.0 or above = signal",
      src: '<a href="guides/">How it works</a> · <a href="https://www.bitcoinmagazinepro.com/charts/pi-cycle-top-indicator/" target="_blank" rel="noopener noreferrer">Check value</a>',
      peaks: [1.08, 1.05, 0.95]
    },
    {
      id: "ma",
      name: "Price vs 200-week MA",
      unit: "×",
      w: 14,
      min: 0.3, max: 6, step: 0.05, dec: 2,
      def: 0.7,
      auto: true,
      score: function (v) { return clamp((v - 0.5) / 4 * 100, 0, 100); },
      guide: "Price ÷ 200-week moving average · 3× or more = overheated",
      src: '<a href="guides/200-week-moving-average.html">How it works</a>',
      peaks: [15.2, 3.8, 2.31]
    },
    {
      id: "fng",
      name: "Fear & Greed Index",
      unit: "",
      w: 12,
      min: 0, max: 100, step: 1, dec: 0,
      def: FNG_FALLBACK,
      auto: true,
      score: function (v) { return clamp((v - 10) / 80 * 100, 0, 100); },
      guide: "0–100 · 80+ extreme greed",
      src: '<a href="guides/">How it works</a> · <a href="https://alternative.me/crypto/fear-and-greed-index/" target="_blank" rel="noopener noreferrer">Check value</a>',
      peaks: [null, 84, 74]
    },
    {
      id: "nupl",
      name: "NUPL (long-term holder profit)",
      unit: "",
      w: 14,
      min: -0.5, max: 1, step: 0.01, dec: 2,
      def: 0.05,
      auto: false,
      score: function (v) { return clamp((v + 0.2) / 1.1 * 100, 0, 100); },
      guide: "0 or below capitulation · 0.75+ overheated (LTH-SOPR tends to agree)",
      src: '<a href="https://www.bitcoinmagazinepro.com/charts/relative-unrealized-profit--loss/" target="_blank" rel="noopener noreferrer">Check value</a>',
      peaks: [0.92, 0.83, 0.65]
    },
    {
      id: "funding",
      name: "Futures funding (8h)",
      unit: "%",
      w: 12,
      min: -0.05, max: 0.2, step: 0.005, dec: 3,
      def: 0.01,
      auto: false,
      score: function (v) { return clamp((v + 0.02) / 0.1 * 100, 0, 100); },
      guide: "0.05%+ means long overheating · ~50% annualized",
      src: '<a href="https://www.coinglass.com/FundingRate" target="_blank" rel="noopener noreferrer">Check value</a>',
      peaks: [0.2, 0.05, 0.03]
    }
  ];

  /* 200주선 배수는 Bitstamp 주봉 종가와 200주 평균으로 직접 계산했습니다.
     · 2017.12: 18,953 ÷ 1,244.8 = 15.2배
     · 2021.11: 65,510 ÷ 17,359 = 3.8배
     · 2025.10: 123,519 ÷ 53,475 = 2.31배
     공포·탐욕지수는 alternative.me 기록이 2018년 2월부터라 2017년 값은 없습니다(null).
     2021·2025년 값은 고점 하루 전의 최고 일간값이고, 고점 당일은 75·71이었습니다. */
  var REF = [
    { label: "2017.12", values: { mvrv: 9.5, puell: 5.9, pi: 1.08, ma: 15.2, fng: null, nupl: 0.92, funding: 0.2 } },
    { label: "2021.11", values: { mvrv: 7.4, puell: 4.3, pi: 1.05, ma: 3.8, fng: 84, nupl: 0.83, funding: 0.05 } },
    { label: "2025.10", values: { mvrv: 3.9, puell: 2.4, pi: 0.95, ma: 2.31, fng: 74, nupl: 0.65, funding: 0.03 } }
  ];

  var BANDS = [
    { max: 25, cls: "is-1", name: "Bottom / accumulation", desc: "Almost no overheating signals. This looks closer to a bottom debate than a top." },
    { max: 45, cls: "is-2", name: "Neutral / advancing", desc: "Some indicators are warming up. Too early to call it a top signal." },
    { max: 65, cls: "is-3", name: "Overheating begins", desc: "An overheated combination is forming. Time to review your staged selling plan." },
    { max: 101, cls: "is-4", name: "Top warning zone", desc: "Similar to the overheated combinations seen at past peaks — but not a confirmation of a top." }
  ];

  var state = {
    usd: D && D.FALLBACK ? D.FALLBACK.usd : 47595,
    krw: D && D.FALLBACK ? D.FALLBACK.krw : 62778805,
    fx: FX_FALLBACK,
    ma: null,          // 200-week MA (computed)
    maStatus: "",
    fng: null,         // { value, label, at }
    autoValues: {},    // values fetched automatically (shown on the button)
    liveAuto: {},      // indicators fetched successfully (failures show as the last confirmed value)
    manual: {},        // indicators the user edited
    values: {},        // current indicator values
    score: 0
  };

  /* ---------- save / restore ---------- */
  function loadStore() {
    try {
      var raw = localStorage.getItem(STORE);
      var o = raw ? JSON.parse(raw) : null;
      return o && typeof o === "object" ? o : null;
    } catch (e) { return null; }
  }
  function saveStore() {
    try {
      localStorage.setItem(STORE, JSON.stringify({
        v: 2,
        low: num($("multLow").value, CYCLE_LOW),
        mult: num($("multValue").value, 3),
        fibPeak: num($("fibPeak").value, ATH.usd),
        fibLow: num($("fibLow").value, CYCLE_LOW),
        fibSet: (document.querySelector('input[name="fibSet"]:checked') || {}).value || "main",
        qty: num($("exitQty").value, 1),
        p1: num($("exitP1").value, 150000),
        p2: num($("exitP2").value, 180000),
        p3: num($("exitP3").value, 220000),
        w1: num($("exitW1").value, 30),
        w2: num($("exitW2").value, 30),
        w3: num($("exitW3").value, 30),
        ind: state.values,
        manual: state.manual
      }));
    } catch (e) { /* storage unavailable: ignore */ }
  }

  function restoreStore() {
    var s = loadStore();
    if (!s) return;
    if (isNum(s.low)) $("multLow").value = s.low;
    if (isNum(s.mult)) $("multValue").value = s.mult;
    if (isNum(s.fibPeak)) $("fibPeak").value = s.fibPeak;
    if (isNum(s.fibLow)) $("fibLow").value = s.fibLow;
    if (s.fibSet) {
      var radio = document.querySelector('input[name="fibSet"][value="' + s.fibSet + '"]');
      if (radio) radio.checked = true;
    }
    if (isNum(s.qty)) { $("exitQty").value = s.qty; if ($("exitQtyRange")) $("exitQtyRange").value = clamp(s.qty, 0.01, 10); }
    if (isNum(s.p1)) $("exitP1").value = s.p1;
    if (isNum(s.p2)) $("exitP2").value = s.p2;
    if (isNum(s.p3)) $("exitP3").value = s.p3;
    if (isNum(s.w1)) $("exitW1").value = s.w1;
    if (isNum(s.w2)) $("exitW2").value = s.w2;
    if (isNum(s.w3)) $("exitW3").value = s.w3;
    /* v1 stored made-up defaults for unset indicators, so drop stored indicator values and keep only calculator inputs. */
    if (s.v !== 2) return;
    state.manual = s.manual && typeof s.manual === "object" ? s.manual : {};
    if (s.ind && typeof s.ind === "object") {
      IND.forEach(function (ind) {
        if (isNum(s.ind[ind.id])) state.values[ind.id] = s.ind[ind.id];
      });
    }
  }

  /* ---------- indicator UI ---------- */
  function buildIndicators() {
    var host = $("pkIndicators");
    if (!host) return;
    var html = "";
    IND.forEach(function (ind) {
      var v = state.values[ind.id];
      var has = isNum(v);
      var tagText = ind.auto
        ? (has ? (state.liveAuto[ind.id] ? "Auto" : "Reference") : "Auto")
        : (has ? "Entered" : "Not set · excluded");
      html +=
        '<div class="pk-ind' + (has ? "" : " is-empty") + '" data-ind="' + ind.id + '">' +
          '<div class="pk-ind-head">' +
            '<div class="pk-ind-name">' + ind.name +
              '<span class="pk-tag' + (ind.auto ? " pk-tag-auto" : "") + (has ? "" : " pk-tag-empty") + '" data-tag="' + ind.id + '">' +
                tagText + '</span>' +
            '</div>' +
            '<div class="pk-ind-val">' +
              '<input class="input" id="ind-' + ind.id + '" type="number" inputmode="decimal" ' +
                'min="' + ind.min + '" max="' + ind.max + '" step="' + ind.step + '" ' +
                'value="' + (has ? v : "") + '" placeholder="' + (ind.auto ? "auto" : "not set") + '" ' +
                'aria-label="' + ind.name + ' value">' +
              (ind.unit ? '<span class="unit">' + ind.unit + '</span>' : "") +
            '</div>' +
          '</div>' +
          '<div class="pk-ind-range">' +
            '<input type="range" id="rng-' + ind.id + '" min="' + ind.min + '" max="' + ind.max + '" step="' + ind.step + '" value="' + (has ? v : ind.min) + '" aria-label="' + ind.name + ' adjust">' +
            '<span class="pk-ind-pts" id="pts-' + ind.id + '">' + (has ? "0 / " + ind.w + " pts" : "excluded") + '</span>' +
          '</div>' +
          '<div class="pk-ind-track-row">' +
            '<span class="pk-ind-tr-label">Contribution</span>' +
            '<div class="pk-ind-track"><i id="bar-' + ind.id + '" style="width:0%"></i></div>' +
          '</div>' +
          '<div class="pk-ind-foot">' +
            '<span id="hint-' + ind.id + '">' + ind.guide + '</span>' +
            '<span class="pk-ind-src">' + ind.src +
              (ind.auto ? ' · <button class="pk-auto-btn" type="button" id="auto-' + ind.id + '">Use auto</button>' : "") +
            '</span>' +
          '</div>' +
        '</div>';
    });
    host.innerHTML = html;

    IND.forEach(function (ind) {
      var inp = $("ind-" + ind.id), rng = $("rng-" + ind.id);
      on(inp, "input", function () {
        var raw = String(inp.value).trim();
        if (raw === "") {
          /* 값을 비우면 '미입력'으로 돌리고 계산에서 제외한다. */
          delete state.values[ind.id];
          state.manual[ind.id] = false;
          inp.setAttribute("value", "");
          rng.value = ind.min;
          recalcScore();
          renderRefTable();
          saveStore();
          return;
        }
        var v = num(raw, null);
        if (!isNum(v)) return;
        state.values[ind.id] = v;
        state.manual[ind.id] = true;
        rng.value = clamp(v, ind.min, ind.max);
        recalcScore();
        renderRefTable();
        saveStore();
      });
      on(rng, "input", function () {
        var v = parseFloat(rng.value);
        inp.value = v;
        state.values[ind.id] = v;
        state.manual[ind.id] = true;
        recalcScore();
        renderRefTable();
        saveStore();
      });
      var ab = $("auto-" + ind.id);
      on(ab, "click", function () {
        var v = state.autoValues[ind.id];
        if (!isNum(v)) return;
        inp.value = v;
        rng.value = clamp(v, ind.min, ind.max);
        state.values[ind.id] = v;
        state.manual[ind.id] = false;
        recalcScore();
        saveStore();
      });
    });
  }

  function indScore(ind, v) {
    var s = ind.score(v);
    if (!isNum(s)) return 0;
    return clamp(s, 0, 100);
  }

  function totalScore(values) {
    var sum = 0;
    var weight = 0;
    IND.forEach(function (ind) {
      var raw = values[ind.id];
      /* 입력되지 않은 지표는 처음부터 계산에서 빼고, 남은 가중치로 100점 만점을 다시 환산한다. */
      if (!isNum(raw)) return;
      sum += indScore(ind, raw) * ind.w / 100;
      weight += ind.w;
    });
    if (!weight) return null;
    return round(sum * 100 / weight, 1);
  }

  function providedCount() {
    var n = 0;
    IND.forEach(function (ind) { if (isNum(state.values[ind.id])) n++; });
    return n;
  }

  function recalcScore() {
    var total = totalScore(state.values);
    state.score = total === null ? null : total;

    setText("pkScore", total === null ? "—" : total.toFixed(0));
    var pin = $("pkMeterPin");
    if (pin) pin.style.left = clamp(total === null ? 0 : total, 0, 100) + "%";

    var shown = total === null ? 0 : total;
    var band = BANDS[BANDS.length - 1];
    for (var i = 0; i < BANDS.length; i++) {
      if (shown < BANDS[i].max) { band = BANDS[i]; break; }
    }
    var verdict = $("pkVerdict");
    if (verdict) {
      verdict.textContent = band.name;
      verdict.className = "pk-verdict " + band.cls;
    }
    setText("pkScoreDesc", band.desc);
    setText("pkRefScoreNow", total === null ? "—" : total.toFixed(0));

    var n = providedCount();
    setText("pkCoverage", LANG === "en"
      ? "Using " + n + "/" + IND.length + " · " + (IND.length - n) + " not set, excluded"
      : "반영 " + n + "/" + IND.length + "종 · 미입력 " + (IND.length - n) + "종은 계산 제외");

    /* 일부 지표만 넣은 점수는 7개 모두 반영한 과거 고점 점수와 직접 비교할 수 없다. */
    var warn = $("pkCoverageWarn");
    if (warn) {
      var full = n >= IND.length;
      warn.hidden = full;
      warn.className = "pk-coverage-warn " + (n <= 3 ? "is-strong" : "");
      if (!full) {
        warn.textContent = LANG === "en"
          ? "Partial: " + n + "/" + IND.length + " metrics — not directly comparable to historical 7-metric peaks"
          : n + "/" + IND.length + " 지표 반영 — 과거 7개 지표 점수와 직접 비교 불가";
      }
    }
    var warnBadge = $("pkCoverageBadge");
    if (warnBadge) {
      warnBadge.hidden = n >= IND.length;
      warnBadge.textContent = n <= 3
        ? (LANG === "en" ? "Partial data" : "부분 반영")
        : (LANG === "en" ? "Partly filled" : "일부만 반영");
    }

    IND.forEach(function (ind) {
      var has = isNum(state.values[ind.id]);
      var s = has ? indScore(ind, state.values[ind.id]) : 0;
      var pts = s * ind.w / 100;
      setText("pts-" + ind.id, has ? pts.toFixed(1) + " / " + ind.w + " pts" : "excluded");
      var bar = $("bar-" + ind.id);
      if (bar) bar.style.width = s.toFixed(1) + "%";
      var box = document.querySelector('.pk-ind[data-ind="' + ind.id + '"]');
      if (box) box.classList.toggle("is-empty", !has);
      if (!ind.auto) {
        var tagEl = document.querySelector('[data-tag="' + ind.id + '"]');
        if (tagEl) {
          tagEl.textContent = has ? "Entered" : "Not set · excluded";
          tagEl.className = "pk-tag" + (has ? "" : " pk-tag-empty");
        }
      }
    });
    updateBadge();
  }

  function renderRefTable() {
    var body = $("pkRefBody");
    if (!body) return;
    var html = "";
    IND.forEach(function (ind) {
      var v = state.values[ind.id];
      html += "<tr><td>" + ind.name + "</td>";
      ind.peaks.forEach(function (p) {
        html += '<td class="muted">' + formatInd(ind, p) + "</td>";
      });
      html += "<td>" + (isNum(v) ? "<strong>" + formatInd(ind, v) + "</strong>" : '<span class="muted">not set</span>') + "</td></tr>";
    });
    body.innerHTML = html;

    REF.forEach(function (r) {
      var s = totalScore(r.values);
      var txt = s === null ? "—" : s.toFixed(0);
      var id = "pkRefScore" + r.label.slice(0, 4);
      setText(id, txt);
      setText("pkRef" + r.label.slice(0, 4), txt);
    });
  }

  function formatInd(ind, v) {
    if (!isNum(v)) return "—";
    if (ind.id === "funding") return v.toFixed(2) + "%";
    if (ind.id === "fng") return String(Math.round(v));
    if (ind.id === "ma") return v.toFixed(1) + "×";
    return Number(v).toFixed(ind.dec) + (ind.unit === "%" ? "%" : "");
  }

  /* ---------- automatic fetching ---------- */
  function koreanFng(cls) {
    return cls || "";
  }

  function setTag(id, text, cls) {
    var tag = document.querySelector('[data-tag="' + id + '"]');
    if (!tag) return;
    tag.textContent = text;
    tag.className = "pk-tag" + (cls ? " " + cls : "");
  }

  function applyAuto(id, value, note) {
    state.autoValues[id] = value;
    state.liveAuto[id] = true;
    var btn = $("auto-" + id);
    if (btn) btn.textContent = "Auto " + formatInd(findInd(id), value);
    if (!state.manual[id]) {
      var inp = $("ind-" + id), rng = $("rng-" + id);
      var ind = findInd(id);
      if (inp) inp.value = value;
      if (rng) rng.value = clamp(value, ind.min, ind.max);
      state.values[id] = value;
      recalcScore();
    }
    var hint = $("hint-" + id);
    if (hint && note) hint.textContent = note;
    setTag(id, "Auto", "pk-tag-auto");
    renderRefTable();
    updateBadge();
  }

  function findInd(id) {
    for (var i = 0; i < IND.length; i++) if (IND[i].id === id) return IND[i];
    return null;
  }

  function updateBadge() {
    var autoOk = 0;
    ["ma", "fng"].forEach(function (id) {
      if (isNum(state.values[id])) autoOk++;
    });
    var total = providedCount();
    var manual = total - autoOk;
    setText("pkSourceBadge", "Auto " + autoOk + " · entered " + manual + " · not set " + (IND.length - total));
  }

  function loadFng() {
    if (!window.fetch) return;
    var ctrl = new AbortController();
    var timer = setTimeout(function () { ctrl.abort(); }, 9000);
    fetch("https://api.alternative.me/fng/?limit=1", { signal: ctrl.signal, cache: "no-store" })
      .then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
      .then(function (j) {
        var d = j && j.data && j.data[0];
        if (!d) throw new Error("no data");
        var v = parseFloat(d.value);
        if (!isFinite(v)) throw new Error("bad value");
        var at = new Date(parseInt(d.timestamp, 10) * 1000);
        state.fng = { value: v, label: d.value_classification, at: at };
        applyAuto("fng", v, "Auto · " + v + " (" + koreanFng(d.value_classification) + ") · " +
          (at.getMonth() + 1) + "/" + at.getDate());
      })
      .catch(function () {
        state.autoValues.fng = FNG_FALLBACK;
        state.values.fng = state.manual.fng ? state.values.fng : FNG_FALLBACK;
        var inp = $("ind-fng");
        if (inp && !state.manual.fng) { inp.value = FNG_FALLBACK; var r = $("rng-fng"); if (r) r.value = FNG_FALLBACK; }
        var hint = $("hint-fng");
        if (hint) hint.textContent = "Auto-synced · reference value 5 (2026.12.09)";
        state.liveAuto.fng = false;
        setTag("fng", "Reference", "");
        recalcScore();
        updateBadge();
      })
      .finally(function () { clearTimeout(timer); });
  }

  function readMaCache() {
    try {
      var raw = localStorage.getItem(STORE_MA);
      var o = raw ? JSON.parse(raw) : null;
      if (!o || !isNum(o.ma) || !o.at) return null;
      if (Date.now() - o.at > MA_TTL) return null;
      return o;
    } catch (e) { return null; }
  }
  function writeMaCache(ma) {
    try { localStorage.setItem(STORE_MA, JSON.stringify({ ma: ma, at: Date.now() })); } catch (e) {}
  }

  /* Fetch Coinbase daily candles (300 max) in five windows to build the 200-week MA.
     One window at a time, 120ms apart, to stay light on the public API. */
  function loadMa() {
    if (!window.fetch) { applyMa(MA_FALLBACK, "Reference data synced", false); return; }
    var cached = readMaCache();
    if (cached) {
      applyMa(cached.ma, "computed (cached)", true);
      return;
    }
    var day = 86400000;
    var now = Date.now();
    var wins = [];
    for (var i = 0; i < 5; i++) {
      var end = now - i * 300 * day;
      wins.push([end - 299 * day, end]);
    }
    var map = {};
    var idx = 0;

    function next() {
      if (idx >= wins.length) return Promise.resolve();
      var w = wins[idx++];
      return fetchCandles(w[0], w[1])
        .then(function (arr) {
          if (arr && arr.length) {
            arr.forEach(function (row) {
              if (row && row.length >= 5 && isNum(row[4])) map[row[0]] = row[4];
            });
          }
        })
        .catch(function () { /* one failed window still leaves the rest to compute with */ })
        .then(function () {
          return new Promise(function (r) { setTimeout(r, 120); }).then(next);
        });
    }

    next().then(function () {
      try {
        var keys = Object.keys(map).map(Number).sort(function (a, b) { return a - b; });
        if (keys.length < 1300) throw new Error("not enough daily candles " + keys.length);
        /* take every 7th close and average the last 200 = 200-week MA */
        var closes = keys.map(function (k) { return map[k]; });
        var weekly = [];
        for (var j = closes.length - 1; j >= 0; j -= 7) weekly.push(closes[j]);
        weekly.reverse();
        var last200 = weekly.slice(-200);
        if (last200.length < 200) throw new Error("not enough weekly candles " + last200.length);
        var sum = 0;
        last200.forEach(function (v) { sum += v; });
        var ma = sum / last200.length;
        writeMaCache(ma);
        applyMa(ma, "computed from Coinbase daily candles", true);
      } catch (e) {
        applyMa(MA_FALLBACK, "Reference data synced", false);
      }
    });
  }

  function fetchCandles(start, end) {
    var ctrl = new AbortController();
    var timer = setTimeout(function () { ctrl.abort(); }, 9000);
    var url = "https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=86400" +
      "&start=" + encodeURIComponent(new Date(start).toISOString()) +
      "&end=" + encodeURIComponent(new Date(end).toISOString());
    return fetch(url, { signal: ctrl.signal, headers: { accept: "application/json" }, cache: "no-store" })
      .then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
      .finally(function () { clearTimeout(timer); });
  }

  function applyMa(ma, how, isAuto) {
    state.ma = ma;
    state.maStatus = how;
    if (typeof isAuto === "boolean") state.liveAuto.ma = isAuto;
    var multiple = state.usd / ma;
    var ind = findInd("ma");
    state.autoValues.ma = round(multiple, 2);
    if (!state.manual.ma) {
      var inp = $("ind-ma"), rng = $("rng-ma");
      var v = round(multiple, 2);
      if (inp) inp.value = v;
      if (rng) rng.value = clamp(v, ind.min, ind.max);
      state.values.ma = v;
      recalcScore();
    }
    var btn = $("auto-ma");
    if (btn) btn.textContent = "Auto " + round(multiple, 2) + "×";
    var hint = $("hint-ma");
    if (hint) {
      hint.textContent = "200-week MA " + usd(ma) + " · " + how + " · 3× or more = overheated";
    }
    setTag("ma", state.liveAuto.ma ? "Auto" : "Reference", state.liveAuto.ma ? "pk-tag-auto" : "");
    updateBadge();
    renderRefTable();
  }

  /* ---------- price updates ---------- */
  function updatePrice() {
    var u = state.usd;
    setText("pkPriceUsd", usd(u));
    if (LANG === "en") {
      var dd = (D && D.state && D.state.data) || {};
      setText("pkPriceKrw", "24h range " + usd(dd.low24h) + " – " + usd(dd.high24h));
    } else {
      setText("pkPriceKrw", krw(state.krw) + " · 1달러 " + Math.round(state.fx) + "원");
      setText("fxHint", Math.round(state.fx).toLocaleString("ko-KR"));
    }
    if (window.FX && window.FX.paint) window.FX.paint("fxSource");

    var gap = (u / ATH.usd - 1) * 100;
    var gapEl = $("pkAthGap");
    if (gapEl) {
      gapEl.textContent = gap.toFixed(1) + "%";
      gapEl.className = "pk-now-value " + signClass(gap);
    }
    setText("pkRecover", pct((ATH.usd / u - 1) * 100, 1));

    var days = Math.floor((Date.now() - new Date(ATH.date + "T00:00:00Z").getTime()) / 86400000);
    setText("pkSinceAth", String(days));

    if (state.ma) applyMa(state.ma, state.maStatus);
    calcMultiple();
    renderFib();
    calcExit();
  }

  function onData(st) {
    var d = st.data || {};
    if (isNum(d.usd)) state.usd = d.usd;
    if (isNum(d.krw)) state.krw = d.krw;
    var f = window.FX ? window.FX.get() : null;
    state.fx = (f && f.rate) || (isNum(d.usdKrw) && d.usdKrw > 0 ? d.usdKrw : (state.krw && state.usd ? state.krw / state.usd : FX_FALLBACK));

    var dot = document.querySelector("#pkStatus .dot");
    var txt = $("pkStatusText");
    var si = D && D.statusInfo ? D.statusInfo(st, LANG) : null;
    if (dot) dot.className = si && si.live ? "dot" : "dot stale";
    if (txt && si) txt.textContent = si.text;

    updatePrice();
  }

  /* ---------- 2. cycle multiple ---------- */
  function calcMultiple() {
    var low = num($("multLow").value, CYCLE_LOW);
    var mult = num($("multValue").value, 3);
    if (mult < 1) mult = 1;
    var target = low * mult;
    var upside = (target / state.usd - 1) * 100;
    var progress = state.usd / target * 100;

    setText("multTargetUsd", usd(target));
    setText("multTargetKrw", mult.toFixed(1) + "× the cycle low");
    setText("multOutValue", mult.toFixed(1) + "×");
    setText("multUpside", pct(upside, 1));
    setText("multGap", usd(Math.max(0, target - state.usd)));
    setText("multProgress", progress.toFixed(1) + "%");
    setText("multLowCell", usd(low));
    setText("multUseCycleLow", "This cycle low (" + usd(CYCLE_LOW) + ")");

    setText("pkProgress", progress.toFixed(1) + "%");
    setText("pkTargetText", "Target " + usd(target) + " · upside " + pct(upside, 0));
    var fill = $("pkProgressFill");
    if (fill) fill.style.width = clamp(progress, 0, 100).toFixed(1) + "%";

    var title, desc, cls;
    if (mult < 2.5) {
      title = "Conservative scenario";
      desc = mult.toFixed(1) + "× the low — far below historical multiples (8× to 567×).";
      cls = "";
    } else if (mult <= 3.5) {
      title = "Base scenario";
      desc = mult.toFixed(1) + "× the low — half or less of the 8.1× multiple of the last cycle.";
      cls = "";
    } else {
      title = "Bull scenario";
      desc = mult.toFixed(1) + "× the low — an assumption that breaks the shrinking-multiple trend.";
      cls = "is-no";
    }
    setText("multBannerTitle", title);
    setText("multBannerDesc", desc);
    var banner = $("multBanner");
    if (banner) banner.className = "goal-banner mt-2 " + cls;

    document.querySelectorAll(".pk-preset").forEach(function (b) {
      var on_ = Math.abs(parseFloat(b.getAttribute("data-mult")) - mult) < 0.001;
      b.classList.toggle("is-active", on_);
      b.setAttribute("aria-pressed", on_ ? "true" : "false");
    });
  }

  /* ---------- 3. Fibonacci extension ---------- */
  function fibLevels() {
    var wide = (document.querySelector('input[name="fibSet"]:checked') || {}).value === "wide";
    return wide ? [1.272, 1.414, 1.618, 2, 2.618, 3, 4.236] : [1.272, 1.414, 1.618, 2, 2.618];
  }

  function renderFib() {
    var host = $("fibRows");
    if (!host) return;
    var peak = num($("fibPeak").value, ATH.usd);
    var low = num($("fibLow").value, CYCLE_LOW);
    if (peak <= low) {
      host.innerHTML = '<p class="small muted">The high must be greater than the low. Please check the values.</p>';
      setText("fibNote", "");
      return;
    }
    var range = peak - low;
    var levels = fibLevels();
    var maxLvl = levels[levels.length - 1];
    var html = "";
    levels.forEach(function (lvl) {
      var price = low + range * lvl;
      var up = (price / state.usd - 1) * 100;
      var width = clamp(price / (low + range * maxLvl) * 100, 6, 100);
      var golden = Math.abs(lvl - 1.618) < 0.001;
      html +=
        '<div class="fib-row' + (golden ? " is-golden" : "") + '">' +
          '<span class="lvl' + (golden ? " is-golden" : "") + '">' + lvl + "×" +
            "<small>" + pct(up, 1) + "</small></span>" +
          '<span class="bar" style="width:' + width.toFixed(1) + '%"></span>' +
          '<span class="price">' + usd(price) +
            "<small>" + pct(up, 1) + "</small>" +
          "</span>" +
        "</div>";
    });
    host.innerHTML = html;
    var goldenPrice = low + range * 1.618;
    setText("fibNote", "The 1.618 (golden ratio) level is " + usd(goldenPrice) +
      ". Extension targets are reference levels when a trend continues; they are not guaranteed to be reached.");
  }

  /* ---------- 4. overheating checklist ---------- */
  var CHECK_ITEMS = [
    { id: "pi", title: "Pi Cycle Top signal (111DMA > 350DMA×2)", desc: "The 111-day average crosses above 2× the 350-day average. It fired before the 2013, 2017 and 2021 tops — and never fired in 2025." },
    { id: "mvrv", title: "MVRV Z-Score at 7 or above", desc: "Market cap far above realized cap. Roughly 9 in Dec 2017 and 7 in Nov 2021." },
    { id: "puell", title: "Puell Multiple at 4 or above", desc: "Daily miner revenue above 4× its one-year average — a zone where miners tend to sell heavily." },
    { id: "ma200w", title: "3× or more above the 200-week MA", desc: "Price stretched 3× from the long-term trend. About 15× at the 2017 peak, 3.8× at the 2021 peak and 2.3× at the 2025 peak (weekly closes)." },
    { id: "fng", title: "Fear & Greed Index at 80 or above", desc: "Extreme greed — new buyers pile in and communities get euphoric." },
    { id: "funding", title: "Funding at 0.05% per 8h or above", desc: "Longs are crowded. Annualised 50%+ for several days raises the risk of a liquidation cascade." },
    { id: "halving", title: "12–18 months after the halving", desc: "The Apr 2024 halving pointed to Apr–Oct 2025. The actual peak came on 6 Oct 2025, 17.6 months later." },
    { id: "attention", title: "Mainstream attention spikes", desc: "Top finance app ranking, record search volume, a surge in new wallets — first-time buyers arriving at once." }
  ];

  var checkState = loadCheck();

  function loadCheck() {
    try {
      var raw = localStorage.getItem(STORE_CHECK);
      var o = raw ? JSON.parse(raw) : null;
      return o && typeof o === "object" ? o : {};
    } catch (e) { return {}; }
  }
  function saveCheck() {
    try { localStorage.setItem(STORE_CHECK, JSON.stringify(checkState)); } catch (e) {}
  }
  function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function buildChecklist() {
    var host = $("pkChecklist");
    if (!host) return;
    var html = "";
    CHECK_ITEMS.forEach(function (item) {
      var st = checkState[item.id] || {};
      html += '<div class="check-item' + (st.done ? " is-done" : "") + '" data-item="' + item.id + '">' +
        '<label class="check-head">' +
          '<input type="checkbox" data-check="' + item.id + '"' + (st.done ? " checked" : "") + ">" +
          "<span><span class=\"check-title\">" + item.title + "</span>" +
          '<span class="check-desc">' + item.desc + "</span></span>" +
        "</label>" +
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
      var item = e.target.closest(".check-item");
      if (item) item.classList.toggle("is-done", e.target.checked);
      saveCheck();
      updateCheckScore();
    });
    host.addEventListener("input", function (e) {
      var id = e.target.getAttribute("data-memo");
      if (!id) return;
      checkState[id] = checkState[id] || {};
      checkState[id].memo = e.target.value;
      saveCheck();
    });

    updateCheckScore();
  }

  function updateCheckScore() {
    var done = 0;
    CHECK_ITEMS.forEach(function (i) { if (checkState[i.id] && checkState[i.id].done) done++; });
    var total = CHECK_ITEMS.length;
    var p = Math.round(done / total * 100);
    setText("pkCheckScore", done + " / " + total);
    var ring = $("pkRing");
    if (ring) ring.style.setProperty("--p", p);
    var msg;
    if (done === 0) msg = "Nothing checked yet. Work through the indicators one at a time.";
    else if (done <= 2) msg = "Few conditions met — closer to accumulation than overheating.";
    else if (done <= 4) msg = "Some signals are on. Time to review your staged selling plan.";
    else if (done <= 6) msg = "A combination often seen near past tops. Decide what to do with the rest of your position.";
    else msg = "Very close to the combination seen at past peaks — though no indicator set guarantees the future.";
    setText("pkCheckVerdict", msg);
  }

  /* ---------- 5. staged exits ---------- */
  function calcExit() {
    var qty = num($("exitQty").value, 1);
    if (qty < 0) qty = 0;
    var rows = [
      { no: "T1", price: num($("exitP1").value, 0), w: num($("exitW1").value, 0) },
      { no: "T2", price: num($("exitP2").value, 0), w: num($("exitW2").value, 0) },
      { no: "T3", price: num($("exitP3").value, 0), w: num($("exitW3").value, 0) }
    ];
    var sumW = rows.reduce(function (a, r) { return a + Math.max(0, r.w); }, 0);
    var remaining = qty;
    var over = false;
    var calc = [];

    rows.forEach(function (r) {
      var want = qty * Math.max(0, r.w) / 100;
      var sold = Math.min(want, remaining);
      if (want > remaining + 1e-9) over = true;
      remaining = Math.max(0, remaining - sold);
      calc.push({ no: r.no, price: r.price, sold: sold, got: sold * Math.max(0, r.price) });
    });

    var totalUsd = 0, soldQty = 0;
    calc.forEach(function (c) { totalUsd += c.got; soldQty += c.sold; });

    var body = "";
    calc.forEach(function (c) {
      var share = totalUsd > 0 ? c.got / totalUsd * 100 : 0;
      body += "<tr>" +
        "<td>" + c.no + "</td>" +
        "<td>" + usd(c.price) + "</td>" +
        "<td>" + c.sold.toFixed(4) + " BTC</td>" +
        "<td>" + usd(c.got) + "</td>" +
        "<td>" + (c.sold > 0 ? share.toFixed(1) + "%" : "—") + "</td>" +
        "</tr>";
    });

    var host = $("exitRows");
    if (host) host.innerHTML = body;

    var avg = soldQty > 0 ? totalUsd / soldQty : 0;
    var remainValue = remaining * state.usd;
    var vsNow = totalUsd + remainValue - qty * state.usd;

    setText("exitTotalUsd", usd(totalUsd));
    setText("exitTotalKrw", soldQty > 0 ? "avg " + usd(avg) : "—");
    setText("exitAvg", soldQty > 0 ? usd(avg) : "—");
    setText("exitQtyOut", soldQty.toFixed(4) + " / " + remaining.toFixed(4) + " BTC");
    setText("exitRemainValue", usd(remainValue));
    setText("exitVsNow", (vsNow >= 0 ? "+" : "−") + usd(Math.abs(vsNow)));

    var note = $("exitWeightNote");
    if (note) {
      note.innerHTML = "The three weights add up to <strong>" + sumW.toFixed(0) + "%</strong>. " +
        (sumW < 100 ? "The remaining " + (100 - sumW).toFixed(0) + "% stays invested." :
         sumW > 100 ? "Above 100% — this sells more than you hold." : "This sells the whole position.");
    }

    setText("exitBannerTitle", soldQty > 0
      ? "Sell " + (soldQty / (qty || 1) * 100).toFixed(0) + "% at an average of " + usd(avg)
      : "Enter targets and weights");
    setText("exitBannerDesc", over || sumW > 100
      ? "The weights exceed 100%; the excess was capped at your remaining quantity."
      : "Assumes every target is hit. If they are not, actual proceeds will be lower.");
    var banner = $("exitBanner");
    if (banner) banner.className = "goal-banner mt-2 " + (over || sumW > 100 ? "is-no" : "");
  }

  /* ---------- wiring ---------- */
  function wire() {    ["multLow", "multValue"].forEach(function (id) {
      on($(id), "input", function () { calcMultiple(); saveStore(); });
    });
    document.querySelectorAll(".pk-preset").forEach(function (b) {
      on(b, "click", function () {
        $("multValue").value = b.getAttribute("data-mult");
        calcMultiple();
        saveStore();
      });
    });
    on($("multUseCycleLow"), "click", function () {
      $("multLow").value = CYCLE_LOW;
      calcMultiple();
      saveStore();
    });
    on($("multUseNow"), "click", function () {
      $("multLow").value = Math.round(state.usd);
      calcMultiple();
      saveStore();
    });

    ["fibPeak", "fibLow"].forEach(function (id) {
      on($(id), "input", function () { renderFib(); saveStore(); });
    });
    document.querySelectorAll('input[name="fibSet"]').forEach(function (r) {
      on(r, "change", function () { renderFib(); saveStore(); });
    });
    on($("fibUseCycle"), "click", function () {
      $("fibPeak").value = ATH.usd;
      $("fibLow").value = CYCLE_LOW;
      renderFib();
      saveStore();
    });
    on($("fibReset"), "click", function () {
      $("fibPeak").value = ATH.usd;
      $("fibLow").value = CYCLE_LOW;
      document.querySelector('input[name="fibSet"][value="main"]').checked = true;
      renderFib();
      saveStore();
    });

    var qty = $("exitQty"), qtyRange = $("exitQtyRange");
    on(qty, "input", function () {
      if (qtyRange) qtyRange.value = clamp(num(qty.value, 1), 0.01, 10);
      calcExit();
      saveStore();
    });
    on(qtyRange, "input", function () {
      qty.value = qtyRange.value;
      calcExit();
      saveStore();
    });
    ["exitP1", "exitP2", "exitP3", "exitW1", "exitW2", "exitW3"].forEach(function (id) {
      on($(id), "input", function () { calcExit(); saveStore(); });
    });
    on($("exitFillFib"), "click", function () {
      var peak = num($("fibPeak").value, ATH.usd);
      var low = num($("fibLow").value, CYCLE_LOW);
      if (peak <= low) return;
      var range = peak - low;
      $("exitP1").value = Math.round(low + range * 1.618);
      $("exitP2").value = Math.round(low + range * 2);
      $("exitP3").value = Math.round(low + range * 2.618);
      calcExit();
      saveStore();
    });
    on($("exitReset"), "click", function () {
      $("exitQty").value = 1;
      if ($("exitQtyRange")) $("exitQtyRange").value = 1;
      $("exitP1").value = 150000;
      $("exitP2").value = 180000;
      $("exitP3").value = 220000;
      $("exitW1").value = 30;
      $("exitW2").value = 30;
      $("exitW3").value = 30;
      calcExit();
      saveStore();
    });

    on($("pkCheckReset"), "click", function () {
      if (!window.confirm("Clear all checkmarks and notes? (Stored only in this browser.)")) return;
      checkState = {};
      saveCheck();
      buildChecklist();
    });
  }

  /* ---------- GA4 events (계산 실행 → 결과 확인) ---------- */
  var evTimer = null, evLast = 0;
  function fireCalc(name) {
    var now = Date.now();
    if (now - evLast > 1200) {
      evLast = now;
      try {
        document.dispatchEvent(new CustomEvent("bc:calc", {
          detail: { tool: "peak", calculator: name || "overheat", action: "submit" }
        }));
      } catch (e) { /* old browsers */ }
    }
    if (evTimer) clearTimeout(evTimer);
    evTimer = setTimeout(function () {
      try {
        document.dispatchEvent(new CustomEvent("bc:calc", {
          detail: { tool: "peak", calculator: name || "overheat", action: "result" }
        }));
      } catch (e) { /* old browsers */ }
    }, 1800);
  }

  /* 사용자가 값을 바꿨을 때만 계산 실행으로 센다(첫 렌더는 제외). */
  function calcKindFor(id) {
    if (!id) return null;
    if (id.indexOf("ind-") === 0 || id.indexOf("rng-") === 0) return "overheat";
    if (id.indexOf("exit") === 0) return "staged-exit";
    if (id.indexOf("mult") === 0) return "cycle-multiple";
    if (id.indexOf("fib") === 0) return "fibonacci-extension";
    return null;
  }
  document.addEventListener("input", function (e) {
    var kind = calcKindFor(e.target && e.target.id);
    if (kind) fireCalc(kind);
  });
  document.addEventListener("click", function (e) {
    var el = e.target;
    if (!el || !el.id) return;
    if (el.id === "multUseCycleLow" || el.id === "multUseNow" || el.id === "fibUseCycle" || el.id === "fibReset" || el.id === "exitFillFib" || el.id === "exitReset") {
      fireCalc("peak-tools");
    }
    if (el.className && String(el.className).indexOf("pk-preset") !== -1) fireCalc("cycle-multiple");
  });

  /* ---------- start ---------- */
  IND.forEach(function (ind) { if (!ind.auto) delete state.values[ind.id]; });
  restoreStore();
  /* auto indicators start from the last confirmed snapshot (2026-12-09) and are overwritten once the fetch returns. */
  if (!isNum(state.values.fng)) { state.values.fng = FNG_FALLBACK; state.autoValues.fng = FNG_FALLBACK; }
  if (!isNum(state.values.ma)) {
    state.values.ma = round(state.usd / MA_FALLBACK, 2);
    state.autoValues.ma = state.values.ma;
  }
  buildIndicators();
  renderRefTable();
  recalcScore();
  buildChecklist();
  wire();
  updatePrice();

  if (D && D.on) D.on(onData);
  if (D && D.load) D.load();
  loadFng();
  loadMa();
})();
