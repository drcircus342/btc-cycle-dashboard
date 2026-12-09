/* ==========================================================================
   cashflow.js — 월배당 현금흐름 목표 계산기
   1) 목표 월 현금흐름 역산 (배당소득세 15.4% 반영)
   2) 연도별 도달 시뮬레이션 + SVG 차트 + 표
   3) 입력값 localStorage 저장/초기화
   외부 라이브러리 없이 동작합니다.
   ========================================================================== */
(function () {
  "use strict";

  var TAX_RATE = 0.154; // 소득세 14% + 지방소득세 1.4%
  var STORE_KEY = "btcycle.cashflow.v1";
  var SVG_NS = "http://www.w3.org/2000/svg";

  /* ---------- 유틸 ---------- */
  function $(id) {
    return document.getElementById(id);
  }
  function setText(id, text) {
    var el = $(id);
    if (el) el.textContent = text;
  }
  function clampNum(raw, min, max, fallback) {
    var n = parseFloat(String(raw).replace(/[,\s]/g, ""));
    if (!isFinite(n)) return fallback;
    if (n < min) return min;
    if (n > max) return max;
    return n;
  }
  function comma(n) {
    return Math.round(n).toLocaleString("ko-KR");
  }
  function won(n) {
    var neg = n < 0;
    return (neg ? "−" : "") + "₩" + comma(Math.abs(n));
  }
  function manWon(n) {
    var neg = n < 0;
    return (neg ? "−" : "") + comma(Math.abs(n) / 10000) + "만 원";
  }
  /** 원 단위 금액을 "17억 7,305만 원" 형태로 */
  function eokman(n) {
    var neg = n < 0;
    var man = Math.round(Math.abs(n) / 10000);
    var eok = Math.floor(man / 10000);
    var rest = man % 10000;
    var s;
    if (eok === 0) s = comma(man) + "만 원";
    else if (rest === 0) s = comma(eok) + "억 원";
    else s = comma(eok) + "억 " + comma(rest) + "만 원";
    return (neg ? "−" : "") + s;
  }
  /** 축 눈금용 짧은 표기: 1.2억 / 4,500만 */
  function shortMoney(n) {
    if (n >= 100000000) return (n / 100000000).toFixed(n >= 1000000000 ? 0 : 1) + "억";
    if (n >= 10000) return comma(n / 10000) + "만";
    return comma(n);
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

  /* ---------- 계산 모델 ---------- */
  /**
   * 매달 적립하고, 자산은 월 복리로 늘린다.
   * 그해 배당금 = 그해 평균 자산 x 연 배당률 (매월 계산해 합산)
   */
  function simulate(startWon, monthlyWon, yieldPct, growthPct, years, drip) {
    var asset = startWon;
    var y = yieldPct / 100;
    var g = Math.pow(1 + growthPct / 100, 1 / 12) - 1;
    var rows = [];
    for (var i = 1; i <= years; i++) {
      var divGross = 0;
      for (var m = 0; m < 12; m++) {
        asset += monthlyWon;
        var before = asset;
        asset = asset * (1 + g);
        divGross += ((before + asset) / 2) * y / 12;
      }
      var divNet = divGross * (1 - TAX_RATE);
      if (drip) asset += divNet;
      rows.push({
        year: i,
        asset: asset,
        divGross: divGross,
        divNet: divNet,
        monthly: divNet / 12
      });
    }
    return rows;
  }

  /* ---------- 시나리오 프리셋 ---------- */
  var PRESETS = {
    dividend: {
      note:
        "배당 ETF로 세후 월 300만 원을 만드는 조건입니다. 배당률 3.0%는 SCHD 최근 12개월 배당수익률(2026-12-08 기준 2.97%)에 가까운 수준이고, 세금은 배당소득세 15.4%를 뺀 세후 기준입니다. 필요 원금은 약 14억 1,800만 원으로 계산됩니다.",
      values: { targetMan: "300", yieldNum: "3", startMan: "5000", monthlyMan: "100", simYieldNum: "3", growthRate: "5", yearsNum: "15" },
      taxMode: "net",
      drip: "on"
    },
    tax: {
      note:
        "연금저축·ISA로 절세 계좌를 먼저 채우는 시나리오입니다. 아래 계산은 일반 계좌 15.4% 기준이므로, 실제로는 ISA(비과세 200만 원 + 초과분 9.9%)와 연금저축(과세이연·연금수령 3.3~5.5%)에서 같은 원금으로 세후 현금흐름이 더 커집니다.",
      values: { targetMan: "300", yieldNum: "4", startMan: "3000", monthlyMan: "100", simYieldNum: "4", growthRate: "5", yearsNum: "12" },
      taxMode: "net",
      drip: "on"
    },
    btc: {
      note:
        "비트코인은 배당이 없어 '연 배당률' 자리에 연 인출률을 넣어 계산합니다. 4% 인출·가격 상승 0%·배당 재투자 OFF로 둔 보수적 조건입니다. 실제 비트코인은 -70~80% 낙폭이 반복돼, 인출률이 높으면 원금이 빠르게 줄 수 있습니다.",
      values: { targetMan: "300", yieldNum: "4", startMan: "30000", monthlyMan: "100", simYieldNum: "4", growthRate: "0", yearsNum: "20" },
      taxMode: "net",
      drip: "off"
    }
  };

  /* ---------- 상태 ---------- */
  var state = { chartRows: null, chartGoal: 0, preset: null }; 

  function setPresetNote(name) {
    var note = $("presetNote");
    var buttons = document.querySelectorAll("[data-preset]");
    for (var i = 0; i < buttons.length; i++) {
      var on = buttons[i].getAttribute("data-preset") === name;
      buttons[i].setAttribute("aria-pressed", on ? "true" : "false");
    }
    state.preset = name || null;
    if (!note) return;
    if (name && PRESETS[name]) {
      note.textContent = PRESETS[name].note;
      note.hidden = false;
    } else {
      note.textContent = "";
      note.hidden = true;
    }
  }

  function applyPreset(name, overrides) {
    var p = PRESETS[name];
    if (!p) return false;
    for (var id in p.values) {
      if (Object.prototype.hasOwnProperty.call(p.values, id) && $(id)) $(id).value = p.values[id];
    }
    if ($("taxNet")) $("taxNet").checked = p.taxMode !== "gross";
    if ($("taxGross")) $("taxGross").checked = p.taxMode === "gross";
    if ($("dripOn")) $("dripOn").checked = p.drip !== "off";
    if ($("dripOff")) $("dripOff").checked = p.drip === "off";

    if (overrides) {
      if (overrides.target != null && $("targetMan")) $("targetMan").value = overrides.target;
      if (overrides.yield != null) {
        if ($("yieldNum")) $("yieldNum").value = overrides.yield;
        if ($("simYieldNum")) $("simYieldNum").value = overrides.yield;
      }
      if (overrides.start != null && $("startMan")) $("startMan").value = overrides.start;
      if (overrides.monthly != null && $("monthlyMan")) $("monthlyMan").value = overrides.monthly;
      if (overrides.growth != null && $("growthRate")) $("growthRate").value = overrides.growth;
      if (overrides.years != null && $("yearsNum")) $("yearsNum").value = overrides.years;
      if (overrides.tax === "gross") {
        if ($("taxGross")) $("taxGross").checked = true;
        if ($("taxNet")) $("taxNet").checked = false;
      } else if (overrides.tax === "net") {
        if ($("taxNet")) $("taxNet").checked = true;
        if ($("taxGross")) $("taxGross").checked = false;
      }
    }
    syncPairs();
    setPresetNote(name);
    if (overrides && (overrides.target != null || overrides.yield != null)) {
      var note = $("presetNote");
      if (note && !note.hidden) {
        note.textContent += " 링크로 전달된 목표 금액·배당률이 입력칸에 적용되어 있습니다.";
      }
    }
    update();
    return true;
  }

  /** URL 쿼리(?preset=dividend&target=300&yield=3)를 읽어 해당 시나리오를 세팅합니다. */
  function applyQuery() {
    var params;
    try {
      params = new URLSearchParams(location.search);
    } catch (e) {
      return false;
    }
    var name = params.get("preset");
    if (name && !PRESETS[name]) name = null;

    var overrides = {};
    var map = {
      target: ["targetMan", 10, 100000],
      start: ["startMan", 0, 1000000],
      monthly: ["monthlyMan", 0, 10000],
      years: ["yearsNum", 1, 30]
    };
    var hasOverride = false;
    Object.keys(map).forEach(function (key) {
      var raw = params.get(key);
      if (raw == null || raw === "") return;
      var n = clampNum(raw, map[key][1], map[key][2], null);
      if (n == null) return;
      overrides[key] = key === "years" ? Math.round(n) : n;
      hasOverride = true;
    });
    var y = params.get("yield");
    if (y != null && y !== "") {
      var yn = clampNum(y, 1, 15, null);
      if (yn != null) { overrides.yield = yn; hasOverride = true; }
    }
    var tax = params.get("tax");
    if (tax === "gross" || tax === "net") { overrides.tax = tax; hasOverride = true; }

    if (!name && !hasOverride) return false;
    if (name) return applyPreset(name, overrides);

    // preset 없이 값만 온 경우: 현재 입력값 위에 덮어씁니다.
    if ($("targetMan") && overrides.target != null) $("targetMan").value = overrides.target;
    if (overrides.yield != null) {
      if ($("yieldNum")) $("yieldNum").value = overrides.yield;
      if ($("simYieldNum")) $("simYieldNum").value = overrides.yield;
    }
    if ($("startMan") && overrides.start != null) $("startMan").value = overrides.start;
    if ($("monthlyMan") && overrides.monthly != null) $("monthlyMan").value = overrides.monthly;
    if ($("growthRate") && overrides.growth != null) $("growthRate").value = overrides.growth;
    if ($("yearsNum") && overrides.years != null) $("yearsNum").value = overrides.years;
    if (overrides.tax === "gross" && $("taxGross")) $("taxGross").checked = true;
    if (overrides.tax === "net" && $("taxNet")) $("taxNet").checked = true;
    syncPairs();
    setPresetNote(null);
    update();
    return true;
  }

  function readTaxMode() {
    var net = $("taxNet");
    return net && net.checked ? "net" : "gross";
  }

  /* ---------- 1. 역산기 ---------- */
  function calcReverse() {
    var targetMan = clampNum($("targetMan").value, 10, 100000, 500);
    var yieldPct = clampNum($("yieldNum").value, 1, 15, 4);
    var isNet = readTaxMode() === "net";

    var monthlyGoal = targetMan * 10000;         // 목표 월 금액(원)
    var annualTarget = monthlyGoal * 12;         // 연 기준 금액(원)
    var annualGross, annualNet;

    if (isNet) {
      annualNet = annualTarget;
      annualGross = annualNet / (1 - TAX_RATE);
    } else {
      annualGross = annualTarget;
      annualNet = annualGross * (1 - TAX_RATE);
    }
    var tax = annualGross - annualNet;
    var principal = annualGross / (yieldPct / 100);

    setText("needPrincipal", eokman(principal));
    setText("needPrincipalWon", won(principal));
    setText("annualGross", manWon(annualGross) + " (" + won(annualGross) + ")");
    setText("taxAmount", manWon(tax));
    setText("annualNet", manWon(annualNet));
    setText("monthlyNet", manWon(annualNet / 12));

    // 보조 지표
    var multiple = annualTarget > 0 ? principal / annualTarget : 0;
    setText("multipleOut", multiple.toFixed(2) + "배");
    setText("dailyOut", manWon(annualNet / 365));

    renderCompare(yieldPct, isNet, monthlyGoal);

    return {
      targetMan: targetMan,
      yieldPct: yieldPct,
      isNet: isNet,
      goalMonthlyNet: annualNet / 12,
      principal: principal
    };
  }

  function renderCompare(currentYield, isNet, monthlyGoal) {
    var body = $("compareBody");
    if (!body) return;
    var rows = [
      { y: 3, tag: "보수적" },
      { y: 4, tag: "기본" },
      { y: 5, tag: "균형" },
      { y: 6, tag: "고배당" }
    ];
    var base = null;
    var frag = document.createDocumentFragment();

    rows.forEach(function (r) {
      var monthlyGoalWon = isNet ? monthlyGoal : monthlyGoal * (1 - TAX_RATE);
      var annualNet = monthlyGoalWon * 12;
      var annualGross = isNet ? annualNet / (1 - TAX_RATE) : monthlyGoal * 12;
      var principal = annualGross / (r.y / 100);
      if (r.y === 4) base = principal;

      var tr = document.createElement("tr");
      if (Math.abs(r.y - currentYield) < 0.05) tr.className = "is-current";

      var th = document.createElement("td");
      th.innerHTML = "<strong>" + r.y + ".0%</strong> <span class=\"tiny muted\">" + r.tag + "</span>";

      var p = document.createElement("td");
      p.innerHTML = "<strong>" + eokman(principal) + "</strong>";

      var g = document.createElement("td");
      g.textContent = manWon(annualGross);

      var n = document.createElement("td");
      n.textContent = manWon(annualNet);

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

    // 4% 대비 차이 (base 계산 후 채움)
    var cells = body.querySelectorAll(".diff-cell");
    for (var i = 0; i < cells.length; i++) {
      var val = parseFloat(cells[i].getAttribute("data-base"));
      var delta = val - base;
      if (Math.abs(delta) < 1) {
        cells[i].innerHTML = "<span class=\"badge badge-btc\">기준</span>";
      } else {
        cells[i].textContent = (delta > 0 ? "+" : "−") + eokman(Math.abs(delta));
        cells[i].className = "diff-cell " + (delta > 0 ? "down" : "up");
      }
    }
  }

  /* ---------- 2. 시뮬레이터 ---------- */
  function calcSim(reverse) {
    var startMan = clampNum($("startMan").value, 0, 1000000, 5000);
    var monthlyMan = clampNum($("monthlyMan").value, 0, 10000, 200);
    var simYield = clampNum($("simYieldNum").value, 1, 15, 4);
    var growth = clampNum($("growthRate").value, 0, 15, 5);
    var years = Math.round(clampNum($("yearsNum").value, 1, 30, 10));
    var drip = !($("dripOff") && $("dripOff").checked);

    var startWon = startMan * 10000;
    var monthlyWon = monthlyMan * 10000;
    var goalMonthly = reverse.goalMonthlyNet;

    var rows = simulate(startWon, monthlyWon, simYield, growth, years, drip);
    var rowsOff = simulate(startWon, monthlyWon, simYield, growth, years, false);

    var last = rows[rows.length - 1];
    var lastOff = rowsOff[rowsOff.length - 1];

    setText("endAssetLabel", years + "년 뒤 예상 총자산");
    setText("endAsset", eokman(last.asset));
    setText("endAssetWon", won(last.asset));
    setText("endDivGross", manWon(last.divGross));
    setText("endMonthly", manWon(last.monthly));
    setText("goalMonthlyOut", manWon(goalMonthly));

    // 배당 재투자 효과 (같은 기간·같은 조건에서 재투자 여부만 다르게)
    var onEnd = simulate(startWon, monthlyWon, simYield, growth, years, true)[years - 1].asset;
    var offEnd = lastOff.asset;
    var diff = onEnd - offEnd;
    var pct = offEnd > 0 ? (diff / offEnd) * 100 : 0;
    setText(
      "dripEffect",
      (drip ? "" : "재투자 시 ") +
        (diff >= 0 ? "+" : "−") + eokman(Math.abs(diff)) +
        " (" + (diff >= 0 ? "+" : "−") + Math.abs(pct).toFixed(0) + "%)"
    );
    setText("dripOnOut", eokman(onEnd));
    setText("dripOffOut", eokman(offEnd));
    setText("dripGapOut", (diff >= 0 ? "+" : "−") + eokman(Math.abs(diff)));

    // 목표 달성 판정 (필요하면 40년까지 확장 탐색)
    var horizon = Math.max(years, 40);
    var extended = horizon > years
      ? simulate(startWon, monthlyWon, simYield, growth, horizon, drip)
      : rows;
    var reachYear = 0;
    for (var i = 0; i < extended.length; i++) {
      if (extended[i].monthly >= goalMonthly) { reachYear = extended[i].year; break; }
    }
    renderGoal(reachYear, years, goalMonthly, last, reverse);

    // 차트 · 표
    state.chartRows = rows;
    state.chartGoal = goalMonthly;
    drawChart(rows, goalMonthly);
    renderTable(rows, goalMonthly);
  }

  function renderGoal(reachYear, years, goalMonthly, last, reverse) {
    var banner = $("goalBanner");
    var title = $("goalTitle");
    var desc = $("goalDesc");
    if (!banner || !title || !desc) return;

    banner.className = "goal-banner";
    if (reachYear === 0) {
      banner.className = "goal-banner is-no";
      title.textContent = "아직 목표에 닿지 않습니다";
      desc.textContent =
        "현재 조건으로는 40년이 지나도 월 " + manWon(goalMonthly) + "에 미치지 못합니다. " +
        "적립금을 늘리거나 기간·배당률 가정을 조정해 보세요.";
    } else if (reachYear <= years) {
      banner.className = "goal-banner is-ok";
      title.textContent = reachYear + "년차에 목표 달성";
      desc.textContent =
        "그해 세후 월 현금흐름 " + manWon(goalMonthly) + "을 넘습니다. " +
        "설정 기간(" + years + "년) 안에 들어옵니다.";
    } else {
      banner.className = "goal-banner is-no";
      title.textContent = "약 " + reachYear + "년차에 도달 (기간 밖)";
      desc.textContent =
        "설정한 " + years + "년 안에는 부족하고, 같은 조건을 이어가면 " + reachYear + "년차에 월 " +
        manWon(goalMonthly) + "을 넘습니다. 기간을 늘려 표에서 확인해 보세요.";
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
      c1.textContent = r.year + "년";

      var c2 = document.createElement("td");
      c2.textContent = eokman(r.asset);

      var c3 = document.createElement("td");
      c3.textContent = manWon(r.divGross);

      var c4 = document.createElement("td");
      c4.textContent = manWon(r.monthly);

      var c5 = document.createElement("td");
      if (hit) c5.innerHTML = "<span class=\"badge badge-up\">달성</span>";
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

  /* ---------- 3. SVG 차트 ---------- */
  function drawChart(rows, goalMonthly) {
    var box = $("cfChartBox");
    if (!box || !rows || !rows.length) return;

    box.innerHTML = "";
    var W = Math.max(280, Math.round(box.clientWidth || 640));
    var narrow = W < 470;
    var n = rows.length;
    var H = narrow ? 250 : 310;
    var pad = { l: narrow ? 40 : 58, r: narrow ? 44 : 58, t: 16, b: narrow ? 30 : 34 };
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
      "aria-label": "연도별 총자산 막대와 세후 월 현금흐름 선 그래프"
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

    // 축 이름은 범례에서 설명하므로 눈금 라벨만 남김 (상단 라벨과 겹치지 않게)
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
      tt.textContent = r.year + "년차 총자산 " + eokman(r.asset);
      rect.appendChild(tt);
      svg.appendChild(rect);
    });

    // 월 현금흐름 선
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
      tt.textContent = r.year + "년차 세후 월 " + manWon(r.monthly);
      c.appendChild(tt);
      svg.appendChild(c);
    });

    // 목표선
    if (goalMonthly > 0 && goalMonthly <= mMax) {
      var gy = pad.t + ph - ph * (goalMonthly / mMax);
      svg.appendChild(svgEl("line", {
        x1: pad.l, y1: gy, x2: pad.l + pw, y2: gy,
        stroke: "#93a3b8", "stroke-width": 1.2, "stroke-dasharray": "5 4"
      }));
      var gt = svgEl("text", { x: pad.l + 6, y: gy - 6, "text-anchor": "start", "font-size": narrow ? 9 : 10, fill: "#93a3b8" });
      gt.textContent = "목표 " + shortMoney(goalMonthly) + "/월";
      svg.appendChild(gt);
    }

    // 연차 라벨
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
    unit.textContent = "년차";
    svg.appendChild(unit);

    box.appendChild(svg);
  }

  /* ---------- 4. 저장 / 초기화 ---------- */
  var FIELDS = [
    "targetMan", "yieldNum", "startMan", "monthlyMan", "simYieldNum", "growthRate", "yearsNum"
  ];

  function saveState() {
    try {
      var data = {};
      FIELDS.forEach(function (id) {
        var el = $(id);
        if (el) data[id] = el.value;
      });
      data.taxMode = readTaxMode();
      data.drip = $("dripOff") && $("dripOff").checked ? "off" : "on";
      localStorage.setItem(STORE_KEY, JSON.stringify(data));
      flashSaved();
    } catch (e) {
      /* 저장할 수 없는 브라우저(시크릿 모드 등)는 조용히 넘어갑니다. */
    }
  }

  var savedTimer = null;
  function flashSaved() {
    var hint = $("saveHint");
    if (!hint) return;
    hint.textContent = "저장됨 ✓";
    hint.classList.add("is-saved");
    if (savedTimer) clearTimeout(savedTimer);
    savedTimer = setTimeout(function () {
      hint.textContent = "이 브라우저에 자동 저장됩니다";
      hint.classList.remove("is-saved");
    }, 1600);
  }

  function loadState() {
    var raw = null;
    try {
      raw = localStorage.getItem(STORE_KEY);
    } catch (e) {
      raw = null;
    }
    if (!raw) return;
    var data;
    try {
      data = JSON.parse(raw);
    } catch (e) {
      return;
    }
    if (!data || typeof data !== "object") return;

    FIELDS.forEach(function (id) {
      var el = $(id);
      if (el && data[id] != null) el.value = data[id];
    });
    if (data.taxMode === "gross" && $("taxGross")) $("taxGross").checked = true;
    if (data.taxMode === "net" && $("taxNet")) $("taxNet").checked = true;
    if (data.drip === "off" && $("dripOff")) $("dripOff").checked = true;

    // range ↔ number 동기화
    syncPairs();
  }

  function syncPairs() {
    var pairs = [
      ["yieldRange", "yieldNum"],
      ["simYieldRange", "simYieldNum"],
      ["growthRange", "growthRate"],
      ["yearsRange", "yearsNum"]
    ];
    pairs.forEach(function (p) {
      var r = $(p[0]), n = $(p[1]);
      if (r && n) r.value = n.value;
    });
  }

  function update() {
    saveState();
    var reverse = calcReverse();
    calcSim(reverse);
    if (evReady) fireCalc(state.preset || "custom");
  }

  /* ---------- GA4 이벤트 (계산 실행 → 결과 확인) ---------- */
  var evReady = false, evTimer = null, evLast = 0;
  function fireCalc(name) {
    /* 타이핑 중에는 한 번만 센다(입력 한 글자마다 이벤트가 쌓이지 않도록). */
    var now = Date.now();
    if (now - evLast > 1200) {
      evLast = now;
      try {
        document.dispatchEvent(new CustomEvent("bc:calc", {
          detail: { tool: "cashflow", calculator: name || "goal", action: "submit" }
        }));
      } catch (e) { /* 구형 브라우저 */ }
    }
    if (evTimer) clearTimeout(evTimer);
    evTimer = setTimeout(function () {
      try {
        document.dispatchEvent(new CustomEvent("bc:calc", {
          detail: { tool: "cashflow", calculator: name || "goal", action: "result" }
        }));
      } catch (e) { /* 구형 브라우저 */ }
    }, 1800);
  }

  /** 직접 값을 바꾸면 프리셋 표시를 해제합니다. */
  function markManual() {
    if (state.preset) setPresetNote(null);
  }

  function bindPair(rangeId, numId) {
    var r = $(rangeId), n = $(numId);
    if (!r || !n) return;
    r.addEventListener("input", function () {
      n.value = r.value;
      markManual();
      update();
    });
    n.addEventListener("input", function () {
      if (n.value !== "" && isFinite(parseFloat(n.value))) r.value = n.value;
      markManual();
      update();
    });
  }

  /* ---------- 5. 초기화 ---------- */
  function init() {
    var defaults = {
      targetMan: "500", yieldNum: "4", startMan: "5000",
      monthlyMan: "200", simYieldNum: "4", growthRate: "5", yearsNum: "10"
    };

    loadState();

    bindPair("yieldRange", "yieldNum");
    bindPair("simYieldRange", "simYieldNum");
    bindPair("growthRange", "growthRate");
    bindPair("yearsRange", "yearsNum");

    ["targetMan", "startMan", "monthlyMan"].forEach(function (id) {
      var el = $(id);
      if (el) el.addEventListener("input", function () { markManual(); update(); });
    });

    ["taxNet", "taxGross", "dripOn", "dripOff"].forEach(function (id) {
      var el = $(id);
      if (el) el.addEventListener("change", function () { markManual(); update(); });
    });

    var presetBar = document.querySelectorAll("[data-preset]");
    for (var pi = 0; pi < presetBar.length; pi++) {
      presetBar[pi].addEventListener("click", function (e) {
        var name = (e.currentTarget || e.target).getAttribute("data-preset");
        if (name && PRESETS[name]) applyPreset(name);
      });
    }

    var preset = $("presetBtn");
    if (preset) {
      preset.addEventListener("click", function () {
        for (var id in defaults) {
          if (Object.prototype.hasOwnProperty.call(defaults, id) && $(id)) $(id).value = defaults[id];
        }
        if ($("taxNet")) $("taxNet").checked = true;
        if ($("dripOn")) $("dripOn").checked = true;
        syncPairs();
        update();
      });
    }

    var reset = $("cfReset");
    if (reset) {
      reset.addEventListener("click", function () {
        try {
          localStorage.removeItem(STORE_KEY);
        } catch (e) { /* noop */ }
        for (var id in defaults) {
          if (Object.prototype.hasOwnProperty.call(defaults, id) && $(id)) $(id).value = defaults[id];
        }
        if ($("taxNet")) $("taxNet").checked = true;
        if ($("dripOn")) $("dripOn").checked = true;
        syncPairs();
        update();
      });
    }

    // URL 시나리오(?preset=...)가 있으면 저장값 위에 적용, 없으면 저장값 그대로
    var presetApplied = applyQuery();

    // 첫 계산 (저장값이 있으면 그것으로, 없으면 기본값으로)
    if (!presetApplied) update();

    // 차트 반응형: 크기가 바뀌면 다시 그립니다.
    var resizeTimer = null;
    window.addEventListener("resize", function () {
      if (resizeTimer) clearTimeout(resizeTimer);
      resizeTimer = setTimeout(function () {
        if (state.chartRows) drawChart(state.chartRows, state.chartGoal);
      }, 160);
    });

    /* 첫 렌더는 '도구 열기'로만 보고, 이후 입력부터 계산 실행으로 센다. */
    evReady = true;
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
