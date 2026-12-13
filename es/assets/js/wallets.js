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
        buttons[i].setAttribute("aria-label", on ? "Quitar la marca de este paso" : "Marcar este paso como hecho");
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
      title: "Empieza con una sola cartera de exchange",
      tags: ["Cartera de exchange", "Una cartera móvil es opcional"],
      note: "Si operas a menudo con menos de 750 $, aún no necesitas una cartera física. Opera en el exchange y pasa solo el importe pequeño que vayas a dejar quieto a una cartera móvil.",
      bullets: [
        "Lo que necesitas ahora: <strong>una cuenta en un exchange</strong> (coste 0 $)",
        "El dinero del día a día se queda en el exchange",
        "Solo lo que guardes más de tres meses va a una <strong>cartera móvil</strong> como BlueWallet"
      ],
      next: "Hoy: mira una vez el campo de la red en la pantalla de retirada y aprende que debe decir Bitcoin (BTC).",
      cost: "Coste estimado 0 $ · sin cartera física todavía",
      match: "exchange"
    },
    "small+hold": {
      title: "Una cartera móvil (BlueWallet) es suficiente",
      tags: ["Cartera móvil"],
      note: "Incluso a largo plazo, con menos de 750 $ una cartera móvil gratuita va primero. Aprender a gestionar llaves antes de gastar en un dispositivo es el orden correcto.",
      bullets: [
        "Una <strong>app gratuita</strong> donde practicar recibir y enviar",
        "Escribe la frase semilla en papel y repártela en dos lugares",
        "A partir de 2.300–3.800 $ toca plantearse una cartera física"
      ],
      next: "Hoy: instala la app, escribe la frase y recibe 10–20 $: unos 30 minutos.",
      cost: "Coste estimado 0 $",
      match: "mobile"
    },
    "mid+trade": {
      title: "Divídelo: exchange más cartera móvil",
      tags: ["Cartera de exchange", "Cartera móvil"],
      note: "Si operas a menudo con 750–7.500 $, deja el volumen de compraventa en el exchange y las monedas que no vayas a vender en una cartera móvil.",
      bullets: [
        "Exchange: solo <strong>lo que operarás en uno o dos meses</strong>",
        "Cartera móvil: lo que no venderás pronto",
        "A partir de 3.800 $, añade una cartera física"
      ],
      next: "Hoy: crea la cartera móvil y mueve el importe de custodia tras una prueba de 10–20 $.",
      cost: "Coste estimado 0 $ · cartera física al pasar los 3.800 $",
      match: "mobile"
    },
    "mid+hold": {
      title: "Es el momento de pasar a una cartera física",
      tags: ["Cartera física"],
      note: "Para custodia a largo plazo por debajo de 7.500 $, un dispositivo (unos 70–80 $) saca las llaves de internet. Es un 1–2 % del importe guardado.",
      bullets: [
        "<strong>Ledger Nano S Plus</strong> 69 $ o <strong>Trezor Safe 3</strong> 79 $",
        "Sin PC, un modelo Bluetooth como el Ledger Nano X es más cómodo",
        "Antes de comprar: comprueba que sea vendedor autorizado y que el precinto esté intacto"
      ],
      next: "Primer día: escribe la frase semilla en papel, reinicia el dispositivo y practica una restauración.",
      cost: "Coste estimado 70–80 $ (tienda oficial) más envío",
      match: "hw"
    },
    "large+trade": {
      title: "Exchange para operar, cartera física para el resto",
      tags: ["Cartera de exchange", "Cartera física"],
      note: "Por encima de 7.500 $, no lo dejes todo en un exchange. Deja allí solo el importe de compraventa y pasa el resto a una cartera física.",
      bullets: [
        "Exchange: solo <strong>lo que operarás en uno o dos meses</strong>",
        "Cartera física: todo lo demás",
        "Reparte la frase semilla en dos lugares, uno fuera de casa"
      ],
      next: "Hoy: decide el importe y empieza con una prueba de 10–20 $.",
      cost: "Coste estimado 70–80 $ (tienda oficial) más envío",
      match: "hw"
    },
    "large+hold": {
      title: "Una cartera física y una segunda capa de respaldo",
      tags: ["Cartera física", "Respaldo"],
      note: "Guardar más de 7.500 $ durante años exige como mínimo una cartera física y la frase semilla repartida. Un dispositivo roto debe poder recuperarse.",
      bullets: [
        "Un dispositivo más <strong>la frase semilla en dos lugares</strong>",
        "Para un fallo del dispositivo, plantea un equipo de reserva o un respaldo metálico de las mismas palabras",
        "Haz una prueba de restauración en un equipo nuevo una vez al año"
      ],
      next: "Primer día tras la compra: escribe la frase, reinicia el dispositivo y confirma que restaura.",
      cost: "Coste estimado 70–80 $ más un respaldo",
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
          '<b>Toca las dos preguntas de la izquierda</b>' +
          '<span>En cuanto elijas, aquí aparecen la cartera recomendada y el motivo.</span>' +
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
        btn.textContent = ok ? "Enlace copiado ✓" : "No se pudo copiar · copia el enlace de la barra de direcciones";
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
