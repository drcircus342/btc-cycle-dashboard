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
        buttons[i].setAttribute("aria-label", on ? "Schritt wieder als offen markieren" : "Schritt als erledigt markieren");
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
      title: "Starten Sie mit einer einzigen Börsen-Wallet",
      tags: ["Börsen-Wallet", "Eine mobile Wallet ist optional"],
      note: "Wer unter 750 $ oft handelt, braucht noch keine Hardware-Wallet. Handeln Sie auf der Börse und schieben Sie nur den kleinen Betrag, der liegen bleibt, in eine mobile Wallet.",
      bullets: [
        "Was Sie jetzt brauchen: <strong>ein Börsenkonto</strong> (0 $)",
        "Das Geld für den Alltag bleibt auf der Börse",
        "Nur was länger als drei Monate liegt, geht in eine <strong>mobile Wallet</strong> wie BlueWallet"
      ],
      next: "Heute: Sehen Sie sich einmal das Netzwerkfeld im Auszahlungsfenster an — dort muss Bitcoin (BTC) stehen.",
      cost: "Geschätzte Kosten 0 $ · noch keine Hardware-Wallet",
      match: "exchange"
    },
    "small+hold": {
      title: "Eine mobile Wallet (BlueWallet) genügt",
      tags: ["Mobile Wallet"],
      note: "Auch langfristig kommt unter 750 $ zuerst eine kostenlose mobile Wallet. Erst den Umgang mit Schlüsseln lernen, dann Geld für ein Gerät ausgeben — das ist die richtige Reihenfolge.",
      bullets: [
        "Eine <strong>kostenlose App</strong>, in der Sie Empfangen und Senden üben",
        "Die Seed-Phrase auf Papier schreiben und an zwei Orten aufteilen",
        "Ab 2.300–3.800 $ lohnt der Blick auf eine Hardware-Wallet"
      ],
      next: "Heute: App installieren, Seed-Phrase notieren, 10–20 $ empfangen — etwa 30 Minuten.",
      cost: "Geschätzte Kosten 0 $",
      match: "mobile"
    },
    "mid+trade": {
      title: "Teilen Sie auf: Börse plus mobile Wallet",
      tags: ["Börsen-Wallet", "Mobile Wallet"],
      note: "Wer 750–7.500 $ oft handelt, lässt das Handelsvolumen auf der Börse und legt die Coins, die noch nicht verkauft werden, in eine mobile Wallet.",
      bullets: [
        "Börse: nur, <strong>was Sie in den nächsten ein bis zwei Monaten handeln</strong>",
        "Mobile Wallet: was Sie nicht bald verkaufen",
        "Ab 3.800 $ eine Hardware-Wallet dazunehmen"
      ],
      next: "Heute: mobile Wallet einrichten und den Bestand nach einem Test von 10–20 $ übertragen.",
      cost: "Geschätzte Kosten 0 $ · Hardware-Wallet ab 3.800 $",
      match: "mobile"
    },
    "mid+hold": {
      title: "Jetzt ist der Zeitpunkt für eine Hardware-Wallet",
      tags: ["Hardware-Wallet"],
      note: "Für langfristiges Halten unter 7.500 $ bringt ein Gerät (etwa 70–80 $) die Schlüssel vom Netz weg. Das sind rund 1–2 % des gehaltenen Betrags.",
      bullets: [
        "<strong>Ledger Nano S Plus</strong> 69 $ oder <strong>Trezor Safe 3</strong> 79 $",
        "Ohne PC ist ein Bluetooth-Modell wie der Ledger Nano X einfacher",
        "Vor dem Kauf: autorisierter Händler und unversehrtes Siegel prüfen"
      ],
      next: "Tag eins: Seed-Phrase auf Papier schreiben, dann das Gerät zurücksetzen und die Wiederherstellung einmal üben.",
      cost: "Geschätzte Kosten 70–80 $ (offizieller Shop) plus Versand",
      match: "hw"
    },
    "large+trade": {
      title: "Börse für den Handel, Hardware-Wallet für den Rest",
      tags: ["Börsen-Wallet", "Hardware-Wallet"],
      note: "Über 7.500 $ sollten nicht alles auf einer Börse liegen. Lassen Sie dort nur das Handelsvolumen und schieben Sie den Rest auf eine Hardware-Wallet.",
      bullets: [
        "Börse: nur, <strong>was Sie in ein bis zwei Monaten handeln</strong>",
        "Hardware-Wallet: alles andere",
        "Die Seed-Phrase an zwei Orten aufteilen, einer außer Haus"
      ],
      next: "Heute: den Betrag festlegen und mit einem Test von 10–20 $ beginnen.",
      cost: "Geschätzte Kosten 70–80 $ (offizieller Shop) plus Versand",
      match: "hw"
    },
    "large+hold": {
      title: "Eine Hardware-Wallet plus eine zweite Sicherungsebene",
      tags: ["Hardware-Wallet", "Backup"],
      note: "Wer über 7.500 $ Jahre hält, braucht mindestens eine Hardware-Wallet und eine geteilte Seed-Phrase. Ein defektes Gerät muss wiederherstellbar bleiben.",
      bullets: [
        "Ein Gerät plus <strong>die Seed-Phrase an zwei Orten</strong>",
        "Für einen Gerätedefekt ein Ersatzgerät oder eine Metall-Sicherung derselben Wörter erwägen",
        "Einmal im Jahr eine Wiederherstellung auf einem neuen Gerät testen"
      ],
      next: "Tag eins nach dem Kauf: Seed-Phrase notieren, Gerät zurücksetzen und die Wiederherstellung bestätigen.",
      cost: "Geschätzte Kosten 70–80 $ plus eine Sicherung",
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
          '<b>Tippen Sie links die zwei Fragen an</b>' +
          '<span>Empfohlenes Wallet und Begründung erscheinen hier, sobald Sie wählen.</span>' +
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
        btn.textContent = ok ? "Link kopiert ✓" : "Kopieren fehlgeschlagen · Link aus der Adresszeile kopieren";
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
