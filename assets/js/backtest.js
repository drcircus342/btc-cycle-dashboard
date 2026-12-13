/* ==========================================================================
   backtest.js — 비트사이클 단기 전략 백테스트 엔진 (strategies.html)
   4대 결합 전략 + 단순 보유 + 내 전략을 실제 봉으로 동시에 돌립니다.

   · 데이터: assets/data/st-1d.json · st-4h.json · st-1h.json
     (Binance BTCUSDT OHLC + 코인베이스 프리미엄 + 김치 프리미엄 + 미국 현물 ETF 순유입)
   · 사이클 국면: assets/data/cycle-metrics.json 의 MVRV Z 일별 값
   · 환율: assets/data/btc-history.json 주간 ECB(구간 시작 환율 고정)
   · 모든 계산은 브라우저에서만. 서버로 아무것도 보내지 않습니다.
   ========================================================================== */
(function () {
  "use strict";

  var PATH = {
    "1d": "assets/data/st-1d.json",
    "4h": "assets/data/st-4h.json",
    "1h": "assets/data/st-1h.json"
  };
  var CYCLE_PATH = "assets/data/cycle-metrics.json";
  var FX_PATH = "assets/data/btc-history.json";
  var LS = "btc.bt.v3";

  var TF = {
    "1d": { label: "일봉", short: "1D", span: "3년", note: "일봉 · 최근 3년" },
    "4h": { label: "4시간봉", short: "4H", span: "1년", note: "4시간봉 · 최근 1년" },
    "1h": { label: "1시간봉", short: "1H", span: "180일", note: "1시간봉 · 최근 180일" }
  };

  var COLOR = {
    bench: "#64748b",
    pullback: "#22c55e",
    squeeze: "#38bdf8",
    flow: "#a78bfa",
    cycle: "#f7931a",
    custom: "#f472b6"
  };

  /* 4대 전략 — 카드의 문구와 같은 규칙을 씁니다. */
  var SPEC = [
    {
      id: "pullback", name: "추세 눌림목 돌파", icon: "🟢", color: COLOR.pullback,
      tf: ["1D", "4H"], rule: "120일선 상승 + 스토캐스틱 과매도 골든크로스 · 1.5ATR 손절 · 2R 익절 · 120선 이탈 청산",
      stop: { type: "atr", mult: 1.5 }, rr: 2
    },
    {
      id: "squeeze", name: "변동성 스퀴즈 돌파", icon: "📦", color: COLOR.squeeze,
      tf: ["1D", "4H"], rule: "볼린저 밴드 폭 하위 25% 수축 + 폭 확장 + 상단 돌파 · 1.5ATR 손절 · 중심선 이탈 익절",
      stop: { type: "atr", mult: 1.5 }, rr: null
    },
    {
      id: "flow", name: "기관 수급 추종", icon: "🏦", color: COLOR.flow,
      tf: ["1D"], rule: "미국 현물 ETF 3일 누적 순유입 + 코인베이스 프리미엄 플러스 동시 충족 · 수급 이탈 시 매도",
      stop: { type: "none" }, rr: null
    },
    {
      id: "cycle", name: "사이클 스윙", icon: "🧭", color: COLOR.cycle,
      tf: ["4H", "1D"], rule: "MVRV Z 2 미만(저평가·중립) + EMA20/60 골든크로스 · Z≥2 절반 익절 · Z≥3 전량 청산",
      stop: { type: "none" }, rr: null
    }
  ];

  var state = {
    tf: "1d",
    preset: "all",
    start: null,
    end: null,
    currency: "krw",
    initial: { krw: 10000000, usd: 10000 },
    fee: 0.0005,
    scale: "linear",
    focus: "pullback",
    visible: {},
    custom: null
  };

  var cache = {};        // tf -> {meta, candles, ind}
  var cycleZ = null;     // {startDay, v}
  var fxRows = null;
  var last = null;
  var range = null;
  var results = [];
  var cardStats = null;
  var els = {};
  var hover = null;

  /* ------------------------------------------------------------ 도우미 */
  function $(id) { return document.getElementById(id); }
  function isNum(v) { return typeof v === "number" && isFinite(v); }
  function clamp(v, a, b) { return v < a ? a : (v > b ? b : v); }
  function esc(s) { return window.BCChart ? window.BCChart.esc(s) : String(s == null ? "" : s); }
  function pad2(n) { return (n < 10 ? "0" : "") + n; }
  function group(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ","); }
  function num(v, d) {
    var n = parseFloat(String(v == null ? "" : v).replace(/,/g, ""));
    return isFinite(n) ? n : d;
  }
  function dateOf(ts) {
    var d = new Date(ts * 1000);
    return d.getUTCFullYear() + "-" + pad2(d.getUTCMonth() + 1) + "-" + pad2(d.getUTCDate());
  }
  function timeOf(ts) {
    var d = new Date((ts + 9 * 3600) * 1000);
    return d.getUTCFullYear() + "-" + pad2(d.getUTCMonth() + 1) + "-" + pad2(d.getUTCDate()) +
      " " + pad2(d.getUTCHours()) + ":" + pad2(d.getUTCMinutes());
  }
  function pct(v, d) {
    if (!isNum(v)) return "—";
    var n = d === undefined ? 1 : d;
    return (v > 0 ? "+" : "") + v.toFixed(n) + "%";
  }
  function money(v) {
    if (!isNum(v)) return "—";
    if (state.currency === "usd") return "$" + group(Math.round(v));
    return "₩" + group(Math.round(v));
  }
  function axisMoney(v) {
    if (state.currency === "usd") {
      if (Math.abs(v) >= 1e6) return "$" + (v / 1e6).toFixed(1) + "M";
      if (Math.abs(v) >= 1e3) return "$" + Math.round(v / 1e3) + "K";
      return "$" + Math.round(v);
    }
    if (Math.abs(v) >= 1e8) return (v / 1e8).toFixed(1) + "억";
    if (Math.abs(v) >= 1e4) return Math.round(v / 1e4) + "만";
    return String(Math.round(v));
  }

  /* ------------------------------------------------------------ 지표 */
  function ema(values, n) {
    var out = new Array(values.length), k = 2 / (n + 1), seed = 0, cnt = 0, prev = null;
    for (var i = 0; i < values.length; i++) {
      out[i] = null;
      var v = values[i];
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

  function sma(values, n) {
    var out = new Array(values.length), q = [], sum = 0;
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

  function atr(high, low, close, n) {
    var out = new Array(close.length), trs = [];
    for (var i = 0; i < close.length; i++) {
      var tr = i === 0 ? high[i] - low[i]
        : Math.max(high[i] - low[i], Math.abs(high[i] - close[i - 1]), Math.abs(low[i] - close[i - 1]));
      trs.push(tr);
      if (i === n - 1) out[i] = trs.reduce(function (a, b) { return a + b; }, 0) / n;
      else if (i >= n) out[i] = (out[i - 1] * (n - 1) + tr) / n;
      else out[i] = null;
    }
    return out;
  }

  function stochastic(high, low, close, n, ks, ds) {
    var raw = new Array(close.length);
    for (var i = 0; i < close.length; i++) {
      raw[i] = null;
      if (i < n - 1) continue;
      var hh = -Infinity, ll = Infinity;
      for (var j = i - n + 1; j <= i; j++) {
        if (high[j] > hh) hh = high[j];
        if (low[j] < ll) ll = low[j];
      }
      raw[i] = hh === ll ? 50 : (close[i] - ll) / (hh - ll) * 100;
    }
    var k = sma(raw, ks);
    return { k: k, d: sma(k, ds) };
  }

  function bollinger(close, n, mult) {
    var mid = sma(close, n);
    var up = new Array(close.length), lo = new Array(close.length), bw = new Array(close.length);
    for (var i = 0; i < close.length; i++) {
      up[i] = null; lo[i] = null; bw[i] = null;
      if (!isNum(mid[i])) continue;
      var m = mid[i], sum = 0;
      for (var j = i - n + 1; j <= i; j++) { var d = close[j] - m; sum += d * d; }
      var sd = Math.sqrt(sum / n);
      up[i] = m + mult * sd;
      lo[i] = m - mult * sd;
      bw[i] = m ? (up[i] - lo[i]) / m : null;
    }
    return { mid: mid, up: up, lo: lo, bw: bw };
  }

  /* 볼린저 밴드 폭이 최근 120봉 안에서 차지하는 백분위(0=가장 좁음) */
  function bandPercentile(bw, win) {
    var out = new Array(bw.length);
    for (var i = 0; i < bw.length; i++) {
      out[i] = null;
      if (!isNum(bw[i])) continue;
      var from = Math.max(0, i - win + 1), cnt = 0, below = 0;
      for (var j = from; j <= i; j++) {
        if (!isNum(bw[j])) continue;
        cnt++;
        if (bw[j] <= bw[i]) below++;
      }
      if (cnt >= 60) out[i] = below / cnt;
    }
    return out;
  }

  /* 미국 현물 ETF 일별 순유입 3일 합계 — 같은 값이 반복되는 봉은 1회로 셉니다. */
  function flow3(flows) {
    var out = new Array(flows.length), hist = [], prev = null;
    for (var i = 0; i < flows.length; i++) {
      var v = flows[i];
      if (isNum(v) && v !== prev) {
        hist.push(v); prev = v;
        if (hist.length > 3) hist.shift();
      }
      out[i] = hist.length >= 3 ? hist[0] + hist[1] + hist[2] : null;
    }
    return out;
  }

  function buildIndicators(candles) {
    var n = candles.length, i;
    var open = new Array(n), high = new Array(n), low = new Array(n), close = new Array(n), vol = new Array(n);
    var cb = new Array(n), kimp = new Array(n), flow = new Array(n), etfCum = new Array(n);
    for (i = 0; i < n; i++) {
      var c = candles[i];
      open[i] = c[1]; high[i] = c[2]; low[i] = c[3]; close[i] = c[4];
      vol[i] = isNum(c[5]) ? c[5] : null;
      cb[i] = isNum(c[6]) ? c[6] : null;
      kimp[i] = isNum(c[7]) ? c[7] : null;
      flow[i] = isNum(c[8]) ? c[8] : null;
      etfCum[i] = isNum(c[9]) ? c[9] : null;
    }
    var e12 = ema(close, 12), e26 = ema(close, 26);
    var macd = new Array(n);
    for (i = 0; i < n; i++) macd[i] = (isNum(e12[i]) && isNum(e26[i])) ? e12[i] - e26[i] : null;
    var st = stochastic(high, low, close, 14, 3, 3);
    var bb = bollinger(close, 20, 2);

    return {
      n: n, open: open, high: high, low: low, close: close, vol: vol,
      ma20: sma(close, 20), ma120: sma(close, 120), ma200: sma(close, 200),
      ema20: ema(close, 20), ema60: ema(close, 60),
      macd: macd, macdSig: ema(macd, 9),
      stochK: st.k, stochD: st.d,
      bbMid: bb.mid, bbUp: bb.up, bbLo: bb.lo, bw: bb.bw, bwPct: bandPercentile(bb.bw, 120),
      atr14: atr(high, low, close, 14),
      etf3: flow3(flow), cbPrem: cb, kimp: kimp, etfCum: etfCum,
      z: null
    };
  }

  function crossesUp(a, b, i) {
    return isNum(a[i]) && isNum(b[i]) && isNum(a[i - 1]) && isNum(b[i - 1]) && a[i - 1] <= b[i - 1] && a[i] > b[i];
  }
  function crossesDown(a, b, i) {
    return isNum(a[i]) && isNum(b[i]) && isNum(a[i - 1]) && isNum(b[i - 1]) && a[i - 1] >= b[i - 1] && a[i] < b[i];
  }

  /* ------------------------------------------------------------ 전략 훅 */
  function cycleZAt(ind, i) {
    if (!cycleZ || !ind.z) return null;
    return ind.z[i];
  }

  function hooksFor(id, ind) {
    if (id === "pullback") {
      return {
        entry: function (i) {
          if (i < 130) return false;
          var ma = ind.ma120;
          if (!isNum(ma[i]) || !isNum(ma[i - 10])) return false;
          if (!(ind.close[i] > ma[i] && ma[i] > ma[i - 10])) return false;
          if (!crossesUp(ind.stochK, ind.stochD, i)) return false;
          for (var j = i - 2; j <= i; j++) if (isNum(ind.stochK[j]) && ind.stochK[j] < 20) return true;
          return false;
        },
        exit: function (i) {
          var ma = ind.ma120;
          return (isNum(ma[i]) && ind.close[i] < ma[i]) ? 1 : 0;
        }
      };
    }
    if (id === "squeeze") {
      return {
        entry: function (i) {
          if (i < 1 || !isNum(ind.bwPct[i]) || !isNum(ind.bbUp[i]) || !isNum(ind.bbUp[i - 1])) return false;
          if (!(ind.bwPct[i] <= 0.25)) return false;
          if (!(isNum(ind.bw[i - 1]) && ind.bw[i] > ind.bw[i - 1])) return false;
          return ind.close[i] > ind.bbUp[i] && ind.close[i - 1] <= ind.bbUp[i - 1];
        },
        exit: function (i) {
          return (isNum(ind.bbMid[i]) && ind.close[i] < ind.bbMid[i]) ? 1 : 0;
        }
      };
    }
    if (id === "flow") {
      return {
        entry: function (i) {
          return isNum(ind.etf3[i]) && isNum(ind.cbPrem[i]) && ind.etf3[i] > 0 && ind.cbPrem[i] > 0;
        },
        exit: function (i) {
          if (isNum(ind.etf3[i]) && ind.etf3[i] < 0) return 1;
          if (isNum(ind.cbPrem[i]) && ind.cbPrem[i] < 0) return 1;
          return 0;
        }
      };
    }
    if (id === "cycle") {
      return {
        entry: function (i) {
          var z = cycleZAt(ind, i);
          if (!isNum(z)) return false;
          return z < 2 && crossesUp(ind.ema20, ind.ema60, i);
        },
        exit: function (i, pos) {
          var z = cycleZAt(ind, i);
          if (isNum(z) && z >= 3) return 1;
          if (isNum(z) && z >= 2 && !pos.scaled) { pos.scaled = true; return 0.5; }
          if (crossesDown(ind.ema20, ind.ema60, i)) return 1;
          return 0;
        }
      };
    }
    return { entry: function () { return false; }, exit: function () { return 0; } };
  }

  /* 내 전략 — 블록 조립 규칙을 같은 훅 형태로 바꿉니다. */
  function customHooks(c, ind) {
    var FILTER = {
      none: function () { return true; },
      ma120up: function (i) {
        var ma = ind.ma120;
        return isNum(ma[i]) && isNum(ma[i - 10]) && ind.close[i] > ma[i] && ma[i] > ma[i - 10];
      },
      ma120above: function (i) {
        return isNum(ind.ma120[i]) && ind.close[i] > ind.ma120[i];
      },
      ema20above60: function (i) {
        return isNum(ind.ema20[i]) && isNum(ind.ema60[i]) && ind.ema20[i] > ind.ema60[i];
      }
    };
    var ENTRY = {
      stoch: function (i) {
        if (!crossesUp(ind.stochK, ind.stochD, i)) return false;
        for (var j = i - 2; j <= i; j++) if (isNum(ind.stochK[j]) && ind.stochK[j] < 20) return true;
        return false;
      },
      squeeze: function (i) {
        if (i < 1 || !isNum(ind.bwPct[i]) || !isNum(ind.bbUp[i]) || !isNum(ind.bbUp[i - 1])) return false;
        return ind.bwPct[i] <= 0.25 && ind.bw[i] > ind.bw[i - 1] &&
          ind.close[i] > ind.bbUp[i] && ind.close[i - 1] <= ind.bbUp[i - 1];
      },
      macd: function (i) { return crossesUp(ind.macd, ind.macdSig, i); },
      cross: function (i) { return crossesUp(ind.ema20, ind.ema60, i); },
      flow: function (i) {
        return isNum(ind.etf3[i]) && isNum(ind.cbPrem[i]) && ind.etf3[i] > 0 && ind.cbPrem[i] > 0;
      }
    };
    var OPPOSITE = {
      stoch: function (i) { return crossesDown(ind.stochK, ind.stochD, i) && isNum(ind.stochK[i]) && ind.stochK[i] > 80; },
      squeeze: function (i) { return isNum(ind.bbMid[i]) && ind.close[i] < ind.bbMid[i]; },
      macd: function (i) { return crossesDown(ind.macd, ind.macdSig, i); },
      cross: function (i) { return crossesDown(ind.ema20, ind.ema60, i); },
      flow: function (i) {
        return (isNum(ind.etf3[i]) && ind.etf3[i] < 0) || (isNum(ind.cbPrem[i]) && ind.cbPrem[i] < 0);
      }
    };
    var f = FILTER[c.filter] || FILTER.none;
    var e = ENTRY[c.entry] || ENTRY.stoch;
    var o = OPPOSITE[c.entry] || OPPOSITE.stoch;

    return {
      entry: function (i) { return f(i) && e(i); },
      exit: function (i, pos) {
        if (o(i)) return 1;
        if (c.exit === "trend" && isNum(ind.ma120[i]) && ind.close[i] < ind.ma120[i]) return 1;
        return 0;
      }
    };
  }

  function stopOf(cfg, ind, i, price) {
    if (!cfg.stop || cfg.stop.type === "none") return { px: 0, risk: 0 };
    var risk;
    if (cfg.stop.type === "atr") {
      var a = isNum(ind.atr14[i - 1]) ? ind.atr14[i - 1] : price * 0.05;
      risk = clamp(a * (cfg.stop.mult || 1.5), price * 0.02, price * 0.15);
    } else {
      risk = price * (cfg.stop.pct || 0.08);
    }
    return { px: price - risk, risk: risk };
  }

  /* ------------------------------------------------------------ 시뮬레이션 */
  function simulate(ind, cfg, hooks, i0, i1, initial) {
    var cash = initial, pos = null, pts = [], trades = [];
    var pendBuy = false, pendSell = 0, held = 0;
    var fee = cfg.fee;

    function closeAll(price, reason, idx) {
      var got = pos.qty * price * (1 - fee);
      pos.proceeds += got;
      cash += got;
      trades.push({
        ret: pos.proceeds / pos.cost - 1,
        r: pos.riskPct > 0 ? (pos.proceeds / pos.cost - 1) / pos.riskPct : null,
        entryIdx: pos.entryIdx, exitIdx: idx, reason: reason
      });
      pos = null;
    }

    for (var i = i0; i <= i1; i++) {
      var op = ind.open[i];

      if (pendBuy && !pos && cash > 0) {
        var qty = cash * (1 - fee) / op;
        var st = stopOf(cfg, ind, i, op);
        pos = {
          qty: qty, cost: cash, proceeds: 0, entryPx: op, entryIdx: i,
          stopPx: st.px, riskPct: st.risk > 0 ? st.risk / op : 0,
          tgtPx: (cfg.rr && st.risk > 0) ? op + st.risk * cfg.rr : 0,
          scaled: false
        };
        cash = 0;
      }
      pendBuy = false;

      if (pendSell > 0 && pos) {
        var frac = Math.min(1, pendSell);
        var sold = pos.qty * frac;
        var got = sold * op * (1 - fee);
        pos.proceeds += got;
        pos.qty -= sold;
        cash += got;
        if (pos.qty * op < initial * 1e-7) {
          trades.push({
            ret: pos.proceeds / pos.cost - 1,
            r: pos.riskPct > 0 ? (pos.proceeds / pos.cost - 1) / pos.riskPct : null,
            entryIdx: pos.entryIdx, exitIdx: i, reason: "signal"
          });
          pos = null;
        }
      }
      pendSell = 0;

      if (pos && pos.stopPx > 0 && ind.low[i] <= pos.stopPx) {
        closeAll(pos.stopPx, "stop", i);
      } else if (pos && pos.tgtPx > 0 && ind.high[i] >= pos.tgtPx) {
        closeAll(pos.tgtPx, "target", i);
      }

      if (pos) held++;
      pts.push(cash + (pos ? pos.qty * ind.close[i] : 0));

      if (i < i1) {
        if (!pos && hooks.entry(i)) pendBuy = true;
        else if (pos) {
          var act = hooks.exit(i, pos);
          if (act) pendSell = act;
        }
      }
    }

    var openPos = null;
    if (pos) {
      openPos = {
        entryIdx: pos.entryIdx,
        unreal: (pos.proceeds + pos.qty * ind.close[i1]) / pos.cost - 1
      };
    }
    return { pts: pts, trades: trades, final: pts[pts.length - 1], open: openPos, held: held };
  }

  function summarize(run, initial, bars) {
    var peak = initial, mdd = 0;
    for (var i = 0; i < run.pts.length; i++) {
      var v = run.pts[i];
      if (v > peak) peak = v;
      if (peak > 0) {
        var dd = (peak - v) / peak;
        if (dd > mdd) mdd = dd;
      }
    }
    var wins = [], losses = [];
    run.trades.forEach(function (t) {
      if (t.ret >= 0) wins.push(t.ret); else losses.push(t.ret);
    });
    var avgW = wins.length ? wins.reduce(function (a, b) { return a + b; }, 0) / wins.length : null;
    var avgL = losses.length ? losses.reduce(function (a, b) { return a + b; }, 0) / losses.length : null;
    var rr = (isNum(avgW) && isNum(avgL) && avgL < 0) ? avgW / Math.abs(avgL) : null;
    return {
      final: run.final, ret: run.final / initial - 1, mdd: mdd,
      trades: run.trades.length, wins: wins.length, losses: losses.length,
      winRate: run.trades.length ? wins.length / run.trades.length : null,
      rr: rr, avgWin: avgW, avgLoss: avgL,
      best: run.trades.length ? Math.max.apply(null, run.trades.map(function (t) { return t.ret; })) : null,
      worst: run.trades.length ? Math.min.apply(null, run.trades.map(function (t) { return t.ret; })) : null,
      open: run.open, exposure: bars ? run.held / bars : null
    };
  }

  function benchRun(ind, i0, i1, initial, fee) {
    var qty = initial * (1 - fee) / ind.open[i0];
    var pts = [];
    for (var i = i0; i <= i1; i++) pts.push(qty * ind.close[i]);
    return { pts: pts, trades: [], final: pts[pts.length - 1], open: null, held: i1 - i0 + 1 };
  }

  function runAll() {
    if (!last || !range) return;
    var ind = last.ind, i0 = range.i0, i1 = range.i1;
    var initial = state.currency === "usd" ? state.initial.usd : state.initial.krw;
    var cfgBase = { fee: state.fee };

    results = [];

    var b = benchRun(ind, i0, i1, initial, state.fee);
    results.push({
      id: "bench", name: "단순 보유", short: "보유", icon: "💎", color: COLOR.bench,
      rule: "첫 봉 시가 매수 후 마지막 봉까지 보유", bench: true,
      pts: b.pts, m: summarize(b, initial, i1 - i0 + 1)
    });

    SPEC.forEach(function (sp) {
      var hooks = hooksFor(sp.id, ind);
      var cfg = { fee: state.fee, stop: sp.stop, rr: sp.rr };
      var run = simulate(ind, cfg, hooks, i0, i1, initial);
      results.push({
        id: sp.id, name: sp.name, short: sp.name, icon: sp.icon, color: sp.color,
        rule: sp.rule, bench: false, pts: run.pts, m: summarize(run, initial, i1 - i0 + 1)
      });
    });

    if (state.custom) {
      var ch = customHooks(state.custom, ind);
      var cstop = customStop(state.custom);
      var ccfg = { fee: state.fee, stop: cstop, rr: state.custom.exit === "rr3" ? 3 : (state.custom.exit === "rr2" ? 2 : null) };
      var crun = simulate(ind, ccfg, ch, i0, i1, initial);
      results.push({
        id: "custom", name: state.custom.name || "내 전략", short: state.custom.name || "내 전략",
        icon: "🧩", color: COLOR.custom, rule: customRuleText(state.custom),
        bench: false, mine: true, pts: crun.pts, m: summarize(crun, initial, i1 - i0 + 1)
      });
    }

    results.forEach(function (r) {
      if (state.visible[r.id] === undefined) state.visible[r.id] = true;
    });

    renderAll();
  }

  function customStop(c) {
    if (c.stop === "atr") return { type: "atr", mult: 1.5 };
    if (c.stop === "pct5") return { type: "pct", pct: 0.05 };
    if (c.stop === "pct8") return { type: "pct", pct: 0.08 };
    return { type: "none" };
  }

  var CUSTOM_TEXT = {
    filter: { none: "필터 없음", ma120up: "120선 상승", ma120above: "120선 위", ema20above60: "EMA20>60" },
    entry: { stoch: "스토캐스틱 과매도 반등", squeeze: "볼린저 스퀴즈 돌파", macd: "MACD 골든크로스", cross: "EMA20/60 골든크로스", flow: "ETF+CB 동시 양전환" },
    stop: { atr: "1.5ATR 손절", pct5: "-5% 손절", pct8: "-8% 손절", none: "손절 없음" },
    exit: { rr2: "2R 익절", rr3: "3R 익절", trend: "120선 이탈까지", signal: "반대 신호까지" }
  };
  function customRuleText(c) {
    return (CUSTOM_TEXT.filter[c.filter] || "") + " → " + (CUSTOM_TEXT.entry[c.entry] || "") +
      " · " + (CUSTOM_TEXT.stop[c.stop] || "") + " · " + (CUSTOM_TEXT.exit[c.exit] || "");
  }

  /* ------------------------------------------------------------ 기간 */
  function resolveRange() {
    var d = cache[state.tf];
    if (!d) return null;
    var c = d.candles, n = c.length;
    if (state.preset === "custom" && state.start && state.end) {
      var st = Math.floor(Date.parse(state.start + "T00:00:00Z") / 1000);
      var en = Math.floor(Date.parse(state.end + "T23:59:59Z") / 1000);
      var i0 = -1, i1 = -1, k;
      for (k = 0; k < n; k++) { if (c[k][0] >= st) { i0 = k; break; } }
      for (k = n - 1; k >= 0; k--) { if (c[k][0] <= en) { i1 = k; break; } }
      if (i0 < 0 || i1 < 0 || i1 - i0 < 5) return { error: "선택한 기간에 봉이 6개 미만입니다. 기간을 넓혀 주세요." };
      return { i0: i0, i1: i1 };
    }
    if (state.preset === "all" || state.preset === "custom") return { i0: 0, i1: n - 1 };
    var days = parseInt(state.preset, 10);
    if (!(days > 0)) return { i0: 0, i1: n - 1 };
    var from = c[n - 1][0] - days * 86400, i0b = 0;
    for (var m = 0; m < n; m++) { if (c[m][0] >= from) { i0b = m; break; } }
    if (n - i0b < 6) i0b = Math.max(0, n - 6);
    return { i0: i0b, i1: n - 1 };
  }

  /* ------------------------------------------------------------ 렌더 */
  function renderAll() {
    renderFocus();
    renderLegend();
    renderKpis();
    renderChart();
    renderCards();
    renderRangeNote();
  }

  function renderLegend() {
    var box = els.legend;
    if (!box) return;
    box.innerHTML = results.map(function (r) {
      var on = state.visible[r.id] !== false;
      return '<button type="button" class="sx-chip is-mini' + (on ? " is-on" : "") + '" data-vis="' + r.id + '"' +
        ' aria-pressed="' + (on ? "true" : "false") + '" style="--c:' + r.color + '">' +
        '<i></i><span>' + esc(r.bench ? "단순 보유" : r.short) + "</span></button>";
    }).join("");
    Array.prototype.forEach.call(box.querySelectorAll("[data-vis]"), function (btn) {
      btn.addEventListener("click", function () {
        var id = btn.getAttribute("data-vis");
        state.visible[id] = state.visible[id] === false;
        save();
        renderLegend();
        renderChart();
      });
    });
  }

  function focused() {
    return results.filter(function (r) { return r.id === state.focus; })[0] || results[1] || results[0];
  }

  function renderFocus() {
    var box = els.focus;
    if (!box) return;
    box.innerHTML = results.map(function (r) {
      var on = r.id === state.focus;
      var ret = r.bench ? "기준" : pct(r.m.ret * 100);
      return '<button type="button" class="sx-chip' + (on ? " is-on" : "") + '" data-focus="' + r.id + '"' +
        ' aria-pressed="' + (on ? "true" : "false") + '" style="--c:' + r.color + '">' +
        '<i></i><span>' + esc(r.icon + " " + (r.bench ? "단순 보유" : r.short)) + "</span><b>" + esc(ret) + "</b></button>";
    }).join("");
    Array.prototype.forEach.call(box.querySelectorAll("[data-focus]"), function (btn) {
      btn.addEventListener("click", function () { setFocus(btn.getAttribute("data-focus")); });
    });
  }

  function setFocus(id) {
    state.focus = id;
    save();
    renderFocus();
    renderKpis();
    renderChart();
    renderCards();
    var row = document.querySelector('.sx-perf[data-perf="' + id + '"]');
    if (row) {
      row.classList.add("is-flash");
      setTimeout(function () { row.classList.remove("is-flash"); }, 1600);
    }
  }

  function renderKpis() {
    var box = els.kpis;
    if (!box) return;
    var r = focused();
    if (!r) return;
    var m = r.m;
    var up = m.ret >= 0;
    var wrn = isNum(m.winRate) ? Math.round(m.winRate * 100) : null;
    var rr = isNum(m.rr) ? m.rr : null;
    if (r.bench) { box.innerHTML = benchKpis(r); if (els.summary) els.summary.innerHTML = summaryLine(r, results[0]); return; }

    var html = "";
    html += '<div class="sx-kpi sx-kpi-main ' + (up ? "is-up" : "is-down") + '">' +
      '<span class="k">총 수익률</span><b class="v">' + esc(pct(m.ret * 100)) + "</b>" +
      '<span class="s">' + esc(money(m.final)) + "</span>" +
      '<div class="sx-kpi-spark">' + spark(r.pts, r.color) + "</div></div>";

    html += '<div class="sx-kpi"><span class="k">최대 낙폭 MDD</span><b class="v down">-' +
      (m.mdd * 100).toFixed(1) + "%</b>" +
      '<div class="sx-meter"><i style="width:' + clamp(m.mdd * 100 / 70 * 100, 2, 100).toFixed(1) + '%"></i></div>' +
      '<span class="s">고점 대비 가장 깊은 하락</span></div>';

    html += '<div class="sx-kpi"><span class="k">손익비 (평균 익절 ÷ 손실)</span>' +
      '<b class="v">' + (rr ? "1 : " + rr.toFixed(2) : "—") + "</b>" +
      '<div class="sx-rr"><span class="loss" style="flex:' + 1 + '">1</span><span class="gain" style="flex:' +
      (rr ? clamp(rr, 0.2, 5).toFixed(2) : 1) + '">' + (rr ? rr.toFixed(2) : "—") + "</span></div>" +
      '<span class="s">' + ((isNum(m.avgWin) && isNum(m.avgLoss)) ? "평균 +" + (m.avgWin * 100).toFixed(1) + "% / " + (m.avgLoss * 100).toFixed(1) + "%" : "완료된 매매 없음") + "</span></div>";

    html += '<div class="sx-kpi"><span class="k">승률</span><b class="v">' + (wrn === null ? "—" : wrn + "%") + "</b>" +
      '<div class="sx-meter is-up"><i style="width:' + (wrn === null ? 0 : clamp(wrn, 1, 100)) + '%"></i></div>' +
      '<span class="s">' + esc(m.trades + "번 중 " + m.wins + "번 익절") + " · " +
      (m.open ? "보유 중" : "청산 완료") + "</span></div>";

    box.innerHTML = html;

    if (els.summary) {
      els.summary.innerHTML = summaryLine(r, results[0]);
    }
  }

  function benchKpis(r) {
    var m = r.m;
    return '<div class="sx-kpi sx-kpi-main ' + (m.ret >= 0 ? "is-up" : "is-down") + '">' +
      '<span class="k">총 수익률 (사고 팔지 않음)</span><b class="v">' + esc(pct(m.ret * 100)) + "</b>" +
      '<span class="s">' + esc(money(m.final)) + "</span>" +
      '<div class="sx-kpi-spark">' + spark(r.pts, r.color) + "</div></div>" +
      '<div class="sx-kpi"><span class="k">최대 낙폭 MDD</span><b class="v down">-' + (m.mdd * 100).toFixed(1) + "%</b>" +
      '<div class="sx-meter"><i style="width:' + clamp(m.mdd * 100 / 70 * 100, 2, 100).toFixed(1) + '%"></i></div>' +
      '<span class="s">고점 대비 가장 깊은 하락</span></div>' +
      '<div class="sx-kpi"><span class="k">손익비</span><b class="v">—</b>' +
      '<span class="s">매매를 하지 않으니 해당 없음</span></div>' +
      '<div class="sx-kpi"><span class="k">승률</span><b class="v">—</b>' +
      '<span class="s">전략들이 이 보유를 이겼는지 비교해 보세요</span></div>';
  }

  function spark(pts, color) {
    if (!pts || pts.length < 2) return "";
    var W = 120, H = 34, min = Infinity, max = -Infinity;
    for (var i = 0; i < pts.length; i++) { if (pts[i] < min) min = pts[i]; if (pts[i] > max) max = pts[i]; }
    if (!(max > min)) return "";
    var d = "", step = Math.max(1, Math.ceil(pts.length / 90));
    for (var k = 0; k < pts.length; k += step) {
      var x = (W - 2) * k / (pts.length - 1) + 1;
      var y = H - 2 - (pts[k] - min) / (max - min) * (H - 4);
      d += (k === 0 ? "M" : " L") + x.toFixed(1) + " " + y.toFixed(1);
    }
    return '<svg viewBox="0 0 ' + W + " " + H + '" preserveAspectRatio="none" aria-hidden="true">' +
      '<path d="' + d + '" fill="none" stroke="' + color + '" stroke-width="2" stroke-linejoin="round"/></svg>';
  }

  function summaryLine(r, bench) {
    var m = r.m;
    if (r.bench) {
      return '<b>그냥 사서 들고 있었습니다</b> — 같은 기간 <b>' + esc(pct(m.ret * 100)) +
        '</b>, 최대 낙폭 <b>-' + (m.mdd * 100).toFixed(1) + '%</b>. 전략들이 이 선을 넘었는지 보세요.';
    }
    if (!m.trades && !m.open) {
      return '<b>이 구간엔 신호가 없었습니다.</b> 기간을 넓히거나 타임프레임을 바꿔 보세요.';
    }
    var wr = isNum(m.winRate) ? Math.round(m.winRate * 100) : null;
    var rr = isNum(m.rr) ? m.rr.toFixed(1) : null;
    var head = [];
    if (wr !== null) head.push("승률 " + wr + "%");
    if (rr) head.push("손익비 " + rr + "배");
    head.push(m.trades + "번 매매");

    var tail;
    var bret = bench && bench.m ? bench.m.ret : null;
    var diff = isNum(bret) ? m.ret - bret : null;
    if (m.ret > 0) {
      if (isNum(diff) && diff > 0) tail = "같은 기간 단순 보유(" + pct(bret * 100) + ")보다 <b>" + pct(diff * 100) + "</b> 앞섰습니다.";
      else tail = "수익은 냈지만 같은 기간 단순 보유(" + pct(bret * 100) + ")보다는 뒤졌습니다.";
    } else {
      tail = "이 구간은 손실 구간입니다. 손절이 없으면 낙폭이 더 커집니다.";
    }
    if (rr && Number(rr) >= 1.8 && wr !== null && wr < 50) {
      tail += " 절반은 틀려도 이길 때 " + rr + "배를 가져가는 구조입니다.";
    }
    return '<b>' + esc(head.join(" · ")) + "</b> — " + tail;
  }

  function renderRangeNote() {
    if (!els.rangeNote || !range) return;
    var d = cache[state.tf];
    els.rangeNote.textContent = dateOf(d.candles[range.i0][0]) + " ~ " + dateOf(d.candles[range.i1][0]) +
      " · " + group(range.i1 - range.i0 + 1) + "봉 · 수수료 편도 " +
      (state.fee * 100).toFixed(2).replace(/\.?0+$/, "") + "%";
  }

  /* ------------------------------------------------------------ 차트 */
  function renderChart() {
    var box = els.chart;
    if (!box || !results.length || !range) return;
    var W = Math.max(300, Math.round(box.clientWidth || 900));
    var H = W < 560 ? 280 : 360;
    var pad = { l: W < 560 ? 46 : 62, r: 12, t: 12, b: 26 };
    var pw = W - pad.l - pad.r, ph = H - pad.t - pad.b;

    var series = results.filter(function (r) { return state.visible[r.id] !== false; });
    if (!series.length) {
      box.innerHTML = '<div class="sx-chart-empty">표시할 전략 칩을 하나 이상 켜 주세요.</div>';
      return;
    }

    var base = results[0].pts[0];
    var all = [];
    series.forEach(function (r) { r.pts.forEach(function (v) { all.push(v / base * 100); }); });
    var min = Math.min.apply(null, all), max = Math.max.apply(null, all);
    if (!isFinite(min) || !isFinite(max)) { min = 90; max = 110; }
    var isLog = state.scale === "log";
    function T(v) { return isLog ? Math.log(Math.max(v, 1e-6)) : v; }
    var tMin = T(Math.max(min * 0.98, 1e-6)), tMax = T(max * 1.02);
    if (tMax - tMin < 1e-6) { tMin -= 1; tMax += 1; }

    var n = range.i1 - range.i0 + 1;
    function X(k) { return pad.l + (n === 1 ? pw / 2 : pw * k / (n - 1)); }
    function Y(v) { return pad.t + ph - (T(v) - tMin) / (tMax - tMin) * ph; }

    var ticks = isLog ? logTicks(min * 0.98, max * 1.02) : linTicks(min * 0.98, max * 1.02);
    if (!ticks.length) ticks = [min, max];

    var svg = '<svg viewBox="0 0 ' + W + " " + H + '" width="100%" height="' + H + '" role="img" aria-label="전략별 자산 곡선">';
    ticks.forEach(function (tv) {
      var y = Y(tv);
      if (y < pad.t - 2 || y > pad.t + ph + 2) return;
      svg += '<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) + '" stroke="#1b2436"/>';
      svg += '<text x="' + (pad.l - 8) + '" y="' + (y + 4).toFixed(1) + '" text-anchor="end" font-size="11" fill="#7b8aa3">' + tv.toFixed(0) + "</text>";
    });

    var xTicks = W < 560 ? 3 : 5;
    for (var t = 0; t <= xTicks; t++) {
      var kk = Math.round((n - 1) * t / xTicks);
      var x = X(kk);
      var ts = cache[state.tf].candles[range.i0 + kk][0];
      var anchor = t === 0 ? "start" : (t === xTicks ? "end" : "middle");
      var lab = state.tf === "1h" ? dateOf(ts).slice(2) : dateOf(ts).slice(0, 7).replace("-", ".");
      svg += '<text x="' + x.toFixed(1) + '" y="' + (H - 8) + '" text-anchor="' + anchor + '" font-size="11" fill="#7b8aa3">' + esc(lab) + "</text>";
    }

    if (!isLog && 100 >= min * 0.98 && 100 <= max * 1.02) {
      var y100 = Y(100);
      svg += '<line x1="' + pad.l + '" y1="' + y100.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y100.toFixed(1) + '" stroke="#2c3d5a" stroke-dasharray="4 4"/>';
    }

    var step = Math.max(1, Math.ceil(n / (W < 560 ? 420 : 1000)));
    series.forEach(function (r) {
      var isFocus = r.id === state.focus;
      var d = "", started = false;
      for (var k = 0; k < n; k += step) {
        var v = r.pts[k] / base * 100;
        d += (started ? " L" : "M") + X(k).toFixed(1) + " " + clamp(Y(v), pad.t, pad.t + ph).toFixed(1);
        started = true;
      }
      d += " L" + X(n - 1).toFixed(1) + " " + clamp(Y(r.pts[n - 1] / base * 100), pad.t, pad.t + ph).toFixed(1);
      svg += '<path d="' + d + '" fill="none" stroke="' + r.color + '" stroke-width="' +
        (isFocus ? 2.6 : 1.5) + '" opacity="' + (isFocus ? 1 : 0.55) + '"' +
        (r.bench ? ' stroke-dasharray="5 4"' : "") + ' stroke-linejoin="round" stroke-linecap="round"/>';
    });

    svg += '<line id="sxCross" x1="0" y1="' + pad.t + '" x2="0" y2="' + (pad.t + ph) + '" stroke="#5a6f8f" opacity="0"/>';
    svg += '<g id="sxDots"></g>';
    svg += '<rect id="sxOverlay" x="' + pad.l + '" y="' + pad.t + '" width="' + pw + '" height="' + ph + '" fill="transparent" style="cursor:crosshair"/>';
    svg += "</svg>";
    box.innerHTML = svg;

    var svgEl = box.querySelector("svg");
    var overlay = box.querySelector("#sxOverlay");
    var cross = box.querySelector("#sxCross");
    var dots = box.querySelector("#sxDots");

    function hide() {
      if (els.tip) els.tip.hidden = true;
      if (cross) cross.setAttribute("opacity", "0");
      if (dots) dots.innerHTML = "";
      hover = null;
    }

    function show(clientX) {
      var rect = svgEl.getBoundingClientRect();
      var x = (clientX - rect.left) / rect.width * W;
      var k = clamp(Math.round((x - pad.l) / pw * (n - 1)), 0, n - 1);
      var px = X(k);
      hover = k;
      cross.setAttribute("x1", px.toFixed(1)); cross.setAttribute("x2", px.toFixed(1));
      cross.setAttribute("opacity", "0.6");
      var dotHtml = "";
      series.forEach(function (r) {
        dotHtml += '<circle cx="' + px.toFixed(1) + '" cy="' + clamp(Y(r.pts[k] / base * 100), pad.t, pad.t + ph).toFixed(1) +
          '" r="' + (r.id === state.focus ? 3.4 : 2.4) + '" fill="' + r.color + '"/>';
      });
      dots.innerHTML = dotHtml;

      var ts = cache[state.tf].candles[range.i0 + k][0];
      var sorted = series.slice().sort(function (a, b) { return b.pts[k] - a.pts[k]; });
      var html = "<strong>" + esc(state.tf === "1d" ? dateOf(ts) : timeOf(ts)) + "</strong>";
      sorted.forEach(function (r) {
        html += '<div class="sx-tip-row"><i style="background:' + r.color + '"></i><em>' +
          esc((r.bench ? "단순 보유" : r.short)) + "</em><b>" + esc(money(r.pts[k])) +
          ' <span class="' + (r.pts[k] >= base ? "up" : "down") + '">' + esc(pct((r.pts[k] / base - 1) * 100)) + "</span></b></div>";
      });
      if (els.tip) {
        els.tip.innerHTML = html;
        els.tip.hidden = false;
        var left = px / W * rect.width + 12;
        if (left > rect.width - 200) left = Math.max(4, px / W * rect.width - 208);
        els.tip.style.left = left + "px";
        els.tip.style.top = "4px";
      }
    }

    overlay.addEventListener("pointermove", function (e) { show(e.clientX); });
    overlay.addEventListener("pointerdown", function (e) { show(e.clientX); });
    overlay.addEventListener("pointerleave", hide);
  }

  function linTicks(min, max) {
    var span = max - min;
    if (!(span > 0)) return [min];
    var raw = span / 5;
    var mag = Math.pow(10, Math.floor(Math.log(raw) / Math.LN10));
    var norm = raw / mag;
    var mult = norm <= 1 ? 1 : norm <= 2 ? 2 : norm <= 2.5 ? 2.5 : norm <= 5 ? 5 : 10;
    var step = mult * mag, out = [];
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

  /* ------------------------------------------------------------ 성과 카드 */
  function renderCards() {
    var box = els.cards;
    if (!box || !results.length) return;
    var best = results.filter(function (r) { return !r.bench; })
      .reduce(function (a, r) { return (!a || r.m.ret > a.m.ret) ? r : a; }, null);
    var maxAbs = 0.01;
    results.forEach(function (r) { maxAbs = Math.max(maxAbs, Math.abs(r.m.ret)); });

    box.innerHTML = results.map(function (r) {
      var m = r.m, on = r.id === state.focus;
      var wrn = isNum(m.winRate) ? Math.round(m.winRate * 100) : null;
      var rr = isNum(m.rr) ? m.rr.toFixed(2) : "—";
      var w = clamp(Math.abs(m.ret) / maxAbs * 100, 1, 100);
      return '<button type="button" class="sx-perf' + (on ? " is-on" : "") + (r.bench ? " is-bench" : "") +
        (r.id === best.id ? " is-best" : "") + '" data-perf="' + r.id + '" style="--c:' + r.color + '">' +
        '<span class="sx-perf-top"><i></i><em>' + esc(r.icon + " " + (r.bench ? "단순 보유" : r.short)) + "</em>" +
        (r.id === best.id ? '<span class="sx-best">최고</span>' : "") + "</span>" +
        '<span class="sx-perf-ret ' + (m.ret >= 0 ? "up" : "down") + '">' + esc(pct(m.ret * 100)) + "</span>" +
        '<span class="sx-perf-bar"><i class="' + (m.ret >= 0 ? "up" : "down") + '" style="width:' + w.toFixed(1) + '%"></i></span>' +
        '<span class="sx-perf-meta"><span>MDD <b>-' + (m.mdd * 100).toFixed(1) + "%</b></span>" +
        "<span>승률 <b>" + (wrn === null ? "—" : wrn + "%") + "</b></span>" +
        "<span>손익비 <b>" + rr + "</b></span>" +
        "<span>매매 <b>" + m.trades + "회</b></span></span>" +
        "</button>";
    }).join("");

    Array.prototype.forEach.call(box.querySelectorAll("[data-perf]"), function (btn) {
      btn.addEventListener("click", function () { setFocus(btn.getAttribute("data-perf")); });
    });
  }

  /* ------------------------------------------------------------ 저장 */
  function save() {
    try {
      localStorage.setItem(LS, JSON.stringify({
        tf: state.tf, preset: state.preset, start: state.start, end: state.end,
        currency: state.currency, initial: state.initial, fee: state.fee,
        scale: state.scale, focus: state.focus, visible: state.visible, custom: state.custom
      }));
    } catch (e) { /* 무시 */ }
  }
  function load() {
    try {
      var raw = localStorage.getItem(LS);
      if (!raw) return;
      var v = JSON.parse(raw);
      if (v.tf && PATH[v.tf]) state.tf = v.tf;
      if (v.preset) state.preset = String(v.preset);
      state.start = v.start || null;
      state.end = v.end || null;
      if (v.currency === "usd" || v.currency === "krw") state.currency = v.currency;
      if (v.initial) {
        state.initial.krw = num(v.initial.krw, 10000000);
        state.initial.usd = num(v.initial.usd, 10000);
      }
      if (isNum(v.fee)) state.fee = v.fee;
      if (v.scale === "log" || v.scale === "linear") state.scale = v.scale;
      if (typeof v.focus === "string") state.focus = v.focus;
      if (v.visible && typeof v.visible === "object") state.visible = v.visible;
      if (v.custom && v.custom.entry) state.custom = v.custom;
    } catch (e) { /* 무시 */ }
  }

  /* ------------------------------------------------------------ 데이터 */
  function loadJson(path) {
    return window.BCChart.fetchJson(window.BCChart.dataUrl(path));
  }

  function loadTf(tf) {
    if (cache[tf]) return Promise.resolve(cache[tf]);
    return loadJson(PATH[tf]).then(function (d) {
      cache[tf] = { meta: d.meta, candles: d.candles, ind: buildIndicators(d.candles) };
      return cache[tf];
    });
  }

  function loadCycle() {
    if (cycleZ) return Promise.resolve(cycleZ);
    return loadJson(CYCLE_PATH).then(function (d) {
      var start = d.zDaily.start, v = d.zDaily.v;
      var day = Math.floor(Date.parse(start + "T00:00:00Z") / 86400000);
      cycleZ = { day: day, v: v };
      return cycleZ;
    }).catch(function () { cycleZ = { day: 0, v: [] }; return cycleZ; });
  }

  function attachCycle(ind, candles) {
    var z = new Array(candles.length);
    for (var i = 0; i < candles.length; i++) {
      var day = Math.floor(candles[i][0] / 86400);
      var k = day - cycleZ.day;
      z[i] = (k >= 0 && k < cycleZ.v.length) ? cycleZ.v[k] : null;
    }
    ind.z = z;
  }

  function loadFx() {
    if (fxRows) return Promise.resolve(fxRows);
    return loadJson(FX_PATH).then(function (d) {
      fxRows = (d.weeks || []).map(function (w) {
        return { t: Date.parse(w.w + "T00:00:00Z") / 1000, x: w.x };
      });
      return fxRows;
    }).catch(function () { fxRows = []; return fxRows; });
  }

  /* ------------------------------------------------------------ UI 동기화 */
  function refresh() {
    if (!cache[state.tf]) return;
    last = cache[state.tf];
    if (cycleZ && !last.ind.z) attachCycle(last.ind, last.candles);
    range = resolveRange();
    if (range && range.error) {
      if (els.rangeNote) els.rangeNote.textContent = range.error;
      return;
    }
    runAll();
    renderTfUi();
    syncInputs();
  }

  function renderTfUi() {
    Array.prototype.forEach.call(document.querySelectorAll("[data-tf]"), function (b) {
      var on = b.getAttribute("data-tf") === state.tf;
      b.classList.toggle("is-active", on);
      b.setAttribute("aria-pressed", on ? "true" : "false");
      var span = b.querySelector("[data-span]");
      if (span) span.textContent = TF[b.getAttribute("data-tf")].span;
    });
    if (els.badge && cache[state.tf]) {
      var m = cache[state.tf].meta;
      els.badge.textContent = TF[state.tf].short + " · " + group(m.count) + "봉 · " + dateOf(Date.parse(m.end) / 1000) + " 기준";
    }
    if (cache[state.tf]) {
      var lastDay = dateOf(Date.parse(cache[state.tf].meta.end) / 1000);
      if (els.lastDate) els.lastDate.textContent = lastDay;
      Array.prototype.forEach.call(document.querySelectorAll("[data-last-date]"), function (el) {
        el.textContent = lastDay;
      });
    }
  }

  function syncInputs() {
    if (!cache[state.tf] || !range) return;
    var c = cache[state.tf].candles;
    if (els.start) { els.start.min = dateOf(c[0][0]); els.start.max = dateOf(c[c.length - 1][0]); els.start.value = dateOf(c[range.i0][0]); }
    if (els.end) { els.end.min = dateOf(c[0][0]); els.end.max = dateOf(c[c.length - 1][0]); els.end.value = dateOf(c[range.i1][0]); }
    if (els.preset) els.preset.value = state.preset;
    if (els.dates) els.dates.hidden = state.preset !== "custom";
    if (els.fee) els.fee.value = String(state.fee);
    if (els.initial) els.initial.value = group(String(Math.round(state.currency === "usd" ? state.initial.usd : state.initial.krw)));
    if (els.currency) els.currency.value = state.currency;
    Array.prototype.forEach.call(document.querySelectorAll('input[name="sxScale"]'), function (r) {
      r.checked = r.value === state.scale;
    });
    if (els.custom) els.custom.hidden = !state.custom;
    if (els.customName && state.custom) els.customName.textContent = state.custom.name || "내 전략";
    if (els.customRule && state.custom) els.customRule.textContent = customRuleText(state.custom);
  }

  /* ------------------------------------------------------------ 이벤트 */
  function bind() {
    Array.prototype.forEach.call(document.querySelectorAll(".sx-tf[data-tf]"), function (b) {
      b.addEventListener("click", function () {
        var tf = b.getAttribute("data-tf");
        if (tf === state.tf) return;
        state.tf = tf;
        state.preset = "all";
        state.start = null;
        state.end = null;
        save();
        if (els.rangeNote) els.rangeNote.textContent = "데이터를 불러오는 중입니다.";
        loadTf(tf).then(function () { refresh(); }).catch(fail);
      });
    });

    if (els.preset) {
      els.preset.addEventListener("change", function () {
        state.preset = els.preset.value;
        save();
        if (els.dates) els.dates.hidden = state.preset !== "custom";
        refresh();
      });
    }
    function onDate() {
      if (!els.start || !els.end || !els.start.value || !els.end.value) return;
      if (els.start.value > els.end.value) {
        var t = els.start.value; els.start.value = els.end.value; els.end.value = t;
      }
      state.start = els.start.value;
      state.end = els.end.value;
      state.preset = "custom";
      if (els.preset) els.preset.value = "custom";
      save();
      refresh();
    }
    if (els.start) els.start.addEventListener("change", onDate);
    if (els.end) els.end.addEventListener("change", onDate);

    if (els.fee) {
      els.fee.addEventListener("change", function () {
        state.fee = num(els.fee.value, 0.0005);
        save();
        refresh();
      });
    }
    if (els.currency) {
      els.currency.addEventListener("change", function () {
        state.currency = els.currency.value;
        save();
        syncInputs();
        runAll();
      });
    }
    if (els.initial) {
      els.initial.addEventListener("change", function () {
        var v = num(els.initial.value, 0);
        if (!(v > 0)) {
          els.initial.value = group(String(Math.round(state.currency === "usd" ? state.initial.usd : state.initial.krw)));
          return;
        }
        if (state.currency === "usd") state.initial.usd = v; else state.initial.krw = v;
        els.initial.value = group(String(Math.round(v)));
        save();
        runAll();
      });
    }
    Array.prototype.forEach.call(document.querySelectorAll('input[name="sxScale"]'), function (r) {
      r.addEventListener("change", function () {
        if (!r.checked) return;
        state.scale = r.value;
        save();
        renderChart();
      });
    });

    /* 전략 카드 · '이 전략 백테스트' → 해당 전략만 남기고 강조 */
    Array.prototype.forEach.call(document.querySelectorAll("[data-go]"), function (btn) {
      btn.addEventListener("click", function (e) {
        e.preventDefault();
        e.stopPropagation();
        goStrategy(btn.getAttribute("data-go"));
      });
    });
    Array.prototype.forEach.call(document.querySelectorAll(".sx-card[data-strat]"), function (card) {
      card.addEventListener("click", function (e) {
        if (e.target.closest && e.target.closest("button, a, select, input")) return;
        goStrategy(card.getAttribute("data-strat"));
      });
      card.addEventListener("keydown", function (e) {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          goStrategy(card.getAttribute("data-strat"));
        }
      });
    });

    window.addEventListener("bc:custom", function (e) {
      state.custom = e.detail || null;
      save();
      syncInputs();
      if (state.custom) state.focus = "custom";
      if (results.length) { runAll(); renderFocus(); }
    });

    window.BCChart.watch(els.chart, function () { renderChart(); });
  }

  function goStrategy(id) {
    if (!id) return;
    state.focus = id;
    results.forEach(function (r) { state.visible[r.id] = (r.id === id || r.id === "bench"); });
    save();
    renderFocus();
    renderLegend();
    renderKpis();
    renderChart();
    renderCards();
    var target = document.getElementById("backtest");
    if (target) {
      try { target.scrollIntoView({ behavior: "smooth", block: "start" }); }
      catch (e) { target.scrollIntoView(); }
    }
  }

  function fail(err) {
    if (els.badge) { els.badge.textContent = "데이터 오류"; els.badge.classList.add("badge-down"); }
    if (els.cards) els.cards.innerHTML = '<p class="sx-error">데이터를 불러오지 못했습니다. 잠시 뒤 새로고침해 주세요.</p>';
    if (els.rangeNote) els.rangeNote.textContent = String(err && err.message ? err.message : err);
  }

  /* ------------------------------------------------------------ 카드 지표 (1D 3년 고정) */
  function computeCardStats() {
    var d = cache["1d"];
    if (!d) return null;
    var ind = d.ind, i0 = 0, i1 = ind.n - 1, initial = 10000000;
    var out = {};
    SPEC.forEach(function (sp) {
      var run = simulate(ind, { fee: 0.0005, stop: sp.stop, rr: sp.rr }, hooksFor(sp.id, ind), i0, i1, initial);
      out[sp.id] = summarize(run, initial, i1 - i0 + 1);
    });
    return out;
  }

  function publishCardStats() {
    cardStats = computeCardStats();
    if (!cardStats) return;
    window.dispatchEvent(new CustomEvent("bc:cardstats", { detail: { tf: "1D", span: "3년", stats: cardStats } }));
  }

  /* ------------------------------------------------------------ 시작 */
  function init() {
    els = {
      badge: $("btDataBadge"), preset: $("btPreset"), start: $("btStart"), end: $("btEnd"),
      fee: $("btFee"), initial: $("btInitial"), currency: $("btCurrency"),
      rangeNote: $("btRangeSummary"), focus: $("btFocus"), kpis: $("btKpis"), summary: $("btSummary"),
      chart: $("btChartBox"), tip: $("btTip"), cards: $("btCards"), legend: $("btLegend"),
      dates: $("btDates"),
      custom: $("btCustomBox"), customName: $("btCustomName"), customRule: $("btCustomRule"),
      lastDate: $("btLastDate")
    };
    if (!els.chart) return;

    load();
    bind();
    renderTfUi();

    Promise.all([loadTf("1d"), loadCycle(), loadFx()])
      .then(function () {
        if (cache["1d"]) attachCycle(cache["1d"].ind, cache["1d"].candles);
        publishCardStats();
        if (state.tf === "1d") return refresh();
        return loadTf(state.tf).then(function () { refresh(); });
      })
      .catch(fail);
  }

  /* 전략 카드 · 테스트에서 쓰는 최소 API */
  window.BCBacktest = {
    state: state,
    results: function () { return results; },
    focus: goStrategy,
    refresh: function () { if (last) refresh(); },
    cardStats: function () { return cardStats; },
    CUSTOM_TEXT: CUSTOM_TEXT
  };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
