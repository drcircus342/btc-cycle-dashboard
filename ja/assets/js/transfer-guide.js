/* ==========================================================================
   transfer-guide.js — wallet transfer guide
   · copy the guide link / copy summary + link / OS share sheet
   · no server, no external library
   ========================================================================== */
(function () {
  "use strict";

  var GUIDE_URL = "https://www.bitcyclelab.com/ja/guides/bitcoin-wallet-transfer.html";
  var TITLE = "ビットコインを自分のウォレットへ移す4ステップ";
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
          setOut(out, "共有画面を開きました。", false);
        }).catch(function (err) {
          if (err && err.name === "AbortError") return;
          copyText(SUMMARY).then(function (ok) {
            setOut(out, ok ? "共有画面がないため、要約をコピーしました。貼り付けて送ってください。" : "共有できませんでした。アドレスバーのリンクをコピーしてください。", !ok);
          });
        });
      } else {
        copyText(SUMMARY).then(function (ok) {
          setOut(out, ok ? "このブラウザには共有画面がないため、要約をコピーしました。貼り付けて送ってください。" : "コピーできませんでした。アドレスバーのリンクをコピーしてください。", !ok);
        });
      }
      return;
    }

    if (kind === "link") {
      copyText(GUIDE_URL).then(function (ok) {
        setOut(out, ok ? "ガイドのリンクをコピーしました。好きな場所に貼り付けてください。" : "コピーできませんでした。アドレスバーのリンクをコピーしてください。", !ok);
      });
      return;
    }

    copyText(SUMMARY).then(function (ok) {
      setOut(out, ok ? "要約とリンクをコピーしました。メッセージに貼り付けてください。" : "コピーできませんでした。アドレスバーのリンクをコピーしてください。", !ok);
    });
  });
})();
