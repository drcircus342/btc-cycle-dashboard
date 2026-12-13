/* ==========================================================================
   transfer-guide.js — wallet transfer guide
   · copy the guide link / copy summary + link / OS share sheet
   · no server, no external library
   ========================================================================== */
(function () {
  "use strict";

  var GUIDE_URL = "https://www.bitcyclelab.com/de/guides/bitcoin-wallet-transfer.html";
  var TITLE = "Bitcoin in die eigene Wallet in 4 Schritten";
  var SUMMARY =
    "Moving bitcoin to your own wallet in 4 steps\n" +
    "① Copy the bc1q address from your wallet\n" +
    "② On the exchange keep the network on Bitcoin (BTC)\n" +
    "③ Send a $10-20 test first\n" +
    "④ Send the rest, then write the seed phrase on paper\n" +
    "Picture guide: " + GUIDE_URL;

  function legacyCopy(text) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.top = "0";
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
      return navigator.clipboard.writeText(text).then(function () {
        return true;
      }).catch(function () {
        return legacyCopy(text);
      });
    }
    return Promise.resolve(legacyCopy(text));
  }

  function setOut(el, msg, isErr) {
    if (!el) return;
    el.textContent = msg;
    el.classList.toggle("is-err", !!isErr);
  }

  document.addEventListener("click", function (e) {
    var btn = e.target.closest ? e.target.closest("[data-share]") : null;
    if (!btn) return;

    var kind = btn.getAttribute("data-share");
    var group = btn.closest("[data-share-group]");
    var out = group ? group.querySelector("[data-share-out]") : null;

    if (kind === "native") {
      if (navigator.share) {
        navigator.share({ title: TITLE, text: SUMMARY, url: GUIDE_URL }).then(function () {
          setOut(out, "Teilen-Fenster geöffnet.", false);
        }).catch(function (err) {
          if (err && err.name === "AbortError") return;
          copyText(SUMMARY).then(function (ok) {
            setOut(out, ok ? "Kein Teilen-Fenster vorhanden, die Zusammenfassung wurde kopiert. Einfügen und senden." : "Teilen fehlgeschlagen. Kopieren Sie den Link aus der Adresszeile.", !ok);
          });
        });
      } else {
        copyText(SUMMARY).then(function (ok) {
          setOut(out, ok ? "Dieser Browser hat kein Teilen-Fenster, die Zusammenfassung wurde kopiert. Einfügen und senden." : "Kopieren fehlgeschlagen. Kopieren Sie den Link aus der Adresszeile.", !ok);
        });
      }
      return;
    }

    if (kind === "link") {
      copyText(GUIDE_URL).then(function (ok) {
        setOut(out, ok ? "Link zur Anleitung kopiert. Fügen Sie ihn ein, wo Sie möchten." : "Kopieren fehlgeschlagen. Kopieren Sie den Link aus der Adresszeile.", !ok);
      });
      return;
    }

    copyText(SUMMARY).then(function (ok) {
      setOut(out, ok ? "Zusammenfassung und Link kopiert. In eine Nachricht einfügen." : "Kopieren fehlgeschlagen. Kopieren Sie den Link aus der Adresszeile.", !ok);
    });
  });
})();
