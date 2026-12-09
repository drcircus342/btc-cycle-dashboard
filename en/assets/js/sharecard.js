/* ==========================================================================
   sharecard.js — bottom similarity summary card (index.html · en/index.html)
   1) 'Save score card' — draws the score, BTC price, drawdown from the all-time high, the
      timestamp and the source into a 1200×630 dark PNG in the browser (HTML5 Canvas).
   2) 'Copy summary' — copies the key figures and the address to the clipboard.
   Depends on window.BTCBottom from bottom-score.js; without it the buttons do nothing.
   Nothing is sent to a server.
   ========================================================================== */
(function () {
  "use strict";

    /* @@SHARECARD-TX@@ */
  var TX = {
    title: "Bitcoin Bottom Similarity Score",
    brand: "BT Cycle",
    brandSub: "BTCYCLE",
    site: "bitcyclelab.com",
    outOf: "/ 100",
    caveat: "Not a statistical probability or buy signal",
    priceLabel: "BTC price",
    mddLabel: "From ATH (MDD)",
    athLabel: "All-time high",
    footBasis: "As of",
    footCta: "bitcyclelab.com — live",
    saveOk: "Score card saved.",
    saveFail: "Could not build the image. Please try again in a moment.",
    copyOk: "Key figures and the link were copied.",
    copyFail: "Copy was blocked. Select the score on screen and copy it manually.",
    notReady: "Wait for the indicators to load, then try again.",
    koTime: "local time",
    summaryHead: "[BT Cycle] Bitcoin bottom similarity score",
    summaryScore: "{s}/100 ({band})",
    summaryPrice: "BTC {p} · {mdd} from ATH · ATH {ath} ({date})",
    summaryFoot: "As of {t} · not a statistical probability or buy signal",
    summaryUrl: "https://bitcyclelab.com/en/"
  };
  /* @@SHARECARD-TX-END@@ */

  var $ = function (id) { return document.getElementById(id); };
  var B = window.BTCBottom;
  var btnImg = $("bsShareImg");
  var btnCopy = $("bsShareCopy");
  var note = $("bsShareNote");
  if (!btnImg && !btnCopy) return;

  function clamp(n, a, b) { return n < a ? a : n > b ? b : n; }
  function isNum(v) { return typeof v === "number" && isFinite(v); }
  function pad2(n) { return String(n).padStart(2, "0"); }

  function usd(v) {
    if (!isNum(v)) return "—";
    return "$" + Math.round(v).toLocaleString("en-US");
  }

  function stamp(d) {
    return d.getFullYear() + "." + pad2(d.getMonth() + 1) + "." + pad2(d.getDate()) +
      " " + pad2(d.getHours()) + ":" + pad2(d.getMinutes());
  }

  function scoreColor(s) {
    var stops = [[0, [34, 197, 94]], [25, [132, 204, 22]], [50, [250, 204, 21]], [75, [249, 115, 22]], [100, [239, 68, 68]]];
    s = clamp(isNum(s) ? s : 0, 0, 100);
    for (var i = 1; i < stops.length; i++) {
      if (s <= stops[i][0]) {
        var a = stops[i - 1], b = stops[i];
        var t = (s - a[0]) / (b[0] - a[0] || 1);
        return "rgb(" + Math.round(a[1][0] + (b[1][0] - a[1][0]) * t) + "," +
          Math.round(a[1][1] + (b[1][1] - a[1][1]) * t) + "," +
          Math.round(a[1][2] + (b[1][2] - a[1][2]) * t) + ")";
      }
    }
    return "rgb(239,68,68)";
  }

  /* current values shown on the page */
  function snapshot() {
    if (!B || !B.state || !B.state.v) return null;
    var v = B.state.v;
    var score = typeof B.total === "function" ? B.total() : null;
    if (!isNum(score)) return null;
    var at = B.state.updatedAt || new Date();
    return {
      score: score,
      band: B.state.bandName || "",
      price: v.price,
      mdd: v.mdd,
      ath: v.ath,
      at: at
    };
  }

  function roundRect(ctx, x, y, w, h, r) {
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }

  function font(weight, size) {
    return weight + " " + size + 'px "Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic","Noto Sans CJK KR",system-ui,-apple-system,sans-serif';
  }

  function draw(data) {
    var W = 1200, H = 630;
    var c = document.createElement("canvas");
    c.width = W;
    c.height = H;
    var ctx = c.getContext("2d");
    if (!ctx) return null;

    /* background */
    var bg = ctx.createLinearGradient(0, 0, W, H);
    bg.addColorStop(0, "#080b12");
    bg.addColorStop(1, "#0f1726");
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, W, H);

    var glow = ctx.createRadialGradient(140, 80, 10, 140, 80, 520);
    glow.addColorStop(0, "rgba(247,147,26,0.16)");
    glow.addColorStop(1, "rgba(247,147,26,0)");
    ctx.fillStyle = glow;
    ctx.fillRect(0, 0, W, H);

    var color = scoreColor(data.score);

    /* header */
    ctx.fillStyle = "#f7931a";
    ctx.font = font(800, 34);
    ctx.textBaseline = "alphabetic";
    ctx.fillText(TX.brand, 64, 82);
    var bw = ctx.measureText(TX.brand).width;
    ctx.fillStyle = "#5f7288";
    ctx.font = font(700, 20);
    ctx.fillText(TX.brandSub, 64 + bw + 14, 80);

    ctx.fillStyle = "#8fa3bb";
    ctx.font = font(600, 24);
    ctx.textAlign = "right";
    ctx.fillText(TX.site, W - 64, 80);
    ctx.textAlign = "left";

    /* title */
    ctx.fillStyle = "#e8eef7";
    ctx.font = font(700, 42);
    ctx.fillText(TX.title, 64, 168);
    ctx.fillStyle = "#8fa3bb";
    ctx.fillRect(64, 190, 96, 4);

    /* score */
    ctx.fillStyle = color;
    ctx.font = font(800, 190);
    ctx.fillText(String(Math.round(data.score)), 58, 400);
    var nw = ctx.measureText(String(Math.round(data.score))).width;
    ctx.fillStyle = "#7f93aa";
    ctx.font = font(700, 40);
    ctx.fillText(TX.outOf, 58 + nw + 18, 398);

    /* zone name and caveat */
    if (data.band) {
      ctx.fillStyle = color;
      ctx.font = font(700, 34);
      ctx.fillText(data.band, 64, 462);
    }
    ctx.fillStyle = "#8fa3bb";
    ctx.font = font(600, 22);
    ctx.fillText(TX.caveat, 64, 502);

    /* figures panel */
    var bx = 690, by = 210, bw2 = 446, bh = 268;
    ctx.fillStyle = "rgba(255,255,255,0.035)";
    roundRect(ctx, bx, by, bw2, bh, 22);
    ctx.fill();
    ctx.strokeStyle = "rgba(255,255,255,0.09)";
    ctx.lineWidth = 2;
    ctx.stroke();

    var rows = [
      [TX.priceLabel, usd(data.price), "#e8eef7"],
      [TX.mddLabel, isNum(data.mdd) ? data.mdd.toFixed(1) + "%" : "—", "#fca5a5"],
      [TX.athLabel, usd(data.ath), "#cfdcec"]
    ];
    rows.forEach(function (r, i) {
      var y = by + 46 + i * 82;
      ctx.fillStyle = "#8fa3bb";
      ctx.font = font(600, 22);
      ctx.fillText(r[0], bx + 34, y);
      ctx.fillStyle = r[2];
      ctx.font = font(800, 38);
      ctx.fillText(r[1], bx + 34, y + 42);
      if (i < rows.length - 1) {
        ctx.fillStyle = "rgba(255,255,255,0.07)";
        ctx.fillRect(bx + 34, y + 58, bw2 - 68, 2);
      }
    });

    /* score gauge */
    var gy = 540, gw = W - 128;
    var grad = ctx.createLinearGradient(64, 0, 64 + gw, 0);
    grad.addColorStop(0, "#22c55e");
    grad.addColorStop(0.25, "#84cc16");
    grad.addColorStop(0.5, "#facc15");
    grad.addColorStop(0.75, "#f97316");
    grad.addColorStop(1, "#ef4444");
    ctx.fillStyle = grad;
    roundRect(ctx, 64, gy, gw, 12, 6);
    ctx.fill();

    var px = 64 + gw * clamp(data.score, 0, 100) / 100;
    ctx.fillStyle = "#ffffff";
    roundRect(ctx, px - 3, gy - 9, 6, 30, 3);
    ctx.fill();

    /* footer */
    ctx.fillStyle = "#8fa3bb";
    ctx.font = font(600, 22);
    ctx.fillText(TX.footBasis + " " + stamp(data.at) + " " + TX.koTime, 64, 596);
    ctx.textAlign = "right";
    ctx.fillStyle = "#f7931a";
    ctx.font = font(700, 22);
    ctx.fillText(TX.footCta, W - 64, 596);
    ctx.textAlign = "left";

    return c;
  }

  function fileName(d) {
    return "bitcyclelab-bottom-score-" + d.getFullYear() + pad2(d.getMonth() + 1) + pad2(d.getDate()) +
      "-" + pad2(d.getHours()) + pad2(d.getMinutes()) + ".png";
  }

  function say(msg, ok) {
    if (!note) return;
    note.textContent = msg;
    note.className = "bs-share-note" + (ok ? " is-ok" : " is-err");
  }

  function download() {
    var data = snapshot();
    if (!data) { say(TX.notReady, false); return false; }
    var canvas = draw(data);
    if (!canvas) { say(TX.saveFail, false); return false; }
    var name = fileName(data.at);
    var go = function (url) {
      var a = document.createElement("a");
      a.href = url;
      a.download = name;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      say(TX.saveOk, true);
    };
    if (canvas.toBlob) {
      canvas.toBlob(function (blob) {
        if (!blob) { say(TX.saveFail, false); return; }
        var url = URL.createObjectURL(blob);
        go(url);
        setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
      }, "image/png");
    } else {
      go(canvas.toDataURL("image/png"));
    }
    return true;
  }

  function summaryText() {
    var d = snapshot();
    if (!d) return "";
    return TX.summaryHead + " " + TX.summaryScore.replace("{s}", Math.round(d.score)).replace("{band}", d.band) + "\n" +
      TX.summaryPrice
        .replace("{p}", usd(d.price))
        .replace("{mdd}", isNum(d.mdd) ? d.mdd.toFixed(1) + "%" : "—")
        .replace("{ath}", usd(d.ath))
        .replace("{date}", d.at ? stamp(d.at) : "—") + "\n" +
      TX.summaryFoot.replace("{t}", d.at ? stamp(d.at) + " " + TX.koTime : "—") + "\n" +
      TX.summaryUrl;
  }

  function copy() {
    var text = summaryText();
    if (!text) { say(TX.notReady, false); return false; }
    var done = function () { say(TX.copyOk, true); };
    var fail = function () { say(TX.copyFail, false); };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done).catch(function () { legacyCopy(text) ? done() : fail(); });
    } else {
      legacyCopy(text) ? done() : fail();
    }
    return true;
  }

  function legacyCopy(text) {
    try {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      var ok = document.execCommand("copy");
      document.body.removeChild(ta);
      return ok;
    } catch (e) { return false; }
  }

  if (btnImg) btnImg.addEventListener("click", download);
  if (btnCopy) btnCopy.addEventListener("click", copy);

  /* for QA and debugging */
  window.BTCShare = { draw: draw, download: download, copy: copy, summary: summaryText, snapshot: snapshot };
})();
