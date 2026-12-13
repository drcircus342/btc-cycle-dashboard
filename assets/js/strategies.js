/* ==========================================================================
   strategies.js — 전략 카드 지표 · 블록 조립형 '내 전략' · 공유 링크
   · 계산은 backtest.js(window.BCBacktest)가 합니다. 여기서는 UI만 다룹니다.
   · 저장 위치: 이 브라우저의 localStorage. 서버로 보내지 않습니다.
   ========================================================================== */
(function () {
  "use strict";

  var LS_ACTIVE = "btc.st.custom.v1";
  var LS_LIST = "btc.st.customlist.v1";
  var board = document.getElementById("stBoard");
  if (!board) return;

  var nameEl = document.getElementById("stName");
  var filterEl = document.getElementById("stFilter");
  var entryEl = document.getElementById("stEntry");
  var stopEl = document.getElementById("stStop");
  var exitEl = document.getElementById("stExit");
  var previewEl = document.getElementById("stPreview");
  var msgEl = document.getElementById("stMsg");
  var runBtn = document.getElementById("stRun");
  var shareBtn = document.getElementById("stShare");
  var resetBtn = document.getElementById("stReset");
  var shareBox = document.getElementById("stShareBox");
  var shareUrl = document.getElementById("stShareUrl");
  var copyBtn = document.getElementById("stCopy");
  var listEl = document.getElementById("stMineList");
  var listCount = document.getElementById("stMineCount");
  var listEmpty = document.getElementById("stMineEmpty");

  var TEXT = {
    filter: {
      none: "필터 없음", ma120up: "120선 상승", ma120above: "120선 위", ema20above60: "EMA20>60"
    },
    entry: {
      stoch: "스토캐스틱 과매도 반등", squeeze: "볼린저 스퀴즈 돌파",
      macd: "MACD 골든크로스", cross: "EMA20/60 골든크로스", flow: "ETF+코인베이스 양전환"
    },
    stop: { atr: "1.5 ATR 손절", pct5: "-5% 손절", pct8: "-8% 손절", none: "손절 없음" },
    exit: { rr2: "2R 익절", rr3: "3R 익절", trend: "120선 이탈까지", signal: "반대 신호까지" }
  };

  /* ------------------------------------------------------------ 카드 지표 */
  function fillCard(stats, tf, span) {
    Object.keys(stats).forEach(function (id) {
      var card = board.querySelector('.sx-card[data-strat="' + id + '"]');
      if (!card) return;
      var m = stats[id];
      var rr = m.rr;
      var wr = m.winRate === null || m.winRate === undefined ? null : Math.round(m.winRate * 100);

      set(card, "rr", rr ? "1 : " + rr.toFixed(2) : "—");
      var rrg = card.querySelector('[data-stat="rrg"]');
      if (rrg) {
        rrg.textContent = rr ? rr.toFixed(2) : "—";
        rrg.style.flex = rr ? Math.max(0.25, Math.min(4, rr)).toFixed(2) : "1";
      }
      set(card, "wr", wr === null ? "—" : wr + "%");
      setW(card, "wrbar", wr === null ? 0 : Math.max(2, wr));
      set(card, "ret", (m.ret >= 0 ? "+" : "") + (m.ret * 100).toFixed(1) + "%");
      var retEl = card.querySelector('[data-stat="ret"]');
      if (retEl) {
        retEl.classList.toggle("up", m.ret >= 0);
        retEl.classList.toggle("down", m.ret < 0);
      }
      set(card, "trades", m.trades + "회");
      var note = card.querySelector("[data-stat-note]");
      if (note) note.textContent = tf + " · " + span + " 실측";
    });
  }

  function set(root, key, text) {
    var el = root.querySelector('[data-stat="' + key + '"]');
    if (el) el.textContent = text;
  }
  function setW(root, key, w) {
    var el = root.querySelector('[data-stat="' + key + '"]');
    if (el) el.style.width = w.toFixed(1) + "%";
  }

  window.addEventListener("bc:cardstats", function (e) {
    var d = e.detail || {};
    if (d.stats) fillCard(d.stats, d.tf || "1D", d.span || "3년");
  });

  /* ------------------------------------------------------------ 내 전략 */
  function readJSON(key, fallback) {
    try {
      var raw = localStorage.getItem(key);
      if (!raw) return fallback;
      var v = JSON.parse(raw);
      return v === null || v === undefined ? fallback : v;
    } catch (e) { return fallback; }
  }
  function writeJSON(key, v) {
    try { localStorage.setItem(key, JSON.stringify(v)); } catch (e) { /* 무시 */ }
  }
  function msg(text, warn) {
    if (!msgEl) return;
    msgEl.textContent = text || "";
    msgEl.className = "sx-msg" + (warn ? " is-warn" : "");
  }

  function current() {
    return {
      name: (nameEl && nameEl.value || "").trim().slice(0, 40),
      filter: filterEl ? filterEl.value : "none",
      entry: entryEl ? entryEl.value : "stoch",
      stop: stopEl ? stopEl.value : "atr",
      exit: exitEl ? exitEl.value : "rr2"
    };
  }

  function autoName(c) {
    return ((TEXT.filter[c.filter] || "") + " + " + (TEXT.entry[c.entry] || "")).slice(0, 40);
  }

  function ruleSentence(c) {
    return "추세 " + (TEXT.filter[c.filter] || "") + " · 진입 " + (TEXT.entry[c.entry] || "") +
      " · " + (TEXT.stop[c.stop] || "") + " · " + (TEXT.exit[c.exit] || "");
  }

  function renderPreview() {
    if (!previewEl) return;
    var c = current();
    previewEl.innerHTML =
      '<span class="sx-blk">' + esc(TEXT.filter[c.filter] || "") + "</span>" +
      '<span class="sx-blk-arrow">→</span>' +
      '<span class="sx-blk">' + esc(TEXT.entry[c.entry] || "") + "</span>" +
      '<span class="sx-blk-arrow">→</span>' +
      '<span class="sx-blk is-stop">' + esc(TEXT.stop[c.stop] || "") + "</span>" +
      '<span class="sx-blk-arrow">→</span>' +
      '<span class="sx-blk is-exit">' + esc(TEXT.exit[c.exit] || "") + "</span>";
  }

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function fillForm(c) {
    if (!c) return;
    if (nameEl) nameEl.value = c.name || "";
    if (filterEl) filterEl.value = c.filter || "none";
    if (entryEl) entryEl.value = c.entry || "stoch";
    if (stopEl) stopEl.value = c.stop || "atr";
    if (exitEl) exitEl.value = c.exit || "rr2";
    renderPreview();
  }

  function applyCustom(c) {
    writeJSON(LS_ACTIVE, c);
    window.dispatchEvent(new CustomEvent("bc:custom", { detail: c }));
  }

  function runTest() {
    var c = current();
    if (!c.name) {
      c.name = autoName(c);
      if (nameEl) nameEl.value = c.name;
    }
    applyCustom(c);
    saveToList(c);
    renderList();
    msg('"' + c.name + '" 규칙을 백테스트에 넣었습니다.');
    var target = document.getElementById("backtest");
    if (target) {
      try { target.scrollIntoView({ behavior: "smooth", block: "start" }); }
      catch (e) { target.scrollIntoView(); }
    }
  }

  /* ------------------------------------------------------------ 저장 목록 */
  function loadList() {
    var list = readJSON(LS_LIST, []);
    return Array.isArray(list) ? list : [];
  }
  function saveToList(c) {
    var list = loadList();
    var key = [c.filter, c.entry, c.stop, c.exit].join("|");
    if (!list.some(function (x) { return [x.filter, x.entry, x.stop, x.exit].join("|") === key; })) {
      list.unshift(c);
      if (list.length > 6) list = list.slice(0, 6);
      writeJSON(LS_LIST, list);
    }
  }

  function renderList() {
    if (!listEl) return;
    var list = loadList();
    if (listCount) listCount.textContent = String(list.length);
    if (listEmpty) listEmpty.hidden = list.length > 0;
    listEl.innerHTML = "";
    list.forEach(function (c) {
      var row = document.createElement("div");
      row.className = "sx-mine";
      row.innerHTML = '<span class="nm">' + esc(c.name || autoName(c)) + "</span>" +
        '<span class="tg">' + esc(ruleSentence(c)) + "</span>";
      var go = document.createElement("button");
      go.type = "button";
      go.className = "sx-mini-btn";
      go.textContent = "테스트";
      go.addEventListener("click", function () {
        fillForm(c);
        applyCustom(c);
        msg('"' + (c.name || autoName(c)) + '" 규칙을 다시 돌렸습니다.');
        var target = document.getElementById("backtest");
        if (target) target.scrollIntoView({ behavior: "smooth", block: "start" });
      });
      var del = document.createElement("button");
      del.type = "button";
      del.className = "sx-mini-btn is-del";
      del.textContent = "삭제";
      del.addEventListener("click", function () {
        writeJSON(LS_LIST, loadList().filter(function (x) {
          return [x.filter, x.entry, x.stop, x.exit].join("|") !== [c.filter, c.entry, c.stop, c.exit].join("|");
        }));
        renderList();
      });
      row.appendChild(go);
      row.appendChild(del);
      listEl.appendChild(row);
    });
  }

  /* ------------------------------------------------------------ 공유 */
  function encode(c) {
    var payload = { v: 3, n: c.name, f: c.filter, e: c.entry, s: c.stop, x: c.exit };
    var bytes = new TextEncoder().encode(JSON.stringify(payload));
    var bin = "";
    for (var i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
    return btoa(bin).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
  }
  function decode(code) {
    var str = String(code).replace(/-/g, "+").replace(/_/g, "/");
    while (str.length % 4) str += "=";
    var bin = atob(str), bytes = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    var obj = JSON.parse(new TextDecoder().decode(bytes));
    if (!obj || !obj.e) return null;
    return {
      name: String(obj.n || "").slice(0, 40),
      filter: TEXT.filter[obj.f] ? obj.f : "none",
      entry: TEXT.entry[obj.e] ? obj.e : "stoch",
      stop: TEXT.stop[obj.s] ? obj.s : "atr",
      exit: TEXT.exit[obj.x] ? obj.x : "rr2"
    };
  }

  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text);
    return new Promise(function (resolve, reject) {
      try {
        if (!shareUrl) return reject(new Error("no field"));
        shareUrl.focus(); shareUrl.select();
        document.execCommand("copy") ? resolve() : reject(new Error("copy blocked"));
      } catch (e) { reject(e); }
    });
  }

  function share() {
    var c = current();
    if (!c.name) {
      c.name = autoName(c);
      if (nameEl) nameEl.value = c.name;
    }
    var url = location.href.split("#")[0].split("?")[0] + "?s=" + encode(c);
    if (shareBox) shareBox.hidden = false;
    if (shareUrl) shareUrl.value = url;
    applyCustom(c);
    copyText(url).then(function () {
      msg("공유 링크를 복사했습니다. 열면 같은 규칙이 그대로 뜹니다.");
    }).catch(function () {
      msg("링크를 만들었습니다. 아래 칸의 주소를 복사해 주세요.", true);
    });
  }

  /* ------------------------------------------------------------ 연결 */
  [filterEl, entryEl, stopEl, exitEl].forEach(function (sel) {
    if (!sel) return;
    sel.addEventListener("change", function () {
      renderPreview();
      msg("");
    });
  });

  if (runBtn) runBtn.addEventListener("click", function (e) {
    e.preventDefault();
    runTest();
  });
  if (shareBtn) shareBtn.addEventListener("click", function (e) {
    e.preventDefault();
    share();
  });
  if (resetBtn) resetBtn.addEventListener("click", function (e) {
    e.preventDefault();
    if (nameEl) nameEl.value = "";
    if (filterEl) filterEl.value = "ma120up";
    if (entryEl) entryEl.value = "stoch";
    if (stopEl) stopEl.value = "atr";
    if (exitEl) exitEl.value = "rr2";
    if (shareBox) shareBox.hidden = true;
    renderPreview();
    msg("");
  });
  if (copyBtn) copyBtn.addEventListener("click", function () {
    if (!shareUrl || !shareUrl.value) return;
    copyText(shareUrl.value).then(function () { msg("공유 링크를 복사했습니다."); })
      .catch(function () { msg("복사하지 못했습니다. 주소를 직접 선택해 주세요.", true); });
  });

  /* ------------------------------------------------------------ 시작 */
  function init() {
    renderList();
    renderPreview();

    /* 공유 링크가 있으면 그것부터 */
    var m = location.search.match(/[?&]s=([^&]+)/);
    if (m) {
      var shared = null;
      try { shared = decode(decodeURIComponent(m[1])); } catch (e) { shared = null; }
      if (shared) {
        fillForm(shared);
        applyCustom(shared);
        msg('공유받은 "' + (shared.name || autoName(shared)) + '" 규칙을 불러왔습니다.');
      } else {
        msg("공유 링크를 읽지 못했습니다. 주소가 잘리지 않았는지 확인해 주세요.", true);
      }
    } else {
      var active = readJSON(LS_ACTIVE, null);
      if (active && active.entry) {
        fillForm(active);
        applyCustom(active);
      } else {
        if (filterEl) filterEl.value = "ma120up";
        if (entryEl) entryEl.value = "stoch";
        renderPreview();
      }
    }

    var stats = window.BCBacktest && window.BCBacktest.cardStats ? window.BCBacktest.cardStats() : null;
    if (stats) fillCard(stats, "1D", "3년");
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", function () { setTimeout(init, 0); });
  else setTimeout(init, 0);
})();
