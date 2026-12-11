/* ==========================================================================
   btc-data.js — 비트코인 시세 데이터 로더 (의존성 없음)
   - CoinGecko 무료 공개 API를 브라우저에서 직접 호출 (서버·DB 불필요)
   - 실패 시: 마지막 성공 캐시 → 내장 기준값 순으로 대체하고 화면에 명시
   ========================================================================== */
(function () {
  "use strict";

  /* 환율은 fx.js의 공유 캐시를 쓴다(페이지마다 다른 값이 보이지 않도록). */
  var FXMOD = window.FX || null;

  /* 마지막 확인 기준값 (2026-12-08 13:55 KST, CoinGecko).
     API가 막히거나 첫 방문자가 오프라인이어도 계산기는 이 값으로 동작한다. */
  var FALLBACK = {
    usd: 46778,
    krw: 62129883,
    change24h: -4.02472,
    change7d: -9.0046,
    change30d: -36.5867,
    change1y: -48.1186,
    athUsd: 126080,
    athDate: "2025-10-06T10:57:42.000Z",
    athChange: -62.85493,
    high24h: 48590,
    low24h: 46418,
    marketCapUsd: 942413455319,
    volume24hUsd: 31034125187,
    usdKrw: FXMOD ? FXMOD.FALLBACK.rate : 1328,
    fetchedAt: "2026-12-11T16:05:00+09:00",
    source: "fallback"
  };

  var CACHE_KEY = "btccycle.data.v1";
  var CACHE_MAX_AGE_MS = 1000 * 60 * 60 * 24 * 3; // 3일 지난 캐시는 쓰지 않음
  var CACHE_FRESH_MS = 1000 * 60; // 1분 이내 값은 네트워크 호출 없이 재사용
  var TIMEOUT_MS = 9000;

  /* CoinGecko 무료(Demo) API 키. 비워 두면 키 없이 호출한다(호출 제한이 더 빡빡함).
     키를 넣는 방법은 README 5장 참고. */
  var CG_DEMO_KEY = "";

  function withKey(url) {
    if (!CG_DEMO_KEY) return url;
    return url + (url.indexOf("?") > -1 ? "&" : "?") + "x_cg_demo_api_key=" + encodeURIComponent(CG_DEMO_KEY);
  }

  var state = {
    data: Object.assign({}, FALLBACK),
    status: "loading", // loading | live | cached | fallback
    error: null
  };
  var listeners = [];

  function safeParse(text) {
    try { return JSON.parse(text); } catch (e) { return null; }
  }

  function fetchJson(url) {
    var ctrl = new AbortController();
    var timer = setTimeout(function () { ctrl.abort(); }, TIMEOUT_MS);
    return fetch(url, {
      signal: ctrl.signal,
      headers: { accept: "application/json" },
      cache: "no-store"
    })
      .then(function (res) {
        if (!res.ok) throw new Error("HTTP " + res.status);
        return res.json();
      })
      .finally(function () { clearTimeout(timer); });
  }

  function readCache() {
    try {
      var raw = localStorage.getItem(CACHE_KEY);
      if (!raw) return null;
      var obj = safeParse(raw);
      if (!obj || !obj.data || !obj.savedAt) return null;
      if (Date.now() - obj.savedAt > CACHE_MAX_AGE_MS) return null;
      return obj;
    } catch (e) { return null; }
  }

  function writeCache(data) {
    try {
      localStorage.setItem(CACHE_KEY, JSON.stringify({ data: data, savedAt: Date.now() }));
    } catch (e) { /* 저장 공간 부족·사생활 보호 모드: 무시 */ }
  }

  function num(v) {
    return typeof v === "number" && isFinite(v) ? v : null;
  }

  /* CoinGecko markets 응답(USD)과 simple/price 응답(KRW)을 하나로 합친다. */
  function merge(marketsArr, simple) {
    var m = (marketsArr && marketsArr[0]) || {};
    var s = (simple && simple.bitcoin) || {};
    var usd = num(m.current_price) || num(s.usd);
    var krw = num(s.krw);
    var implied = usd && krw ? krw / usd : null;
    var at = new Date().toISOString();
    /* 환율은 여기서 한 번만 계산해 공유 캐시(fx.js)에 넣는다. 다른 페이지도 같은 값을 쓴다. */
    var fx = implied ? (FXMOD ? FXMOD.set(implied, at) : { rate: implied }) : (FXMOD ? FXMOD.get() : null);
    var usdKrw = fx && fx.rate ? fx.rate : FALLBACK.usdKrw;

    if (!usd) throw new Error("가격 필드를 찾지 못함");

    return {
      usd: usd,
      krw: krw || Math.round(usd * usdKrw),
      change24h: num(m.price_change_percentage_24h_in_currency) !== null
        ? m.price_change_percentage_24h_in_currency
        : num(s.usd_24h_change),
      change7d: num(m.price_change_percentage_7d_in_currency),
      change30d: num(m.price_change_percentage_30d_in_currency),
      change1y: null,
      athUsd: num(m.ath) || FALLBACK.athUsd,
      athDate: m.ath_date || FALLBACK.athDate,
      athChange: num(m.ath_change_percentage) !== null ? m.ath_change_percentage : FALLBACK.athChange,
      high24h: num(m.high_24h) || FALLBACK.high24h,
      low24h: num(m.low_24h) || FALLBACK.low24h,
      marketCapUsd: num(m.market_cap) || FALLBACK.marketCapUsd,
      volume24hUsd: num(m.total_volume) || FALLBACK.volume24hUsd,
      usdKrw: usdKrw,
      fxAt: (fx && fx.at) || at,
      fetchedAt: at,
      source: "live"
    };
  }

  function notify() {
    listeners.forEach(function (cb) {
      try { cb(state); } catch (e) { console.error(e); }
    });
    try {
      document.dispatchEvent(new CustomEvent("btc:update", { detail: state }));
    } catch (e) { /* 구형 브라우저 */ }
  }

  function load() {
    state.status = "loading";
    notify();

    /* 1분 이내에 받아 둔 값이 있으면 그대로 쓴다(무료 API 호출 제한 보호) */
    var fresh = readCache();
    if (fresh && Date.now() - fresh.savedAt < CACHE_FRESH_MS) {
      state.data = Object.assign({}, FALLBACK, fresh.data, { source: "cached" });
      state.status = "live";
      state.error = null;
      notify();
      return Promise.resolve(state.data);
    }

    var marketsUrl =
      "https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin" +
      "&price_change_percentage=24h,7d,30d&order=market_cap_desc&per_page=1&page=1&sparkline=false";
    var simpleUrl =
      "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=krw&include_24hr_change=true";

    marketsUrl = withKey(marketsUrl);
    simpleUrl = withKey(simpleUrl);

    return Promise.all([fetchJson(marketsUrl), fetchJson(simpleUrl)])
      .catch(function () {
        /* 무료 API의 순간적인 429·타임아웃은 한 번만 더 시도한다 */
        return new Promise(function (r) { setTimeout(r, 1200); }).then(function () {
          return Promise.all([fetchJson(marketsUrl), fetchJson(simpleUrl)]);
        });
      })
      .then(function (out) {
        var merged = merge(out[0], out[1]);
        state.data = merged;
        state.status = "live";
        state.error = null;
        writeCache(merged);
        notify();
        return merged;
      })
      .catch(function (err) {
        state.error = err && err.message ? err.message : String(err);
        var cached = readCache();
        if (cached) {
          state.data = Object.assign({}, FALLBACK, cached.data, { source: "cached" });
          state.status = "cached";
        } else {
          state.data = Object.assign({}, FALLBACK);
          state.status = "fallback";
        }
        notify();
        return state.data;
      });
  }

  /* ---------- 포맷 도우미 ---------- */
  function fmtUsd(v, digits) {
    if (v === null || v === undefined || !isFinite(v)) return "—";
    digits = digits === undefined ? 0 : digits;
    return "$" + Number(v).toLocaleString("en-US", {
      minimumFractionDigits: digits,
      maximumFractionDigits: digits
    });
  }

  function fmtKrw(v) {
    if (v === null || v === undefined || !isFinite(v)) return "—";
    return "₩" + Math.round(v).toLocaleString("ko-KR");
  }

  /* 큰 원화 금액은 '억/만' 단위를 함께 보여 준다. */
  function fmtKrwShort(v) {
    if (v === null || v === undefined || !isFinite(v)) return "—";
    var eok = Math.floor(v / 100000000);
    var man = Math.round((v % 100000000) / 10000);
    if (eok >= 1) return eok.toLocaleString("ko-KR") + "억 " + (man ? man.toLocaleString("ko-KR") + "만" : "") + "원";
    return man.toLocaleString("ko-KR") + "만원";
  }

  function fmtPct(v, digits) {
    if (v === null || v === undefined || !isFinite(v)) return "—";
    digits = digits === undefined ? 2 : digits;
    var sign = v > 0 ? "+" : "";
    return sign + Number(v).toFixed(digits) + "%";
  }

  function fmtDate(iso, withTime) {
    if (!iso) return "—";
    var d = new Date(iso);
    if (isNaN(d.getTime())) return "—";
    var p = function (n) { return String(n).padStart(2, "0"); };
    var base = d.getFullYear() + "." + p(d.getMonth() + 1) + "." + p(d.getDate());
    if (!withTime) return base;
    return base + " " + p(d.getHours()) + ":" + p(d.getMinutes());
  }

  /* 데이터 상태 문구: 실시간과 기준 데이터(마지막 성공값)를 화면에서 구분한다. */
  function statusInfo(state, lang) {
    var d = (state && state.data) || {};
    var when = d.fetchedAt ? fmtDate(d.fetchedAt, true) : "—";
    var live = state && state.status === "live" && d.source !== "fallback";
    if (lang === "en") {
      return live
        ? { live: true, text: "Live · " + when }
        : { live: false, text: "Reference data (last successful value) · " + when };
    }
    return live
      ? { live: true, text: "실시간 · " + when + " 갱신" }
      : { live: false, text: "기준 데이터(마지막 성공값) · " + when + " 기준" };
  }

  function timeAgo(iso) {
    if (!iso) return "—";
    var t = new Date(iso).getTime();
    if (isNaN(t)) return "—";
    var diff = Math.max(0, Date.now() - t);
    var min = Math.floor(diff / 60000);
    if (min < 1) return "방금 전";
    if (min < 60) return min + "분 전";
    var hr = Math.floor(min / 60);
    if (hr < 24) return hr + "시간 전";
    return Math.floor(hr / 24) + "일 전";
  }

  function daysBetween(fromIso, toDate) {
    var a = new Date(fromIso).getTime();
    var b = (toDate ? new Date(toDate) : new Date()).getTime();
    if (isNaN(a) || isNaN(b)) return null;
    /* 날짜 기준으로 세도록 반올림한다(장중 시각 차이로 하루가 어긋나지 않게). */
    return Math.round((b - a) / 86400000);
  }

  window.BTCData = {
    FALLBACK: FALLBACK,
    state: state,
    load: load,
    on: function (cb) { listeners.push(cb); if (state.status !== "loading") cb(state); },
    fmtUsd: fmtUsd,
    fmtKrw: fmtKrw,
    fmtKrwShort: fmtKrwShort,
    fmtPct: fmtPct,
    fmtDate: fmtDate,
    statusInfo: statusInfo,
    timeAgo: timeAgo,
    daysBetween: daysBetween
  };
})();
