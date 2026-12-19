/* ==========================================================================
   transfer-guide.js — wallet transfer guide
   · copy the guide link / copy summary + link / OS share sheet
   · no server, no external library
   ========================================================================== */
(function () {
  "use strict";

  var GUIDE_URL = "https://www.bitcyclelab.com/en/guides/bitcoin-wallet-transfer.html";
  var TITLE = "比特币：只需 4 步即可将其转移到您自己的钱包";
  var SUMMARY =
    "四步将比特币转入自己的钱包\n" +
    "① 从钱包复制 bc1q 地址\n" +
    "② 在交易所将网络保持为比特币 (BTC)\n" +
    "③ 先发送 10–20 美元做测试\n" +
    "④ 发送剩余部分，然后把助记词写在纸上\n" +
    "图文指南：" + GUIDE_URL;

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
          setOut(out, "共享表已打开。", false);
        }).catch(function (err) {
          if (err && err.name === "AbortError") return;
          copyText(SUMMARY).then(function (ok) {
            setOut(out, ok ? "这里没有共享表，因此复制了摘要。粘贴即可发送。" : "分享失败。请复制地址栏中的链接。", !ok);
          });
        });
      } else {
        copyText(SUMMARY).then(function (ok) {
          setOut(out, ok ? "该浏览器没有共享表，因此复制了摘要。粘贴即可发送。" : "复制失败。请复制地址栏中的链接。", !ok);
        });
      }
      return;
    }

    if (kind === "link") {
      copyText(GUIDE_URL).then(function (ok) {
        setOut(out, ok ? "已复制指南链接。将其粘贴到您喜欢的任何地方。" : "复制失败。请复制地址栏中的链接。", !ok);
      });
      return;
    }

    copyText(SUMMARY).then(function (ok) {
      setOut(out, ok ? "摘要和链接已复制。将它们粘贴到消息中。" : "复制失败。请复制地址栏中的链接。", !ok);
    });
  });
})();
