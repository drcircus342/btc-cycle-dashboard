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
        buttons[i].setAttribute("aria-label", on ? "このステップの完了を取り消す" : "このステップを完了にする");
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
      title: "取引所ウォレット1つから始めましょう",
      tags: ["取引所ウォレット", "モバイルウォレットは任意"],
      note: "750ドル以下をよく売買するなら、まだハードウェアウォレットは要りません。売買は取引所で、寝かせる少額だけモバイルウォレットへ移せば十分です。",
      bullets: [
        "いま必要なのは<strong>取引所の口座</strong>（費用0ドル）",
        "日々使うお金は取引所に置いたまま",
        "3か月を超えて持つ分だけ BlueWallet などの<strong>モバイルウォレット</strong>へ"
      ],
      next: "今日やること：取引所の出金画面でネットワーク欄を一度見て、Bitcoin (BTC) でなければならないと覚えておきましょう。",
      cost: "費用の目安 0ドル · ハードウェアウォレットはまだ不要",
      match: "exchange"
    },
    "small+hold": {
      title: "モバイルウォレット（BlueWallet）で十分です",
      tags: ["モバイルウォレット"],
      note: "長期保管でも750ドル以下なら無料のモバイルウォレットが先です。機器にお金をかける前に、鍵の管理に慣れるのが正しい順番です。",
      bullets: [
        "受け取りと送金を練習できる<strong>無料アプリ</strong>",
        "フレーズを紙に書いて2か所に分ける",
        "2,300〜3,800ドルを超えたらハードウェアウォレットを検討"
      ],
      next: "今日やること：アプリを入れてフレーズを書き、10〜20ドルを受け取るまで約30分です。",
      cost: "費用の目安 0ドル",
      match: "mobile"
    },
    "mid+trade": {
      title: "取引所とモバイルウォレットの2つに分けましょう",
      tags: ["取引所ウォレット", "モバイルウォレット"],
      note: "750〜7,500ドルをよく売買するなら、売買用は取引所に、すぐ売らない分はモバイルウォレットに置くのが現実的です。",
      bullets: [
        "取引所：<strong>1〜2か月で売買する分</strong>だけ",
        "モバイルウォレット：すぐ売らない分",
        "3,800ドルを超えたらハードウェアウォレットも検討"
      ],
      next: "今日やること：モバイルウォレットを作り、保管分は10〜20ドルでテストしてから移します。",
      cost: "費用の目安 0ドル · 3,800ドルを超えたらハードウェアウォレット",
      match: "mobile"
    },
    "mid+hold": {
      title: "ハードウェアウォレットへ移る時期です",
      tags: ["ハードウェアウォレット"],
      note: "7,500ドル以下の長期保管なら、機器1台（70〜80ドル程度）で鍵をインターネットの外へ出せます。保管額の1〜2%ほどです。",
      bullets: [
        "<strong>Ledger Nano S Plus</strong> 69ドル、または <strong>Trezor Safe 3</strong> 79ドル",
        "PCがなければ Bluetooth 対応の Ledger Nano X が楽です",
        "買う前に：正規販売店か、封印シールが無事かを確認"
      ],
      next: "初日：フレーズを紙に書き、機器を初期化して復元を一度練習してください。",
      cost: "費用の目安 70〜80ドル（公式ストア）＋送料",
      match: "hw"
    },
    "large+trade": {
      title: "売買用は取引所、残りはハードウェアウォレット",
      tags: ["取引所ウォレット", "ハードウェアウォレット"],
      note: "7,500ドル以上は全部を取引所に置かないでください。売買する分だけ残し、残りはハードウェアウォレットへ移します。",
      bullets: [
        "取引所：<strong>1〜2か月で売買する分</strong>だけ",
        "ハードウェアウォレット：残りすべて",
        "フレーズは2か所に分け、1か所は家の外に"
      ],
      next: "今日やること：移す金額を決めて、10〜20ドルの少額テストから始めます。",
      cost: "費用の目安 70〜80ドル（公式ストア）＋送料",
      match: "hw"
    },
    "large+hold": {
      title: "ハードウェアウォレット＋予備のバックアップを二重に",
      tags: ["ハードウェアウォレット", "バックアップ"],
      note: "7,500ドル以上を何年も置くなら、ハードウェアウォレット1台とフレーズの分散保管が基本です。機器が壊れても復元できる必要があります。",
      bullets: [
        "機器1台＋<strong>フレーズを2か所に分散</strong>",
        "故障に備えて予備の機器か、同じ単語の金属バックアップも検討",
        "年に1回は新しい端末で復元テストを行う"
      ],
      next: "購入後の初日：フレーズを書き、機器を初期化して復元できるか必ず確認してください。",
      cost: "費用の目安 70〜80ドル＋バックアップ",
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
          '<b>左の2つの質問を押してください</b>' +
          '<span>選ぶとすぐに、おすすめのウォレットと理由がここに出ます。</span>' +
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
        btn.textContent = ok ? "リンクをコピーしました ✓" : "コピーできません · アドレスバーのリンクをコピーしてください";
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
