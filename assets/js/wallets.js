/* ==========================================================================
   wallets.js — 지갑 비교 페이지
   ① 4단계 체크리스트 (진행률 + 이 브라우저 저장)
   ② 두 질문으로 지갑 추천 (금액대 × 보관 목적)
   ③ 추천에 맞는 비교 카드 강조
   ========================================================================== */
(function () {
  "use strict";

  var STORE_KEY = "bc-wallets-steps-v1";

  /* ------------------------------------------------------------------ */
  /* ① 4단계 체크리스트                                                  */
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
      try { window.localStorage.setItem(STORE_KEY, JSON.stringify(state)); } catch (e) { /* 저장 불가 */ }
    }

    function paint() {
      var done = 0;
      for (var i = 0; i < buttons.length; i++) {
        var key = buttons[i].getAttribute("data-check");
        var on = !!state[key];
        buttons[i].setAttribute("aria-pressed", on ? "true" : "false");
        buttons[i].setAttribute("aria-label", on ? "이 단계 완료 표시 해제" : "이 단계 완료 표시");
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
  /* ② 10초 지갑 추천                                                    */
  /* ------------------------------------------------------------------ */
  var RECS = {
    "small+trade": {
      title: "거래소 지갑 하나로 시작하세요",
      tags: ["거래소 지갑", "모바일 지갑은 선택"],
      note: "100만 원 이하를 자주 사고판다면 하드웨어 지갑까지 살 필요는 없습니다. 매매는 거래소에서, 오래 묵힐 소액만 모바일 지갑으로 옮기면 됩니다.",
      bullets: [
        "지금 필요한 것: <strong>업비트·빗썸 계정</strong> (비용 0원)",
        "매일 쓰는 돈은 그대로 거래소에 두기",
        "3개월 넘게 묵힐 금액만 블루월렛 같은 <strong>모바일 지갑</strong>으로"
      ],
      next: "오늘 할 일: 거래소 출금 화면에서 '네트워크 = Bitcoin (BTC)'만 눈으로 익혀 두세요.",
      cost: "예상 비용 0원 · 하드웨어 지갑은 아직 필요 없음",
      match: "exchange"
    },
    "small+hold": {
      title: "모바일 지갑(블루월렛)로 충분합니다",
      tags: ["모바일 지갑"],
      note: "장기 보관이라도 100만 원 이하라면 무료 모바일 지갑이 먼저입니다. 기기값을 쓰기 전에 열쇠 관리에 익숙해지는 편이 순서입니다.",
      bullets: [
        "받기·보내기를 직접 연습할 수 있는 <strong>무료 앱</strong>",
        "복구 단어를 종이에 적어 두 곳에 나눠 보관",
        "300만~500만 원을 넘으면 하드웨어 지갑으로 옮길 시점"
      ],
      next: "오늘 할 일: 앱 설치 → 복구 단어 적기 → 1~2만 원 받아 보기까지 30분이면 됩니다.",
      cost: "예상 비용 0원",
      match: "mobile"
    },
    "mid+trade": {
      title: "거래소 + 모바일 지갑, 두 개로 나누세요",
      tags: ["거래소 지갑", "모바일 지갑"],
      note: "100만~1,000만 원을 자주 매매한다면 매매용은 거래소에, 당장 팔지 않을 물량은 모바일 지갑에 두는 방식이 현실적입니다.",
      bullets: [
        "거래소: <strong>한두 달 안에 매매할 금액</strong>만",
        "모바일 지갑: 당장 팔지 않을 물량",
        "500만 원을 넘어가면 하드웨어 지갑을 추가로 검토"
      ],
      next: "오늘 할 일: 모바일 지갑을 만들고, 보관용 물량만 1~2만 원 테스트 후 옮기세요.",
      cost: "예상 비용 0원 · 하드웨어 지갑은 500만 원 넘을 때",
      match: "mobile"
    },
    "mid+hold": {
      title: "하드웨어 지갑으로 넘어갈 시점입니다",
      tags: ["하드웨어 지갑"],
      note: "장기 보관에 1,000만 원 이하라면 기기 한 대 값(10만 원 안팎)으로 열쇠를 인터넷 밖으로 옮길 수 있습니다. 보관 금액의 1~2% 수준입니다.",
      bullets: [
        "<strong>렛저 나노 S 플러스</strong> $69 또는 <strong>트레저 세이프 3</strong> $79",
        "PC가 없다면 블루투스를 지원하는 렛저 나노 X 쪽이 편함",
        "구매 전: 정품 판매처인지, 밀봉 씰이 있는지 확인"
      ],
      next: "첫날 할 일: 복구 단어를 종이에 적고, 기기를 초기화해 복구가 되는지 한 번 연습하세요.",
      cost: "예상 비용 약 9만~10만 원(공식몰) + 배송비",
      match: "hw"
    },
    "large+trade": {
      title: "매매용은 거래소, 나머지는 하드웨어 지갑",
      tags: ["거래소 지갑", "하드웨어 지갑"],
      note: "1,000만 원 이상이면 거래소에 전부 두지 마세요. 매매할 금액만 거래소에 남기고 나머지는 하드웨어 지갑으로 옮기는 것이 일반적입니다.",
      bullets: [
        "거래소: <strong>한두 달 매매할 금액</strong>만",
        "하드웨어 지갑: 나머지 전부",
        "복구 단어는 두 곳에 나누고, 한 곳은 집 밖"
      ],
      next: "오늘 할 일: 옮길 금액을 정하고, 1~2만 원 소액 테스트부터 시작하세요.",
      cost: "예상 비용 약 9만~10만 원(공식몰) + 배송비",
      match: "hw"
    },
    "large+hold": {
      title: "하드웨어 지갑 + 예비 백업, 두 겹으로",
      tags: ["하드웨어 지갑", "백업"],
      note: "1,000만 원 이상을 몇 년 묻어 둔다면 하드웨어 지갑 한 대와 복구 단어 분산 보관이 기본입니다. 기기 한 대가 고장 나도 복구할 수 있어야 합니다.",
      bullets: [
        "기기 1대 + <strong>복구 단어 두 곳 분산</strong>",
        "기기 고장에 대비해 같은 복구 단어로 되살릴 수 있는 예비 기기나 금속 백업도 고려",
        "1년에 한 번은 새 기기에서 복구 테스트"
      ],
      next: "구매 후 첫날: 복구 단어를 적고, 기기를 초기화해 복구되는지 반드시 확인하세요.",
      cost: "예상 비용 약 9만~10만 원 + 예비 백업 비용",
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
          '<b>왼쪽 두 질문을 눌러 주세요</b>' +
          '<span>고르는 즉시 추천 지갑과 이유가 여기에 나옵니다.</span>' +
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
    var url = btn.getAttribute("data-share-url") || "https://www.bitcyclelab.com/guides/bitcoin-wallet-transfer.html";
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
        btn.textContent = ok ? "링크 복사됨 ✓" : "복사 실패 · 주소창 링크를 복사하세요";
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
