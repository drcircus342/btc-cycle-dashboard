/* ==========================================================================
   fire-calculator.js — FIRE 계산기 v2.1 (2026-12-27)
   1) 5개 분류 × 대표 5종(총 25종) 실제 데이터(assets/data/fire-etfs.json)를 불러와
      카드로 직접 고르고 종목별 비중을 조절 → 최근 1년 실제 분배율로 세후 월 현금흐름 계산
   2) 계좌 유형별 세금 가정: 일반계좌 15.4% / 연금저축·IRP 3.3~5.5% / ISA 비과세+9.9%
   3) FIRE 달성률(목표 월 생활비 대비) 프로그레스 바
   4) 04 백테스팅(3년 · 2년 · 1년 · 6개월 · 3개월): 실제 일별 시세·분배금·환율로
      ① 수익률 변화 ② NAV(평가액) 변화 ③ 매월 세후 현금흐름 (순수 SVG 3종)
      · 상장한 지 선택 기간보다 짧은 종목은 가격을 지어내지 않고, 실제 첫 거래일부터 편입하고
        그 전 기간은 현금(수익률 0%)으로 계산한다. 화면에 안내 배지·공통 가능 기간을 표시한다.
   5) 원클릭 프리셋 4종(안정형·균형형·고현금흐름형·AI 추천) — AI 추천은 참고용 데이터 조합
   6) 01 요약에 '내 포트폴리오 장단점 분석 & 제언' — 선택 상품·비중·계좌·목돈·백테스트를
      실제로 계산해 성향 배지·지표와 장점·단점·제언 문장을 실시간 갱신 (2026-12-28)
   외부 라이브러리 없이 동작합니다. 세율·분배율 연장은 모두 가정값입니다.
   ========================================================================== */
(function () {
  "use strict";

  var STORE_KEY = "btcycle.fire.v2";
  var OLD_KEY = "btcycle.fire.v1";
  var DATA_URL = "/assets/data/fire-etfs.json";
  var TAX_GENERAL = 0.154;        // 소득세 14% + 지방소득세 1.4%
  var TAX_ISA_EXCESS = 0.099;     // ISA 비과세 한도 초과분 분리과세
  var COMP_TAX_LIMIT = 20000000;  // 금융소득 종합과세 기준 (연 2,000만 원)

  var DEFAULTS = {
    principal: 30000, goal: 250, account: "general",
    pensionRate: 4.4, isaType: 200, period: 12
  };
  var PRESETS = {
    stable: {
      picks: { "498400": 5, "JEPI": 10, "105560": 15, "SCHD": 25, "O": 20, "459580": 25 },
      note: "안정형 — 커버드콜 15%(한국 5·미국 10), 배당주 60%(한국 15·미국 45), 현금 25%. 배당·현금 비중이 커서 가격 변동과 분배율 변동이 상대적으로 작습니다."
    },
    balanced: {
      picks: { "498400": 15, "JEPI": 20, "105560": 20, "SCHD": 30, "459580": 15 },
      note: "균형형 — 커버드콜 35%(한국 15·미국 20), 배당주 50%(한국 20·미국 30), 현금 15%를 섞은 월배당 믹스입니다."
    },
    income: {
      picks: { "498400": 30, "JEPQ": 35, "105560": 20, "SCHD": 5, "459580": 10 },
      note: "고현금흐름형 — 커버드콜 65%(한국 30·미국 35) 중심. 세전 현금흐름은 가장 크지만 상승 여력이 제한되고 분배율 변동 위험이 큽니다."
    },
    // 2026-12-27 추가 — 실측 데이터(최근 12개월 분배율·분배 주기·기간별 총수익률·변동성)로 검토한
    // 방어·성장·월현금흐름·달러 분산 균형 조합. 5종 모두 3년 내내 실제 데이터가 있어 빈 구간이 없다.
    // 참고용 데이터 조합이며 투자 추천이 아니다.
    ai: {
      picks: { "441640": 20, "JEPI": 15, "105560": 15, "SCHD": 25, "SGOV": 25 },
      note: "✨ AI 추천 (참고용 데이터 조합 · 투자 추천 아님) — 방어·성장·월현금흐름·달러를 고르게 섞은 5종. " +
        "441640 KODEX 미국배당커버드콜액티브 20% (한국 상장 미국배당 커버드콜, 월배당, 한국 커버드콜 중 변동성 가장 낮음) · " +
        "JEPI 15% (미국 대형주 커버드콜, 월배당, 낮은 변동성) · " +
        "KB금융 105560 15% (한국 대표 고배당 금융주, 분기배당, 강한 성장) · " +
        "SCHD 25% (미국 배당성장, 분기배당) · " +
        "SGOV 25% (미국 0~3개월 초단기 국채, 월배당, 가격 변동 거의 없음). " +
        "달러 표시 자산(JEPI·SCHD·SGOV) 65% · 원화 표시 자산 35%, 5종 모두 3년 내내 실제 데이터가 있어 3년 백테스트에도 빈 구간이 없습니다."
    }
  };
  var PERIOD_LABEL = { 36: "최근 3년", 24: "최근 2년", 12: "최근 1년", 6: "최근 6개월", 3: "최근 3개월" };
  var PERIOD_WORD = { 36: "3년 전", 24: "2년 전", 12: "1년 전", 6: "6개월 전", 3: "3개월 전" };
  var PERIODS = [36, 24, 12, 6, 3];
  function periodWord(p) { return p === 36 ? "3년" : p === 24 ? "2년" : p === 12 ? "1년" : p + "개월"; }

  var DATA = null;      // fire-etfs.json
  var ITEMS = {};       // ticker -> item
  var CATS = [];        // categories
  var CAT_BY_ID = {};
  var FX_HISTORY = [];
  var state = {
    principal: DEFAULTS.principal, goal: DEFAULTS.goal, account: DEFAULTS.account,
    pensionRate: DEFAULTS.pensionRate, isaType: DEFAULTS.isaType, period: DEFAULTS.period,
    taxIncome: 0,       // 금융소득종합과세 계산기의 연 금융소득 (만 원)
    taxSync: true,      // true면 내 포트폴리오의 연 세전 분배금을 자동 연동
    weights: {}         // ticker -> 비중(%), 선택된 종목만 키가 있다 (0도 선택 상태)
  };
  var lastCalc = null;
  var lastBt = null;

  /* ---------- 유틸 ---------- */
  function $(id) { return document.getElementById(id); }
  function setText(id, text) { var el = $(id); if (el) el.textContent = text; }
  function has(o, k) { return Object.prototype.hasOwnProperty.call(o, k); }
  function num(v, min, max, fb) {
    var n = parseFloat(String(v == null ? "" : v).replace(/[,\s]/g, ""));
    if (!isFinite(n)) return fb;
    if (n < min) return min;
    if (n > max) return max;
    return n;
  }
  function comma(n) { return Math.round(n).toLocaleString("ko-KR"); }
  function pad2(n) { return (n < 10 ? "0" : "") + n; }
  function round1(n) { return Math.round(n * 10) / 10; }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function eokman(won) {
    var neg = won < 0;
    var man = Math.round(Math.abs(won) / 10000);
    var eok = Math.floor(man / 10000);
    var rest = man % 10000;
    var s;
    if (man === 0) return "0원";
    if (eok === 0) s = comma(man) + "만 원";
    else if (rest === 0) s = comma(eok) + "억 원";
    else s = comma(eok) + "억 " + comma(rest) + "만 원";
    return (neg ? "−" : "") + s;
  }
  function wonStr(won) { return "₩" + comma(won); }
  function manWon1(won) {
    var m = Math.round(Math.abs(won) / 10000 * 10) / 10;
    return (won < 0 ? "−" : "") + m.toLocaleString("ko-KR", { maximumFractionDigits: 1 }) + "만 원";
  }
  function pctStr(v, digits) {
    var d = digits == null ? 1 : digits;
    var s = Math.abs(v).toFixed(d);
    return (v < 0 ? "−" : v > 0 ? "+" : "") + s + "%";
  }
  function priceStr(it) {
    if (it.currency === "USD") {
      return "$" + Number(it.price).toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    }
    return "₩" + comma(it.price);
  }

  /* ---------- 세금 가정 ---------- */
  function isaNet(gross, limit) {
    var exempt = Math.min(gross, limit);
    var taxable = Math.max(0, gross - limit);
    return exempt + taxable * (1 - TAX_ISA_EXCESS);
  }
  function isaGrossFor(net, limit) {
    if (net <= limit) return net;
    return limit + (net - limit) / (1 - TAX_ISA_EXCESS);
  }
  function taxInfo(account, pensionRate, isaType, gross) {
    if (account === "pension") {
      var r = pensionRate / 100;
      return { net: gross * (1 - r), label: "연금소득세 " + pensionRate + "% 가정 (수령 전 과세이연)", short: "연금소득세 " + pensionRate + "%" };
    }
    if (account === "isa") {
      var limit = isaType * 10000;
      return { net: isaNet(gross, limit), label: "ISA 비과세 " + isaType + "만 원 + 초과분 9.9% 분리과세", short: "ISA 비과세 " + isaType + "만 원 + 초과분 9.9%" };
    }
    return { net: gross * (1 - TAX_GENERAL), label: "배당소득세 15.4% 원천징수", short: "일반계좌 15.4%" };
  }
  function neededGross(account, pensionRate, isaType, neededNet) {
    if (account === "pension") return neededNet / (1 - pensionRate / 100);
    if (account === "isa") return isaGrossFor(neededNet, isaType * 10000);
    return neededNet / (1 - TAX_GENERAL);
  }

  /* ---------- 금융소득종합과세 비교과세 (2026년 귀속) ----------
     소득세법 제62조: 금융소득이 2,000만 원을 넘으면 아래 둘 중 큰 금액이 국세(산출세액).
       A 종합과세 : 2,000만 × 14% + (2,000만 초과 금융소득 − 기본공제 150만) × 기본세율(6~45%, 누진공제)
       B 분리과세 : 금융소득 전액 × 14%
     다른 종합소득 0원, 본인 기본공제 150만 원만 반영. 지방소득세 = 국세의 10%.
     원천징수 15.4%(소득세 14% + 지방세 1.4%)는 선납한 세금 → 총세액 − 원천징수 = 5월 추가 납부. */
  var FIN_BASE_RATE = 0.14;        // 금융소득 원천징수세율(소득세)
  var LOCAL_INCOME_RATE = 0.10;    // 지방소득세 = 소득세의 10%
  var BASIC_DEDUCTION = 1500000;   // 종합소득 기본공제 150만 원(본인 1명)
  var FIN_GRAPH_MIN = 20000000, FIN_GRAPH_MAX = 200000000;
  var TAX_BRACKETS = [
    { upTo: 14000000, rate: 0.06, deduct: 0 },
    { upTo: 50000000, rate: 0.15, deduct: 1260000 },
    { upTo: 88000000, rate: 0.24, deduct: 5760000 },
    { upTo: 150000000, rate: 0.35, deduct: 15440000 },
    { upTo: 300000000, rate: 0.38, deduct: 19940000 },
    { upTo: 500000000, rate: 0.40, deduct: 25940000 },
    { upTo: 1000000000, rate: 0.42, deduct: 35940000 },
    { upTo: Infinity, rate: 0.45, deduct: 65940000 }
  ];
  var TAX_TABLE_LEVELS = [2000, 3000, 5000, 7000, 8000, 10000, 15000, 20000]; // 만 원

  function progressiveTax(base) {
    if (!(base > 0)) return 0;
    for (var i = 0; i < TAX_BRACKETS.length; i++) {
      var b = TAX_BRACKETS[i];
      if (base <= b.upTo) return base * b.rate - b.deduct;
    }
    return 0;
  }
  function financeTax(income) {
    var x = Math.max(0, income || 0);
    var withheld = x * FIN_BASE_RATE * (1 + LOCAL_INCOME_RATE); // 15.4% 선납
    if (x <= COMP_TAX_LIMIT) {
      var nat0 = x * FIN_BASE_RATE;
      var total0 = nat0 * (1 + LOCAL_INCOME_RATE);
      return {
        income: x, over: false, method: "none", base: 0,
        a: nat0, b: nat0, national: nat0, local: nat0 * LOCAL_INCOME_RATE,
        total: total0, withheld: withheld, extra: 0,
        eff: x > 0 ? total0 / x : 0, net: x - total0, monthlyNet: (x - total0) / 12
      };
    }
    var base = Math.max(0, x - COMP_TAX_LIMIT - BASIC_DEDUCTION);
    var a = COMP_TAX_LIMIT * FIN_BASE_RATE + progressiveTax(base);
    var b = x * FIN_BASE_RATE;
    var national = Math.max(a, b);
    var total = national * (1 + LOCAL_INCOME_RATE);
    var extra = Math.max(0, total - withheld);
    return {
      income: x, over: true, method: a >= b ? "A" : "B", base: base,
      a: a, b: b, national: national, local: national * LOCAL_INCOME_RATE,
      total: total, withheld: withheld, extra: extra,
      eff: x > 0 ? total / x : 0, net: x - total, monthlyNet: (x - total) / 12
    };
  }
  var FIN_CROSSOVER = null;
  function financeTaxCrossover() {
    if (FIN_CROSSOVER != null) return FIN_CROSSOVER;
    var lo = COMP_TAX_LIMIT, hi = FIN_GRAPH_MAX;
    for (var i = 0; i < 60; i++) {
      var mid = (lo + hi) / 2;
      var base = Math.max(0, mid - COMP_TAX_LIMIT - BASIC_DEDUCTION);
      if (COMP_TAX_LIMIT * FIN_BASE_RATE + progressiveTax(base) > mid * FIN_BASE_RATE) hi = mid; else lo = mid;
    }
    FIN_CROSSOVER = Math.round(hi / 100000) * 100000; // 8,120만 원
    return FIN_CROSSOVER;
  }
  function wonShort(won) {
    if (Math.abs(won) < 1) return "0원";
    return manWon1(won);
  }
  function incomeShort(won) {
    if (won >= 100000000) {
      var e = Math.round(won / 10000000) / 10;
      return e.toLocaleString("ko-KR") + "억";
    }
    if (won >= 10000) return comma(Math.round(won / 10000)) + "만";
    return comma(won) + "원";
  }

  /* ---------- 입력 읽기 ---------- */
  function readInputs() {
    var pEl = $("firePrincipal"), gEl = $("fireGoal");
    if (pEl) state.principal = num(pEl.value, 100, 1000000, DEFAULTS.principal);
    if (gEl) state.goal = num(gEl.value, 10, 10000, DEFAULTS.goal);
    var acc = document.querySelector('input[name="fireAccount"]:checked');
    state.account = acc ? acc.value : DEFAULTS.account;
    var pr = $("firePensionRate"), it = $("fireIsaType");
    if (pr) state.pensionRate = num(pr.value, 3.3, 5.5, DEFAULTS.pensionRate);
    if (it) state.isaType = num(it.value, 200, 400, DEFAULTS.isaType);
  }

  /* ---------- 선택 종목 (분류 순서대로) ---------- */
  function orderedPicks() {
    var out = [];
    for (var c = 0; c < CATS.length; c++) {
      var cat = CATS[c];
      for (var i = 0; i < cat.items.length; i++) {
        var it = ITEMS[cat.items[i]];
        if (it && has(state.weights, it.ticker)) out.push({ item: it, w: state.weights[it.ticker] });
      }
    }
    return out;
  }
  function catColor(catId) { return (CAT_BY_ID[catId] && CAT_BY_ID[catId].color) || "#f7931a"; }

  /* ---------- 계산 (세후 월 현금흐름) ---------- */
  function compute() {
    var principalWon = state.principal * 10000;
    var picks = orderedPicks();
    var sumW = 0, i;
    for (i = 0; i < picks.length; i++) sumW += picks[i].w;

    var items = [];
    var weightedYield = 0;
    for (i = 0; i < picks.length; i++) {
      var p = picks[i];
      var eff = sumW > 0 ? (p.w / sumW) * 100 : 0;
      var y = p.item.ttmYield || 0;
      var alloc = principalWon * (sumW > 0 ? p.w / sumW : 0);
      var monthlyGross = alloc * (y / 100) / 12;
      weightedYield += (eff / 100) * y;
      items.push({
        ticker: p.item.ticker, item: p.item, cat: p.item.cat, name: p.item.name,
        color: catColor(p.item.cat), w: p.w, eff: eff, yieldPct: y,
        alloc: alloc, monthlyGross: monthlyGross
      });
    }

    var annualGross = principalWon * weightedYield / 100;
    var tax = taxInfo(state.account, state.pensionRate, state.isaType, annualGross);
    var annualNet = tax.net;
    var monthlyNet = annualNet / 12;
    var goalWon = state.goal * 10000;
    var rate = goalWon > 0 ? (monthlyNet / goalWon) * 100 : 0;
    var needGross = weightedYield > 0 ? neededGross(state.account, state.pensionRate, state.isaType, goalWon * 12) : 0;
    var needPrincipal = weightedYield > 0 ? needGross / (weightedYield / 100) : 0;

    var comp = {
      general: annualGross * (1 - TAX_GENERAL) / 12,
      pension: annualGross * (1 - state.pensionRate / 100) / 12,
      isa200: isaNet(annualGross, 200 * 10000) / 12,
      isa400: isaNet(annualGross, 400 * 10000) / 12
    };

    return {
      sumW: sumW, items: items, weightedYield: weightedYield,
      annualGross: annualGross, monthlyGross: annualGross / 12,
      annualNet: annualNet, monthlyNet: monthlyNet, tax: tax,
      goalWon: goalWon, rate: rate, needPrincipal: needPrincipal, comp: comp,
      principalWon: principalWon
    };
  }

  /* ---------- 도넛 차트 (분류별) ---------- */
  function renderDonut(c) {
    var box = $("fireDonut");
    if (!box) return;
    var groups = [], byId = {};
    for (var i = 0; i < c.items.length; i++) {
      var it = c.items[i];
      if (it.eff <= 0) continue;
      if (!byId[it.cat]) {
        byId[it.cat] = { id: it.cat, name: (CAT_BY_ID[it.cat] || {}).name || it.cat, color: it.color, eff: 0, monthlyGross: 0 };
        groups.push(byId[it.cat]);
      }
      byId[it.cat].eff += it.eff;
      byId[it.cat].monthlyGross += it.monthlyGross;
    }
    var r = 70, C = 2 * Math.PI * r, offset = 0;
    var html = ['<svg viewBox="0 0 200 200" aria-hidden="true" focusable="false">'];
    html.push('<circle cx="100" cy="100" r="70" fill="none" stroke="#162034" stroke-width="24"/>');
    for (var g = 0; g < groups.length; g++) {
      var gr = groups[g];
      if (gr.eff <= 0) continue;
      var len = C * gr.eff / 100;
      html.push(
        '<circle cx="100" cy="100" r="70" fill="none" stroke="' + gr.color +
        '" stroke-width="24" stroke-dasharray="' + len.toFixed(2) + " " + (C - len).toFixed(2) +
        '" stroke-dashoffset="' + (-offset).toFixed(2) + '" transform="rotate(-90 100 100)"/>'
      );
      offset += len;
    }
    html.push('<text x="100" y="97" text-anchor="middle" font-size="25" font-weight="800" fill="#e8eef8">' + c.weightedYield.toFixed(2) + '%</text>');
    html.push('<text x="100" y="119" text-anchor="middle" font-size="10.5" fill="#93a3b8">가중 평균 분배율</text>');
    html.push('</svg>');
    box.innerHTML = html.join("");
    box.setAttribute("aria-label", "선택 상품의 분류별 비중 도넛 차트. 가중평균 최근 1년 분배율 " + c.weightedYield.toFixed(2) + "%");

    var lg = $("fireDonutLegend");
    if (!lg) return;
    var out = [];
    for (var j = 0; j < groups.length; j++) {
      var a = groups[j];
      out.push(
        '<li><span class="fire-dot" style="--c:' + a.color + '"></span>' +
        '<span class="nm">' + esc(a.name) + '</span>' +
        '<span class="pct">' + a.eff.toFixed(1) + '%</span>' +
        '<span class="amt">· ' + manWon1(a.monthlyGross) + '</span></li>'
      );
    }
    if (!out.length) out.push('<li><span class="nm">고른 상품이 없습니다</span></li>');
    lg.innerHTML = out.join("");
  }

  /* ---------- 월 현금흐름 막대 비교 ---------- */
  function renderBars(c) {
    var goalMonth = c.goalWon;
    var rows = [
      { label: "세전", val: c.monthlyGross, cls: "is-gross" },
      { label: "일반계좌 세후", val: c.comp.general, cls: state.account === "general" ? "is-active" : "" },
      { label: "연금저축·IRP 세후", val: c.comp.pension, cls: state.account === "pension" ? "is-active" : "" },
      { label: "ISA 일반형 세후", val: c.comp.isa200, cls: (state.account === "isa" && state.isaType === 200) ? "is-active" : "" },
      { label: "ISA 서민형 세후", val: c.comp.isa400, cls: (state.account === "isa" && state.isaType === 400) ? "is-active" : "" }
    ];
    var maxV = Math.max(c.monthlyGross, goalMonth, 1);
    var scaleMax = maxV * 1.05;
    var goalPos = Math.max(0, Math.min(100, (goalMonth / scaleMax) * 100));
    var html = [];
    for (var i = 0; i < rows.length; i++) {
      var r = rows[i];
      var w = Math.max(0, Math.min(100, (r.val / scaleMax) * 100));
      html.push(
        '<div class="fire-bar-row ' + r.cls + '">' +
        '<span class="fire-bar-k">' + r.label + '</span>' +
        '<div class="fire-bar-track">' +
        '<span class="fire-bar-fill" style="width:' + w.toFixed(1) + '%"></span>' +
        '<span class="fire-goal-line" style="left:' + goalPos.toFixed(1) + '%"></span>' +
        '</div>' +
        '<span class="fire-bar-v">' + manWon1(r.val) + '</span>' +
        '</div>'
      );
    }
    var bars = $("fireBars");
    if (bars) bars.innerHTML = html.join("");
    setText("fireBarsNote", "막대 길이는 가장 큰 금액을 기준으로 비교한 값입니다. 목표 월 생활비는 " + manWon1(goalMonth) + "이고, 점선이 그 위치입니다. 연금저축·IRP는 위에서 고른 연금소득세율(" + state.pensionRate + "%)을 기준으로 계산했습니다.");
  }

  /* ---------- 선택 종목별 표 ---------- */
  function renderTable(c) {
    var body = $("fireBreakBody");
    if (!body) return;
    var rows = [];
    for (var i = 0; i < c.items.length; i++) {
      var a = c.items[i];
      var share = c.monthlyGross > 0 ? a.monthlyGross / c.monthlyGross : 0;
      rows.push(
        '<tr><td><span class="fire-dot" style="--c:' + a.color + '"></span>' + esc(a.name) +
        ' <span class="small muted">' + esc(a.ticker) + '</span></td>' +
        '<td>' + a.eff.toFixed(1) + '%</td>' +
        '<td>' + a.yieldPct.toFixed(2) + '%</td>' +
        '<td>' + eokman(a.alloc) + '</td>' +
        '<td>' + manWon1(a.monthlyGross) + '</td>' +
        '<td>' + manWon1(c.monthlyNet * share) + '</td></tr>'
      );
    }
    if (!rows.length) rows.push('<tr><td colspan="6">고른 상품이 없습니다. 「ETF 편집 & 백테스트」 탭에서 상품을 골라 주세요.</td></tr>');
    rows.push(
      '<tr class="is-current"><td>합계 · 가중평균</td>' +
      '<td>' + (c.sumW > 0 ? "100.0%" : "0.0%") + '</td>' +
      '<td>' + c.weightedYield.toFixed(2) + '%</td>' +
      '<td>' + eokman(c.principalWon) + '</td>' +
      '<td>' + manWon1(c.monthlyGross) + '</td>' +
      '<td>' + manWon1(c.monthlyNet) + '</td></tr>'
    );
    body.innerHTML = rows.join("");
  }

  /* ======================================================================
     금융소득종합과세 계산기 (다른 수입 0원 기준) — 2026-12-28
     ====================================================================== */
  /* 실효세율 그래프 (2026-12-28 리디자인)
     - viewBox 폭 = 차트 컨테이너의 실제 폭(px)이라 글자·선이 확대/축소되지 않고 주변 본문과 같은 크기(11px)로 보인다.
     - 높이는 데스크톱 256px · 좁은 화면 212px 고정 → 슬림한 와이드 카드 비율.
     - 알약 배지는 렌더 직후 financeTaxPillsLayout()이 실제 글자 폭을 재서 폭·X 위치를 맞춘다(가장자리 잘림 방지). */
  function financeTaxChartSvg(r, W) {
    var narrow = W < 560;
    var H = narrow ? 212 : 256;
    var ml = narrow ? 38 : 46, mr = narrow ? 12 : 14;
    var mt = narrow ? 36 : 40, mb = narrow ? 28 : 32;
    var pw = W - ml - mr, ph = H - mt - mb;
    var xmin = FIN_GRAPH_MIN, xmax = FIN_GRAPH_MAX;
    var ymin = 0.145, ymax = 0.30;
    var cross = financeTaxCrossover();
    var fs = 11;
    var baseY = mt + ph;
    var X = function (v) { return ml + (Math.min(xmax, Math.max(xmin, v)) - xmin) / (xmax - xmin) * pw; };
    var Y = function (rate) { return baseY - (Math.min(ymax, Math.max(ymin, rate)) - ymin) / (ymax - ymin) * ph; };
    var out = ['<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" height="' + H + '" aria-hidden="true" focusable="false" data-w="' + W + '" data-ml="' + ml + '" data-mr="' + mr + '">'];
    out.push('<defs>' +
      '<linearGradient id="fxTaxOrange" gradientUnits="userSpaceOnUse" x1="0" y1="' + mt + '" x2="0" y2="' + baseY + '">' +
      '<stop offset="0%" stop-color="#f59e0b" stop-opacity="0.28"/><stop offset="100%" stop-color="#f59e0b" stop-opacity="0"/></linearGradient>' +
      '<linearGradient id="fxTaxZero" gradientUnits="userSpaceOnUse" x1="0" y1="' + mt + '" x2="0" y2="' + baseY + '">' +
      '<stop offset="0%" stop-color="#10b981" stop-opacity="0.14"/><stop offset="100%" stop-color="#10b981" stop-opacity="0.025"/></linearGradient>' +
      '</defs>');
    // ① 추가 세금 0원 구간(2,000만 ~ 8,120만) — 아주 연한 에메랄드 세로 음영
    out.push('<rect x="' + ml + '" y="' + mt + '" width="' + (X(cross) - ml).toFixed(1) + '" height="' + ph + '" fill="url(#fxTaxZero)"/>');
    // ② Y 눈금 4개 — 가는 점선 + 연한 회색 라벨 (15.4%는 원천징수 기준선이라 조금 밝게)
    var yticks = [[0.154, "15.4%"], [0.20, "20%"], [0.25, "25%"], [0.28, "28%"]];
    for (var yi = 0; yi < yticks.length; yi++) {
      var gy = Y(yticks[yi][0]);
      var isBase = yi === 0;
      out.push('<line x1="' + ml + '" y1="' + gy.toFixed(1) + '" x2="' + (W - mr) + '" y2="' + gy.toFixed(1) + '" stroke="' + (isBase ? "rgba(148,163,184,0.42)" : "rgba(148,163,184,0.15)") + '" stroke-width="1" stroke-dasharray="' + (isBase ? "4 4" : "2 4") + '"/>');
      out.push('<text x="' + (ml - 8) + '" y="' + (gy + fs * 0.36).toFixed(1) + '" text-anchor="end" font-size="' + fs + '" fill="' + (isBase ? "#93a3b8" : "#66788f") + '">' + yticks[yi][1] + '</text>');
    }
    // ③ X 축선 + 8,120만 교차점 세로 점선 (내 위치 점선과 3px 안에 겹치면 교차점선은 생략)
    out.push('<line x1="' + ml + '" y1="' + baseY + '" x2="' + (W - mr) + '" y2="' + baseY + '" stroke="rgba(148,163,184,0.22)" stroke-width="1"/>');
    var meX = r.income > 0 ? X(r.income) : null;
    if (meX == null || Math.abs(meX - X(cross)) >= 3) {
      out.push('<line x1="' + X(cross).toFixed(1) + '" y1="' + mt + '" x2="' + X(cross).toFixed(1) + '" y2="' + baseY + '" stroke="rgba(52,211,153,0.45)" stroke-width="1" stroke-dasharray="3 3"/>');
    }
    // ④ 실효세율 곡선 — 세금이 생기는 구간(8,120만 ~ 2억) 아래만 오렌지 그라데이션으로 채운다
    var pts = [], v;
    for (v = xmin; v <= xmax + 1; v += 2000000) pts.push(Math.min(v, xmax));
    pts.push(cross);
    pts = pts.filter(function (x, i) { return i === 0 || x !== pts[i - 1]; }).sort(function (a, b) { return a - b; });
    var dLine = "", dArea = "";
    for (var pi = 0; pi < pts.length; pi++) {
      var rr = financeTax(pts[pi]);
      var pt = X(pts[pi]).toFixed(1) + "," + Y(rr.eff).toFixed(1);
      dLine += (pi === 0 ? "M" : "L") + pt;
      if (pts[pi] >= cross) dArea += (dArea === "" ? "M" : "L") + pt;
    }
    dArea += "L" + (W - mr).toFixed(1) + "," + baseY + "L" + X(cross).toFixed(1) + "," + baseY + "Z";
    out.push('<path d="' + dArea + '" fill="url(#fxTaxOrange)"/>');
    out.push('<path d="' + dLine + '" fill="none" stroke="#f59e0b" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>');
    // ⑤ '추가 세금 0원 · ~8,120만' 알약 배지 — 플롯 왼쪽 위 빈 여백(곡선과 겹치지 않음)
    //    좁은 화면에서는 에메랄드 영역(≈87px) 안에 들어가도록 두 줄로 나눠 쓴다.
    var zTop = mt + (narrow ? 7 : 10), zH = narrow ? 34 : 22;
    var crossMan = (cross / 1e4).toLocaleString("ko-KR") + "만";
    out.push('<g data-fxp="zero" data-x="' + (ml + 7) + '" data-pad="' + (narrow ? 8 : 10) + '">' +
      '<rect x="0" y="' + zTop + '" width="0" height="' + zH + '" rx="' + (narrow ? 11 : zH / 2) + '" fill="rgba(16,185,129,0.14)" stroke="rgba(52,211,153,0.36)" stroke-width="1"/>' +
      (narrow
        ? '<text x="0" y="' + (zTop + 14.5).toFixed(1) + '" font-size="10.5" font-weight="700" fill="#6ee7b7">추가 세금 0원</text>' +
          '<text x="0" y="' + (zTop + 27).toFixed(1) + '" font-size="10" font-weight="600" fill="#34d399">~' + crossMan + '</text>'
        : '<text x="0" y="' + (zTop + zH / 2 + fs * 0.36).toFixed(1) + '" font-size="' + fs + '" font-weight="700" fill="#6ee7b7">추가 세금 0원 · ~' + crossMan + '</text>') +
      '</g>');
    // ⑥ 내 위치 — 가는 점선 가이드 + 글로우 링 + 흰 테두리 파란 점 + 위쪽 알약 배지
    if (r.income > 0) {
      var mx = X(r.income), my = Y(r.eff);
      var meH = narrow ? 21 : 24, meTop = narrow ? 2 : 3, meFs = narrow ? 11.2 : 11.5;
      out.push('<line x1="' + mx.toFixed(1) + '" y1="' + (meTop + meH) + '" x2="' + mx.toFixed(1) + '" y2="' + baseY + '" stroke="rgba(56,189,248,0.65)" stroke-width="1.1" stroke-dasharray="3 3"/>');
      out.push('<path d="M' + (mx - 11).toFixed(1) + ',' + my.toFixed(1) + 'a11,11 0 1,0 22,0a11,11 0 1,0 -22,0" fill="rgba(56,189,248,0.15)" stroke="rgba(56,189,248,0.35)" stroke-width="1"/>');
      out.push('<circle cx="' + mx.toFixed(1) + '" cy="' + my.toFixed(1) + '" r="4.2" fill="#38bdf8" stroke="#ffffff" stroke-width="1.7"/>');
      out.push('<g data-fxp="me" data-mx="' + mx.toFixed(1) + '" data-pad="11">' +
        '<rect x="0" y="' + meTop + '" width="0" height="' + meH + '" rx="' + (meH / 2) + '" fill="#0d2436" stroke="rgba(56,189,248,0.6)" stroke-width="1"/>' +
        '<text x="0" y="' + (meTop + meH / 2 + meFs * 0.36).toFixed(1) + '" font-size="' + meFs + '">' +
        '<tspan font-size="' + (meFs - 1.3).toFixed(1) + '" font-weight="600" fill="#7dd3fc">내 위치 </tspan>' +
        '<tspan font-weight="800" fill="#e0f2fe">' + esc(incomeShort(r.income) + " · " + (r.eff * 100).toFixed(1) + "%") + '</tspan></text>' +
        '</g>');
    }
    // ⑦ X 눈금 — 아주 좁을 때만 5천만을 빼고 1억을 오른쪽 정렬로 밀어 겹침 0 (8,120만만 에메랄드 강조)
    var compactTick = pw < 345;
    var xt = compactTick
      ? [[xmin, "2천만", "start", 0, 0], [cross, "8,120만", "middle", 1, 0], [100000000, "1억", "start", 0, 3], [150000000, "1.5억", "middle", 0, 0], [xmax, "2억", "end", 0, 0]]
      : [[xmin, "2천만", "start", 0, 0], [50000000, "5천만", "middle", 0, 0], [cross, "8,120만", "middle", 1, 0], [100000000, "1억", "middle", 0, 0], [150000000, "1.5억", "middle", 0, 0], [xmax, "2억", "end", 0, 0]];
    var xLy = H - (narrow ? 9 : 11);
    for (var xi = 0; xi < xt.length; xi++) {
      out.push('<text x="' + (X(xt[xi][0]) + xt[xi][4]).toFixed(1) + '" y="' + xLy.toFixed(1) + '" text-anchor="' + xt[xi][2] + '" font-size="' + (xt[xi][3] ? fs + 0.5 : fs) + '" font-weight="' + (xt[xi][3] ? 700 : 500) + '" fill="' + (xt[xi][3] ? "#34d399" : "#66788f") + '">' + xt[xi][1] + '</text>');
    }
    out.push('</svg>');
    return out.join("");
  }

  /* 알약 배지(추가 세금 0원 · 내 위치) 폭·X 보정 — 실제 글자 폭을 잰 뒤 rect를 맞춘다.
     '내 위치' 배지는 mx 기준 가운데 정렬이되 플롯 좌우(ml ~ W-mr) 밖으로 나가지 않게 잘라낸다. */
  function financeTaxPillsLayout(chartEl) {
    var svg = chartEl.querySelector("svg");
    if (!svg) return;
    var W = +svg.getAttribute("data-w") || 0;
    var ml = +svg.getAttribute("data-ml") || 0;
    var mr = +svg.getAttribute("data-mr") || 0;
    var gs = svg.querySelectorAll("g[data-fxp]");
    for (var i = 0; i < gs.length; i++) {
      var g = gs[i], rect = g.querySelector("rect"), texts = g.querySelectorAll("text");
      if (!rect || !texts.length) continue;
      var tw = 0;
      for (var k = 0; k < texts.length; k++) {
        var tk = 0;
        try { tk = texts[k].getComputedTextLength(); } catch (e) { tk = 0; }
        if (!(tk > 0)) tk = texts[k].textContent.length * 10;
        if (tk > tw) tw = tk;
      }
      var pad = +g.getAttribute("data-pad") || 10;
      var bw = Math.ceil(tw + pad * 2);
      var bx;
      if (g.getAttribute("data-fxp") === "me") {
        var mx = +g.getAttribute("data-mx") || 0;
        bx = mx - bw / 2;
        bx = Math.min(W - mr - bw, Math.max(ml, bx));
      } else {
        bx = +g.getAttribute("data-x") || 0;
        if (bx + bw > W - mr) bx = Math.max(ml, W - mr - bw);
      }
      rect.setAttribute("x", bx.toFixed(1));
      rect.setAttribute("width", bw);
      for (var m = 0; m < texts.length; m++) texts[m].setAttribute("x", (bx + pad).toFixed(1));
    }
  }

  function renderFinanceTax() {
    var card = $("fire-tax-calc");
    if (!card) return;
    var income = Math.max(0, state.taxIncome * 10000);
    var r = financeTax(income);
    var cross = financeTaxCrossover();

    // 입력·체크 상태 동기화
    var sync = $("fireTaxSync"), inc = $("fireTaxIncome"), rng = $("fireTaxIncomeRange");
    if (sync) sync.checked = !!state.taxSync;
    if (inc && document.activeElement !== inc) inc.value = state.taxIncome;
    if (rng) rng.value = Math.min(30000, Math.max(0, state.taxIncome));
    var qbtns = document.querySelectorAll("[data-fire-tax]");
    for (var q = 0; q < qbtns.length; q++) {
      var qv = Number(qbtns[q].getAttribute("data-fire-tax"));
      qbtns[q].setAttribute("aria-pressed", (!state.taxSync && qv === state.taxIncome) ? "true" : "false");
    }
    var syncBtn = $("fireTaxSyncBtn");
    if (syncBtn) syncBtn.setAttribute("aria-pressed", state.taxSync ? "true" : "false");

    // 핵심 숫자 4개
    setText("fireTaxKpiIncome", income > 0 ? eokman(income) : "0원");
    setText("fireTaxKpiIncomeSub", state.taxSync
      ? "내 포트폴리오의 연 세전 분배금 자동 연동 (일반계좌 기준)"
      : "직접 입력값 · 이자+배당 합계, 다른 종합소득 0원 가정");

    var resEl = $("fireTaxKpiResult");
    if (income <= 0) {
      if (resEl) { resEl.textContent = "—"; resEl.className = "v fire-tax-result"; }
      setText("fireTaxKpiResultSub", "금융소득을 입력하면 계산됩니다");
    } else if (!r.over) {
      if (resEl) { resEl.textContent = "종합과세 대상 아님"; resEl.className = "v fire-tax-result is-none"; }
      setText("fireTaxKpiResultSub", "2,000만 원 이하 — 15.4% 원천징수로 납세 종결 (추가 세금 0원)");
    } else if (r.extra < 1) {
      if (resEl) { resEl.textContent = "추가 세금 0원!"; resEl.className = "v fire-tax-result is-zero"; }
      setText("fireTaxKpiResultSub", "최종 세액 " + wonShort(r.total) + " · A " + wonShort(r.a) + " vs B " + wonShort(r.b) + " → " + r.method + " 적용");
    } else {
      if (resEl) { resEl.textContent = "추가 세금 +" + wonShort(r.extra); resEl.className = "v fire-tax-result is-plus"; }
      setText("fireTaxKpiResultSub", "최종 세액 " + wonShort(r.total) + " (국세 " + wonShort(r.national) + " + 지방세 " + wonShort(r.local) + ") · " + r.method + " 적용");
    }

    if (income <= 0) {
      setText("fireTaxKpiEff", "—");
      setText("fireTaxKpiEffSub", "금융소득을 입력하면 계산됩니다");
    } else {
      setText("fireTaxKpiEff", (r.eff * 100).toFixed(1) + "%");
      setText("fireTaxKpiEffSub", "국세+지방세 " + wonShort(r.total) + " ÷ 금융소득 " + eokman(r.income) +
        (r.extra >= 1 ? " · 원천징수 15.4%보다 +" + (r.eff * 100 - 15.4).toFixed(1) + "%p" : " · 원천징수 15.4%와 같음"));
    }
    setText("fireTaxKpiMonthly", income > 0 ? wonShort(r.monthlyNet) : "0원");
    setText("fireTaxKpiMonthlySub", income > 0
      ? "연 세후 " + wonShort(r.net) + " ÷ 12개월 · 세금 " + wonShort(r.total)
      : "금융소득을 입력하면 계산됩니다");

    // 계산식·원천징수·추가 납부 안내
    var fEl = $("fireTaxFormula");
    if (fEl) {
      if (income <= 0) {
        fEl.innerHTML = "금융소득을 입력하거나 위 <strong>빠른 선택</strong> 버튼을 눌러 보세요.";
      } else if (!r.over) {
        fEl.innerHTML = "<strong>금융소득 " + eokman(income) + "은 2,000만 원 이하</strong> — 종합과세 대상이 아닙니다. 소득세 14% + 지방소득세 1.4% = <strong>15.4% 원천징수</strong>로 납세가 끝납니다.";
      } else {
        fEl.innerHTML = "<strong>방식 A(종합과세)</strong> = 2,000만×14%(280만) + (" + eokman(r.income - COMP_TAX_LIMIT) + " − 기본공제 150만) × 기본세율 = <strong>" + wonShort(r.a) + "</strong> · " +
          "<strong>방식 B(분리과세)</strong> = " + eokman(r.income) + "×14% = <strong>" + wonShort(r.b) + "</strong> → 더 큰 <strong>" + (r.method === "A" ? "방식 A" : "방식 B") + "</strong> 적용" +
          (r.extra < 1 ? " → 원천징수 15.4%와 같아 <strong>추가 세금 0원</strong>" : " → 5월 추가 납부 <strong>+" + wonShort(r.extra) + "</strong>");
      }
    }
    var wEl = $("fireTaxWithheldLine");
    if (wEl) {
      if (income <= 0) {
        wEl.innerHTML = "";
      } else if (r.extra < 1) {
        wEl.innerHTML = "원천징수 15.4%로 미리 낸 세금 <strong>" + wonShort(r.withheld) + "</strong> → 최종 세액과 같아 <strong>5월에 더 낼 세금이 없습니다(0원)</strong>";
      } else {
        wEl.innerHTML = "원천징수 15.4%로 미리 낸 세금 <strong>" + wonShort(r.withheld) + "</strong> → 최종 세액 " + wonShort(r.total) + " → <strong>5월에 추가 납부 +" + wonShort(r.extra) + "</strong>";
      }
    }

    // 그래프 — 컨테이너 실제 폭(px)을 viewBox 폭으로 넘겨 1:1 크기로 그린다
    var chartEl = $("fireTaxChart");
    if (chartEl) {
      var chartW = Math.round(chartEl.clientWidth || 0);
      if (chartW < 240) chartW = 640;
      chartEl.innerHTML = financeTaxChartSvg(r, chartW);
      financeTaxPillsLayout(chartEl);
      if (income > 0) {
        chartEl.setAttribute("aria-label", "연 금융소득 구간별 실효세율 그래프. 현재 금융소득 " + eokman(income) + ", 실효세율 " + (r.eff * 100).toFixed(1) + "%. 2,000만 원 초과 " + incomeShort(cross) + " 원까지는 추가 세금 0원, 이후 실효세율이 올라갑니다.");
      }
    }
    var cn = $("fireTaxChartNote");
    if (cn) {
      if (income <= 0) cn.textContent = "금융소득을 입력하면 내 위치가 그래프에 표시됩니다.";
      else if (r.income <= COMP_TAX_LIMIT) cn.textContent = "현재 금융소득 " + eokman(income) + "은 2,000만 원 이하 — 종합과세 대상이 아닙니다. 파란 점은 그래프 시작점(2,000만 원)에 맞춰 표시했습니다.";
      else if (r.income > FIN_GRAPH_MAX) cn.textContent = "현재 금융소득 " + eokman(income) + "은 그래프 범위(2억 원)를 넘어 오른쪽 끝에 표시했습니다. 실효세율 " + (r.eff * 100).toFixed(1) + "%.";
      else if (r.extra < 1) cn.textContent = "현재 금융소득 " + eokman(income) + "은 아직 '추가 세금 0원' 구간(2,000만 ~ " + incomeShort(cross) + " 원)입니다. 실효세율은 원천징수 15.4% 그대로입니다.";
      else cn.textContent = "현재 금융소득 " + eokman(income) + "은 '추가 세금 발생' 구간입니다. 실효세율 " + (r.eff * 100).toFixed(1) + "% (원천징수 15.4% + " + (r.eff * 100 - 15.4).toFixed(1) + "%p).";
    }

    // 구간별 비교표
    var body = $("fireTaxTableBody");
    if (body) {
      var rows = [];
      for (var i = 0; i < TAX_TABLE_LEVELS.length; i++) {
        var lvl = TAX_TABLE_LEVELS[i];
        var tr = financeTax(lvl * 10000);
        var on = Math.abs(lvl * 10000 - income) < 1;
        var lab2 = lvl >= 10000 ? ((lvl % 10000 === 0) ? (lvl / 10000) + "억 원" : Math.floor(lvl / 10000) + "억 " + comma(lvl % 10000) + "만 원") : comma(lvl) + "만 원";
        rows.push(
          '<tr' + (on ? ' class="is-current"' : '') + '><td>' + lab2 + '</td>' +
          '<td>' + wonShort(tr.a) + '</td>' +
          '<td>' + wonShort(tr.b) + '</td>' +
          '<td>' + wonShort(tr.total) + '</td>' +
          '<td>' + (tr.eff * 100).toFixed(1) + '%</td>' +
          '<td>' + (tr.extra < 1 ? "0원" : "+" + wonShort(tr.extra)) + '</td></tr>'
        );
      }
      body.innerHTML = rows.join("");
    }
  }

  /* ======================================================================
     카드 선택 UI
     ====================================================================== */
  function priceAt(item, date) {
    var arr = item.prices;
    if (!arr || !arr.length) return null;
    var lo = 0, hi = arr.length - 1, ans = -1;
    while (lo <= hi) {
      var mid = (lo + hi) >> 1;
      if (arr[mid][0] <= date) { ans = mid; lo = mid + 1; } else hi = mid - 1;
    }
    return ans >= 0 ? arr[ans][1] : null;
  }
  function fxAt(date) {
    var arr = FX_HISTORY;
    if (!arr.length) return DATA && DATA.fx ? DATA.fx.usdkrw : 1350;
    var lo = 0, hi = arr.length - 1, ans = -1;
    while (lo <= hi) {
      var mid = (lo + hi) >> 1;
      if (arr[mid][0] <= date) { ans = mid; lo = mid + 1; } else hi = mid - 1;
    }
    return ans >= 0 ? arr[ans][1] : arr[0][1];
  }

  function buildPicker() {
    var box = $("firePicker");
    if (!box) return;
    var html = [];
    for (var c = 0; c < CATS.length; c++) {
      var cat = CATS[c];
      html.push('<div class="fire-cat" data-cat="' + cat.id + '">');
      html.push('<div class="fire-cat-head">' +
        '<span class="fire-dot" style="--c:' + cat.color + '"></span>' +
        '<div class="fire-cat-title"><strong>' + esc(cat.name) + '</strong>' +
        '<span class="fire-cat-basis">' + esc(cat.basis || "") + '</span></div>' +
        '<span class="fire-cat-sum" data-cat-sum="' + cat.id + '">선택 없음</span>' +
        '</div>');
      html.push('<p class="fire-cat-desc">' + esc(cat.desc || "") + '</p>');
      html.push('<div class="fire-cards">');
      for (var i = 0; i < cat.items.length; i++) {
        var tk = cat.items[i];
        var it = ITEMS[tk];
        if (!it) continue;
        var yTxt = it.ttmYield > 0 ? it.ttmYield.toFixed(2) + "%" : "—";
        html.push(
          '<div class="fire-pick" role="button" tabindex="0" data-pick="' + esc(tk) + '" aria-pressed="false" style="--c:' + cat.color + '" title="' + esc(it.nameEn || it.name) + '">' +
          '<div class="fp-top"><span class="fp-tick">' + esc(tk) + '</span><span class="fp-mark" aria-hidden="true">＋</span></div>' +
          '<strong class="fp-name">' + esc(it.name) + '</strong>' +
          '<span class="fp-meta"><b>' + priceStr(it) + '</b><span class="fp-dot">·</span>최근 1년 분배율 <b>' + yTxt + '</b></span>' +
          '<span class="fp-sub">' + esc(it.size || "") + ' · ' + esc(it.freq || "") + (it.fee && it.fee !== "—" ? " · 보수 " + esc(it.fee) : "") + '</span>' +
          '<span class="fp-note">' + esc(it.note || "") + '</span>' +
          '<div class="fp-w" data-fp-w="' + esc(tk) + '" hidden>' +
          '<label class="fp-ctrl"><span>비중</span>' +
          '<input type="range" data-fp-range="' + esc(tk) + '" min="0" max="100" step="1" value="0" aria-label="' + esc(it.name) + ' 비중 조절">' +
          '<input class="input" type="number" inputmode="numeric" data-fp-num="' + esc(tk) + '" min="0" max="100" step="1" value="0" aria-label="' + esc(it.name) + ' 비중 (%)">' +
          '<span class="fire-unit">%</span></label>' +
          '</div>' +
          '</div>'
        );
      }
      html.push('</div></div>');
    }
    box.innerHTML = html.join("");

    // 카드 클릭/키보드
    var cards = box.querySelectorAll("[data-pick]");
    for (var k = 0; k < cards.length; k++) {
      (function (card) {
        var tk = card.getAttribute("data-pick");
        card.addEventListener("click", function (e) {
          if (e.target && e.target.closest && e.target.closest(".fp-w")) return; // 비중 조절은 선택 토글이 아님
          togglePick(tk);
        });
        card.addEventListener("keydown", function (e) {
          if (e.target && e.target.closest && e.target.closest(".fp-w")) return;
          if (e.key === "Enter" || e.key === " ") {
            e.preventDefault();
            togglePick(tk);
          }
        });
      })(cards[k]);
    }
    // 비중 입력
    var ranges = box.querySelectorAll("[data-fp-range]");
    for (var r = 0; r < ranges.length; r++) {
      (function (el) {
        var tk = el.getAttribute("data-fp-range");
        var nEl = box.querySelector('[data-fp-num="' + tk + '"]');
        el.addEventListener("input", function () {
          state.weights[tk] = num(el.value, 0, 100, 0);
          if (nEl) nEl.value = state.weights[tk];
          clearPresetPressed();
          updateAndSave();
        });
        el.addEventListener("click", function (e) { e.stopPropagation(); });
      })(ranges[r]);
    }
    var nums = box.querySelectorAll("[data-fp-num]");
    for (var n = 0; n < nums.length; n++) {
      (function (el) {
        var tk = el.getAttribute("data-fp-num");
        var rEl = box.querySelector('[data-fp-range="' + tk + '"]');
        el.addEventListener("input", function () {
          var v = num(el.value, 0, 100, 0);
          state.weights[tk] = v;
          if (rEl) rEl.value = v;
          clearPresetPressed();
          updateAndSave();
        });
        el.addEventListener("change", function () {
          var v = num(el.value, 0, 100, 0);
          el.value = v;
          if (state.weights[tk] !== v) {
            state.weights[tk] = v;
            updateAndSave();
          }
        });
        el.addEventListener("click", function (e) { e.stopPropagation(); });
      })(nums[n]);
    }
  }

  function togglePick(tk) {
    if (!ITEMS[tk]) return;
    if (has(state.weights, tk)) {
      delete state.weights[tk];
    } else {
      var it = ITEMS[tk];
      // 같은 분류에 이미 담은 상품이 있으면 분류 합계를 나눠 갖는다 (합계 유지)
      var picks = orderedPicks();
      var same = [];
      for (var i = 0; i < picks.length; i++) {
        if (picks[i].item.cat === it.cat && picks[i].w > 0) same.push(picks[i]);
      }
      var catW = 0;
      for (var s = 0; s < same.length; s++) catW += same[s].w;
      if (same.length && catW > 0) {
        var n = same.length + 1;
        var newW = Math.max(1, Math.round(catW / n));
        var remain = catW - newW;
        var used = 0, maxIdx = 0, maxV = -1;
        var vals = [];
        for (var j = 0; j < same.length; j++) {
          var v = Math.round(same[j].w / catW * remain);
          vals.push(v);
          used += v;
          if (v > maxV) { maxV = v; maxIdx = j; }
        }
        vals[maxIdx] = Math.max(0, vals[maxIdx] + (remain - used));
        for (var k = 0; k < same.length; k++) state.weights[same[k].item.ticker] = vals[k];
        state.weights[tk] = newW;
      } else {
        state.weights[tk] = 10;
      }
    }
    clearPresetPressed();
    updateAndSave();
  }

  function syncCards() {
    var box = $("firePicker");
    if (!box) return;
    var cards = box.querySelectorAll("[data-pick]");
    for (var i = 0; i < cards.length; i++) {
      var card = cards[i];
      var tk = card.getAttribute("data-pick");
      var on = has(state.weights, tk);
      card.classList.toggle("is-on", on);
      card.setAttribute("aria-pressed", on ? "true" : "false");
      var mark = card.querySelector(".fp-mark");
      if (mark) mark.textContent = on ? "✓" : "＋";
      var wbox = card.querySelector(".fp-w");
      if (wbox) wbox.hidden = !on;
      if (on) {
        var v = state.weights[tk];
        var r = card.querySelector("[data-fp-range]");
        var n = card.querySelector("[data-fp-num]");
        if (r && document.activeElement !== r) r.value = v;
        if (n && document.activeElement !== n) n.value = v;
      }
    }
    for (var c = 0; c < CATS.length; c++) {
      var cat = CATS[c];
      var sum = 0, cnt = 0;
      for (var k = 0; k < cat.items.length; k++) {
        var t = cat.items[k];
        if (has(state.weights, t)) { cnt++; sum += state.weights[t]; }
      }
      var el = box.querySelector('[data-cat-sum="' + cat.id + '"]');
      if (el) el.textContent = cnt ? ("선택 " + cnt + "개 · 비중 " + round1(sum).toLocaleString("ko-KR") + "%") : "선택 없음";
    }
  }

  /* ---------- 담은 상품 목록 (오른쪽 카드) ---------- */
  function syncPicked(c) {
    var list = $("firePicked");
    if (!list) return;
    var out = [];
    for (var i = 0; i < c.items.length; i++) {
      var it = c.items[i];
      out.push(
        '<li class="fire-picked-row">' +
        '<span class="fire-dot" style="--c:' + it.color + '"></span>' +
        '<span class="nm">' + esc(it.name) + '</span>' +
        '<span class="w">' + round1(it.w).toLocaleString("ko-KR") + '%</span>' +
        '<button type="button" class="fire-picked-x" data-fire-remove="' + esc(it.ticker) + '" aria-label="' + esc(it.name) + ' 빼기" title="빼기">×</button>' +
        '</li>'
      );
    }
    if (!out.length) out.push('<li class="fire-picked-empty">아직 고른 상품이 없습니다. 아래 카드를 눌러 담아 보세요.</li>');
    var html = out.join("");
    setText("firePickedCount", c.items.length + "개");
    // 같은 내용이면 다시 그리지 않는다 (입력칸 blur→change 때 버튼이 바뀌어 클릭이 씹히지 않게)
    if (list.__html === html) return;
    list.__html = html;
    list.innerHTML = html;

    var xs = list.querySelectorAll("[data-fire-remove]");
    for (var k = 0; k < xs.length; k++) {
      (function (el) {
        el.addEventListener("click", function () {
          var tk = el.getAttribute("data-fire-remove");
          if (has(state.weights, tk)) {
            delete state.weights[tk];
            clearPresetPressed();
            updateAndSave();
          }
        });
      })(xs[k]);
    }
  }

  /* ======================================================================
     화면 갱신 (01 · 03)
     ====================================================================== */
  function update() {
    if (!DATA) return;
    readInputs();
    var c = compute();
    lastCalc = c;

    // 비중 합계·정규화 안내
    setText("fireWeightSum", round1(c.sumW).toLocaleString("ko-KR"));
    var note = $("fireNormNote");
    if (note) {
      if (c.sumW <= 0) {
        note.textContent = "비중 합계가 0%입니다 — 카드를 눌러 상품을 담아 주세요";
        note.className = "fire-norm-note is-warn";
      } else if (Math.abs(c.sumW - 100) < 0.05) {
        note.textContent = "합계 100% — 입력한 비중을 그대로 적용합니다";
        note.className = "fire-norm-note";
      } else {
        note.textContent = "합계 " + round1(c.sumW) + "% → 100%로 자동 정규화해 계산합니다";
        note.className = "fire-norm-note is-warn";
      }
    }

    // 계좌별 하위 입력 표시
    var pBox = $("firePensionBox"), iBox = $("fireIsaBox");
    if (pBox) pBox.hidden = state.account !== "pension";
    if (iBox) iBox.hidden = state.account !== "isa";

    // 상단 KPI
    setText("fireKpiPrincipal", eokman(c.principalWon));
    setText("fireKpiPrincipalSub", wonStr(c.principalWon));
    setText("fireKpiYield", c.weightedYield.toFixed(2) + "%");
    setText("fireKpiYieldSub", "선택 상품의 최근 1년 실제 분배율 가중평균 (세전)");
    setText("fireKpiMonthly", manWon1(c.monthlyNet));
    setText("fireKpiMonthlySub", "세전 " + manWon1(c.monthlyGross) + " · 연 세금 " + manWon1(c.annualGross - c.annualNet));
    setText("fireKpiRate", (c.rate >= 1000 ? "999+" : c.rate.toFixed(1)) + "%");
    setText("fireKpiRateSub", c.rate >= 100
      ? "목표 달성 — 월 " + manWon1(c.monthlyNet - c.goalWon) + " 여유"
      : "목표 " + manWon1(c.goalWon) + " 대비 부족 " + manWon1(c.goalWon - c.monthlyNet));

    // 프로그레스 바
    setText("fireGoalLabel", state.goal.toLocaleString("ko-KR") + "만 원");
    setText("fireRateNum", c.rate >= 1000 ? "999+" : c.rate.toFixed(1));
    var valBox = $("fireRateVal");
    var fill = $("fireProgressFill");
    var bar = $("fireProgressBar");
    var over = c.rate >= 100;
    var pctFill = Math.max(0, Math.min(100, c.rate));
    if (fill) {
      fill.style.width = pctFill.toFixed(1) + "%";
      fill.className = over ? "fire-progress-fill is-over" : "fire-progress-fill";
    }
    if (valBox) valBox.className = over ? "fire-progress-val is-over" : "fire-progress-val";
    if (bar) {
      bar.setAttribute("aria-valuenow", String(Math.round(pctFill)));
      bar.setAttribute("aria-valuetext", "목표 월 생활비 대비 FIRE 달성률 " + c.rate.toFixed(1) + "%");
    }
    setText("fireProgressGap", over
      ? "목표 달성 · 월 " + manWon1(c.monthlyNet - c.goalWon) + " 여유"
      : "목표까지 월 " + manWon1(c.goalWon - c.monthlyNet) + " 부족");

    var note2;
    if (c.items.length === 0) {
      note2 = "「ETF 편집 & 백테스트」 탭에서 상품을 골라 주세요.";
    } else if (c.sumW <= 0) {
      note2 = "비중 합계가 0%라 현금흐름을 계산할 수 없습니다. 상품 카드의 비중을 올려 주세요.";
    } else if (c.weightedYield <= 0) {
      note2 = "고른 상품의 최근 1년 분배율이 0%입니다. 다른 상품을 함께 골라 보세요.";
    } else if (over) {
      note2 = "현재 목돈으로 목표 월 생활비를 채웁니다. 같은 가정에서 목표를 채우는 데 필요한 목돈은 약 " + eokman(c.needPrincipal) + "입니다.";
    } else {
      var extra = c.needPrincipal - c.principalWon;
      note2 = "같은 가정으로 목표를 채우려면 목돈이 약 " + eokman(c.needPrincipal) + " 필요합니다. 지금 목돈보다 " + eokman(extra) + " 더 있어야 합니다.";
    }
    setText("fireProgressNote", note2);

    // 종합과세 경고 (일반계좌 + 연 2,000만 원 초과)
    var warn = $("fireWarn");
    if (warn) {
      if (state.account === "general" && c.annualGross > COMP_TAX_LIMIT) {
        warn.hidden = false;
        var wt = $("fireWarnText");
        if (wt) wt.innerHTML =
          "연 세전 분배금이 <strong>" + manWon1(c.annualGross) + "</strong>으로 금융소득 2,000만 원을 넘습니다. 다른 이자·배당 소득까지 합치면 " +
          "6~45% 누진세율로 종합과세되어 세금이 더 늘 수 있습니다(원천징수 15.4%는 선납 처리). " +
          "<a href=\"#fire-tax-calc\">💰 세금 계산 탭</a>에서 다른 수입이 0원일 때 추가 세금이 0원인지, 얼마인지 확인하세요. " +
          "ISA·연금저축으로 나눠 담는 방법은 아래 「더 알아보기」의 계좌별 절세 가이드를 참고하세요.";
      } else {
        warn.hidden = true;
      }
    }

    // 금융소득종합과세 계산기: 자동 연동이면 포트폴리오 연 세전 분배금을 따라간다
    if (state.taxSync) state.taxIncome = Math.round(c.annualGross / 10000);
    renderFinanceTax();

    renderDonut(c);
    renderBars(c);
    renderTable(c);
    syncPicked(c);
    syncCards();
    updateBacktest();
    updateHero(c);
    renderProsCons(c);
  }

  /* ======================================================================
     01 요약 · 내 포트폴리오 장단점 분석 & 제언 (2026-12-28)
     선택한 상품·비중·계좌·목돈·목표와 최근 백테스트(lastBt)를 실제로 계산해
     장점 2~3 · 단점 2~3 · 제언 2개를 문장으로 만들고, 성향 배지·지표를 갱신한다.
     투자 권유가 아닌 수치 기반 참고용 분석이다.
     ====================================================================== */
  function pctClean(v) {
    var n = Math.round(v * 10) / 10;
    return (Math.abs(n - Math.round(n)) < 0.05 ? String(Math.round(n)) : n.toFixed(1)) + "%";
  }
  function pcB(t) { return "<b>" + t + "</b>"; }

  function portfolioStats(c) {
    var s = {
      ok: false, n: 0, dollar: 0, krw: 0, cash: 0, cc: 0, krcc: 0, uscc: 0,
      krhd: 0, ushd: 0, dividend: 0, monthly: 0, fee: null, maxItem: null,
      topCat: null, topCatShare: 0, catsUsed: 0, yield: 0
    };
    if (!c || !c.items.length || !(c.sumW > 0)) return s;
    var feeSum = 0, feeW = 0, byCat = {}, catOrder = [];
    for (var i = 0; i < c.items.length; i++) {
      var a = c.items[i];
      if (!(a.eff > 0)) continue;
      s.n++;
      var it = a.item;
      if (it.currency === "USD") s.dollar += a.eff; else s.krw += a.eff;
      if (a.cat === "cash") s.cash += a.eff;
      if (a.cat === "krcc") { s.krcc += a.eff; s.cc += a.eff; }
      if (a.cat === "uscc") { s.uscc += a.eff; s.cc += a.eff; }
      if (a.cat === "krhd") { s.krhd += a.eff; s.dividend += a.eff; }
      if (a.cat === "ushd") { s.ushd += a.eff; s.dividend += a.eff; }
      if (it.freq === "월배당") s.monthly += a.eff;
      var feeStr = String(it.fee == null ? "" : it.fee);
      if (feeStr.indexOf("%") >= 0) {
        var f = parseFloat(feeStr);
        if (isFinite(f)) { feeSum += a.eff * f; feeW += a.eff; }
      }
      if (!s.maxItem || a.eff > s.maxItem.eff) s.maxItem = a;
      if (!has(byCat, a.cat)) { byCat[a.cat] = 0; catOrder.push(a.cat); }
      byCat[a.cat] += a.eff;
    }
    if (!s.n) return s;
    s.ok = true;
    s.catsUsed = catOrder.length;
    for (var k = 0; k < catOrder.length; k++) {
      if (byCat[catOrder[k]] > s.topCatShare) { s.topCatShare = byCat[catOrder[k]]; s.topCat = catOrder[k]; }
    }
    s.fee = feeW > 0 ? feeSum / feeW : null;
    s.yield = c.weightedYield || 0;
    return s;
  }

  function styleBadge(s) {
    if (!s.ok) return { key: "none", label: "—" };
    if (s.cash >= 40) return { key: "ultra", label: "초안정형" };
    if (s.cc >= 40 || s.yield >= 8) return { key: "income", label: "현금흐름형" };
    if (s.cc <= 10 && s.dividend >= 60) return { key: "growth", label: "성장·배당형" };
    if (s.cc <= 20 && s.dividend >= 50 && s.cash >= 15) return { key: "steady", label: "안정·배당형" };
    return { key: "balanced", label: "균형형" };
  }

  function renderProsCons(c) {
    var box = $("firePcCard");
    if (!box) return;
    var s = portfolioStats(c);
    var badge = $("fireStyleBadge");
    var metrics = $("fireStyleMetrics");
    var prosEl = $("firePcPros"), consEl = $("firePcCons"), tipsEl = $("firePcTips");
    var bt = lastBt;
    var pLabel = PERIOD_LABEL[state.period] || "최근 1년";
    var pWord = periodWord(state.period);

    // 선택한 상품이 없거나 비중 합계가 0%일 때
    if (!s.ok) {
      var why = (c && c.items.length) ? "비중 합계가 0%예요 — 「ETF 편집 & 백테스트」 탭에서 상품 비중을 올려 주면 바로 분석해 드려요."
        : "「ETF 편집 & 백테스트」 탭에서 상품을 고르고 비중을 정하면 장점·단점·제언이 여기에 바로 표시됩니다.";
      if (badge) { badge.textContent = "—"; badge.className = "fire-pc-badge is-none"; }
      var hb0 = $("fireHeroBadge"); if (hb0) { hb0.textContent = "—"; hb0.className = "fire-pc-badge is-none"; }
      if (metrics) metrics.innerHTML = '<span class="fire-pc-chip">' + esc(why) + '</span>';
      var emptyLi = '<li class="fire-pc-empty">' + esc(why) + '</li>';
      if (prosEl) prosEl.innerHTML = emptyLi;
      if (consEl) consEl.innerHTML = emptyLi;
      if (tipsEl) tipsEl.innerHTML = emptyLi;
      return;
    }

    var bd = styleBadge(s);
    if (badge) {
      badge.textContent = bd.label;
      badge.className = "fire-pc-badge is-" + bd.key;
      badge.title = "선택한 포트폴리오의 비중 구조(안전자산·커버드콜·배당주)로 분류한 성향";
    }
    var hb = $("fireHeroBadge");
    if (hb) {
      hb.textContent = bd.label;
      hb.className = "fire-pc-badge is-" + bd.key;
      hb.title = "선택한 포트폴리오의 비중 구조(안전자산·커버드콜·배당주)로 분류한 성향";
    }

    var topTick = s.maxItem ? (s.maxItem.item.ticker || s.maxItem.name) : "—";
    var topNameEsc = esc(topTick);
    var annualMan = eokman(c.annualGross);
    var overLimit = c.annualGross > COMP_TAX_LIMIT;
    var cross = financeTaxCrossover();
    var isaComp = state.isaType === 400 ? c.comp.isa400 : c.comp.isa200;
    var genComp = c.comp.general;

    // ---- 한눈에 보는 지표 1줄 ----
    var chips = [];
    chips.push('<span class="fire-pc-chip">환율 노출 <strong>달러 ' + pctClean(s.dollar) + ' / 원화 ' + pctClean(s.krw) + '</strong></span>');
    chips.push('<span class="fire-pc-chip">안전자산 <strong>' + pctClean(s.cash) + '</strong></span>');
    chips.push('<span class="fire-pc-chip">상위 1종목 <strong>' + topNameEsc + ' ' + pctClean(s.maxItem.eff) + '</strong></span>');
    if (s.fee != null) chips.push('<span class="fire-pc-chip">가중 총보수 <strong>' + s.fee.toFixed(2) + '%</strong></span>');
    if (bt && bt.totalRetPct != null) chips.push('<span class="fire-pc-chip">' + pLabel + ' 백테스트 <strong>' + pctStr(bt.totalRetPct, 1) + '</strong></span>');
    if (metrics) {
      var mHtml = chips.join("");
      if (bt && bt.lateListed && bt.lateListed.length) {
        var ln = [];
        for (var t0 = 0; t0 < bt.lateListed.length && t0 < 3; t0++) ln.push(esc(bt.lateListed[t0].ticker));
        mHtml += '<span class="fire-pc-note">※ 상장 전 기간이 있는 ' + bt.lateListed.length + '종목(' + ln.join("·") + (bt.lateListed.length > 3 ? " 외 " + (bt.lateListed.length - 3) + "종목" : "") + ')은 실제 상장일부터 편입해 그 전 구간을 현금(0%)으로 계산했어요.</span>';
      }
      metrics.innerHTML = mHtml;
    }

    // ---- 👍 장점 ----
    var pros = [];
    function addPro(score, html) { pros.push({ s: score, html: html }); }
    if (s.yield >= 5) {
      addPro(80 + Math.min(s.yield, 14), "<strong>현금흐름이 커요</strong> — 최근 1년 분배율 가중평균 " + pcB(s.yield.toFixed(2) + "%") + ", 지금 목돈 " + pcB(eokman(c.principalWon)) + "이면 세후 월 " + pcB(manWon1(c.monthlyNet)) + "이 들어와요.");
    } else if (s.yield >= 3) {
      addPro(56, "<strong>적당한 현금흐름</strong> — 가중 분배율 " + pcB(s.yield.toFixed(2) + "%") + "로 세후 월 " + pcB(manWon1(c.monthlyNet)) + "이 들어와요.");
    }
    if (s.dollar >= 30 && s.dollar <= 70) {
      addPro(76, "<strong>달러·원화 균형</strong> — 달러 " + pcB(pctClean(s.dollar)) + " / 원화 " + pcB(pctClean(s.krw)) + "로 나뉘어 환율 변동을 한쪽으로만 받지 않아요.");
    } else if (s.dollar > 70) {
      addPro(52, "<strong>달러 자산 중심</strong> — 달러 " + pcB(pctClean(s.dollar)) + "로 해외 우량자산과 환율 효과를 함께 담았어요.");
    } else if (s.dollar >= 10) {
      addPro(58, "<strong>원화 중심에 달러 보탬</strong> — 달러 " + pcB(pctClean(s.dollar)) + "를 섞어 원화만 담는 것보다 분산됐어요.");
    }
    if (s.cash >= 10) {
      addPro(72, "<strong>하락장 버팀목</strong> — 단기 안전자산 " + pcB(pctClean(s.cash)) + "를 담아 시장이 빠질 때 현금흐름이 덜 흔들려요.");
    }
    if (s.fee != null && s.fee <= 0.25) {
      addPro(68, "<strong>보수가 낮아요</strong> — 가중평균 총보수 " + pcB(s.fee.toFixed(2) + "%") + "로 장기 보유 비용 부담이 적어요.");
    }
    if (s.dividend >= 30) {
      addPro(62, "<strong>배당주 축이 있어요</strong> — 배당주(배당성장·고배당) " + pcB(pctClean(s.dividend)) + "가 배당 성장과 주가 상승 여력을 맡아요.");
    }
    if (s.monthly >= 60) {
      addPro(64, "<strong>월배당 비중이 높아요</strong> — 자산의 " + pcB(pctClean(s.monthly)) + "가 매월 분배해 생활비 계획을 세우기 쉬워요.");
    }
    if (s.n >= 4 && s.maxItem.eff <= 30) {
      addPro(60, "<strong>고르게 분산</strong> — " + pcB(s.n + "개 상품") + ", 상위 1종목 " + pcB(topNameEsc + " " + pctClean(s.maxItem.eff)) + "로 한 종목 쏠림이 작아요.");
    }
    if (state.account === "pension") {
      addPro(66, "<strong>연금 계좌 절세</strong> — 수령 시 연금소득세 " + pcB(state.pensionRate + "%") + "만 떼, 일반계좌(15.4%)보다 세후 금액이 커요.");
    } else if (state.account === "isa") {
      addPro(66, "<strong>ISA 절세</strong> — 비과세 " + pcB(state.isaType + "만 원") + " + 초과분 9.9% 분리과세로 일반계좌(15.4%)보다 세후 금액이 커요.");
    }
    if (c.rate >= 100) {
      addPro(88, "<strong>목표 달성</strong> — 세후 월 " + pcB(manWon1(c.monthlyNet)) + "으로 목표 " + pcB(state.goal.toLocaleString("ko-KR") + "만 원") + "을 채우고 월 " + pcB(manWon1(c.monthlyNet - c.goalWon)) + "이 남아요.");
    } else if (c.rate >= 70) {
      addPro(55, "<strong>목표에 가까워요</strong> — FIRE 달성률 " + pcB(c.rate.toFixed(1) + "%") + "로 목표의 대부분을 채웠어요.");
    }
    if (bt && bt.totalRetPct > 0) {
      addPro(50 + Math.min(bt.totalRetPct, 40) * 0.5, "<strong>" + pLabel + " 백테스트 " + pctStr(bt.totalRetPct, 1) + "</strong> — 그동안 받은 분배금(세전 " + pcB(manWon1(bt.totalDivGross)) + ")까지 더한 총수익률이 플러스예요.");
    }
    if (s.n <= 2) {
      addPro(25, "<strong>관리가 단순해요</strong> — 상품 " + pcB(s.n + "개") + "로 비중 조절과 세금 기록이 쉬워요.");
    }

    // ---- ⚠️ 단점 ----
    var cons = [];
    function addCon(score, html) { cons.push({ s: score, html: html }); }
    if (state.account === "general") {
      if (c.annualGross > cross) {
        addCon(98, "<strong>종합과세·건보료 부담</strong> — 일반계좌 연 금융소득이 " + pcB(annualMan) + "으로 2,000만 원과 8,120만 원을 모두 넘어요. 다른 소득이 없어도 5월에 추가 세금이 생기고, 건강보험 피부양자 자격도 잃을 수 있어요.");
      } else if (overLimit) {
        addCon(92, "<strong>종합과세·건보료 경계</strong> — 일반계좌 연 금융소득이 " + pcB(annualMan) + "으로 2,000만 원을 넘어요. 다른 소득이 없으면 추가 세금은 8,120만 원까지 0원이지만, 건강보험 피부양자 자격이 흔들릴 수 있어요.");
      } else if (c.annualGross >= 17000000) {
        addCon(58, "<strong>2,000만 원 문턱 임박</strong> — 연 금융소득이 " + pcB(annualMan) + "으로 2,000만 원의 " + pcB(Math.round(c.annualGross / COMP_TAX_LIMIT * 100) + "%") + "예요. 목돈을 조금만 늘려도 종합과세·건보료 대상이 돼요.");
      }
    }
    if (state.account === "pension" && c.annualGross > 15000000) {
      addCon(72, "<strong>연금 수령 1,500만 원 초과</strong> — 수령 기준 연 " + pcB(annualMan) + "이면 사적연금 종합과세(6~45%) 대상이 될 수 있어요.");
    }
    if (s.cc >= 50) {
      addCon(88, "<strong>커버드콜 쏠림</strong> — 비중이 " + pcB(pctClean(s.cc)) + "로 높아요. 상승장에서 오름폭을 다 누리지 못하고, 분배금 일부가 원금·옵션 프리미엄 성격이라 원금이 줄어들 수 있어요.");
    } else if (s.cc >= 25) {
      addCon(64, "<strong>커버드콜 " + pctClean(s.cc) + "</strong> — 커버드콜은 시장이 크게 오를 때 상승분을 다 누리지 못하고, 분배금 일부가 원금에서 나올 수 있어요.");
    }
    if (s.n === 1) {
      addCon(84, "<strong>분산 부족</strong> — 상품이 " + pcB(topNameEsc) + " 1개뿐이라 그 상품의 분배금·주가에 통째로 달려 있어요.");
    } else if (s.maxItem.eff >= 35) {
      addCon(80, "<strong>1종목 쏠림</strong> — " + pcB(topNameEsc + " " + pctClean(s.maxItem.eff)) + "로 상위 1종목 비중이 높아요. 그 상품이 부진하면 전체 현금흐름이 흔들려요.");
    } else if (s.maxItem.eff >= 28) {
      addCon(46, "<strong>상위 1종목 " + topNameEsc + " " + pctClean(s.maxItem.eff) + "</strong> — 한 종목 비중이 30%에 가까워요.");
    }
    if (s.topCatShare >= 60 && s.catsUsed > 1) {
      addCon(74, "<strong>한 분류에 몰림</strong> — " + pcB(esc((CAT_BY_ID[s.topCat] || {}).name || s.topCat)) + " 한 분류에 " + pcB(pctClean(s.topCatShare)) + "가 모여 있어요.");
    }
    if (s.dollar >= 70) {
      addCon(72, "<strong>환율 쏠림</strong> — 달러 자산이 " + pcB(pctClean(s.dollar)) + "로 높아 원/달러 환율이 내리면 원화 수령액이 그대로 줄어요(현재 " + pcB(comma(DATA.fx.usdkrw) + "원") + ").");
    } else if (s.dollar <= 10) {
      addCon(68, "<strong>달러 분산이 거의 없어요</strong> — 달러 자산이 " + pcB(pctClean(s.dollar)) + "라 달러 강세·해외 자산 효과를 거의 못 받아요.");
    }
    if (c.rate < 100) {
      addCon(c.rate < 50 ? 84 : 78, "<strong>목표까지 부족</strong> — FIRE 달성률 " + pcB(c.rate.toFixed(1) + "%") + "로 세후 월 " + pcB(manWon1(c.goalWon - c.monthlyNet)) + "이 부족해요. 같은 조합으로 목표를 채우려면 목돈이 " + pcB(eokman(c.needPrincipal - c.principalWon)) + " 더 있어야 해요.");
    }
    if (bt && bt.priceOnlyPct <= -3) {
      addCon(80, "<strong>가격은 내렸어요</strong> — " + pLabel + " 가격만 보면 " + pcB(pctStr(bt.priceOnlyPct, 1)) + "(분배금 제외)예요. 분배금을 다 받아도 원금 평가액은 줄어든 상태예요.");
    }
    if (s.fee != null && s.fee >= 0.5) {
      addCon(66, "<strong>보수가 높은 편</strong> — 가중평균 총보수 " + pcB(s.fee.toFixed(2) + "%") + "로 수익과 상관없이 매년 빠져나가요.");
    }
    if (s.monthly < 50) {
      addCon(67, "<strong>분배가 들쭉날쭉</strong> — 월배당 비중이 " + pcB(pctClean(s.monthly)) + "뿐이라 분배가 없는 달이 생겨 매달 같은 금액이 들어오지 않아요.");
    }
    if (s.cash <= 0) {
      addCon(56, "<strong>안전자산 없음</strong> — 현금성 자산 없이 주식·커버드콜 " + pcB(pctClean(100 - s.cash)) + "라 하락장에서 버팀목이 없어요.");
    } else if (s.cash >= 40) {
      addCon(58, "<strong>수익률이 낮은 안전자산이 많아요</strong> — 안전자산 " + pcB(pctClean(s.cash)) + "는 금리가 내리면 분배율도 따라 내려가요.");
    } else if (s.cash >= 20) {
      addCon(42, "<strong>안전자산 " + pctClean(s.cash) + "</strong> — 금리가 내리면 분배율이 따라 내려가 상승장 수익이 제한될 수 있어요.");
    }
    if (s.yield >= 10) {
      addCon(62, "<strong>분배율 " + s.yield.toFixed(1) + "%의 지속 여부</strong> — 옵션 프리미엄·원금 반환이 섞일 수 있어 최근 1년 분배율이 계속 이어진다고 보기 어려워요.");
    }
    if (bt && bt.lateListed && bt.lateListed.length) {
      var ll = [];
      for (var t1 = 0; t1 < bt.lateListed.length && t1 < 3; t1++) ll.push(esc(bt.lateListed[t1].ticker));
      var llTxt = ll.join("·") + (bt.lateListed.length > 3 ? " 외 " + (bt.lateListed.length - 3) + "종목" : "");
      addCon(45, "<strong>" + pWord + " 백테스트 한계</strong> — 상장 전 기간이 있는 " + pcB(bt.lateListed.length + "종목(" + llTxt + ")") + "은 " + pWord + " 전에 상장돼, 상장 전 구간을 현금(0%)으로 계산했어요(실제 상장일부터 편입).");
    }
    if (state.account === "pension") addCon(50, "<strong>연금 인출 제약</strong> — 55세 전 인출은 세금 부담이 커서 당장 쓸 돈은 따로 두는 게 좋아요.");
    if (state.account === "isa") addCon(40, "<strong>ISA 의무 기간</strong> — 3년 만기 전 중도 해지하면 세제 혜택이 줄어들 수 있어요.");
    if (cons.length < 2) addCon(20, "<strong>시장 변동</strong> — 주식·커버드콜 " + pcB(pctClean(100 - s.cash)) + "는 시장이 내리면 평가액이 함께 줄어요.");
    if (cons.length < 2) addCon(15, "<strong>분배금은 약속이 아니에요</strong> — 분배금이 줄거나 멈추면 세후 월 " + pcB(manWon1(c.monthlyNet)) + "도 함께 줄어요.");

    // ---- 💡 피드백 · 제언 ----
    var tips = [];
    function addTip(score, html) { tips.push({ s: score, html: html }); }
    var isaGain = isaComp - genComp, penGain = c.comp.pension - genComp;
    if (state.account === "general") {
      if (c.annualGross > cross) {
        addTip(96, "<strong>ISA·연금저축으로 먼저 옮겨 보세요</strong> — 연금계좌에서 받으면 금융소득 합산과 건보료 부담을 크게 줄일 수 있어요. 같은 조건에서 ISA 세후 월 " + pcB(manWon1(isaComp)) + ", 연금저축(" + state.pensionRate + "%) " + pcB(manWon1(c.comp.pension)) + "이에요.");
      } else if (overLimit) {
        addTip(94, "<strong>ISA·연금저축으로 옮겨 담아 보세요</strong> — 같은 조건에서 ISA 세후 월 " + pcB(manWon1(isaComp)) + ", 연금저축(" + state.pensionRate + "%) " + pcB(manWon1(c.comp.pension)) + "으로 일반계좌(" + pcB(manWon1(genComp)) + ")보다 각각 " + pcB(manWon1(isaGain)) + "·" + pcB(manWon1(penGain)) + " 많아요.");
      } else if (c.annualGross >= 17000000) {
        addTip(74, "<strong>2,000만 원 문턱이 가까워요</strong> — 목돈을 늘릴 때는 ISA·연금저축에 먼저 담아 금융소득 합산을 피해 보세요. 같은 조건 ISA 세후 월 " + pcB(manWon1(isaComp)) + "으로 일반계좌(" + pcB(manWon1(genComp)) + ")보다 " + pcB(manWon1(isaGain)) + " 많아요.");
      } else if (isaGain > 1000) {
        addTip(56, "<strong>계좌를 나눠 보세요</strong> — 같은 조합이면 ISA 세후 월 " + pcB(manWon1(isaComp)) + ", 연금저축(" + state.pensionRate + "%) " + pcB(manWon1(c.comp.pension)) + "으로 일반계좌(" + pcB(manWon1(genComp)) + ")보다 ISA는 " + pcB(manWon1(isaGain)) + ", 연금저축은 " + pcB(manWon1(penGain)) + " 많아요.");
      }
    }
    if (s.cc >= 50) {
      addTip(86, "<strong>배당성장 ETF를 20~30% 섞어 보세요</strong> — 커버드콜 비중이 " + pcB(pctClean(s.cc)) + "로 높으니 SCHD·VIG 같은 배당성장 ETF로 원금 성장을 지켜 보세요.");
    } else if (s.cc >= 20 && s.ushd < 20) {
      addTip(68, "<strong>배당성장 축을 보태 보세요</strong> — 커버드콜 " + pcB(pctClean(s.cc)) + "는 상승 여력이 제한돼요. SCHD·VIG 같은 배당성장 ETF를 20~30% 넣으면 성장 축이 생겨요.");
    }
    if (s.cash < 10) {
      addTip(82, "<strong>단기 안전자산을 10~20% 넣어 보세요</strong> — SGOV·CD금리 ETF를 담으면 하락장에서 버팀목이 돼요.");
    } else if (s.cash > 35) {
      addTip(75, "<strong>안전자산을 일부 덜어 보세요</strong> — " + pctClean(s.cash) + "가 안전자산이라 현금흐름이 작아요. 일부를 커버드콜·배당주로 옮기면 세후 월이 늘어요.");
    }
    if (s.maxItem.eff >= 35 && s.n > 1) {
      addTip(76, "<strong>1종목 비중을 25~30% 이하로</strong> — " + pcB(topNameEsc + " " + pctClean(s.maxItem.eff)) + "로 쏠려 있어요. 나눠 담으면 한 상품 부진을 덜 받아요.");
    }
    if (s.n <= 2) {
      addTip(72, "<strong>상품을 3~5개로 나눠 보세요</strong> — 지금은 " + pcB(s.n + "개") + "뿐이라 한 상품에 통째로 달려 있어요.");
    }
    if (s.dollar >= 70) {
      addTip(72, "<strong>원화 파킹형 ETF를 10~20% 섞어 보세요</strong> — 달러가 " + pcB(pctClean(s.dollar)) + "로 높아 환율이 내릴 때 원화 수령액이 줄어요.");
    } else if (s.dollar <= 10) {
      addTip(70, "<strong>달러 자산을 20~30% 섞어 보세요</strong> — SGOV·미국 배당성장 ETF로 담으면 달러 분산이 생겨요.");
    }
    if (c.rate < 100 && s.yield > 0) {
      var needYield = neededGross(state.account, state.pensionRate, state.isaType, c.goalWon * 12) / c.principalWon * 100;
      addTip(c.rate < 50 ? 86 : 80, "<strong>목표까지 세후 월 " + manWon1(c.goalWon - c.monthlyNet) + " 부족</strong> — 같은 목돈이면 가중 분배율이 " + pcB(needYield.toFixed(2) + "%") + "는 돼야 해요. 목돈을 " + pcB(eokman(c.needPrincipal - c.principalWon)) + " 늘리거나 커버드콜 비중을 조금 높여 보세요.");
    } else if (c.rate >= 100) {
      addTip(74, "<strong>남는 현금흐름은 재투자로</strong> — 목표를 넘는 세후 월 " + pcB(manWon1(c.monthlyNet - c.goalWon)) + "을 배당 재투자(DRIP)로 돌리면 원금이 더 빨리 늘어요.");
    }
    if (s.monthly < 50) {
      addTip(69, "<strong>월배당을 섞어 보세요</strong> — 월배당 비중이 " + pcB(pctClean(s.monthly)) + "뿐이라 분배가 없는 달이 생겨요. 분배월이 다른 상품을 더하면 매달 현금이 고르게 들어와요.");
    }
    if (s.fee != null && s.fee >= 0.5) {
      addTip(70, "<strong>보수가 낮은 대안과 비교해 보세요</strong> — 평균 총보수 " + pcB(s.fee.toFixed(2) + "%") + "로 높아요. 441640(0.19%)·SCHD(0.06%) 같은 대안이 있어요.");
    }
    if (s.yield >= 10) {
      addTip(64, "<strong>분배금이 유지되는지 매달 확인하세요</strong> — 분배율 " + pcB(s.yield.toFixed(1) + "%") + "가 줄면 세후 월 현금흐름도 함께 줄어요.");
    }
    if (bt && bt.priceOnlyPct <= -3) {
      addTip(78, "<strong>원금(NAV) 흐름을 함께 확인하세요</strong> — " + pLabel + " 가격이 " + pcB(pctStr(bt.priceOnlyPct, 1)) + " 내려 고분배가 원금을 깎고 있지 않은지 봐야 해요.");
    }
    if (bt && bt.lateListed && bt.lateListed.length) {
      addTip(46, "<strong>기간을 바꿔 비교해 보세요</strong> — " + pWord + " 백테스트엔 상장 전 기간이 현금(0%)으로 들어 있어요. 1년·2년 결과와 함께 보세요.");
    }
    if (state.account === "pension") {
      addTip(52, "<strong>연 1,500만 원 이하로 인출 계획</strong> — 연금 수령액이 1,500만 원을 넘으면 종합과세로 세금이 올라갈 수 있어요.");
    }
    if (state.account === "isa") {
      addTip(44, "<strong>급한 생활비는 일반계좌에 따로</strong> — ISA는 3년 만기라 중도 해지하면 혜택이 줄어요.");
    }
    if (!tips.length) addTip(10, "<strong>분배금은 약속이 아니에요</strong> — 지난달 분배금과 비교하며 분배율이 유지되는지 확인해 보세요.");

    function top(list, n) {
      return list.slice().sort(function (x, y) { return y.s - x.s; }).slice(0, n);
    }
    function toHtml(list) {
      var h = [];
      for (var i = 0; i < list.length; i++) h.push("<li>" + list[i].html + "</li>");
      return h.join("");
    }
    var proOut = top(pros, 3), conOut = top(cons, 3), tipOut = top(tips, 2);
    if (proOut.length < 2) {
      proOut.push({ html: "<strong>현재 조합</strong> — " + pcB(s.n + "개 상품") + ", 가중 분배율 " + pcB(s.yield.toFixed(2) + "%") + ", 세후 월 " + pcB(manWon1(c.monthlyNet)) + "예요." });
    }
    if (prosEl) prosEl.innerHTML = toHtml(proOut);
    if (consEl) consEl.innerHTML = toHtml(conOut);
    if (tipsEl) tipsEl.innerHTML = toHtml(tipOut);
  }

  /* ======================================================================
     04 · 백테스팅 (3년 · 2년 · 1년 · 6개월 · 3개월)
     ====================================================================== */
  function monthsBefore(iso, n) {
    var y = +iso.slice(0, 4), m = +iso.slice(5, 7), d = +iso.slice(8, 10);
    var total = y * 12 + (m - 1) - n;
    var ny = Math.floor(total / 12), nm = total % 12 + 1;
    var lastDay = new Date(Date.UTC(ny, nm, 0)).getUTCDate();
    return ny + "-" + pad2(nm) + "-" + pad2(Math.min(d, lastDay));
  }
  function dayNum(iso) {
    return Math.round(Date.UTC(+iso.slice(0, 4), +iso.slice(5, 7) - 1, +iso.slice(8, 10)) / 86400000);
  }
  function ymdShort(iso) { return iso.slice(2, 4) + "." + iso.slice(5, 7); }
  function ymdDot(iso) { return iso.slice(0, 4) + "." + iso.slice(5, 7) + "." + iso.slice(8, 10); }

  function computeBacktest(c) {
    var P = state.period;
    var end = DATA.asOf;
    var start = monthsBefore(end, P);
    var principalWon = state.principal * 10000;
    var holdings = [];
    for (var i = 0; i < c.items.length; i++) {
      if (c.items[i].eff > 0 && c.items[i].item.prices && c.items[i].item.prices.length) holdings.push(c.items[i]);
    }
    if (!holdings.length || c.sumW <= 0 || principalWon <= 0) return null;

    // 공통 날짜 축 (시작일 + 보유 종목들의 거래일 합집합)
    var set = {};
    set[start] = 1;
    for (var h = 0; h < holdings.length; h++) {
      var pr = holdings[h].item.prices;
      for (var k = 0; k < pr.length; k++) {
        if (pr[k][0] > start && pr[k][0] <= end) set[pr[k][0]] = 1;
      }
    }
    var axis = Object.keys(set).sort();

    var details = [];
    var totalDivGross = 0;
    var lateListed = [];   // 선택 기간 시작일보다 늦게 상장된 종목 (가격을 지어내지 않고 상장일부터 편입)
    var commonStart = start;
    for (var d = 0; d < holdings.length; d++) {
      var hd = holdings[d], it = hd.item;
      var alloc = principalWon * hd.eff / 100;
      var firstD = it.prices[0][0];
      var entry = firstD > start ? firstD : start;   // 상장 전이면 실제 첫 거래일부터 편입
      var p0 = entry === start ? (priceAt(it, start) || it.startPrice || it.price) : priceAt(it, entry);
      var fx0 = it.currency === "USD" ? fxAt(entry) : 1;
      var units = p0 ? alloc / (p0 * fx0) : 0;
      if (firstD > commonStart) commonStart = firstD;
      var divs = [];
      var dArr = it.dividends || [];
      for (var q = 0; q < dArr.length; q++) {
        var dd = dArr[q][0], amt = dArr[q][1];
        if (dd > entry && dd <= end) {
          var fx = it.currency === "USD" ? fxAt(dd) : 1;
          var krw = units * amt * fx;
          divs.push({ date: dd, amount: amt, krw: krw });
          totalDivGross += krw;
        }
      }
      var late = entry > start;
      if (late) lateListed.push({ ticker: it.ticker, name: it.name, entry: entry, alloc: alloc });
      details.push({ h: hd, it: it, alloc: alloc, entry: entry, late: late, p0: p0, units: units, divs: divs });
    }

    // 전체 분배 이벤트(날짜순)
    var allDivs = [];
    for (var t = 0; t < details.length; t++) {
      for (var u = 0; u < details[t].divs.length; u++) allDivs.push(details[t].divs[u]);
    }
    allDivs.sort(function (a, b) { return a.date < b.date ? -1 : a.date > b.date ? 1 : 0; });

    var nav = [], retPct = [], cumDiv = 0, di = 0;
    for (var a = 0; a < axis.length; a++) {
      var ds = axis[a];
      var val = 0;
      for (var m = 0; m < details.length; m++) {
        var det = details[m];
        if (ds < det.entry) { val += det.alloc; continue; }  // 상장 전: 현금 보유 (수익률 0%)
        var px = priceAt(det.it, ds);
        var fx2 = det.it.currency === "USD" ? fxAt(ds) : 1;
        val += det.units * px * fx2;
      }
      while (di < allDivs.length && allDivs[di].date <= ds) { cumDiv += allDivs[di].krw; di++; }
      nav.push({ date: ds, v: val });
      retPct.push({ date: ds, v: (val + cumDiv) / principalWon * 100 - 100 });
    }
    var navEnd = nav[nav.length - 1].v;
    var totalRetPct = retPct[retPct.length - 1].v;

    // 종목별 최종 성과
    var table = [];
    for (var r = 0; r < details.length; r++) {
      var x = details[r];
      var pxE = priceAt(x.it, end);
      var fxE = x.it.currency === "USD" ? fxAt(end) : 1;
      var valE = x.units * pxE * fxE;
      var divTot = 0;
      for (var v = 0; v < x.divs.length; v++) divTot += x.divs[v].krw;
      table.push({
        ticker: x.it.ticker, name: x.h.name, cat: x.h.cat, color: x.h.color,
        eff: x.h.eff, yieldPct: x.h.yieldPct,
        alloc: x.alloc, valueEnd: valE, divGross: divTot,
        retPct: (valE + divTot) / x.alloc * 100 - 100,
        gain: valE + divTot - x.alloc,
        late: x.late, entry: x.entry
      });
    }

    // 계좌 세금 (기간 총 분배금에 선택 계좌의 세금 가정을 적용)
    var tax = taxInfo(state.account, state.pensionRate, state.isaType, totalDivGross);
    var netFactor = totalDivGross > 0 ? tax.net / totalDivGross : 0;
    var totalDivNet = totalDivGross * netFactor;

    // 월별 버킷 (시작 달 ~ 종료 달)
    var months = [];
    var sy = +start.slice(0, 4), sm = +start.slice(5, 7);
    var ey = +end.slice(0, 4), em = +end.slice(5, 7);
    var yy = sy, mm = sm;
    while (yy < ey || (yy === ey && mm <= em)) {
      months.push(yy + "-" + pad2(mm));
      mm++; if (mm > 12) { mm = 1; yy++; }
    }
    var byMonth = {};
    for (var z = 0; z < months.length; z++) byMonth[months[z]] = 0;
    for (var w = 0; w < allDivs.length; w++) {
      var key = allDivs[w].date.slice(0, 7);
      if (has(byMonth, key)) byMonth[key] += allDivs[w].krw;
    }
    var flow = [];
    var maxFlow = 0, minFlow = Infinity, nonZero = 0;
    for (var f = 0; f < months.length; f++) {
      var g = byMonth[months[f]];
      var nv = g * netFactor;
      if (nv > maxFlow) maxFlow = nv;
      if (nv < minFlow) minFlow = nv;
      if (nv > 0.5) nonZero++;
      flow.push({ ym: months[f], gross: g, net: nv });
    }
    if (!isFinite(minFlow)) minFlow = 0;

    return {
      period: P, start: start, end: end, principal: principalWon,
      axis: axis, nav: nav, retPct: retPct,
      endNav: navEnd, totalRetPct: totalRetPct,
      priceOnlyPct: (navEnd / principalWon - 1) * 100,
      flow: flow, maxFlow: maxFlow, minFlow: minFlow, nonZeroMonths: nonZero,
      totalDivGross: totalDivGross, totalDivNet: totalDivNet, netFactor: netFactor,
      avgNet: totalDivNet / P, tax: tax, table: table,
      fxEnd: fxAt(end), fxStart: fxAt(start),
      lateListed: lateListed, commonStart: commonStart,
      commonMonths: (function () {
        var cy = +commonStart.slice(0, 4), cm = +commonStart.slice(5, 7);
        var ey = +end.slice(0, 4), em = +end.slice(5, 7);
        return Math.max(0, (ey - cy) * 12 + (em - cm));
      })()
    };
  }

  /* ---------- SVG 공통 ---------- */
  function niceStep(raw) {
    if (!(raw > 0)) return 1;
    var pow = Math.pow(10, Math.floor(Math.log(raw) / Math.LN10));
    var f = raw / pow;
    var nf = f <= 1 ? 1 : f <= 2 ? 2 : f <= 2.5 ? 2.5 : f <= 5 ? 5 : 10;
    return nf * pow;
  }
  function shortWon(v) {
    var a = Math.abs(v);
    if (a >= 1e8) return (v / 1e8).toFixed(a >= 1e9 ? 0 : 1) + "억";
    if (a >= 1e4) return Math.round(v / 1e4).toLocaleString("ko-KR") + "만";
    return comma(v);
  }
  function chartFrame(w, h, ml, mr, mt, mb) {
    return { w: w, h: h, ml: ml, mr: mr, mt: mt, mb: mb, pw: w - ml - mr, ph: h - mt - mb };
  }
  function lineChartSvg(series, opts) {
    // series: [{date, v}], opts: {color, fill, baseValue, valueFmt, aria, labelFinal, zeroLine}
    var w = 360, h = 214;
    var f = chartFrame(w, h, 44, 12, 16, 26);
    var t0 = dayNum(series[0].date), t1 = dayNum(series[series.length - 1].date);
    var span = Math.max(1, t1 - t0);
    var vmin = Infinity, vmax = -Infinity, i;
    for (i = 0; i < series.length; i++) { if (series[i].v < vmin) vmin = series[i].v; if (series[i].v > vmax) vmax = series[i].v; }
    if (opts.baseValue != null) { if (opts.baseValue < vmin) vmin = opts.baseValue; if (opts.baseValue > vmax) vmax = opts.baseValue; }
    if (vmin === vmax) { vmin -= 1; vmax += 1; }
    var pad = (vmax - vmin) * 0.12;
    vmin -= pad; vmax += pad;
    var step = niceStep((vmax - vmin) / 4);
    var lo = Math.floor(vmin / step) * step, hi = Math.ceil(vmax / step) * step;
    if (lo === hi) hi = lo + step;
    var x = function (d) { return f.ml + (dayNum(d) - t0) / span * f.pw; };
    var y = function (v) { return f.mt + f.ph - (v - lo) / (hi - lo) * f.ph; };

    var out = ['<svg viewBox="0 0 ' + w + ' ' + h + '" aria-hidden="true" focusable="false">'];
    out.push('<defs><linearGradient id="' + opts.gid + '" x1="0" y1="0" x2="0" y2="1">' +
      '<stop offset="0%" stop-color="' + opts.color + '" stop-opacity="0.28"/>' +
      '<stop offset="100%" stop-color="' + opts.color + '" stop-opacity="0.02"/></linearGradient></defs>');
    // 가로 격자 + y 라벨
    for (var gv = lo; gv <= hi + step * 0.001; gv += step) {
      var gy = y(gv);
      out.push('<line x1="' + f.ml + '" y1="' + gy.toFixed(1) + '" x2="' + (w - f.mr) + '" y2="' + gy.toFixed(1) + '" stroke="#1e2a3f" stroke-width="1"/>');
      out.push('<text x="' + (f.ml - 5) + '" y="' + (gy + 3.2).toFixed(1) + '" text-anchor="end" font-size="9" fill="#6b7c93">' + esc(opts.yFmt(gv)) + '</text>');
    }
    // 기준선 (0% 또는 원금)
    if (opts.baseValue != null) {
      var by = y(opts.baseValue);
      out.push('<line x1="' + f.ml + '" y1="' + by.toFixed(1) + '" x2="' + (w - f.mr) + '" y2="' + by.toFixed(1) + '" stroke="' + (opts.baseColor || "#fbbf24") + '" stroke-width="1.2" stroke-dasharray="4 3"/>');
      if (opts.baseLabel) {
        out.push('<text x="' + (w - f.mr) + '" y="' + (by - 4).toFixed(1) + '" text-anchor="end" font-size="8.5" fill="' + (opts.baseColor || "#fbbf24") + '">' + esc(opts.baseLabel) + '</text>');
      }
    }
    // 선 + 면
    var dLine = "";
    for (i = 0; i < series.length; i++) {
      dLine += (i === 0 ? "M" : "L") + x(series[i].date).toFixed(1) + "," + y(series[i].v).toFixed(1);
    }
    var baseY = Math.max(f.mt, Math.min(f.mt + f.ph, y(opts.fillBase != null ? opts.fillBase : lo)));
    out.push('<path d="' + dLine + 'L' + x(series[series.length - 1].date).toFixed(1) + ',' + baseY.toFixed(1) +
      'L' + x(series[0].date).toFixed(1) + ',' + baseY.toFixed(1) + 'Z" fill="url(#' + opts.gid + ')"/>');
    out.push('<path d="' + dLine + '" fill="none" stroke="' + opts.color + '" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/>');
    // 마지막 점
    var lx = x(series[series.length - 1].date), ly = y(series[series.length - 1].v);
    out.push('<circle cx="' + lx.toFixed(1) + '" cy="' + ly.toFixed(1) + '" r="3.2" fill="' + opts.color + '"/>');
    // x 라벨 (시작·중간·끝)
    var midD = series[Math.floor(series.length / 2)].date;
    out.push('<text x="' + f.ml + '" y="' + (h - 8) + '" font-size="8.5" fill="#6b7c93">' + ymdShort(series[0].date) + '</text>');
    out.push('<text x="' + (f.ml + f.pw / 2).toFixed(1) + '" y="' + (h - 8) + '" text-anchor="middle" font-size="8.5" fill="#6b7c93">' + ymdShort(midD) + '</text>');
    out.push('<text x="' + (w - f.mr) + '" y="' + (h - 8) + '" text-anchor="end" font-size="8.5" fill="#6b7c93">' + ymdShort(series[series.length - 1].date) + '</text>');
    out.push('</svg>');
    return out.join("");
  }

  function barsChartSvg(flow, goalNet, period) {
    var w = 360, h = 220;
    var f = chartFrame(w, h, 36, 8, 22, 28);
    var n = flow.length;
    var maxV = Math.max(goalNet, 1);
    var i;
    for (i = 0; i < n; i++) if (flow[i].net > maxV) maxV = flow[i].net;
    var top = maxV * 1.16;
    var step = niceStep(top / 4);
    var hi = Math.ceil(top / step) * step;
    var y = function (v) { return f.mt + f.ph - (v / hi) * f.ph; };
    var slot = f.pw / n;
    var bw = Math.max(5, Math.min(22, slot * 0.62));

    var out = ['<svg viewBox="0 0 ' + w + ' ' + h + '" aria-hidden="true" focusable="false">'];
    out.push('<text x="' + f.ml + '" y="' + (f.mt - 8) + '" font-size="8.5" fill="#6b7c93">만 원</text>');
    for (var gv = 0; gv <= hi + step * 0.001; gv += step) {
      var gy = y(gv);
      out.push('<line x1="' + f.ml + '" y1="' + gy.toFixed(1) + '" x2="' + (w - f.mr) + '" y2="' + gy.toFixed(1) + '" stroke="#1e2a3f" stroke-width="1"/>');
      out.push('<text x="' + (f.ml - 5) + '" y="' + (gy + 3.2).toFixed(1) + '" text-anchor="end" font-size="9" fill="#6b7c93">' + comma(gv / 10000) + '</text>');
    }
    var dense = n > 13;   // 2년·3년(24·36개월)은 막대가 촘촘해 값·월 눈금을 솎아 표시한다
    var lastLab = -99;
    for (i = 0; i < n; i++) {
      var v = flow[i].net;
      var cx = f.ml + slot * (i + 0.5);
      var bh = Math.max(0, (v / hi) * f.ph);
      var by = f.mt + f.ph - bh;
      var col = v <= 0 ? "#2b3a55" : (v >= goalNet ? "#4ade80" : "#f7931a");
      out.push('<rect class="bt-bar" x="' + (cx - bw / 2).toFixed(1) + '" y="' + by.toFixed(1) + '" width="' + bw.toFixed(1) + '" height="' + Math.max(1, bh).toFixed(1) + '" rx="2.2" fill="' + col + '"/>');
      if (v > 0.5 && (!dense || i % 3 === 0 || i === n - 1)) {
        out.push('<text x="' + cx.toFixed(1) + '" y="' + (by - 3.2).toFixed(1) + '" text-anchor="middle" font-size="' + (dense ? "6.6" : "7.4") + '" fill="#93a3b8">' + comma(Math.round(v / 10000)) + '</text>');
      }
      var mon = +flow[i].ym.slice(5, 7);
      var lab = null;
      if (!dense) lab = i === 0 ? (flow[i].ym.slice(2, 4) + "." + mon) : String(mon);
      else if (i === 0) lab = flow[i].ym.slice(2, 4) + "." + mon;
      else if (mon === 1) lab = flow[i].ym.slice(2, 4) + ".1";
      else if (mon === 4 || mon === 7 || mon === 10) lab = String(mon);
      else if (i === n - 1) lab = String(mon);
      if (lab != null && (!dense || i === 0 || i - lastLab >= 2)) {
        lastLab = i;
        out.push('<text x="' + cx.toFixed(1) + '" y="' + (h - 10) + '" text-anchor="middle" font-size="8" fill="#6b7c93">' + lab + '</text>');
      }
    }
    // 목표 월 생활비 선 (라벨은 왼쪽 위에 — 오른쪽은 큰 막대·값 라벨과 겹칠 수 있음)
    if (goalNet > 0) {
      var gy2 = y(goalNet);
      if (gy2 >= f.mt - 2) {
        out.push('<line x1="' + f.ml + '" y1="' + gy2.toFixed(1) + '" x2="' + (w - f.mr) + '" y2="' + gy2.toFixed(1) + '" stroke="#fbbf24" stroke-width="1.3" stroke-dasharray="4 3"/>');
        var gtxt = '목표 ' + manWon1(goalNet);
        var gtw = 5;
        for (var gi = 0; gi < gtxt.length; gi++) gtw += gtxt.charCodeAt(gi) > 255 ? 8.8 : 4.6;
        var gx = f.ml + 2, gty = gy2 - 4;
        out.push('<rect class="bt-goal-bg" x="' + gx.toFixed(1) + '" y="' + (gty - 8).toFixed(1) + '" width="' + gtw.toFixed(1) + '" height="10.5" rx="2.5" fill="#0b1220" fill-opacity="0.85"/>');
        out.push('<text x="' + (gx + 2.5).toFixed(1) + '" y="' + gty.toFixed(1) + '" text-anchor="start" font-size="8.5" fill="#fbbf24">' + esc(gtxt) + '</text>');
      }
    }
    out.push('</svg>');
    return out.join("");
  }

  function renderBacktest(bt) {
    var rep = $("btExplain");
    if (!bt) {
      setText("btKpiPrincipal", "—"); setText("btKpiPrincipalSub", "—");
      setText("btKpiNav", "—"); setText("btKpiNavSub", "—");
      setText("btKpiDiv", "—"); setText("btKpiDivSub", "—");
      setText("btKpiReturn", "—"); setText("btKpiReturnSub", "—");
      ["btReturnChart", "btNavChart", "btFlowChart"].forEach(function (id) { var el = $(id); if (el) el.innerHTML = '<p class="small muted mb-0 fire-bt-empty">「ETF 편집 & 백테스트」 탭에서 상품을 하나 이상 고르면 여기에 그래프가 나타납니다.</p>'; });
      if (rep) rep.innerHTML = "「ETF 편집 & 백테스트」 탭에서 상품을 고르고 비중을 정하면, 그 비중대로 선택한 기간 전에 투자했을 때의 결과를 여기에 계산합니다.";
      var notice0 = $("btListNotice"); if (notice0) { notice0.innerHTML = ""; notice0.hidden = true; }
      setText("btFlowStats", "");
      var tb = $("btTableBody"); if (tb) tb.innerHTML = '<tr><td colspan="6">고른 상품이 없습니다.</td></tr>';
      var basis = $("btBasis"); if (basis) basis.textContent = "—";
      return;
    }

    var P = bt.period;
    var flowCount = bt.flow.length;
    var positive = bt.totalRetPct >= 0;

    // KPI 카드
    setText("btKpiPrincipal", eokman(bt.principal));
    setText("btKpiPrincipalSub", PERIOD_WORD[P] + "(" + ymdDot(bt.start) + ") 종가에 비중대로 매수 · 분배금 재투자 안 함" + (bt.lateListed.length ? " · 상장 전 종목은 실제 상장일부터 편입" : ""));

    // 상장 3년 미만 종목 안내 배지 (가격을 지어내지 않고 실제 첫 거래일부터 반영)
    var notice = $("btListNotice");
    if (notice) {
      if (bt.lateListed.length) {
        var liHtml = [];
        for (var li = 0; li < bt.lateListed.length; li++) {
          var ll = bt.lateListed[li];
          liHtml.push("<li><strong>" + esc(ll.ticker) + "</strong> " + esc(ll.name) + " — 실제 첫 거래일 " + ymdDot(ll.entry) + "부터 편입 (그 전 기간은 현금 보유 · 수익률 0%)" +
            (ll.entry > bt.commonStart ? "" : "") + "</li>");
        }
        notice.innerHTML =
          "<strong>⚠ 일부 종목은 " + periodWord(P) + " 구간 시작(" + ymdDot(bt.start) + ") 전에 상장되지 않았습니다 — 상장 전 구간은 데이터가 없어 현금(수익률 0%)으로 두고 실제 상장일부터 반영했습니다</strong>" +
          "<ul>" + liHtml.join("") + "</ul>" +
          '<span class="small muted">선택한 조합 전체가 함께 데이터를 가진 기간은 ' + ymdDot(bt.commonStart) + ' ~ ' + ymdDot(bt.end) + ' (약 ' + bt.commonMonths + '개월)입니다.</span>';
        notice.hidden = false;
      } else {
        notice.innerHTML = "";
        notice.hidden = true;
      }
    }
    setText("btKpiNav", eokman(bt.endNav));
    setText("btKpiNavSub", "원금 대비 주가만 " + pctStr(bt.priceOnlyPct, 1) + " (" + ymdDot(bt.end) + " 기준)");
    setText("btKpiDiv", manWon1(bt.totalDivNet));
    setText("btKpiDivSub", "세전 " + manWon1(bt.totalDivGross) + " · " + bt.tax.short + " 적용");
    setText("btKpiReturn", pctStr(bt.totalRetPct, 1));
    var retEl = $("btKpiReturn");
    if (retEl) retEl.style.color = positive ? "#4ade80" : "#f87171";
    setText("btKpiReturnSub", "가격 변화 " + pctStr(bt.priceOnlyPct, 1) + " + 받은 분배금 (세전)");

    // 차트 1: 수익률 변화 (%)
    $("btReturnChart").innerHTML = lineChartSvg(bt.retPct, {
      gid: "btgRet", color: positive ? "#f7931a" : "#f87171",
      baseValue: 0, baseLabel: "0%", fillBase: 0,
      yFmt: function (v) { return (Math.abs(v) < 0.05 ? "0" : v.toFixed(Math.abs(v) < 10 ? 1 : 0)) + "%"; }
    });
    $("btReturnChart").setAttribute("aria-label", PERIOD_LABEL[P] + " 누적 총수익률 변화 그래프. 최종 " + bt.totalRetPct.toFixed(1) + "%");

    // 차트 2: NAV (평가액)
    $("btNavChart").innerHTML = lineChartSvg(bt.nav, {
      gid: "btgNav", color: "#38bdf8",
      baseValue: bt.principal, baseColor: "#fbbf24",
      fillBase: Math.min(bt.principal, bt.endNav),
      yFmt: function (v) { return shortWon(v); }
    });
    $("btNavChart").setAttribute("aria-label", PERIOD_LABEL[P] + " 포트폴리오 평가액 변화 그래프. 최종 " + Math.round(bt.endNav / 10000).toLocaleString("ko-KR") + "만 원");

    // 차트 3: 매월 세후 현금흐름
    var goalNet = state.goal * 10000;
    $("btFlowChart").innerHTML = barsChartSvg(bt.flow, goalNet, P);
    $("btFlowChart").setAttribute("aria-label", PERIOD_LABEL[P] + " 월별 세후 분배금 막대 그래프. 월 평균 " + Math.round(bt.avgNet / 10000).toLocaleString("ko-KR") + "만 원, 가장 많은 달 " + Math.round(bt.maxFlow / 10000).toLocaleString("ko-KR") + "만 원");

    // 월별 통계
    var fm = function (w) { return w > 0 ? manWon1(w) : "0원"; };
    var stats = [];
    stats.push('<div class="fire-bt-stat"><span>월 평균 (세후)</span><strong>' + fm(bt.avgNet) + '</strong></div>');
    stats.push('<div class="fire-bt-stat"><span>가장 많은 달</span><strong>' + fm(bt.maxFlow) + '</strong></div>');
    stats.push('<div class="fire-bt-stat"><span>가장 적은 달</span><strong>' + fm(bt.minFlow) + '</strong></div>');
    stats.push('<div class="fire-bt-stat"><span>' + periodWord(P) + ' 누적 (세후)</span><strong>' + fm(bt.totalDivNet) + '</strong></div>');
    stats.push('<div class="fire-bt-stat"><span>목표 월 생활비</span><strong>' + fm(goalNet) + '</strong></div>');
    stats.push('<div class="fire-bt-stat"><span>목표 대비 (월 평균)</span><strong>' + (goalNet > 0 ? (bt.avgNet / goalNet * 100).toFixed(0) + "%" : "—") + '</strong></div>');
    $("btFlowStats").innerHTML = stats.join("");

    // 종목별 표
    var rows = [];
    for (var i = 0; i < bt.table.length; i++) {
      var t = bt.table[i];
      var tag = t.late ? ' <span class="fire-bt-tag" title="선택 기간 시작 전에는 상장되지 않아 실제 첫 거래일부터 편입">상장 ' + ymdDot(t.entry).slice(2) + '부터</span>' : "";
      rows.push(
        '<tr><td><span class="fire-dot" style="--c:' + t.color + '"></span>' + esc(t.name) + ' <span class="small muted">' + esc(t.ticker) + '</span>' + tag + '</td>' +
        '<td>' + t.eff.toFixed(1) + '%</td>' +
        '<td style="color:' + (t.retPct >= 0 ? "#4ade80" : "#f87171") + ';font-weight:700">' + pctStr(t.retPct, 1) + '</td>' +
        '<td>' + eokman(t.valueEnd) + '</td>' +
        '<td>' + manWon1(t.divGross) + '</td>' +
        '<td style="color:' + (t.gain >= 0 ? "#4ade80" : "#f87171") + ';font-weight:700">' + (t.gain >= 0 ? "+" : "−") + eokman(Math.abs(t.gain)) + '</td></tr>'
      );
    }
    rows.push(
      '<tr class="is-current"><td>합계 · 포트폴리오</td>' +
      '<td>100.0%</td>' +
      '<td style="font-weight:800;color:' + (bt.totalRetPct >= 0 ? "#4ade80" : "#f87171") + '">' + pctStr(bt.totalRetPct, 1) + '</td>' +
      '<td>' + eokman(bt.endNav) + '</td>' +
      '<td>' + manWon1(bt.totalDivGross) + '</td>' +
      '<td style="font-weight:800">' + (bt.endNav + bt.totalDivGross - bt.principal >= 0 ? "+" : "−") + eokman(Math.abs(bt.endNav + bt.totalDivGross - bt.principal)) + '</td></tr>'
    );
    $("btTableBody").innerHTML = rows.join("");

    // 쉽게 말하면
    var goalCov = goalNet > 0 ? (bt.avgNet / goalNet * 100) : 0;
    var ex = [];
    ex.push("<strong>쉽게 말하면</strong> — " + PERIOD_WORD[P] + "(" + ymdDot(bt.start) + ") " + eokman(bt.principal) + "으로 이 포트폴리오를 샀다면, ");
    ex.push("지금 평가액은 <strong>" + eokman(bt.endNav) + "</strong>(주가만 " + pctStr(bt.priceOnlyPct, 1) + "), 그동안 받은 분배금은 세전 " + manWon1(bt.totalDivGross) + " · 세후 <strong>" + manWon1(bt.totalDivNet) + "</strong>입니다. ");
    ex.push("분배금까지 더한 총수익률은 <strong>" + pctStr(bt.totalRetPct, 1) + "</strong>(세전)이고, 매달 평균 세후 <strong>" + manWon1(bt.avgNet) + "</strong>이 들어와 목표 월 생활비 " + manWon1(goalNet) + "의 <strong>" + goalCov.toFixed(0) + "%</strong>를 채웠습니다.");
    if (bt.nonZeroMonths < flowCount) {
      ex.push(" 분배가 없는 달이 " + (flowCount - bt.nonZeroMonths) + "개 있어 달마다 들어오는 금액 차이가 큽니다.");
    }
    if (bt.lateListed.length) {
      var llNames = [];
      for (var lj = 0; lj < bt.lateListed.length; lj++) llNames.push(bt.lateListed[lj].ticker + "(" + ymdDot(bt.lateListed[lj].entry) + ")");
      ex.push(" 다만 " + llNames.join(", ") + "은(는) " + periodWord(P) + " 전에 상장되지 않아, 상장 전 기간은 현금(수익률 0%)으로 두고 실제 첫 거래일부터 편입했다고 계산했습니다(조합 전체 공통 기간 " + bt.commonMonths + "개월).");
    }
    if (rep) rep.innerHTML = ex.join("");

    // 근거·가정
    var basis = $("btBasis");
    if (basis) {
      basis.innerHTML =
        '<strong>계산 근거</strong> · 기준일 ' + ymdDot(DATA.asOf) + ' 종가 · 기간 ' + ymdDot(bt.start) + ' ~ ' + ymdDot(bt.end) +
        (bt.lateListed.length ? ' · 상장 3년 미만 종목 ' + bt.lateListed.length + '개는 실제 상장일부터 편입(상장 전 기간은 현금 보유·수익률 0%)' : '') +
        ' · 미국 종목은 기간 중 매일의 원/달러 환율(Yahoo USDKRW=X)로 원화 환산(마지막 날 ' + comma(bt.fxEnd) + '원) · ' +
        '세금: ' + esc(bt.tax.label) + ' · 분배금은 분배락일(ex-date) 기준으로 받은 현금으로 계산(재투자 안 함) · ' +
        '매수 수수료·환전 수수료·총보수·물가 미반영 · 데이터 갱신 ' + esc(stampKst(DATA.updatedAt)) + ' (Yahoo Finance) · ' +
        '<strong>과거 ' + periodWord(P) + ' 실측 백테스트이며 미래 수익을 보장하지 않습니다.</strong>';
    }
  }

  function stampKst(iso) {
    var d = new Date(iso);
    if (isNaN(d.getTime())) return iso || "";
    try {
      var parts = new Intl.DateTimeFormat("en-CA", {
        timeZone: "Asia/Seoul", year: "numeric", month: "2-digit", day: "2-digit",
        hour: "2-digit", minute: "2-digit", hourCycle: "h23"
      }).formatToParts(d);
      var o = {};
      for (var i = 0; i < parts.length; i++) o[parts[i].type] = parts[i].value;
      return o.year + "." + o.month + "." + o.day + " " + o.hour + ":" + o.minute + " KST";
    } catch (e) {
      return iso;
    }
  }

  function updateBacktest() {
    if (!DATA || !lastCalc) return;
    try {
      lastBt = computeBacktest(lastCalc);
      renderBacktest(lastBt);
    } catch (e) {
      lastBt = null;
      renderBacktest(null);
      var rep = $("btExplain");
      if (rep) rep.textContent = "백테스트 계산 중 문제가 생겼습니다. 입력을 조금 바꿔 다시 시도해 주세요.";
    }
  }

  /* ---------- 공유 카드용 요약 (sns-share.js 가 읽어 감) ---------- */
  function presetInfo() {
    var btns = document.querySelectorAll("[data-fire-preset]");
    for (var i = 0; i < btns.length; i++) {
      if (btns[i].getAttribute("aria-pressed") === "true") {
        var k = btns[i].getAttribute("data-fire-preset");
        var label = k === "ai" ? "AI 추천" : String(btns[i].textContent || "").replace(/\s+/g, " ").trim();
        return { key: k, label: label };
      }
    }
    return { key: "custom", label: "내 포트폴리오" };
  }
  function backtestFor(c, P) {
    var keep = state.period;
    state.period = P;
    var b = null;
    try { b = computeBacktest(c); } catch (e) { b = null; }
    state.period = keep;
    return b;
  }
  function shareData() {
    if (!DATA || !lastCalc) return null;
    var c = lastCalc;
    if (!c.items.length || c.sumW <= 0) return null;
    var pn = presetInfo();
    var accLabel = state.account === "pension" ? "연금저축·IRP" : state.account === "isa" ? "ISA" : "일반계좌";
    var periods = {};
    var flow12 = [];
    [12, 24, 36].forEach(function (p) {
      var b = backtestFor(c, p);
      if (!b) return;
      periods[p] = {
        retPct: b.totalRetPct, priceOnlyPct: b.priceOnlyPct, endNav: b.endNav,
        totalDivNet: b.totalDivNet, totalDivGross: b.totalDivGross,
        start: b.start, end: b.end, lateCount: b.lateListed.length,
        lateTickers: b.lateListed.map(function (x) { return x.ticker; })
      };
      if (p === 12) flow12 = b.flow.map(function (f) { return { ym: f.ym, net: f.net }; });
    });
    var picks = c.items.map(function (a) {
      return {
        ticker: a.ticker, name: a.item.name, eff: a.eff, yieldPct: a.yieldPct,
        cat: a.cat, color: a.color
      };
    });
    return {
      presetKey: pn.key, presetLabel: pn.label,
      account: state.account, accountLabel: accLabel, taxShort: c.tax.short, taxLabel: c.tax.label,
      principalWon: c.principalWon, principalTxt: eokman(c.principalWon),
      weightedYield: c.weightedYield, yieldTxt: c.weightedYield.toFixed(2) + "%",
      monthlyNet: c.monthlyNet, monthlyNetTxt: manWon1(c.monthlyNet),
      monthlyGross: c.monthlyGross, monthlyGrossTxt: manWon1(c.monthlyGross),
      annualGross: c.annualGross, annualNet: c.annualNet,
      goalWon: c.goalWon, goalTxt: state.goal.toLocaleString("ko-KR") + "만 원",
      rate: c.rate, rateTxt: (c.rate >= 1000 ? "999+" : c.rate.toFixed(1)) + "%",
      needPrincipalTxt: c.needPrincipal > 0 ? eokman(c.needPrincipal) : "—",
      picks: picks, periods: periods, flow12: flow12,
      asOf: DATA.asOf, updatedAt: DATA.updatedAt, period: state.period,
      lateNow: (lastBt && lastBt.lateListed) ? lastBt.lateListed.map(function (x) { return x.ticker; }) : []
    };
  }

  /* ---------- 입력값 저장 ---------- */
  function persist() {
    try {
      localStorage.setItem(STORE_KEY, JSON.stringify({
        principal: state.principal, goal: state.goal, account: state.account,
        pensionRate: state.pensionRate, isaType: state.isaType, period: state.period,
        taxIncome: state.taxIncome, taxSync: state.taxSync,
        weights: state.weights
      }));
    } catch (e) { /* 저장 불가 환경 무시 */ }
  }
  function updateAndSave() {
    update();
    persist();
  }
  function clearPresetPressed() {
    var btns = document.querySelectorAll("[data-fire-preset]");
    for (var i = 0; i < btns.length; i++) btns[i].setAttribute("aria-pressed", "false");
  }
  function applyPreset(name, silent) {
    var p = PRESETS[name];
    if (!p) return;
    state.weights = {};
    for (var tk in p.picks) {
      if (has(p.picks, tk) && ITEMS[tk]) state.weights[tk] = p.picks[tk];
    }
    var btns = document.querySelectorAll("[data-fire-preset]");
    for (var j = 0; j < btns.length; j++) {
      btns[j].setAttribute("aria-pressed", btns[j].getAttribute("data-fire-preset") === name ? "true" : "false");
    }
    setText("firePresetNote", p.note);
    if (!silent) updateAndSave();
  }
  function setPeriod(p, silent) {
    state.period = PERIODS.indexOf(p) >= 0 ? p : 12;
    var btns = document.querySelectorAll("[data-fire-period]");
    for (var i = 0; i < btns.length; i++) {
      btns[i].setAttribute("aria-pressed", btns[i].getAttribute("data-fire-period") === String(state.period) ? "true" : "false");
    }
    if (!silent) updateAndSave();
  }
  function loadSaved() {
    var d = null;
    try {
      var raw = localStorage.getItem(STORE_KEY);
      if (raw) d = JSON.parse(raw);
    } catch (e) { d = null; }
    // v1(옛 계산기)의 목돈·목표·계좌만 물려받는다
    if (!d) {
      try {
        var old = JSON.parse(localStorage.getItem(OLD_KEY) || "null");
        if (old && typeof old === "object") {
          d = { principal: old.principal, goal: old.goal, account: old.account, pensionRate: old.pensionRate, isaType: old.isaType };
        }
      } catch (e) { /* noop */ }
    }
    if (!d || typeof d !== "object") return false;

    if (d.principal != null && $("firePrincipal")) {
      var pv = num(d.principal, 100, 1000000, DEFAULTS.principal);
      $("firePrincipal").value = pv;
      $("firePrincipalRange").value = Math.min(300000, Math.max(1000, pv));
    }
    if (d.goal != null && $("fireGoal")) {
      var gv = num(d.goal, 10, 10000, DEFAULTS.goal);
      $("fireGoal").value = gv;
      $("fireGoalRange").value = Math.min(2000, Math.max(50, gv));
    }
    if (d.account && $("fireAccGeneral")) {
      var radios = document.querySelectorAll('input[name="fireAccount"]');
      for (var k = 0; k < radios.length; k++) radios[k].checked = (radios[k].value === d.account);
    }
    if (d.pensionRate != null && $("firePensionRate")) $("firePensionRate").value = String(num(d.pensionRate, 3.3, 5.5, DEFAULTS.pensionRate));
    if (d.isaType != null && $("fireIsaType")) $("fireIsaType").value = String(num(d.isaType, 200, 400, DEFAULTS.isaType));
    setPeriod(d.period != null ? Number(d.period) : DEFAULTS.period, true);
    if (d.taxSync != null) state.taxSync = !!d.taxSync;
    if (d.taxIncome != null) state.taxIncome = num(d.taxIncome, 0, 100000, 0);

    if (d.weights && typeof d.weights === "object") {
      var valid = {}, any = false;
      for (var tk in d.weights) {
        if (has(d.weights, tk) && ITEMS[tk]) {
          valid[tk] = num(d.weights[tk], 0, 100, 0);
          any = true;
        }
      }
      if (any) {
        state.weights = valid;
        clearPresetPressed();
        setText("firePresetNote", "이 브라우저에 저장된 포트폴리오로 계산합니다. 카드를 누르거나 비중을 바꾸면 자동으로 저장됩니다.");
        return true;
      }
    }
    return false;
  }

  /* ---------- 이벤트 연결 ---------- */
  function bind() {
    var pr = $("firePrincipalRange"), pn = $("firePrincipal");
    if (pr && pn) {
      pr.addEventListener("input", function () { pn.value = pr.value; updateAndSave(); });
      pn.addEventListener("input", function () {
        var v = num(pn.value, 100, 1000000, DEFAULTS.principal);
        pr.value = Math.min(300000, Math.max(1000, v));
        updateAndSave();
      });
      pn.addEventListener("change", function () {
        var v = num(pn.value, 100, 1000000, DEFAULTS.principal);
        pn.value = v;
        if (state.principal !== v) { state.principal = v; updateAndSave(); }
      });
    }
    var gr = $("fireGoalRange"), gn = $("fireGoal");
    if (gr && gn) {
      gr.addEventListener("input", function () { gn.value = gr.value; updateAndSave(); });
      gn.addEventListener("input", function () {
        var v = num(gn.value, 10, 10000, DEFAULTS.goal);
        gr.value = Math.min(2000, Math.max(50, v));
        updateAndSave();
      });
      gn.addEventListener("change", function () {
        var v = num(gn.value, 10, 10000, DEFAULTS.goal);
        gn.value = v;
        if (state.goal !== v) { state.goal = v; updateAndSave(); }
      });
    }

    var radios = document.querySelectorAll('input[name="fireAccount"]');
    for (var i = 0; i < radios.length; i++) radios[i].addEventListener("change", updateAndSave);
    ["firePensionRate", "fireIsaType"].forEach(function (id) {
      var el = $(id);
      if (el) el.addEventListener("change", updateAndSave);
    });

    var presetBtns = document.querySelectorAll("[data-fire-preset]");
    for (var p = 0; p < presetBtns.length; p++) {
      presetBtns[p].addEventListener("click", function (e) {
        var name = (e.currentTarget || e.target).getAttribute("data-fire-preset");
        if (name && PRESETS[name]) applyPreset(name);
      });
    }
    var periodBtns = document.querySelectorAll("[data-fire-period]");
    for (var q = 0; q < periodBtns.length; q++) {
      periodBtns[q].addEventListener("click", function (e) {
        var v = Number((e.currentTarget || e.target).getAttribute("data-fire-period"));
        setPeriod(v);
      });
    }

    // 금융소득종합과세 계산기 입력 (빠른 선택·슬라이더·숫자 입력은 자동 연동을 끄고 직접 입력값으로 계산)
    var taxRange = $("fireTaxIncomeRange"), taxNum = $("fireTaxIncome"), taxSync = $("fireTaxSync");
    function setTaxManual(v) {
      state.taxSync = false;
      state.taxIncome = Math.max(0, Math.min(100000, isFinite(v) ? v : 0));
      updateAndSave();
    }
    if (taxRange) taxRange.addEventListener("input", function () {
      setTaxManual(num(taxRange.value, 0, 100000, 0));
      if (taxNum) taxNum.value = state.taxIncome;
    });
    if (taxNum) {
      taxNum.addEventListener("input", function () { setTaxManual(num(taxNum.value, 0, 100000, 0)); });
      taxNum.addEventListener("change", function () {
        var v = num(taxNum.value, 0, 100000, 0);
        taxNum.value = v;
        setTaxManual(v);
      });
    }
    if (taxSync) taxSync.addEventListener("change", function () {
      state.taxSync = !!taxSync.checked;
      updateAndSave();
    });
    var taxQuick = document.querySelectorAll("[data-fire-tax]");
    for (var t = 0; t < taxQuick.length; t++) {
      taxQuick[t].addEventListener("click", function (e) {
        var v = Number((e.currentTarget || e.target).getAttribute("data-fire-tax"));
        if (isFinite(v)) setTaxManual(v);
      });
    }
    var taxSyncBtn = $("fireTaxSyncBtn");
    if (taxSyncBtn) taxSyncBtn.addEventListener("click", function () {
      state.taxSync = true;
      updateAndSave();
    });

    var norm = $("fireNormalize");
    if (norm) {
      norm.addEventListener("click", function () {
        var picks = orderedPicks();
        var sum = 0, k;
        for (k = 0; k < picks.length; k++) sum += picks[k].w;
        if (sum <= 0) { applyPreset("balanced"); return; }
        var vals = [], acc = 0, maxIdx = 0;
        for (k = 0; k < picks.length; k++) {
          var v = Math.round(picks[k].w / sum * 100);
          vals.push(v);
          acc += v;
          if (vals[k] > vals[maxIdx]) maxIdx = k;
        }
        var diff = 100 - acc;
        if (diff !== 0) vals[maxIdx] = Math.max(0, vals[maxIdx] + diff);
        for (k = 0; k < picks.length; k++) state.weights[picks[k].item.ticker] = vals[k];
        clearPresetPressed();
        updateAndSave();
      });
    }

    var reset = $("fireReset");
    if (reset) {
      reset.addEventListener("click", function () {
        try { localStorage.removeItem(STORE_KEY); localStorage.removeItem(OLD_KEY); } catch (e) { /* noop */ }
        $("firePrincipal").value = DEFAULTS.principal;
        $("firePrincipalRange").value = DEFAULTS.principal;
        $("fireGoal").value = DEFAULTS.goal;
        $("fireGoalRange").value = DEFAULTS.goal;
        $("fireAccGeneral").checked = true;
        $("firePensionRate").value = String(DEFAULTS.pensionRate);
        $("fireIsaType").value = String(DEFAULTS.isaType);
        state.taxSync = true;
        state.taxIncome = 0;
        setPeriod(DEFAULTS.period, true);
        applyPreset("balanced", true);
        updateAndSave();
      });
    }
  }

  /* ---------- 데이터 로드 ---------- */
  function formatStamp(iso) { return stampKst(iso); }

  function onDataReady() {
    ITEMS = DATA.items || {};
    CATS = (DATA.categories || []).map(function (c) {
      var list = [];
      (c.items || []).forEach(function (tk) { if (ITEMS[tk]) list.push(tk); });
      return { id: c.id, name: c.name, color: c.color, basis: c.basis, desc: c.desc, items: list };
    });
    CAT_BY_ID = {};
    CATS.forEach(function (c) { CAT_BY_ID[c.id] = c; });
    // categories[].items 가 없는 예전 데이터는 rank 순으로 채운다 (숫자형 티커는 Object.keys 가 오름차순으로 정렬하므로)
    if (CATS.some(function (c) { return !c.items.length; })) {
      var keyOrder = Object.keys(ITEMS);
      CATS.forEach(function (c) {
        if (c.items.length) return;
        keyOrder.filter(function (k) { return ITEMS[k].cat === c.id; })
          .sort(function (a, b) { return (ITEMS[a].rank || 99) - (ITEMS[b].rank || 99); })
          .forEach(function (k) { c.items.push(k); });
      });
    }
    FX_HISTORY = (DATA.fx && DATA.fx.history) || [];
    buildPicker();
    var loaded = loadSaved();
    if (!loaded) applyPreset("balanced", true);
    var foot = $("fireDataStamp");
    if (foot) foot.textContent = "데이터 기준일 " + DATA.asOf + " · 갱신 " + formatStamp(DATA.updatedAt) + " · 원/달러 " + comma(DATA.fx.usdkrw) + "원 (" + (DATA.fx.source || "") + ")";
    update();
  }

  function loadData() {
    var box = $("firePicker");
    if (!window.fetch) {
      if (box) box.innerHTML = '<p class="small muted fire-picker-loading">이 브라우저에서는 종목 데이터를 불러올 수 없습니다.</p>';
      return;
    }
    fetch(DATA_URL, { cache: "default" })
      .then(function (res) {
        if (!res.ok) throw new Error("HTTP " + res.status);
        return res.json();
      })
      .then(function (j) {
        if (!j || !j.items || !j.categories) throw new Error("bad data");
        DATA = j;
        onDataReady();
      })
      .catch(function (err) {
        if (box) {
          box.innerHTML =
            '<div class="fire-picker-error"><strong>종목 데이터를 불러오지 못했습니다.</strong>' +
            '<span class="small muted">잠시 후 다시 시도해 주세요. (' + esc(err && err.message ? err.message : "error") + ')</span>' +
            '<button type="button" class="btn btn-sm" id="fireRetry">다시 불러오기</button></div>';
          var rb = $("fireRetry");
          if (rb) rb.addEventListener("click", loadData);
        }
      });
  }

  /* 창 폭이 바뀌면(회전·리사이즈) 그래프를 컨테이너 폭에 맞춰 다시 그린다 */
  function bindFinanceTaxResize() {
    if (!window.addEventListener) return;
    var timer = null;
    window.addEventListener("resize", function () {
      if (timer) clearTimeout(timer);
      timer = setTimeout(function () {
        var hh = document.querySelector(".site-header"), root = document.documentElement;
        if (hh && hh.offsetHeight && root && root.style) root.style.setProperty("--fire-head-h", hh.offsetHeight + "px");
        var chartEl = $("fireTaxChart");
        if (!chartEl) return;
        var svg = chartEl.querySelector("svg");
        var w = Math.round(chartEl.clientWidth || 0);
        if (w >= 240 && (!svg || +svg.getAttribute("data-w") !== w)) renderFinanceTax();
      }, 150);
    });
  }

  /* ======================================================================
     3초 UX (2026-12-28) — 히어로 큰 숫자 · 3탭 전환 · 모바일 하단 고정 바
     ====================================================================== */
  var FIRE_TABS = ["summary", "portfolio", "tax"];
  var currentTab = "summary";

  function accountShortLabel() {
    if (state.account === "pension") return "연금저축·IRP (연금소득세 " + state.pensionRate + "%)";
    if (state.account === "isa") return "ISA (비과세 " + state.isaType + "만 원 + 9.9%)";
    return "일반계좌 (배당소득세 15.4%)";
  }

  function updateHero(c) {
    setText("fireHeroMonthly", manWon1(c.monthlyNet));
    setText("fireHeroYield", "가중 분배율 " + c.weightedYield.toFixed(2) + "%");
    setText("fireHeroAcc", accountShortLabel());
    setText("fireSettingsVal", "계좌 유형 · " + accountShortLabel());
    setText("fireMbarMonthly", "월 세후 " + manWon1(c.monthlyNet));
    setText("fireMbarYield", "연 " + c.weightedYield.toFixed(2) + "%");
    var goalTxt = state.goal.toLocaleString("ko-KR") + "만 원";
    var sub;
    if (!c.items.length) sub = "「ETF 편집 & 백테스트」 탭에서 상품을 고르면 바로 계산됩니다.";
    else if (c.sumW <= 0) sub = "비중 합계가 0%예요. 「ETF 편집 & 백테스트」 탭에서 비중을 올려 주세요.";
    else if (c.rate >= 100) sub = "목표 월 " + goalTxt + " 달성 · 월 " + manWon1(c.monthlyNet - c.goalWon) + " 여유 (달성률 " + (c.rate >= 1000 ? "999+" : c.rate.toFixed(1)) + "%)";
    else sub = "목표 월 " + goalTxt + "의 " + c.rate.toFixed(1) + "% · 목표까지 월 " + manWon1(c.goalWon - c.monthlyNet) + " 부족";
    setText("fireHeroSub", sub);
    var fill = $("fireHeroProgFill"), prog = $("fireHeroProg");
    var pct = Math.max(0, Math.min(100, c.rate));
    if (fill) fill.style.width = pct.toFixed(1) + "%";
    if (prog) {
      prog.className = c.rate >= 100 ? "fire-hero-prog is-over" : "fire-hero-prog";
      prog.setAttribute("aria-valuenow", String(Math.round(pct)));
      prog.setAttribute("aria-valuetext", "목표 월 현금흐름 대비 FIRE 달성률 " + c.rate.toFixed(1) + "%");
    }
  }

  function activateTab(name, opts) {
    if (FIRE_TABS.indexOf(name) < 0) name = "summary";
    currentTab = name;
    var panels = document.querySelectorAll("[data-fire-panel]");
    for (var i = 0; i < panels.length; i++) {
      var on = panels[i].getAttribute("data-fire-panel") === name;
      panels[i].hidden = !on;
      panels[i].setAttribute("aria-hidden", on ? "false" : "true");
    }
    var btns = document.querySelectorAll("[data-fire-tab]");
    for (var j = 0; j < btns.length; j++) {
      var b = btns[j], sel = b.getAttribute("data-fire-tab") === name;
      if (b.getAttribute("role") === "tab") {
        b.setAttribute("aria-selected", sel ? "true" : "false");
        b.setAttribute("tabindex", sel ? "0" : "-1");
      } else {
        b.setAttribute("aria-pressed", sel ? "true" : "false");
      }
      if (b.classList) b.classList.toggle("is-active", sel);
    }
    // 숨겨진 동안 그려진 세금 그래프는 폭을 다시 재서 그려야 한다
    if (name === "tax") { try { renderFinanceTax(); } catch (e) { /* noop */ } }
    if (!opts || !opts.noHash) {
      try { history.replaceState(null, "", "#tab-" + name); } catch (e) { /* noop */ }
    }
  }

  function scrollToPanel(name) {
    var panel = document.querySelector('[data-fire-panel="' + name + '"]');
    if (!panel) return;
    var wrapEl = $("fireTabsWrap"), headEl = document.querySelector(".site-header");
    var offset = (headEl && headEl.offsetHeight ? headEl.offsetHeight : 65) + (wrapEl ? wrapEl.offsetHeight : 54);
    var y = panel.getBoundingClientRect().top + (window.pageYOffset || document.documentElement.scrollTop || 0) - offset;
    instantScrollTo(Math.max(0, y));
  }

  /* 사이트 공통 scroll-behavior: smooth 를 무시하고 즉시 이동(탭 전환 0ms 유지) */
  function instantScrollTo(y) {
    try { window.scrollTo({ top: y, left: 0, behavior: "instant" }); }
    catch (e) { try { window.scrollTo(0, y); } catch (e2) { /* noop */ } }
  }
  function instantScrollToEl(el) {
    try { el.scrollIntoView({ behavior: "instant", block: "start" }); }
    catch (e) { try { el.scrollIntoView(); } catch (e2) { /* noop */ } }
  }

  function applyHashTarget(hash, scroll) {
    var h = String(hash || "").replace(/^#/, "");
    if (!h) return false;
    if (h.indexOf("tab-") === 0) {
      var nm = h.slice(4);
      if (FIRE_TABS.indexOf(nm) >= 0) { activateTab(nm, { noHash: true }); return true; }
      return false;
    }
    var el = document.getElementById(h);
    if (!el) return false;
    var panel = el.closest ? el.closest("[data-fire-panel]") : null;
    if (!panel) return false;
    activateTab(panel.getAttribute("data-fire-panel"), { noHash: true });
    if (scroll) { try { instantScrollToEl(el); } catch (e) { /* noop */ } }
    return true;
  }

  function initTabs() {
    var headEl = document.querySelector(".site-header");
    if (headEl && headEl.offsetHeight && document.documentElement.style) {
      document.documentElement.style.setProperty("--fire-head-h", headEl.offsetHeight + "px");
    }
    var btns = document.querySelectorAll("[data-fire-tab]");
    for (var i = 0; i < btns.length; i++) {
      (function (btn) {
        var name = btn.getAttribute("data-fire-tab");
        btn.addEventListener("click", function () {
          activateTab(name);
          scrollToPanel(name);
        });
        if (btn.getAttribute("role") === "tab") {
          btn.addEventListener("keydown", function (e) {
            var idx = FIRE_TABS.indexOf(name);
            var next = null;
            if (e.key === "ArrowRight") next = FIRE_TABS[(idx + 1) % FIRE_TABS.length];
            else if (e.key === "ArrowLeft") next = FIRE_TABS[(idx - 1 + FIRE_TABS.length) % FIRE_TABS.length];
            else if (e.key === "Home") next = FIRE_TABS[0];
            else if (e.key === "End") next = FIRE_TABS[FIRE_TABS.length - 1];
            if (!next) return;
            e.preventDefault();
            activateTab(next);
            var nb = $("fireTabBtn-" + next);
            if (nb) nb.focus();
          });
        }
      })(btns[i]);
    }
    // 본문 안의 앵커(#fire-tax-calc 등)가 숨은 탭의 요소를 가리키면 그 탭을 먼저 연다
    document.addEventListener("click", function (e) {
      var a = e.target && e.target.closest ? e.target.closest('a[href^="#"]') : null;
      if (!a) return;
      var href = a.getAttribute("href") || "";
      if (href.length < 2) return;
      var id = href.slice(1);
      var el = document.getElementById(id);
      if (!el) return;
      var panel = el.closest ? el.closest("[data-fire-panel]") : null;
      if (!panel) return;
      e.preventDefault();
      activateTab(panel.getAttribute("data-fire-panel"), { noHash: true });
      try { history.replaceState(null, "", "#" + id); } catch (err) { /* noop */ }
      try { instantScrollToEl(el); } catch (err2) { /* noop */ }
    });
    window.addEventListener("hashchange", function () { applyHashTarget(location.hash, true); });
    // 첫 진입: #tab-tax · #backtest · #fire-tax-calc 같은 해시에 맞는 탭을 연다
    var opened = applyHashTarget(location.hash, true);
    if (!opened) activateTab("summary", { noHash: true });
  }

  /* 히어로의 [인스타 공유] · [공유하기] 버튼 — 탭 1의 공유 바 버튼을 그대로 눌러 주고 안내 문구를 히어로에 미러링한다 */
  function initHeroShare() {
    var insta = $("fireHeroInsta"), share = $("fireHeroShare"), note = $("fireHeroShareNote");
    if (!insta && !share) return;
    function boxButton(act) {
      var bs = document.querySelectorAll('.sns-share [data-act="' + act + '"]');
      for (var i = 0; i < bs.length; i++) {
        var p = bs[i].closest ? bs[i].closest("[data-fire-panel]") : null;
        if (!p || !p.hidden) return bs[i];
      }
      return bs[0] || null;
    }
    function mirror() {
      if (!note) return;
      var box = document.querySelector("#firePanel-summary .sns-share .sns-share-note");
      if (!box) return;
      note.textContent = String(box.textContent || "").replace(/\s+/g, " ").trim();
      note.className = "fire-hero-share-note" + (box.className.indexOf("is-ok") >= 0 ? " is-ok" : box.className.indexOf("is-err") >= 0 ? " is-err" : "");
    }
    if (insta) insta.addEventListener("click", function () {
      var b = boxButton("instagram");
      if (b) { b.click(); setTimeout(mirror, 80); }
    });
    if (share) share.addEventListener("click", function () {
      var b = boxButton("share");
      if (b) { b.click(); setTimeout(mirror, 80); }
    });
    var box0 = document.querySelector("#firePanel-summary .sns-share");
    if (box0 && window.MutationObserver) {
      var mo = new MutationObserver(function () { mirror(); });
      mo.observe(box0, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ["class"] });
    }
  }

  function init() {
    bind();
    initTabs();
    initHeroShare();
    bindFinanceTaxResize();
    loadData();
  }

  /* 공유 카드(sns-share.js)가 읽는 요약 API */
  window.BTCFire = { shareData: shareData, preset: presetInfo };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
