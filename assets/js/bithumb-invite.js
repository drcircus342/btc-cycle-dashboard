/* 빗썸(Bithumb) 친구초대 코드 원클릭 복사 — 한국어 지갑·송금 가이드 전용 */
(function () {
  "use strict";
  var buttons = document.querySelectorAll("[data-copy-code]");
  if (!buttons.length) return;

  function legacyCopy(text) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.top = "0";
    ta.style.left = "-9999px";
    document.body.appendChild(ta);
    ta.select();
    ta.setSelectionRange(0, ta.value.length);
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

  Array.prototype.forEach.call(buttons, function (btn) {
    var label = btn.textContent;
    var timer = null;
    var status = btn.parentNode ? btn.parentNode.querySelector("[data-copy-status]") : null;
    btn.addEventListener("click", function () {
      var code = btn.getAttribute("data-copy-code") || "";
      copyText(code).then(function (ok) {
        if (ok) {
          btn.textContent = "복사됨!";
          btn.classList.add("is-copied");
          if (status) status.textContent = "초대코드 " + code + " 가 복사되었습니다.";
        } else {
          btn.textContent = "코드를 길게 눌러 복사";
          if (status) status.textContent = "복사에 실패했습니다. 코드를 길게 눌러 직접 복사하세요.";
        }
        if (timer) clearTimeout(timer);
        timer = setTimeout(function () {
          btn.textContent = label;
          btn.classList.remove("is-copied");
          if (status) status.textContent = "";
        }, 2000);
      });
    });
  });
})();
