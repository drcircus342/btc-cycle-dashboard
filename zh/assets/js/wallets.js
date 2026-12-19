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
        buttons[i].setAttribute("aria-label", on ? "取消此步的完成标记" : "将此步骤标记为已完成");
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
      title: "从单一交易所钱包开始",
      tags: ["交易所钱包", "手机钱包是可选的"],
      note: "如果您经常进行 750 美元以下的交易，则还不需要硬件钱包。在交易所进行交易，只将您持有的少量资金转移到手机钱包中。",
      bullets: [
        "您现在需要：<strong>一个兑换账户</strong>（费用 0 美元）",
        "每天的钱都留在交易所",
        "只有您过去三个月持有的资金才会进入 BlueWallet 等<strong>移动钱包</strong>"
      ],
      next: "今天：看一下交易所提现屏幕上的网络字段，就会发现它必须读取比特币（BTC）。",
      cost: "预计成本 0 美元 · 还没有硬件钱包",
      match: "exchange"
    },
    "small+hold": {
      title: "手机钱包（BlueWallet）就足够了",
      tags: ["手机钱包"],
      note: "即使从长远来看，750 美元以下的免费手机钱包也是第一位的。在购买设备之前学习密钥管理是正确的顺序。",
      bullets: [
        "一个<strong>免费的应用程序，</strong>您可以在其中练习接收和发送",
        "将助记词写在纸上并将其分成两处",
        "超过 2,300-3,800 美元是考虑硬件钱包的点"
      ],
      next: "今天：安装应用程序，编写助记词，获得 10-20 美元——大约 30 分钟。",
      cost: "预计费用 0 美元",
      match: "mobile"
    },
    "mid+trade": {
      title: "划分：交易所+手机钱包",
      tags: ["交易所钱包", "手机钱包"],
      note: "经常交易 750-7,500 美元，将交易流通量保留在交易所，并将尚未出售的代币存放在移动钱包中。",
      bullets: [
        "交易所：仅<strong>您将在未来一两个月内交易的内容</strong>",
        "手机钱包：你不会很快卖掉的东西",
        "超过 3,800 美元，考虑添加硬件钱包"
      ],
      next: "今天：设置手机钱包并在 10-20 美元测试后移动持有金额。",
      cost: "预计花费 0 美元·超过 3,800 美元即可获得硬件钱包",
      match: "mobile"
    },
    "mid+hold": {
      title: "是时候转向硬件钱包了",
      tags: ["硬件钱包"],
      note: "对于长期持有 7,500 美元以下的资产，一台设备（约 70-80 美元）可以将密钥从互联网上移走。这大约是所持金额的 1-2%。",
      bullets: [
        "<strong>Ledger Nano S Plus</strong> 69 美元或<strong>Trezor Safe 3</strong> 79 美元",
        "无需 PC，Ledger Nano X 等蓝牙型号更容易",
        "购买前：检查是否为授权卖家且封条是否完好"
      ],
      next: "第一天：将助记词写在纸上，然后擦拭设备并练习恢复一次。",
      cost: "预计费用 70–80 美元（官方商店）加运费",
      match: "hw"
    },
    "large+trade": {
      title: "交易所用于交易，硬件钱包用于其余",
      tags: ["交易所钱包", "硬件钱包"],
      note: "超过 7,500 美元，请勿将其全部存放在交易所。只留下交易金额，其余的转移到硬件钱包。",
      bullets: [
        "交易所：仅限<strong>您在一两个月内交易的内容</strong>",
        "硬件钱包：其他一切",
        "将助记词分成两个地方，一个在家里外面"
      ],
      next: "今天：决定转移金额并从 10-20 美元的测试转移开始。",
      cost: "预计费用 70–80 美元（官方商店）加运费",
      match: "hw"
    },
    "large+hold": {
      title: "硬件钱包加上第二个备份层",
      tags: ["硬件钱包", "备份"],
      note: "多年来持有超过 7,500 美元，一个硬件钱包和一个分割助记词是基线。损坏的设备必须仍然可以恢复。",
      bullets: [
        "一台设备加上<strong>两处助记词</strong>",
        "对于设备故障，考虑备用设备或同字的金属备份",
        "每年在新设备上运行一次恢复测试"
      ],
      next: "购买后第一天：写入助记词，擦除设备并确认其恢复。",
      cost: "预计费用为 70–80 美元，外加备份",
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
          '<b>点击左侧的两个问题</b>' +
          '<span>一旦您选择，您推荐的钱包和原因就会出现在这里。</span>' +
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
        btn.textContent = ok ? "链接已复制 ✓" : "复制失败 · 从地址栏复制链接";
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
