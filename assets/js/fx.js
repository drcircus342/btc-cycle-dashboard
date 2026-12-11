/* ==========================================================================
   fx.js — 원/달러 환율 공유 캐시 (페이지마다 다른 환율이 보이지 않도록 통일)
   · 환율은 한 곳(CoinGecko 공개 시세의 BTC/KRW ÷ BTC/USD)에서만 계산하고,
     localStorage(btcycle.fx.v1)에 10분간 저장해 모든 페이지가 같은 값을 쓴다.
   · 10분이 지나면 새 값으로 갱신하고, 조회에 실패하면 마지막 값을,
     그것도 없으면 내장 기준값을 쓴다.
   · 화면에는 환율과 함께 출처·기준 시각을 작게 표시한다(FX.label).
   ========================================================================== */
(function () {
  "use strict";

  var _L = String(document.documentElement.lang || "ko").toLowerCase();
  var LANG = _L.indexOf("en") === 0 ? "en" : _L.indexOf("de") === 0 ? "de" : _L.indexOf("ja") === 0 ? "ja" : "ko";
  var KEY = "btcycle.fx.v1";
  var TTL_MS = 1000 * 60 * 10;            /* 10분: 이 시간 안에는 페이지 사이에서 같은 값 */
  var MAX_AGE_MS = 1000 * 60 * 60 * 24 * 3;

  /* 마지막 확인 기준값 (2026-12-11 KST, CoinGecko). btc-data.js의 FALLBACK과 같은 값. */
  var FALLBACK = { rate: 1326, at: "2026-12-11T17:30:00+09:00" };

  var listeners = [];

  function isNum(v) { return typeof v === "number" && isFinite(v) && v > 0; }

  function read() {
    try {
      var raw = localStorage.getItem(KEY);
      if (!raw) return null;
      var o = JSON.parse(raw);
      if (!o || !isNum(o.rate)) return null;
      if (o.savedAt && Date.now() - o.savedAt > MAX_AGE_MS) return null;
      return o;
    } catch (e) { return null; }
  }

  function write(rate, at) {
    try {
      localStorage.setItem(KEY, JSON.stringify({ rate: rate, at: at || new Date().toISOString(), savedAt: Date.now() }));
    } catch (e) { /* 저장 공간 부족·사생활 보호 모드: 무시 */ }
  }

  function stamp(iso, withTime) {
    var d = new Date(iso);
    if (isNaN(d.getTime())) return "";
    var p = function (n) { return String(n).padStart(2, "0"); };
    var base = d.getFullYear() + "." + p(d.getMonth() + 1) + "." + p(d.getDate());
    if (withTime === false) return base;
    return base + " " + p(d.getHours()) + ":" + p(d.getMinutes());
  }

  /* 현재 쓸 환율: 신선한 저장값 → 오래된 저장값(마지막 성공) → 내장 기준값 */
  function get() {
    var o = read();
    if (o) {
      return {
        rate: o.rate,
        at: o.at || null,
        live: !o.savedAt || Date.now() - o.savedAt < TTL_MS,
        source: o.savedAt && Date.now() - o.savedAt < TTL_MS ? "live" : "cached"
      };
    }
    return { rate: FALLBACK.rate, at: FALLBACK.at, live: false, source: "fallback" };
  }

  /* 시세를 받아온 쪽(btc-data.js)이 호출한다.
     10분 TTL 안에서는 먼저 저장된 값을 그대로 쓴다(페이지마다 미세하게 다른 값이 보이지 않도록). */
  function set(rate, at) {
    if (!isNum(rate)) return get();
    var cur = read();
    if (cur && cur.savedAt && Date.now() - cur.savedAt < TTL_MS) return get();
    write(Math.round(rate * 10) / 10, at);
    var next = get();
    listeners.forEach(function (cb) { try { cb(next); } catch (e) { console.error(e); } });
    try { document.dispatchEvent(new CustomEvent("fx:update", { detail: next })); } catch (e) { /* 구형 브라우저 */ }
    return next;
  }

  function on(cb) {
    if (typeof cb !== "function") return;
    listeners.push(cb);
    cb(get());
  }

  /* 환율을 직접 조회해야 하는 페이지(btc-data.js를 쓰지 않는 알트코인 등)를 위한 함수.
     조회처는 시세와 같은 CoinGecko 하나만 쓴다(BTC/KRW ÷ BTC/USD). */
  var loading = null;
  function load() {
    var cur = get();
    if (cur.source === "live") return Promise.resolve(cur);
    if (loading) return loading;
    if (!window.fetch) return Promise.resolve(cur);
    var url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd,krw";
    var ctrl = new AbortController();
    var timer = setTimeout(function () { ctrl.abort(); }, 9000);
    loading = fetch(url, { signal: ctrl.signal, headers: { accept: "application/json" }, cache: "no-store" })
      .then(function (res) {
        if (!res.ok) throw new Error("HTTP " + res.status);
        return res.json();
      })
      .then(function (j) {
        var b = (j && j.bitcoin) || {};
        var rate = b.usd && b.krw ? b.krw / b.usd : null;
        return rate ? set(rate, new Date().toISOString()) : get();
      })
      .catch(function () { return get(); })
      .finally(function () { clearTimeout(timer); loading = null; });
    return loading;
  }

  /* 화면용 짧은 표기: "1달러 = 1,321원 · CoinGecko 시세 기준 · 12.10 04:59" */
  function label(opts) {
    var o = opts || {};
    var f = get();
    var rateTxt = Math.round(f.rate).toLocaleString(LANG === "ko" ? "ko-KR" : "en-US");    var when = f.at ? stamp(f.at) : "";
    if (LANG === "en") {
      var srcEn = f.source === "fallback" ? "built-in reference" : "from CoinGecko BTC quotes";
      return "₩" + rateTxt + " per USD · " + srcEn + (when ? " · " + when : "");
    }
    if (LANG === "de") {
      var srcDe = f.source === "fallback" ? "eingebauter Referenzwert" : "aus CoinGecko-BTC-Kursen";
      return "₩" + rateTxt + " je USD · " + srcDe + (when ? " · " + when : "");
    }
    if (LANG === "ja") {
      var srcJa = f.source === "fallback" ? "内蔵の基準値" : "CoinGeckoのBTC価格から";
      return "1USD = ₩" + rateTxt + " · " + srcJa + (when ? " · " + when : "");
    }
    var srcKo = f.source === "fallback" ? "내장 기준값" : "CoinGecko 시세 기준";
    return "1달러 = " + rateTxt + "원 · " + srcKo + (when ? " · " + when + " 기준" : "");
  }

  /* 화면 요소에 출처·기준 시각을 채운다(여러 페이지에서 같은 문구를 쓰기 위한 도우미). */
  function paint(id) {
    var el = document.getElementById(id);
    if (el) el.textContent = label();
  }

  window.FX = {
    FALLBACK: FALLBACK,
    KEY: KEY,
    TTL_MS: TTL_MS,
    get: get,
    set: set,
    load: load,
    on: on,
    label: label,
    paint: paint,
    stamp: stamp
  };

  /* 다른 페이지에서 이미 받아 둔 값이 있으면 첫 렌더부터 같은 값을 쓴다. */
  document.addEventListener("DOMContentLoaded", function () {
    var ids = ["fxSource", "fxNote"];
    var f = get();
    ids.forEach(function (id) {
      var el = document.getElementById(id);
      if (el) el.textContent = label();
    });
    if (f) { /* 값은 get()이 이미 캐시에서 읽었다 */ }
  });
})();
