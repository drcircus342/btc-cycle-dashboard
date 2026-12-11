/* ==========================================================================
   strategies.js — strategy board (filters, comparison, my strategies, share links)
   Storage: this browser's localStorage only. Never sent to a server.
   ========================================================================== */
(function () {
  "use strict";

  var LS_MINE = "btc.st.mine.v1.en";
  var LS_CMP = "btc.st.cmp.v1.en";
  var MAX_CMP = 3;
  var MAX_MINE = 12;

  var TYPES = {
    hodl: "Langfristiges Wachstum",
    macro: "Makro-Liquidität",
    onchain: "On-Chain-Zyklus",
    chart: "Chart & Risiko"
  };
  var SHORT = { hodl: "Langfristig", macro: "Makro-Liquidität", onchain: "On-Chain-Zyklus", chart: "Chart & Risiko" };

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

  var activeFilter = "all";
  var compareIds = [];

  /* ---------- helpers ---------- */
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined && text !== null) n.textContent = text;
    return n;
  }
  function initials(name) {
    var s = String(name || "?").replace(/[\s·.()\-]/g, "");
    return s.slice(0, 2);
  }
  function readJSON(key, fallback) {
    try {
      var raw = localStorage.getItem(key);
      if (!raw) return fallback;
      var v = JSON.parse(raw);
      return v === null || v === undefined ? fallback : v;
    } catch (e) {
      return fallback;
    }
  }
  function writeJSON(key, value) {
    try { localStorage.setItem(key, JSON.stringify(value)); } catch (e) { /* ignore when storage is unavailable */ }
  }
  function msg(text, isWarn) {
    if (!formMsg) return;
    formMsg.textContent = text || "";
    formMsg.className = "st-msg" + (isWarn ? " is-warn" : "");
  }
  function allCards() {
    return Array.prototype.slice.call(board.querySelectorAll(".st-card"));
  }
  function cardById(id) {
    return board.querySelector('.st-card[data-id="' + String(id).replace(/"/g, "") + '"]');
  }
  function blockHTML(card, field) {
    var block = card.querySelector('.st-block[data-field="' + field + '"]');
    if (!block) return "—";
    var clone = block.cloneNode(true);
    var h = clone.querySelector("h4");
    if (h) h.parentNode.removeChild(h);
    var html = clone.innerHTML.trim();
    return html || "—";
  }

  /* ---------- collapse / expand cards (accordion) ---------- */
  var ACC = {
    open: "Details ansehen ▾",
    close: "Einklappen ▴",
    expandAll: "Alle ausklappen",
    collapseAll: "Alle einklappen",
    ariaOpen: "Die vollständige Strategie zeigen",
    ariaClose: "Die vollständige Strategie verbergen"
  };

  function wrapCard(card) {
    if (card.querySelector(".st-body")) return;
    var body = el("div", "st-body");
    var inner = el("div", "st-body-inner");
    body.appendChild(inner);
    Array.prototype.slice.call(card.children).forEach(function (child) {
      if (child.classList && (child.classList.contains("st-block") || child.classList.contains("st-bt-line"))) {
        inner.appendChild(child);
      }
    });
    var foot = card.querySelector(".st-foot");
    if (foot) card.insertBefore(body, foot);
    else card.appendChild(body);
  }

  function ensureToggle(card) {
    var foot = card.querySelector(".st-foot");
    if (!foot || foot.querySelector(".st-toggle")) return;
    var btn = el("button", "st-toggle");
    btn.type = "button";
    btn.textContent = ACC.open;
    btn.setAttribute("aria-expanded", "false");
    btn.setAttribute("aria-label", ACC.ariaOpen);
    foot.appendChild(btn);
  }

  function setOpen(card, open) {
    if (!card) return;
    card.classList.toggle("is-open", !!open);
    var btn = card.querySelector(".st-toggle");
    if (btn) {
      btn.textContent = open ? ACC.close : ACC.open;
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      btn.setAttribute("aria-label", open ? ACC.ariaClose : ACC.ariaOpen);
    }
  }

  /* the visitor's own and shared strategies open straight away */
  function initCard(card, open) {
    wrapCard(card);
    ensureToggle(card);
    setOpen(card, open === undefined ? false : open);
  }

  function initAccordion() {
    allCards().forEach(function (card) {
      initCard(card, card.dataset.source === "mine" || card.dataset.source === "shared");
    });
  }

  function toggleCard(card) {
    if (!card) return;
    setOpen(card, !card.classList.contains("is-open"));
  }

  /* ---------- my strategies store ---------- */
  function loadMine() {
    var list = readJSON(LS_MINE, []);
    return Array.isArray(list) ? list.filter(function (s) {
      return s && typeof s.id === "string" && typeof s.name === "string";
    }) : [];
  }
  function saveMine(list) {
    writeJSON(LS_MINE, list.slice(0, MAX_MINE));
  }

  /* ---------- backtest rules (link to the simulator) ---------- */
  var BT_BUY = { always: "always accumulate", dd: "Kauf bei -{v} % vom ATH", ma: "Kauf bei {v}× des 200-Wochen-MA" };
  var BT_SELL = { none: "no selling", target: "20 % verkaufen bei +{v} %", ma: "25 % verkaufen bei {v}× des MA", trail: "stop at -{v}% from high" };

  function btLabel(bt) {
    if (!bt) return "";
    var buy = (BT_BUY[bt.buyMode] || BT_BUY.dd).replace("{v}", String(bt.buyVal));
    var sell = (BT_SELL[bt.sellMode] || BT_SELL.none).replace("{v}", String(bt.sellVal));
    return buy + " · " + sell;
  }

  function readBtFromForm() {
    var buyMode = document.getElementById("stBtBuy").value;
    var sellMode = document.getElementById("stBtSell").value;
    var buyVal = parseFloat(document.getElementById("stBtBuyVal").value);
    var sellVal = parseFloat(document.getElementById("stBtSellVal").value);
    if (isNaN(buyVal)) buyVal = buyMode === "ma" ? 1 : 30;
    if (isNaN(sellVal)) sellVal = sellMode === "ma" ? 2.5 : (sellMode === "target" ? 100 : 20);
    if (!BT_BUY[buyMode]) buyMode = "dd";
    if (!BT_SELL[sellMode]) sellMode = "none";
    return {
      buyMode: buyMode, buyVal: clampBt(buyVal, 0.1, 900),
      sellMode: sellMode, sellVal: clampBt(sellVal, 0.1, 900)
    };
  }

  function clampBt(v, a, b) {
    if (!isFinite(v)) return a;
    return Math.round(Math.min(b, Math.max(a, v)) * 100) / 100;
  }

  function normalizeBt(bt) {
    if (!bt || typeof bt !== "object") return null;
    if (!BT_BUY[bt.buyMode] || !BT_SELL[bt.sellMode]) return null;
    return {
      buyMode: bt.buyMode, buyVal: clampBt(parseFloat(bt.buyVal), 0.1, 900),
      sellMode: bt.sellMode, sellVal: clampBt(parseFloat(bt.sellVal), 0.1, 900)
    };
  }

  function openInSimulator(bt, name) {
    if (!bt || !window.BTCBacktest || !window.BTCBacktest.applyParams) {
      msg("Der Simulator ist noch nicht bereit. Bitte versuchen Sie es gleich noch einmal.", true);
      return;
    }
    window.BTCBacktest.applyParams(bt, name, { scroll: true });
    msg("Applied the \u2018" + (name || "Meine Strategie") + "\u2019 rules in the backtester.");
  }

  /* ---------- build cards (mine and shared) ---------- */
  function buildCard(s) {
    var card = el("article", "st-card");
    card.dataset.source = s.origin;
    card.dataset.id = s.id;
    card.dataset.type = TYPES[s.type] ? s.type : "onchain";
    card.dataset.name = s.name;
    card.dataset.typeLabel = SHORT[s.type] || SHORT.onchain;
    if (s.origin === "shared") card.classList.add("is-shared");
    if (s.origin === "mine") card.classList.add("is-mine");

    var head = el("header", "st-head");
    var av = el("span", "st-avatar", initials(s.name));
    av.setAttribute("aria-hidden", "true");
    var idBox = el("div", "st-id");
    idBox.appendChild(el("h3", null, s.name));
    idBox.appendChild(el("p", "st-org", s.origin === "shared" ? "Mit Ihnen geteilt" : "Von Ihnen hinzugefügt"));
    var badges = el("div", "st-badges");
    if (s.origin === "shared") {
      var bb = el("span", "badge badge-btc", "Geteilt");
      badges.appendChild(bb);
    }
    idBox.appendChild(badges);
    head.appendChild(av);
    head.appendChild(idBox);
    head.appendChild(el("span", "st-type", SHORT[s.type] || SHORT.onchain));
    card.appendChild(head);

    if (s.line) card.appendChild(el("p", "st-line", s.line));

    if (s.bt) {
      var btLine = el("p", "st-bt-line");
      btLine.appendChild(el("strong", null, "Backtest rules · "));
      btLine.appendChild(document.createTextNode(btLabel(s.bt)));
      card.appendChild(btLine);
    }

    card.appendChild(makeBlock("buy", "Kaufregel", s.buy));
    card.appendChild(makeBlock("sell", "Verkaufs- und Risikoregel", s.sell));
    if (s.ind) card.appendChild(makeBlock("ind", "Indikatoren", s.ind));

    var foot = el("div", "st-foot");
    var label = el("label", "st-pick");
    var cb = document.createElement("input");
    cb.type = "checkbox";
    cb.setAttribute("data-compare", s.id);
    cb.setAttribute("aria-label", s.name + ": add to comparison");
    label.appendChild(cb);
    label.appendChild(el("span", null, "Vergleichen"));
    foot.appendChild(label);

    var actions = el("div", "pk-inline-btns");
    if (s.bt) {
      var simBtn = el("button", "btn btn-sm", "Im Simulator öffnen");
      simBtn.type = "button";
      simBtn.addEventListener("click", function () { openInSimulator(s.bt, s.name); });
      actions.appendChild(simBtn);
    }
    if (s.origin === "shared") {
      var save = el("button", "btn btn-sm", "Zu meinem Brett hinzufügen");
      save.type = "button";
      save.addEventListener("click", function () {
        var list = loadMine();
        list.unshift({
          id: "mine-" + Date.now(),
          name: s.name, type: s.type, buy: s.buy, sell: s.sell, ind: s.ind, line: s.line,
          bt: s.bt || null
        });
        saveMine(list);
        card.parentNode.removeChild(card);
        renderMine();
        applyFilter(activeFilter);
        renderCompare();
        msg("Die geteilte Strategie wurde zu Ihrem Brett hinzugefügt.");
      });
      actions.appendChild(save);
    }
    if (s.origin === "mine") {
      var del = el("button", "st-mine-del", "Löschen");
      del.type = "button";
      del.style.cssText = "font-family:inherit;font-size:.74rem;font-weight:700;color:var(--muted);background:transparent;border:1px solid var(--line);border-radius:6px;padding:3px 9px;cursor:pointer;";
      del.addEventListener("click", function () {
        var list = loadMine().filter(function (x) { return x.id !== s.id; });
        saveMine(list);
        compareIds = compareIds.filter(function (x) { return x !== s.id; });
        writeJSON(LS_CMP, compareIds);
        renderMine();
        applyFilter(activeFilter);
        renderCompare();
        msg("Strategie gelöscht.");
      });
      actions.appendChild(del);
    }
    foot.appendChild(actions);
    card.appendChild(foot);

    cb.addEventListener("change", function () { onPick(cb, s.id); });
    initCard(card, true);
    return card;
  }

  function makeBlock(field, title, text) {
    var b = el("div", "st-block");
    b.setAttribute("data-field", field);
    b.appendChild(el("h4", null, title));
    b.appendChild(el("p", null, text));
    return b;
  }

  /* ---------- my strategy list ---------- */
  function renderMine() {
    var list = loadMine();
    /* drop the mine cards already on the board before redrawing (no duplicates) */
    Array.prototype.slice.call(board.querySelectorAll('.st-card[data-source="mine"]')).forEach(function (c) {
      if (c.parentNode) c.parentNode.removeChild(c);
    });
    if (mineList) mineList.innerHTML = "";
    list.forEach(function (s) {
      var card = buildCard({
        id: s.id, name: s.name, type: s.type, buy: s.buy, sell: s.sell,
        ind: s.ind, line: s.line, bt: s.bt, origin: "mine"
      });
      board.appendChild(card);
      if (mineList) {
        var row = el("div", "st-mine");
        var left = el("div");
        left.appendChild(el("span", "nm", s.name));
        left.appendChild(el("span", "tg", SHORT[s.type] || ""));
        row.appendChild(left);
        var btn = el("button", null, "Löschen");
        btn.type = "button";
        btn.addEventListener("click", function () {
          var next = loadMine().filter(function (x) { return x.id !== s.id; });
          saveMine(next);
          compareIds = compareIds.filter(function (x) { return x !== s.id; });
          writeJSON(LS_CMP, compareIds);
          var c = cardById(s.id);
          if (c && c.parentNode) c.parentNode.removeChild(c);
          renderMine();
          applyFilter(activeFilter);
          renderCompare();
          msg("Strategie gelöscht.");
        });
        row.appendChild(btn);
        mineList.appendChild(row);
      }
    });
    if (mineCount) mineCount.textContent = String(list.length);
    if (mineEmpty) mineEmpty.hidden = list.length > 0;
    syncPickBoxes();
  }

  /* ---------- filters ---------- */
  function applyFilter(f) {
    activeFilter = f;
    var cards = allCards();
    var shown = 0;
    cards.forEach(function (c) {
      var on = f === "all" || c.dataset.type === f;
      c.hidden = !on;
      if (on) shown += 1;
    });
    if (filterBar) {
      Array.prototype.forEach.call(filterBar.querySelectorAll(".st-filter"), function (b) {
        var on = b.dataset.filter === f;
        b.classList.toggle("is-active", on);
        b.setAttribute("aria-pressed", on ? "true" : "false");
      });
    }
    if (boardCount) boardCount.textContent = cards.length + " strategies";
    if (filterNote) {
      var label = f === "all" ? "Alle" : (TYPES[f] || "Alle");
      filterNote.innerHTML = "";
      /* a plain space disappears before an inline element, so use a no-break space */
      filterNote.appendChild(document.createTextNode(label + "\u00A0"));
      var strong = el("strong", null, String(shown));
      filterNote.appendChild(strong);
      filterNote.appendChild(document.createTextNode("\u00A0Strategien angezeigt"));
    }
  }

  function countByType(type) {
    return allCards().filter(function (c) { return c.dataset.type === type; }).length;
  }

  function refreshFilterCounts() {
    if (!filterBar) return;
    Array.prototype.forEach.call(filterBar.querySelectorAll(".st-filter"), function (b) {
      var f = b.dataset.filter;
      var n = f === "all" ? allCards().length : countByType(f);
      var badge = b.querySelector(".n");
      if (badge) badge.textContent = String(n);
    });
  }

  /* ---------- comparison ---------- */
  function onPick(cb, id) {
    if (cb.checked) {
      if (compareIds.length >= MAX_CMP) {
        cb.checked = false;
        msg("Sie können bis zu " + MAX_CMP + " strategies.", true);
        return;
      }
      if (compareIds.indexOf(id) === -1) compareIds.push(id);
      msg("");
    } else {
      compareIds = compareIds.filter(function (x) { return x !== id; });
    }
    var card = cardById(id);
    if (card) card.classList.toggle("is-picked", cb.checked);
    writeJSON(LS_CMP, compareIds);
    renderCompare();
  }

  function renderCompare() {
    compareIds = compareIds.filter(function (id) { return !!cardById(id); });
    if (!cmpGrid || !cmpWrap) return;

    if (!compareIds.length) {
      cmpWrap.hidden = true;
      if (cmpEmpty) cmpEmpty.hidden = false;
      if (cmpHint) cmpHint.hidden = true;
      if (cmpCount) cmpCount.textContent = "0 / " + MAX_CMP;
      cmpGrid.innerHTML = "";
      cmpGrid.removeAttribute("style");
      return;
    }

    cmpWrap.hidden = false;
    if (cmpEmpty) cmpEmpty.hidden = true;
    if (cmpHint) cmpHint.hidden = false;
    if (cmpCount) cmpCount.textContent = compareIds.length + " / " + MAX_CMP;
    cmpGrid.innerHTML = "";

    var cards = compareIds.map(cardById).filter(Boolean);
    var narrow = window.matchMedia("(max-width: 760px)").matches;
    var rows = [
      { k: "Kaufregel", field: "buy" },
      { k: "Verkauf & Risiko", field: "sell" },
      { k: "Indikatoren", field: "ind" },
      { k: "Stärken", field: "pro" },
      { k: "Schwächen", field: "con" }
    ];

    if (narrow) {
      cmpGrid.className = "st-cmp is-stacked";
      cmpGrid.removeAttribute("style");
      cards.forEach(function (c) {
        var box = el("div", "st-cmp-block");
        var bh = el("div", "st-cmp-bhead");
        bh.appendChild(el("span", "nm", c.dataset.name || "Ohne Titel"));
        bh.appendChild(el("span", "tg", c.dataset.typeLabel || ""));
        box.appendChild(bh);
        rows.forEach(function (r) {
          var row = el("div", "st-cmp-brow");
          row.appendChild(el("span", "k", r.k));
          var v = el("div", "v");
          v.innerHTML = blockHTML(c, r.field);
          row.appendChild(v);
          box.appendChild(row);
        });
        cmpGrid.appendChild(box);
      });
      if (cmpHint) cmpHint.textContent = "Die Strategien sind untereinander gestapelt.";
      return;
    }

    cmpGrid.className = "st-cmp";
    cmpGrid.style.setProperty("--n", String(compareIds.length));

    /* header */
    cmpGrid.appendChild(el("div", "st-cmp-k", ""));
    cards.forEach(function (c) {
      var h = el("div", "st-cmp-h");
      h.appendChild(el("span", "nm", c.dataset.name || "Ohne Titel"));
      var tg = el("span", "tg", c.dataset.typeLabel || "");
      h.appendChild(tg);
      cmpGrid.appendChild(h);
    });

    rows.forEach(function (r) {
      cmpGrid.appendChild(el("div", "st-cmp-k", r.k));
      cards.forEach(function (c) {
        var cell = el("div", "st-cmp-cell");
        cell.innerHTML = blockHTML(c, r.field);
        cmpGrid.appendChild(cell);
      });
    });
    if (cmpHint) cmpHint.textContent = "Seitlich wischen, um alle " + compareIds.length + " Strategien zu sehen →";
  }

  function syncPickBoxes() {
    Array.prototype.forEach.call(board.querySelectorAll("input[data-compare]"), function (cb) {
      var on = compareIds.indexOf(cb.getAttribute("data-compare")) !== -1;
      cb.checked = on;
      var card = cb.closest ? cb.closest(".st-card") : null;
      if (card) card.classList.toggle("is-picked", on);
    });
  }

  /* ---------- share links ---------- */
  function encodeStrategy(s) {
    var payload = { v: 1, n: s.name, t: s.type, b: s.buy, s: s.sell, i: s.ind || "", l: s.line || "" };
    if (s.bt) payload.q = { b: s.bt.buyMode, bv: s.bt.buyVal, s: s.bt.sellMode, sv: s.bt.sellVal };
    var bytes = new TextEncoder().encode(JSON.stringify(payload));
    var bin = "";
    for (var i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
    return btoa(bin).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
  }

  function decodeStrategy(code) {
    var s = String(code).replace(/-/g, "+").replace(/_/g, "/");
    while (s.length % 4) s += "=";
    var bin = atob(s);
    var bytes = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    var obj = JSON.parse(new TextDecoder().decode(bytes));
    if (!obj || typeof obj.n !== "string" || !obj.n.trim()) return null;
    return {
      id: "shared-1",
      origin: "shared",
      name: String(obj.n).slice(0, 60),
      type: TYPES[obj.t] ? obj.t : "onchain",
      buy: String(obj.b || "").slice(0, 500) || "Der Autor hat die Kaufregel leer gelassen.",
      sell: String(obj.s || "").slice(0, 500) || "Der Autor hat die Verkaufsregel leer gelassen.",
      ind: String(obj.i || "").slice(0, 200),
      line: String(obj.l || "").slice(0, 160),
      bt: obj.q ? normalizeBt({ buyMode: obj.q.b, buyVal: obj.q.bv, sellMode: obj.q.s, sellVal: obj.q.sv }) : null
    };
  }

  function currentStrategyFromForm() {
    var name = (document.getElementById("stName").value || "").trim();
    var buy = (document.getElementById("stBuy").value || "").trim();
    var sell = (document.getElementById("stSell").value || "").trim();
    var ind = (document.getElementById("stInd").value || "").trim();
    var line = (document.getElementById("stLine").value || "").trim();
    var type = document.getElementById("stType").value;
    if (!name) { msg("Bitte geben Sie einen Namen für die Strategie ein.", true); document.getElementById("stName").focus(); return null; }
    if (!buy) { msg("Bitte geben Sie eine Kaufregel ein.", true); document.getElementById("stBuy").focus(); return null; }
    if (!sell) { msg("Bitte geben Sie eine Verkaufs- oder Stop-Regel ein.", true); document.getElementById("stSell").focus(); return null; }
    return { name: name, type: type, buy: buy, sell: sell, ind: ind, line: line, bt: readBtFromForm() };
  }

  function showShare(s) {
    var base = location.href.split("#")[0].split("?")[0];
    var url = base + "?shared=" + encodeStrategy(s);
    if (shareBox) shareBox.hidden = false;
    if (shareUrl) shareUrl.value = url;
    return url;
  }

  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      try {
        if (shareUrl) {
          shareUrl.focus();
          shareUrl.select();
          document.execCommand("copy");
          resolve();
        } else {
          reject(new Error("no input"));
        }
      } catch (e) { reject(e); }
    });
  }

  function loadSharedFromUrl() {
    var m = location.search.match(/[?&]shared=([^&]+)/);
    if (!m) return;
    var s = null;
    try { s = decodeStrategy(decodeURIComponent(m[1])); } catch (e) { s = null; }
    if (!s) {
      msg("Der geteilte Link konnte nicht gelesen werden. Prüfen Sie, ob er abgeschnitten wurde.", true);
      return;
    }
    var card = buildCard(s);
    board.insertBefore(card, board.firstChild);
    if (s.bt && window.BTCBacktest && window.BTCBacktest.applyParams) {
      window.BTCBacktest.applyParams(s.bt, s.name);
      msg("Die geteilte Strategie steht oben auf dem Brett. Dieselben Regeln wurden unten im Backtester angewendet.");
    } else {
      msg("Die geteilte Strategie steht oben auf dem Brett.");
    }
  }

  /* ---------- events ---------- */
  if (filterBar) {
    filterBar.addEventListener("click", function (e) {
      var btn = e.target.closest ? e.target.closest(".st-filter") : null;
      if (!btn) return;
      applyFilter(btn.dataset.filter || "all");
    });
  }

  Array.prototype.forEach.call(board.querySelectorAll("input[data-compare]"), function (cb) {
    cb.addEventListener("change", function () {
      onPick(cb, cb.getAttribute("data-compare"));
    });
  });

  /* clicking the card header or the toggle opens and closes the details */
  board.addEventListener("click", function (e) {
    var t = e.target;
    if (!t || !t.closest) return;
    if (t.closest(".st-toggle")) {
      toggleCard(t.closest(".st-card"));
      return;
    }
    if (t.closest(".st-head")) toggleCard(t.closest(".st-card"));
  });

  var expandAllBtn = document.getElementById("stExpandAll");
  var collapseAllBtn = document.getElementById("stCollapseAll");
  if (expandAllBtn) {
    expandAllBtn.addEventListener("click", function () {
      allCards().forEach(function (c) { setOpen(c, true); });
    });
  }
  if (collapseAllBtn) {
    collapseAllBtn.addEventListener("click", function () {
      allCards().forEach(function (c) { setOpen(c, false); });
    });
  }

  if (cmpClear) {
    cmpClear.addEventListener("click", function () {
      compareIds = [];
      writeJSON(LS_CMP, compareIds);
      syncPickBoxes();
      renderCompare();
      msg("");
    });
  }

  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var s = currentStrategyFromForm();
      if (!s) return;
      var list = loadMine();
      if (list.length >= MAX_MINE) {
        msg("Sie können bis zu " + MAX_MINE + " Strategien speichern. Löschen Sie eine und versuchen Sie es erneut.", true);
        return;
      }
      var item = {
        id: "mine-" + Date.now() + "-" + Math.floor(Math.random() * 1000),
        name: s.name, type: s.type, buy: s.buy, sell: s.sell, ind: s.ind, line: s.line, bt: s.bt
      };
      list.unshift(item);
      saveMine(list);
      renderMine();
      applyFilter(activeFilter);
      refreshFilterCounts();
      var card = cardById(item.id);
      if (card) {
        card.scrollIntoView({ behavior: "smooth", block: "center" });
      }
      msg("Zum Brett hinzugefügt. Drücken Sie „Share-Link kopieren“, um einen Link für diese Strategie zu erstellen.");
    });
  }

  var shareBtn = document.getElementById("stShare");
  if (shareBtn) {
    shareBtn.addEventListener("click", function () {
      var s = currentStrategyFromForm();
      if (!s) return;
      var url = showShare(s);
      copyText(url).then(function () {
        msg("Share-Link kopiert. Senden Sie die Adresse unten.");
      }).catch(function () {
        msg("Link erstellt. Bitte kopieren Sie die Adresse unten manuell.", true);
      });
      if (shareUrl) shareUrl.focus();
      if (shareUrl) shareUrl.select();
    });
  }

  if (copyBtn) {
    copyBtn.addEventListener("click", function () {
      if (!shareUrl || !shareUrl.value) return;
      copyText(shareUrl.value).then(function () {
        msg("Kopiert.");
      }).catch(function () {
        msg("Das Kopieren wurde blockiert. Halten Sie die Adresse gedrückt, um sie zu kopieren.", true);
      });
    });
  }

  var resetBtn = document.getElementById("stReset");
  if (resetBtn) {
    resetBtn.addEventListener("click", function () {
      if (form) form.reset();
      if (shareBox) shareBox.hidden = true;
      if (shareUrl) shareUrl.value = "";
      msg("");
    });
  }

  /* ---------- start ---------- */
  compareIds = (readJSON(LS_CMP, []) || []).filter(function (x) { return typeof x === "string"; }).slice(0, MAX_CMP);
  initAccordion();
  renderMine();
  loadSharedFromUrl();
  applyFilter("all");
  refreshFilterCounts();
  syncPickBoxes();
  renderCompare();

  /* redraw the comparison on resize (desktop table vs mobile list) */
  var narrowMq = window.matchMedia("(max-width: 760px)");
  var onMq = function () { renderCompare(); };
  if (narrowMq.addEventListener) narrowMq.addEventListener("change", onMq);
  else if (narrowMq.addListener) narrowMq.addListener(onMq);
})();
