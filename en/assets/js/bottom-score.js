/* ==========================================================================
   bottom-score.js — 0–100 bottom-probability scoreboard (live on-chain and market data)
   1) eight indicators mapped to 0–100 and weighted → bottom score (0 = green, 100 = red)
   2) data sources (called straight from the browser, CORS verified)
      · CoinGecko  — price, all-time high, dominance
      · alternative.me — Fear & Greed Index
      · mempool.space — hashrate (1 year) and difficulty adjustment
      · Coinbase   — 1,500 daily candles (200W MA, 200D MA, volume)
   3) refreshes every 60 seconds, plus a refresh button and the last update time
   4) a failed indicator falls back to its last confirmed value and says so on screen
   No external libraries.
   ========================================================================== */
(function () {
  "use strict";

  var D = window.BTCData;
  var $ = function (id) { return document.getElementById(id); };
  function on(el, ev, fn) { if (el) el.addEventListener(ev, fn); }
  function clamp(n, a, b) { return n < a ? a : n > b ? b : n; }
  function isNum(v) { return typeof v === "number" && isFinite(v); }
  function num(v) { var n = parseFloat(v); return isFinite(n) ? n : null; }
  function pad2(n) { return String(n).padStart(2, "0"); }

  /* ---------- copy ----------
     The English build (en/) swaps this TX block for the English copy. */
  var TX = {
    ind: {
      mdd:    { name: "Drawdown from ATH (MDD)", desc: "How far price sits below the peak. Past bottoms: -75% to -87%", src: "CoinGecko", guide: "bitcoin-mdd-bear-market.html" },
      ma200w: { name: "200-week moving average multiple", desc: "Price ÷ 200W MA. Below 1× is a reading often seen near past lows", src: "Coinbase daily", guide: "200-week-moving-average.html" },
      mayer:  { name: "Mayer Multiple (200-day MA)", desc: "Price ÷ 200D MA. Above 2.4× overheated, below 0.8× undervalued", src: "Coinbase daily", guide: "200-week-moving-average.html" },
      fng:    { name: "Fear & Greed Index", desc: "Crowd sentiment. A higher score at extreme fear of 10 or below", src: "alternative.me", guide: "fear-greed-index.html" },
      hash:   { name: "Mining hashrate (vs 1-year high)", desc: "A shrinking network is a miner-capitulation signal", src: "mempool.space", guide: "puell-multiple.html" },
      diff:   { name: "Difficulty adjustment (estimated)", desc: "Negative means miners are leaving", src: "mempool.space", guide: "puell-multiple.html" },
      volume: { name: "Capitulation volume (30d ÷ 1-year average)", desc: "A surge above average marks forced selling", src: "Coinbase daily", guide: "exchange-reserve-lth.html" },
      dom:    { name: "BTC dominance", desc: "Bitcoin's share of total market cap (reference weight)", src: "CoinGecko", guide: "btc-dominance.html" }
    },
    bands: [
      { max: 20, cls: "b1", name: "Overheated · near a top", desc: "Low score. Indicators still sit near peak readings." },
      { max: 40, cls: "b2", name: "Early correction", desc: "The decline has started, but few indicators match past lows yet." },
      { max: 60, cls: "b3", name: "Neutral · watching", desc: "Only some indicators are in the range seen at past lows. Worth watching a little longer." },
      { max: 80, cls: "b4", name: "Approaching a bottom", desc: "Several indicators are close to the readings seen at past lows." },
      { max: 101, cls: "b5", name: "Similar to past bottom conditions", desc: "Deep drawdown, extreme fear and a break below the moving averages overlap — though no signal set confirms a bottom." }
    ],
    fng: { "Extreme Fear": "Extreme fear", "Fear": "Fear", "Neutral": "Neutral", "Greed": "Greed", "Extreme Greed": "Extreme greed" },
    ui: {
      loading: "Loading indicators…",
      live: "{n} of 5 sources live · refreshes every 60s",
      partial: "{n} of 5 sources live · the rest are last confirmed values",
      offline: "Live feed unavailable · showing last confirmed values",
      countdown: "{s}",
      updatedLabel: "—",
      stale: "last value",
      pts: "{p} / {w} pts",
      badge: "{n}/5 sources live",
      mult: "×",
      hash: "{a} EH/s · {p}% of the 1-year high",
      diff: "{v}% (est.)",
      fngSep: " · ",
      justNow: "just now",
      minAgo: "{n} min ago",
      hourAgo: "{n} h ago",
      dayAgo: "{n} d ago",
      scoreTitle: "Bottom similarity score",
      guide: "guide (KR)",
      srcName: { price: "price", candles: "moving averages · volume", fng: "Fear & Greed", net: "hashrate", dom: "dominance" },
      freshAll: "As of {t} · all 5 sources live",
      freshPart: "As of {t} · {n}/5 sources live · {names} last value",
      freshOff: "Live feed unavailable · last confirmed value {t} ({ago})"
    }
  };

  /* guide paths for each indicator row (relative to this page) */
  var GUIDE_BASE = "../guides/";

  /* ---------- fallback values (measured 2026-12-09 18:13 KST) ---------- */
  var FB = {
    price: 48406, ath: 126080, mdd: -61.61,
    ma200w: 68467, ma200d: 70246,
    fng: 5, fngLabel: "Extreme Fear",
    hashNow: 985.4e18, hashHigh: 1242.1e18,
    diffChange: -6.14,
    volRatio: 2.20, dom: 53.29
  };

  var STORE = "btccycle.bottom.v1";
  var CANDLE_KEY = "btccycle.candles.v1";
  var PEAK_MA_KEY = "btcycle.ma200w.v1";   /* share the 200-week MA cache with peak.js */
  var CANDLE_TTL = 1000 * 60 * 60 * 24 * 3;
  var STORE_TTL = 1000 * 60 * 60 * 24 * 7;
  var REFRESH_SEC = 60;
  var TIMEOUT_MS = 9000;

  var state = {
    v: {
      price: FB.price, ath: FB.ath, mdd: FB.mdd,
      ma200w: FB.ma200w, ma200d: FB.ma200d,
      fng: FB.fng,
      hashNow: FB.hashNow, hashHigh: FB.hashHigh,
      diffChange: FB.diffChange,
      volRatio: FB.volRatio, dom: FB.dom
    },
    fngLabel: FB.fngLabel,
    domSrc: "",
    live: { price: false, candles: false, fng: false, net: false, dom: false },
    at: { price: 0, candles: 0, fng: 0, net: 0, dom: 0 },
    bandName: "",
    updatedAt: null,
    busy: false,
    countdown: REFRESH_SEC
  };

  /* ---------- indicator model (weights sum to 100) ---------- */
  var MODEL = [
    {
      id: "mdd", w: 20, src: "price",
      get: function () { return state.v.mdd; },
      score: function (v) { return clamp(Math.abs(v) / 85 * 100, 0, 100); },
      fmt: function (v) { return v.toFixed(1) + "%"; }
    },
    {
      id: "ma200w", w: 16, src: "candles",
      get: function () { return state.v.ma200w ? state.v.price / state.v.ma200w : null; },
      score: function (v) { return clamp((2.6 - v) / 2.1 * 100, 0, 100); },
      fmt: function (v) { return v.toFixed(2) + TX.ui.mult; }
    },
    {
      id: "mayer", w: 12, src: "candles",
      get: function () { return state.v.ma200d ? state.v.price / state.v.ma200d : null; },
      score: function (v) { return clamp((2.4 - v) / 1.8 * 100, 0, 100); },
      fmt: function (v) { return v.toFixed(2) + TX.ui.mult; }
    },
    {
      id: "fng", w: 14, src: "fng",
      get: function () { return state.v.fng; },
      score: function (v) { return clamp((100 - v) / 90 * 100, 0, 100); },
      fmt: function (v) {
        var label = TX.fng[state.fngLabel] || state.fngLabel || "";
        return Math.round(v) + (label ? TX.ui.fngSep + label : "");
      }
    },
    {
      id: "hash", w: 12, src: "net",
      get: function () { return state.v.hashHigh ? state.v.hashNow / state.v.hashHigh : null; },
      score: function (v) { return clamp((1 - v) / 0.35 * 100, 0, 100); },
      fmt: function (v) {
        return TX.ui.hash
          .replace("{a}", Math.round(state.v.hashNow / 1e18).toLocaleString("en-US"))
          .replace("{p}", Math.round(v * 100));
      }
    },
    {
      id: "diff", w: 6, src: "net",
      get: function () { return state.v.diffChange; },
      score: function (v) { return clamp(50 - v / 12 * 50, 0, 100); },
      fmt: function (v) { return TX.ui.diff.replace("{v}", v.toFixed(2)); }
    },
    {
      id: "volume", w: 12, src: "candles",
      get: function () { return state.v.volRatio; },
      score: function (v) { return clamp((v - 1) / 1.2 * 100, 0, 100); },
      fmt: function (v) { return v.toFixed(2) + TX.ui.mult; }
    },
    {
      id: "dom", w: 8, src: "dom",
      get: function () { return state.v.dom; },
      score: function (v) { return clamp((v - 40) / 25 * 100, 0, 100); },
      fmt: function (v) { return v.toFixed(1) + "%"; }
    }
  ];

  /* ---------- colors (0 = green #22c55e → 50 = yellow → 100 = red #ef4444) ---------- */
  var BAND_COLORS = ["#22c55e", "#84cc16", "#facc15", "#f97316", "#ef4444"];
  var STOPS = [[0, [34, 197, 94]], [25, [132, 204, 22]], [50, [250, 204, 21]], [75, [249, 115, 22]], [100, [239, 68, 68]]];

  function mix(a, b, t) {
    var r = Math.round(a[0] + (b[0] - a[0]) * t);
    var g = Math.round(a[1] + (b[1] - a[1]) * t);
    var bl = Math.round(a[2] + (b[2] - a[2]) * t);
    return "rgb(" + r + "," + g + "," + bl + ")";
  }

  function scoreColor(s) {
    s = clamp(isNum(s) ? s : 0, 0, 100);
    for (var i = 1; i < STOPS.length; i++) {
      if (s <= STOPS[i][0]) {
        var a = STOPS[i - 1], b = STOPS[i];
        var span = b[0] - a[0];
        return mix(a[1], b[1], span ? (s - a[0]) / span : 0);
      }
    }
    return "rgb(239,68,68)";
  }

  function band(total) {
    for (var i = 0; i < TX.bands.length; i++) {
      if (total < TX.bands[i].max) return TX.bands[i];
    }
    return TX.bands[TX.bands.length - 1];
  }

  /* ---------- total score ---------- */
  function totalScore() {
    var sum = 0;
    MODEL.forEach(function (m) {
      var v = m.get();
      if (!isNum(v)) return;
      sum += clamp(m.score(v), 0, 100) * m.w / 100;
    });
    return Math.round(sum * 10) / 10;
  }

  /* ---------- save / restore ---------- */
  function readStore() {
    try {
      var raw = localStorage.getItem(STORE);
      var o = raw ? JSON.parse(raw) : null;
      if (!o || !o.v || !o.at) return null;
      if (Date.now() - o.at > STORE_TTL) return null;
      return o;
    } catch (e) { return null; }
  }

  function writeStore() {
    try {
      localStorage.setItem(STORE, JSON.stringify({ v: state.v, fngLabel: state.fngLabel, domSrc: state.domSrc, at: Date.now() }));
    } catch (e) { /* storage full or private mode: ignore */ }
  }

  function applyStored() {
    var o = readStore();
    if (!o) return false;
    Object.keys(state.v).forEach(function (k) {
      if (isNum(o.v[k])) state.v[k] = o.v[k];
    });
    if (typeof o.fngLabel === "string" && o.fngLabel) state.fngLabel = o.fngLabel;
    if (typeof o.domSrc === "string") state.domSrc = o.domSrc;
    return true;
  }

  /* ---------- time labels ---------- */
  function stamp(d) {
    return d.getFullYear() + "." + pad2(d.getMonth() + 1) + "." + pad2(d.getDate()) + " " +
      pad2(d.getHours()) + ":" + pad2(d.getMinutes()) + ":" + pad2(d.getSeconds());
  }

  function ago(ms) {
    var min = Math.floor(ms / 60000);
    if (min < 1) return TX.ui.justNow;
    if (min < 60) return TX.ui.minAgo.replace("{n}", min);
    var hr = Math.floor(min / 60);
    if (hr < 24) return TX.ui.hourAgo.replace("{n}", hr);
    return TX.ui.dayAgo.replace("{n}", Math.floor(hr / 24));
  }

  /* ---------- data freshness ---------- */
  function staleSources() {
    var out = [];
    Object.keys(state.live).forEach(function (k) {
      if (!state.live[k]) out.push({ key: k, name: TX.ui.srcName[k], at: state.at[k] || 0 });
    });
    return out;
  }

  function freshText() {
    if (!state.updatedAt) {
      var o = readStore();
      if (!o) return TX.ui.loading;
      return TX.ui.freshOff.replace("{t}", stamp(new Date(o.at))).replace("{ago}", ago(Date.now() - o.at));
    }
    var t = stamp(state.updatedAt);
    var stale = staleSources();
    var liveCount = 5 - stale.length;
    if (!stale.length) return TX.ui.freshAll.replace("{t}", t);
    if (!liveCount) return TX.ui.freshOff.replace("{t}", t).replace("{ago}", TX.ui.justNow);
    var names = stale.map(function (s) {
      var at = 0;
      if (s.key === "price" && window.BTCData && window.BTCData.state && window.BTCData.state.data) {
        at = new Date(window.BTCData.state.data.fetchedAt).getTime() || 0;
      } else if (s.at) {
        at = s.at;
      }
      return at ? s.name + " " + stamp(new Date(at)) : s.name;
    }).join(" · ");
    return TX.ui.freshPart.replace("{t}", t).replace("{n}", liveCount).replace("{names}", names);
  }

  /* ---------- render ---------- */
  function renderStatus() {
    var liveCount = 0;
    Object.keys(state.live).forEach(function (k) { if (state.live[k]) liveCount++; });
    var el = $("bsStatus");
    if (!el) return;
    var text;
    if (liveCount === 0 && !state.updatedAt) text = TX.ui.loading;
    else if (liveCount === 0) text = TX.ui.offline;
    else if (liveCount === 5) text = TX.ui.live.replace("{n}", liveCount);
    else text = TX.ui.partial.replace("{n}", liveCount);
    el.textContent = text;
    el.className = "bs-status" + (liveCount === 0 ? " is-off" : liveCount === 5 ? " is-live" : " is-part");
  }

  function render() {
    var total = totalScore();
    var b = band(total);
    var color = scoreColor(total);

    var scoreEl = $("bsScore");
    if (scoreEl) {
      scoreEl.textContent = String(Math.round(total));
      scoreEl.style.color = color;
    }

    state.bandName = b.name;
    var verdict = $("bsVerdict");
    if (verdict) {
      verdict.textContent = b.name;
      verdict.style.color = color;
      verdict.style.borderColor = color.replace("rgb(", "rgba(").replace(")", ",0.45)");
      verdict.style.background = color.replace("rgb(", "rgba(").replace(")", ",0.1)");
    }
    var pin = $("bsPin");
    if (pin) {
      pin.style.left = clamp(total, 0, 100) + "%";
      pin.style.background = color;
    }
    var desc = $("bsDesc");
    if (desc) desc.textContent = b.desc;

    var bandsEl = $("bsBands");
    if (bandsEl) {
      var bh = "";
      var lo = 0;
      TX.bands.forEach(function (band, i) {
        var hi = band.max > 100 ? 100 : band.max;
        bh += '<div class="bs-band' + (band === b ? " is-on" : "") + '">' +
          '<i style="background:' + BAND_COLORS[i] + '"></i>' +
          '<span class="r">' + lo + "–" + hi + '</span>' +
          '<span>' + band.name + '</span>' +
          '</div>';
        lo = band.max;
      });
      bandsEl.innerHTML = bh;
    }

    var host = $("bsIndicators");
    if (host) {
      var html = "";
      MODEL.forEach(function (m) {
        var v = m.get();
        var s = isNum(v) ? clamp(m.score(v), 0, 100) : 0;
        var txt = TX.ind[m.id];
        var srcName = (m.id === "dom" && state.domSrc) ? state.domSrc : txt.src;
        var liveTag = state.live[m.src];
        html += '<div class="bs-ind' + (liveTag ? "" : " is-stale") + '">' +
          '<div class="bs-ind-top">' +
            '<span class="bs-ind-nm">' + txt.name +
              '<em class="bs-src">' + srcName + (liveTag ? "" : " · " + TX.ui.stale) + '</em>' +
              '<a class="bs-ind-link" href="' + GUIDE_BASE + txt.guide + '">' + TX.ui.guide + '</a>' +
            '</span>' +
            '<span class="bs-ind-val">' + (isNum(v) ? m.fmt(v) : "—") + '</span>' +
          '</div>' +
          '<div class="bs-ind-track"><i style="width:' + s.toFixed(1) + '%;background:' + scoreColor(s) + '"></i></div>' +
          '<div class="bs-ind-bot">' +
            '<span class="bs-ind-desc">' + txt.desc + '</span>' +
            '<span class="bs-ind-pts">' + TX.ui.pts.replace("{p}", (s * m.w / 100).toFixed(1)).replace("{w}", m.w) + '</span>' +
          '</div>' +
          '</div>';
      });
      host.innerHTML = html;
    }

    var upEl = $("bsUpdated");
    if (upEl) {
      if (state.updatedAt) upEl.textContent = stamp(state.updatedAt);
      else {
        var o = readStore();
        upEl.textContent = o ? stamp(new Date(o.at)) + " (" + ago(Date.now() - o.at) + ")" : TX.ui.updatedLabel;
      }
    }
    var freshEl = $("bsFresh");
    if (freshEl) {
      freshEl.textContent = freshText();
      freshEl.className = "bs-fresh" + (staleSources().length === 0 ? " is-live" : " is-part");
    }
    var cdEl = $("bsCountdown");
    if (cdEl) cdEl.textContent = TX.ui.countdown.replace("{s}", String(state.countdown));
    var badge = $("bsSourceBadge");
    if (badge) {
      var n = 0;
      Object.keys(state.live).forEach(function (k) { if (state.live[k]) n++; });
      badge.textContent = TX.ui.badge.replace("{n}", n);
    }
    renderStatus();
  }

  /* ---------- network ---------- */
  function fetchJson(url) {
    var ctrl = new AbortController();
    var timer = setTimeout(function () { ctrl.abort(); }, TIMEOUT_MS);
    return fetch(url, { signal: ctrl.signal, headers: { accept: "application/json" }, cache: "no-store" })
      .then(function (r) {
        if (!r.ok) throw new Error("HTTP " + r.status);
        return r.json();
      })
      .finally(function () { clearTimeout(timer); });
  }

  function loadFng(force) {
    if (!force && state.live.fng && Date.now() - state.at.fng < 30 * 60000) return Promise.resolve();
    return fetchJson("https://api.alternative.me/fng/?limit=1")
      .then(function (j) {
        var d = j && j.data && j.data[0];
        if (!d) throw new Error("no data");
        var v = parseFloat(d.value);
        if (!isFinite(v)) throw new Error("bad value");
        state.v.fng = v;
        state.fngLabel = d.value_classification || state.fngLabel;
        state.live.fng = true;
        state.at.fng = Date.now();
      })
      .catch(function () { state.live.fng = false; });
  }

  function loadNetwork(force) {
    if (!force && state.live.net && Date.now() - state.at.net < 5 * 60000) return Promise.resolve();
    return Promise.all([
      fetchJson("https://mempool.space/api/v1/mining/hashrate/1y"),
      fetchJson("https://mempool.space/api/v1/difficulty-adjustment")
    ]).then(function (out) {
      var hr = out[0] || {};
      var arr = hr.hashrates || [];
      var now = num(hr.currentHashrate);
      var hi = 0;
      arr.forEach(function (x) {
        var h = num(x && x.avgHashrate);
        if (h !== null && h > hi) hi = h;
      });
      if (!now || !hi) throw new Error("hashrate parse");
      state.v.hashNow = now;
      state.v.hashHigh = hi;
      var dc = num(out[1] && out[1].difficultyChange);
      if (dc !== null) state.v.diffChange = dc;
      state.live.net = true;
      state.at.net = Date.now();
    }).catch(function () { state.live.net = false; });
  }

  /* dominance: if CoinGecko is rate limited, try CoinPaprika once more */
  function loadGlobal(force) {
    if (!force && state.live.dom && Date.now() - state.at.dom < 10 * 60000) return Promise.resolve();
    return fetchJson("https://api.coingecko.com/api/v3/global")
      .then(function (j) {
        var d = num(j && j.data && j.data.market_cap_percentage && j.data.market_cap_percentage.btc);
        if (d === null) throw new Error("dominance parse");
        state.v.dom = d;
        state.domSrc = "CoinGecko";
      })
      .catch(function () {
        return fetchJson("https://api.coinpaprika.com/v1/global").then(function (j) {
          var d = num(j && j.bitcoin_dominance_percentage);
          if (d === null) throw new Error("dominance parse");
          state.v.dom = d;
          state.domSrc = "CoinPaprika";
        });
      })
      .then(function () {
        state.live.dom = true;
        state.at.dom = Date.now();
      })
      .catch(function () { state.live.dom = false; });
  }

  /* Coinbase daily-candle cache (200W MA, 200D MA and volume in one pass) */
  function readCandles() {
    try {
      var raw = localStorage.getItem(CANDLE_KEY);
      var o = raw ? JSON.parse(raw) : null;
      if (!o || !isNum(o.ma200w) || !isNum(o.ma200d) || !isNum(o.volRatio) || !o.at) return null;
      if (Date.now() - o.at > CANDLE_TTL) return null;
      return o;
    } catch (e) { return null; }
  }

  function writeCandles(o) {
    try {
      localStorage.setItem(CANDLE_KEY, JSON.stringify(o));
      /* leave the cache where peak.js can reuse the same 200-week MA */
      localStorage.setItem(PEAK_MA_KEY, JSON.stringify({ ma: o.ma200w, at: o.at }));
    } catch (e) { /* ignore */ }
  }

  function applyCandles(o) {
    state.v.ma200w = o.ma200w;
    state.v.ma200d = o.ma200d;
    state.v.volRatio = o.volRatio;
    state.live.candles = true;
    if (o.at) state.at.candles = o.at;
  }

  function candleChunk(start, end) {
    var url = "https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=86400" +
      "&start=" + encodeURIComponent(new Date(start).toISOString()) +
      "&end=" + encodeURIComponent(new Date(end).toISOString());
    return fetchJson(url);
  }

  function loadCandles(force) {
    var cached = readCandles();
    if (cached) { applyCandles(cached); return Promise.resolve(); }
    if (!window.fetch) { state.live.candles = false; return Promise.resolve(); }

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
      return candleChunk(w[0], w[1])
        .then(function (arr) {
          if (arr && arr.length) {
            arr.forEach(function (row) {
              if (row && row.length >= 6 && isNum(row[4])) map[row[0]] = { c: row[4], v: row[5] };
            });
          }
        })
        .catch(function () { /* one failed window still leaves the rest to compute with */ })
        .then(function () { return new Promise(function (r) { setTimeout(r, 120); }).then(next); });
    }

    return next().then(function () {
      try {
        var keys = Object.keys(map).map(Number).sort(function (a, b) { return a - b; });
        if (keys.length < 1300) throw new Error("not enough daily candles " + keys.length);
        var closes = keys.map(function (k) { return map[k].c; });
        var vols = keys.map(function (k) { return map[k].v; });
        var weekly = [];
        for (var j = closes.length - 1; j >= 0; j -= 7) weekly.push(closes[j]);
        weekly.reverse();
        var w200 = weekly.slice(-200);
        var d200 = closes.slice(-200);
        var v30 = vols.slice(-30), v365 = vols.slice(-365);
        if (w200.length < 200 || d200.length < 200) throw new Error("not enough data for moving averages");
        var avg = function (a) { var s = 0; a.forEach(function (x) { s += x; }); return s / a.length; };
        var o = {
          ma200w: avg(w200),
          ma200d: avg(d200),
          volRatio: avg(v30) / avg(v365),
          at: Date.now()
        };
        writeCandles(o);
        applyCandles(o);
      } catch (e) {
        state.live.candles = false;
      }
    });
  }

  /* ---------- price (btc-data.js) ---------- */
  var lastPriceAt = 0;
  var priceFailAt = 0;

  function applyPrice(st) {
    if (!st || !st.data) return;
    var d = st.data;
    if (isNum(d.usd)) state.v.price = d.usd;
    if (isNum(d.athUsd)) state.v.ath = d.athUsd;
    if (isNum(d.athChange)) state.v.mdd = d.athChange;
    else if (state.v.ath) state.v.mdd = (state.v.price / state.v.ath - 1) * 100;
    state.live.price = st.status === "live";
    lastPriceAt = Date.now();
    if (state.live.price) { priceFailAt = 0; state.at.price = Date.now(); }
    else if (!priceFailAt) priceFailAt = Date.now();
    render();
  }

  /* ---------- refresh ---------- */
  function refreshAll(force) {
    if (state.busy) return Promise.resolve();
    state.busy = true;
    var btn = $("bsRefresh");
    if (btn) btn.disabled = true;

    var jobs = [];
    /* refresh the price every two minutes to stay inside the free API budget.
       After a failure, wait three minutes before trying again. */
    var priceDue = Date.now() - lastPriceAt > 110000 &&
      (!priceFailAt || Date.now() - priceFailAt > 180000);
    if (priceDue && D && D.load) jobs.push(D.load());
    jobs.push(loadFng(force));
    jobs.push(loadNetwork(force));
    jobs.push(loadGlobal(force));
    jobs.push(loadCandles(force));

    return Promise.all(jobs)
      .catch(function () { /* each loader handles its own failure */ })
      .then(function () {
        state.updatedAt = new Date();
        state.busy = false;
        state.countdown = REFRESH_SEC;
        if (btn) btn.disabled = false;
        render();
        writeStore();
      });
  }

  /* ---------- countdown ---------- */
  function tick() {
    if (document.hidden) return;
    state.countdown -= 1;
    var cd = $("bsCountdown");
    if (state.countdown <= 0) {
      state.countdown = REFRESH_SEC;
      refreshAll(false);
      return;
    }
    if (cd) cd.textContent = TX.ui.countdown.replace("{s}", String(state.countdown));
  }

  /* ---------- start ---------- */
  var host = $("bsIndicators");
  if (!host) return;

  applyStored();
  render();

  on($("bsRefresh"), "click", function () { refreshAll(true); });
  on(document, "visibilitychange", function () {
    if (document.hidden || state.busy) return;
    if (!state.updatedAt || Date.now() - state.updatedAt.getTime() > 120000) refreshAll(false);
  });

  if (D && D.on) D.on(applyPrice);

  /* dashboard.js already requests the price, so wait briefly to avoid a duplicate call */
  setTimeout(function () { refreshAll(true); }, 250);
  setInterval(tick, 1000);

  /* for QA and debugging */
  window.BTCBottom = { state: state, render: render, refresh: refreshAll, total: totalScore };
})();
