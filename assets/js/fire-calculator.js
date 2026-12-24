/* ==========================================================================
   fire-calculator.js — FIRE 계산기 (커버드콜·고배당 월 현금흐름 포트폴리오)
   1) 투자 목돈 × 자산군 비중(자동 정규화) × 가정 분배율 → 월 세전/세후 현금흐름
   2) 계좌 유형별 세금 가정: 일반계좌 15.4% / 연금저축·IRP 3.3~5.5% / ISA 비과세+9.9%
   3) FIRE 달성률(목표 월 생활비 대비) 프로그레스 바
   4) 순수 SVG 도넛 차트 + 막대 비교 + 자산군별 표
   외부 라이브러리 없이 동작합니다. 모든 분배율·세율은 단순 가정값입니다.
   ========================================================================== */
(function () {
  "use strict";

  var STORE_KEY = "btcycle.fire.v1";
  var TAX_GENERAL = 0.154;      // 소득세 14% + 지방소득세 1.4%
  var TAX_ISA_EXCESS = 0.099;   // ISA 비과세 한도 초과분 분리과세
  var COMP_TAX_LIMIT = 20000000; // 금융소득 종합과세 기준 (연 2,000만 원)

  var ASSETS = [
    { id: "krcc", name: "한국 커버드콜 ETF", color: "#f7931a", defYield: 9.0 },
    { id: "uscc", name: "미국 커버드콜 ETF", color: "#38bdf8", defYield: 9.0 },
    { id: "krhd", name: "한국 고배당주", color: "#22c55e", defYield: 5.5 },
    { id: "ushd", name: "미국 고배당·배당성장", color: "#a78bfa", defYield: 4.5 },
    { id: "cash", name: "단기 안전자산 / 현금", color: "#94a3b8", defYield: 3.0 }
  ];
  var PRESETS = {
    stable: {
      weights: { krcc: 5, uscc: 10, krhd: 15, ushd: 45, cash: 25 },
      note: "안정형 — 미국 배당성장(SCHD·O) 중심. 가중 분배율은 낮지만 배당 성장과 가격 상승 여력을 더 봅니다."
    },
    balanced: {
      weights: { krcc: 15, uscc: 20, krhd: 20, ushd: 30, cash: 15 },
      note: "균형형 — 커버드콜 35%와 배당성장·고배당 50%, 현금 15%를 섞은 월배당 믹스입니다."
    },
    income: {
      weights: { krcc: 30, uscc: 35, krhd: 20, ushd: 5, cash: 10 },
      note: "고현금흐름형 — 커버드콜 65% 중심. 세전 현금흐름은 가장 크지만 상승 여력이 제한되고 분배율 변동 위험이 큽니다."
    }
  };
  var DEFAULTS = {
    principal: 30000, goal: 250, account: "general",
    pensionRate: 4.4, isaType: 200
  };

  /* ---------- 유틸 ---------- */
  function $(id) { return document.getElementById(id); }
  function setText(id, text) { var el = $(id); if (el) el.textContent = text; }
  function num(v, min, max, fb) {
    var n = parseFloat(String(v == null ? "" : v).replace(/[,\s]/g, ""));
    if (!isFinite(n)) return fb;
    if (n < min) return min;
    if (n > max) return max;
    return n;
  }
  function comma(n) { return Math.round(n).toLocaleString("ko-KR"); }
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
  function round1(n) { return Math.round(n * 10) / 10; }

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
      return {
        net: gross * (1 - r),
        label: "연금소득세 " + pensionRate + "% 가정 (수령 전 과세이연)"
      };
    }
    if (account === "isa") {
      var limit = isaType * 10000;
      var net = isaNet(gross, limit);
      return {
        net: net,
        label: "ISA 비과세 " + isaType + "만 원 + 초과분 9.9% 분리과세"
      };
    }
    return {
      net: gross * (1 - TAX_GENERAL),
      label: "배당소득세 15.4% 원천징수"
    };
  }
  function neededGross(account, pensionRate, isaType, neededNet) {
    if (account === "pension") return neededNet / (1 - pensionRate / 100);
    if (account === "isa") return isaGrossFor(neededNet, isaType * 10000);
    return neededNet / (1 - TAX_GENERAL);
  }

  /* ---------- 상태 읽기 ---------- */
  function readState() {
    var st = {
      principal: num($("firePrincipal").value, 100, 1000000, DEFAULTS.principal),
      goal: num($("fireGoal").value, 10, 10000, DEFAULTS.goal),
      account: DEFAULTS.account,
      pensionRate: num($("firePensionRate").value, 3.3, 5.5, DEFAULTS.pensionRate),
      isaType: num($("fireIsaType").value, 200, 400, DEFAULTS.isaType),
      weights: {},
      yields: {}
    };
    var acc = document.querySelector('input[name="fireAccount"]:checked');
    if (acc) st.account = acc.value;
    for (var i = 0; i < ASSETS.length; i++) {
      var id = ASSETS[i].id;
      var wEl = document.querySelector('[data-fire-weight-num="' + id + '"]');
      var yEl = document.querySelector('[data-fire-yield="' + id + '"]');
      st.weights[id] = wEl ? num(wEl.value, 0, 100, 0) : 0;
      st.yields[id] = yEl ? num(yEl.value, 0, 30, ASSETS[i].defYield) : ASSETS[i].defYield;
    }
    return st;
  }

  /* ---------- 계산 ---------- */
  function compute(st) {
    var principalWon = st.principal * 10000;
    var sumW = 0;
    var i;
    for (i = 0; i < ASSETS.length; i++) sumW += st.weights[ASSETS[i].id];

    var items = [];
    var weightedYield = 0;
    for (i = 0; i < ASSETS.length; i++) {
      var a = ASSETS[i];
      var w = st.weights[a.id];
      var eff = sumW > 0 ? (w / sumW) * 100 : 0;
      var y = st.yields[a.id];
      var alloc = principalWon * (sumW > 0 ? w / sumW : 0);
      var monthlyGross = alloc * (y / 100) / 12;
      weightedYield += (eff / 100) * y;
      items.push({
        id: a.id, name: a.name, color: a.color,
        w: w, eff: eff, yieldPct: y, alloc: alloc, monthlyGross: monthlyGross
      });
    }

    var annualGross = principalWon * weightedYield / 100;
    var tax = taxInfo(st.account, st.pensionRate, st.isaType, annualGross);
    var annualNet = tax.net;
    var monthlyNet = annualNet / 12;
    var goalWon = st.goal * 10000; // 목표 월 생활비 (원, 월 기준)
    var rate = goalWon > 0 ? (monthlyNet / goalWon) * 100 : 0;

    var needGross = weightedYield > 0
      ? neededGross(st.account, st.pensionRate, st.isaType, goalWon * 12)
      : 0;
    var needPrincipal = weightedYield > 0 ? needGross / (weightedYield / 100) : 0;

    // 계좌별 비교 (연금은 현재 선택된 연금소득세율을 그대로 적용)
    var comp = {
      general: annualGross * (1 - TAX_GENERAL) / 12,
      pension: annualGross * (1 - st.pensionRate / 100) / 12,
      isa200: isaNet(annualGross, 200 * 10000) / 12,
      isa400: isaNet(annualGross, 400 * 10000) / 12
    };

    return {
      st: st, sumW: sumW, items: items, weightedYield: weightedYield,
      annualGross: annualGross, monthlyGross: annualGross / 12,
      annualNet: annualNet, monthlyNet: monthlyNet, tax: tax,
      goalWon: goalWon, rate: rate, needPrincipal: needPrincipal, comp: comp
    };
  }

  /* ---------- 도넛 차트 ---------- */
  function renderDonut(c) {
    var box = $("fireDonut");
    if (!box) return;
    var r = 70, C = 2 * Math.PI * r, offset = 0;
    var html = ['<svg viewBox="0 0 200 200" aria-hidden="true" focusable="false">'];
    html.push('<circle cx="100" cy="100" r="70" fill="none" stroke="#162034" stroke-width="24"/>');
    for (var i = 0; i < c.items.length; i++) {
      var it = c.items[i];
      if (it.eff <= 0) continue;
      var len = C * it.eff / 100;
      html.push(
        '<circle cx="100" cy="100" r="70" fill="none" stroke="' + it.color +
        '" stroke-width="24" stroke-dasharray="' + len.toFixed(2) + " " + (C - len).toFixed(2) +
        '" stroke-dashoffset="' + (-offset).toFixed(2) + '" transform="rotate(-90 100 100)"/>'
      );
      offset += len;
    }
    html.push('<text x="100" y="97" text-anchor="middle" font-size="25" font-weight="800" fill="#e8eef8">' + c.weightedYield.toFixed(2) + '%</text>');
    html.push('<text x="100" y="119" text-anchor="middle" font-size="10.5" fill="#93a3b8">가중 평균 분배율</text>');
    html.push('</svg>');
    box.innerHTML = html.join("");
    box.setAttribute("aria-label", "자산군 비중 도넛 차트. 가중평균 연 분배율 " + c.weightedYield.toFixed(2) + "%");

    var lg = $("fireDonutLegend");
    if (!lg) return;
    var out = [];
    for (var j = 0; j < c.items.length; j++) {
      var a = c.items[j];
      out.push(
        '<li><span class="fire-dot" style="--c:' + a.color + '"></span>' +
        '<span class="nm">' + a.name + '</span>' +
        '<span class="pct">' + a.eff.toFixed(1) + '%</span>' +
        '<span class="amt">· ' + manWon1(a.monthlyGross) + '</span></li>'
      );
    }
    lg.innerHTML = out.join("");
  }

  /* ---------- 월 현금흐름 막대 비교 ---------- */
  function renderBars(c) {
    var st = c.st;
    var goalMonth = c.goalWon;
    var rows = [
      { label: "세전", val: c.monthlyGross, cls: "is-gross" },
      { label: "일반계좌 세후", val: c.comp.general, cls: st.account === "general" ? "is-active" : "" },
      { label: "연금저축·IRP 세후", val: c.comp.pension, cls: st.account === "pension" ? "is-active" : "" },
      { label: "ISA 일반형 세후", val: c.comp.isa200, cls: (st.account === "isa" && st.isaType === 200) ? "is-active" : "" },
      { label: "ISA 서민형 세후", val: c.comp.isa400, cls: (st.account === "isa" && st.isaType === 400) ? "is-active" : "" }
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
    setText("fireBarsNote", "막대 길이는 가장 큰 금액을 기준으로 비교한 값입니다. 목표 월 생활비는 " + manWon1(goalMonth) + "이고, 점선이 그 위치입니다. 연금저축·IRP는 위에서 고른 연금소득세율(" + st.pensionRate + "%)을 기준으로 계산했습니다.");
  }

  /* ---------- 자산군별 표 ---------- */
  function renderTable(c) {
    var body = $("fireBreakBody");
    if (!body) return;
    var rows = [];
    for (var i = 0; i < c.items.length; i++) {
      var a = c.items[i];
      var share = c.monthlyGross > 0 ? a.monthlyGross / c.monthlyGross : 0;
      rows.push(
        '<tr><td><span class="fire-dot" style="--c:' + a.color + '"></span>' + a.name + '</td>' +
        '<td>' + a.eff.toFixed(1) + '%</td>' +
        '<td>' + a.yieldPct.toFixed(1) + '%</td>' +
        '<td>' + eokman(a.alloc) + '</td>' +
        '<td>' + manWon1(a.monthlyGross) + '</td>' +
        '<td>' + manWon1(c.monthlyNet * share) + '</td></tr>'
      );
    }
    rows.push(
      '<tr class="is-current"><td>합계 · 가중평균</td>' +
      '<td>' + (c.sumW > 0 ? "100.0%" : "0.0%") + '</td>' +
      '<td>' + c.weightedYield.toFixed(2) + '%</td>' +
      '<td>' + eokman(c.st.principal * 10000) + '</td>' +
      '<td>' + manWon1(c.monthlyGross) + '</td>' +
      '<td>' + manWon1(c.monthlyNet) + '</td></tr>'
    );
    body.innerHTML = rows.join("");
  }

  /* ---------- 화면 갱신 ---------- */
  function update() {
    var st = readState();
    var c = compute(st);
    var principalWon = st.principal * 10000;
    var i;

    // 비중 합계·정규화 안내
    setText("fireWeightSum", round1(c.sumW).toLocaleString("ko-KR"));
    var note = $("fireNormNote");
    if (note) {
      if (c.sumW <= 0) {
        note.textContent = "비중 합계가 0%입니다 — 슬라이더를 올려 주세요";
        note.className = "fire-norm-note is-warn";
      } else if (Math.abs(c.sumW - 100) < 0.05) {
        note.textContent = "합계 100% — 입력한 비중을 그대로 적용합니다";
        note.className = "fire-norm-note";
      } else {
        note.textContent = "합계 " + round1(c.sumW) + "% → 100%로 자동 정규화해 계산합니다";
        note.className = "fire-norm-note is-warn";
      }
    }
    for (i = 0; i < c.items.length; i++) {
      var effEl = document.querySelector('[data-fire-eff="' + c.items[i].id + '"]');
      if (effEl) effEl.textContent = c.items[i].eff.toFixed(1) + "%";
    }

    // 계좌별 하위 입력 표시
    var pBox = $("firePensionBox");
    var iBox = $("fireIsaBox");
    if (pBox) pBox.hidden = st.account !== "pension";
    if (iBox) iBox.hidden = st.account !== "isa";

    // 상단 KPI
    setText("fireKpiPrincipal", eokman(principalWon));
    setText("fireKpiPrincipalSub", wonStr(principalWon));
    setText("fireKpiYield", c.weightedYield.toFixed(2) + "%");
    setText("fireKpiYieldSub", "비중 가중 합계 (가정값 · 직접 수정 가능)");
    setText("fireKpiMonthly", manWon1(c.monthlyNet));
    setText("fireKpiMonthlySub", "세전 " + manWon1(c.monthlyGross) + " · 연 세금 " + manWon1(c.annualGross - c.annualNet));
    setText("fireKpiRate", (c.rate >= 1000 ? "999+" : c.rate.toFixed(1)) + "%");
    setText("fireKpiRateSub", c.rate >= 100
      ? "목표 달성 — 월 " + manWon1(c.monthlyNet - c.goalWon) + " 여유"
      : "목표 " + manWon1(c.goalWon) + " 대비 부족 " + manWon1(c.goalWon - c.monthlyNet));

    // 프로그레스 바
    setText("fireGoalLabel", st.goal.toLocaleString("ko-KR") + "만 원");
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
    if (c.weightedYield <= 0) {
      note2 = "분배율이 모두 0%라 현금흐름을 계산할 수 없습니다. 자산군의 가정 분배율을 입력해 주세요.";
    } else if (over) {
      note2 = "현재 목돈으로 목표 월 생활비를 채웁니다. 같은 가정에서 목표를 채우는 데 필요한 목돈은 약 " + eokman(c.needPrincipal) + "입니다.";
    } else {
      var extra = c.needPrincipal - principalWon;
      note2 = "같은 가정으로 목표를 채우려면 목돈이 약 " + eokman(c.needPrincipal) + " 필요합니다. 지금 목돈보다 " + eokman(extra) + " 더 있어야 합니다.";
    }
    setText("fireProgressNote", note2);

    // 종합과세 경고 (일반계좌 + 연 2,000만 원 초과)
    var warn = $("fireWarn");
    if (warn) {
      if (st.account === "general" && c.annualGross > COMP_TAX_LIMIT) {
        warn.hidden = false;
        setText("fireWarnText",
          "연 세전 분배금이 " + manWon1(c.annualGross) + "으로 금융소득 2,000만 원을 넘습니다. 다른 이자·배당 소득까지 합치면 " +
          "6~45% 누진세율로 종합과세되어 세금이 더 늘 수 있습니다(원천징수 15.4%는 선납 처리). " +
          "ISA·연금저축으로 나눠 담는 방법은 아래 계좌별 절세 가이드를 참고하세요.");
      } else {
        warn.hidden = true;
      }
    }

    renderDonut(c);
    renderBars(c);
    renderTable(c);
  }

  /* ---------- 입력값 저장 ---------- */
  function persist() {
    try {
      var st = readState();
      localStorage.setItem(STORE_KEY, JSON.stringify(st));
    } catch (e) { /* 저장 불가 환경 무시 */ }
  }
  function setPair(assetId, value) {
    var r = document.querySelector('[data-fire-weight="' + assetId + '"]');
    var n = document.querySelector('[data-fire-weight-num="' + assetId + '"]');
    if (r) r.value = value;
    if (n) n.value = value;
  }
  function applyPreset(name, silent) {
    var p = PRESETS[name];
    if (!p) return;
    for (var i = 0; i < ASSETS.length; i++) {
      var a = ASSETS[i];
      setPair(a.id, p.weights[a.id]);
      var yEl = document.querySelector('[data-fire-yield="' + a.id + '"]');
      if (yEl) yEl.value = a.defYield;
    }
    var btns = document.querySelectorAll("[data-fire-preset]");
    for (var j = 0; j < btns.length; j++) {
      btns[j].setAttribute("aria-pressed", btns[j].getAttribute("data-fire-preset") === name ? "true" : "false");
    }
    setText("firePresetNote", p.note);
    if (!silent) { update(); persist(); }
  }
  function loadSaved() {
    try {
      var raw = localStorage.getItem(STORE_KEY);
      if (!raw) return false;
      var d = JSON.parse(raw);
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
      for (var i = 0; i < ASSETS.length; i++) {
        var id = ASSETS[i].id;
        if (d.weights && d.weights[id] != null) setPair(id, num(d.weights[id], 0, 100, 0));
        if (d.yields && d.yields[id] != null) {
          var yEl = document.querySelector('[data-fire-yield="' + id + '"]');
          if (yEl) yEl.value = num(d.yields[id], 0, 30, ASSETS[i].defYield);
        }
      }
      var btns = document.querySelectorAll("[data-fire-preset]");
      for (var b = 0; b < btns.length; b++) btns[b].setAttribute("aria-pressed", "false");
      setText("firePresetNote", "이 브라우저에 저장된 설정으로 계산합니다. 비중·분배율을 바꾸면 자동으로 다시 계산되고 저장됩니다.");
      return true;
    } catch (e) {
      return false;
    }
  }

  /* ---------- 이벤트 연결 ---------- */
  function bind() {
    var pr = $("firePrincipalRange"), pn = $("firePrincipal");
    if (pr && pn) {
      pr.addEventListener("input", function () { pn.value = pr.value; update(); persist(); });
      pn.addEventListener("input", function () {
        var v = num(pn.value, 100, 1000000, DEFAULTS.principal);
        pr.value = Math.min(300000, Math.max(1000, v));
        update(); persist();
      });
      pn.addEventListener("change", function () { pn.value = num(pn.value, 100, 1000000, DEFAULTS.principal); update(); persist(); });
    }
    var gr = $("fireGoalRange"), gn = $("fireGoal");
    if (gr && gn) {
      gr.addEventListener("input", function () { gn.value = gr.value; update(); persist(); });
      gn.addEventListener("input", function () {
        var v = num(gn.value, 10, 10000, DEFAULTS.goal);
        gr.value = Math.min(2000, Math.max(50, v));
        update(); persist();
      });
      gn.addEventListener("change", function () { gn.value = num(gn.value, 10, 10000, DEFAULTS.goal); update(); persist(); });
    }

    var radios = document.querySelectorAll('input[name="fireAccount"]');
    for (var i = 0; i < radios.length; i++) {
      radios[i].addEventListener("change", function () { update(); persist(); });
    }
    ["firePensionRate", "fireIsaType"].forEach(function (id) {
      var el = $(id);
      if (el) el.addEventListener("change", function () { update(); persist(); });
    });

    for (var a = 0; a < ASSETS.length; a++) {
      (function (id) {
        var r = document.querySelector('[data-fire-weight="' + id + '"]');
        var n = document.querySelector('[data-fire-weight-num="' + id + '"]');
        var y = document.querySelector('[data-fire-yield="' + id + '"]');
        if (r && n) {
          r.addEventListener("input", function () {
            n.value = r.value;
            clearPresetPressed();
            update(); persist();
          });
          n.addEventListener("input", function () {
            var v = num(n.value, 0, 100, 0);
            r.value = v;
            clearPresetPressed();
            update(); persist();
          });
          n.addEventListener("change", function () {
            n.value = num(n.value, 0, 100, 0);
            update(); persist();
          });
        }
        if (y) {
          y.addEventListener("input", function () { clearPresetPressed(); update(); persist(); });
          y.addEventListener("change", function () { y.value = num(y.value, 0, 30, ASSETS[a].defYield); update(); persist(); });
        }
      })(ASSETS[a].id);
    }

    var presetBtns = document.querySelectorAll("[data-fire-preset]");
    for (var p = 0; p < presetBtns.length; p++) {
      presetBtns[p].addEventListener("click", function (e) {
        var name = (e.currentTarget || e.target).getAttribute("data-fire-preset");
        if (name && PRESETS[name]) applyPreset(name);
      });
    }

    var norm = $("fireNormalize");
    if (norm) {
      norm.addEventListener("click", function () {
        var st = readState();
        var sum = 0, k;
        for (k = 0; k < ASSETS.length; k++) sum += st.weights[ASSETS[k].id];
        if (sum <= 0) { applyPreset("balanced"); return; }
        var vals = [], acc = 0, maxIdx = 0;
        for (k = 0; k < ASSETS.length; k++) {
          var v = Math.round(st.weights[ASSETS[k].id] / sum * 100);
          vals.push(v);
          acc += v;
          if (vals[k] > vals[maxIdx]) maxIdx = k;
        }
        var diff = 100 - acc;
        if (diff !== 0) vals[maxIdx] = Math.max(0, vals[maxIdx] + diff);
        for (k = 0; k < ASSETS.length; k++) setPair(ASSETS[k].id, vals[k]);
        clearPresetPressed();
        update(); persist();
      });
    }

    var reset = $("fireReset");
    if (reset) {
      reset.addEventListener("click", function () {
        try { localStorage.removeItem(STORE_KEY); } catch (e) { /* noop */ }
        $("firePrincipal").value = DEFAULTS.principal;
        $("firePrincipalRange").value = DEFAULTS.principal;
        $("fireGoal").value = DEFAULTS.goal;
        $("fireGoalRange").value = DEFAULTS.goal;
        $("fireAccGeneral").checked = true;
        $("firePensionRate").value = String(DEFAULTS.pensionRate);
        $("fireIsaType").value = String(DEFAULTS.isaType);
        applyPreset("balanced", true);
        update();
      });
    }
  }
  function clearPresetPressed() {
    var btns = document.querySelectorAll("[data-fire-preset]");
    for (var i = 0; i < btns.length; i++) btns[i].setAttribute("aria-pressed", "false");
  }

  function init() {
    bind();
    var loaded = loadSaved();
    if (!loaded) applyPreset("balanced", true);
    update();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
