/* ==========================================================================
   transfer-guide.js — 송금 상세 가이드
   · 가이드 링크 복사 / 요약+링크 복사 / OS 공유 시트
   · 서버·외부 라이브러리 없이 동작
   ========================================================================== */
(function () {
  "use strict";

  var GUIDE_URL = "https://www.bitcyclelab.com/guides/bitcoin-wallet-transfer.html";
  var TITLE = "비트코인, 내 지갑으로 옮기는 방법 4단계";
  var SUMMARY =
    "비트코인 지갑으로 옮기기 4단계\n" +
    "① 지갑에서 bc1q 주소 복사\n" +
    "② 거래소 네트워크 = Bitcoin (BTC) 확인\n" +
    "③ 1~2만 원 소액 먼저 테스트\n" +
    "④ 전액 이동 + 복구 단어 종이 보관\n" +
    "그림 가이드: " + GUIDE_URL;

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
          setOut(out, "공유 창을 열었습니다.", false);
        }).catch(function (err) {
          if (err && err.name === "AbortError") return;
          copyText(SUMMARY).then(function (ok) {
            setOut(out, ok ? "공유 창이 없어 요약 문구를 복사했습니다. 붙여넣어 보내세요." : "공유가 되지 않았습니다. 아래 링크를 직접 복사해 주세요.", !ok);
          });
        });
      } else {
        copyText(SUMMARY).then(function (ok) {
          setOut(out, ok ? "이 브라우저는 공유 창이 없어요. 요약 문구를 복사했으니 붙여넣어 보내세요." : "복사가 되지 않았습니다. 주소창의 링크를 직접 복사해 주세요.", !ok);
        });
      }
      return;
    }

    if (kind === "link") {
      copyText(GUIDE_URL).then(function (ok) {
        setOut(out, ok ? "가이드 링크를 복사했습니다. 원하는 곳에 붙여넣으세요." : "복사가 되지 않았습니다. 주소창의 링크를 직접 복사해 주세요.", !ok);
      });
      return;
    }

    copyText(SUMMARY).then(function (ok) {
      setOut(out, ok ? "요약 문구와 링크를 복사했습니다. 카톡·문자에 붙여넣으세요." : "복사가 되지 않았습니다. 주소창의 링크를 직접 복사해 주세요.", !ok);
    });
  });
})();
