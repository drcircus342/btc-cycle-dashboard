/* ==========================================================================
   peak.js — Bitcoin peak dashboard
   1) Seven overheat indicators → weighted overheat score (0~100) and band
      · Fear & Greed: fetched from the public alternative.me API
      · 200W MA multiple, MVRV Z-Score, Pi Cycle ratio, NUPL, Puell: site data
        (assets/data/cycle-metrics.json — CoinMetrics daily closes / realised cap, blockchain.info miner revenue) applied automatically
      · Funding: OKX public API, live on load (falls back to the stored value)
      · indicators left empty are excluded; remaining weights are rescaled to 100
   2) cycle multiple simulator
   3) Fibonacci extension targets
   4) 분할 익절 시뮬레이터
   No external libraries.
   ========================================================================== */
(function () {
  "use strict";

  var D = window.BTCData;

  var ATH = { usd: 126080, date: "2025-10-06" };
  var CYCLE_LOW = 40832;
  var LANG = "en";
  /* 환율은 fx.js의 공유 캐시를 쓴다(메인·알트코인 페이지와 같은 값이 보이도록). */
  var FX_FALLBACK = window.FX ? window.FX.FALLBACK.rate : 1326;
  var MA_FALLBACK = 68467;          // 200-week MA from Coinbase daily candles (weekly closes), as of 2026-12-09
  var FNG_FALLBACK = 5;             // 2026-12-09 18:13 KST alternative.me
  var MVZ_FALLBACK = -0.14;         // 2026-12-10 cycle-metrics.json (MVRV Z-Score)
  var PI_RATIO_FALLBACK = 0.51;     // 2026-12-10 Pi spread -49.0% → 111-day ÷ (350-day × 2)
  var PUELL_FALLBACK = 0.60;        // 2026-12-08 blockchain.info miner revenue ÷ prior 365-day mean
  var NUPL_FALLBACK = -0.09;        // 2026-12-10 1 − 1/MVRV (MVRV 0.916)
  var FUNDING_FALLBACK = -0.0064;   // 2026-12-12 08:00 UTC OKX BTC-USDT-SWAP 8h funding

  var STORE = "btcycle.peak.v1";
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
      min: -1.5, max: 9, step: 0.01, dec: 2,
      def: 0,
      auto: true,
      score: function (v) { return clamp((v + 1) / 8 * 100, 0, 100); },
      guide: "Por debajo de 0 infravalorado · 2-3 considerar venta por etapas · 3+ sobrecalentado",
      src: '<a href="guides/">Cómo funciona</a> · <a href="https://www.bitcoinmagazinepro.com/charts/mvrv-zscore/" target="_blank" rel="noopener noreferrer">Comprobar valor</a>',
      peaks: [9.5, 7.4, 3.9]
    },
    {
      id: "puell",
      name: "Puell Multiple",
      unit: "×",
      w: 14,
      min: 0.2, max: 6, step: 0.01, dec: 2,
      def: 0.8,
      auto: true,
      score: function (v) { return clamp((v - 0.4) / 4.1 * 100, 0, 100); },
      guide: "0.5 o menos capitulación · 4+ sobrecalentado",
      src: '<a href="guides/">Cómo funciona</a> · <a href="https://www.bitcoinmagazinepro.com/charts/puell-multiple/" target="_blank" rel="noopener noreferrer">Comprobar valor</a>',
      peaks: [5.9, 4.3, 2.4]
    },
    {
      id: "pi",
      name: "Ratio del Pi Cycle Top",
      unit: "",
      w: 14,
      min: 0.2, max: 1.2, step: 0.01, dec: 2,
      def: 0.45,
      auto: true,
      score: function (v) { return clamp((v - 0.4) / 0.6 * 100, 0, 100); },
      guide: "111 días ÷ (350 días × 2) · 1.0 o más = señal",
      src: '<a href="guides/">Cómo funciona</a> · <a href="https://www.bitcoinmagazinepro.com/charts/pi-cycle-top-indicator/" target="_blank" rel="noopener noreferrer">Comprobar valor</a>',
      peaks: [1.08, 1.05, 0.95]
    },
    {
      id: "ma",
      name: "Precio frente a la MM de 200 semanas",
      unit: "×",
      w: 14,
      min: 0.3, max: 6, step: 0.05, dec: 2,
      def: 0.7,
      auto: true,
      score: function (v) { return clamp((v - 0.5) / 4 * 100, 0, 100); },
      guide: "Precio ÷ media móvil de 200 semanas · 3× o más = sobrecalentado",
      src: '<a href="guides/200-week-moving-average.html">Cómo funciona</a>',
      peaks: [15.2, 3.8, 2.31]
    },
    {
      id: "fng",
      name: "Índice de Miedo y Codicia",
      unit: "",
      w: 12,
      min: 0, max: 100, step: 1, dec: 0,
      def: FNG_FALLBACK,
      auto: true,
      score: function (v) { return clamp((v - 10) / 80 * 100, 0, 100); },
      guide: "0-100 · 80+ codicia extrema",
      src: '<a href="guides/">Cómo funciona</a> · <a href="https://alternative.me/crypto/fear-and-greed-index/" target="_blank" rel="noopener noreferrer">Comprobar valor</a>',
      peaks: [null, 84, 74]
    },
    {
      id: "nupl",
      name: "NUPL (beneficio de largo plazo)",
      unit: "",
      w: 14,
      min: -0.5, max: 1, step: 0.01, dec: 3,
      def: 0.05,
      auto: true,
      score: function (v) { return clamp((v + 0.2) / 1.1 * 100, 0, 100); },
      guide: "0 o menos capitulación · 0.75+ sobrecalentado (el LTH-SOPR suele coincidir)",
      src: '<a href="https://www.bitcoinmagazinepro.com/charts/relative-unrealized-profit--loss/" target="_blank" rel="noopener noreferrer">Comprobar valor</a>',
      peaks: [0.92, 0.83, 0.65]
    },
    {
      id: "funding",
      name: "Financiación de futuros (8 h)",
      unit: "%",
      w: 12,
      min: -0.05, max: 0.2, step: 0.001, dec: 4,
      def: 0.01,
      auto: true,
      score: function (v) { return clamp((v + 0.02) / 0.1 * 100, 0, 100); },
      guide: "0.05%+ significa sobrecalentamiento de largos · ~50% anualizado",
      src: '<a href="https://www.coinglass.com/FundingRate" target="_blank" rel="noopener noreferrer">Comprobar valor</a>',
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
    { max: 25, cls: "is-1", name: "Suelo / acumulación", desc: "Casi ninguna señal de sobrecalentamiento. Esto se parece más a un debate de suelo que de techo." },
    { max: 45, cls: "is-2", name: "Neutral / avanzando", desc: "Algunos indicadores se están calentando. Es pronto para llamarlo señal de techo." },
    { max: 65, cls: "is-3", name: "Empieza el sobrecalentamiento", desc: "Se está formando una combinación sobrecalentada. Es momento de revisar tu plan de venta por etapas." },
    { max: 101, cls: "is-4", name: "Zona de aviso de techo", desc: "Similar a las combinaciones sobrecalentadas de techos pasados, pero no una confirmación de techo." }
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
        ? (has ? (state.liveAuto[ind.id] ? "Auto" : "Referencia") : "Auto")
        : (has ? "Introducido" : "Sin definir · excluido");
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
                'value="' + (has ? v : "") + '" placeholder="' + (ind.auto ? "auto" : "sin definir") + '" ' +
                'aria-label="' + ind.name + ' value">' +
              (ind.unit ? '<span class="unit">' + ind.unit + '</span>' : "") +
            '</div>' +
          '</div>' +
          '<div class="pk-ind-range">' +
            '<input type="range" id="rng-' + ind.id + '" min="' + ind.min + '" max="' + ind.max + '" step="' + ind.step + '" value="' + (has ? v : ind.min) + '" aria-label="' + ind.name + ' adjust">' +
            '<span class="pk-ind-pts" id="pts-' + ind.id + '">' + (has ? "0 / " + ind.w + " pts" : "excluido") + '</span>' +
          '</div>' +
          '<div class="pk-ind-track-row">' +
            '<span class="pk-ind-tr-label">Contribution</span>' +
            '<div class="pk-ind-track"><i id="bar-' + ind.id + '" style="width:0%"></i></div>' +
          '</div>' +
          '<div class="pk-ind-foot">' +
            '<span id="hint-' + ind.id + '">' + ind.guide + '</span>' +
            '<span class="pk-ind-src">' + ind.src +
              (ind.auto ? ' · <button class="pk-auto-btn" type="button" id="auto-' + ind.id + '">Usar auto</button>' : "") +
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
          if (ind.auto) setTag(ind.id, "Sin definir · excluido", "pk-tag-empty");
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
        if (ind.auto) setTag(ind.id, "Manual", "");
        recalcScore();
        renderRefTable();
        saveStore();
      });
      on(rng, "input", function () {
        var v = parseFloat(rng.value);
        inp.value = v;
        state.values[ind.id] = v;
        state.manual[ind.id] = true;
        if (ind.auto) setTag(ind.id, "Manual", "");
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
        setTag(ind.id, state.liveAuto[ind.id] ? "Auto" : "Referencia", state.liveAuto[ind.id] ? "pk-tag-auto" : "");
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

    /* Below four filled indicators, hide the number and show guidance instead. */
    var lowCov = n < 4;
    var card = $("pkScore") ? $("pkScore").closest(".pk-score-card") : null;
    if (card) card.classList.toggle("is-lowcov", lowCov);
    var minEl = $("pkScoreMin");
    if (minEl) minEl.hidden = !lowCov;
    if (lowCov) setText("pkScoreMinN", LANG === "en" ? n + "/" + IND.length + " metrics" : n + "/" + IND.length + " metrics");

    setText("pkCoverage", LANG === "en"
      ? "Usando " + n + "/" + IND.length + " · " + (IND.length - n) + ", sin definir, excluido"
      : "반영 " + n + "/" + IND.length + "종 · 미입력 " + (IND.length - n) + "종은 계산 제외");

    /* 일부 지표만 넣은 점수는 7개 모두 반영한 과거 고점 점수와 직접 비교할 수 없다. */
    var warn = $("pkCoverageWarn");
    if (warn) {
      var full = n >= IND.length;
      warn.hidden = full;
      warn.className = "pk-coverage-warn " + (n <= 3 ? "is-strong" : "");
      if (!full) {
        warn.textContent = LANG === "en"
          ? "Parcial: " + n + "/" + IND.length + " métricas: no comparable directamente con los techos históricos de 7 métricas"
          : n + "/" + IND.length + " 지표 반영 — 과거 7개 지표 점수와 직접 비교 불가";
      }
    }
    var warnBadge = $("pkCoverageBadge");
    if (warnBadge) {
      warnBadge.hidden = n >= IND.length;
      warnBadge.textContent = n <= 3
        ? (LANG === "en" ? "Datos parciales" : "부분 반영")
        : (LANG === "en" ? "Parcialmente rellenado" : "일부만 반영");
    }

    IND.forEach(function (ind) {
      var has = isNum(state.values[ind.id]);
      var s = has ? indScore(ind, state.values[ind.id]) : 0;
      var pts = s * ind.w / 100;
      setText("pts-" + ind.id, has ? pts.toFixed(1) + " / " + ind.w + " pts" : "excluido");
      var bar = $("bar-" + ind.id);
      if (bar) bar.style.width = s.toFixed(1) + "%";
      var box = document.querySelector('.pk-ind[data-ind="' + ind.id + '"]');
      if (box) box.classList.toggle("is-empty", !has);
      if (!ind.auto) {
        var tagEl = document.querySelector('[data-tag="' + ind.id + '"]');
        if (tagEl) {
          tagEl.textContent = has ? "Introducido" : "Sin definir · excluido";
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
    if (ind.id === "funding") return v.toFixed(4) + "%";
    if (ind.id === "fng") return String(Math.round(v));
    if (ind.id === "ma") return v.toFixed(1) + "×";
    return Number(v).toFixed(ind.dec) + (ind.unit === "%" ? "%" : "");
  }

  /* ---------- automatic fetching ---------- */
  function koreanFng(cls) {
    var map = { "Extreme Fear": "Miedo extremo", "Fear": "Miedo", "Neutral": "Neutral", "Greed": "Codicia", "Extreme Greed": "Codicia extrema" };
    return map[cls] || cls || "";
  }

  function setTag(id, text, cls) {
    var tag = document.querySelector('[data-tag="' + id + '"]');
    if (!tag) return;
    tag.textContent = text;
    tag.className = "pk-tag" + (cls ? " " + cls : "");
  }

  function applyAuto(id, value, note, isLive) {
    var ind = findInd(id);
    if (!ind) return;
    state.autoValues[id] = value;
    state.liveAuto[id] = isLive === undefined ? true : !!isLive;
    var btn = $("auto-" + id);
    if (btn) btn.textContent = "Auto " + formatInd(ind, value);
    if (!state.manual[id]) {
      var inp = $("ind-" + id), rng = $("rng-" + id);
      if (inp) inp.value = value;
      if (rng) rng.value = clamp(value, ind.min, ind.max);
      state.values[id] = value;
      recalcScore();
    }
    var hint = $("hint-" + id);
    if (hint && note) hint.textContent = note;
    setTag(id, state.manual[id] ? "Manual" : (state.liveAuto[id] ? "Auto" : "Referencia"),
      state.manual[id] ? "" : (state.liveAuto[id] ? "pk-tag-auto" : ""));
    renderRefTable();
    updateBadge();
  }

  function findInd(id) {
    for (var i = 0; i < IND.length; i++) if (IND[i].id === id) return IND[i];
    return null;
  }

  function updateBadge() {
    /* count a filled value as auto unless the user edited it, otherwise as entered */
    var autoOk = 0, manual = 0;
    IND.forEach(function (ind) {
      if (!isNum(state.values[ind.id])) return;
      if (state.manual[ind.id]) manual++; else autoOk++;
    });
    var total = autoOk + manual;
    setText("pkSourceBadge", "Auto " + autoOk + " · introducido " + manual + " · sin definir " + (IND.length - total));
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
        if (hint) hint.textContent = "Sincronizado automáticamente · valor de referencia 5 (2026.12.09)";
        state.liveAuto.fng = false;
        setTag("fng", "Referencia", "");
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

  /* The 200-week MA, MVRV Z-Score and Pi Cycle ratio use the site data
     (cycle-metrics.json, CoinMetrics daily closes / realised cap) first.
     This keeps it equal to the dashboard and bottom pages; if the 200-week MA is missing it computes from Coinbase daily candles. */
  var CYCLE_URL = "../assets/data/cycle-metrics.json";
  var OKX_URL = "https://www.okx.com/api/v5/public/funding-rate?instId=BTC-USDT-SWAP";
  var cycleDate = "";   // latest daily close date in cycle-metrics.json (YYYY-MM-DD)
  var puellDate = "";   // latest day in the blockchain.info miner-revenue series
  var fundingFromOkx = false;

  function refDateLabel() {
    return cycleDate ? cycleDate.replace(/-/g, ".") : "";
  }

  function applyMvrv(z, isLive) {
    var note;
    if (isLive) {
      note = "Auto " + Number(z).toFixed(2) + " (MVRV Z-Score)" +
        (refDateLabel() ? " · " + refDateLabel() + " cierre" : "");
    } else {
      note = "Referencia sincronizada automáticamente " + MVZ_FALLBACK + " · editable";
    }
    applyAuto("mvrv", round(z, 2), note, isLive);
  }

  function applyPi(ratio, spread, isLive) {
    var note;
    if (isLive) {
      note = "Auto " + Number(ratio).toFixed(2) +
        (isNum(spread) ? " · diferencial Pi " + spread.toFixed(1) + "%" : "") +
        (refDateLabel() ? " · " + refDateLabel() + " cierre" : "");
    } else {
      note = "Referencia sincronizada automáticamente " + PI_RATIO_FALLBACK + " · editable";
    }
    applyAuto("pi", round(ratio, 2), note, isLive);
  }

  /* Puell, NUPL and funding use the same applyAuto path.
     Once the user edits a value the automatic one stops overwriting it; the "Usar auto" button restores it. */
  function applyPuell(v, isLive) {
    var note;
    if (isLive) {
      note = "Auto " + Number(v).toFixed(2) + " (Puell) · ingresos de mineros ÷ media de los 365 días previos" +
        (puellDate ? " · " + puellDate.replace(/-/g, ".") + " datos" : "");
    } else {
      note = "Referencia sincronizada automáticamente " + PUELL_FALLBACK + " · editable";
    }
    applyAuto("puell", round(v, 2), note, isLive);
  }

  function applyNupl(v, isLive) {
    var note;
    if (isLive) {
      note = "Auto " + Number(v).toFixed(3) + " (NUPL = 1 − 1/MVRV)" +
        (refDateLabel() ? " · " + refDateLabel() + " cierre" : "");
    } else {
      note = "Referencia sincronizada automáticamente " + NUPL_FALLBACK + " · editable";
    }
    applyAuto("nupl", round(v, 3), note, isLive);
  }

  function applyFunding(v, isLive) {
    var note;
    if (isLive) {
      note = "Auto " + Number(v).toFixed(4) + "% (OKX 8 h) · " +
        (v * 3 * 365).toFixed(1) + "% anualizado";
    } else {
      note = "Referencia sincronizada automáticamente " + FUNDING_FALLBACK + "% · editable";
    }
    applyAuto("funding", round(v, 4), note, isLive);
  }

  function loadCycleMetrics() {
    if (!window.fetch) {
      applyMa(MA_FALLBACK, "Datos de referencia sincronizados", false);
      applyMvrv(MVZ_FALLBACK, false);
      applyPi(PI_RATIO_FALLBACK, null, false);
      applyPuell(PUELL_FALLBACK, false);
      applyNupl(NUPL_FALLBACK, false);
      applyFunding(FUNDING_FALLBACK, false);
      return;
    }
    fetch(CYCLE_URL, { cache: "no-store" })
      .then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
      .then(function (j) {
        var now = j && j.now;
        if (!now) throw new Error("no now");
        if (now.date) cycleDate = String(now.date);
        var ma = now.ma1400;
        if (isNum(ma) && ma > 0) {
          applyMa(ma, "calculado (CoinMetrics, 1.400 días)", true);
        } else {
          loadMaFromCoinbase();
        }
        if (isNum(now.z)) applyMvrv(now.z, true);
        else applyMvrv(MVZ_FALLBACK, false);
        if (isNum(now.piSpread)) applyPi(1 + now.piSpread / 100, now.piSpread, true);
        else applyPi(PI_RATIO_FALLBACK, null, false);
        if (now.puellDate) puellDate = String(now.puellDate);
        if (isNum(now.puell)) applyPuell(now.puell, true);
        else applyPuell(PUELL_FALLBACK, false);
        if (isNum(now.nupl)) applyNupl(now.nupl, true);
        else applyNupl(NUPL_FALLBACK, false);
        /* keep a live OKX value if that request already returned */
        if (isNum(now.fundingRatePct) && !fundingFromOkx) applyFunding(now.fundingRatePct, true);
        else if (!isNum(now.fundingRatePct) && !fundingFromOkx) applyFunding(FUNDING_FALLBACK, false);
      })
      .catch(function () {
        applyMvrv(MVZ_FALLBACK, false);
        applyPi(PI_RATIO_FALLBACK, null, false);
        applyPuell(PUELL_FALLBACK, false);
        applyNupl(NUPL_FALLBACK, false);
        if (!fundingFromOkx) applyFunding(FUNDING_FALLBACK, false);
        loadMaFromCoinbase();
      });
  }

  /* Funding comes straight from OKX: its public API allows this origin (CORS).
     If it fails, the value from cycle-metrics.json is already in place. */
  function loadFunding() {
    if (!window.fetch) return;
    var ctrl = new AbortController();
    var timer = setTimeout(function () { ctrl.abort(); }, 8000);
    fetch(OKX_URL, { signal: ctrl.signal, cache: "no-store" })
      .then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
      .then(function (j) {
        var d = j && j.data && j.data[0];
        if (!d) throw new Error("no data");
        var rate = parseFloat(d.fundingRate);
        if (!isFinite(rate)) throw new Error("bad value");
        fundingFromOkx = true;
        applyFunding(rate * 100, true);
      })
      .catch(function () {
        /* only fill the reference value when no stored value arrived */
        if (!isNum(state.values.funding)) applyFunding(FUNDING_FALLBACK, false);
      })
      .finally(function () { clearTimeout(timer); });
  }

  function loadMaFromCoinbase() {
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
        applyMa(ma, "calculado con velas diarias de Coinbase", true);
      } catch (e) {
        applyMa(MA_FALLBACK, "Datos de referencia sincronizados", false);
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
      hint.textContent = "MM de 200 semanas " + usd(ma) + " · " + how + " · 3× o más = sobrecalentado";
    }
    setTag("ma", state.liveAuto.ma ? "Auto" : "Referencia", state.liveAuto.ma ? "pk-tag-auto" : "");
    updateBadge();
    renderRefTable();
  }

  /* ---------- price updates ---------- */
  function updatePrice() {
    var u = state.usd;
    setText("pkPriceUsd", usd(u));
    if (LANG === "en") {
      var dd = (D && D.state && D.state.data) || {};
      setText("pkPriceKrw", "rango 24 h " + usd(dd.low24h) + " – " + usd(dd.high24h));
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
    setText("multTargetKrw", mult.toFixed(1) + "× el mínimo del ciclo");
    setText("multOutValue", mult.toFixed(1) + "×");
    setText("multUpside", pct(upside, 1));
    setText("multGap", usd(Math.max(0, target - state.usd)));
    setText("multProgress", progress.toFixed(1) + "%");
    setText("multLowCell", usd(low));
    setText("multUseCycleLow", "Mínimo de este ciclo (" + usd(CYCLE_LOW) + ")");

    setText("pkProgress", progress.toFixed(1) + "%");
    setText("pkTargetText", "Objetivo " + usd(target) + " · potencial " + pct(upside, 0));
    var fill = $("pkProgressFill");
    if (fill) fill.style.width = clamp(progress, 0, 100).toFixed(1) + "%";

    var title, desc, cls;
    if (mult < 2.5) {
      title = "Escenario conservador";
      desc = mult.toFixed(1) + "× el mínimo: muy por debajo de los múltiplos históricos (8× a 567×).";
      cls = "";
    } else if (mult <= 3.5) {
      title = "Escenario base";
      desc = mult.toFixed(1) + "× el mínimo: la mitad o menos del múltiplo de 8.1× del último ciclo.";
      cls = "";
    } else {
      title = "Escenario alcista";
      desc = mult.toFixed(1) + "× el mínimo: un supuesto que rompe la tendencia de múltiplos que se encogen.";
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
      host.innerHTML = '<p class="small muted">El máximo debe ser mayor que el mínimo. Revisa los valores.</p>';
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
    setText("fibNote", "El nivel 1.618 (proporción áurea) es " + usd(goldenPrice) +
      ". Los objetivos de extensión son niveles de referencia cuando una tendencia continúa; no hay garantía de alcanzarlos.");
  }

  /* ---------- 4. staged exits ---------- */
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
    setText("exitTotalKrw", soldQty > 0 ? "media " + usd(avg) : "—");
    setText("exitAvg", soldQty > 0 ? usd(avg) : "—");
    setText("exitQtyOut", soldQty.toFixed(4) + " / " + remaining.toFixed(4) + " BTC");
    setText("exitRemainValue", usd(remainValue));
    setText("exitVsNow", (vsNow >= 0 ? "+" : "−") + usd(Math.abs(vsNow)));

    var note = $("exitWeightNote");
    if (note) {
      note.innerHTML = "Los tres pesos suman <strong>" + sumW.toFixed(0) + "%</strong>. " +
        (sumW < 100 ? "El resto " + (100 - sumW).toFixed(0) + "% sigue invertido." :
         sumW > 100 ? "Por encima del 100%: esto vende más de lo que tienes." : "Esto vende toda la posición.");
    }

    setText("exitBannerTitle", soldQty > 0
      ? "Vender " + (soldQty / (qty || 1) * 100).toFixed(0) + "% a un precio medio de " + usd(avg)
      : "Introduce objetivos y pesos");
    setText("exitBannerDesc", over || sumW > 100
      ? "Los pesos superan el 100%; el exceso se limitó a la cantidad restante."
      : "Supone que se alcanzan todos los objetivos. Si no es así, el importe real será menor.");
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
  /* Auto indicators start from the last confirmed values (2026-12-10) and are overwritten once the fetch returns.
     With four filled in, the first paint already shows the 4/7 score. */
  if (!isNum(state.values.fng)) { state.values.fng = FNG_FALLBACK; state.autoValues.fng = FNG_FALLBACK; }
  if (!isNum(state.values.ma)) {
    state.values.ma = round(state.usd / MA_FALLBACK, 2);
    state.autoValues.ma = state.values.ma;
  }
  if (!isNum(state.values.mvrv)) { state.values.mvrv = MVZ_FALLBACK; state.autoValues.mvrv = MVZ_FALLBACK; }
  if (!isNum(state.values.pi)) { state.values.pi = PI_RATIO_FALLBACK; state.autoValues.pi = PI_RATIO_FALLBACK; }
  if (!isNum(state.values.puell)) { state.values.puell = PUELL_FALLBACK; state.autoValues.puell = PUELL_FALLBACK; }
  if (!isNum(state.values.nupl)) { state.values.nupl = NUPL_FALLBACK; state.autoValues.nupl = NUPL_FALLBACK; }
  if (!isNum(state.values.funding)) { state.values.funding = FUNDING_FALLBACK; state.autoValues.funding = FUNDING_FALLBACK; }
  buildIndicators();
  renderRefTable();
  recalcScore();
  wire();
  updatePrice();

  if (D && D.on) D.on(onData);
  if (D && D.load) D.load();
  loadFng();
  loadCycleMetrics();
  loadFunding();
})();
