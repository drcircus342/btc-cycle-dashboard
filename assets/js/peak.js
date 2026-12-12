/* ==========================================================================
   peak.js — 비트코인 고점 예측 대시보드
   1) 과열 지표 7종 가중 합산 → 과열 점수(0~100) + 구간 판정
      · 공포·탐욕지수: alternative.me 공개 API 자동 조회
      · 200주선 배수·MVRV Z-Score·Pi Cycle 비율·NUPL·Puell: 사이트 공통 데이터
        (assets/data/cycle-metrics.json — CoinMetrics 일봉·실현시총, blockchain.info 채굴자 수익) 자동 반영
      · 선물 펀딩비: OKX 공개 API에서 실시간 조회(실패하면 저장값 사용)
      · 입력되지 않은 지표는 계산에서 빼고, 남은 지표 가중치로 100점 만점 환산
   2) 사이클 상승 배수 시뮬레이터
   3) 피보나치 확장 목표가
   4) 분할 익절 시뮬레이터
   외부 라이브러리 없이 동작합니다.
   ========================================================================== */
(function () {
  "use strict";

  var D = window.BTCData;

  var ATH = { usd: 126080, date: "2025-10-06" };
  var CYCLE_LOW = 40832;
  var LANG = String(document.documentElement.lang || "ko").toLowerCase().indexOf("en") === 0 ? "en" : "ko";
  /* 환율은 fx.js의 공유 캐시를 쓴다(메인·알트코인 페이지와 같은 값이 보이도록). */
  var FX_FALLBACK = window.FX ? window.FX.FALLBACK.rate : 1326;
  var MA_FALLBACK = 68467;          // 2026-12-09 Coinbase 일봉으로 계산한 200주선(주봉 종가 평균)
  var FNG_FALLBACK = 5;             // 2026-12-09 18:13 KST alternative.me
  var MVZ_FALLBACK = -0.14;         // 2026-12-10 cycle-metrics.json (MVRV Z-Score)
  var PI_RATIO_FALLBACK = 0.51;     // 2026-12-10 Pi 스프레드 -49.0% → 111일선 ÷ (350일선×2)
  var PUELL_FALLBACK = 0.60;        // 2026-12-08 blockchain.info 채굴자 수익 ÷ 직전 365일 평균
  var NUPL_FALLBACK = -0.09;        // 2026-12-10 1 − 1/MVRV (MVRV 0.916)
  var FUNDING_FALLBACK = -0.0064;   // 2026-12-12 08:00 UTC OKX BTC-USDT-SWAP 8시간 펀딩비

  var STORE = "btcycle.peak.v1";
  var STORE_MA = "btcycle.ma200w.v1";
  var MA_TTL = 1000 * 60 * 60 * 24 * 3;

  /* ---------- 유틸 ---------- */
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
    return "₩" + Math.round(v).toLocaleString("ko-KR");
  }
  function krwShort(v) {
    if (!isNum(v)) return "—";
    var man = Math.round(v / 10000);
    var eok = Math.floor(man / 10000);
    var rest = man % 10000;
    if (eok === 0) return man.toLocaleString("ko-KR") + "만 원";
    return eok.toLocaleString("ko-KR") + "억 " + (rest ? rest.toLocaleString("ko-KR") + "만 " : "") + "원";
  }
  function pct(v, d) {
    if (!isNum(v)) return "—";
    var sign = v > 0 ? "+" : "";
    return sign + Number(v).toFixed(d === undefined ? 1 : d) + "%";
  }
  function signClass(v) { return v < 0 ? "down" : v > 0 ? "up" : ""; }
  function on(el, ev, fn) { if (el) el.addEventListener(ev, fn); }

  /* ---------- 지표 모델 ----------
     score: 값을 0~100 과열 점수로 환산 (음수·초과는 자름)
     w: 가중치 (합계 100)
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
      guide: "0 이하 저평가 · 2~3 분할 매도 검토 · 3 이상 강한 과열",
      src: '<a href="guides/mvrv-z-score.html">원리</a> · <a href="https://www.bitcoinmagazinepro.com/charts/mvrv-zscore/" target="_blank" rel="noopener noreferrer">값 확인</a>',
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
      guide: "0.5 이하 항복 · 4 이상 과열",
      src: '<a href="guides/puell-multiple.html">원리</a> · <a href="https://www.bitcoinmagazinepro.com/charts/puell-multiple/" target="_blank" rel="noopener noreferrer">값 확인</a>',
      peaks: [5.9, 4.3, 2.4]
    },
    {
      id: "pi",
      name: "Pi Cycle Top 비율",
      unit: "",
      w: 14,
      min: 0.2, max: 1.2, step: 0.01, dec: 2,
      def: 0.45,
      auto: true,
      score: function (v) { return clamp((v - 0.4) / 0.6 * 100, 0, 100); },
      guide: "111일선 ÷ (350일선×2) · 1.0 이상이면 신호",
      src: '<a href="guides/pi-cycle-bottom.html">원리</a> · <a href="https://www.bitcoinmagazinepro.com/charts/pi-cycle-top-indicator/" target="_blank" rel="noopener noreferrer">값 확인</a>',
      peaks: [1.08, 1.05, 0.95]
    },
    {
      id: "ma",
      name: "200주선 대비 배수",
      unit: "×",
      w: 14,
      min: 0.3, max: 6, step: 0.05, dec: 2,
      def: 0.7,
      auto: true,
      score: function (v) { return clamp((v - 0.5) / 4 * 100, 0, 100); },
      guide: "가격 ÷ 200주 이동평균 · 3배 이상 과열",
      src: '<a href="guides/200-week-moving-average.html">원리</a>',
      peaks: [15.2, 3.8, 2.31]
    },
    {
      id: "fng",
      name: "공포·탐욕지수",
      unit: "",
      w: 12,
      min: 0, max: 100, step: 1, dec: 0,
      def: FNG_FALLBACK,
      auto: true,
      score: function (v) { return clamp((v - 10) / 80 * 100, 0, 100); },
      guide: "0~100 · 80 이상 극단적 탐욕",
      src: '<a href="guides/fear-greed-index.html">원리</a> · <a href="https://alternative.me/crypto/fear-and-greed-index/" target="_blank" rel="noopener noreferrer">값 확인</a>',
      peaks: [null, 84, 74]
    },
    {
      id: "nupl",
      name: "NUPL (장기보유자 수익성)",
      unit: "",
      w: 14,
      min: -0.5, max: 1, step: 0.01, dec: 3,
      def: 0.05,
      auto: true,
      score: function (v) { return clamp((v + 0.2) / 1.1 * 100, 0, 100); },
      guide: "0 이하 항복 · 0.75 이상 과열 (LTH-SOPR도 같은 방향)",
      src: '<a href="https://www.bitcoinmagazinepro.com/charts/relative-unrealized-profit--loss/" target="_blank" rel="noopener noreferrer">값 확인</a>',
      peaks: [0.92, 0.83, 0.65]
    },
    {
      id: "funding",
      name: "선물 펀딩비 (8시간)",
      unit: "%",
      w: 12,
      min: -0.05, max: 0.2, step: 0.001, dec: 4,
      def: 0.01,
      auto: true,
      score: function (v) { return clamp((v + 0.02) / 0.1 * 100, 0, 100); },
      guide: "0.05% 이상이면 롱 과열 · 연환산 50% 수준",
      src: '<a href="https://www.coinglass.com/FundingRate" target="_blank" rel="noopener noreferrer">값 확인</a>',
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
    { max: 25, cls: "is-1", name: "저점·축적 구간", desc: "과열 신호가 거의 없습니다. 지금은 고점보다 바닥을 논의하는 구간에 가깝습니다." },
    { max: 45, cls: "is-2", name: "중립·상승 구간", desc: "일부 지표가 데워지고 있습니다. 아직 고점 신호라고 보기는 이릅니다." },
    { max: 65, cls: "is-3", name: "과열 진입", desc: "과열 조합이 만들어지는 중입니다. 분할 매도 계획을 점검할 구간입니다." },
    { max: 101, cls: "is-4", name: "고점 경계", desc: "역대 고점에서 관측된 과열 조합과 비슷합니다. 다만 고점을 확정하는 신호는 아닙니다." }
  ];

  var state = {
    usd: D && D.FALLBACK ? D.FALLBACK.usd : 47595,
    krw: D && D.FALLBACK ? D.FALLBACK.krw : 62778805,
    fx: FX_FALLBACK,
    ma: null,          // 200주선 (자동 계산값)
    maStatus: "",
    fng: null,         // { value, label, at }
    autoValues: {},    // 자동 조회로 받은 값 (버튼에 표시)
    liveAuto: {},      // 자동 조회에 성공한 지표 (실패·미시도는 최근 확인값으로 표시)
    manual: {},        // 사용자가 직접 고친 지표
    values: {},        // 현재 지표 값
    score: 0
  };

  /* ---------- 저장/복원 ---------- */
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
    } catch (e) { /* 저장 불가 환경: 무시 */ }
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
    /* v1은 미입력 지표에 기본값을 채워 저장했으므로 지표 값은 버리고 계산기 입력만 살린다. */
    if (s.v !== 2) return;
    state.manual = s.manual && typeof s.manual === "object" ? s.manual : {};
    if (s.ind && typeof s.ind === "object") {
      IND.forEach(function (ind) {
        if (isNum(s.ind[ind.id])) state.values[ind.id] = s.ind[ind.id];
      });
    }
  }

  /* ---------- 지표 UI ---------- */
  function buildIndicators() {
    var host = $("pkIndicators");
    if (!host) return;
    var html = "";
    IND.forEach(function (ind) {
      var v = state.values[ind.id];
      var has = isNum(v);
      var tagText = ind.auto
        ? (has ? (state.liveAuto[ind.id] ? "자동" : "기준값") : "자동 조회")
        : (has ? "입력됨" : "미입력 · 계산 제외");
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
                'value="' + (has ? v : "") + '" placeholder="' + (ind.auto ? "자동 조회" : "미입력") + '" ' +
                'aria-label="' + ind.name + ' 값">' +
              (ind.unit ? '<span class="unit">' + ind.unit + '</span>' : "") +
            '</div>' +
          '</div>' +
          '<div class="pk-ind-range">' +
            '<input type="range" id="rng-' + ind.id + '" min="' + ind.min + '" max="' + ind.max + '" step="' + ind.step + '" value="' + (has ? v : ind.min) + '" aria-label="' + ind.name + ' 조절">' +
            '<span class="pk-ind-pts" id="pts-' + ind.id + '">' + (has ? "0 / " + ind.w + "점" : "계산 제외") + '</span>' +
          '</div>' +
          '<div class="pk-ind-track-row">' +
            '<span class="pk-ind-tr-label">기여도</span>' +
            '<div class="pk-ind-track"><i id="bar-' + ind.id + '" style="width:0%"></i></div>' +
          '</div>' +
          '<div class="pk-ind-foot">' +
            '<span id="hint-' + ind.id + '">' + ind.guide + '</span>' +
            '<span class="pk-ind-src">' + ind.src +
              (ind.auto ? ' · <button class="pk-auto-btn" type="button" id="auto-' + ind.id + '">자동값</button>' : "") +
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
          if (ind.auto) setTag(ind.id, "미입력 · 계산 제외", "pk-tag-empty");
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
        if (ind.auto) setTag(ind.id, "직접 입력", "");
        recalcScore();
        renderRefTable();
        saveStore();
      });
      on(rng, "input", function () {
        var v = parseFloat(rng.value);
        inp.value = v;
        state.values[ind.id] = v;
        state.manual[ind.id] = true;
        if (ind.auto) setTag(ind.id, "직접 입력", "");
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
        setTag(ind.id, state.liveAuto[ind.id] ? "자동" : "기준값", state.liveAuto[ind.id] ? "pk-tag-auto" : "");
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

    /* 반영 지표가 4종 미만이면 점수 숫자를 숨기고 안내 문구를 보여 준다(오해 방지). */
    var lowCov = n < 4;
    var card = $("pkScore") ? $("pkScore").closest(".pk-score-card") : null;
    if (card) card.classList.toggle("is-lowcov", lowCov);
    var minEl = $("pkScoreMin");
    if (minEl) minEl.hidden = !lowCov;
    if (lowCov) setText("pkScoreMinN", LANG === "en" ? n + "/" + IND.length + " metrics" : n + "/" + IND.length + "종");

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
      setText("pts-" + ind.id, has ? pts.toFixed(1) + " / " + ind.w + "점" : "계산 제외");
      var bar = $("bar-" + ind.id);
      if (bar) bar.style.width = s.toFixed(1) + "%";
      var box = document.querySelector('.pk-ind[data-ind="' + ind.id + '"]');
      if (box) box.classList.toggle("is-empty", !has);
      if (!ind.auto) {
        var tagEl = document.querySelector('[data-tag="' + ind.id + '"]');
        if (tagEl) {
          tagEl.textContent = has ? "입력됨" : "미입력 · 계산 제외";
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
      html += "<td>" + (isNum(v) ? "<strong>" + formatInd(ind, v) + "</strong>" : '<span class="muted">미입력</span>') + "</td></tr>";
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
    if (ind.id === "ma") return v.toFixed(1) + "배";
    return Number(v).toFixed(ind.dec) + (ind.unit === "%" ? "%" : "");
  }

  /* ---------- 자동 조회 ---------- */
  function koreanFng(cls) {
    var map = {
      "Extreme Fear": "극단적 공포",
      "Fear": "공포",
      "Neutral": "중립",
      "Greed": "탐욕",
      "Extreme Greed": "극단적 탐욕"
    };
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
    if (btn) btn.textContent = "자동값 " + formatInd(ind, value);
    if (!state.manual[id]) {
      var inp = $("ind-" + id), rng = $("rng-" + id);
      if (inp) inp.value = value;
      if (rng) rng.value = clamp(value, ind.min, ind.max);
      state.values[id] = value;
      recalcScore();
    }
    var hint = $("hint-" + id);
    if (hint && note) hint.textContent = note;
    setTag(id, state.manual[id] ? "직접 입력" : (state.liveAuto[id] ? "자동" : "기준값"),
      state.manual[id] ? "" : (state.liveAuto[id] ? "pk-tag-auto" : ""));
    renderRefTable();
    updateBadge();
  }

  function findInd(id) {
    for (var i = 0; i < IND.length; i++) if (IND[i].id === id) return IND[i];
    return null;
  }

  function updateBadge() {
    /* 값이 있고 자동값 그대로면 '자동', 직접 고쳤으면 '입력', 비어 있으면 '미입력'으로 센다. */
    var autoOk = 0, manual = 0;
    IND.forEach(function (ind) {
      if (!isNum(state.values[ind.id])) return;
      if (state.manual[ind.id]) manual++; else autoOk++;
    });
    var total = autoOk + manual;
    setText("pkSourceBadge", "자동 " + autoOk + "종 · 입력 " + manual + "종 · 미입력 " + (IND.length - total) + "종");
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
        applyAuto("fng", v, "자동 조회 " + v + " (" + koreanFng(d.value_classification) + ") · " +
          (at.getMonth() + 1) + "월 " + at.getDate() + "일 기준");
      })
      .catch(function () {
        state.autoValues.fng = FNG_FALLBACK;
        state.values.fng = state.manual.fng ? state.values.fng : FNG_FALLBACK;
        var inp = $("ind-fng");
        if (inp && !state.manual.fng) { inp.value = FNG_FALLBACK; var r = $("rng-fng"); if (r) r.value = FNG_FALLBACK; }
        var hint = $("hint-fng");
        if (hint) hint.textContent = "자동 동기화 · 기준값 5 (2026.12.09)";
        state.liveAuto.fng = false;
        setTag("fng", "기준값", "");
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

  /* 200주 이동평균·MVRV Z-Score·Pi Cycle 비율은 사이트 공통 데이터
     (cycle-metrics.json, CoinMetrics 일봉·실현시총 기준)를 먼저 쓴다.
     대시보드·바닥 페이지와 같은 값이 되고, 200주선만 실패하면 Coinbase 일봉으로 직접 계산한다. */
  var CYCLE_URL = "assets/data/cycle-metrics.json";
  var OKX_URL = "https://www.okx.com/api/v5/public/funding-rate?instId=BTC-USDT-SWAP";
  var cycleDate = "";   // cycle-metrics.json의 최신 일봉 날짜 (YYYY-MM-DD)
  var puellDate = "";   // 채굴자 수익(blockchain.info)의 최신 날짜
  var fundingFromOkx = false;

  function refDateLabel() {
    return cycleDate ? cycleDate.replace(/-/g, ".") : "";
  }

  function applyMvrv(z, isLive) {
    var note;
    if (isLive) {
      note = "자동 조회 " + Number(z).toFixed(2) + " (MVRV Z-Score)" +
        (refDateLabel() ? " · " + refDateLabel() + " 종가 기준" : "");
    } else {
      note = "자동 동기화 기준값 " + MVZ_FALLBACK + " · 직접 고칠 수 있습니다";
    }
    applyAuto("mvrv", round(z, 2), note, isLive);
  }

  function applyPi(ratio, spread, isLive) {
    var note;
    if (isLive) {
      note = "자동 조회 " + Number(ratio).toFixed(2) +
        (isNum(spread) ? " · Pi 스프레드 " + spread.toFixed(1) + "%" : "") +
        (refDateLabel() ? " · " + refDateLabel() + " 종가 기준" : "");
    } else {
      note = "자동 동기화 기준값 " + PI_RATIO_FALLBACK + " · 직접 고칠 수 있습니다";
    }
    applyAuto("pi", round(ratio, 2), note, isLive);
  }

  /* Puell·NUPL·펀딩비도 같은 자동값 흐름(applyAuto)을 쓴다.
     사용자가 직접 고친 뒤에는 자동값이 덮어쓰지 않고, '자동값' 버튼으로 되돌린다. */
  function applyPuell(v, isLive) {
    var note;
    if (isLive) {
      note = "자동 조회 " + Number(v).toFixed(2) + " (Puell) · 채굴자 수익 ÷ 직전 365일 평균" +
        (puellDate ? " · " + puellDate.replace(/-/g, ".") + " 기준" : "");
    } else {
      note = "자동 동기화 기준값 " + PUELL_FALLBACK + " · 직접 고칠 수 있습니다";
    }
    applyAuto("puell", round(v, 2), note, isLive);
  }

  function applyNupl(v, isLive) {
    var note;
    if (isLive) {
      note = "자동 조회 " + Number(v).toFixed(3) + " (NUPL = 1 − 1/MVRV)" +
        (refDateLabel() ? " · " + refDateLabel() + " 종가 기준" : "");
    } else {
      note = "자동 동기화 기준값 " + NUPL_FALLBACK + " · 직접 고칠 수 있습니다";
    }
    applyAuto("nupl", round(v, 3), note, isLive);
  }

  function applyFunding(v, isLive) {
    var note;
    if (isLive) {
      note = "자동 조회 " + Number(v).toFixed(4) + "% (OKX 8시간) · 연환산 " +
        (v * 3 * 365).toFixed(1) + "%";
    } else {
      note = "자동 동기화 기준값 " + FUNDING_FALLBACK + "% · 직접 고칠 수 있습니다";
    }
    applyAuto("funding", round(v, 4), note, isLive);
  }

  function loadCycleMetrics() {
    if (!window.fetch) {
      applyMa(MA_FALLBACK, "기준 데이터 반영 (자동 동기화)", false);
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
          applyMa(ma, "자동 계산(CoinMetrics 1,400일선)", true);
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
        /* OKX 실시간 조회가 먼저 성공했으면 저장값으로 되돌리지 않는다. */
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

  /* 펀딩비는 OKX 공개 API가 CORS를 허용해 브라우저에서 바로 받는다.
     실패하면 cycle-metrics.json의 값이 이미 들어가 있으므로 그대로 둔다. */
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
        /* 저장값(cycle-metrics.json)이 없을 때만 기준값으로 채운다. */
        if (!isNum(state.values.funding)) applyFunding(FUNDING_FALLBACK, false);
      })
      .finally(function () { clearTimeout(timer); });
  }

  function loadMaFromCoinbase() {
    var cached = readMaCache();
    if (cached) {
      applyMa(cached.ma, "자동 계산(저장값)", true);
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
        .catch(function () { /* 한 구간이 실패해도 나머지로 계산한다 */ })
        .then(function () {
          return new Promise(function (r) { setTimeout(r, 120); }).then(next);
        });
    }

    next().then(function () {
      try {
        var keys = Object.keys(map).map(Number).sort(function (a, b) { return a - b; });
        if (keys.length < 1300) throw new Error("일봉 부족 " + keys.length);
        /* 주봉 종가(7일 간격)로 바꿔 마지막 200개 평균 = 200주 이동평균 */
        var closes = keys.map(function (k) { return map[k]; });
        var weekly = [];
        for (var j = closes.length - 1; j >= 0; j -= 7) weekly.push(closes[j]);
        weekly.reverse();
        var last200 = weekly.slice(-200);
        if (last200.length < 200) throw new Error("주봉 부족 " + last200.length);
        var sum = 0;
        last200.forEach(function (v) { sum += v; });
        var ma = sum / last200.length;
        writeMaCache(ma);
        applyMa(ma, "자동 계산(Coinbase 일봉)", true);
      } catch (e) {
        applyMa(MA_FALLBACK, "기준 데이터 반영 (자동 동기화)", false);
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
    if (btn) btn.textContent = "자동값 " + round(multiple, 2) + "배";
    var hint = $("hint-ma");
    if (hint) {
      hint.textContent = "200주선 " + usd(ma) + " · " + how + " · 3배 이상 과열";
    }
    setTag("ma", state.liveAuto.ma ? "자동" : "기준값", state.liveAuto.ma ? "pk-tag-auto" : "");
    updateBadge();
    renderRefTable();
  }

  /* ---------- 시세 반영 ---------- */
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

  /* ---------- 2. 사이클 상승 배수 ---------- */
  function calcMultiple() {
    var low = num($("multLow").value, CYCLE_LOW);
    var mult = num($("multValue").value, 3);
    if (mult < 1) mult = 1;
    var target = low * mult;
    var upside = (target / state.usd - 1) * 100;
    var progress = state.usd / target * 100;

    setText("multTargetUsd", usd(target));
    setText("multTargetKrw", krw(target * state.fx) + " · " + krwShort(target * state.fx));
    setText("multOutValue", mult.toFixed(1) + "배");
    setText("multUpside", pct(upside, 1));
    setText("multGap", usd(Math.max(0, target - state.usd)));
    setText("multProgress", progress.toFixed(1) + "%");
    setText("multLowCell", usd(low));
    setText("multUseCycleLow", "이번 사이클 저점 (" + usd(CYCLE_LOW) + ")");

    setText("pkProgress", progress.toFixed(1) + "%");
    setText("pkTargetText", "목표 " + usd(target) + " · 남은 상승 " + pct(upside, 0));
    var fill = $("pkProgressFill");
    if (fill) fill.style.width = clamp(progress, 0, 100).toFixed(1) + "%";

    var title, desc, cls;
    if (mult < 2.5) {
      title = "보수적 시나리오";
      desc = "저점 대비 " + mult.toFixed(1) + "배. 역대 배수(8~567배)보다 크게 낮게 잡은 값입니다.";
      cls = "";
    } else if (mult <= 3.5) {
      title = "기본 시나리오";
      desc = "저점 대비 " + mult.toFixed(1) + "배. 최근 사이클 8.1배의 절반 이하를 가정했습니다.";
      cls = "";
    } else {
      title = "강세 시나리오";
      desc = "저점 대비 " + mult.toFixed(1) + "배. 배수 감소 추세를 거스르는 가정입니다.";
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

  /* ---------- 3. 피보나치 확장 ---------- */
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
      host.innerHTML = '<p class="small muted">고점이 저점보다 커야 계산됩니다. 값을 확인해 주세요.</p>';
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
            "<small>" + krw(price * state.fx) + "</small>" +
          "</span>" +
        "</div>";
    });
    host.innerHTML = html;
    var goldenPrice = low + range * 1.618;
    setText("fibNote", "1.618(황금률) 지점은 " + usd(goldenPrice) + "(" + krwShort(goldenPrice * state.fx) +
      ")입니다. 확장 목표는 추세가 이어질 때 참고하는 값이고, 도달을 보장하지 않습니다.");
  }

  /* ---------- 4. 분할 익절 ---------- */
  function calcExit() {
    var qty = num($("exitQty").value, 1);
    if (qty < 0) qty = 0;
    var rows = [
      { no: "1차", price: num($("exitP1").value, 0), w: num($("exitW1").value, 0) },
      { no: "2차", price: num($("exitP2").value, 0), w: num($("exitW2").value, 0) },
      { no: "3차", price: num($("exitP3").value, 0), w: num($("exitW3").value, 0) }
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
        "<td>" + usd(c.price) + ' <span class="tiny muted">' + krwShort(c.price * state.fx) + "</span></td>" +
        "<td>" + c.sold.toFixed(4) + " BTC</td>" +
        "<td>" + usd(c.got) + "</td>" +
        "<td>" + krw(c.got * state.fx) + "</td>" +
        "<td>" + (c.sold > 0 ? share.toFixed(1) + "%" : "—") + "</td>" +
        "</tr>";
    });

    var host = $("exitRows");
    if (host) host.innerHTML = body;

    var avg = soldQty > 0 ? totalUsd / soldQty : 0;
    var remainValue = remaining * state.usd;
    var vsNow = totalUsd + remainValue - qty * state.usd;

    setText("exitTotalUsd", usd(totalUsd));
    setText("exitTotalKrw", krw(totalUsd * state.fx) + " · " + krwShort(totalUsd * state.fx));
    setText("exitAvg", soldQty > 0 ? usd(avg) : "—");
    setText("exitQtyOut", soldQty.toFixed(4) + " / " + remaining.toFixed(4) + " BTC");
    setText("exitRemainValue", usd(remainValue));
    setText("exitVsNow", (vsNow >= 0 ? "+" : "−") + usd(Math.abs(vsNow)));

    var note = $("exitWeightNote");
    if (note) {
      note.innerHTML = "세 단계 비중의 합은 <strong>" + sumW.toFixed(0) + "%</strong>입니다. " +
        (sumW < 100 ? "남은 " + (100 - sumW).toFixed(0) + "%는 계속 보유합니다." :
         sumW > 100 ? "100%를 넘어 남은 물량보다 많이 매도하는 계산이 됩니다." : "전량 매도하는 계산입니다.");
    }

    setText("exitBannerTitle", soldQty > 0
      ? "평균 " + usd(avg) + "에 " + (soldQty / (qty || 1) * 100).toFixed(0) + "% 매도"
      : "목표가와 비중을 넣어 주세요");
    setText("exitBannerDesc", over || sumW > 100
      ? "매도 비중 합계가 100%를 넘습니다. 초과분은 잔여 수량에서 잘라 계산했습니다."
      : "목표가에 모두 닿았을 때 기준입니다. 도달하지 못하면 실제 회수금은 줄어듭니다.");
    var banner = $("exitBanner");
    if (banner) banner.className = "goal-banner mt-2 " + (over || sumW > 100 ? "is-no" : "");
  }

  /* ---------- 이벤트 연결 ---------- */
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

  /* ---------- GA4 이벤트 (계산 실행 → 결과 확인) ---------- */
  var evTimer = null, evLast = 0;
  function fireCalc(name) {
    var now = Date.now();
    if (now - evLast > 1200) {
      evLast = now;
      try {
        document.dispatchEvent(new CustomEvent("bc:calc", {
          detail: { tool: "peak", calculator: name || "overheat", action: "submit" }
        }));
      } catch (e) { /* 구형 브라우저 */ }
    }
    if (evTimer) clearTimeout(evTimer);
    evTimer = setTimeout(function () {
      try {
        document.dispatchEvent(new CustomEvent("bc:calc", {
          detail: { tool: "peak", calculator: name || "overheat", action: "result" }
        }));
      } catch (e) { /* 구형 브라우저 */ }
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

  /* ---------- 시작 ---------- */
  IND.forEach(function (ind) { if (!ind.auto) delete state.values[ind.id]; });
  restoreStore();
  /* 자동 조회 지표는 마지막으로 확인된 값(2026-12-10 기준)을 먼저 채우고, 조회가 끝나면 덮어쓴다.
     4종이 바로 채워져 첫 화면에서도 4/7종 점수가 보인다. */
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
