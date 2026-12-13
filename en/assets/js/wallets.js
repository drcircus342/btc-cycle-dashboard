/* ==========================================================================
   wallets.js — wallet comparison page
   ① 4-step checklist (progress + saved in this browser)
   ② wallet recommendation from two questions (amount × purpose)
   ③ highlight the matching comparison cards
   ========================================================================== */
(function () {
  "use strict";

  var STORE_KEY = "bc-wallets-steps-v1";

  /* ------------------------------------------------------------------ */
  /* ① 4-step checklist                                                 */
  /* ------------------------------------------------------------------ */
  function initSteps() {
    var steps = document.querySelectorAll("#wlSteps .wl-step");
    if (!steps.length) return;

    var buttons = document.querySelectorAll("#wlSteps [data-check]");
    var fill = document.getElementById("wlProgressFill");
    var countEl = document.getElementById("wlDoneCount");
    var resetBtn = document.getElementById("wlReset");
    var doneMsg = document.getElementById("wlDoneMsg");
    var state = {};

    try {
      var raw = window.localStorage.getItem(STORE_KEY);
      if (raw) state = JSON.parse(raw) || {};
    } catch (e) { state = {}; }

    function save() {
      try { window.localStorage.setItem(STORE_KEY, JSON.stringify(state)); } catch (e) { /* storage blocked */ }
    }

    function paint() {
      var done = 0;
      for (var i = 0; i < buttons.length; i++) {
        var key = buttons[i].getAttribute("data-check");
        var on = !!state[key];
        buttons[i].setAttribute("aria-pressed", on ? "true" : "false");
        buttons[i].setAttribute("aria-label", on ? "Clear this step as done" : "Mark this step as done");
        var card = buttons[i].closest(".wl-step");
        if (card) card.classList.toggle("is-done", on);
        if (on) done++;
      }
      if (countEl) countEl.textContent = String(done);
      if (fill) fill.style.width = Math.round((done / buttons.length) * 100) + "%";
      if (doneMsg) doneMsg.hidden = done !== buttons.length;
    }

    for (var i = 0; i < buttons.length; i++) {
      buttons[i].addEventListener("click", function () {
        var key = this.getAttribute("data-check");
        if (state[key]) delete state[key];
        else state[key] = true;
        save();
        paint();
      });
    }

    if (resetBtn) {
      resetBtn.addEventListener("click", function () {
        state = {};
        save();
        paint();
      });
    }

    paint();
  }

  /* ------------------------------------------------------------------ */
  /* ② 10-second wallet recommendation                                  */
  /* ------------------------------------------------------------------ */
  var RECS = {
    "small+trade": {
      title: "Start with a single exchange wallet",
      tags: ["Exchange wallet", "A mobile wallet is optional"],
      note: "If you trade under $750 often, you do not need a hardware wallet yet. Trade on the exchange, and move only the small amount you will sit on to a mobile wallet.",
      bullets: [
        "What you need now: <strong>an exchange account</strong> (cost $0)",
        "Everyday money stays on the exchange",
        "Only what you hold past three months goes to a <strong>mobile wallet</strong> such as BlueWallet"
      ],
      next: "Today: look once at the network field on the exchange withdrawal screen and learn that it must read Bitcoin (BTC).",
      cost: "Estimated cost $0 · no hardware wallet yet",
      match: "exchange"
    },
    "small+hold": {
      title: "A mobile wallet (BlueWallet) is enough",
      tags: ["Mobile wallet"],
      note: "Even for the long term, under $750 a free mobile wallet comes first. Learning key management before spending on a device is the right order.",
      bullets: [
        "A <strong>free app</strong> where you practise receiving and sending",
        "Write the seed phrase on paper and split it across two places",
        "Past $2,300–3,800 is the point to consider a hardware wallet"
      ],
      next: "Today: install the app, write the seed phrase, receive $10–20 — about 30 minutes.",
      cost: "Estimated cost $0",
      match: "mobile"
    },
    "mid+trade": {
      title: "Divide it: exchange plus mobile wallet",
      tags: ["Exchange wallet", "Mobile wallet"],
      note: "Trading $750–7,500 often, keep the trading float on the exchange and the coins you will not sell yet in a mobile wallet.",
      bullets: [
        "Exchange: only <strong>what you will trade in the next month or two</strong>",
        "Mobile wallet: what you will not sell soon",
        "Past $3,800, consider adding a hardware wallet"
      ],
      next: "Today: set up the mobile wallet and move the holding amount after a $10–20 test.",
      cost: "Estimated cost $0 · a hardware wallet once you pass $3,800",
      match: "mobile"
    },
    "mid+hold": {
      title: "Time to move to a hardware wallet",
      tags: ["Hardware wallet"],
      note: "For long-term holding under $7,500, one device (about $70–80) moves the keys off the internet. That is roughly 1–2% of the amount held.",
      bullets: [
        "<strong>Ledger Nano S Plus</strong> $69 or <strong>Trezor Safe 3</strong> $79",
        "Without a PC, a Bluetooth model such as the Ledger Nano X is easier",
        "Before buying: check it is an authorised seller and the seal is intact"
      ],
      next: "Day one: write the seed phrase on paper, then wipe the device and practise restoring it once.",
      cost: "Estimated cost $70–80 (official store) plus shipping",
      match: "hw"
    },
    "large+trade": {
      title: "Exchange for trading, hardware wallet for the rest",
      tags: ["Exchange wallet", "Hardware wallet"],
      note: "Above $7,500, do not keep it all on an exchange. Leave only the trading amount there and move the rest to a hardware wallet.",
      bullets: [
        "Exchange: only <strong>what you will trade in a month or two</strong>",
        "Hardware wallet: everything else",
        "Split the seed phrase across two places, one outside the home"
      ],
      next: "Today: decide the amount to move and start with a $10–20 test transfer.",
      cost: "Estimated cost $70–80 (official store) plus shipping",
      match: "hw"
    },
    "large+hold": {
      title: "A hardware wallet plus a second backup layer",
      tags: ["Hardware wallet", "Backup"],
      note: "Holding more than $7,500 for years, one hardware wallet and a split seed phrase are the baseline. A broken device must still be recoverable.",
      bullets: [
        "One device plus <strong>the seed phrase in two places</strong>",
        "For device failure, consider a spare device or a metal backup of the same words",
        "Run a restore test on a new device once a year"
      ],
      next: "Day one after purchase: write the seed phrase, wipe the device and confirm it restores.",
      cost: "Estimated cost $70–80 plus a backup",
      match: "hw"
    }
  };

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function initFinder() {
    var amountBox = document.getElementById("wlAmount");
    var purposeBox = document.getElementById("wlPurpose");
    var out = document.getElementById("wlResult");
    if (!amountBox || !purposeBox || !out) return;

    var pick = { amount: "", purpose: "" };
    var cards = document.querySelectorAll("#wlCards .wl-card");

    function highlight(type) {
      for (var i = 0; i < cards.length; i++) {
        var t = cards[i].getAttribute("data-type");
        var on = type === "hw" ? (t === "ledger" || t === "trezor") : t === type;
        cards[i].classList.toggle("is-on", on);
      }
    }

    function render() {
      if (!pick.amount || !pick.purpose) {
        out.innerHTML =
          '<div class="wl-result-empty">' +
          '<em aria-hidden="true">👆</em>' +
          '<b>Tap the two questions on the left</b>' +
          '<span>Your recommended wallet and the reason appear here as soon as you choose.</span>' +
          '</div>';
        highlight("");
        return;
      }

      var rec = RECS[pick.amount + "+" + pick.purpose];
      if (!rec) return;

      var tags = "";
      for (var i = 0; i < rec.tags.length; i++) {
        tags += '<span class="badge badge-btc">' + esc(rec.tags[i]) + "</span>";
      }
      var lis = "";
      for (var j = 0; j < rec.bullets.length; j++) {
        lis += "<li>" + rec.bullets[j] + "</li>";
      }

      out.innerHTML =
        '<div class="wl-result-bar" aria-hidden="true"></div>' +
        "<h3>" + esc(rec.title) + "</h3>" +
        '<div class="wl-result-tags">' + tags + "</div>" +
        '<p class="wl-result-note">' + esc(rec.note) + "</p>" +
        "<ul>" + lis + "</ul>" +
        '<p class="wl-result-next">' + esc(rec.next) + "</p>" +
        '<p class="wl-result-cost">' + esc(rec.cost) + "</p>";

      highlight(rec.match);
    }

    function wire(box, attr, key) {
      box.addEventListener("click", function (e) {
        var btn = e.target.closest ? e.target.closest("button[data-" + attr + "]") : null;
        if (!btn || !box.contains(btn)) return;
        var val = btn.getAttribute("data-" + attr);
        var all = box.querySelectorAll("button[data-" + attr + "]");
        for (var i = 0; i < all.length; i++) {
          all[i].setAttribute("aria-pressed", all[i] === btn ? "true" : "false");
        }
        pick[key] = val;
        render();
      });
    }

    wire(amountBox, "amount", "amount");
    wire(purposeBox, "purpose", "purpose");
  }

  function initGuideCopy() {
    var btn = document.getElementById("wlCopyGuide");
    if (!btn) return;
    var url = btn.getAttribute("data-share-url") || "https://www.bitcyclelab.com/en/guides/bitcoin-wallet-transfer.html";
    var label = btn.textContent;
    var timer = null;

    function legacyCopy(text) {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.left = "-9999px";
      document.body.appendChild(ta);
      ta.select();
      var ok = false;
      try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
      document.body.removeChild(ta);
      return ok;
    }

    function copyText(text) {
      if (navigator.clipboard && window.isSecureContext) {
        return navigator.clipboard.writeText(text).then(function () { return true; })
          .catch(function () { return legacyCopy(text); });
      }
      return Promise.resolve(legacyCopy(text));
    }

    btn.addEventListener("click", function () {
      copyText(url).then(function (ok) {
        btn.textContent = ok ? "Link copied ✓" : "Copy failed · copy the link from the address bar";
        if (timer) clearTimeout(timer);
        timer = setTimeout(function () { btn.textContent = label; }, 2400);
      });
    });
  }

  function init() {
    initSteps();
    initFinder();
    initGuideCopy();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
