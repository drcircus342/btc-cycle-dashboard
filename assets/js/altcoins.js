/* ==========================================================================
   altcoins.js — 알트코인 시총 TOP 30 · 최근 10일 수익률 (altcoins.html)
   · 스냅샷(assets/data/altcoins-snapshot.json)을 먼저 그려 두고,
     CoinGecko markets 1회 호출로 실시간 시총 순위·가격을 덮어쓴다(429 회피).
   · 10일 수익률 = 실시간 가격 ÷ 스냅샷의 10일 전 일봉 종가 − 1
   · 모든 계산은 브라우저에서만 수행합니다. 서버로 아무것도 보내지 않습니다.
   ========================================================================== */
(function () {
  "use strict";

  var CG_URL = "https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&order=market_cap_desc" +
    "&per_page=250&page=1&price_change_percentage=24h,7d&sparkline=false";
  var PP_URL = "https://api.coinpaprika.com/v1/tickers?limit=300";
  var GLOBAL_URL = "https://api.coingecko.com/api/v3/global";
  var TOP = 30;
  var REFRESH_MS = 180000;
  var TIMEOUT_MS = 12000;

  /* ---------------- 화면 문구 ---------------- */
  /* @@ALT-STR@@ */
  var STR = {
    lang: "ko",
    snap: "assets/data/altcoins-snapshot.json",
    loading: "시세를 불러오는 중…",
    live: "실시간",
    snapshot: "기준 데이터(마지막 성공값)",
    updated: "갱신",
    basis: "10일 전 종가",
    liveFail: "저장된 스냅샷 기준",
    empty: "조건에 맞는 코인이 없습니다",
    up: "상승 · 30개 중",
    median: "중간값",
    best: "최대 상승",
    domHigh: "높을수록 알트에 불리",
    fdv: "FDV",
    circ: "유통",
    rank: "순위",
    price: "현재가",
    cap: "시가총액",
    d10: "10일",
    d1: "24시간",
    ath: "고점 대비",
    spark: "10일 흐름",
    riskMeme: "밈·고변동",
    riskHigh: "고위험",
    riskLowLiq: "유동성 낮음",
    trJo: "조",
    trEok: "억",
    trMan: "만",
    won: "원",
    noBasis: "기준가 없음",
    pending: "{n}개 10일 전 가격 집계 대기"
  };
  /* @@ALT-STR-END@@ */

  /* ---------------- 제외 규칙 (스냅샷과 같은 기준) ---------------- */
  var STABLE = "USDT USDC USDS USDE DAI FDUSD TUSD USDP GUSD FRAX LUSD PYUSD RLUSD USDG USD1 USDY USYC USDF USDD USDB USDX USD0 SUSDE SUSDS CRVUSD GHO EURC EURS EURSAFO USDT0 BFUSD U OUSD BUIDL FIGR_HELOC USTB USCC WUSD AUSD DOLA MIM ALUSD XUSD VAI USDH SUSD ZCHF AID YUSD MSUSD USR";
  var GOLD = "XAUT PAXG KAU XAU XAUM DGX GOLD";
  var WRAPPED = "WBTC CBBTC TBTC LBTC KBTC WETH WBETH STETH WSTETH RETH CBETH WEETH";
  function inSet(set, sym) { return (" " + set + " ").indexOf(" " + sym + " ") !== -1; }
  function isStable(sym, price, c24, c7) {
    if (inSet(STABLE, sym) || inSet(GOLD, sym) || inSet(WRAPPED, sym)) return true;
    if (!isNum(price)) return false;
    if (price >= 0.97 && price <= 1.03 && Math.abs(c24 || 0) < 0.6 && Math.abs(c7 || 0) < 1.2) return true;
    if (price >= 1 && price <= 1.2 && Math.abs(c7 || 0) < 0.4) return true;
    return false;
  }

  /* ---------------- 상태 ---------------- */
  var S = {
    snap: null,
    coins: [],
    bySymbol: {},
    byName: {},
    fx: null,
    cur: "usd",
    sort: "cap",
    cat: "all",
    q: "",
    mode: "loading",
    updatedAt: null,
    dom: null,
    timer: null
  };

  function isNum(v) { return typeof v === "number" && isFinite(v); }
  /* 10일 전 종가가 아직 없는 코인 수를 한 줄 안내 문구로 */
  function pendingNote(n) { return STR.pending.replace("{n}", n); }
  function $(id) { return document.getElementById(id); }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function ymd(iso) { return String(iso || "").slice(0, 10).replace(/-/g, "."); }
  function hhmm(d) {
    var t = d || new Date();
    return ("0" + t.getHours()).slice(-2) + ":" + ("0" + t.getMinutes()).slice(-2);
  }

  /* ---------------- 숫자 포맷 ---------------- */
  function fmtUsd(v) {
    if (!isNum(v)) return "—";
    var a = Math.abs(v), d;
    if (a >= 1000) d = 0;
    else if (a >= 10) d = 2;
    else if (a >= 0.1) d = 3;
    else if (a >= 0.001) d = 4;
    else if (a >= 0.00001) d = 6;
    else d = 8;
    return "$" + v.toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d });
  }
  function fmtUsdCap(v) {
    if (!isNum(v)) return "—";
    if (v >= 1e12) return "$" + (v / 1e12).toFixed(2) + "T";
    if (v >= 1e9) return "$" + (v / 1e9).toFixed(1) + "B";
    if (v >= 1e6) return "$" + (v / 1e6).toFixed(0) + "M";
    return "$" + Math.round(v / 1e3) + "K";
  }
  /* 원화 표기: 1조 이상은 조, 1억 이상은 억, 그 아래는 만 단위. */
  /* @@ALT-KRW@@ */
  function fmtKrwPrice(v) {
    if (!isNum(v)) return "—";
    var k = v * (S.fx || 0);
    if (!k) return "—";
    if (k < 1) return "₩" + k.toLocaleString("ko-KR", { maximumFractionDigits: 4 });
    if (k < 10) return "₩" + k.toLocaleString("ko-KR", { maximumFractionDigits: 2 });
    return "₩" + Math.round(k).toLocaleString("ko-KR");
  }
  function fmtKrwCap(v) {
    if (!isNum(v)) return "—";
    var k = v * (S.fx || 0);
    if (!k) return "—";
    if (k >= 1e12) {
      var jo = k / 1e12;
      return (jo >= 10 ? Math.round(jo) : jo.toFixed(1)) + STR.trJo;
    }
    if (k >= 1e8) return Math.round(k / 1e8).toLocaleString("ko-KR") + STR.trEok;
    return Math.round(k / 1e4).toLocaleString("ko-KR") + STR.trMan;
  }
  /* @@ALT-KRW-END@@ */
  function money(v, isCap) {
    if (S.cur === "krw") return isCap ? fmtKrwCap(v) : fmtKrwPrice(v);
    return isCap ? fmtUsdCap(v) : fmtUsd(v);
  }
  function fmtPct(v, digits) {
    if (!isNum(v)) return "—";
    var d = digits === undefined ? 2 : digits;
    return (v > 0 ? "+" : "") + v.toFixed(d) + "%";
  }
  function cls(v) { return !isNum(v) ? "" : v > 0 ? "up" : v < 0 ? "down" : ""; }

  /* ---------------- 스파크라인 ---------------- */
  function sparkSvg(series) {
    var pts = [];
    for (var i = 0; i < series.length; i++) if (isNum(series[i])) pts.push(series[i]);
    if (pts.length < 2) return "";
    var min = Math.min.apply(null, pts), max = Math.max.apply(null, pts);
    var W = 96, H = 28, P = 3;
    var span = max - min || 1;
    var step = (W - P * 2) / (pts.length - 1);
    var d = "";
    for (var j = 0; j < pts.length; j++) {
      var x = P + step * j;
      var y = H - P - ((pts[j] - min) / span) * (H - P * 2);
      d += (j ? "L" : "M") + x.toFixed(1) + " " + y.toFixed(1);
    }
    var lastX = (P + step * (pts.length - 1)).toFixed(1);
    var lastY = (H - P - ((pts[pts.length - 1] - min) / span) * (H - P * 2)).toFixed(1);
    var dir = pts[pts.length - 1] >= pts[0] ? "up" : "down";
    return '<span class="alt-spark ' + dir + '"><svg width="' + W + '" height="' + H +
      '" viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="' + STR.spark + '">' +
      '<path class="ln" d="' + d + '"/><circle class="dot-end" cx="' + lastX + '" cy="' + lastY + '" r="1.9"/></svg></span>';
  }

  /* ---------------- 스냅샷 → 코인 레코드 ---------------- */
  function fromSnapshot() {
    var snap = S.snap;
    var out = [];
    for (var i = 0; i < snap.coins.length; i++) {
      var c = snap.coins[i];
      out.push(rec(c, {
        price: c.price, cap: c.market_cap, fdv: c.fdv, ch24: c.change_24h,
        ch7: c.change_7d, athChg: c.ath_change, ch10: c.change_10d, basis: c.price_basis,
        series: sparkSeries(c.spark, null)
      }, false, c.rank));
    }
    return out.slice(0, TOP);
  }

  function rec(s, live, isLive, rank) {
    var o = {
      rank: rank || s.rank || 0,
      sym: s.symbol,
      name: s.name,
      cat: s.category,
      catKo: s.category_label,
      catEn: s.category_label_en || s.category_label,
      risk: s.risk || null,
      price: live.price,
      cap: live.cap,
      fdv: live.fdv,
      ch24: live.ch24,
      ch7: live.ch7,
      athChg: live.athChg,
      basis: live.basis,
      basisDate: s.basis_date,
      series: live.series,
      live: !!isLive
    };
    o.ch10 = isNum(o.basis) && isNum(o.price) && o.basis > 0
      ? (o.price / o.basis - 1) * 100
      : (isNum(live.ch10) ? live.ch10 : null);
    o.label = STR.lang === "en" ? o.catEn : o.catKo;
    return o;
  }

  function sparkSeries(spark, livePrice) {
    var out = [];
    for (var i = 0; i < (spark || []).length; i++) if (isNum(spark[i].p)) out.push(spark[i].p);
    if (isNum(livePrice)) out.push(livePrice);
    return out;
  }

  /* ---------------- 실시간 데이터 ---------------- */
  function fetchJson(url) {
    return new Promise(function (resolve, reject) {
      if (!window.fetch) { reject(new Error("no fetch")); return; }
      var done = false;
      var ctrl = window.AbortController ? new AbortController() : null;
      var timer = setTimeout(function () {
        if (done) return;
        done = true;
        if (ctrl) ctrl.abort();
        reject(new Error("timeout"));
      }, TIMEOUT_MS);
      fetch(url, { cache: url.indexOf("assets/data/") >= 0 ? "default" : "no-store", signal: ctrl ? ctrl.signal : undefined })
        .then(function (r) {
          if (!r.ok) throw new Error("HTTP " + r.status);
          return r.json();
        })
        .then(function (j) {
          if (done) return;
          done = true;
          clearTimeout(timer);
          resolve(j);
        })
        .catch(function (e) {
          if (done) return;
          done = true;
          clearTimeout(timer);
          reject(e);
        });
    });
  }

  /* 데이터 소스마다 다른 티커 표기를 스냅샷 기준으로 맞춘다. */
  var ALIAS = { TON: "GRAM", MATIC: "POL", RNDR: "RENDER", XBT: "BTC" };

  /* 스냅샷에 없는 코인이 실시간 상위 30위로 들어오면 기준가 없이 표에 남긴다. */
  function find(sym, name) {
    var k = ALIAS[sym] || sym;
    if (S.bySymbol[k]) return S.bySymbol[k];
    var n = String(name || "").toLowerCase();
    return n && S.byName[n] ? S.byName[n] : null;
  }

  function stub(sym, name) {
    return {
      symbol: sym, name: name || sym, category: "Etc",
      category_label: "기타 · 분류 없음", category_label_en: "Other",
      risk: null, price_basis: null, spark: [], rank: 0
    };
  }

  function liveFromGecko(list) {
    var rows = [];
    for (var i = 0; i < list.length; i++) {
      var c = list[i];
      var sym = String(c.symbol || "").toUpperCase();
      if (!sym || sym === "BTC") continue;
      if (!isNum(c.market_cap) || c.market_cap <= 0) continue;
      if (isStable(sym, c.current_price, c.price_change_percentage_24h, c.price_change_percentage_7d_in_currency)) continue;
      rows.push(c);
    }
    rows.sort(function (a, b) { return b.market_cap - a.market_cap; });
    return rows.slice(0, TOP).map(function (c, idx) {
      var sym = String(c.symbol).toUpperCase();
      var s = find(sym, c.name) || stub(sym, c.name);
      return rec(s, {
        price: c.current_price,
        cap: c.market_cap,
        fdv: c.fully_diluted_valuation,
        ch24: c.price_change_percentage_24h,
        ch7: c.price_change_percentage_7d_in_currency,
        athChg: c.ath_change_percentage,
        basis: s.price_basis,
        series: sparkSeries(s.spark, c.current_price)
      }, true, idx + 1);
    }).filter(Boolean);
  }

  function liveFromPaprika(list) {
    var rows = [];
    for (var i = 0; i < list.length; i++) {
      var t = list[i];
      var q = t && t.quotes && t.quotes.USD;
      if (!q) continue;
      var sym = String(t.symbol || "").toUpperCase();
      if (!sym || sym === "BTC") continue;
      if (!isNum(q.market_cap) || q.market_cap <= 0) continue;
      if (isStable(sym, q.price, q.percent_change_24h, q.percent_change_7d)) continue;
      rows.push({
        sym: sym, name: t.name, cap: q.market_cap, price: q.price,
        ch24: q.percent_change_24h, ch7: q.percent_change_7d,
        athChg: q.percent_from_price_ath
      });
    }
    rows.sort(function (a, b) { return b.cap - a.cap; });
    return rows.slice(0, TOP).map(function (c, idx) {
      var s = find(c.sym, c.name) || stub(c.sym, c.name);
      return rec(s, {
        price: c.price, cap: c.cap, fdv: s.fdv || null, ch24: c.ch24, ch7: c.ch7,
        athChg: c.athChg, basis: s.price_basis, series: sparkSeries(s.spark, c.price)
      }, true, idx + 1);
    }).filter(Boolean);
  }

  function loadLive() {
    return fetchJson(CG_URL)
      .then(function (list) {
        var coins = liveFromGecko(list || []);
        if (!coins.length) throw new Error("empty");
        return coins;
      })
      .catch(function (e) {
        if (window.console && console.warn) console.warn("[altcoins] CoinGecko", e);
        return fetchJson(PP_URL).then(function (list) { return liveFromPaprika(list || []); });
      });
  }

  function loadDom() {
    return fetchJson(GLOBAL_URL)
      .then(function (j) {
        var v = j && j.data && j.data.market_cap_percentage && j.data.market_cap_percentage.btc;
        if (isNum(v)) return v;
        return null;
      })
      .catch(function () { return null; });
  }

  function loadFx() {
    /* 환율은 fx.js 공유 캐시를 쓴다(메인·고점 페이지와 같은 값). */
    if (!window.FX) return Promise.resolve(null);
    return window.FX.load().then(function (f) { return f && f.rate ? f.rate : null; });
  }

  /* ---------------- 렌더 ---------------- */
  function visible() {
    var q = S.q.trim().toLowerCase();
    var out = [];
    for (var i = 0; i < S.coins.length; i++) {
      var c = S.coins[i];
      if (S.cat !== "all") {
        var ok = false;
        if (S.cat === "l1") ok = c.cat === "L1" || c.cat === "L2" || c.cat === "Infra";
        else if (S.cat === "defi") ok = c.cat === "DeFi";
        else if (S.cat === "ai") ok = c.cat === "AI";
        else if (S.cat === "risk") ok = c.cat === "Meme" || !!c.risk;
        if (!ok) continue;
      }
      if (q && (c.sym.toLowerCase().indexOf(q) === -1 && c.name.toLowerCase().indexOf(q) === -1)) continue;
      out.push(c);
    }
    out.sort(function (a, b) {
      if (S.sort === "ret") {
        if (!isNum(a.ch10)) return 1;
        if (!isNum(b.ch10)) return -1;
        return b.ch10 - a.ch10;
      }
      if (S.sort === "dd") {
        if (!isNum(a.athChg)) return 1;
        if (!isNum(b.athChg)) return -1;
        return a.athChg - b.athChg;
      }
      return (b.cap || 0) - (a.cap || 0);
    });
    return out;
  }

  function riskBadge(c) {
    if (!c.risk) return "";
    var t = c.risk === "meme" ? STR.riskMeme : c.risk === "low-liq" ? STR.riskLowLiq : STR.riskHigh;
    return '<span class="alt-badge' + (c.risk === "meme" ? " is-meme" : "") + '">' + t + "</span>";
  }

  function capCell(c) {
    var parts = ['<span class="num">' + money(c.cap, true) + "</span>"];
    if (isNum(c.fdv) && c.fdv > 0 && c.cap > 0) {
      var ratio = (c.cap / c.fdv) * 100;
      parts.push('<span class="alt-cap-sub">' + STR.fdv + " " + money(c.fdv, true) +
        (ratio < 99.5 ? " · " + STR.circ + " " + Math.round(ratio) + "%" : "") + "</span>");
    }
    return parts.join("");
  }

  function render() {
    var list = visible();
    var body = $("altRows");
    var cards = $("altCards");
    var rows = [], cardHtml = [];

    if (!list.length) {
      var msg = '<tr><td colspan="8" class="alt-empty">' + STR.empty + "</td></tr>";
      if (body) body.innerHTML = msg;
      if (cards) cards.innerHTML = '<div class="alt-empty">' + STR.empty + "</div>";
      renderKpis();
      return;
    }

    for (var i = 0; i < list.length; i++) {
      var c = list[i];
      var rank = c.rank || i + 1;
      rows.push(
        '<tr class="' + (rank <= 3 ? "is-top3" : "") + '">' +
          '<td><span class="alt-rank">' + rank + "</span></td>" +
          '<td><div class="alt-coin-cell"><span class="alt-tick" aria-hidden="true">' + esc(c.sym.slice(0, 4)) + "</span>" +
            '<span><span class="alt-nm">' + esc(c.sym) + " " + riskBadge(c) + '</span>' +
            '<span class="alt-sub">' + esc(c.name) + " · " + esc(c.label) + "</span></span></div></td>" +
          '<td class="num">' + money(c.price, false) + "</td>" +
          "<td>" + capCell(c) + "</td>" +
          '<td class="num ' + cls(c.ch10) + '">' + fmtPct(c.ch10) + "</td>" +
          '<td class="num ' + cls(c.ch24) + '">' + fmtPct(c.ch24) + "</td>" +
          '<td class="num ' + (isNum(c.athChg) && c.athChg < -80 ? "down" : "") + '">' +
            (isNum(c.athChg) ? fmtPct(c.athChg, 1) : "—") + "</td>" +
          "<td>" + sparkSvg(c.series) + "</td>" +
        "</tr>"
      );

      cardHtml.push(
        '<div class="alt-card">' +
          '<div class="alt-card-top">' +
            '<span class="alt-rank">' + rank + "</span>" +
            '<span class="alt-card-id"><b>' + esc(c.sym) + "</b><span>" + esc(c.name) + " · " + esc(c.label) + riskBadge(c) + "</span></span>" +
            '<span class="alt-card-price">' + money(c.price, false) + "</span>" +
          "</div>" +
          '<div class="alt-card-mid"><span class="alt-cat-line">' + STR.cap + " " + money(c.cap, true) +
            (isNum(c.fdv) && c.fdv > 0 ? " · " + STR.fdv + " " + money(c.fdv, true) : "") + "</span>" +
            sparkSvg(c.series) + "</div>" +
          '<div class="alt-card-bot">' +
            "<span>" + STR.d10 + "<b class=\"" + cls(c.ch10) + "\">" + fmtPct(c.ch10) + "</b></span>" +
            "<span>" + STR.d1 + "<b class=\"" + cls(c.ch24) + "\">" + fmtPct(c.ch24) + "</b></span>" +
            "<span>" + STR.cap + "<b>" + money(c.cap, true) + "</b></span>" +
            "<span>" + STR.ath + "<b class=\"" + (isNum(c.athChg) && c.athChg < 0 ? "down" : "") + "\">" +
              (isNum(c.athChg) ? fmtPct(c.athChg, 0) : "—") + "</b></span>" +
          "</div>" +
        "</div>"
      );
    }

    if (body) body.innerHTML = rows.join("");
    if (cards) cards.innerHTML = cardHtml.join("");
    renderKpis();
  }

  function renderKpis() {
    var list = S.coins.slice(0, TOP);
    var vals = [], up = 0, best = null;
    for (var i = 0; i < list.length; i++) {
      var v = list[i].ch10;
      if (!isNum(v)) continue;
      vals.push(v);
      if (v > 0) up++;
      if (!best || v > best.ch10) best = list[i];
    }
    vals.sort(function (a, b) { return a - b; });
    var med = vals.length ? (vals.length % 2 ? vals[(vals.length - 1) / 2] : (vals[vals.length / 2 - 1] + vals[vals.length / 2]) / 2) : null;

    var missing = Math.max(0, TOP - vals.length);
    setText("altKpiUp", vals.length ? up + " / " + vals.length : "—");
    setText("altKpiUpSub", vals.length && missing ? pendingNote(missing) : STR.up);
    setText("altKpiMedian", fmtPct(med));
    colorEl("altKpiMedian", med);
    setText("altKpiBest", best ? fmtPct(best.ch10) : "—");
    colorEl("altKpiBest", best ? best.ch10 : null);
    setText("altKpiBestSub", best ? best.sym : "\u00a0");

    var dom = S.dom;
    setText("altKpiDom", isNum(dom) ? dom.toFixed(1) + "%" : "—");
    setText("altKpiDomSub", STR.domHigh);
    setText("altDomValue", isNum(dom) ? dom.toFixed(2) + "%" : "—");
    renderHero(list, vals.length, up, med, dom);
  }

  /* ---------------- 히어로 · 알트 시즌 신호등 (2026-12-28) ----------------
     한국어 페이지(altcoins.html)에만 있는 히어로 요소를 채운다. 다른 언어 페이지는
     해당 id 가 없으므로 setText 가 조용히 지나간다. */
  var SEASON_TXT = {
    alt: { label: "알트 강세", cls: "is-green", note: "자금이 알트코인으로 퍼지는 구간입니다. 도미넌스가 꺾이고 상승 종목이 늘고 있습니다." },
    mix: { label: "혼조 · 순환매", cls: "is-yellow", note: "방향이 엇갈리는 구간입니다. 도미넌스와 상승 종목 수를 함께 보세요." },
    btc: { label: "비트코인 우위", cls: "is-red", note: "자금이 비트코인에 머무는 구간입니다. 도미넌스가 높으면 알트코인은 함께 밀리기 쉽습니다." }
  };

  /* 비트사이클 자체 기준(참고용):
     BTC 도미넌스(50% 아래 +2 · 52% 미만 +1) + 10일 상승 비율(65% 이상 +2 · 45% 이상 +1)
     합계 4 이상 = 알트 강세 · 2 이상 = 혼조 · 그 아래 = 비트코인 우위 */
  function seasonInfo(dom, up, total, med) {
    var breadth = total ? (up / total) * 100 : 0;
    var score = 0;
    if (isNum(dom)) score += dom < 50 ? 2 : dom < 52 ? 1 : 0;
    score += breadth >= 65 ? 2 : breadth >= 45 ? 1 : 0;
    return { key: score >= 4 ? "alt" : score >= 2 ? "mix" : "btc", score: score, breadth: breadth, up: up, total: total, med: med, dom: dom };
  }

  function renderHero(list, total, up, med, dom) {
    var info = seasonInfo(dom, up, total, med);
    var t = SEASON_TXT[info.key];
    var domTxt = isNum(dom) ? dom.toFixed(1) + "%" : "—";

    var sig = $("altHeroSignal");
    if (sig) { sig.className = "alt-signal " + t.cls; sig.textContent = t.label; }
    var missing = Math.max(0, TOP - total);
    setText("altHeroSignalSub", total ? (total + "개 중 " + up + "개 상승 · 10일 중간값 " + fmtPct(med) +
      (missing ? " (" + pendingNote(missing) + ")" : "")) : "");
    setText("altHeroNote", t.note);

    var lights = document.querySelectorAll("[data-season]");
    for (var i = 0; i < lights.length; i++) {
      lights[i].classList.toggle("is-on", lights[i].getAttribute("data-season") === info.key);
    }
    setText("altSeasonLabel", "지금은 " + t.label + " 구간");
    setText("altSeasonNote", t.note);
    setText("altSeasonInputs", "BTC 도미넌스 " + domTxt + " · 10일 상승 " + up + "/" + total +
      " (" + Math.round(info.breadth) + "%) · 10일 중간값 " + fmtPct(med));

    setText("altMbarDom", "BTC 도미넌스 " + domTxt);
    setText("altMbarState", t.label + " · 중간값 " + fmtPct(med));

    var host = $("altHeroTop");
    if (host) {
      var html = "";
      for (var k = 0; k < list.length && k < 3; k++) {
        var c = list[k];
        html += '<div class="alt-htop-row">' +
          '<span class="alt-htop-rank">' + (k + 1) + "</span>" +
          '<span class="alt-htop-id"><b>' + esc(c.sym) + "</b><span>" + esc(c.name) + " · " + esc(c.label) + "</span></span>" +
          '<span class="alt-htop-price">' + money(c.price, false) + "</span>" +
          '<span class="alt-htop-chg ' + cls(c.ch10) + '">' + fmtPct(c.ch10) + "<small>10일</small></span>" +
        "</div>";
      }
      host.innerHTML = html;
    }
  }

  function setText(id, t) {
    var el = $(id);
    if (el) el.textContent = t;
  }
  function colorEl(id, v) {
    var el = $(id);
    if (!el) return;
    el.classList.remove("up", "down");
    if (isNum(v) && v !== 0) el.classList.add(v > 0 ? "up" : "down");
  }

  function renderStatus() {
    var dot = $("altStatusDot"), txt = $("altStatusText");
    if (!dot || !txt) return;
    if (S.mode === "live") {
      dot.className = "dot";
      txt.textContent = STR.live + " · " + hhmm(S.updatedAt) + " " + STR.updated;
    } else if (S.mode === "snapshot") {
      var d = S.snap && S.snap.as_of_utc ? " · " + ymd(S.snap.as_of_utc) + " " + STR.updated : "";
      dot.className = "dot stale";
      txt.textContent = STR.snapshot + d + " · " + STR.liveFail;
    } else {
      dot.className = "dot stale";
      txt.textContent = STR.loading;
    }
  }

  function renderBasis() {
    var d = S.snap && S.snap.basis_date;
    if (!d) return;
    setText("altBasisNote", ymd(d));
    setText("altBasisFact", ymd(d) + " " + (STR.lang === "en" ? "daily close" : "일봉"));
  }

  /* ---------------- 이벤트 ---------------- */
  function bind() {
    var radios = document.querySelectorAll('input[name="altSort"]');
    for (var i = 0; i < radios.length; i++) {
      radios[i].addEventListener("change", function () {
        S.sort = this.value;
        render();
      });
    }
    var curs = document.querySelectorAll('input[name="altCur"]');
    for (var j = 0; j < curs.length; j++) {
      curs[j].addEventListener("change", function () {
        S.cur = this.value;
        render();
      });
    }
    var cats = document.querySelectorAll('input[name="altCat"]');
    for (var k = 0; k < cats.length; k++) {
      cats[k].addEventListener("change", function () {
        S.cat = this.value;
        render();
      });
    }
    var search = $("altSearch");
    if (search) {
      search.addEventListener("input", function () {
        S.q = this.value || "";
        render();
      });
    }
  }

  /* ---------------- 시작 ---------------- */
  function init() {
    if (!$("altRows")) return;
    bind();
    renderStatus();

    fetchJson(STR.snap)
      .then(function (snap) {
        if (!snap || !snap.coins || !snap.coins.length) throw new Error("snapshot empty");
        S.snap = snap;
        var shared = window.FX ? window.FX.get() : null;
        S.fx = (shared && shared.rate) || (isNum(snap.fx_usd_krw) ? snap.fx_usd_krw : null);
        S.dom = isNum(snap.btc_dominance) ? snap.btc_dominance : null;
        S.bySymbol = {};
        S.byName = {};
        for (var i = 0; i < snap.coins.length; i++) {
          S.bySymbol[snap.coins[i].symbol] = snap.coins[i];
          S.byName[String(snap.coins[i].name).toLowerCase()] = snap.coins[i];
        }
        S.coins = fromSnapshot();
        S.mode = "snapshot";
        renderBasis();
        render();
        renderStatus();
        window.BTCAlts.ready = true;

        /* 실시간 시세는 한 번의 호출로. 실패해도 스냅샷 화면은 그대로 둔다. */
        loadLive().then(function (coins) {
          if (coins && coins.length) {
            S.coins = coins;
            S.mode = "live";
            S.updatedAt = new Date();
            render();
            renderStatus();
          }
        });

        loadDom().then(function (v) {
          if (isNum(v)) {
            S.dom = v;
            renderKpis();
          }
        });

        loadFx().then(function (v) {
          if (isNum(v)) {
            S.fx = v;
            render();
          }
        });

        if (!S.timer) {
          S.timer = setInterval(function () {
            loadLive().then(function (coins) {
              if (coins && coins.length) {
                S.coins = coins;
                S.mode = "live";
                S.updatedAt = new Date();
                render();
                renderStatus();
              }
            });
          }, REFRESH_MS);
        }
      })
      .catch(function (err) {
        S.mode = "snapshot";
        renderStatus();
        var body = $("altRows");
        if (body) {
          body.innerHTML = '<tr><td colspan="8" class="alt-empty">' +
            (STR.lang === "en" ? "Could not load the dataset. Please refresh in a moment." : "데이터를 불러오지 못했습니다. 잠시 뒤 새로고침해 주세요.") +
            "</td></tr>";
        }
        if (window.console && console.warn) console.warn("[altcoins]", err);
      });
  }

  /* QA·디버깅용 */
  window.BTCAlts = {
    ready: false,
    state: S,
    coins: function () { return S.coins; },
    render: render
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
