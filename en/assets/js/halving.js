/* ==========================================================================
   halving.js — halving and 4-year cycle (halving.html)
   · live halving countdown (mempool.space block height)
   · 4-year cycle clock · normalized halving chart · cycle strategy simulator
   · data: assets/data/btc-history.json (Bitstamp BTC/USD weekly closes · ECB USD/KRW)
   · everything is computed in the browser. Nothing is sent to a server.
   ========================================================================== */
(function () {
  "use strict";

  var DATA_URL = (function () {
    /* 다국어 페이지(/en/, /de/, /ja/, /es/)는 한 단계 위의 공용 데이터를 읽는다. */
    var p = String((window.location && window.location.pathname) || "").toLowerCase();
    return /^\/(en|de|ja|es)(\/|$)/.test(p) ? "../assets/data/btc-history.json" : "assets/data/btc-history.json";
  })();
  var STORE = "btc.hv.settings.v1.en";

  /* ---------------------------------------------------------------- constants */
  var HALVING_BLOCK_FROM = 840000;      /* 4th halving block */
  var HALVING_BLOCK_TO = 1050000;       /* 5th halving block */
  var HALVING_DATE_FROM = "2024-04-20";
  /* Calendar-based date of the 5th halving (4th + 1,458 days). Every page uses this for D-day and the estimate.
     The block-height adjusted estimate is shown on a separate line (hvBlockEst). */
  var HALVING_DATE_TO = "2028-05-16";
  var NEXT_REWARD = 1.5625;             /* 5th halving block reward (BTC) */
  var BLOCK_MS = 600000;                /* ten minutes */
  var DAY_MS = 86400000;
  var MONTH_DAYS = 30.44;

  /* Halving history: price is the weekly close just before the halving (Bitstamp); the first is the official
     historical figure. Peak, low and MDD use the same intraday values as index.html and peak.html. */
  var HALVINGS = [
    { n: 1, date: "2012-11-28", block: 210000, rewardFrom: 50, rewardTo: 25,
      price: 12.35, priceNote: "historical", peak: 1163, peakDate: "2013-12-04",
      low: 152, lowDate: "2015-01-14", mdd: -86.9, inData: false },
    { n: 2, date: "2016-07-09", block: 420000, rewardFrom: 25, rewardTo: 12.5,
      price: 658.27, priceNote: "2016-07-03 weekly", peak: 19783, peakDate: "2017-12-17",
      low: 3122, lowDate: "2018-12-15", mdd: -84.2, inData: true },
    { n: 3, date: "2020-05-11", block: 630000, rewardFrom: 12.5, rewardTo: 6.25,
      price: 8731.17, priceNote: "2020-05-10 weekly", peak: 69000, peakDate: "2021-11-10",
      low: 15476, lowDate: "2022-11-21", mdd: -77.6, inData: true },
    { n: 4, date: "2024-04-20", block: 840000, rewardFrom: 6.25, rewardTo: 3.125,
      price: 65749, priceNote: "2024-04-14 weekly", peak: 126080, peakDate: "2025-10-06",
      low: 40832, lowDate: "2026-12-05", mdd: -67.6, inData: true, current: true }
  ];

  /* four phases of the 4-year cycle (months) */
  var PHASES = [
    { id: 1, from: 0, to: 12, name: "Accrual & advance", cls: "ph1",
      desc: "Right after the halving. The supply cut starts to show up in price and the market climbs slowly toward new highs." },
    { id: 2, from: 12, to: 18, name: "Overheating · staged selling", cls: "ph2",
      desc: "Every past peak landed here (12.2–18.0 months). Heat indicators turn on and staged selling plans get executed." },
    { id: 3, from: 18, to: 34, name: "Bear market · bottom forming", cls: "ph3",
      desc: "About a year of decline after the peak while the low forms. Past lows came 363–406 days after the high." },
    { id: 4, from: 34, to: 48, name: "Recovery · next halving", cls: "ph4",
      desc: "Price recovers and the next halving comes into view. The new cycle starts about six months before it." }
  ];

  var SERIES_COLOR = {
    h2: "#f7931a", h3: "#38bdf8", h4: "#b7a3fb",
    switch: "#f7931a", bear: "#22c55e", deriv50: "#10b981", cross50: "#38bdf8", cross120: "#f59e0b", hybrid: "#a78bfa", dca: "#93a3b8", custom: "#ec4899"
  };

  /* ---------------------------------------------------------------- state */
  var WEEKS = [];
  var META = null;
  var SIM = { months: [], firstDate: null, lastDate: null, years: 0, ready: false };
  var opts = {
    preset: "switch",
    currency: "usd",
    initial: 10000,
    monthly: 500,
    B: 24,
    S: 15,
    scale: "log"
  };
  var MONEY = { krw: { initial: 10000000, monthly: 500000 }, usd: { initial: 10000, monthly: 500 } };
  var els = {};
  var lastResults = [];

  /* ---------------------------------------------------------------- helpers */
  function $(id) { return document.getElementById(id); }
  function isNum(v) { return typeof v === "number" && isFinite(v); }
  function clamp(v, a, b) { return v < a ? a : (v > b ? b : v); }

  function fmtInt(v) {
    if (!isNum(v)) return "—";
    return Math.round(v).toLocaleString("ko-KR");
  }
  function fmtKrwShort(v) {
    if (!isNum(v)) return "—";
    var abs = Math.abs(v);
    var sign = v < 0 ? "-" : "";
    if (abs >= 1e12) return sign + "₩" + (abs / 1e12).toFixed(1) + "T";
    if (abs >= 1e9) return sign + "₩" + (abs / 1e9).toFixed(1) + "B";
    if (abs >= 1e6) return sign + "₩" + (abs / 1e6).toFixed(1) + "M";
    if (abs >= 1e3) return sign + "₩" + Math.round(abs / 1e3).toLocaleString("en-US") + "K";
    return sign + "₩" + Math.round(abs).toLocaleString("en-US");
  }
  function fmtUsdShort(v) {
    if (!isNum(v)) return "—";
    var abs = Math.abs(v);
    var sign = v < 0 ? "-" : "";
    if (abs >= 1e9) return sign + "$" + (abs / 1e9).toFixed(1) + "B";
    if (abs >= 1e6) return sign + "$" + (abs / 1e6).toFixed(1) + "M";
    if (abs >= 1e3) return sign + "$" + Math.round(abs / 1e3).toLocaleString("en-US") + "K";
    return sign + "$" + Math.round(abs).toLocaleString("en-US");
  }
  function fmtMoney(v, cur) {
    if (!isNum(v)) return "—";
    return cur === "usd" ? fmtUsdShort(v) : fmtKrwShort(v);
  }
  function fmtMoneyFull(v, cur) {
    if (!isNum(v)) return "—";
    if (cur === "usd") return "$" + Math.round(v).toLocaleString("en-US");
    return "₩" + Math.round(v).toLocaleString("en-US");
  }
  function fmtPct(v, digits) {
    if (!isNum(v)) return "—";
    var d = digits === undefined ? 1 : digits;
    if (Math.abs(v) >= 1000) d = 0;
    var n = Math.abs(v).toLocaleString("ko-KR", { minimumFractionDigits: d, maximumFractionDigits: d });
    return (v > 0 ? "+" : (v < 0 ? "-" : "")) + n + "%";
  }
  function fmtUsdPrice(v) {
    if (!isNum(v)) return "—";
    var dec = v >= 1000 ? 0 : (v >= 100 ? 1 : 2);
    return "$" + v.toLocaleString("en-US", { minimumFractionDigits: dec, maximumFractionDigits: dec });
  }
  function dateOf(s) { return new Date(s + "T00:00:00Z"); }
  function fmtDateKo(s) {
    if (!s) return "—";
    var d = dateOf(s);
    return d.getUTCFullYear() + "." + pad2(d.getUTCMonth() + 1) + "." + pad2(d.getUTCDate());
  }
  function fmtDateShort(s) {
    var d = dateOf(s);
    return (d.getUTCMonth() + 1) + "/" + d.getUTCDate();
  }
  function pad2(n) { return n < 10 ? "0" + n : String(n); }

  /* calendar months between the halving date and a target date */
  function calMonths(aStr, bStr) {
    var a = dateOf(aStr), b = dateOf(bStr);
    var m = (b.getUTCFullYear() - a.getUTCFullYear()) * 12 + (b.getUTCMonth() - a.getUTCMonth());
    if (b.getUTCDate() < a.getUTCDate()) m -= 1;
    return m;
  }
  function priceOf(month, cur) {
    return cur === "usd" ? month.c : month.c * (month.x || 0);
  }

  /* ---------------------------------------------------------------- live countdown */
  function renderCountdown(height, live, avgMin) {
    var now = Date.now();
    var sinceHalving = now - Date.parse(HALVING_DATE_FROM + "T00:00:00Z");
    /* count days in KST */
    var kst = new Date(now + 9 * 3600000);
    var kstToday = Date.UTC(kst.getUTCFullYear(), kst.getUTCMonth(), kst.getUTCDate());
    var daysSince = Math.max(0, Math.round((kstToday - Date.parse(HALVING_DATE_FROM + "T00:00:00Z")) / DAY_MS));
    var monthsSince = (sinceHalving / DAY_MS) / MONTH_DAYS;

    var sinceBlock = height - HALVING_BLOCK_FROM;
    var remainBlock = HALVING_BLOCK_TO - height;
    var progress = clamp((sinceBlock / (HALVING_BLOCK_TO - HALVING_BLOCK_FROM)) * 100, 0, 100);
    /* The headline D-day and date use the calendar date 2028-05-16. */
    var target = dateOf(HALVING_DATE_TO);
    var estDays = Math.max(0, Math.round((target.getTime() - kstToday) / DAY_MS));
    var estY = target.getUTCFullYear(), estM = target.getUTCMonth() + 1, estD = target.getUTCDate();
    var estYmd = estY + "." + pad2(estM) + "." + pad2(estD);

    /* The block-height and average-block-time estimate is shown on its own line. */
    var blkDate = new Date(now + remainBlock * avgMin * 60000);
    var blkKst = new Date(blkDate.getTime() + 9 * 3600000);
    var blkDays = Math.max(0, Math.round((Date.UTC(blkKst.getUTCFullYear(), blkKst.getUTCMonth(), blkKst.getUTCDate()) - kstToday) / DAY_MS));
    var blkYmd = blkDate.getUTCFullYear() + "." + pad2(blkDate.getUTCMonth() + 1) + "." + pad2(blkDate.getUTCDate());
    var lvEn = String(document.documentElement.lang || "ko").toLowerCase().indexOf("en") === 0;
    var monthName = ["", "1월", "2월", "3월", "4월", "5월", "6월", "7월", "8월", "9월", "10월", "11월", "12월"][estM];
    var enMonth = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][estM];
    setText("hvDaysNum", fmtInt(estDays));
    setText("hvEstDate", estYmd);
    setText("hvChipDate", estY + "." + pad2(estM) + (lvEn ? " (est.)" : " (예상)"));
    setText("hvEstMonth", lvEn ? ("mid " + enMonth + " " + estY) : (estY + "년 " + monthName + " 중순"));
    setText("hvExDate", estYmd);
    setText("hvExDday", "D-" + fmtInt(estDays));
    setText("hvBlockEst", lvEn ? (blkYmd + " · D-" + fmtInt(blkDays) + " (block-adjusted)") : (blkYmd + " · D-" + fmtInt(blkDays) + " (block-adjusted)"));
    setText("hvProgress", progress.toFixed(1) + "%");
    var bar = $("hvBar");
    if (bar) bar.style.width = progress.toFixed(2) + "%";

    setText("hvSinceDays", fmtInt(daysSince) + " days");
    setText("hvSinceMonths", monthsSince.toFixed(1) + " months");
    setText("hvRewardNow", "3.125 BTC");
    setText("hvRewardNext", NEXT_REWARD.toFixed(4).replace(/0+$/, "").replace(/\.$/, "") + " BTC");
    setText("hvNowMonth", monthsSince.toFixed(1) + " months");

    var ph = phaseOf(monthsSince);
    setText("hvPhaseNow", ph.name.replace(/^[①②③④]\s*/, ""));
    setText("hvPhaseRange", "months " + ph.from + "–" + ph.to);

    /* cycle clock */
    var marker = $("cycMarker");
    if (marker) marker.style.left = clamp((monthsSince / 48) * 100, 0, 100).toFixed(2) + "%";
    setText("cycNow", monthsSince.toFixed(1) + " months after the halving");
    var segs = document.querySelectorAll(".cyc-seg");
    for (var i = 0; i < segs.length; i++) {
      if (i + 1 === ph.id) segs[i].classList.add("is-now");
      else segs[i].classList.remove("is-now");
    }
    var cards = document.querySelectorAll(".hv-phase");
    for (var j = 0; j < cards.length; j++) {
      if (Number(cards[j].getAttribute("data-phase")) === ph.id) cards[j].classList.add("is-now");
      else cards[j].classList.remove("is-now");
    }

    var st = $("hvStatus");
    if (st) {
      /* 블록 높이를 못 받으면 그 사실을 숨기지 않고 '기준 데이터(추정)'로 구분해 보여 준다. */
      st.className = "hv-status " + (live ? "is-live" : "is-stale");
      var lv = String(document.documentElement.lang || "ko").toLowerCase().indexOf("en") === 0;
      setText("hvStatusText", live
        ? (lv ? "Live · estimated date via mempool.space · " : "실시간 · mempool.space로 예상 날짜 보정 · ") + timeLabel(now)
        : (lv ? "Reference data (estimate on 10-minute blocks) · "
              : "기준 데이터(추정) · 평균 10분 블록 가정 · ") + timeLabel(now));
    }
  }

  function phaseOf(months) {
    for (var i = 0; i < PHASES.length; i++) {
      if (months >= PHASES[i].from && months < PHASES[i].to) return PHASES[i];
    }
    return PHASES[PHASES.length - 1];
  }
  function timeLabel(ms) {
    var d = new Date(ms);
    return pad2(d.getHours()) + ":" + pad2(d.getMinutes());
  }
  function setText(id, v) {
    var el = $(id);
    if (el) el.textContent = v;
  }

  function loadCountdown() {
    var fallbackHeight = HALVING_BLOCK_FROM +
      Math.floor((Date.now() - Date.parse(HALVING_DATE_FROM + "T00:00:00Z")) / BLOCK_MS);

    renderCountdown(fallbackHeight, false, 10);

    if (!window.fetch) return;

    var heightP = fetch("https://mempool.space/api/blocks/tip/height", { cache: "no-store" })
      .then(function (res) {
        if (!res.ok) throw new Error("HTTP " + res.status);
        return res.text();
      })
      .then(function (txt) {
        var h = parseInt(String(txt).trim(), 10);
        if (!isNum(h) || h < HALVING_BLOCK_FROM) throw new Error("invalid height");
        return h;
      });

    var avgP = fetch("https://mempool.space/api/v1/difficulty-adjustment", { cache: "no-store" })
      .then(function (res) { return res.ok ? res.json() : null; })
      .then(function (d) {
        var ms = d && isNum(d.timeAvg) ? d.timeAvg : 0;
        var min = ms / 60000;
        return (min >= 6 && min <= 15) ? min : 10;
      })
      .catch(function () { return 10; });

    Promise.all([heightP, avgP]).then(function (out) {
      renderCountdown(out[0], true, out[1]);
    }).catch(function () {
      renderCountdown(fallbackHeight, false, 10);
    });
  }

  /* ---------------------------------------------------------------- normalized cycle chart */
  function buildSeries() {
    var out = [];
    for (var i = 1; i < HALVINGS.length; i++) {
      var h = HALVINGS[i];
      var base = null, baseWi = -1;
      for (var k = 0; k < WEEKS.length; k++) {
        if (WEEKS[k].w <= h.date) { base = WEEKS[k]; baseWi = k; }
        else break;
      }
      if (!base) continue;
      var basePrice = base.c;
      if (h.n === 2) basePrice = h.price;   /* match the price shown in the table */
      if (h.n === 3) basePrice = h.price;
      if (h.n === 4) basePrice = h.price;
      var pts = [];
      var minX = -6.5, maxX = 36.5;
      for (var j = 0; j < WEEKS.length; j++) {
        var wk = WEEKS[j];
        var x = (dateOf(wk.w) - dateOf(h.date)) / DAY_MS / MONTH_DAYS;
        if (x < minX || x > maxX) continue;
        pts.push({ x: x, y: wk.c / basePrice, d: wk.w, c: wk.c });
      }
      if (!pts.length) continue;
      var maxPt = pts[0];
      for (var p = 1; p < pts.length; p++) if (pts[p].y > maxPt.y) maxPt = pts[p];
      out.push({
        key: "h" + h.n,
        color: SERIES_COLOR["h" + h.n],
        label: (["", "", "2nd", "3rd", "4th"][h.n] || h.n + "th") + " (" + fmtDateKo(h.date) + ")",
        short: (["", "", "2nd", "3rd", "4th"][h.n] || h.n + "th"),
        halving: h,
        basePrice: basePrice,
        baseWeek: base.w,
        points: pts,
        maxPt: maxPt
      });
    }
    return out;
  }

  function renderCycleChart() {
    var host = $("cycChartBox");
    if (!host) return;
    var series = buildSeries();
    if (!series.length) {
      host.innerHTML = '<p class="small muted">Could not load the price data.</p>';
      return;
    }

    var W = Math.max(320, Math.round(host.clientWidth || 860));
    var compact = W < 540;
    var H = compact ? 300 : 400;
    var pad = { l: compact ? 40 : 54, r: 18, t: 18, b: 36 };
    var xMin = -6, xMax = 36;
    var log = opts.scale === "log";

    var yMinV = Infinity, yMaxV = 0;
    series.forEach(function (s) {
      s.points.forEach(function (p) { if (p.y < yMinV) yMinV = p.y; if (p.y > yMaxV) yMaxV = p.y; });
    });
    if (log) {
      yMinV = Math.min(yMinV, 1); yMaxV = Math.max(yMaxV, 1);
      var lo = Math.pow(2, Math.floor(Math.log2(yMinV)));
      var hi = Math.pow(2, Math.ceil(Math.log2(yMaxV)));
      yMinV = Math.max(lo, 0.125); yMaxV = Math.min(hi, 64);
    } else {
      yMinV = 0; yMaxV = Math.ceil(yMaxV * 1.08);
    }

    function X(x) { return pad.l + ((x - xMin) / (xMax - xMin)) * (W - pad.l - pad.r); }
    function Y(y) {
      if (log) {
        var a = Math.log(clamp(y, yMinV, yMaxV)) - Math.log(yMinV);
        var b = Math.log(yMaxV) - Math.log(yMinV);
        return pad.t + (1 - a / b) * (H - pad.t - pad.b);
      }
      return pad.t + (1 - (clamp(y, yMinV, yMaxV) - yMinV) / (yMaxV - yMinV)) * (H - pad.t - pad.b);
    }

    var svg = [];
    svg.push('<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Price paths after the last three halvings, each normalized to 1.0× at the halving">');

    /* y ticks */
    var yTicks = log ? [0.25, 0.5, 1, 2, 4, 8, 16, 32, 64] : niceTicks(yMinV, yMaxV, 5);
    yTicks.forEach(function (t) {
      if (t < yMinV * 0.99 || t > yMaxV * 1.01) return;
      var y = Y(t);
      svg.push('<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) + '" stroke="#1a2436" stroke-width="1"/>');
      svg.push('<text x="' + (pad.l - 9) + '" y="' + (y + 4).toFixed(1) + '" font-size="11" text-anchor="end">' + t + '×</text>');
    });

    /* x ticks */
    (compact ? [-6, 0, 12, 24, 36] : [-6, 0, 6, 12, 18, 24, 30, 36]).forEach(function (t) {
      var x = X(t);
      svg.push('<line x1="' + x.toFixed(1) + '" y1="' + pad.t + '" x2="' + x.toFixed(1) + '" y2="' + (H - pad.b) + '" stroke="#141d2d" stroke-width="1"/>');
      var lab = t > 0 ? "+" + t : String(t);
      if (t === 36) lab = "+36 mo";
      svg.push('<text x="' + x.toFixed(1) + '" y="' + (H - pad.b + 18) + '" font-size="11" text-anchor="' + (t === 36 ? "end" : "middle") + '">' + lab + '</text>');
    });

    /* halving baseline */
    var x0 = X(0);
    svg.push('<line x1="' + x0.toFixed(1) + '" y1="' + pad.t + '" x2="' + x0.toFixed(1) + '" y2="' + (H - pad.b) + '" stroke="#f7931a" stroke-width="1" stroke-dasharray="4 4" opacity="0.55"/>');
    svg.push('<text x="' + (x0 + 6).toFixed(1) + '" y="' + (pad.t + 11) + '" font-size="10.5" fill="#f7931a">Halving</text>');
    var y1 = Y(1);
    svg.push('<line x1="' + pad.l + '" y1="' + y1.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y1.toFixed(1) + '" stroke="#5b6b82" stroke-width="1" stroke-dasharray="2 5" opacity="0.8"/>');

    /* lines */
    series.forEach(function (s) {
      var d = "";
      s.points.forEach(function (p, i) {
        d += (i ? " L" : "M") + X(p.x).toFixed(1) + " " + Y(p.y).toFixed(1);
      });
      svg.push('<path d="' + d + '" fill="none" stroke="' + s.color + '" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/>');
      var last = s.points[s.points.length - 1];
      svg.push('<circle cx="' + X(last.x).toFixed(1) + '" cy="' + Y(last.y).toFixed(1) + '" r="3.4" fill="' + s.color + '"/>');
      svg.push('<circle cx="' + X(s.maxPt.x).toFixed(1) + '" cy="' + Y(s.maxPt.y).toFixed(1) + '" r="3.2" fill="none" stroke="' + s.color + '" stroke-width="1.6"/>');
      /* last-value label */
      var ly = Y(last.y) + (last.y > s.maxPt.y * 0.98 ? -8 : 16);
      svg.push('<text x="' + (X(last.x) - 5).toFixed(1) + '" y="' + ly.toFixed(1) + '" font-size="10.5" text-anchor="end" fill="' + s.color + '" stroke="#0d121c" stroke-width="3.2" paint-order="stroke" stroke-linejoin="round">' + last.y.toFixed(2) + '×</text>');
    });

    svg.push('</svg>');
    host.innerHTML = svg.join("");

    var legend = $("cycLegend");
    if (legend) {
      var html = "";
      series.forEach(function (s) {
        html += '<span class="lg"><i style="background:' + s.color + '"></i>' + s.label +
          ' <b>' + fmtUsdPrice(s.basePrice) + ' → weekly max ' + s.maxPt.y.toFixed(1) + '×</b></span>';
      });
      legend.innerHTML = html;
    }
    var note = $("cycChartNote");
    if (note) {
      note.textContent = (log ? "The vertical axis is logarithmic. " : "The vertical axis is linear. ") +
        "Every line starts at 1.0× on the weekly close before its halving; the circle marks that cycle's highest weekly multiple. The 4th cycle is still running, so it stops today (2026-12-08).";
    }
  }

  function niceTicks(min, max, count) {
    var span = max - min;
    if (!(span > 0)) return [min];
    var step = span / count;
    var mag = Math.pow(10, Math.floor(Math.log10(step)));
    var norm = step / mag;
    var mult = norm <= 1 ? 1 : norm <= 2 ? 2 : norm <= 5 ? 5 : 10;
    step = mult * mag;
    var out = [];
    for (var v = Math.ceil(min / step) * step; v <= max + 1e-9; v += step) out.push(Number(v.toFixed(6)));
    return out;
  }

  /* ticks starting at zero: round the top of the axis to a clean value */
  function niceMax(v, count) {
    if (!(v > 0)) return { max: 1, step: 1, ticks: [0, 1] };
    var raw = v / count;
    var mag = Math.pow(10, Math.floor(Math.log10(raw)));
    var norm = raw / mag;
    var mult = norm <= 1 ? 1 : norm <= 2 ? 2 : norm <= 2.5 ? 2.5 : norm <= 5 ? 5 : 10;
    var step = mult * mag;
    var max = Math.ceil(v / step) * step;
    var ticks = [];
    for (var t = 0; t <= max + 1e-9; t += step) ticks.push(Number(t.toFixed(6)));
    return { max: max, step: step, ticks: ticks };
  }

  /* ---------------------------------------------------------------- simulator */
  function buildMonths() {
    var map = {}, order = [];
    for (var i = 0; i < WEEKS.length; i++) {
      var w = WEEKS[i], key = w.w.slice(0, 7);
      if (!(key in map)) order.push(key);
      map[key] = i;
    }
    var months = [];
    var cycleIdx = {};
    var lastD50 = 0;
    /* 50주선 1차·2차 미분 (주봉 기준, sma50-deriv.js와 같은 정의) */
    var d1W = new Array(WEEKS.length), d1sW = new Array(WEEKS.length), d2W = new Array(WEEKS.length);
    for (var w1 = 1; w1 < WEEKS.length; w1++) {
      if (isNum(WEEKS[w1].m50) && isNum(WEEKS[w1 - 1].m50) && WEEKS[w1 - 1].m50 > 0) {
        d1W[w1] = (WEEKS[w1].m50 / WEEKS[w1 - 1].m50 - 1) * 100;
      }
    }
    for (var w2 = 3; w2 < WEEKS.length; w2++) {
      if (isNum(d1W[w2]) && isNum(d1W[w2 - 1]) && isNum(d1W[w2 - 2]) && isNum(d1W[w2 - 3])) {
        d1sW[w2] = (d1W[w2] + d1W[w2 - 1] + d1W[w2 - 2] + d1W[w2 - 3]) / 4;
      }
    }
    for (var w3 = 4; w3 < WEEKS.length; w3++) {
      if (isNum(d1sW[w3]) && isNum(d1sW[w3 - 1])) d2W[w3] = d1sW[w3] - d1sW[w3 - 1];
    }
    for (var o = 0; o < order.length; o++) {
      var wi = map[order[o]];
      var wk = WEEKS[wi];
      var ci = 0;
      for (var h = 0; h < HALVINGS.length; h++) if (HALVINGS[h].date <= wk.w) ci = h;
      if (wi >= 2 && isNum(wk.m50) && isNum(WEEKS[wi - 1].m50) && isNum(WEEKS[wi - 2].m50)) {
        if (wk.m50 > WEEKS[wi - 1].m50 && WEEKS[wi - 1].m50 > WEEKS[wi - 2].m50) lastD50 = 1;
        else if (wk.m50 < WEEKS[wi - 1].m50 && WEEKS[wi - 1].m50 < WEEKS[wi - 2].m50) lastD50 = -1;
      }
      var m17Val = null, m17PrevVal = null;
      if (wi >= 16) {
        var s17 = 0;
        for (var k17 = wi - 16; k17 <= wi; k17++) s17 += WEEKS[k17].c;
        m17Val = s17 / 17;
      }
      if (wi >= 17) {
        var s17p = 0;
        for (var k17p = wi - 17; k17p <= wi - 1; k17p++) s17p += WEEKS[k17p].c;
        m17PrevVal = s17p / 17;
      }
      months.push({
        idx: months.length,
        key: order[o],
        wi: wi,
        date: wk.w,
        c: wk.c,
        x: wk.x,
        m17: m17Val,
        m17p: m17PrevVal,
        m50: wk.m50,
        d50: lastD50,
        d2: isNum(d2W[wi]) ? d2W[wi] : null,
        cidx: ci,
        ms: calMonths(HALVINGS[ci].date, wk.w)
      });
      cycleIdx[ci] = cycleIdx[ci] || {};
      if (cycleIdx[ci][months[months.length - 1].ms] === undefined) {
        cycleIdx[ci][months[months.length - 1].ms] = months.length - 1;
      }
    }
    SIM.months = months;
    SIM.cycleIdx = cycleIdx;
    SIM.firstDate = months.length ? months[0].date : null;
    SIM.lastDate = months.length ? months[months.length - 1].date : null;
    SIM.years = months.length ? (dateOf(SIM.lastDate) - dateOf(SIM.firstDate)) / (365.25 * DAY_MS) : 0;
    SIM.ready = months.length > 0;
  }

  function makeSim() {
    var s = {
      btc: 0, cash: 0, invested: 0, units: 0, nav: 1, peakNav: 1, mdd: 0,
      buys: 0, sells: 0, p: 0, m: null, plan: null, c0: null, sellIdx: null, blockCycle: null, peakSince: null
    };
    s.buyAll = function () {
      if (s.cash > 0 && s.p > 0) { s.btc += s.cash / s.p; s.cash = 0; s.buys++; }
    };
    s.sellQty = function (q) {
      if (!(q > 0) || !(s.p > 0) || !(s.btc > 0)) return;
      q = Math.min(q, s.btc);
      if (!(q > 0)) return;
      s.btc -= q;
      s.cash += q * s.p;
      s.sells++;
    };
    return s;
  }

  var STRATS = [
    {
      id: "switch", name: "Cycle switch", tag: "buy lows · sell highs",
      rule: "Buys with contributions during months 24–36 after the halving (the low window) and during the six months before the next halving (months 42–47), then sells everything in four tranches across months 15–18 and waits in cash.",
      step: function (s) {
        var ms = s.m.ms;
        if (ms === 0) s.plan = null;
        if (s.plan === null && ms === 15) s.plan = s.btc / 4;
        if (ms >= 15 && ms <= 18 && s.plan !== null) s.sellQty(Math.min(s.plan, s.btc));
        if ((ms >= 24 && ms <= 36) || (ms >= 42 && ms <= 47)) s.buyAll();
      }
    },
    {
      id: "bear", name: "Bear accumulation", tag: "never sells",
      rule: "Buys only during months 18–36 after the halving and never sells. Contributions that arrive outside that window pile up as cash.",
      step: function (s) { if (s.m.ms >= 18 && s.m.ms <= 36) s.buyAll(); }
    },
    {
      id: "deriv50",
      name: (function () {
        var l = String(document.documentElement.lang || "ko").slice(0, 2);
        return l === "en" ? "50W SMA Slope" : l === "de" ? "50W-SMA Steigung" : l === "ja" ? "50週線・微分トレンド" : l === "es" ? "Pendiente SMA 50S" : "50주선 미분 추세";
      })(),
      tag: (function () {
        var l = String(document.documentElement.lang || "ko").slice(0, 2);
        return l === "en" ? "1st Deriv (+/−)" : l === "de" ? "1. Ableitung (+/−)" : l === "ja" ? "1次微分 (+/−)" : l === "es" ? "1.ª deriv. (+/−)" : "1차 미분 (+/−)";
      })(),
      rule: (function () {
        var l = String(document.documentElement.lang || "ko").slice(0, 2);
        if (l === "en") return "Buys and holds while the 50-week SMA 1st derivative (slope) stays positive for 2 consecutive weeks, and sells 100% to cash when it turns negative for 2 consecutive weeks.";
        if (l === "de") return "Kauft und hält, solange die 1. Ableitung (Steigung) des 50-Wochen-SMA zwei Wochen in Folge positiv ist, und verkauft bei zwei negativen Wochen komplett in Bargeld.";
        if (l === "ja") return "50週単純移動平均線の1次微分（傾き）が2週連続プラスに転じると全額買付・保有し、2週連続マイナスに転じると全額売却して現金で待機します。";
        if (l === "es") return "Compra y mantiene mientras la 1.ª derivada (pendiente) de la SMA de 50 semanas es positiva 2 semanas seguidas, y vende el 100% a efectivo al volverse negativa 2 semanas seguidas.";
        return "50주 이동평균선의 1차 미분(기울기)이 2주 연속 플러스(+)로 돌아서면 전액 매수·보유하고, 2주 연속 마이너스(-)로 꺾이면 전량 매도해 현금으로 대기합니다.";
      })(),
      step: function (s) {
        if (s.m.d50 > 0) s.buyAll();
        else if (s.m.d50 < 0 && s.btc > 0) s.sellQty(s.btc);
      }
    },
    {
      id: "cross50",
      name: (function () {
        var l = String(document.documentElement.lang || "ko").slice(0, 2);
        return l === "en" ? "50W SMA Cross" : l === "de" ? "50W-SMA Ausbruch" : l === "ja" ? "50週線ブレイク" : l === "es" ? "Cruce SMA 50S" : "50주선 상향·하향 돌파";
      })(),
      tag: (function () {
        var l = String(document.documentElement.lang || "ko").slice(0, 2);
        return l === "en" ? "Price vs 50W" : l === "de" ? "Kurs vs 50W" : l === "ja" ? "価格 vs 50週線" : l === "es" ? "Precio vs 50S" : "가격 돌파 (±)";
      })(),
      rule: (function () {
        var l = String(document.documentElement.lang || "ko").slice(0, 2);
        if (l === "en") return "Buys 100% when the weekly close crosses above the 50W SMA, and sells 100% to cash when it drops below.";
        if (l === "de") return "Kauft 100%, wenn der Wochenschluss über den 50W-SMA steigt, und verkauft komplett in Bargeld bei Unterschreiten.";
        if (l === "ja") return "週足終値が50週移動平均線を上抜けたら全額買付、下抜けたら全額売却して現金で待機します。";
        if (l === "es") return "Compra el 100% cuando el cierre semanal supera la SMA de 50S, y vende el 100% a efectivo si cae por debajo.";
        return "주봉 종가가 50주 이동평균선을 상향 돌파하면 전액 매수하고, 하향 돌파하면 전량 매도해 현금으로 대기합니다.";
      })(),
      step: function (s) {
        if (!isNum(s.m.m50)) return;
        if (s.m.c > s.m.m50) s.buyAll();
        else if (s.m.c < s.m.m50 && s.btc > 0) s.sellQty(s.btc);
      }
    },
    {
      id: "cross120",
      name: (function () {
        var l = String(document.documentElement.lang || "ko").slice(0, 2);
        return l === "en" ? "120D SMA Cross" : l === "de" ? "120T-SMA Ausbruch" : l === "ja" ? "120日線ブレイク" : l === "es" ? "Cruce SMA 120D" : "120일선 상향·하향 돌파";
      })(),
      tag: (function () {
        var l = String(document.documentElement.lang || "ko").slice(0, 2);
        return l === "en" ? "Price vs 120D" : l === "de" ? "Kurs vs 120T" : l === "ja" ? "価格 vs 120日線" : l === "es" ? "Precio vs 120D" : "가격 120일선 (±)";
      })(),
      rule: (function () {
        var l = String(document.documentElement.lang || "ko").slice(0, 2);
        if (l === "en") return "Buys 100% above the 120-day (~17W) SMA and sells 100% to cash below it.";
        if (l === "de") return "Kauft 100% über dem 120T-SMA (~17W) und verkauft komplett darunter.";
        if (l === "ja") return "120日線(約17週線)を上抜けたら全額買付、下抜けたら全額売却して現金待機します。";
        if (l === "es") return "Compra 100% sobre la SMA de 120 días (~17S) y vende 100% debajo.";
        return "가격이 120일선(약 17주선)을 상향 돌파하면 전액 매수하고, 하향 돌파하면 전량 매도해 현금으로 대기합니다.";
      })(),
      step: function (s) {
        if (!isNum(s.m.m17)) return;
        if (s.m.c > s.m.m17) s.buyAll();
        else if (s.m.c < s.m.m17 && s.btc > 0) s.sellQty(s.btc);
      }
    },
    {
      id: "hybrid",
      name: (function () {
        var l = String(document.documentElement.lang || "ko").slice(0, 2);
        return l === "en" ? "120D + 50W Accel Hybrid" : l === "de" ? "120T + 50W-Beschl. Hybrid" : l === "ja" ? "120日線＋50週線アクセル・ハイブリッド" : l === "es" ? "Híbrido 120D + Acel. 50S" : "120일선+50주선 가속도 하이브리드";
      })(),
      tag: (function () {
        var l = String(document.documentElement.lang || "ko").slice(0, 2);
        return l === "en" ? "Fast in & out" : l === "de" ? "Schnell rein & raus" : l === "ja" ? "素早い出入り" : l === "es" ? "Entra y sale rápido" : "빠른 진입·탈출";
      })(),
      rule: (function () {
        var l = String(document.documentElement.lang || "ko").slice(0, 2);
        if (l === "en") return "Buys 100% when the weekly close is above the 120D (~17W) SMA, that SMA is rising, and the 50W SMA 2nd derivative (acceleration) is positive. Sells 100% to cash when the weekly close falls below the 120D SMA or drops 25% from the highest close since entry.";
        if (l === "de") return "Kauft 100 %, wenn der Wochenschluss über dem 120T-SMA (~17W) liegt, dieser SMA steigt und die 2. Ableitung des 50W-SMA (Beschleunigung) positiv ist. Verkauft komplett in Bargeld, wenn der Wochenschluss unter den 120T-SMA fällt oder 25 % vom höchsten Schluss seit Einstieg nachgibt.";
        if (l === "ja") return "週足終値が120日線（約17週線）の上にあり、120日線が上昇に転じ、50週線の2次微分（加速度）がプラスのときに全額買付・保有します。週足終値が120日線を下回るか、買付後の最高値から25%下落すると全額売却して現金で待機します。";
        if (l === "es") return "Compra el 100% cuando el cierre semanal está sobre la SMA de 120D (~17S), esa SMA sube y la 2.ª derivada (aceleración) de la SMA de 50S es positiva. Vende el 100% a efectivo si el cierre semanal cae bajo la SMA de 120D o baja un 25% desde el máximo cierre desde la entrada.";
        return "주봉 종가가 120일선(약 17주선) 위에 있고 120일선이 상승 전환했으며 50주선 2차 미분(가속도)이 플러스(+)면 전액 매수합니다. 주봉 종가가 120일선을 이탈하거나 매수 후 최고가 대비 25% 하락하면 전량 매도해 현금으로 대기합니다.";
      })(),
      step: function (s) {
        var m = s.m;
        if (!isNum(m.m17) || !isNum(m.m17p) || !isNum(m.d2)) return;
        var sig = m.c > m.m17 && m.m17 > m.m17p && m.d2 > 0;
        if (s.btc <= 0) {
          if (sig && s.cash > 0) { s.buyAll(); s.peakSince = m.c; }
          return;
        }
        if (!isNum(s.peakSince) || m.c > s.peakSince) s.peakSince = m.c;
        if (m.c < m.m17 || m.c <= s.peakSince * 0.75) {
          s.sellQty(s.btc);
          s.peakSince = null;
        } else if (sig && s.cash > 0) {
          s.buyAll();
        }
      }
    },
    {
      id: "dca", name: "Plain DCA", tag: "benchmark",
      rule: "Buys the whole monthly contribution at that month's last weekly close and never sells.",
      step: function (s) { s.buyAll(); }
    },
    {
      id: "custom", name: "Custom", tag: "sliders",
      rule: "",
      step: function (s) {
        var B = opts.B, S = opts.S, m = s.m;
        if (s.c0 === null) {
          if (m.ms >= B && m.ms <= 47 && (s.blockCycle === null || m.cidx > s.blockCycle)) {
            s.c0 = m.cidx;
            var tc = m.cidx + (S >= B ? 0 : 1);
            var byCycle = SIM.cycleIdx[tc];
            s.sellIdx = (byCycle && byCycle[S] !== undefined) ? byCycle[S] : null;
          }
        }
        if (s.c0 !== null && s.sellIdx !== null && m.idx >= s.sellIdx) {
          s.sellQty(s.btc);
          s.blockCycle = s.c0;
          s.c0 = null;
          return;
        }
        if (s.c0 !== null) s.buyAll();
      }
    }
  ];

  function customRuleText() {
    var B = opts.B, S = opts.S;
    var m = SIM.months.length ? SIM.months[SIM.months.length - 1] : null;
    var when = S >= B
      ? "sell everything at month " + S + " after the halving"
      : "sell everything at month " + S + " of the next halving cycle";
    var t = "Start buying at month " + B + " after the halving and " + when + ". After selling, wait for month " + B + " again.";
    if (m && m.cidx === HALVINGS.length - 1) {
      var last = HALVINGS[HALVINGS.length - 1];
      var buyFrom = addMonthsStr(last.date, B);
      var sellAt = addMonthsStr(last.date, S >= B ? S : S + 48);
      t += " In the current cycle that means buying from " + fmtDateKo(buyFrom) + " and selling on " + fmtDateKo(sellAt) + ".";
    }
    return t;
  }

  function addMonthsStr(dateStr, n) {
    var d = dateOf(dateStr);
    var y = d.getUTCFullYear(), m = d.getUTCMonth() + n, day = d.getUTCDate();
    y += Math.floor(m / 12);
    m = ((m % 12) + 12) % 12;
    var dim = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
    return y + "-" + pad2(m + 1) + "-" + pad2(Math.min(day, dim));
  }

  function simulate(strat) {
    var s = makeSim();
    var points = [];
    var cur = opts.currency;
    for (var i = 0; i < SIM.months.length; i++) {
      var m = SIM.months[i];
      s.m = m;
      s.p = priceOf(m, cur);
      var amt = (i === 0) ? opts.initial : opts.monthly;
      if (amt > 0) {
        if (s.units <= 0) {
          s.units = amt;
        } else {
          var navBefore = (s.btc * s.p + s.cash) / s.units;
          if (navBefore > 0) s.units += amt / navBefore;
        }
        s.cash += amt;
        s.invested += amt;
      }
      strat.step(s);
      var v = s.btc * s.p + s.cash;
      var nav = s.units > 0 ? v / s.units : 1;
      if (nav > s.peakNav) s.peakNav = nav;
      var dd = s.peakNav > 0 ? (nav / s.peakNav - 1) * 100 : 0;
      if (dd < s.mdd) s.mdd = dd;
      points.push({ d: m.date, v: v, inv: s.invested, nav: nav });
    }
    var last = points.length ? points[points.length - 1] : null;
    var finalV = last ? last.v : 0;
    var ret = s.invested > 0 ? (finalV / s.invested - 1) * 100 : 0;
    var cagr = (SIM.years > 0.5 && s.invested > 0 && finalV > 0)
      ? (Math.pow(finalV / s.invested, 1 / SIM.years) - 1) * 100 : null;
    return {
      id: strat.id,
      name: strat.id === "custom" ? "Custom" : strat.name,
      tag: strat.id === "custom" ? (opts.B + "→" + opts.S + " mo") : strat.tag,
      rule: strat.id === "custom" ? customRuleText() : strat.rule,
      color: SERIES_COLOR[strat.id],
      points: points,
      invested: s.invested,
      finalValue: finalV,
      profit: finalV - s.invested,
      ret: ret,
      cagr: cagr,
      mdd: s.mdd,
      cash: s.cash,
      cashWeight: finalV > 0 ? (s.cash / finalV) * 100 : 0,
      btc: s.btc,
      buys: s.buys,
      sells: s.sells
    };
  }

  function runAll() {
    lastResults = STRATS.map(simulate);
    return lastResults;
  }

  function selected() {
    for (var i = 0; i < lastResults.length; i++) if (lastResults[i].id === opts.preset) return lastResults[i];
    return lastResults[0];
  }

  function renderSim() {
    if (!SIM.ready) return;
    runAll();
    var r = selected();
    var cur = opts.currency;

    setText("hvSimFinal", fmtMoney(r.finalValue, cur));
    setText("hvSimFinalFull", fmtMoneyFull(r.finalValue, cur));
    setText("hvSimInvested", fmtMoney(r.invested, cur));
    setText("hvSimProfit", fmtMoney(r.profit, cur));
    setText("hvSimRet", fmtPct(r.ret, 1));
    setText("hvSimCagr", r.cagr === null ? "—" : fmtPct(r.cagr, 1));
    setText("hvSimMdd", r.mdd.toFixed(1) + "%");
    setText("hvSimCash", r.cashWeight.toFixed(0) + "%");
    setText("hvSimTrades", r.buys + " buys · " + r.sells + " sells");
    setText("hvSimYears", SIM.years.toFixed(1) + " years (" + fmtDateKo(SIM.firstDate) + " – " + fmtDateKo(SIM.lastDate) + ")");
    var ruleEl = $("hvSimRule");
    if (ruleEl) ruleEl.innerHTML = "<strong>" + r.name + "</strong> · " + r.rule;
    setText("hvSimBtc", r.btc > 0 ? r.btc.toFixed(4) + " BTC" : "0 BTC");

    var retEl = $("hvSimFinal");
    if (retEl) retEl.className = "big-money" + (r.profit < 0 ? " is-down" : "");

    /* table */
    var tbody = $("hvRows");
    if (tbody) {
      var html = "";
      lastResults.forEach(function (x) {
        html += '<tr' + (x.id === opts.preset ? ' class="is-current"' : "") + ">" +
          '<td><strong>' + x.name + '</strong><br><span class="tiny muted">' + (x.id === "custom" ? "buy +" + opts.B + " mo · sell +" + opts.S + " mo" : x.tag) + "</span></td>" +
          '<td class="num">' + fmtMoney(x.invested, cur) + "</td>" +
          '<td class="num">' + fmtMoney(x.finalValue, cur) + "</td>" +
          '<td class="num ' + (x.ret >= 0 ? "up" : "down") + '">' + fmtPct(x.ret, 1) + "</td>" +
          '<td class="num">' + (x.cagr === null ? "—" : fmtPct(x.cagr, 1)) + "</td>" +
          '<td class="num down">' + x.mdd.toFixed(1) + "%</td>" +
          '<td class="num">' + x.cashWeight.toFixed(0) + "%</td>" +
          "</tr>";
      });
      tbody.innerHTML = html;
    }

    renderSimChart();
    renderCustomNote();
  }

  function renderCustomNote() {
    var note = $("hvCustomNote");
    if (note) note.textContent = customRuleText();
  }

  function renderSimChart() {
    var host = $("hvChartBox");
    if (!host) return;
    var cur = opts.currency;
    var W = Math.max(320, Math.round(host.clientWidth || 860));
    var compact = W < 540;
    var H = compact ? 260 : 340;
    var pad = { l: compact ? 42 : 62, r: 16, t: 16, b: 34 };
    var n = SIM.months.length;
    if (!n) return;

    var maxV = 0;
    lastResults.forEach(function (r) {
      r.points.forEach(function (p) {
        var mult = p.inv > 0 ? p.v / p.inv : 0;
        if (mult > maxV) maxV = mult;
      });
    });
    maxV = Math.max(1.2, Math.ceil(maxV * 1.06));

    function X(i) { return pad.l + (i / (n - 1)) * (W - pad.l - pad.r); }
    function Y(mult) { return pad.t + (1 - clamp(mult, 0, maxV) / maxV) * (H - pad.t - pad.b); }

    var svg = [];
    svg.push('<svg viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="Portfolio value multiple of each strategy compared with the money invested">');

    var nice = niceMax(maxV, compact ? 3 : 4);
    maxV = nice.max;
    var ticks = nice.ticks;
    ticks.forEach(function (t) {
      var y = Y(t);
      svg.push('<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) + '" stroke="#1a2436" stroke-width="1"/>');
      svg.push('<text x="' + (pad.l - 9) + '" y="' + (y + 4).toFixed(1) + '" font-size="11" text-anchor="end">' + t.toFixed(0) + "×</text>");
    });

    /* year ticks */
    var lastYear = 0;
    for (var i = 0; i < n; i++) {
      var y = Number(SIM.months[i].date.slice(0, 4));
      if (y !== lastYear && (y % (compact ? 4 : 2) === 1 || i === 0)) {
        lastYear = y;
        var x = X(i);
        svg.push('<line x1="' + x.toFixed(1) + '" y1="' + pad.t + '" x2="' + x.toFixed(1) + '" y2="' + (H - pad.b) + '" stroke="#141d2d" stroke-width="1"/>');
        svg.push('<text x="' + x.toFixed(1) + '" y="' + (H - pad.b + 17) + '" font-size="11" text-anchor="middle">' + y + "</text>");
      }
    }

    /* 1.0× baseline */
    svg.push('<line x1="' + pad.l + '" y1="' + Y(1).toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + Y(1).toFixed(1) + '" stroke="#5b6b82" stroke-width="1" stroke-dasharray="2 5"/>');

    lastResults.forEach(function (r) {
      var d = "";
      r.points.forEach(function (p, k) {
        var mult = p.inv > 0 ? p.v / p.inv : 0;
        d += (k ? " L" : "M") + X(k).toFixed(1) + " " + Y(mult).toFixed(1);
      });
      var hi = r.id === opts.preset;
      svg.push('<path d="' + d + '" fill="none" stroke="' + r.color + '" stroke-width="' + (hi ? 2.6 : 1.7) + '" opacity="' + (hi ? 1 : 0.72) + '" stroke-linejoin="round" stroke-linecap="round"/>');
      var lp = r.points[r.points.length - 1];
      var lm = lp.inv > 0 ? lp.v / lp.inv : 0;
      svg.push('<circle cx="' + X(n - 1).toFixed(1) + '" cy="' + Y(lm).toFixed(1) + '" r="' + (hi ? 3.6 : 2.8) + '" fill="' + r.color + '"/>');
    });

    svg.push('<text x="' + (W - pad.r) + '" y="' + (pad.t - 2) + '" font-size="10.5" text-anchor="end">Value ÷ money invested</text>');
    svg.push("</svg>");
    host.innerHTML = svg.join("");

    var legend = $("simLegend");
    if (legend) {
      var html = "";
      lastResults.forEach(function (r) {
        html += '<span class="lg"><i style="background:' + r.color + '"></i>' + r.name +
          " <b>" + fmtPct(r.ret, 0) + "</b></span>";
      });
      legend.innerHTML = html;
    }
    var note = $("simChartNote");
    if (note) {
      note.textContent = "The vertical axis is portfolio value divided by the money invested up to that point. " +
        "All four strategies receive the same initial capital and monthly contribution; only the timing of buys and sells differs.";
    }
  }

  var resizeTimer = null;
  function bindResize() {
    if (!window.addEventListener) return;
    window.addEventListener("resize", function () {
      if (resizeTimer) clearTimeout(resizeTimer);
      resizeTimer = setTimeout(function () {
        if (!WEEKS.length) return;
        renderCycleChart();
        renderSimChart();
      }, 220);
    });
  }

  /* ---------------------------------------------------------------- settings */
  function saveSettings() {
    try {
      localStorage.setItem(STORE, JSON.stringify(opts));
    } catch (e) { /* ignore when storage is unavailable */ }
  }
  function loadSettings() {
    try {
      var raw = localStorage.getItem(STORE);
      if (!raw) return;
      var o = JSON.parse(raw);
      if (!o || typeof o !== "object") return;
      if (o.currency === "usd" || o.currency === "krw") opts.currency = o.currency;
      if (o.scale === "log" || o.scale === "linear") opts.scale = o.scale;
      if (typeof o.preset === "string") opts.preset = o.preset;
      if (isNum(o.initial)) opts.initial = o.initial;
      if (isNum(o.monthly)) opts.monthly = o.monthly;
      if (isNum(o.B)) opts.B = clamp(Math.round(o.B), 0, 36);
      if (isNum(o.S)) opts.S = clamp(Math.round(o.S), 0, 30);
    } catch (e) { /* ignore */ }
  }

  function syncControls() {
    var radios = document.querySelectorAll('input[name="hvPreset"]');
    for (var i = 0; i < radios.length; i++) radios[i].checked = radios[i].value === opts.preset;
    var curs = document.querySelectorAll('input[name="hvCurrency"]');
    for (var j = 0; j < curs.length; j++) curs[j].checked = curs[j].value === opts.currency;
    var scales = document.querySelectorAll('input[name="cycScale"]');
    for (var k = 0; k < scales.length; k++) scales[k].checked = scales[k].value === opts.scale;

    var ini = $("hvInitial"), mon = $("hvMonthly");
    if (ini) ini.value = opts.initial;
    if (mon) mon.value = opts.monthly;

    var bR = $("hvBuyFrom"), bN = $("hvBuyFromNum"), sR = $("hvSellAt"), sN = $("hvSellAtNum");
    if (bR) bR.value = opts.B;
    if (bN) bN.value = opts.B;
    if (sR) sR.value = opts.S;
    if (sN) sN.value = opts.S;

    var unitLabels = document.querySelectorAll("[data-hv-unit]");
    for (var u = 0; u < unitLabels.length; u++) {
      unitLabels[u].textContent = opts.currency === "usd" ? "USD" : "KRW";
    }

    toggleCustom();
  }

  function toggleCustom() {
    var box = $("hvCustom");
    if (box) {
      if (opts.preset === "custom") box.removeAttribute("hidden");
      else box.setAttribute("hidden", "hidden");
    }
    var pick = $("hvPresetRule");
    if (pick) {
      for (var i = 0; i < STRATS.length; i++) {
        if (STRATS[i].id === opts.preset) {
          pick.textContent = STRATS[i].id === "custom" ? customRuleText() : STRATS[i].rule;
        }
      }
    }
  }

  function onCurrencyChange(cur) {
    if (cur === opts.currency) return;
    var prev = opts.currency;
    opts.currency = cur;
    if (opts.initial === MONEY[prev].initial && opts.monthly === MONEY[prev].monthly) {
      opts.initial = MONEY[cur].initial;
      opts.monthly = MONEY[cur].monthly;
    }
    var ini = $("hvInitial"), mon = $("hvMonthly");
    if (ini) ini.value = opts.initial;
    if (mon) mon.value = opts.monthly;
    var unitLabels = document.querySelectorAll("[data-hv-unit]");
    for (var u = 0; u < unitLabels.length; u++) {
      unitLabels[u].textContent = cur === "usd" ? "USD" : "KRW";
    }
    saveSettings();
    renderSim();
  }

  function bind() {
    document.addEventListener("change", function (e) {
      var t = e.target;
      if (!t || !t.name) return;
      if (t.name === "hvPreset") { opts.preset = t.value; toggleCustom(); saveSettings(); renderSim(); }
      else if (t.name === "hvCurrency") { onCurrencyChange(t.value); }
      else if (t.name === "cycScale") { opts.scale = t.value; saveSettings(); renderCycleChart(); }
    });

    var ini = $("hvInitial"), mon = $("hvMonthly");
    function readMoney(el, key, min, max) {
      if (!el) return;
      el.addEventListener("input", function () {
        var v = Number(String(el.value).replace(/[^0-9.]/g, ""));
        if (!isNum(v)) return;
        opts[key] = clamp(v, min, max);
        saveSettings();
        renderSim();
      });
      el.addEventListener("blur", function () {
        el.value = opts[key];
      });
    }
    readMoney(ini, "initial", 0, 1000000000000);
    readMoney(mon, "monthly", 0, 1000000000);

    function linkRange(rangeId, numId, key, min, max) {
      var r = $(rangeId), nm = $(numId);
      function apply(v) {
        v = clamp(Math.round(v), min, max);
        opts[key] = v;
        if (r) r.value = v;
        if (nm) nm.value = v;
        saveSettings();
        renderSim();
      }
      if (r) r.addEventListener("input", function () { apply(Number(r.value)); });
      if (nm) {
        nm.addEventListener("input", function () {
          var v = Number(String(nm.value).replace(/[^0-9]/g, ""));
          if (isNum(v)) apply(v);
        });
      }
    }
    linkRange("hvBuyFrom", "hvBuyFromNum", "B", 0, 36);
    linkRange("hvSellAt", "hvSellAtNum", "S", 0, 30);

    var reset = $("hvReset");
    if (reset) {
      reset.addEventListener("click", function () {
        opts.preset = "switch";
        opts.currency = "krw";
        opts.initial = MONEY.krw.initial;
        opts.monthly = MONEY.krw.monthly;
        opts.B = 24;
        opts.S = 15;
        saveSettings();
        syncControls();
        renderSim();
      });
    }
  }

  /* ---------------------------------------------------------------- boot */
  function init() {
    els.sim = $("simulator");
    if (!els.sim) return;

    loadSettings();
    syncControls();
    bind();
    bindResize();
    loadCountdown();
    renderCountdown(HALVING_BLOCK_FROM +
      Math.floor((Date.now() - Date.parse(HALVING_DATE_FROM + "T00:00:00Z")) / BLOCK_MS), false, 10);

    if (!window.fetch) {
      setText("hvSimRule", "This browser cannot run the simulator.");
      return;
    }

    fetch(DATA_URL, { cache: "no-cache" })
      .then(function (res) {
        if (!res.ok) throw new Error("HTTP " + res.status);
        return res.json();
      })
      .then(function (data) {
        if (!data || !data.weeks || !data.weeks.length) throw new Error("unexpected data format");
        META = data.meta || {};
        WEEKS = data.weeks.filter(function (w) {
          return w && typeof w.w === "string" && isNum(w.c) && isNum(w.x);
        });
        if (!WEEKS.length) throw new Error("no usable weekly candles");
        buildMonths();
        renderCycleChart();
        renderSim();
        window.BTCHalving.ready = true;
        try {
          document.dispatchEvent(new CustomEvent("btc:halving-ready"));
        } catch (e) { /* old browsers */ }
      })
      .catch(function (err) {
        setText("hvSimRule", "Could not load the historical price data. Reload or try again in a moment.");
        var host = $("cycChartBox");
        if (host) host.innerHTML = '<p class="small muted">Could not load the historical price data.</p>';
        if (window.console && console.warn) console.warn("[halving]", err);
      });

    /* for QA and debugging */
    window.BTCHalving = {
      opts: opts,
      ready: false,
      results: function () { return lastResults; },
      simulate: runAll,
      setOpts: function (o) {
        for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) opts[k] = o[k];
        renderSim();
      },
      phaseOf: phaseOf,
      months: function () { return SIM.months; }
    };
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
