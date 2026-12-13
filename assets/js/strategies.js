/* ==========================================================================
   strategies.js — 단기 트레이딩 전략 보드 (필터 · 나란히 비교 · 내 전략 · 공유)
   저장 위치: 이 브라우저의 localStorage. 서버로 보내지 않습니다.
   · backtest.js 와는 window 이벤트로만 연결합니다.
       bc:strategy (detail = 내 전략 | null)  → 백테스트 표에 반영
       bc:include  (detail = true | false)    → 표에 표시할지
   ========================================================================== */
(function () {
  "use strict";

  var LS_MINE = "btc.st.mine.v2";
  var LS_ACTIVE = "btc.st.active.v1";
  var LS_CMP = "btc.st.cmp.v2";
  var MAX_CMP = 3;
  var MAX_MINE = 12;

  var board = document.getElementById("stBoard");
  if (!board) return;

  var filterBar = document.querySelector(".st-filters");
  var filterNote = document.getElementById("stFilterNote");
  var boardCount = document.getElementById("stBoardCount");
  var cmpWrap = document.getElementById("stCmpWrap");
  var cmpGrid = document.getElementById("stCmp");
  var cmpEmpty = document.getElementById("stCmpEmpty");
  var cmpCount = document.getElementById("stCmpCount");
  var cmpHint = document.getElementById("stCmpHint");
  var cmpClear = document.getElementById("stCmpClear");
  var mineList = document.getElementById("stMineList");
  var mineCount = document.getElementById("stMineCount");
  var mineEmpty = document.getElementById("stMineEmpty");
  var form = document.getElementById("stForm");
  var formMsg = document.getElementById("stFormMsg");
  var shareBox = document.getElementById("stShareBox");
  var shareUrl = document.getElementById("stShareUrl");
  var copyBtn = document.getElementById("stCopy");

  var nameEl = document.getElementById("stName");
  var indEl = document.getElementById("stInd");
  var buyEl = document.getElementById("stBuyVal");
  var sellEl = document.getElementById("stSellVal");
  var buyField = document.getElementById("stBuyField");
  var sellField = document.getElementById("stSellField");
  var buyHelp = document.getElementById("stBuyHelp");
  var sellHelp = document.getElementById("stSellHelp");
  var buyLabel = buyField ? buyField.querySelector("label") : null;
  var sellLabel = sellField ? sellField.querySelector("label") : null;
  var preview = document.getElementById("stRulePreview");
  var includeEl = document.getElementById("stInclude");
  var saveBtn = document.getElementById("stSave");

  var activeFilter = "all";
  var compareIds = [];
  var editingId = null;

  /* ---------------------------------------------------------------- 지표 정의 */
  var IND = {
    macd: {
      label: "MACD",
      fields: [],
      rule: "EMA 12/26/9 · MACD선이 시그널선을 상향 돌파하면 매수, 하향 돌파하면 매도",
      defaults: {}
    },
    stoch: {
      label: "스토캐스틱",
      fields: [
        { key: "buy", label: "매수 기준 (%K)", def: 20, help: "%K가 이 값보다 낮은 상태에서 %D를 상향 돌파하면 매수합니다." },
        { key: "sell", label: "매도 기준 (%K)", def: 80, help: "%K가 이 값보다 높은 상태에서 %D를 하향 돌파하면 매도합니다." }
      ],
      rule: function (p) { return "Slow Stoch 14/3/3 · %K가 " + p.buy + " 아래일 때 %D 상향 돌파하면 매수, %K가 " + p.sell + " 위일 때 %D 하향 돌파하면 매도"; },
      defaults: { buy: 20, sell: 80 }
    },
    ma120: {
      label: "이동평균선",
      fields: [
        { key: "buy", label: "이평 기간 (봉)", def: 120, help: "이 기간 단순이동평균을 종가가 상향 돌파하면 매수, 하향 이탈하면 매도합니다." }
      ],
      rule: function (p) { return "종가와 MA" + p.buy + " 상·하향 교차"; },
      defaults: { buy: 120, sell: 120 }
    },
    etf: {
      label: "ETF 순유입",
      fields: [
        { key: "buy", label: "매수 기준 (3일 합계, 백만 $)", def: 0, help: "3일 합계가 이 값을 상향 돌파하면 매수합니다." },
        { key: "sell", label: "매도 기준 (3일 합계, 백만 $)", def: 0, help: "3일 합계가 이 값을 하향 돌파하면 매도합니다." }
      ],
      rule: function (p) { return "일별 순유입 3일 합계 " + p.buy + " 초과 매수 / " + p.sell + " 미만 매도 (백만 달러)"; },
      defaults: { buy: 0, sell: 0 }
    },
    cbprem: {
      label: "코인베이스 프리미엄",
      fields: [
        { key: "buy", label: "매수 z점수", def: 0.5, help: "3봉 평균이 200봉 평균보다 이만큼 표준편차 위로 오르면 매수합니다." },
        { key: "sell", label: "매도 z점수", def: -0.5, help: "3봉 평균이 이만큼 표준편차 아래로 내려가면 매도합니다." }
      ],
      rule: function (p) { return "코인베이스 프리미엄 3봉 평균 z ≥ " + p.buy + " 매수 / z ≤ " + p.sell + " 매도"; },
      defaults: { buy: 0.5, sell: -0.5 }
    },
    kimp: {
      label: "김치 프리미엄",
      fields: [
        { key: "buy", label: "매수 z점수", def: -0.5, help: "3봉 평균이 이만큼 표준편차 아래로 내려가면(상대적 저평가) 매수합니다." },
        { key: "sell", label: "매도 z점수", def: 0.5, help: "3봉 평균이 이만큼 표준편차 위로 오르면(과열) 매도합니다." }
      ],
      rule: function (p) { return "김치 프리미엄 3봉 평균 z ≤ " + p.buy + " 매수 / z ≥ " + p.sell + " 매도"; },
      defaults: { buy: -0.5, sell: 0.5 }
    }
  };

  /* ---------------------------------------------------------------- 도우미 */
  function readJSON(key, fallback) {
    try {
      var raw = localStorage.getItem(key);
      if (!raw) return fallback;
      var v = JSON.parse(raw);
      return v === null || v === undefined ? fallback : v;
    } catch (e) { return fallback; }
  }
  function writeJSON(key, value) {
    try { localStorage.setItem(key, JSON.stringify(value)); } catch (e) { /* 저장 불가 시 무시 */ }
  }
  function msg(text, isWarn) {
    if (!formMsg) return;
    formMsg.textContent = text || "";
    formMsg.className = "st-msg" + (isWarn ? " is-warn" : "");
  }
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined && text !== null) n.textContent = text;
    return n;
  }
  function cards() {
    return Array.prototype.slice.call(board.querySelectorAll(".st-card"));
  }
  function cardById(id) {
    return board.querySelector('.st-card[data-id="' + String(id).replace(/"/g, "") + '"]');
  }
  function fieldHTML(card, field) {
    var box = card.querySelector('[data-field="' + field + '"]');
    if (!box) return "";
    var body = box.querySelector("ul") || box.querySelector("p");
    return body ? body.innerHTML : "";
  }
  function num(v, d) {
    var n = parseFloat(String(v == null ? "" : v).replace(/,/g, ""));
    return isFinite(n) ? n : d;
  }

  /* ---------------------------------------------------------------- 필터 */
  function applyFilter(f) {
    activeFilter = f || "all";
    var shown = 0;
    cards().forEach(function (card) {
      var ok = activeFilter === "all" || card.getAttribute("data-type") === activeFilter;
      card.hidden = !ok;
      if (ok) shown++;
    });
    Array.prototype.forEach.call(document.querySelectorAll(".st-filter"), function (b) {
      var on = b.getAttribute("data-filter") === activeFilter;
      b.classList.toggle("is-active", on);
      b.setAttribute("aria-pressed", on ? "true" : "false");
    });
    if (filterNote) filterNote.innerHTML = (activeFilter === "all" ? "전체" : (activeFilter === "trend" ? "추세·모멘텀" : "수급·프리미엄")) + " <strong>" + shown + "</strong>개 전략 표시 중";
    if (boardCount) boardCount.textContent = shown + "개 전략";
  }

  /* ---------------------------------------------------------------- 비교 */
  function syncPicks() {
    Array.prototype.forEach.call(board.querySelectorAll("input[data-compare]"), function (cb) {
      var id = cb.getAttribute("data-compare");
      var on = compareIds.indexOf(id) !== -1;
      cb.checked = on;
      var card = cb.closest ? cb.closest(".st-card") : null;
      if (card) card.classList.toggle("is-picked", on);
      cb.disabled = compareIds.length >= MAX_CMP && !on;
    });
    if (cmpCount) cmpCount.textContent = compareIds.length + " / " + MAX_CMP;
  }

  function onPick(cb, id) {
    if (cb.checked) {
      if (compareIds.indexOf(id) === -1) {
        if (compareIds.length >= MAX_CMP) {
          cb.checked = false;
          msg("비교는 최대 " + MAX_CMP + "개까지 담을 수 있습니다. 하나를 빼고 다시 담아 주세요.", true);
          return;
        }
        compareIds.push(id);
      }
    } else {
      compareIds = compareIds.filter(function (x) { return x !== id; });
    }
    writeJSON(LS_CMP, compareIds);
    msg("");
    syncPicks();
    renderCompare();
  }

  function renderCompare() {
    if (!cmpGrid) return;
    var picked = compareIds.map(cardById).filter(Boolean);
    if (picked.length < 2) {
      if (cmpWrap) cmpWrap.hidden = true;
      if (cmpEmpty) {
        cmpEmpty.hidden = false;
        cmpEmpty.innerHTML = compareIds.length === 1
          ? "1개를 담았습니다. <strong>한 개 더</strong> 담으면 나란히 비교됩니다."
          : "아직 담은 전략이 없습니다. 위 보드에서 <strong>비교에 담기</strong>를 눌러 주세요.";
      }
      if (cmpHint) cmpHint.style.display = "none";
      return;
    }
    if (cmpEmpty) cmpEmpty.hidden = true;
    if (cmpWrap) cmpWrap.hidden = false;
    if (cmpHint) cmpHint.style.display = window.matchMedia && window.matchMedia("(max-width: 900px)").matches ? "block" : "none";

    cmpGrid.style.setProperty("--n", picked.length);
    var rows = [
      { k: "유형", f: function (c) { return '<span class="badge">' + c.getAttribute("data-type-label") + "</span>"; } },
      { k: "매수 기준", f: function (c) { return fieldHTML(c, "buy"); } },
      { k: "매도·리스크", f: function (c) { return fieldHTML(c, "sell"); } },
      { k: "참고 지표", f: function (c) { return fieldHTML(c, "ind"); } },
      { k: "강점", cls: "is-pro", f: function (c) { return fieldHTML(c, "pro"); } },
      { k: "약점", cls: "is-con", f: function (c) { return fieldHTML(c, "con"); } },
      { k: "백테스트 규칙", f: function (c) { return "<p>" + c.getAttribute("data-rule") + "</p>"; } }
    ];

    var html = '<div class="st-cmp-h"></div>';
    picked.forEach(function (c) {
      html += '<div class="st-cmp-h"><span class="nm">' + c.getAttribute("data-name") + '</span><span class="tg">' + c.getAttribute("data-type-label") + "</span></div>";
    });
    rows.forEach(function (r) {
      html += '<div class="st-cmp-k">' + r.k + "</div>";
      picked.forEach(function (c) {
        html += '<div class="' + (r.cls || "") + '">' + r.f(c) + "</div>";
      });
    });
    cmpGrid.innerHTML = html;
  }

  /* ---------------------------------------------------------------- 폼 */
  function applyIndFields(ind, values) {
    var def = IND[ind] || IND.macd;
    var v = values || def.defaults;
    var f = def.fields;
    if (buyField) buyField.hidden = !f[0];
    if (sellField) sellField.hidden = !f[1];
    if (f[0]) {
      if (buyLabel) buyLabel.textContent = f[0].label;
      if (buyEl) { buyEl.step = "0.1"; buyEl.value = (v.buy !== undefined ? v.buy : f[0].def); }
      if (buyHelp) buyHelp.textContent = f[0].help;
    }
    if (f[1]) {
      if (sellLabel) sellLabel.textContent = f[1].label;
      if (sellEl) { sellEl.step = "0.1"; sellEl.value = (v.sell !== undefined ? v.sell : f[1].def); }
      if (sellHelp) sellHelp.textContent = f[1].help;
    }
    updatePreview();
  }

  function formStrategy() {
    var ind = indEl ? indEl.value : "macd";
    var def = IND[ind] || IND.macd;
    var p = { buy: num(buyEl && buyEl.value, def.defaults.buy), sell: num(sellEl && sellEl.value, def.defaults.sell) };
    var s = { name: (nameEl && nameEl.value || "").trim(), ind: ind };
    if (def.fields[0]) s.buy = p.buy;
    if (def.fields[1]) s.sell = p.sell;
    return s;
  }

  function ruleOf(s) {
    var def = IND[s.ind] || IND.macd;
    return typeof def.rule === "function" ? def.rule(s) : def.rule;
  }

  function updatePreview() {
    if (!preview) return;
    var s = formStrategy();
    preview.innerHTML = "<strong>규칙 미리보기</strong> — " + ruleOf(s);
  }

  function fillForm(s) {
    if (!s) return;
    if (nameEl) nameEl.value = s.name || "";
    if (indEl) indEl.value = s.ind || "macd";
    applyIndFields(s.ind || "macd", { buy: s.buy, sell: s.sell });
    updatePreview();
  }

  /* ---------------------------------------------------------------- 저장 */
  function loadMine() {
    var list = readJSON(LS_MINE, []);
    return Array.isArray(list) ? list : [];
  }
  function setActive(s) {
    writeJSON(LS_ACTIVE, s || null);
    window.dispatchEvent(new CustomEvent("bc:strategy", { detail: s || null }));
  }
  function persistActiveIfSaved(list) {
    var active = readJSON(LS_ACTIVE, null);
    if (!active) return;
    var found = list.filter(function (x) { return x.id === active.id && x.name === active.name; })[0];
    if (found) setActive(found);
  }

  function saveCurrent() {
    var s = formStrategy();
    if (!s.name) {
      msg("전략 이름을 입력해 주세요.", true);
      if (nameEl) nameEl.focus();
      return null;
    }
    var list = loadMine();
    var existing = editingId ? list.filter(function (x) { return x.id === editingId; })[0] : null;
    if (existing) {
      existing.name = s.name;
      existing.ind = s.ind;
      existing.buy = s.buy;
      existing.sell = s.sell;
      existing.savedAt = Date.now();
    } else {
      existing = {
        id: "m" + Date.now().toString(36),
        name: s.name.slice(0, 40),
        ind: s.ind,
        buy: s.buy,
        sell: s.sell,
        savedAt: Date.now()
      };
      list.unshift(existing);
      if (list.length > MAX_MINE) list = list.slice(0, MAX_MINE);
    }
    writeJSON(LS_MINE, list);
    editingId = existing.id;
    setActive(existing);
    renderMine();
    if (includeEl && !includeEl.checked) {
      includeEl.checked = true;
      window.dispatchEvent(new CustomEvent("bc:include", { detail: true }));
    }
    msg("저장했습니다. 백테스트 표에 반영됩니다.");
    return existing;
  }

  function renderMine() {
    if (!mineList) return;
    var list = loadMine();
    mineList.innerHTML = "";
    if (mineCount) mineCount.textContent = String(list.length);
    if (mineEmpty) mineEmpty.hidden = list.length > 0;

    list.forEach(function (s) {
      var row = el("div", "st-mine");
      row.appendChild(el("span", "nm", s.name));
      row.appendChild(el("span", "tg", ruleOf(s)));

      var bt = el("button", "", "백테스트");
      bt.type = "button";
      bt.addEventListener("click", function () {
        editingId = s.id;
        fillForm(s);
        setActive(s);
        msg('"' + s.name + '" 규칙을 백테스트 표에 적용했습니다.');
        var target = document.getElementById("backtest");
        if (target) {
          try { target.scrollIntoView({ behavior: "smooth", block: "start" }); }
          catch (e) { target.scrollIntoView(); }
        }
      });

      var edit = el("button", "", "불러오기");
      edit.type = "button";
      edit.addEventListener("click", function () {
        editingId = s.id;
        fillForm(s);
        msg('"' + s.name + '" 규칙을 양식에 불러왔습니다. 값만 고쳐 다시 저장하세요.');
        if (form) form.scrollIntoView({ behavior: "smooth", block: "center" });
      });

      var del = el("button", "", "삭제");
      del.type = "button";
      del.addEventListener("click", function () {
        var next = loadMine().filter(function (x) { return x.id !== s.id; });
        writeJSON(LS_MINE, next);
        var active = readJSON(LS_ACTIVE, null);
        if (active && active.id === s.id) setActive(null);
        if (editingId === s.id) editingId = null;
        renderMine();
        msg('"' + s.name + '" 전략을 삭제했습니다.');
      });

      row.appendChild(bt);
      row.appendChild(edit);
      row.appendChild(del);
      mineList.appendChild(row);
    });
  }

  /* ---------------------------------------------------------------- 공유 */
  function encode(s) {
    var payload = { v: 2, n: s.name, i: s.ind, b: s.buy, s: s.sell };
    var json = JSON.stringify(payload);
    var bytes = new TextEncoder().encode(json);
    var bin = "";
    for (var i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
    return btoa(bin).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
  }
  function decode(code) {
    var str = String(code).replace(/-/g, "+").replace(/_/g, "/");
    while (str.length % 4) str += "=";
    var bin = atob(str);
    var bytes = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    var obj = JSON.parse(new TextDecoder().decode(bytes));
    if (!obj || typeof obj.n !== "string") return null;
    if (!IND[obj.i]) return null;
    return { name: String(obj.n).slice(0, 40), ind: obj.i, buy: num(obj.b, undefined), sell: num(obj.s, undefined) };
  }

  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text);
    return new Promise(function (resolve, reject) {
      try {
        if (shareUrl) {
          shareUrl.focus();
          shareUrl.select();
          document.execCommand("copy");
          resolve();
        } else reject(new Error("no input"));
      } catch (e) { reject(e); }
    });
  }

  function shareCurrent() {
    var s = formStrategy();
    if (!s.name) {
      msg("공유하려면 전략 이름을 먼저 입력해 주세요.", true);
      if (nameEl) nameEl.focus();
      return;
    }
    var base = location.href.split("#")[0].split("?")[0];
    var url = base + "?s=" + encode(s);
    if (shareBox) shareBox.hidden = false;
    if (shareUrl) shareUrl.value = url;
    copyText(url).then(function () {
      msg("공유 링크를 복사했습니다. 링크를 받은 사람이 열면 같은 규칙이 입력됩니다.");
    }).catch(function () {
      msg("링크를 만들었습니다. 아래 칸의 주소를 복사해 주세요.", true);
    });
  }

  function loadSharedFromUrl() {
    var m = location.search.match(/[?&]s=([^&]+)/);
    if (!m) return;
    var s = null;
    try { s = decode(decodeURIComponent(m[1])); } catch (e) { s = null; }
    if (!s) {
      msg("공유 링크를 읽지 못했습니다. 주소가 잘리지 않았는지 확인해 주세요.", true);
      return;
    }
    editingId = null;
    fillForm(s);
    setActive({ name: s.name, ind: s.ind, buy: s.buy, sell: s.sell });
    msg('공유받은 전략 "' + s.name + '"을(를) 불러왔습니다. 백테스트 표에도 적용했습니다.');
  }

  /* ---------------------------------------------------------------- 이벤트 */
  if (filterBar) {
    filterBar.addEventListener("click", function (e) {
      var btn = e.target.closest ? e.target.closest(".st-filter") : null;
      if (!btn) return;
      applyFilter(btn.getAttribute("data-filter") || "all");
    });
  }

  Array.prototype.forEach.call(board.querySelectorAll("input[data-compare]"), function (cb) {
    cb.addEventListener("change", function () { onPick(cb, cb.getAttribute("data-compare")); });
  });

  if (cmpClear) {
    cmpClear.addEventListener("click", function () {
      compareIds = [];
      writeJSON(LS_CMP, compareIds);
      syncPicks();
      renderCompare();
      msg("");
    });
  }

  if (indEl) {
    indEl.addEventListener("change", function () {
      editingId = null;
      applyIndFields(indEl.value);
    });
  }
  [buyEl, sellEl].forEach(function (input) {
    if (!input) return;
    input.addEventListener("input", updatePreview);
    input.addEventListener("change", updatePreview);
  });

  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      saveCurrent();
    });
  }

  if (includeEl) {
    includeEl.addEventListener("change", function () {
      window.dispatchEvent(new CustomEvent("bc:include", { detail: includeEl.checked }));
      if (includeEl.checked && !readJSON(LS_ACTIVE, null)) {
        msg("먼저 내 전략을 저장하면 표에 함께 표시됩니다.", true);
      }
    });
  }

  var shareBtn = document.getElementById("stShare");
  if (shareBtn) shareBtn.addEventListener("click", shareCurrent);

  if (copyBtn) {
    copyBtn.addEventListener("click", function () {
      if (!shareUrl || !shareUrl.value) return;
      copyText(shareUrl.value).then(function () { msg("공유 링크를 복사했습니다."); })
        .catch(function () { msg("복사하지 못했습니다. 주소를 직접 선택해 주세요.", true); });
    });
  }

  var resetBtn = document.getElementById("stReset");
  if (resetBtn) {
    resetBtn.addEventListener("click", function () {
      editingId = null;
      if (nameEl) nameEl.value = "";
      if (indEl) indEl.value = "stoch";
      applyIndFields("stoch");
      if (shareBox) shareBox.hidden = true;
      msg("");
    });
  }

  /* ---------------------------------------------------------------- 시작 */
  compareIds = readJSON(LS_CMP, []).filter(function (id) { return !!cardById(id); }).slice(0, MAX_CMP);
  syncPicks();
  renderCompare();
  applyFilter("all");

  var activeStored = readJSON(LS_ACTIVE, null);
  if (activeStored && IND[activeStored.ind]) {
    editingId = activeStored.id || null;
    fillForm(activeStored);
  } else {
    if (indEl) indEl.value = "stoch";
    applyIndFields("stoch");
  }
  renderMine();
  loadSharedFromUrl();
})();
