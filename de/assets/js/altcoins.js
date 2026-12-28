/* ==========================================================================
   altcoins.js — altcoin top 30 by market cap and 10-day return (altcoins.html)
   · renders the snapshot (assets/data/altcoins-snapshot.json) first, then
     overwrites rank and price from a single CoinGecko markets call (avoids 429s).
   · 10-day return = live price / snapshot close 10 days ago - 1
   · every calculation runs in the browser; nothing is sent to a server.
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

  /* ---------------- UI strings ---------------- */
    var STR = {
    lang: "en",
    snap: "../assets/data/altcoins-snapshot.json",
    loading: "Kurse werden geladen …",
    live: "Live",
    snapshot: "Gespeicherter Schnappschuss",
    updated: "aktualisiert",
    basis: "Schlusskurs vor 10 Tagen",
    liveFail: "Referenzdaten synchronisiert",
    empty: "Keine Coins passen zu diesen Filtern",
    up: "im Plus von 30",
    median: "Median",
    best: "Größter Gewinner",
    domHigh: "höher ist schlechter für Altcoins",
    fdv: "FDV",
    circ: "Umlauf",
    rank: "Rang",
    price: "Kurs",
    cap: "Marktwert",
    d10: "10 T.",
    d1: "24 Std.",
    ath: "ggü. ATH",
    spark: "10-Tage-Trend",
    riskMeme: "Meme · hohe Volatilität",
    riskHigh: "hohes Risiko",
    riskLowLiq: "dünne Liquidität",
    trJo: "T",
    trEok: "B",
    trMan: "M",
    won: "KRW",
    noBasis: "keine Basis",
    pending: "{n} mit 10-Tage-Preis ausstehend"
  };

  /* ---------------- exclusions (same rules as the snapshot) ---------------- */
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

  /* ---------------- state ---------------- */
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
  /* pending note for coins still waiting on their 10-day baseline */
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

  /* ---------------- number formats ---------------- */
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
  /* KRW notation: full won amounts with thousands separators. */
    function fmtKrwPrice(v) {
    if (!isNum(v)) return "—";
    var k = v * (S.fx || 0);
    if (!k) return "—";
    if (k < 1) return "₩" + k.toLocaleString("en-US", { maximumFractionDigits: 4 });
    if (k < 10) return "₩" + k.toLocaleString("en-US", { maximumFractionDigits: 2 });
    return "₩" + Math.round(k).toLocaleString("en-US");
  }
  function fmtKrwCap(v) {
    if (!isNum(v)) return "—";
    var k = v * (S.fx || 0);
    if (!k) return "—";
    if (k >= 1e12) return "₩" + (k / 1e12).toFixed(1) + "T";
    if (k >= 1e9) return "₩" + (k / 1e9).toFixed(1) + "B";
    return "₩" + Math.round(k / 1e6) + "M";
  }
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

  /* ---------------- sparkline ---------------- */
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

  /* ---------------- snapshot to coin records ---------------- */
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
    o.label = ({'Ethereum · L1 · smart contracts': 'Ethereum · L1 · Smart Contracts',
 'BNB · L1 · exchange chain': 'BNB · L1 · Börsen-Chain',
 'XRP · L1 · payments': 'XRP · L1 · Zahlungen',
 'Solana · L1 · high-throughput chain': 'Solana · L1 · Hochdurchsatz-Chain',
 'Hyperliquid · L1 · on-chain exchange': 'Hyperliquid · L1 · On-Chain-Börse',
 'Zcash · Privacy coin': 'Zcash · Privacy-Coin',
 'LEO Token · Exchange token': 'LEO Token · Börsen-Token',
 'Dogecoin · Meme · the original': 'Dogecoin · Meme · das Original',
 'Chainlink · Oracle · data': 'Chainlink · Orakel · Daten',
 'Stellar · L1 · payments': 'Stellar · L1 · Zahlungen',
 'Bitcoin Cash · L1 · Bitcoin fork': 'Bitcoin Cash · L1 · Bitcoin-Fork',
 'NEAR Protocol · L1 · AI-friendly chain': 'NEAR Protocol · L1 · KI-freundliche Chain',
 'Litecoin · Payments · Bitcoin fork': 'Litecoin · Zahlungen · Bitcoin-Fork',
 'Bitway · New listing · high dilution': 'Bitway · Neues Listing · hohe Verwässerung',
 'Canton · Institutional chain': 'Canton · Institutionelle Chain',
 'Avalanche · L1 · subnets': 'Avalanche · L1 · Subnets',
 'Sui · L1 · Move language': 'Sui · L1 · Move-Sprache',
 'Gram (prev. Toncoin) · L1 · Telegram ecosystem': 'Gram (früher Toncoin) · L1 · Telegram-Ökosystem',
 'Hedera · L1 · enterprise hashgraph': 'Hedera · L1 · Enterprise-Hashgraph',
 'Cronos · L1 · Crypto.com chain': 'Cronos · L1 · Crypto.com-Chain',
 'OKB · Exchange token · OKX': 'OKB · Börsen-Token · OKX',
 'Bittensor · AI · decentralized training': 'Bittensor · KI · dezentrales Training',
 'Quant · Infra · interoperability': 'Quant · Infrastruktur · Interoperabilität',
 'Aave · DeFi · lending': 'Aave · DeFi · Kredite'})[o.catEn] || o.catEn;
    return o;
  }

  function sparkSeries(spark, livePrice) {
    var out = [];
    for (var i = 0; i < (spark || []).length; i++) if (isNum(spark[i].p)) out.push(spark[i].p);
    if (isNum(livePrice)) out.push(livePrice);
    return out;
  }

  /* ---------------- live data ---------------- */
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

  /* map ticker spellings that differ between data sources onto the snapshot rows */
  var ALIAS = { TON: "GRAM", MATIC: "POL", RNDR: "RENDER", XBT: "BTC" };

  /* a coin that enters the live top 30 without a snapshot row stays in the table with no baseline */
  function find(sym, name) {
    var k = ALIAS[sym] || sym;
    if (S.bySymbol[k]) return S.bySymbol[k];
    var n = String(name || "").toLowerCase();
    return n && S.byName[n] ? S.byName[n] : null;
  }

  function stub(sym, name) {
    return {
      symbol: sym, name: name || sym, category: "Sonstige",
      category_label: "Andere", category_label_en: "Andere",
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

  /* ---------------- render ---------------- */
  function visible() {
    var q = S.q.trim().toLowerCase();
    var out = [];
    for (var i = 0; i < S.coins.length; i++) {
      var c = S.coins[i];
      if (S.cat !== "all") {
        var ok = false;
        if (S.cat === "l1") ok = c.cat === "L1" || c.cat === "L2" || c.cat === "Infrastruktur";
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
    setText("altBasisFact", ymd(d) + " " + "Schluss");
  }

  /* ---------------- events ---------------- */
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

  /* ---------------- boot ---------------- */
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

        /* live prices in a single call; if it fails, keep the snapshot on screen */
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
            (STR.lang === "en" ? "Der Datensatz konnte nicht geladen werden. Bitte aktualisieren Sie in einem Moment." : "Der Datensatz konnte nicht geladen werden. Bitte aktualisieren Sie in einem Moment.") +
            "</td></tr>";
        }
        if (window.console && console.warn) console.warn("[altcoins]", err);
      });
  }

  /* QA and debugging */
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
