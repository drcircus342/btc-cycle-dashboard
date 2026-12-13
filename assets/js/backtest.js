/* ==========================================================================
   backtest.js — 비트코인 단기 트레이딩 백테스트 (strategies.html #backtest)
   · 데이터: assets/data/st-1d.json / st-4h.json / st-1h.json
     (Binance BTCUSDT OHLC + 코인베이스·김치 프리미엄 + 미국 현물 ETF 순유입,
      tools/build-short-term-metrics.py 로 생성)
   · 원/달러 환율: assets/data/btc-history.json 의 주간 ECB 값(구간 시작 환율 고정)
   · 모든 계산은 브라우저에서만 수행합니다. 서버로 아무것도 보내지 않습니다.
   ========================================================================== */
(function () {
  "use strict";

  var DATA_PATH = { "1d": "assets/data/st-1d.json", "4h": "assets/data/st-4h.json", "1h": "assets/data/st-1h.json" };
  var FX_PATH = "assets/data/btc-history.json";
  var LS_SETTINGS = "btc.bt.settings.v2";
  var LS_ACTIVE = "btc.st.active.v1";

  var TF_INFO = {
    "1d": { label: "일봉", short: "1D", note: "일봉은 최근 3년(1,095봉)입니다. 봉이 짧을수록 신호가 잦아 거래 횟수와 수수료가 늘어납니다." },
    "4h": { label: "4시간봉", short: "4H", note: "4시간봉은 최근 1년(2,190봉)입니다. 일봉보다 신호가 6배 자주 나오고, 같은 기간의 일봉 결과와 직접 비교할 수는 없습니다." },
    "1h": { label: "1시간봉", short: "1H", note: "1시간봉은 최근 180일(4,320봉)입니다. 신호가 가장 잦아 거래 횟수·수수료 부담이 크고, 수수료를 0%로 두면 결과가 크게 달라집니다." }
  };

  var COLORS = {
    bench: "#93a3b8",
    macd: "#f7931a",
    stoch: "#38bdf8",
    ma120: "#a78bfa",
    etf: "#34d399",
    cbprem: "#f472b6",
    kimp: "#fbbf24",
    mine: "#ef4444"
  };

  /* 6대 전략 정의 — 카드의 '백테스트 규칙'과 같은 문구를 씁니다. */
  var STRATS = [
    { id: "macd", name: "MACD 골든·데드크로스", rule: "EMA 12/26/9 교차 · 다음 봉 시가 체결", p: {} },
    { id: "stoch", name: "스토캐스틱 과매도·과매수", rule: "Slow Stoch 14/3/3 · %K<20 교차 매수 / %K>80 교차 매도", p: { buy: 20, sell: 80 } },
    { id: "ma120", name: "120일 이평선 추세", rule: "종가와 MA120 상·하향 교차", p: { period: 120 } },
    { id: "etf", name: "현물 ETF 순유입 모멘텀", rule: "일별 순유입 3일 합계의 0선 교차", p: { buy: 0, sell: 0 } },
    { id: "cbprem", name: "코인베이스 프리미엄", rule: "3봉 평균 z점수 +0.5 매수 / -0.5 매도", p: { buy: 0.5, sell: -0.5 } },
    { id: "kimp", name: "김치 프리미엄 역발상", rule: "3봉 평균 z점수 -0.5 매수 / +0.5 매도", p: { buy: -0.5, sell: 0.5 } }
  ];

  var state = {
    tf: "1d",
    preset: "all",
    start: null,          // YYYY-MM-DD (직접 입력)
    end: null,
    currency: "krw",
    initial: { krw: 10000000, usd: 10000 },
    fee: 0.0005,
    stop: 0,
    scale: "linear",
    includeMine: true,
    visible: {},
    mine: null
  };

  var cache = {};        // tf -> {meta, candles, ind}
  var fxRows = null;
  var results = [];
  var range = null;      // {i0, i1, dates...}
  var els = {};
  var lastData = null;
  var hoverIdx = null;

  /* ------------------------------------------------------------ 작은 도우미 */
  function $(id) { return document.getElementById(id); }
  function isNum(v) { return typeof v === "number" && isFinite(v); }
  function clamp(v, a, b) { return v < a ? a : (v > b ? b : v); }
  function esc(s) { return window.BCChart ? window.BCChart.esc(s) : String(s == null ? "" : s); }
  function pad2(n) { return (n < 10 ? "0" : "") + n; }
  function group(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ","); }

  function dateOf(ts) {
    var d = new Date(ts * 1000);
    return d.getUTCFullYear() + "-" + pad2(d.getUTCMonth() + 1) + "-" + pad2(d.getUTCDate());
  }
  function timeOf(ts) {
    var d = new Date(ts * 1000);
    var kst = new Date(d.getTime() + 9 * 3600 * 1000);
    return kst.getUTCFullYear() + "-" + pad2(kst.getUTCMonth() + 1) + "-" + pad2(kst.getUTCDate()) +
      " " + pad2(kst.getUTCHours()) + ":" + pad2(kst.getUTCMinutes());
  }
  function fmtPct(v, digits) {
    if (!isNum(v)) return "—";
    var d = digits === undefined ? 1 : digits;
    return (v > 0 ? "+" : "") + v.toFixed(d) + "%";
  }
  function fmtMoney(v, digits) {
    if (!isNum(v)) return "—";
    if (state.currency === "usd") {
      return "$" + group(Math.round(v).toString());
    }
    return group(Math.round(v).toString()) + "원";
  }
  function fmtAxis(v) {
    var a = Math.abs(v);
    if (state.currency === "usd") {
      if (a >= 1e6) return "$" + (v / 1e6).toFixed(a >= 1e7 ? 0 : 1) + "M";
      if (a >= 1e3) return "$" + Math.round(v / 1e3) + "K";
      return "$" + Math.round(v);
    }
    if (a >= 1e8) return (v / 1e8).toFixed(a >= 1e9 ? 0 : 1) + "억";
    if (a >= 1e4) return Math.round(v / 1e4) + "만";
    return Math.round(v).toString();
  }
  function ymLabel(ts, tf) {
    var d = new Date(ts * 1000);
    var ym = d.getUTCFullYear() + "." + pad2(d.getUTCMonth() + 1);
    if (tf === "1h") return ym + "." + pad2(d.getUTCDate());
    return ym;
  }

  /* ------------------------------------------------------------ 지표 계산 */
  function ema(values, n) {
    var out = new Array(values.length);
    var k = 2 / (n + 1), seed = 0, cnt = 0, prev = null;
    for (var i = 0; i < values.length; i++) {
      var v = values[i];
      out[i] = null;
      if (!isNum(v)) continue;
      if (prev === null) {
        seed += v; cnt++;
        if (cnt === n) { prev = seed / n; out[i] = prev; }
      } else {
        prev = v * k + prev * (1 - k);
        out[i] = prev;
      }
    }
    return out;
  }

  function smaSkip(values, n) {
    var out = new Array(values.length);
    var q = [], sum = 0;
    for (var i = 0; i < values.length; i++) {
      out[i] = null;
      var v = values[i];
      if (!isNum(v)) { q = []; sum = 0; continue; }
      q.push(v); sum += v;
      if (q.length > n) sum -= q.shift();
      if (q.length === n) out[i] = sum / n;
    }
    return out;
  }

  function smooth3(values) {
    var out = new Array(values.length);
    for (var i = 0; i < values.length; i++) {
      out[i] = null;
      if (i < 2) continue;
      var a = values[i], b = values[i - 1], c = values[i - 2];
      if (isNum(a) && isNum(b) && isNum(c)) out[i] = (a + b + c) / 3;
    }
    return out;
  }

  /* 최근 win개 값의 평균·표준편차로 표준화한 z점수 (창을 채우기 전에는 null) */
  function rollingZ(values, win) {
    var out = new Array(values.length);
    var q = [], sum = 0, sum2 = 0;
    for (var i = 0; i < values.length; i++) {
      out[i] = null;
      var v = values[i];
      if (!isNum(v)) { q = []; sum = 0; sum2 = 0; continue; }
      q.push(v); sum += v; sum2 += v * v;
      if (q.length > win) {
        var old = q.shift();
        sum -= old; sum2 -= old * old;
      }
      if (q.length === win) {
        var m = sum / win;
        var varv = Math.max(0, sum2 / win - m * m);
        var sd = Math.sqrt(varv);
        if (sd > 1e-12) out[i] = (v - m) / sd;
        else out[i] = 0;
      }
    }
    return out;
  }

  /* 일별 순유입: 같은 값이 반복되는 봉(공시 전 구간)은 1회로 세어 3일 합계를 만든다. */
  function etfFlow3(flows) {
    var out = new Array(flows.length);
    var hist = [], prev = null;
    for (var i = 0; i < flows.length; i++) {
      var v = flows[i];
      if (isNum(v) && v !== prev) {
        hist.push(v);
        prev = v;
        if (hist.length > 3) hist.shift();
      }
      out[i] = hist.length >= 3 ? hist[0] + hist[1] + hist[2] : null;
    }
    return out;
  }

  function fill(n, v) {
    var out = new Array(n);
    for (var i = 0; i < n; i++) out[i] = v;
    return out;
  }

  function crossesUp(a, b, i) {
    return isNum(a[i]) && isNum(b[i]) && isNum(a[i - 1]) && isNum(b[i - 1]) && a[i - 1] <= b[i - 1] && a[i] > b[i];
  }
  function crossesDown(a, b, i) {
    return isNum(a[i]) && isNum(b[i]) && isNum(a[i - 1]) && isNum(b[i - 1]) && a[i - 1] >= b[i - 1] && a[i] < b[i];
  }

  function makeSignals(kind, p, s) {
    var n = s.close.length;
    var buy = new Array(n), sell = new Array(n), i;
    for (i = 0; i < n; i++) { buy[i] = false; sell[i] = false; }

    if (kind === "macd") {
      for (i = 1; i < n; i++) {
        if (crossesUp(s.macd, s.macdSignal, i)) buy[i] = true;
        else if (crossesDown(s.macd, s.macdSignal, i)) sell[i] = true;
      }
    } else if (kind === "stoch") {
      for (i = 1; i < n; i++) {
        if (crossesUp(s.stochK, s.stochD, i) && isNum(s.stochK[i]) && s.stochK[i] < p.buy) buy[i] = true;
        else if (crossesDown(s.stochK, s.stochD, i) && isNum(s.stochK[i]) && s.stochK[i] > p.sell) sell[i] = true;
      }
    } else if (kind === "ma" || kind === "ma120") {
      var ma = p.period === 120 ? s.ma120 : smaSkip(s.close, p.period);
      for (i = 1; i < n; i++) {
        if (crossesUp(s.close, ma, i)) buy[i] = true;
        else if (crossesDown(s.close, ma, i)) sell[i] = true;
      }
    } else if (kind === "etf") {
      var etfBuy = fill(n, p.buy), etfSell = fill(n, p.sell);
      for (i = 1; i < n; i++) {
        if (crossesUp(s.etf3, etfBuy, i)) buy[i] = true;
        else if (crossesDown(s.etf3, etfSell, i)) sell[i] = true;
      }
    } else if (kind === "cbprem") {
      var cbBuy = fill(n, p.buy), cbSell = fill(n, p.sell);
      for (i = 1; i < n; i++) {
        if (crossesUp(s.cbZ, cbBuy, i)) buy[i] = true;
        else if (crossesDown(s.cbZ, cbSell, i)) sell[i] = true;
      }
    } else if (kind === "kimp") {
      var kBuy = fill(n, p.buy), kSell = fill(n, p.sell);
      for (i = 1; i < n; i++) {
        if (crossesDown(s.kimpZ, kBuy, i)) buy[i] = true;
        else if (crossesUp(s.kimpZ, kSell, i)) sell[i] = true;
      }
    }
    return { buy: buy, sell: sell };
  }

  function buildIndicators(candles) {
    var n = candles.length, i;
    var open = new Array(n), high = new Array(n), low = new Array(n), close = new Array(n);
    var cbPrem = new Array(n), kimp = new Array(n), flow = new Array(n);
    for (i = 0; i < n; i++) {
      var c = candles[i];
      open[i] = c[1]; high[i] = c[2]; low[i] = c[3]; close[i] = c[4];
      cbPrem[i] = isNum(c[6]) ? c[6] : null;
      kimp[i] = isNum(c[7]) ? c[7] : null;
      flow[i] = isNum(c[8]) ? c[8] : null;
    }
    var e12 = ema(close, 12), e26 = ema(close, 26);
    var macd = new Array(n);
    for (i = 0; i < n; i++) macd[i] = (isNum(e12[i]) && isNum(e26[i])) ? e12[i] - e26[i] : null;
    var macdSignal = ema(macd, 9);

    var rawK = new Array(n);
    for (i = 0; i < n; i++) {
      rawK[i] = null;
      if (i < 13) continue;
      var hh = -Infinity, ll = Infinity;
      for (var j = i - 13; j <= i; j++) { if (high[j] > hh) hh = high[j]; if (low[j] < ll) ll = low[j]; }
      rawK[i] = hh === ll ? 50 : (close[i] - ll) / (hh - ll) * 100;
    }
    var stochK = smaSkip(rawK, 3);
    var stochD = smaSkip(stochK, 3);

    var zero = new Array(n);
    for (i = 0; i < n; i++) zero[i] = 0;

    var cbMean = smooth3(cbPrem), kimpMean = smooth3(kimp);

    return {
      open: open, high: high, low: low, close: close,
      macd: macd, macdSignal: macdSignal,
      stochK: stochK, stochD: stochD,
      ma120: smaSkip(close, 120),
      etf3: etfFlow3(flow), zero: zero,
      cbZ: rollingZ(cbMean, 200), cbMean: cbMean,
      kimpZ: rollingZ(kimpMean, 200), kimpMean: kimpMean,
      cbPrem: cbPrem, kimp: kimp, flow: flow
    };
  }

  /* ------------------------------------------------------------ 시뮬레이션 */
  function simulate(s, sig, i0, i1, cfg) {
    var cash = cfg.initial, btc = 0, entryPx = 0, entryIdx = -1, cost = 0;
    var pending = 0, points = [], trades = [], open = null;
    var fee = cfg.fee, stop = cfg.stop;

    for (var i = i0; i <= i1; i++) {
      var o = s.open[i], l = s.low[i], cl = s.close[i];

      if (pending === 1 && btc === 0 && cash > 0) {
        cost = cash;
        btc = cash * (1 - fee) / o;
        cash = 0;
        entryPx = o;
        entryIdx = i;
      } else if (pending === -1 && btc > 0) {
        var proceeds = btc * o * (1 - fee);
        trades.push({ ret: proceeds / cost - 1, entryIdx: entryIdx, exitIdx: i, reason: "signal" });
        cash = proceeds;
        btc = 0;
        entryPx = 0;
      }
      pending = 0;

      if (btc > 0 && stop > 0 && entryPx > 0 && l <= entryPx * (1 - stop)) {
        var px = entryPx * (1 - stop);
        var out = btc * px * (1 - fee);
        trades.push({ ret: out / cost - 1, entryIdx: entryIdx, exitIdx: i, reason: "stop" });
        cash = out;
        btc = 0;
        entryPx = 0;
      }

      points.push({ i: i, v: cash + btc * cl });

      if (i < i1) {
        if (btc === 0 && sig.buy[i]) pending = 1;
        else if (btc > 0 && sig.sell[i]) pending = -1;
      }
    }

    if (btc > 0) open = { entryIdx: entryIdx, entryPx: entryPx, unreal: btc * s.close[i1] / cost - 1 };
    return { points: points, trades: trades, open: open, final: points[points.length - 1].v };
  }

  function maxDrawdown(points) {
    var peak = -Infinity, mdd = 0;
    for (var i = 0; i < points.length; i++) {
      var v = points[i].v;
      if (v > peak) peak = v;
      var dd = peak > 0 ? (peak - v) / peak : 0;
      if (dd > mdd) mdd = dd;
    }
    return mdd;
  }

  function metrics(sim, initial) {
    var wins = 0, loss = 0, sumW = 0, sumL = 0;
    for (var i = 0; i < sim.trades.length; i++) {
      var r = sim.trades[i].ret;
      if (r >= 0) { wins++; sumW += r; } else { loss++; sumL += r; }
    }
    var closed = sim.trades.length;
    return {
      final: sim.final,
      ret: sim.final / initial - 1,
      mdd: maxDrawdown(sim.points),
      trades: closed,
      winRate: closed ? wins / closed : null,
      pl: (wins && loss && sumL < 0) ? (sumW / wins) / Math.abs(sumL / loss) : null,
      open: sim.open,
      wins: wins
    };
  }

  function runBacktest() {
    if (!lastData) return;
    var s = lastData.ind;
    var n = s.close.length;
    var i1 = range ? range.i1 : n - 1;
    var i0 = range ? range.i0 : 0;
    var cfg = {
      initial: state.currency === "usd" ? state.initial.usd : state.initial.krw,
      fee: state.fee,
      stop: state.stop
    };

    var out = [];

    /* 단순 보유 */
    var openPx = s.open[i0];
    var holdBtc = cfg.initial * (1 - cfg.fee) / openPx;
    var holdPoints = [];
    for (var i = i0; i <= i1; i++) holdPoints.push({ i: i, v: holdBtc * s.close[i] });
    var benchM = metrics({ points: holdPoints, trades: [], final: holdPoints[holdPoints.length - 1].v }, cfg.initial);
    out.push({
      id: "bench", name: "단순 보유 (Buy & Hold)", rule: "첫 봉 시가에 전액 매수 후 마지막 봉 종가까지 보유",
      color: COLORS.bench, points: holdPoints, bench: true,
      final: benchM.final, ret: benchM.ret, mdd: benchM.mdd, trades: 0,
      winRate: null, pl: null, open: null
    });

    STRATS.forEach(function (st) {
      var sig = makeSignals(st.id, st.p, s);
      var sim = simulate(s, sig, i0, i1, cfg);
      var m = metrics(sim, cfg.initial);
      out.push({
        id: st.id, name: st.name, rule: st.rule, color: COLORS[st.id],
        points: sim.points, bench: false,
        final: m.final, ret: m.ret, mdd: m.mdd, trades: m.trades,
        winRate: m.winRate, pl: m.pl, open: m.open
      });
    });

    if (state.mine && state.includeMine) {
      var p = paramsOf(state.mine);
      var sig2 = makeSignals(state.mine.ind, p, s);
      var sim2 = simulate(s, sig2, i0, i1, cfg);
      var m2 = metrics(sim2, cfg.initial);
      out.push({
        id: "mine", name: state.mine.name || "내 단기 전략", rule: ruleText(state.mine),
        color: COLORS.mine, points: sim2.points, bench: false, mine: true,
        final: m2.final, ret: m2.ret, mdd: m2.mdd, trades: m2.trades,
        winRate: m2.winRate, pl: m2.pl, open: m2.open
      });
    }

    results = out;
    renderAll();
  }

  /* ------------------------------------------------------------ 내 전략 규칙 */
  function paramsOf(m) {
    if (m.ind === "macd") return {};
    if (m.ind === "stoch") return { buy: num(m.buy, 20), sell: num(m.sell, 80) };
    if (m.ind === "ma120") return { period: Math.max(5, Math.round(num(m.buy, 120))) };
    if (m.ind === "etf") return { buy: num(m.buy, 0), sell: num(m.sell, 0) };
    if (m.ind === "cbprem") return { buy: num(m.buy, 0.5), sell: num(m.sell, -0.5) };
    if (m.ind === "kimp") return { buy: num(m.buy, -0.5), sell: num(m.sell, 0.5) };
    return {};
  }
  function num(v, d) {
    var n = parseFloat(String(v == null ? "" : v).replace(/,/g, ""));
    return isFinite(n) ? n : d;
  }
  function ruleText(m) {
    var p = paramsOf(m);
    if (m.ind === "macd") return "EMA 12/26/9 골든크로스 매수 · 데드크로스 매도";
    if (m.ind === "stoch") return "Slow Stoch 14/3/3 · %K<" + round1(p.buy) + " 교차 매수 / %K>" + round1(p.sell) + " 교차 매도";
    if (m.ind === "ma120") return "종가와 MA" + p.period + " 상·하향 교차";
    if (m.ind === "etf") return "ETF 순유입 3일 합계 " + round1(p.buy) + " 초과 매수 / " + round1(p.sell) + " 미만 매도 (백만 달러)";
    if (m.ind === "cbprem") return "코인베이스 프리미엄 3봉 평균 z " + round1(p.buy) + " 이상 매수 / " + round1(p.sell) + " 이하 매도";
    if (m.ind === "kimp") return "김치 프리미엄 3봉 평균 z " + round1(p.buy) + " 이하 매수 / " + round1(p.sell) + " 이상 매도";
    return "";
  }
  function round1(v) { return String(Math.round(v * 100) / 100); }

  /* ------------------------------------------------------------ 기간 */
  function dataMeta() { return cache[state.tf] ? cache[state.tf].meta : null; }

  function resolveRange() {
    var d = cache[state.tf];
    if (!d) return null;
    var c = d.candles, n = c.length;
    var endTs = c[n - 1][0];

    if (state.start && state.end) {
      var st = Math.floor(Date.parse(state.start + "T00:00:00Z") / 1000);
      var en = Math.floor(Date.parse(state.end + "T23:59:59Z") / 1000);
      var i0 = 0, i1 = n - 1, k;
      for (k = 0; k < n; k++) { if (c[k][0] >= st) { i0 = k; break; } }
      for (k = n - 1; k >= 0; k--) { if (c[k][0] <= en) { i1 = k; break; } }
      if (i1 - i0 < 5) return { error: "선택한 기간에 봉이 6개 미만입니다. 기간을 넓혀 주세요." };
      return { i0: i0, i1: i1 };
    }

    if (state.preset === "all") return { i0: 0, i1: n - 1 };
    var days = parseInt(state.preset, 10);
    if (!(days > 0)) return { i0: 0, i1: n - 1 };
    var from = endTs - days * 86400;
    var i0b = 0;
    for (var m = 0; m < n; m++) { if (c[m][0] >= from) { i0b = m; break; } }
    if (n - i0b < 6) i0b = Math.max(0, n - 6);
    return { i0: i0b, i1: n - 1 };
  }

  /* ------------------------------------------------------------ 렌더 */
  function renderAll() {
    renderKpis();
    renderLegend();
    renderChart();
    renderTable();
    renderRangeSummary();
  }

  function renderKpis() {
    var box = els.kpis;
    if (!box) return;
    var list = results.filter(function (r) { return !r.bench && r.trades > 0; });
    var best = null, safe = null;
    list.forEach(function (r) {
      if (!best || r.ret > best.ret) best = r;
      if (!safe || r.mdd < safe.mdd) safe = r;
    });
    var bench = results[0];
    var totalTrades = results.filter(function (r) { return !r.bench && !r.mine; }).reduce(function (a, r) { return a + r.trades; }, 0);
    var d = cache[state.tf];
    var from = range ? dateOf(d.candles[range.i0][0]) : "—";
    var to = range ? dateOf(d.candles[range.i1][0]) : "—";
    var count = range ? (range.i1 - range.i0 + 1) : 0;

    var html = "";
    html += kpi("최고 수익률", best ? fmtPct(best.ret * 100) : "—", best ? best.name : "", best && best.ret > 0 ? "up" : "down");
    html += kpi("최저 MDD", safe ? fmtPct(-safe.mdd * 100) : "—", safe ? safe.name : "", "flat");
    html += kpi("단순 보유", bench ? fmtPct(bench.ret * 100) : "—", "같은 기간 벤치마크", bench && bench.ret > 0 ? "up" : "down");
    html += kpi("6개 전략 매매 합계", list.length ? group(totalTrades) + "회" : "—", "완료된 왕복 매매 기준", "flat");
    html += '<div class="bt-kpi bt-kpi-wide"><span class="k">기간 · 표본</span><span class="v">' +
      esc(from) + " ~ " + esc(to) + " · " + group(count) + "봉</span></div>";
    box.innerHTML = html;

    function kpi(k, v, sub, cls) {
      return '<div class="bt-kpi"><span class="k">' + esc(k) + '</span><span class="v ' + (cls === "up" ? "bt-up" : cls === "down" ? "bt-down" : "") + '">' + esc(v) +
        '</span>' + (sub ? '<span class="k bt-kpi-sub">' + esc(sub) + '</span>' : "") + '</div>';
    }
  }

  function renderLegend() {
    var box = els.legend;
    if (!box) return;
    box.innerHTML = results.map(function (r) {
      var on = state.visible[r.id] !== false;
      return '<label class="bt-lg"><input type="checkbox" data-vis="' + r.id + '"' + (on ? " checked" : "") +
        '><i style="background:' + r.color + '"></i><span>' + esc(r.name) + "</span></label>";
    }).join("");
    Array.prototype.forEach.call(box.querySelectorAll("input[data-vis]"), function (cb) {
      cb.addEventListener("change", function () {
        var id = cb.getAttribute("data-vis");
        if (state.visible[id] === false && !cb.checked) { /* 이미 꺼짐 */ }
        state.visible[id] = cb.checked;
        saveSettings();
        renderChart();
      });
    });
  }

  function renderRangeSummary() {
    if (!els.rangeSummary) return;
    var d = cache[state.tf];
    if (!d || !range) return;
    var txt = dateOf(d.candles[range.i0][0]) + " ~ " + dateOf(d.candles[range.i1][0]) +
      " · " + group(range.i1 - range.i0 + 1) + "봉 · " + TF_INFO[state.tf].label +
      " · 전략 " + STRATS.length + "개" + (state.mine && state.includeMine ? " + 내 전략" : "") + " + 단순 보유";
    els.rangeSummary.textContent = txt;
  }

  /* ------------------------------------------------------------ 차트 */
  function renderChart() {
    var box = els.chartBox;
    if (!box || !results.length) return;
    var W = Math.max(320, Math.round(box.clientWidth || 900));
    var H = W < 560 ? 300 : 380;
    var pad = { l: W < 560 ? 44 : 58, r: 14, t: 14, b: 28 };
    var pw = W - pad.l - pad.r, ph = H - pad.t - pad.b;

    var series = results.filter(function (r) { return state.visible[r.id] !== false; });
    if (!series.length) {
      box.innerHTML = '<div class="bt-chart-empty">표시할 전략을 범례에서 하나 이상 켜 주세요.</div>';
      return;
    }

    var initial = results[0].points[0].v;
    var all = [];
    series.forEach(function (r) {
      r.points.forEach(function (p) { all.push(p.v / initial * 100); });
    });
    var min = Math.min.apply(null, all), max = Math.max.apply(null, all);
    if (!isFinite(min) || !isFinite(max)) { min = 90; max = 110; }

    var isLog = state.scale === "log";
    function T(v) { return isLog ? Math.log(Math.max(v, 1e-6)) : v; }
    var tMin = T(Math.max(min * 0.98, isLog ? min * 0.98 : 1e-6));
    var tMax = T(max * 1.02);
    if (tMax - tMin < 1e-6) { tMin -= 1; tMax += 1; }

    var n = range.i1 - range.i0 + 1;
    function xOf(k) { return pad.l + (n === 1 ? pw / 2 : pw * k / (n - 1)); }
    function yOf(v) { return pad.t + ph - (T(v) - tMin) / (tMax - tMin) * ph; }

    var ticks = isLog ? logTicks(min * 0.98, max * 1.02) : linTicks(min * 0.98, max * 1.02);
    if (!ticks.length) ticks = [min, max];

    var svg = '<svg viewBox="0 0 ' + W + " " + H + '" width="100%" height="' + H + '" role="img" aria-label="전략별 자산 곡선">';
    /* 그리드 + y축 */
    ticks.forEach(function (tv) {
      var y = yOf(tv);
      if (y < pad.t - 2 || y > pad.t + ph + 2) return;
      svg += '<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) + '" stroke="#1b2436" stroke-width="1"/>';
      svg += '<text x="' + (pad.l - 8) + '" y="' + (y + 4).toFixed(1) + '" text-anchor="end" font-size="11" fill="#7b8aa3">' + tv.toFixed(0) + "</text>";
    });
    /* x축 날짜 */
    var xTicks = W < 560 ? 3 : 5;
    for (var t = 0; t <= xTicks; t++) {
      var k = Math.round((n - 1) * t / xTicks);
      var x = xOf(k);
      var ts = cache[state.tf].candles[range.i0 + k][0];
      var anchor = t === 0 ? "start" : (t === xTicks ? "end" : "middle");
      svg += '<text x="' + x.toFixed(1) + '" y="' + (H - 8) + '" text-anchor="' + anchor + '" font-size="11" fill="#7b8aa3">' + esc(ymLabel(ts, state.tf)) + "</text>";
    }
    /* 100선 */
    if (!isLog && 100 >= min * 0.98 && 100 <= max * 1.02) {
      var y100 = yOf(100);
      svg += '<line x1="' + pad.l + '" y1="' + y100.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y100.toFixed(1) + '" stroke="#2c3d5a" stroke-dasharray="4 4" stroke-width="1"/>';
    }

    var step = Math.max(1, Math.ceil(n / (W < 560 ? 480 : 1100)));
    series.forEach(function (r) {
      var d = "", started = false;
      for (var k = 0; k < n; k += step) {
        var v = r.points[k].v / initial * 100;
        d += (started ? " L" : "M") + xOf(k).toFixed(1) + " " + clamp(yOf(v), pad.t, pad.t + ph).toFixed(1);
        started = true;
      }
      var lastV = r.points[n - 1].v / initial * 100;
      d += " L" + xOf(n - 1).toFixed(1) + " " + clamp(yOf(lastV), pad.t, pad.t + ph).toFixed(1);
      svg += '<path d="' + d + '" fill="none" stroke="' + r.color + '" stroke-width="' + (r.bench ? 1.6 : 2) + '"' +
        (r.bench ? ' stroke-dasharray="5 4"' : "") + ' stroke-linejoin="round" stroke-linecap="round"/>';
    });

    svg += '<line id="btCross" x1="0" y1="' + pad.t + '" x2="0" y2="' + (pad.t + ph) + '" stroke="#5a6f8f" stroke-width="1" opacity="0"/>';
    svg += '<g id="btDots"></g>';
    svg += '<rect id="btOverlay" x="' + pad.l + '" y="' + pad.t + '" width="' + pw + '" height="' + ph + '" fill="transparent" style="cursor:crosshair"/>';
    svg += "</svg>";
    box.innerHTML = svg;

    var svgEl = box.querySelector("svg");
    var overlay = box.querySelector("#btOverlay");
    var cross = box.querySelector("#btCross");
    var dots = box.querySelector("#btDots");

    function hideTip() {
      if (els.tip) els.tip.hidden = true;
      if (cross) cross.setAttribute("opacity", "0");
      if (dots) dots.innerHTML = "";
      hoverIdx = null;
    }

    function showAt(clientX) {
      var rect = svgEl.getBoundingClientRect();
      var x = (clientX - rect.left) / rect.width * W;
      var k = Math.round((x - pad.l) / pw * (n - 1));
      k = clamp(k, 0, n - 1);
      var px = xOf(k);
      hoverIdx = k;
      cross.setAttribute("x1", px.toFixed(1));
      cross.setAttribute("x2", px.toFixed(1));
      cross.setAttribute("opacity", "0.6");
      var dotHtml = "";
      series.forEach(function (r) {
        var v = r.points[k].v;
        dotHtml += '<circle cx="' + px.toFixed(1) + '" cy="' + clamp(yOf(v / initial * 100), pad.t, pad.t + ph).toFixed(1) + '" r="3" fill="' + r.color + '"/>';
      });
      dots.innerHTML = dotHtml;

      var ts = cache[state.tf].candles[range.i0 + k][0];
      var rows = series.map(function (r) {
        return { r: r, v: r.points[k].v };
      }).sort(function (a, b) { return b.v - a.v; });
      var html = "<strong>" + esc(state.tf === "1d" ? dateOf(ts) : timeOf(ts)) + "</strong>";
      rows.forEach(function (o) {
        html += '<div class="bt-tip-row"><i style="background:' + o.r.color + '"></i><em>' + esc(o.r.name) + "</em><b>" +
          esc(fmtMoney(o.v)) + "</b></div>";
      });
      if (els.tip) {
        els.tip.innerHTML = html;
        els.tip.hidden = false;
        var left = px / W * rect.width + 14;
        if (left > rect.width - 190) left = Math.max(4, px / W * rect.width - 200);
        els.tip.style.left = left + "px";
        els.tip.style.top = "6px";
      }
    }

    overlay.addEventListener("pointermove", function (e) { showAt(e.clientX); });
    overlay.addEventListener("pointerdown", function (e) { showAt(e.clientX); });
    overlay.addEventListener("pointerleave", hideTip);
  }

  function linTicks(min, max) {
    var span = max - min;
    if (!(span > 0)) return [min];
    var steps = 6;
    var raw = span / steps;
    var mag = Math.pow(10, Math.floor(Math.log(raw) / Math.LN10));
    var norm = raw / mag;
    var mult = norm <= 1 ? 1 : norm <= 2 ? 2 : norm <= 2.5 ? 2.5 : norm <= 5 ? 5 : 10;
    var step = mult * mag;
    var out = [];
    for (var v = Math.ceil(min / step) * step; v <= max + 1e-9; v += step) out.push(Number(v.toFixed(6)));
    return out;
  }
  function logTicks(min, max) {
    var out = [];
    for (var p = Math.floor(Math.log(min) / Math.LN10); p <= Math.ceil(Math.log(max) / Math.LN10); p++) {
      [1, 2, 5].forEach(function (m) {
        var v = m * Math.pow(10, p);
        if (v >= min * 0.999 && v <= max * 1.001) out.push(v);
      });
    }
    return out;
  }

  /* ------------------------------------------------------------ 표 */
  function renderTable() {
    var tbody = els.rows;
    if (!tbody) return;
    var best = results.reduce(function (a, r) {
      if (r.bench) return a;
      return (!a || r.ret > a.ret) ? r : a;
    }, null);

    tbody.innerHTML = results.map(function (r) {
      var cls = (best && r.id === best.id ? "is-best " : "") + (r.mine ? "bt-row-mine" : (r.bench ? "bt-row-bench" : ""));
      var wr = isNum(r.winRate) ? Math.round(r.winRate * 100) + "%" : (r.open ? "보유중" : "—");
      var pl = isNum(r.pl) ? r.pl.toFixed(2) : "—";
      var trades = r.bench ? "—" : (group(r.trades) + "회" + (r.open ? " · 보유중" : ""));
      return '<tr class="' + cls.trim() + '" data-row="' + r.id + '">' +
        '<td><strong>' + esc(r.name) + "</strong>" + (best && r.id === best.id ? '<span class="badge badge-up bt-best">최고</span>' : "") +
        '<span class="bt-rule">' + esc(r.rule) + "</span></td>" +
        "<td>" + esc(fmtMoney(r.final)) + "</td>" +
        '<td class="' + (r.ret > 0 ? "bt-up" : r.ret < 0 ? "bt-down" : "") + '">' + esc(fmtPct(r.ret * 100)) + "</td>" +
        "<td>" + esc(fmtPct(-r.mdd * 100)) + "</td>" +
        "<td>" + esc(trades) + "</td>" +
        "<td>" + esc(wr) + "</td>" +
        "<td>" + esc(pl) + "</td>" +
        "</tr>";
    }).join("");

    if (els.tableNote) {
      var d = cache[state.tf];
      els.tableNote.innerHTML = "표본 " + group(range.i1 - range.i0 + 1) + "봉 · " + esc(dateOf(d.candles[range.i0][0])) + " ~ " + esc(dateOf(d.candles[range.i1][0])) +
        " · 수수료 편도 " + (state.fee * 100).toFixed(2).replace(/\.?0+$/, "") + "%" +
        (state.stop ? " · 손절 -" + Math.round(state.stop * 100) + "%" : " · 손절 없음") +
        " · 손익비는 평균 이익 ÷ 평균 손실입니다.";
    }
  }

  /* ------------------------------------------------------------ 상태 저장 */
  function saveSettings() {
    try {
      localStorage.setItem(LS_SETTINGS, JSON.stringify({
        tf: state.tf, preset: state.preset, start: state.start, end: state.end,
        currency: state.currency, initial: state.initial, fee: state.fee, stop: state.stop,
        scale: state.scale, includeMine: state.includeMine, visible: state.visible
      }));
    } catch (e) { /* 저장 불가 시 무시 */ }
  }
  function loadSettings() {
    try {
      var raw = localStorage.getItem(LS_SETTINGS);
      if (!raw) return;
      var v = JSON.parse(raw);
      if (!v) return;
      if (v.tf && DATA_PATH[v.tf]) state.tf = v.tf;
      if (v.preset) state.preset = String(v.preset);
      state.start = v.start || null;
      state.end = v.end || null;
      if (v.currency === "usd" || v.currency === "krw") state.currency = v.currency;
      if (v.initial) {
        state.initial.krw = num(v.initial.krw, 10000000);
        state.initial.usd = num(v.initial.usd, 10000);
      }
      if (isNum(v.fee)) state.fee = v.fee;
      if (isNum(v.stop)) state.stop = v.stop;
      if (v.scale === "log" || v.scale === "linear") state.scale = v.scale;
      if (typeof v.includeMine === "boolean") state.includeMine = v.includeMine;
      if (v.visible && typeof v.visible === "object") state.visible = v.visible;
    } catch (e) { /* 무시 */ }
  }

  function loadMine() {
    try {
      var raw = localStorage.getItem(LS_ACTIVE);
      state.mine = raw ? JSON.parse(raw) : null;
    } catch (e) { state.mine = null; }
    updateCustomUi();
  }

  function updateCustomUi() {
    if (els.customInclude) els.customInclude.checked = state.includeMine;
    if (els.customName) els.customName.textContent = state.mine ? (state.mine.name || "내 단기 전략") : "내 단기 전략";
    if (els.customRule) {
      els.customRule.textContent = state.mine
        ? "규칙 — " + ruleText(state.mine)
        : "아직 저장한 내 전략이 없습니다. 아래 내 단기 전략 만들기에서 지표와 기준값을 정하면 표에 함께 나옵니다.";
    }
  }

  /* ------------------------------------------------------------ 데이터 로드 */
  function loadFx() {
    if (fxRows) return Promise.resolve(fxRows);
    return window.BCChart.fetchJson(window.BCChart.dataUrl(FX_PATH))
      .then(function (d) {
        fxRows = (d.weeks || []).map(function (w) { return { t: Date.parse(w.w + "T00:00:00Z") / 1000, x: w.x }; });
        return fxRows;
      })
      .catch(function () { fxRows = []; return fxRows; });
  }

  function fxAt(ts) {
    if (!fxRows || !fxRows.length) return 1312.32;
    var lo = 0, hi = fxRows.length - 1, pick = fxRows[0].x;
    while (lo <= hi) {
      var mid = (lo + hi) >> 1;
      if (fxRows[mid].t <= ts) { pick = fxRows[mid].x; lo = mid + 1; }
      else hi = mid - 1;
    }
    return pick;
  }

  function loadTf(tf) {
    if (cache[tf]) return Promise.resolve(cache[tf]);
    return window.BCChart.fetchJson(window.BCChart.dataUrl(DATA_PATH[tf])).then(function (d) {
      cache[tf] = { meta: d.meta, candles: d.candles, ind: buildIndicators(d.candles) };
      return cache[tf];
    });
  }

  function refresh() {
    if (!cache[state.tf]) return;
    lastData = cache[state.tf];
    range = resolveRange();
    if (range && range.error) {
      if (els.rangeSummary) els.rangeSummary.textContent = range.error;
      return;
    }
    results = [];
    runBacktest();
    renderTfUi();
    syncInputs();
  }

  function renderTfUi() {
    Array.prototype.forEach.call(document.querySelectorAll(".bt-tf-btn"), function (b) {
      var on = b.getAttribute("data-tf") === state.tf;
      b.classList.toggle("is-active", on);
      b.setAttribute("aria-pressed", on ? "true" : "false");
    });
    if (els.tfNote) els.tfNote.textContent = TF_INFO[state.tf].note;
    if (!cache[state.tf]) return;
    var m = cache[state.tf].meta;
    if (els.badge) {
      els.badge.textContent = TF_INFO[state.tf].short + " · " + group(m.count) + "봉 · " + dateOf(Date.parse(m.end) / 1000) + " 기준";
    }
    if (els.lastDate) els.lastDate.textContent = dateOf(Date.parse(m.end) / 1000);
    if (els.etfNote) els.etfNote.hidden = (state.tf === "1d");
  }

  function syncInputs() {
    if (!cache[state.tf]) return;
    var c = cache[state.tf].candles;
    var minD = dateOf(c[0][0]), maxD = dateOf(c[c.length - 1][0]);
    if (els.start) { els.start.min = minD; els.start.max = maxD; }
    if (els.end) { els.end.min = minD; els.end.max = maxD; }
    if (els.start) els.start.value = dateOf(c[range.i0][0]);
    if (els.end) els.end.value = dateOf(c[range.i1][0]);
    if (els.preset) els.preset.value = state.preset;
    if (els.currency) els.currency.value = state.currency;
    if (els.initial) els.initial.value = group(String(Math.round(state.currency === "usd" ? state.initial.usd : state.initial.krw)));
    if (els.fee) els.fee.value = String(state.fee);
    if (els.stop) els.stop.value = String(state.stop);
    Array.prototype.forEach.call(document.querySelectorAll('input[name="btScale"]'), function (r) {
      r.checked = r.value === state.scale;
    });
    if (els.chartSub) {
      els.chartSub.textContent = "초기 자본 " + fmtMoney(state.currency === "usd" ? state.initial.usd : state.initial.krw) + "을 100으로 두고 비교합니다.";
    }
  }

  /* ------------------------------------------------------------ 이벤트 */
  function bind() {
    Array.prototype.forEach.call(document.querySelectorAll(".bt-tf-btn"), function (b) {
      b.addEventListener("click", function () {
        var tf = b.getAttribute("data-tf");
        if (tf === state.tf) return;
        state.tf = tf;
        state.preset = "all";
        state.start = null;
        state.end = null;
        saveSettings();
        if (els.rangeSummary) els.rangeSummary.textContent = "데이터를 불러오는 중입니다.";
        loadTf(tf).then(refresh).catch(fail);
      });
    });

    if (els.preset) {
      els.preset.addEventListener("change", function () {
        state.preset = els.preset.value;
        state.start = null;
        state.end = null;
        saveSettings();
        refresh();
      });
    }
    if (els.start) els.start.addEventListener("change", onDate);
    if (els.end) els.end.addEventListener("change", onDate);
    function onDate() {
      if (!els.start.value || !els.end.value) return;
      if (els.start.value > els.end.value) {
        var t = els.start.value;
        els.start.value = els.end.value;
        els.end.value = t;
      }
      state.start = els.start.value;
      state.end = els.end.value;
      state.preset = "custom";
      els.preset.value = "custom";
      saveSettings();
      refresh();
    }

    if (els.currency) {
      els.currency.addEventListener("change", function () {
        state.currency = els.currency.value;
        saveSettings();
        syncInputs();
        runBacktest();
      });
    }
    if (els.initial) {
      els.initial.addEventListener("change", function () {
        var v = num(els.initial.value, 0);
        if (!(v > 0)) {
          els.initial.value = group(String(state.currency === "usd" ? state.initial.usd : state.initial.krw));
          return;
        }
        if (state.currency === "usd") state.initial.usd = v; else state.initial.krw = v;
        els.initial.value = group(String(Math.round(v)));
        saveSettings();
        runBacktest();
      });
    }
    if (els.fee) {
      els.fee.addEventListener("change", function () {
        state.fee = num(els.fee.value, 0.0005);
        saveSettings();
        refresh();
      });
    }
    if (els.stop) {
      els.stop.addEventListener("change", function () {
        state.stop = num(els.stop.value, 0);
        saveSettings();
        refresh();
      });
    }
    Array.prototype.forEach.call(document.querySelectorAll('input[name="btScale"]'), function (r) {
      r.addEventListener("change", function () {
        if (!r.checked) return;
        state.scale = r.value;
        saveSettings();
        renderChart();
      });
    });
    if (els.customInclude) {
      els.customInclude.addEventListener("change", function () {
        state.includeMine = els.customInclude.checked;
        saveSettings();
        runBacktest();
      });
    }

    /* 카드의 '이 전략 백테스트' → 그 전략만 차트에 남기고 표 행을 강조 */
    Array.prototype.forEach.call(document.querySelectorAll(".st-bt-jump"), function (btn) {
      btn.addEventListener("click", function () {
        focusStrategy(btn.getAttribute("data-strategy"));
        var target = document.getElementById("backtest");
        if (target) {
          try { target.scrollIntoView({ behavior: "smooth", block: "start" }); }
          catch (e) { target.scrollIntoView(); }
        }
      });
    });

    /* strategies.js 가 저장·삭제할 때 */
    window.addEventListener("bc:strategy", function (e) {
      state.mine = e.detail || null;
      state.includeMine = !!state.mine;
      updateCustomUi();
      if (els.customRule && state.mine) els.customRule.textContent = "규칙 — " + ruleText(state.mine);
      if (results.length) runBacktest();
    });
    window.addEventListener("bc:include", function (e) {
      state.includeMine = !!e.detail;
      if (els.customInclude) els.customInclude.checked = state.includeMine;
      saveSettings();
      if (results.length) runBacktest();
    });

    window.BCChart.watch(els.chartBox, function () { renderChart(); });
  }

  function focusStrategy(id) {
    if (!id) return;
    state.visible = {};
    results.forEach(function (r) { state.visible[r.id] = (r.id === id); });
    state.visible["bench"] = true;
    saveSettings();
    renderLegend();
    renderChart();
    var row = document.querySelector('.bt-table tr[data-row="' + id + '"]');
    if (row) {
      row.classList.add("is-flash");
      setTimeout(function () { row.classList.remove("is-flash"); }, 2400);
    }
  }

  function fail(err) {
    if (els.badge) { els.badge.textContent = "데이터 오류"; els.badge.classList.add("badge-down"); }
    if (els.rows) els.rows.innerHTML = '<tr><td colspan="7" class="bt-error">데이터를 불러오지 못했습니다. 잠시 뒤 새로고침해 주세요.</td></tr>';
    if (els.tableNote) els.tableNote.textContent = String(err && err.message ? err.message : err);
  }

  /* ------------------------------------------------------------ 시작 */
  function init() {
    els = {
      badge: $("btDataBadge"), tfNote: $("btTfNote"), preset: $("btPreset"),
      start: $("btStart"), end: $("btEnd"), currency: $("btCurrency"), initial: $("btInitial"),
      fee: $("btFee"), stop: $("btStop"), rangeSummary: $("btRangeSummary"),
      etfNote: $("btEtfNote"), customInclude: $("btCustomInclude"), customName: $("btCustomName"),
      customRule: $("btCustomRule"), kpis: $("btKpis"), legend: $("btLegend"),
      chartBox: $("btChartBox"), chartSub: $("btChartSub"), tip: $("btTip"),
      rows: $("btRows"), tableNote: $("btTableNote"), lastDate: $("btLastDate")
    };
    if (!els.chartBox) return;

    loadSettings();
    loadMine();
    bind();
    renderTfUi();

    Promise.all([loadTf(state.tf), loadFx()])
      .then(function () { refresh(); })
      .catch(fail);
  }

  /* strategies.js / 테스트에서 쓰는 최소 API */
  window.BCBacktest = {
    focus: focusStrategy,
    refresh: function () { if (lastData) refresh(); },
    setStrategy: function (s) {
      state.mine = s || null;
      state.includeMine = !!s;
      updateCustomUi();
      if (results.length) runBacktest();
    },
    state: state,
    results: function () { return results; }
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
