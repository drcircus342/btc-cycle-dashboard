/* ==========================================================================
   bottom-score.js — 저점 유사도 점수 0~100점 점수판 (실시간 온체인·시장 지표)
   1) 지표 8종을 0~100점으로 환산해 가중 합산 → 저점 유사도 점수(0=녹색 ~ 100=빨강)
   2) 데이터 출처 (브라우저에서 직접 호출, CORS 허용 확인)
      · CoinGecko  — 시세·사상 최고가·도미넌스
      · alternative.me — 공포·탐욕지수
      · mempool.space — 해시레이트(1년)·채굴 난이도 조정
      · Coinbase   — 일봉 1,500일 (200주선·200일선·거래량)
   3) 60초 자동 갱신 + '지금 새로고침' 버튼, 마지막 갱신 시각 표시
   4) 실패한 지표는 마지막 확인값(캐시)으로 대체하고 화면에 표시
   외부 라이브러리 없이 동작합니다.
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

  /* ---------- 문구 ----------
     영문 페이지(en/)는 tools/build-en-js.py가 이 TX 블록을 영어판으로 바꾼다. */
  var TX = {
    ind: {
      mdd:    { name: "사상 최고가 대비 낙폭 (MDD)", desc: "직전 고점에서 얼마나 내려왔는지. 역대 바닥은 -75~-87% 구간", src: "CoinGecko", guide: "bitcoin-mdd-bear-market.html" },
      ma200w: { name: "200주 이동평균 배수", desc: "가격 ÷ 200주선. 1배 아래는 과거 장기 저점 구간에서 자주 관측된 값", src: "Coinbase 일봉", guide: "200-week-moving-average.html" },
      mayer:  { name: "Mayer Multiple (200일선 배수)", desc: "가격 ÷ 200일선. 2.4배 이상 과열, 0.8배 이하면 저평가", src: "Coinbase 일봉", guide: "200-week-moving-average.html" },
      fng:    { name: "공포·탐욕 지수", desc: "대중 심리. 10 이하 극단적 공포에서 높은 점수", src: "alternative.me", guide: "fear-greed-index.html" },
      hash:   { name: "채굴 해시레이트 (1년 최고 대비)", desc: "네트워크 연산력이 줄수록 채굴자 항복 신호", src: "mempool.space", guide: "puell-multiple.html" },
      diff:   { name: "채굴 난이도 조정 (예상)", desc: "음수면 채굴자가 빠지고 있다는 뜻", src: "mempool.space", guide: "puell-multiple.html" },
      volume: { name: "투매 거래량 (30일 ÷ 1년 평균)", desc: "평균보다 크게 늘면 항복 매물이 나온 구간", src: "Coinbase 일봉", guide: "exchange-reserve-lth.html" },
      dom:    { name: "BTC 도미넌스", desc: "전체 시가총액에서 비트코인 비중 (참고 가중)", src: "CoinGecko", guide: "btc-dominance.html" }
    },
    bands: [
      { max: 20, cls: "b1", name: "과열·고점권", desc: "점수가 낮습니다. 지표는 아직 고점권에 가깝습니다." },
      { max: 40, cls: "b2", name: "조정 초입", desc: "하락은 시작됐지만 과거 바닥과 비슷한 지표는 아직 적습니다." },
      { max: 60, cls: "b3", name: "중립·관찰", desc: "일부 지표만 과거 바닥 범위에 들어왔습니다. 조금 더 지켜볼 구간입니다." },
      { max: 80, cls: "b4", name: "저점 근접", desc: "여러 지표가 과거 바닥에서 관측된 값에 가까워졌습니다." },
      { max: 101, cls: "b5", name: "과거 바닥 조건과 유사", desc: "깊은 낙폭·극단적 공포·이평선 이탈이 겹쳤습니다. 다만 바닥을 확정하는 신호는 아닙니다." }
    ],
    fng: { "Extreme Fear": "극단적 공포", "Fear": "공포", "Neutral": "중립", "Greed": "탐욕", "Extreme Greed": "극단적 탐욕" },
    ui: {
      loading: "지표 불러오는 중…",
      live: "실시간 {n}개 소스 연결 · 60초마다 자동 갱신",
      partial: "실시간 {n}개 소스 · 나머지는 최근 확인값",
      offline: "실시간 연결 실패 · 최근 확인값으로 표시",
      countdown: "{s}",            /* 단위(초)는 HTML에 있으므로 중복 표기하지 않는다 */
      updatedLabel: "—",
      stale: "최근값",
      pts: "{p} / {w}점",
      badge: "실시간 {n}/5 소스",
      mult: "배",
      hash: "{a} EH/s · 최고의 {p}%",
      diff: "{v}% (예상)",
      fngSep: " · ",
      justNow: "방금",
      minAgo: "{n}분 전",
      hourAgo: "{n}시간 전",
      dayAgo: "{n}일 전",
      scoreTitle: "저점 유사도 점수",
      guide: "해설",
      srcName: { price: "시세", candles: "이동평균·거래량", fng: "공포·탐욕", net: "해시레이트", dom: "도미넌스" },
      freshAll: "{t} 기준 · 실시간 5/5 소스",
      freshPart: "{t} 기준 · 실시간 {n}/5 소스 · {names} 최근값",
      freshOff: "실시간 연결 실패 · 최근 확인값 {t} ({ago})"
    }
  };

  /* 지표 항목에서 연결할 가이드 경로 (영문판은 build-en-js.py가 ../guides/로 바꾼다) */
  var GUIDE_BASE = "guides/";

  /* ---------- 실패 시 기준값 (2026-12-09 18:13 KST 실측) ---------- */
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
  var PEAK_MA_KEY = "btcycle.ma200w.v1";   /* peak.js와 200주선 캐시를 공유 */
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

  /* ---------- 지표 모델 (가중치 합계 100) ---------- */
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

  /* ---------- 색 (0=녹색 #22c55e → 50=노랑 → 100=빨강 #ef4444) ---------- */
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

  /* ---------- 총점 ---------- */
  function totalScore() {
    var sum = 0;
    MODEL.forEach(function (m) {
      var v = m.get();
      if (!isNum(v)) return;
      sum += clamp(m.score(v), 0, 100) * m.w / 100;
    });
    return Math.round(sum * 10) / 10;
  }

  /* ---------- 저장/복원 ---------- */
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
    } catch (e) { /* 저장 공간 부족·사생활 보호 모드: 무시 */ }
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

  /* ---------- 시각 표시 ---------- */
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

  /* ---------- 데이터 신선도 ---------- */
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

  /* ---------- 화면 ---------- */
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

  /* ---------- 네트워크 ---------- */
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

  /* 도미넌스: CoinGecko가 호출 제한에 걸리면 CoinPaprika로 한 번 더 시도한다. */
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

  /* Coinbase 일봉 캐시 (200주선·200일선·거래량을 한 번에 계산) */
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
      /* peak.js가 같은 200주선을 다시 받지 않도록 캐시를 함께 남긴다 */
      localStorage.setItem(PEAK_MA_KEY, JSON.stringify({ ma: o.ma200w, at: o.at }));
    } catch (e) { /* 무시 */ }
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
        .catch(function () { /* 한 구간이 실패해도 나머지로 계산한다 */ })
        .then(function () { return new Promise(function (r) { setTimeout(r, 120); }).then(next); });
    }

    return next().then(function () {
      try {
        var keys = Object.keys(map).map(Number).sort(function (a, b) { return a - b; });
        if (keys.length < 1300) throw new Error("일봉 부족 " + keys.length);
        var closes = keys.map(function (k) { return map[k].c; });
        var vols = keys.map(function (k) { return map[k].v; });
        var weekly = [];
        for (var j = closes.length - 1; j >= 0; j -= 7) weekly.push(closes[j]);
        weekly.reverse();
        var w200 = weekly.slice(-200);
        var d200 = closes.slice(-200);
        var v30 = vols.slice(-30), v365 = vols.slice(-365);
        if (w200.length < 200 || d200.length < 200) throw new Error("이동평균 부족");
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

  /* ---------- 시세(btc-data.js) ---------- */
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

  /* ---------- 갱신 ---------- */
  function refreshAll(force) {
    if (state.busy) return Promise.resolve();
    state.busy = true;
    var btn = $("bsRefresh");
    if (btn) btn.disabled = true;

    var jobs = [];
    /* 시세는 무료 API 호출 한도를 지키려고 2분에 한 번만 다시 받는다.
       실패한 직후에는 3분간 기다렸다가 재시도한다. */
    var priceDue = Date.now() - lastPriceAt > 110000 &&
      (!priceFailAt || Date.now() - priceFailAt > 180000);
    if (priceDue && D && D.load) jobs.push(D.load());
    jobs.push(loadFng(force));
    jobs.push(loadNetwork(force));
    jobs.push(loadGlobal(force));
    jobs.push(loadCandles(force));

    return Promise.all(jobs)
      .catch(function () { /* 개별 로더가 자체 처리 */ })
      .then(function () {
        state.updatedAt = new Date();
        state.busy = false;
        state.countdown = REFRESH_SEC;
        if (btn) btn.disabled = false;
        render();
        writeStore();
      });
  }

  /* ---------- 카운트다운 ---------- */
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

  /* ---------- 시작 ---------- */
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

  /* dashboard.js가 먼저 시세를 부르므로, 시세 요청이 겹치지 않도록 조금 기다렸다 시작한다. */
  setTimeout(function () { refreshAll(true); }, 250);
  setInterval(tick, 1000);

  /* QA·디버깅용 */
  window.BTCBottom = { state: state, render: render, refresh: refreshAll, total: totalScore };
})();
