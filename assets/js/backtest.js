/* ==========================================================================
   backtest.js — 전략 백테스팅 시뮬레이터 (strategies.html)
   · 데이터: assets/data/btc-history.json
     (Bitstamp BTC/USD 일봉 → 주봉 종가, ECB USD/KRW, tools/build-btc-history.py 로 생성)
   · 모든 계산은 브라우저에서만 수행합니다. 서버로 아무것도 보내지 않습니다.
   ========================================================================== */
(function () {
  "use strict";

  var DATA_URL = "assets/data/btc-history.json";
  var STORE = "btc.bt.settings.v1";

  var COLORS = {
    bench: "#93a3b8",
    saylor: "#f7931a",
    cowen: "#22c55e",
    planb: "#a78bfa",
    brandt: "#ef4444",
    hayes: "#38bdf8",
    custom: "#ec4899"
  };

  /* ---------------------------------------------------------------- 데이터 */
  var WEEKS = [];      // [{w,c,a,d,m50,m200,l,x}]
  var META = null;
  var WEEK_DATES = []; // ISO 문자열 배열 (이진 탐색용)

  /* ---------------------------------------------------------------- 상태 */
  var state = {
    preset: "cycle2020",
    start: "",
    end: "",
    currency: "krw",
    scale: "linear",
    initial: 10000000,
    monthly: 500000,
    custom: { name: "내 전략", include: true, buyMode: "dd", buyVal: 30, sellMode: "trail", sellVal: 20 },
    visible: {}
  };
  var money = { krw: { initial: 10000000, monthly: 500000 }, usd: { initial: 10000, monthly: 500 } };

  var els = {};
  var results = [];
  var viewStart = null;
  var viewEnd = null;

  /* ---------------------------------------------------------------- 전략 정의
     각 전략은 월 1회(그 달 첫 주 종가) 판단합니다.
     step(s) 의 s: {btc, cash, p, wk, prev, monthAmt, invested, buy(), sellFrac(), sellAmount(), total()} */
  var STRATS = [
    {
      id: "bench",
      name: "단순 적립·보유",
      tag: "벤치마크",
      rule: "매월 받은 돈 전액을 그 자리에서 매수하고 팔지 않습니다.",
      step: function (s) { s.buy(s.cash); }
    },
    {
      id: "saylor",
      name: "세일러형 적립",
      tag: "무매도 축적",
      rule: "평시엔 월 적립액의 70%만 매수해 현금을 쌓고, 전고점 대비 -30%에서 150%, -50%에서 200%로 적립을 늘립니다. 매도는 하지 않습니다.",
      step: function (s) {
        var mult = s.wk.d <= -50 ? 2 : (s.wk.d <= -30 ? 1.5 : 0.7);
        s.buy(s.monthAmt * mult);
      }
    },
    {
      id: "cowen",
      name: "코웬형 밴드 매매",
      tag: "200주선·낙폭",
      rule: "200주선 이하 또는 전고점 대비 -50% 이하에서 현금 전액 매수, 200주선 2.5배 이상에서 매월 보유의 30%씩 익절합니다.",
      step: function (s) {
        var m = s.wk.m200;
        var mult = m ? s.wk.c / m : null;
        if ((m && s.wk.c <= m) || s.wk.d <= -50) s.buy(s.cash);
        else if (mult !== null && mult >= 2.5) s.sellFrac(0.3);
      }
    },
    {
      id: "planb",
      name: "플랜B형 바닥·상단",
      tag: "200주선·반감기",
      rule: "200주선 이하에서 현금 전액 매수, 반감기 1년 뒤부터 200주선 2.2배 이상에서 매월 보유의 25%씩 익절합니다.",
      step: function (s) {
        var m = s.wk.m200;
        var mult = m ? s.wk.c / m : null;
        if (m && s.wk.c <= m) { s.buy(s.cash); return; }
        if (mult !== null && mult >= 2.2 && weeksSinceHalving(s.wk.w) >= 52) s.sellFrac(0.25);
      }
    },
    {
      id: "brandt",
      name: "브란트형 추세·손절",
      tag: "50주선 돌파",
      rule: "50주선을 위로 돌파하면 현금의 60%로 진입하고, 보유 중 최고가에서 -20% 내려오면 전량 매도한 뒤 다음 돌파를 기다립니다.",
      step: function (s) {
        if (s.btc > 0) {
          if (s.wk.c > s.peak) s.peak = s.wk.c;
          if (s.wk.c <= s.peak * 0.8) { s.sellFrac(1); s.peak = 0; }
          return;
        }
        if (crossedAbove50(s.prevWi, s.wi)) {
          s.buy(s.cash * 0.6);
          s.peak = s.wk.c;
        }
      }
    },
    {
      id: "hayes",
      name: "헤이즈·팔형 모멘텀",
      tag: "사이클 모멘텀",
      rule: "50주선 위에서는 현금 전액 매수, 50주선 아래로 내려가면 평가금액의 30%만 남기고 현금 70%로 방어합니다.",
      step: function (s) {
        var m = s.wk.m50;
        if (!m) return;
        if (s.wk.c > m) { s.buy(s.cash); return; }
        var equity = s.btc * s.p;
        var target = (equity + s.cash) * 0.3;
        if (equity > target) s.sellAmount(equity - target);
      }
    },
    {
      id: "custom",
      name: "내 전략",
      tag: "직접 설정",
      rule: "",
      step: function (s) {
        var c = s.cfg;
        var m = s.wk.m200;
        var buyOk = false;
        if (c.buyMode === "always") buyOk = true;
        else if (c.buyMode === "dd") buyOk = s.wk.d <= -c.buyVal;
        else if (c.buyMode === "ma") buyOk = !!(m && s.wk.c <= m * c.buyVal);
        if (buyOk) s.buy(s.cash);

        if (c.sellMode === "none" || s.btc <= 0) return;
        if (c.sellMode === "trail") {
          if (s.wk.c > s.peak) s.peak = s.wk.c;
          if (s.wk.c <= s.peak * (1 - c.sellVal / 100)) { s.sellFrac(1); s.peak = 0; }
        } else if (c.sellMode === "target") {
          var inv = s.invested;
          var ret = inv > 0 ? (s.total() / inv - 1) * 100 : 0;
          if (ret >= c.sellVal) s.sellFrac(0.2);
        } else if (c.sellMode === "ma") {
          if (m && s.wk.c / m >= c.sellVal) s.sellFrac(0.25);
        }
      }
    }
  ];

  /* ---------------------------------------------------------------- 도우미 */
  function $(id) { return document.getElementById(id); }
  function pad2(n) { return String(n).padStart ? String(n).padStart(2, "0") : (n < 10 ? "0" + n : String(n)); }
  function clamp(v, a, b) { return v < a ? a : (v > b ? b : v); }
  function isNum(v) { return typeof v === "number" && isFinite(v); }

  function fmtInt(v) {
    if (!isNum(v)) return "—";
    return Math.round(v).toLocaleString("ko-KR");
  }
  function fmtMoney(v, currency) {
    if (!isNum(v)) return "—";
    if (currency === "usd") {
      return "$" + Math.round(v).toLocaleString("en-US");
    }
    return fmtKrwShort(v);
  }
  function fmtMoneyFull(v, currency) {
    if (!isNum(v)) return "—";
    if (currency === "usd") return "$" + Math.round(v).toLocaleString("en-US");
    return "₩" + Math.round(v).toLocaleString("ko-KR");
  }
  function fmtKrwShort(v) {
    var abs = Math.abs(v);
    if (abs >= 100000000) {
      var eok = Math.floor(abs / 100000000);
      var man = Math.round((abs % 100000000) / 10000);
      return (v < 0 ? "-" : "") + "₩" + eok.toLocaleString("ko-KR") + "억" + (man ? " " + man.toLocaleString("ko-KR") + "만" : "");
    }
    var m = Math.round(abs / 10000);
    return (v < 0 ? "-" : "") + "₩" + m.toLocaleString("ko-KR") + "만";
  }
  function fmtPct(v, digits) {
    if (!isNum(v)) return "—";
    var d = digits === undefined ? 1 : digits;
    return (v > 0 ? "+" : "") + v.toFixed(d) + "%";
  }
  function priceOf(wk, currency) {
    if (!wk) return null;
    return currency === "krw" ? wk.c * (wk.x || 0) : wk.c;
  }

  /* 직전 판단 주 이후 지금까지 50주선을 위로 돌파한 주가 있었는지(주봉 기준) */
  function crossedAbove50(fromWi, toWi) {
    if (toWi === null || toWi === undefined || toWi < 1) return false;
    var start = (fromWi === null || fromWi === undefined) ? toWi : fromWi + 1;
    if (start < 1) start = 1;
    for (var j = start; j <= toWi; j++) {
      var a = WEEKS[j - 1], b = WEEKS[j];
      if (a.m50 && b.m50 && a.c <= a.m50 && b.c > b.m50) return true;
    }
    return false;
  }
  function weeksSinceHalving(dateStr) {
    if (!META || !META.halvings) return 999;
    var t = Date.parse(dateStr + "T00:00:00Z");
    var best = -1;
    META.halvings.forEach(function (h) {
      var ht = Date.parse(h + "T00:00:00Z");
      if (ht <= t) best = Math.max(best, ht);
    });
    if (best < 0) return 999;
    return Math.floor((t - best) / (7 * 86400000));
  }
  function firstWeekIndexOnOrAfter(dateStr) {
    var lo = 0, hi = WEEK_DATES.length - 1, ans = -1;
    while (lo <= hi) {
      var mid = (lo + hi) >> 1;
      if (WEEK_DATES[mid] >= dateStr) { ans = mid; hi = mid - 1; }
      else lo = mid + 1;
    }
    return ans;
  }
  function lastWeekIndexOnOrBefore(dateStr) {
    var lo = 0, hi = WEEK_DATES.length - 1, ans = -1;
    while (lo <= hi) {
      var mid = (lo + hi) >> 1;
      if (WEEK_DATES[mid] <= dateStr) { ans = mid; lo = mid + 1; }
      else hi = mid - 1;
    }
    return ans;
  }
  function ymOf(dateStr) { return dateStr.slice(0, 7); }
  function addMonths(ym, n) {
    var y = parseInt(ym.slice(0, 4), 10);
    var m = parseInt(ym.slice(5, 7), 10) - 1 + n;
    y += Math.floor(m / 12);
    m = ((m % 12) + 12) % 12;
    return y + "-" + pad2(m + 1);
  }
  function monthsBetween(a, b) {
    var out = [];
    var cur = a;
    var guard = 0;
    while (cur <= b && guard++ < 600) { out.push(cur); cur = addMonths(cur, 1); }
    return out;
  }
  function fmtYm(ym, withMonth) {
    if (!ym) return "—";
    var y = ym.slice(0, 4), m = ym.slice(5, 7);
    return withMonth === false ? y + "년" : y + "." + m;
  }

  /* ---------------------------------------------------------------- 설정 저장 */
  function saveSettings() {
    try {
      localStorage.setItem(STORE, JSON.stringify({
        preset: state.preset, start: state.start, end: state.end,
        currency: state.currency, scale: state.scale, money: money, custom: state.custom, visible: state.visible
      }));
    } catch (e) { /* 저장 불가 시 무시 */ }
  }
  function loadSettings() {
    try {
      var raw = localStorage.getItem(STORE);
      if (!raw) return;
      var o = JSON.parse(raw);
      if (!o || typeof o !== "object") return;
      if (o.money && o.money.krw && o.money.usd) money = o.money;
      if (o.currency === "usd" || o.currency === "krw") state.currency = o.currency;
      if (o.scale === "log" || o.scale === "linear") state.scale = o.scale;
      if (typeof o.preset === "string") state.preset = o.preset;
      if (typeof o.start === "string") state.start = o.start;
      if (typeof o.end === "string") state.end = o.end;
      if (o.custom && typeof o.custom === "object") {
        ["name", "include", "buyMode", "buyVal", "sellMode", "sellVal"].forEach(function (k) {
          if (o.custom[k] !== undefined) state.custom[k] = o.custom[k];
        });
      }
      if (o.visible && typeof o.visible === "object") state.visible = o.visible;
    } catch (e) { /* 무시 */ }
  }

  /* ---------------------------------------------------------------- 기간 */
  function dataRange() {
    return { first: ymOf(WEEKS[0].w), last: ymOf(WEEKS[WEEKS.length - 1].w) };
  }
  function resolveRange() {
    var r = dataRange();
    var end = r.last;
    var start;
    switch (state.preset) {
      case "y1": start = addMonths(end, -11); break;
      case "bear2022": start = "2022-11"; break;
      case "cycle2020": start = "2020-05"; break;
      case "peak2017": start = "2017-12"; break;
      case "custom": start = state.start || r.first; end = state.end || r.last; break;
      default: start = r.first;
    }
    if (start < r.first) start = r.first;
    if (end > r.last) end = r.last;
    if (start > end) start = end;
    return { start: start, end: end };
  }

  /* ---------------------------------------------------------------- 시뮬레이션 */
  function makeSim(cfg) {
    var s = {
      btc: 0, cash: 0, invested: 0, units: 0, nav: 1, peakNav: 0, mdd: 0,
      peak: 0, buys: 0, sells: 0, p: 0, wk: null, prev: null, monthAmt: 0, cfg: cfg
    };
    s.total = function () { return s.btc * s.p + s.cash; };
    s.buy = function (amount) {
      if (!(amount > 0) || !(s.p > 0)) return;
      var a = Math.min(amount, s.cash);
      if (a <= 1e-9) return;
      s.btc += a / s.p;
      s.cash -= a;
      s.buys++;
    };
    s.sellFrac = function (f) {
      if (!(s.btc > 0) || !(f > 0) || !(s.p > 0)) return;
      var q = s.btc * Math.min(1, f);
      if (q <= 0) return;
      s.btc -= q;
      s.cash += q * s.p;
      s.sells++;
    };
    s.sellAmount = function (amt) {
      if (!(amt > 0) || !(s.p > 0) || !(s.btc > 0)) return;
      var q = Math.min(s.btc, amt / s.p);
      if (q <= 0) return;
      s.btc -= q;
      s.cash += q * s.p;
      s.sells++;
    };
    return s;
  }

  function runStrategy(strat, ctx) {
    var cfg = strat.id === "custom" ? state.custom : null;
    var s = makeSim(cfg);
    var points = [];
    var prevTicked = null;
    var prevWi = null;

    function tick(wi, contrib, trade) {
      var wk = WEEKS[wi];
      s.wk = wk;
      s.wi = wi;
      s.prevWi = prevWi;
      s.prev = prevTicked;
      s.p = priceOf(wk, state.currency);

      if (contrib > 0) {
        if (s.units <= 0) {
          s.units = contrib;
          s.nav = 1;
          s.peakNav = 1;
        } else {
          var navBefore = s.total() / s.units;
          if (navBefore > 0) s.units += contrib / navBefore;
        }
        s.cash += contrib;
        s.invested += contrib;
      }

      if (trade !== false) strat.step(s);

      var v = s.total();
      var nav = s.units > 0 ? v / s.units : 1;
      if (nav > s.peakNav) s.peakNav = nav;
      var dd = s.peakNav > 0 ? (nav / s.peakNav - 1) * 100 : 0;
      if (dd < s.mdd) s.mdd = dd;
      points.push({ d: wk.w, ret: s.invested > 0 ? (v / s.invested - 1) * 100 : 0, v: v });
      prevTicked = wk;
      prevWi = wi;
    }

    ctx.months.forEach(function (ym, k) {
      var wi = ctx.monthWeekIdx[k];
      if (wi === null || wi === undefined) return;
      s.monthAmt = (k === 0 && ctx.initial > 0) ? ctx.initial : ctx.monthly;
      tick(wi, k === 0 ? (ctx.initial > 0 ? ctx.initial : ctx.monthly) : ctx.monthly, true);
    });

    /* 마지막 주(오늘) 평가 — 매매 없이 가치만 기록 */
    if (ctx.finalIdx >= 0 && ctx.finalIdx > ctx.lastMonthIdx) {
      tick(ctx.finalIdx, 0, false);
    }

    var finalV = s.btc * s.p + s.cash;
    var years = (Date.parse(WEEKS[ctx.finalIdx].w) - Date.parse(WEEKS[ctx.firstIdx].w)) / (365.25 * 86400000);
    var ret = s.invested > 0 ? finalV / s.invested - 1 : 0;
    var cagr = (years > 0.08 && s.invested > 0 && finalV > 0) ? Math.pow(finalV / s.invested, 1 / years) - 1 : null;

    return {
      id: strat.id,
      name: strat.id === "custom" ? (state.custom.name || "내 전략") : strat.name,
      tag: strat.tag,
      rule: strat.id === "custom" ? customRuleText() : strat.rule,
      color: COLORS[strat.id] || "#93a3b8",
      points: points,
      invested: s.invested,
      finalValue: finalV,
      profit: finalV - s.invested,
      ret: ret * 100,
      cagr: cagr === null ? null : cagr * 100,
      mdd: s.mdd,
      cash: s.cash,
      cashWeight: finalV > 0 ? (s.cash / finalV) * 100 : 0,
      btc: s.btc,
      buys: s.buys,
      sells: s.sells,
      months: ctx.months.length,
      years: years
    };
  }

  function buildContext() {
    var r = resolveRange();
    var months = monthsBetween(r.start, r.end);
    var firstIdx = firstWeekIndexOnOrAfter(months[0] + "-01");
    if (firstIdx < 0) firstIdx = WEEKS.length - 1;
    var monthWeekIdx = months.map(function (ym) {
      var i = firstWeekIndexOnOrAfter(ym + "-01");
      return i < 0 ? null : i;
    });
    var lastMonthIdx = monthWeekIdx[monthWeekIdx.length - 1];
    if (lastMonthIdx === null) lastMonthIdx = firstIdx;
    var finalIdx = WEEKS.length - 1;
    var lastDayOfEnd = endOfMonth(r.end);
    var endIdx = lastWeekIndexOnOrBefore(lastDayOfEnd);
    if (endIdx < 0) endIdx = WEEKS.length - 1;
    if (endIdx > finalIdx) endIdx = finalIdx;

    return {
      start: r.start,
      end: r.end,
      months: months,
      monthWeekIdx: monthWeekIdx,
      firstIdx: firstIdx,
      finalIdx: endIdx,
      lastMonthIdx: lastMonthIdx,
      initial: state.initial,
      monthly: state.monthly
    };
  }
  function endOfMonth(ym) {
    var y = parseInt(ym.slice(0, 4), 10);
    var m = parseInt(ym.slice(5, 7), 10);
    var d = new Date(Date.UTC(y, m, 0));
    return d.toISOString().slice(0, 10);
  }

  function customRuleText() {
    var c = state.custom;
    var buy;
    if (c.buyMode === "always") buy = "매월 전액 매수";
    else if (c.buyMode === "dd") buy = "전고점 대비 -" + c.buyVal + "% 이하 매수";
    else buy = "200주선 " + c.buyVal + "배 이하 매수";
    var sell;
    if (c.sellMode === "none") sell = "매도 없음";
    else if (c.sellMode === "target") sell = "수익 +" + c.sellVal + "%에서 20%씩 익절";
    else if (c.sellMode === "ma") sell = "200주선 " + c.sellVal + "배 이상 25%씩 익절";
    else sell = "보유 최고가 -" + c.sellVal + "%에서 전량 손절";
    return buy + " · " + sell;
  }

  /* ---------------------------------------------------------------- 렌더: 표 */
  function renderTable(ctx) {
    var body = els.rows;
    if (!body) return;
    body.innerHTML = "";

    var best = results.reduce(function (a, b) { return (!a || b.ret > a.ret) ? b : a; }, null);
    var cur = state.currency;

    results.forEach(function (r) {
      var tr = document.createElement("tr");
      if (r.id === "custom") tr.className = "bt-row-custom";
      if (best && r.id === best.id) tr.classList.add("is-best");

      var td0 = document.createElement("td");
      var nm = document.createElement("strong");
      nm.textContent = r.name;
      td0.appendChild(nm);
      if (best && r.id === best.id) {
        var b = document.createElement("span");
        b.className = "badge badge-up bt-best";
        b.textContent = "최고 수익률";
        td0.appendChild(b);
      }
      var rule = document.createElement("span");
      rule.className = "bt-rule";
      rule.textContent = r.rule;
      td0.appendChild(rule);
      tr.appendChild(td0);

      function cell(text, title, cls) {
        var td = document.createElement("td");
        td.textContent = text;
        if (title) td.title = title;
        if (cls) td.className = cls;
        return td;
      }
      tr.appendChild(cell(fmtMoney(r.invested, cur), fmtMoneyFull(r.invested, cur)));
      tr.appendChild(cell(fmtMoney(r.finalValue, cur), fmtMoneyFull(r.finalValue, cur)));
      tr.appendChild(cell(fmtMoney(r.profit, cur), fmtMoneyFull(r.profit, cur), r.profit >= 0 ? "bt-up" : "bt-down"));
      tr.appendChild(cell(fmtPct(r.ret, 1), "기간 누적 수익률", r.ret >= 0 ? "bt-up" : "bt-down"));
      tr.appendChild(cell(r.cagr === null ? "—" : fmtPct(r.cagr, 1), "연평균 복리 수익률"));
      tr.appendChild(cell(fmtPct(r.mdd, 1), "납입 시점 영향을 뺀 단위가치 기준 최대 낙폭", "bt-down"));
      tr.appendChild(cell(r.cashWeight.toFixed(0) + "%", "최종 현금 비중"));
      tr.appendChild(cell(r.buys + " / " + r.sells, "매수 횟수 / 매도 횟수"));
      body.appendChild(tr);
    });

    if (els.tableNote) {
      var first = WEEKS[ctx.firstIdx];
      var last = WEEKS[ctx.finalIdx];
      var p0 = priceOf(first, cur);
      var p1 = priceOf(last, cur);
      els.tableNote.textContent = "기간 " + fmtYm(ctx.start) + "~" + fmtYm(ctx.end) +
        " · " + ctx.months.length + "개월 · 비트코인 " + fmtMoney(p0, cur) + " → " + fmtMoney(p1, cur) +
        " · 전략 MDD는 납입 시점 영향을 뺀 단위가치 기준 최대 낙폭입니다(평가금액 낙폭과 다름). 수수료·세금은 0으로 가정했습니다.";
    }
    if (els.rangeSummary) {
      els.rangeSummary.textContent = fmtYm(ctx.start) + " ~ " + fmtYm(ctx.end) + " · " +
        ctx.months.length + "개월 · 총 투자원금 " + fmtMoneyFull(results[0] ? results[0].invested : 0, cur);
    }
  }

  /* ---------------------------------------------------------------- 렌더: 차트 */
  function svgEl(name, attrs) {
    var n = document.createElementNS("http://www.w3.org/2000/svg", name);
    if (attrs) Object.keys(attrs).forEach(function (k) { n.setAttribute(k, attrs[k]); });
    return n;
  }

  function niceMax(v) {
    if (!(v > 0)) return 1;
    var exp = Math.pow(10, Math.floor(Math.log(v) / Math.LN10));
    var f = v / exp;
    var cands = [1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10];
    for (var i = 0; i < cands.length; i++) {
      if (f <= cands[i] + 1e-9) return cands[i] * exp;
    }
    return 10 * exp;
  }

  function niceStep(v) {
    if (!(v > 0)) return 1;
    var exp = Math.pow(10, Math.floor(Math.log(v) / Math.LN10));
    var f = v / exp;
    var cands = [1, 2, 2.5, 5, 10];
    for (var i = 0; i < cands.length; i++) {
      if (f <= cands[i] + 1e-9) return cands[i] * exp;
    }
    return 10 * exp;
  }

  function renderChart() {
    var box = els.chart;
    if (!box) return;
    box.innerHTML = "";
    if (!results.length) return;

    var series = results.filter(function (r) { return state.visible[r.id] !== false && r.points.length; });
    if (!series.length) {
      var empty = document.createElement("p");
      empty.className = "bt-chart-empty";
      empty.textContent = "차트에 표시할 전략을 하나 이상 켜 주세요.";
      box.appendChild(empty);
      if (els.tip) els.tip.hidden = true;
      return;
    }

    var W = Math.max(280, Math.round(box.clientWidth || 680));
    var narrow = W < 520;
    var H = narrow ? 250 : 340;
    var pad = { l: narrow ? 40 : 54, r: narrow ? 20 : 24, t: 14, b: narrow ? 28 : 32 };
    var pw = W - pad.l - pad.r;
    var ph = H - pad.t - pad.b;

    var n = series[0].points.length;
    var lo = 0, hi = 0;
    series.forEach(function (s) {
      s.points.forEach(function (p) {
        if (p.ret < lo) lo = p.ret;
        if (p.ret > hi) hi = p.ret;
      });
    });
    if (hi < 1) hi = 1;

    var logMode = state.scale === "log";
    var tMin, tMax, ticks = [];
    if (logMode) {
      var rMin = Math.max(0.02, 1 + (lo - Math.abs(lo) * 0.06) / 100);
      var rMax = Math.max(1.02, 1 + (hi + hi * 0.06) / 100);
      tMin = Math.log(rMin) / Math.LN10;
      tMax = Math.log(rMax) / Math.LN10;
      var cands = [];
      for (var e = -2; e <= 4; e++) {
        [1, 2, 5].forEach(function (mm) { cands.push(mm * Math.pow(10, e)); });
      }
      var picked = cands.filter(function (r) { return r >= rMin * 0.999 && r <= rMax * 1.001; });
      if (picked.length > 6) picked = picked.filter(function (r) { return String(r)[0] !== "2"; });
      if (picked.length > 6) picked = picked.filter(function (r) { return String(r)[0] !== "5"; });
      picked.forEach(function (r) { ticks.push({ v: (r - 1) * 100 }); });
      if (!ticks.length) ticks = [{ v: 0 }];
    } else {
      var yMax = niceMax(hi * 1.06);
      var yMin = -niceMax(Math.abs(lo) * 1.06);
      if (yMin === 0) yMin = -1;
      var step = niceStep((yMax - yMin) / 4);
      var startTick = Math.ceil(yMin / step) * step;
      for (var tk = startTick; tk <= yMax + step * 0.001; tk += step) ticks.push({ v: tk });
      if (!ticks.length) ticks = [{ v: 0 }];
      tMin = yMin;
      tMax = yMax;
    }

    var svg = svgEl("svg", {
      viewBox: "0 0 " + W + " " + H,
      width: "100%",
      height: String(H),
      role: "img",
      "aria-label": "전략별 누적 수익률 추이 선 그래프"
    });

    function xOf(i) { return pad.l + (n === 1 ? pw / 2 : (pw * i) / (n - 1)); }
    function T(v) {
      if (!logMode) return v;
      var r = Math.max(0.01, 1 + v / 100);
      return Math.log(r) / Math.LN10;
    }
    function yOf(v) { return pad.t + ph - ((T(v) - tMin) / (tMax - tMin)) * ph; }
    function yClamp(v) { return clamp(yOf(v), pad.t, pad.t + ph); }

    /* 가로 눈금 */
    ticks.forEach(function (tk) {
      var y = yOf(tk.v);
      svg.appendChild(svgEl("line", {
        x1: pad.l, y1: y, x2: pad.l + pw, y2: y,
        stroke: Math.abs(tk.v) < 1e-6 ? "#2c3d5a" : "#1a2436", "stroke-width": 1
      }));
      var t = svgEl("text", { x: pad.l - 6, y: y + 4, "text-anchor": "end", "font-size": narrow ? 9 : 10.5 });
      t.textContent = Math.round(tk.v) + "%";
      svg.appendChild(t);
    });

    /* 세로 눈금(연도) */
    var yearsSeen = {};
    var yearStep = n > 90 ? 2 : 1;
    var lastYearLabel = null;
    for (var k = 0; k < n; k++) {
      var yv = series[0].points[k].d.slice(0, 4);
      if (yearsSeen[yv]) continue;
      yearsSeen[yv] = true;
      if (lastYearLabel !== null && (parseInt(yv, 10) - lastYearLabel) < yearStep) continue;
      lastYearLabel = parseInt(yv, 10);
      svg.appendChild(svgEl("line", {
        x1: xOf(k), y1: pad.t, x2: xOf(k), y2: pad.t + ph, stroke: "#141d2e", "stroke-width": 1
      }));
      var xt = svgEl("text", {
        x: xOf(k), y: pad.t + ph + (narrow ? 15 : 18), "text-anchor": "middle", "font-size": narrow ? 9 : 10.5
      });
      xt.textContent = yv;
      svg.appendChild(xt);
    }

    /* 선 */
    series.forEach(function (s) {
      var d = "";
      s.points.forEach(function (p, idx) {
        d += (idx === 0 ? "M" : "L") + xOf(idx).toFixed(1) + " " + yClamp(p.ret).toFixed(1) + " ";
      });
      svg.appendChild(svgEl("path", {
        d: d.trim(), fill: "none", stroke: s.color, "stroke-width": s.id === "bench" ? 2.4 : 2,
        "stroke-linejoin": "round", "stroke-linecap": "round", opacity: s.id === "bench" ? 0.85 : 1
      }));
      var lastP = s.points[n - 1];
      svg.appendChild(svgEl("circle", {
        cx: xOf(n - 1), cy: yClamp(lastP.ret), r: 3,
        fill: s.color, stroke: "#0b1220", "stroke-width": 1.5
      }));
    });

    /* 0% 기준선 강조 */
    if (T(0) > tMin && T(0) < tMax) {
      svg.appendChild(svgEl("line", {
        x1: pad.l, y1: yOf(0), x2: pad.l + pw, y2: yOf(0),
        stroke: "#38506f", "stroke-width": 1.2, "stroke-dasharray": "4 4"
      }));
    }

    /* 호버 커서 */
    var cursor = svgEl("line", {
      x1: 0, y1: pad.t, x2: 0, y2: pad.t + ph, stroke: "#7d8ea3", "stroke-width": 1, opacity: 0
    });
    svg.appendChild(cursor);

    var overlay = svgEl("rect", {
      x: pad.l, y: pad.t, width: Math.max(1, pw), height: Math.max(1, ph),
      fill: "transparent", style: "cursor:crosshair"
    });
    svg.appendChild(overlay);

    box.appendChild(svg);

    var tip = els.tip;
    function hideTip() { if (tip) tip.hidden = true; cursor.setAttribute("opacity", "0"); }

    function showAt(clientX) {
      if (!tip) return;
      var rect = svg.getBoundingClientRect();
      var scale = rect.width / W;
      var xIn = (clientX - rect.left) / scale;
      var idx = n === 1 ? 0 : Math.round(((xIn - pad.l) / pw) * (n - 1));
      idx = clamp(idx, 0, n - 1);
      var cx = xOf(idx);
      cursor.setAttribute("x1", cx);
      cursor.setAttribute("x2", cx);
      cursor.setAttribute("opacity", "1");

      var rows = series.map(function (s) {
        return { name: s.name, color: s.color, ret: s.points[idx] ? s.points[idx].ret : null, v: s.points[idx] ? s.points[idx].v : null };
      }).sort(function (a, b) { return (b.ret || 0) - (a.ret || 0); });

      var date = series[0].points[idx] ? series[0].points[idx].d : "";
      var html = "<strong>" + date.replace(/-/g, ".") + "</strong>";
      rows.forEach(function (r) {
        html += '<span class="bt-tip-row"><i style="background:' + r.color + '"></i>' +
          '<em>' + r.name + "</em><b>" + fmtPct(r.ret, 1) + "</b></span>";
      });
      tip.innerHTML = html;
      tip.hidden = false;

      var wrapRect = els.chartWrap.getBoundingClientRect();
      var px = rect.left - wrapRect.left + cx * scale;
      var tw = tip.offsetWidth;
      var left = px + 14;
      if (left + tw > wrapRect.width - 4) left = px - tw - 14;
      tip.style.left = Math.max(4, left) + "px";
      tip.style.top = Math.max(4, rect.top - wrapRect.top + 8) + "px";
    }

    overlay.addEventListener("pointermove", function (e) { showAt(e.clientX); });
    overlay.addEventListener("pointerdown", function (e) { showAt(e.clientX); });
    overlay.addEventListener("pointerleave", hideTip);
    if (tip) tip.hidden = true;
  }

  /* ---------------------------------------------------------------- 렌더: 범례 */
  function renderLegend() {
    var box = els.legend;
    if (!box) return;
    box.innerHTML = "";
    results.forEach(function (r) {
      var lb = document.createElement("label");
      lb.className = "bt-lg";
      var cb = document.createElement("input");
      cb.type = "checkbox";
      cb.checked = state.visible[r.id] !== false;
      cb.setAttribute("aria-label", r.name + " 차트에 표시");
      cb.addEventListener("change", function () {
        state.visible[r.id] = cb.checked;
        saveSettings();
        renderChart();
      });
      var i = document.createElement("i");
      i.style.background = r.color;
      var sp = document.createElement("span");
      sp.textContent = r.name;
      lb.appendChild(cb);
      lb.appendChild(i);
      lb.appendChild(sp);
      box.appendChild(lb);
    });
  }

  function renderKpis() {
    var box = els.kpis;
    if (!box || !WEEKS.length) return;
    box.innerHTML = "";
    var w = WEEKS[WEEKS.length - 1];
    var cur = state.currency;
    var price = priceOf(w, cur);
    var maPrice = w.m200 ? (cur === "krw" ? w.m200 * w.x : w.m200) : null;
    var items = [
      { k: "기준일 종가", v: fmtMoneyFull(price, cur) },
      { k: "전고점 대비", v: fmtPct(w.d, 1), cls: w.d < 0 ? "bt-down" : "bt-up" },
      { k: "200주선", v: maPrice ? fmtMoneyFull(maPrice, cur) : "—" },
      { k: "200주선 배수", v: w.m200 ? (w.c / w.m200).toFixed(2) + "배" : "—" },
      { k: "사이클 저점 대비", v: w.l ? (w.c / w.l).toFixed(2) + "배" : "—" }
    ];
    items.forEach(function (it) {
      var d = document.createElement("div");
      d.className = "bt-kpi";
      var k = document.createElement("span");
      k.className = "k";
      k.textContent = it.k;
      var v = document.createElement("span");
      v.className = "v" + (it.cls ? " " + it.cls : "");
      v.textContent = it.v;
      d.appendChild(k);
      d.appendChild(v);
      box.appendChild(d);
    });
    var note = document.createElement("p");
    note.className = "bt-kpi-note";
    note.textContent = WEEKS[WEEKS.length - 1].w.replace(/-/g, ".") + " 주봉 종가 기준 · 전고점은 이 기간의 최고 주봉 종가, 사이클 저점은 전고점 이후 최저 주봉 종가";
    box.appendChild(note);
  }

  /* ---------------------------------------------------------------- 전체 렌더 */
  function renderAll() {
    if (!WEEKS.length) return;
    var ctx = buildContext();
    viewStart = ctx.start;
    viewEnd = ctx.end;

    var list = STRATS.filter(function (s) { return s.id !== "custom" || state.custom.include; });
    results = list.map(function (s) { return runStrategy(s, ctx); });

    renderLegend();
    renderChart();
    renderTable(ctx);
    renderKpis();

    if (els.status) {
      els.status.textContent = "실데이터 " + META.firstDate.slice(0, 4) + "~" + META.lastDate.replace(/-/g, ".") + " · " + META.rows + "주";
    }
    if (els.lastDate) els.lastDate.textContent = META.lastDate.replace(/-/g, ".");
    if (els.lastDate2) els.lastDate2.textContent = META.lastDate.replace(/-/g, ".");
  }

  /* ---------------------------------------------------------------- 컨트롤 동기화 */
  function syncControls() {
    if (els.preset) els.preset.value = state.preset;
    if (els.rangeFields) els.rangeFields.hidden = state.preset !== "custom";
    if (els.start && state.start) els.start.value = state.start;
    if (els.end && state.end) els.end.value = state.end;

    Array.prototype.forEach.call(document.querySelectorAll('input[name="btCur"]'), function (r) {
      r.checked = r.value === state.currency;
    });
    Array.prototype.forEach.call(document.querySelectorAll('input[name="btScale"]'), function (r) {
      r.checked = r.value === state.scale;
    });
    if (els.initial) els.initial.value = fmtInt(state.initial);
    if (els.monthly) els.monthly.value = fmtInt(state.monthly);

    if (els.customInclude) els.customInclude.checked = !!state.custom.include;
    if (els.customName) els.customName.textContent = state.custom.name || "내 전략";
    if (els.buyMode) els.buyMode.value = state.custom.buyMode;
    if (els.sellMode) els.sellMode.value = state.custom.sellMode;
    syncValControls();
  }

  function syncValControls() {
    var c = state.custom;
    var buyCfg = valConfig("buy", c.buyMode);
    var sellCfg = valConfig("sell", c.sellMode);
    if (els.buyValField) els.buyValField.hidden = c.buyMode === "always";
    if (els.sellValField) els.sellValField.hidden = c.sellMode === "none";

    if (els.buyVal && buyCfg) els.buyVal.value = c.buyVal;
    if (els.buyRange && buyCfg) {
      els.buyRange.min = buyCfg.min; els.buyRange.max = buyCfg.max; els.buyRange.step = buyCfg.step;
      els.buyRange.value = clamp(c.buyVal, buyCfg.min, buyCfg.max);
    }
    if (els.sellVal && sellCfg) els.sellVal.value = c.sellVal;
    if (els.sellRange && sellCfg) {
      els.sellRange.min = sellCfg.min; els.sellRange.max = sellCfg.max; els.sellRange.step = sellCfg.step;
      els.sellRange.value = clamp(c.sellVal, sellCfg.min, sellCfg.max);
    }
    if (els.buyHelp) els.buyHelp.textContent = buyHelpText();
    if (els.sellHelp) els.sellHelp.textContent = sellHelpText();
  }

  function valConfig(kind, mode) {
    if (kind === "buy") {
      if (mode === "dd") return { min: 5, max: 90, step: 5 };
      if (mode === "ma") return { min: 0.5, max: 3, step: 0.1 };
      return null;
    }
    if (mode === "target") return { min: 10, max: 900, step: 10 };
    if (mode === "ma") return { min: 1, max: 5, step: 0.1 };
    if (mode === "trail") return { min: 5, max: 90, step: 5 };
    return null;
  }
  function buyHelpText() {
    var c = state.custom;
    if (c.buyMode === "always") return "받은 돈을 매월 그대로 매수합니다.";
    if (c.buyMode === "dd") return "전고점 대비 -" + c.buyVal + "% 이하일 때만 현금 전액을 매수합니다.";
    return "200주선의 " + c.buyVal + "배 이하일 때만 현금 전액을 매수합니다.";
  }
  function sellHelpText() {
    var c = state.custom;
    if (c.sellMode === "none") return "한 번 산 뒤 팔지 않고 보유합니다.";
    if (c.sellMode === "target") return "누적 수익률이 +" + c.sellVal + "%를 넘으면 매월 보유의 20%씩 익절합니다.";
    if (c.sellMode === "ma") return "200주선의 " + c.sellVal + "배 이상이면 매월 보유의 25%씩 익절합니다.";
    return "보유 중 최고가에서 -" + c.sellVal + "% 내려오면 전량 매도하고, 매수 조건이 다시 맞을 때 재진입합니다.";
  }

  /* ---------------------------------------------------------------- 이벤트 */
  function bind() {
    var moneyTimer = null;
    if (els.preset) {
      els.preset.addEventListener("change", function () {
        state.preset = els.preset.value;
        if (state.preset === "custom") {
          var r = dataRange();
          if (!state.start) state.start = r.first;
          if (!state.end) state.end = r.last;
        }
        syncControls();
        saveSettings();
        renderAll();
      });
    }
    if (els.start) {
      els.start.addEventListener("change", function () {
        state.start = els.start.value || state.start;
        renderAll(); saveSettings();
      });
    }
    if (els.end) {
      els.end.addEventListener("change", function () {
        state.end = els.end.value || state.end;
        renderAll(); saveSettings();
      });
    }

    Array.prototype.forEach.call(document.querySelectorAll('input[name="btCur"]'), function (r) {
      r.addEventListener("change", function () {
        if (!r.checked) return;
        money[state.currency] = { initial: state.initial, monthly: state.monthly };
        state.currency = r.value;
        state.initial = money[r.value].initial;
        state.monthly = money[r.value].monthly;
        syncControls();
        saveSettings();
        renderAll();
      });
    });

    Array.prototype.forEach.call(document.querySelectorAll('input[name="btScale"]'), function (r) {
      r.addEventListener("change", function () {
        if (!r.checked) return;
        state.scale = r.value === "log" ? "log" : "linear";
        saveSettings();
        renderChart();
      });
    });

    [["initial", els.initial], ["monthly", els.monthly]].forEach(function (pair) {
      var key = pair[0], input = pair[1];
      if (!input) return;
      input.addEventListener("input", function () {
        var v = parseInt(String(input.value).replace(/[^\d]/g, ""), 10);
        state[key] = isNaN(v) ? 0 : v;
        clearTimeout(moneyTimer);
        moneyTimer = setTimeout(function () { if (WEEKS.length) renderAll(); }, 350);
      });
      input.addEventListener("blur", function () {
        input.value = fmtInt(state[key]);
        money[state.currency][key] = state[key];
        saveSettings();
        renderAll();
      });
    });

    if (els.customInclude) {
      els.customInclude.addEventListener("change", function () {
        state.custom.include = els.customInclude.checked;
        saveSettings();
        renderAll();
      });
    }
    if (els.buyMode) {
      els.buyMode.addEventListener("change", function () {
        state.custom.buyMode = els.buyMode.value;
        var cfg = valConfig("buy", state.custom.buyMode);
        if (cfg) {
          if (state.custom.buyMode === "ma" && state.custom.buyVal > 3) state.custom.buyVal = 1;
          if (state.custom.buyMode === "dd" && state.custom.buyVal < 5) state.custom.buyVal = 30;
        }
        syncValControls();
        saveSettings();
        renderAll();
      });
    }
    if (els.sellMode) {
      els.sellMode.addEventListener("change", function () {
        state.custom.sellMode = els.sellMode.value;
        if (state.custom.sellMode === "target" && state.custom.sellVal < 10) state.custom.sellVal = 100;
        if (state.custom.sellMode === "ma" && (state.custom.sellVal < 1 || state.custom.sellVal > 5)) state.custom.sellVal = 2.5;
        if (state.custom.sellMode === "trail" && state.custom.sellVal > 90) state.custom.sellVal = 20;
        syncValControls();
        saveSettings();
        renderAll();
      });
    }

    [["buy", els.buyVal, els.buyRange], ["sell", els.sellVal, els.sellRange]].forEach(function (t) {
      var kind = t[0], num = t[1], rng = t[2];
      function apply(v) {
        var cfg = valConfig(kind, kind === "buy" ? state.custom.buyMode : state.custom.sellMode);
        if (!cfg) return;
        var parsed = parseFloat(v);
        if (isNaN(parsed)) return;
        parsed = clamp(parsed, cfg.min, cfg.max);
        parsed = Math.round(parsed / cfg.step) * cfg.step;
        parsed = Math.round(parsed * 100) / 100;
        if (kind === "buy") state.custom.buyVal = parsed; else state.custom.sellVal = parsed;
        if (num) num.value = parsed;
        if (rng) rng.value = parsed;
        if (els.buyHelp) els.buyHelp.textContent = buyHelpText();
        if (els.sellHelp) els.sellHelp.textContent = sellHelpText();
        saveSettings();
        renderAll();
      }
      if (rng) rng.addEventListener("input", function () { apply(rng.value); });
      if (num) num.addEventListener("change", function () { apply(num.value); });
    });

    var t = null;
    window.addEventListener("resize", function () {
      clearTimeout(t);
      t = setTimeout(function () { renderChart(); }, 180);
    });
  }

  /* ---------------------------------------------------------------- 외부 API (내 전략·공유 링크 연동) */
  function applyParams(bt, name, opts) {
    if (!bt || typeof bt !== "object") return false;
    var buyModes = { always: 1, dd: 1, ma: 1 };
    var sellModes = { none: 1, target: 1, ma: 1, trail: 1 };
    if (buyModes[bt.buyMode]) state.custom.buyMode = bt.buyMode;
    if (sellModes[bt.sellMode]) state.custom.sellMode = bt.sellMode;
    if (isNum(bt.buyVal)) state.custom.buyVal = clamp(bt.buyVal, 0.1, 900);
    if (isNum(bt.sellVal)) state.custom.sellVal = clamp(bt.sellVal, 0.1, 900);
    state.custom.include = true;
    if (name && String(name).trim()) state.custom.name = String(name).trim().slice(0, 40);

    syncControls();
    saveSettings();
    if (WEEKS.length) renderAll();

    if (els.customNote) {
      els.customNote.hidden = false;
      els.customNote.textContent = "‘" + (state.custom.name || "내 전략") + "’의 백테스트 규칙을 적용했습니다. 매수·매도 기준을 바꾸면 결과가 바로 다시 계산됩니다.";
    }
    if (opts && opts.scroll && els.section && els.section.scrollIntoView) {
      els.section.scrollIntoView({ behavior: "smooth", block: "start" });
    }
    return true;
  }

  function getParams() {
    var c = state.custom;
    return { buyMode: c.buyMode, buyVal: c.buyVal, sellMode: c.sellMode, sellVal: c.sellVal };
  }

  /* ---------------------------------------------------------------- 시작 */
  function init() {
    els = {
      section: $("backtest"),
      status: $("btDataBadge"),
      preset: $("btPreset"),
      rangeFields: $("btRangeFields"),
      start: $("btStart"),
      end: $("btEnd"),
      initial: $("btInitial"),
      monthly: $("btMonthly"),
      customInclude: $("btCustomInclude"),
      customName: $("btCustomName"),
      buyMode: $("btBuyMode"),
      buyVal: $("btBuyVal"),
      buyRange: $("btBuyRange"),
      buyValField: $("btBuyValField"),
      buyHelp: $("btBuyHelp"),
      sellMode: $("btSellMode"),
      sellVal: $("btSellVal"),
      sellRange: $("btSellRange"),
      sellValField: $("btSellValField"),
      sellHelp: $("btSellHelp"),
      customNote: $("btCustomNote"),
      legend: $("btLegend"),
      kpis: $("btKpis"),
      chart: $("btChartBox"),
      chartWrap: $("btChartWrap"),
      tip: $("btTip"),
      rows: $("btRows"),
      tableNote: $("btTableNote"),
      rangeSummary: $("btRangeSummary"),
      lastDate: $("btLastDate"),
      lastDate2: $("btLastDate2")
    };
    if (!els.section) return;

    loadSettings();

    window.BTCBacktest = {
      applyParams: applyParams,
      getParams: getParams,
      getCustomName: function () { return state.custom.name || "내 전략"; },
      ready: false,
      hasData: function () { return WEEKS.length > 0; },
      results: function () { return results; }
    };

    if (!window.fetch) {
      if (els.status) els.status.textContent = "이 브라우저에서는 시뮬레이터를 쓸 수 없습니다";
      return;
    }

    fetch(DATA_URL, { cache: "no-cache" })
      .then(function (res) {
        if (!res.ok) throw new Error("HTTP " + res.status);
        return res.json();
      })
      .then(function (data) {
        if (!data || !data.weeks || !data.weeks.length) throw new Error("데이터 형식 오류");
        META = data.meta || {};
        WEEKS = data.weeks.filter(function (w) {
          return w && typeof w.w === "string" && isNum(w.c) && isNum(w.x);
        });
        WEEK_DATES = WEEKS.map(function (w) { return w.w; });
        if (!WEEKS.length) throw new Error("사용 가능한 주봉이 없습니다");

        var r = dataRange();
        if (state.preset === "custom") {
          if (!state.start || state.start < r.first) state.start = r.first;
          if (!state.end || state.end > r.last || state.end < state.start) state.end = r.last;
        }
        if (!state.end) state.end = r.last;

        syncControls();
        bind();
        renderAll();
        window.BTCBacktest.ready = true;
        try {
          document.dispatchEvent(new CustomEvent("btc:backtest-ready"));
        } catch (e) { /* 구형 브라우저 */ }
      })
      .catch(function (err) {
        if (els.status) els.status.textContent = "가격 데이터를 불러오지 못했습니다";
        if (els.rows) {
          els.rows.innerHTML = "";
          var tr = document.createElement("tr");
          var td = document.createElement("td");
          td.colSpan = 9;
          td.className = "bt-error";
          td.textContent = "과거 가격 데이터를 불러오지 못했습니다(" + (err && err.message ? err.message : "알 수 없는 오류") +
            "). 새로고침하거나 잠시 뒤 다시 시도해 주세요.";
          tr.appendChild(td);
          els.rows.appendChild(tr);
        }
        if (window.console && console.warn) console.warn("[backtest]", err);
      });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
