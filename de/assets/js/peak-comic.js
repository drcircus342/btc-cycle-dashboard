/* ==========================================================================
   peak-comic.js — '사이클 상승 배수로 보는 다음 고점' 만화 공유 이미지
   · HTML5 Canvas로 1080×1080(인스타·스레드)과 1200×630(페북·링크) PNG를 그린다.
   · 예측 상승 배수에 따라 4가지 장면(차분·로켓 헬멧·불꽃 로켓·우주복)과 말풍선이 바뀐다.
   · 서버로 보내는 값은 없습니다. 입력값은 이미 화면에 있는 값을 읽습니다.
   ========================================================================== */
(function () {
  "use strict";

  var host = document.getElementById("comicCanvas");
  if (!host) return;

    /* @@PCX-TX@@ */
  var TX = {
    brand: "BT Cycle",
    brandSub: "BTCYCLE",
    site: "bitcyclelab.com",
    stampTag: "ZEITKAPSEL – an mein künftiges Ich",
    stampDate: "{d} prediction",
    title: "Das nächste Hoch über Zyklus-Multiples",
    lowLabel: "Zyklustief",
    multLabel: "Multiple",
    targetLabel: "Prognostiziertes Hoch",
    nowLabel: "Preis jetzt",
    unitTimes: "x",
    caveat: "Nur zum Spaß – keine Anlageberatung, keine Garantie",
    previewHint: "Ändern Sie das Multiple, ändern sich Szene und Sprechblase mit.",
    bubble1: ["Ganz ruhig.", "Erst anschnallen.", "1.5x or less"],
    bubble2: ["Das Ziel dieses Zyklus", "ist hier!", "1.5-2.5x zone"],
    bubble3: ["Zum Mond!", "Neuland über dem Hoch", "2.5-4x zone"],
    bubble4: ["Eine Zeitkapsel", "for the pilgrimage", "above 4x"],
    tierName1: "Ruhige Zone",
    tierName2: "Hoffnungszone",
    tierName3: "Starke Zone",
    tierName4: "Mondschuss-Zone",
    sfx1: "bump",
    sfx2: "whoosh",
    sfx3: "Boom!",
    sfx4: "Weltraum!",
    captionTitle: "Das nächste Hoch über Zyklus-Multiples",
    captionBubble1: "Ganz ruhig. Erst anschnallen.",
    captionBubble2: "Das Ziel dieses Zyklus ist hier!",
    captionBubble3: "Zum Mond – Neuland über dem Hoch",
    captionBubble4: "Eine Zeitkapsel für die Pilgerreise",
    upLabel: "Potenzial",
    hashtags: "#Bitcoin #BTC #BitcoinTop #TimeCapsule #BTCYCLE",
    noteReady: "Warten Sie, bis die Zahlen geladen sind, und versuchen Sie es dann erneut.",
    noteFail: "Das Bild konnte nicht erzeugt werden. Bitte versuchen Sie es gleich noch einmal.",
    noteSquare: "1:1-Comic gespeichert (1080x1080).",
    noteWide: "Breites Comic gespeichert (1200x630).",
    noteShareOk: "Teilen-Dialog geöffnet – wählen Sie Instagram, Threads oder Facebook.",
    noteShareFallback: "Comic gespeichert und Bildtext kopiert. Fügen Sie beides in Instagram oder Threads ein.",
    noteThreads: "1:1-Comic gespeichert. Hängen Sie ihn an den gerade geöffneten Threads-Beitrag an.",
    noteThreadsBlocked: "Das neue Fenster wurde blockiert. Der Bildtext ist kopiert – fügen Sie ihn in der Threads-App ein.",
    noteFacebook: "Facebook-Teilen-Fenster geöffnet.",
    noteFbBlocked: "Das neue Fenster wurde blockiert. Der Link ist kopiert – fügen Sie ihn bei Facebook ein.",
    noteCopy: "Bildtext kopiert.",
    noteCopyFail: "Das Kopieren wurde blockiert. Markieren Sie die Zahlen auf dem Bildschirm und kopieren Sie sie von Hand."
  };
  /* @@PCX-TX-END@@ */

  var INK = "#14161c";
  var PAPER = "#FFF8EA";
  var ORANGE = "#F7931A";
  var BLUE = "#2C7BE5";
  var RED = "#E5484D";
  var SKIN = "#FFD9B3";
  var FONT = '"Pretendard","Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",system-ui,-apple-system,sans-serif';

  /* ---------------------------------------------------------------- 도우미 */
  function rr(ctx, x, y, w, h, r) {
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }
  function font(ctx, size, weight) {
    ctx.font = (weight || 800) + " " + size + "px " + FONT;
  }
  function ink(ctx, w) {
    ctx.strokeStyle = INK;
    ctx.lineWidth = w;
    ctx.lineJoin = "round";
    ctx.lineCap = "round";
  }
  function fit(ctx, text, maxW, size, weight, min) {
    var s = size;
    while (s > min) {
      font(ctx, s, weight);
      /* 헤드리스 브라우저는 한글 글리프 폭을 좁게 재는 경우가 있어 여유를 둔다. */
      if (ctx.measureText(text).width * 1.16 <= maxW) break;
      s -= 2;
    }
    font(ctx, s, weight);
    return s;
  }
  function numOf(text) {
    var m = String(text == null ? "" : text).replace(/,/g, "").match(/-?\d+(\.\d+)?/);
    return m ? parseFloat(m[0]) : null;
  }
  function usd(v) { return "$" + Math.round(v).toLocaleString("en-US"); }
  function p2(n) { return (n < 10 ? "0" : "") + n; }

  function data() {
    var lowEl = document.getElementById("multLow");
    var multEl = document.getElementById("multValue");
    var low = lowEl ? numOf(lowEl.value) : null;
    var mult = multEl ? numOf(multEl.value) : null;
    if (!isFinite(low) || !isFinite(mult) || low <= 0) return null;
    var target = low * mult;
    var targetTxt = numOf((document.getElementById("multTargetUsd") || {}).textContent);
    if (isFinite(targetTxt) && targetTxt > 0) target = targetTxt;
    var now = numOf((document.getElementById("pkPriceUsd") || {}).textContent);
    if (!isFinite(now) || now <= 0) now = null;
    var up = now ? (target / now - 1) * 100 : null;
    var today = new Date();
    return {
      low: low, mult: mult, target: target, now: now, up: up,
      date: today.getFullYear() + "." + p2(today.getMonth() + 1) + "." + p2(today.getDate()),
      short: p2(today.getMonth() + 1) + "." + p2(today.getDate()),
      tier: mult <= 1.5 ? 1 : mult <= 2.5 ? 2 : mult <= 4 ? 3 : 4
    };
  }

  /* ---------------------------------------------------------------- 만화 요소 */
  function halftone(ctx, x, y, w, h, color, step, r) {
    ctx.save();
    ctx.fillStyle = color;
    for (var yy = y; yy < y + h; yy += step) {
      for (var xx = x + ((Math.round((yy - y) / step) % 2) * step) / 2; xx < x + w; xx += step) {
        ctx.beginPath();
        ctx.arc(xx, yy, r, 0, Math.PI * 2);
        ctx.fill();
      }
    }
    ctx.restore();
  }

  function speedLines(ctx, cx, cy, r0, r1, count, color, width) {
    ctx.save();
    ctx.strokeStyle = color;
    ctx.lineWidth = width || 6;
    ctx.lineCap = "round";
    for (var i = 0; i < count; i++) {
      var a = (Math.PI * 2 * i) / count + 0.11;
      var rr0 = r0 * (1 + (i % 3) * 0.05);
      ctx.beginPath();
      ctx.moveTo(cx + Math.cos(a) * rr0, cy + Math.sin(a) * rr0);
      ctx.lineTo(cx + Math.cos(a) * r1, cy + Math.sin(a) * r1);
      ctx.stroke();
    }
    ctx.restore();
  }

  function star(ctx, cx, cy, r, points, color, rot) {
    ctx.save();
    ctx.beginPath();
    for (var i = 0; i < points * 2; i++) {
      var a = (Math.PI * i) / points + (rot || -Math.PI / 2);
      var rad = i % 2 ? r * 0.47 : r;
      ctx[i ? "lineTo" : "moveTo"](cx + Math.cos(a) * rad, cy + Math.sin(a) * rad);
    }
    ctx.closePath();
    ctx.fillStyle = color;
    ctx.fill();
    ctx.strokeStyle = INK;
    ctx.lineWidth = Math.max(5, r * 0.085);
    ctx.stroke();
    ctx.restore();
  }

  /* 만화 스티커 배지 — 톱니 테두리 원 + 안쪽 원 */
  function badge(ctx, cx, cy, r, big, small) {
    ctx.save();
    ctx.translate(cx, cy);
    ctx.rotate(-0.05);
    ctx.beginPath();
    var n = 34;
    for (var i = 0; i < n; i++) {
      var a = (Math.PI * 2 * i) / n - Math.PI / 2;
      var rad = i % 2 ? r * 0.955 : r;
      ctx[i ? "lineTo" : "moveTo"](Math.cos(a) * rad, Math.sin(a) * rad);
    }
    ctx.closePath();
    ctx.fillStyle = "#FFD25E";
    ctx.fill();
    ctx.strokeStyle = INK;
    ctx.lineWidth = Math.max(6, r * 0.075);
    ctx.lineJoin = "round";
    ctx.stroke();

    ctx.beginPath();
    ctx.arc(0, 0, r * 0.8, 0, Math.PI * 2);
    ctx.fillStyle = "#FFF8EA";
    ctx.fill();
    ctx.lineWidth = Math.max(5, r * 0.055);
    ctx.stroke();

    ctx.textAlign = "center";
    font(ctx, r * 0.42, 900);
    ctx.fillStyle = "#B4480C";
    ctx.fillText(big, 0, r * 0.04);
    font(ctx, r * 0.19, 900);
    ctx.fillStyle = "#7A5B1E";
    ctx.fillText(small, 0, r * 0.42);
    ctx.restore();
  }

  /* 캐릭터 — 발끝(feetY) 기준 */
  function guy(ctx, cx, feetY, h, o) {
    o = o || {};
    var lw = Math.max(5, h * 0.026);
    var headR = h * 0.145;
    var headCy = feetY - h + headR * 1.02;
    var bodyTop = headCy + headR * 0.96;
    var bodyBot = feetY - h * 0.30;
    var bodyW = h * 0.30;
    var skin = o.skin || SKIN;

    ink(ctx, lw);
    /* 다리 */
    ctx.fillStyle = o.pants || "#243044";
    [-1, 1].forEach(function (s) {
      ctx.beginPath();
      ctx.moveTo(cx + s * bodyW * 0.06, bodyBot - h * 0.03);
      ctx.lineTo(cx + s * bodyW * 0.20, feetY);
      ctx.lineTo(cx + s * bodyW * 0.40, feetY);
      ctx.lineTo(cx + s * bodyW * 0.40, bodyBot - h * 0.03);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();
    });

    /* 몸통 */
    ctx.fillStyle = o.suit || ORANGE;
    rr(ctx, cx - bodyW / 2, bodyTop, bodyW, bodyBot - bodyTop, h * 0.06);
    ctx.fill();
    ink(ctx, lw);
    ctx.stroke();

    /* 목 */
    ctx.fillStyle = skin;
    ctx.fillRect(cx - headR * 0.32, bodyTop - headR * 0.5, headR * 0.64, headR * 0.6);

    /* 머리 */
    ctx.beginPath();
    ctx.arc(cx, headCy, headR, 0, Math.PI * 2);
    ctx.fillStyle = skin;
    ctx.fill();
    ink(ctx, lw);
    ctx.stroke();

    if (!o.helmet) {
      ctx.beginPath();
      ctx.arc(cx, headCy, headR, Math.PI * 1.02, Math.PI * 1.98);
      ctx.lineTo(cx + headR, headCy - headR * 0.1);
      ctx.closePath();
      ctx.fillStyle = "#2A2118";
      ctx.fill();
      ctx.stroke();
    }

    /* 눈·입 */
    var eyeY = headCy + headR * 0.02;
    var eyeX = headR * 0.34;
    ctx.strokeStyle = INK;
    ctx.lineWidth = Math.max(4, lw * 0.85);
    if (o.mood === "calm") {
      [-1, 1].forEach(function (s) {
        ctx.beginPath();
        ctx.moveTo(cx + s * eyeX - headR * 0.15, eyeY);
        ctx.lineTo(cx + s * eyeX + headR * 0.15, eyeY);
        ctx.stroke();
      });
      ctx.beginPath();
      ctx.arc(cx, headCy + headR * 0.34, headR * 0.18, 0.15 * Math.PI, 0.85 * Math.PI);
      ctx.stroke();
    } else {
      [-1, 1].forEach(function (s) {
        ctx.beginPath();
        ctx.arc(cx + s * eyeX, eyeY, headR * 0.16, Math.PI * 1.1, Math.PI * 1.9);
        ctx.stroke();
      });
      ctx.beginPath();
      ctx.arc(cx, headCy + headR * 0.26, headR * 0.24, 0.1 * Math.PI, 0.9 * Math.PI);
      ctx.stroke();
    }

    function arm(sx, sy, hx, hy, handR) {
      ctx.strokeStyle = INK;
      ctx.lineWidth = lw * 1.15;
      ctx.beginPath();
      ctx.moveTo(sx, sy);
      ctx.lineTo(hx, hy);
      ctx.stroke();
      ctx.beginPath();
      ctx.fillStyle = o.suit2 ? "#E7ECF5" : skin;
      ctx.arc(hx, hy, handR || h * 0.05, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
    }

    return {
      headCy: headCy, headR: headR, bodyTop: bodyTop, bodyBot: bodyBot,
      bodyW: bodyW, arm: arm, lw: lw,
      shoulderL: [cx - bodyW * 0.48, bodyTop + h * 0.05],
      shoulderR: [cx + bodyW * 0.48, bodyTop + h * 0.05]
    };
  }

  /* 말풍선 — 오른쪽 위 칸 */
  function bubble(ctx, x, y, w, lines, size, tail) {
    var padX = size * 0.8, padY = size * 0.62;
    var longest = lines.reduce(function (a, b) { return a.length > b.length ? a : b; });
    var s = fit(ctx, longest, w - padX * 2, size, 900, size * 0.62);
    var lineH = s * 1.4;
    var h = padY * 2 + lineH * lines.length;

    ctx.save();
    var lw = Math.max(5, s * 0.11);
    var bx = tail.fromX;
    var apexX = bx + (tail.dx || -120), apexY = y + h + (tail.dy || 80);
    /* 꼬리: 밑동이 넓고 짧게 */
    ctx.beginPath();
    ctx.moveTo(bx - s * 2.0, y + h - lw * 0.6);
    ctx.lineTo(apexX, apexY);
    ctx.lineTo(bx + s * 2.0, y + h - lw * 0.6);
    ctx.closePath();
    ctx.fillStyle = "#FFFFFF";
    ctx.fill();
    ctx.strokeStyle = INK;
    ctx.lineWidth = lw;
    ctx.lineJoin = "round";
    ctx.stroke();
    /* 밑동 테두리를 덮어 말풍선과 이어 붙인다 */
    ctx.beginPath();
    ctx.moveTo(bx - s * 1.86, y + h - lw * 0.15);
    ctx.lineTo(apexX, apexY - lw * 0.2);
    ctx.lineTo(bx + s * 1.86, y + h - lw * 0.15);
    ctx.closePath();
    ctx.fillStyle = "#FFFFFF";
    ctx.fill();

    rr(ctx, x, y, w, h, s * 0.62);
    ctx.fillStyle = "#FFFFFF";
    ctx.fill();
    ctx.strokeStyle = INK;
    ctx.lineWidth = lw;
    ctx.stroke();

    ctx.fillStyle = INK;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    for (var i = 0; i < lines.length; i++) {
      font(ctx, i === 0 ? s * 1.12 : s, 900);
      ctx.fillText(lines[i], x + w / 2, y + padY + lineH * (i + 0.5));
    }
    ctx.textAlign = "left";
    ctx.textBaseline = "alphabetic";
    ctx.restore();
    return h;
  }

  /* ---------------------------------------------------------------- 장면 (왼쪽 칸) */
  function sceneCalm(ctx, b) {
    var ground = b.y + b.h * 0.9;
    var cx = b.x + b.w * 0.5;
    speedLines(ctx, cx, b.y + b.h * 0.42, b.w * 0.5, b.w * 0.95, 20, "#F7E6C8", 8);
    /* 바닥 */
    ink(ctx, 7);
    ctx.beginPath();
    ctx.moveTo(b.x + 8, ground);
    ctx.lineTo(b.x + b.w - 8, ground);
    ctx.strokeStyle = "#D9C6A6";
    ctx.stroke();

    /* 의자 */
    ctx.save();
    ink(ctx, 7);
    ctx.fillStyle = "#CBB79A";
    rr(ctx, cx - b.w * 0.24, ground - b.h * 0.46, b.w * 0.09, b.h * 0.46, 10);
    ctx.fill();
    ctx.stroke();
    rr(ctx, cx - b.w * 0.28, ground - b.h * 0.20, b.w * 0.52, b.h * 0.09, 8);
    ctx.fill();
    ctx.stroke();
    ctx.fillStyle = "#B39F80";
    [cx - b.w * 0.24, cx + b.w * 0.18].forEach(function (lx) {
      rr(ctx, lx, ground - b.h * 0.12, b.w * 0.05, b.h * 0.12, 6);
      ctx.fill();
      ctx.stroke();
    });
    ctx.restore();

    var h = b.h * 0.52;
    var feet = ground - b.h * 0.10;
    var g = guy(ctx, cx, feet, h, { mood: "calm", suit: ORANGE });
    g.arm(g.shoulderL[0], g.shoulderL[1], cx - g.bodyW * 0.95, feet - h * 0.26);
    var handX = cx + g.bodyW * 1.12, handY = feet - h * 0.30;
    g.arm(g.shoulderR[0], g.shoulderR[1], handX, handY);

    /* 안전벨트 */
    ctx.save();
    ctx.strokeStyle = RED;
    ctx.lineWidth = h * 0.045;
    ctx.lineCap = "round";
    ctx.beginPath();
    ctx.moveTo(cx - g.bodyW * 0.42, g.bodyTop + h * 0.03);
    ctx.lineTo(cx + g.bodyW * 0.40, g.bodyBot - h * 0.02);
    ctx.stroke();
    ctx.restore();

    /* 커피 */
    var cupX = handX + h * 0.02, cupY = handY - h * 0.03;
    ctx.save();
    ink(ctx, 6);
    ctx.fillStyle = "#FFFFFF";
    rr(ctx, cupX - h * 0.075, cupY - h * 0.09, h * 0.15, h * 0.16, 6);
    ctx.fill();
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(cupX + h * 0.085, cupY - h * 0.01, h * 0.04, -Math.PI / 2, Math.PI / 2);
    ctx.stroke();
    ctx.strokeStyle = "#C9B7A0";
    ctx.lineWidth = 5;
    [-0.03, 0.02].forEach(function (dx, i) {
      ctx.beginPath();
      ctx.moveTo(cupX + h * dx, cupY - h * 0.12);
      ctx.quadraticCurveTo(cupX + h * (dx + 0.04), cupY - h * 0.19, cupX + h * dx, cupY - h * 0.24);
      ctx.stroke();
    });
    ctx.restore();

  }

  function sceneHelmet(ctx, b) {
    var cx = b.x + b.w * 0.5;
    var ground = b.y + b.h * 0.92;
    speedLines(ctx, cx, b.y + b.h * 0.4, b.w * 0.45, b.w * 0.92, 24, "#E6EFFC", 8);
    /* 차트 판 */
    ctx.save();
    ink(ctx, 7);
    ctx.fillStyle = "#EAF1FF";
    rr(ctx, b.x + b.w * 0.06, b.y + b.h * 0.42, b.w * 0.88, b.h * 0.48, 16);
    ctx.fill();
    ctx.stroke();
    var baseY = b.y + b.h * 0.86;
    var cw = b.w * 0.05;
    [0.30, 0.38, 0.34, 0.46, 0.52, 0.48, 0.62, 0.70, 0.66, 0.82].forEach(function (v, i) {
      var x = b.x + b.w * 0.12 + i * cw * 1.5;
      var hh = b.h * 0.4 * v;
      ctx.fillStyle = i > 5 ? "#22A06B" : "#9DB2CC";
      ctx.fillRect(x, baseY - hh, cw, hh);
    });
    /* 상승 화살표 */
    ctx.strokeStyle = ORANGE;
    ctx.lineWidth = 9;
    ctx.beginPath();
    ctx.moveTo(b.x + b.w * 0.12, b.y + b.h * 0.64);
    ctx.lineTo(b.x + b.w * 0.86, b.y + b.h * 0.5);
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(b.x + b.w * 0.87, b.y + b.h * 0.49);
    ctx.lineTo(b.x + b.w * 0.76, b.y + b.h * 0.505);
    ctx.lineTo(b.x + b.w * 0.83, b.y + b.h * 0.585);
    ctx.closePath();
    ctx.fillStyle = ORANGE;
    ctx.fill();
    ctx.restore();

    /* 인물 + 헬멧 */
    var h = b.h * 0.42;
    var feet = b.y + b.h * 0.66;
    var g = guy(ctx, cx, feet, h, { mood: "happy", suit: BLUE, helmet: true });
    ctx.save();
    ctx.beginPath();
    ctx.arc(cx, g.headCy, g.headR * 1.36, 0, Math.PI * 2);
    ctx.fillStyle = "rgba(160,210,255,0.5)";
    ctx.fill();
    ink(ctx, 7);
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(cx - g.headR * 0.44, g.headCy - g.headR * 0.5, g.headR * 0.26, 0, Math.PI * 2);
    ctx.fillStyle = "rgba(255,255,255,0.95)";
    ctx.fill();
    ctx.restore();
    g.arm(g.shoulderL[0], g.shoulderL[1], cx - g.bodyW * 1.3, g.bodyTop - h * 0.2);
    g.arm(g.shoulderR[0], g.shoulderR[1], cx + g.bodyW * 1.3, g.bodyTop - h * 0.2);

    /* 발밑 추진 흔들림 */
    speedLines(ctx, cx, feet + h * 0.04, h * 0.12, h * 0.3, 12, "rgba(247,147,26,0.55)", 7);
  }

  function sceneBull(ctx, b) {
    var cx = b.x + b.w * 0.46;
    speedLines(ctx, cx, b.y + b.h * 0.42, b.w * 0.5, b.w * 0.95, 26, "#FFE7CF", 8);

    /* 로켓 (인물 뒤) */
    var rw = b.w * 0.085, rh = b.h * 0.19;
    var rx = b.x + b.w * 0.80, ry = b.y + b.h * 0.56;
    ctx.save();
    ctx.translate(rx, ry);
    ctx.rotate(-0.14);
    ink(ctx, 8);
    ctx.fillStyle = "#FFFFFF";
    ctx.beginPath();
    ctx.moveTo(0, -rh);
    ctx.quadraticCurveTo(rw * 1.02, -rh * 0.1, rw * 0.7, rh * 0.6);
    ctx.lineTo(-rw * 0.7, rh * 0.6);
    ctx.quadraticCurveTo(-rw * 1.02, -rh * 0.1, 0, -rh);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(0, -rh * 0.36, rw * 0.32, 0, Math.PI * 2);
    ctx.fillStyle = "#BFE0FF";
    ctx.fill();
    ctx.stroke();
    ctx.fillStyle = RED;
    [[-1, 1], [1, -1]].forEach(function (s) {
      ctx.beginPath();
      ctx.moveTo(s[0] * rw * 0.7, rh * 0.2);
      ctx.lineTo(s[0] * rw * 1.45, rh * 0.66);
      ctx.lineTo(s[0] * rw * 0.62, rh * 0.62);
      ctx.closePath();
      ctx.fill();
      ctx.strokeStyle = INK;
      ctx.stroke();
    });
    /* 불꽃 */
    var fg = ctx.createLinearGradient(0, rh * 0.55, 0, rh * 2.0);
    fg.addColorStop(0, "#FFD25E");
    fg.addColorStop(0.5, "#FF8A1F");
    fg.addColorStop(1, "rgba(255,74,32,0)");
    ctx.beginPath();
    ctx.moveTo(-rw * 0.58, rh * 0.56);
    ctx.quadraticCurveTo(-rw * 0.3, rh * 1.6, 0, rh * 2.0);
    ctx.quadraticCurveTo(rw * 0.3, rh * 1.6, rw * 0.58, rh * 0.56);
    ctx.closePath();
    ctx.fillStyle = fg;
    ctx.fill();
    ctx.restore();

    /* 인물 */
    var h = b.h * 0.44;
    var feet = b.y + b.h * 0.9;
    var gx = b.x + b.w * 0.40;
    var g = guy(ctx, gx, feet, h, { mood: "happy", suit: "#FFC24B" });
    /* 선글라스 */
    ctx.save();
    ink(ctx, 5);
    ctx.fillStyle = "#1B2330";
    rr(ctx, gx - g.headR * 0.82, g.headCy - g.headR * 0.18, g.headR * 0.68, g.headR * 0.42, 6);
    ctx.fill();
    ctx.stroke();
    rr(ctx, gx + g.headR * 0.14, g.headCy - g.headR * 0.18, g.headR * 0.68, g.headR * 0.42, 6);
    ctx.fill();
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(gx - g.headR * 0.14, g.headCy - g.headR * 0.02);
    ctx.lineTo(gx + g.headR * 0.14, g.headCy - g.headR * 0.02);
    ctx.stroke();
    ctx.restore();
    g.arm(g.shoulderL[0], g.shoulderL[1], gx - g.bodyW * 1.2, g.bodyTop - h * 0.34);
    g.arm(g.shoulderR[0], g.shoulderR[1], gx + g.bodyW * 1.2, g.bodyTop - h * 0.34);
  }

  function sceneSpace(ctx, b) {
    var cx = b.x + b.w * 0.44;
    ctx.save();
    ctx.fillStyle = "#111A2C";
    rr(ctx, b.x, b.y, b.w, b.h, 14);
    ctx.fill();
    ctx.clip();
    var i;
    for (i = 0; i < 70; i++) {
      var sx = b.x + ((i * 131.7) % b.w), sy = b.y + ((i * 83.3) % (b.h * 0.66));
      ctx.fillStyle = i % 8 === 0 ? "#FFF3C4" : "#FFFFFF";
      ctx.beginPath();
      ctx.arc(sx, sy, i % 8 === 0 ? 3.2 : 1.6, 0, Math.PI * 2);
      ctx.fill();
    }
    /* 지구 */
    ctx.beginPath();
    ctx.arc(b.x + b.w * 0.84, b.y + b.h * 0.14, b.w * 0.075, 0, Math.PI * 2);
    ctx.fillStyle = "#3D8BFD";
    ctx.fill();
    ctx.strokeStyle = "#9CC8FF";
    ctx.lineWidth = 3;
    ctx.stroke();
    ctx.beginPath();
    ctx.ellipse(b.x + b.w * 0.825, b.y + b.h * 0.12, b.w * 0.03, b.w * 0.017, 0.4, 0, Math.PI * 2);
    ctx.fillStyle = "#6FD39A";
    ctx.fill();
    ctx.restore();

    /* 달 표면 */
    var ground = b.y + b.h * 0.78;
    ctx.save();
    ctx.beginPath();
    ctx.moveTo(b.x, b.y + b.h);
    ctx.lineTo(b.x, ground);
    ctx.quadraticCurveTo(b.x + b.w * 0.35, ground - b.h * 0.06, b.x + b.w * 0.62, ground + b.h * 0.01);
    ctx.quadraticCurveTo(b.x + b.w * 0.86, ground + b.h * 0.06, b.x + b.w, ground - b.h * 0.01);
    ctx.lineTo(b.x + b.w, b.y + b.h);
    ctx.closePath();
    ctx.fillStyle = "#D8DCE6";
    ctx.fill();
    ink(ctx, 7);
    ctx.stroke();
    ctx.fillStyle = "#BFC6D6";
    [[0.14, 0.90, 0.05], [0.36, 0.86, 0.035], [0.66, 0.92, 0.055], [0.86, 0.88, 0.03]].forEach(function (c) {
      ctx.beginPath();
      ctx.ellipse(b.x + b.w * c[0], b.y + b.h * c[1], b.w * c[2], b.w * c[2] * 0.5, 0, 0, Math.PI * 2);
      ctx.fill();
    });
    ctx.restore();

    /* 깃발 */
    var px = cx + b.w * 0.26;
    var flagBase = ground + b.h * 0.02;
    ctx.save();
    ink(ctx, 8);
    ctx.beginPath();
    ctx.moveTo(px, flagBase);
    ctx.lineTo(px, flagBase - b.h * 0.42);
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(px, flagBase - b.h * 0.42);
    ctx.lineTo(px + b.w * 0.17, flagBase - b.h * 0.37);
    ctx.lineTo(px, flagBase - b.h * 0.30);
    ctx.closePath();
    ctx.fillStyle = ORANGE;
    ctx.fill();
    ctx.stroke();
    ctx.fillStyle = "#FFFFFF";
    font(ctx, b.h * 0.07, 900);
    ctx.textAlign = "center";
    ctx.fillText("₿", px + b.w * 0.065, flagBase - b.h * 0.335);
    ctx.textAlign = "left";
    ctx.restore();

    /* 우주복 인물 */
    var h = b.h * 0.5;
    var feet = flagBase - b.h * 0.02;
    var g = guy(ctx, cx, feet, h, { mood: "happy", suit: "#FFFFFF", suit2: true });
    ctx.save();
    ink(ctx, 6);
    ctx.fillStyle = "#EDF1F8";
    rr(ctx, cx - g.headR * 1.55, g.headCy - g.headR * 1.42, g.headR * 3.1, g.headR * 2.9, g.headR * 1.2);
    ctx.fill();
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(cx, g.headCy, g.headR * 0.84, 0, Math.PI * 2);
    ctx.fillStyle = "#BFE0FF";
    ctx.fill();
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(cx - g.headR * 0.3, g.headCy - g.headR * 0.34, g.headR * 0.2, 0, Math.PI * 2);
    ctx.fillStyle = "rgba(255,255,255,0.9)";
    ctx.fill();
    ctx.fillStyle = "#C9D2E0";
    rr(ctx, cx - g.bodyW * 0.92, g.bodyTop + h * 0.08, g.bodyW * 0.3, h * 0.28, 8);
    ctx.fill();
    ctx.stroke();
    ctx.restore();
    g.arm(g.shoulderR[0], g.shoulderR[1], px - 8, flagBase - b.h * 0.26);
    g.arm(g.shoulderL[0], g.shoulderL[1], cx - g.bodyW * 1.2, g.bodyTop + h * 0.28);
  }

  /* ---------------------------------------------------------------- 페이지 */
  function drawPage(ctx, D) {
    var W = 1080, H = 1080;
    ctx.fillStyle = INK;
    ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = PAPER;
    ctx.fillRect(14, 14, W - 28, H - 28);
    halftone(ctx, 742, 30, 320, 96, "rgba(247,147,26,0.14)", 17, 2.4);
    halftone(ctx, 30, 980, 250, 70, "rgba(44,123,229,0.10)", 17, 2.2);

    /* 머리글 */
    font(ctx, 38, 900);
    ctx.fillStyle = INK;
    ctx.fillText(TX.brand, 56, 88);
    var bw = ctx.measureText(TX.brand).width;
    font(ctx, 22, 800);
    ctx.fillStyle = "#9A8A6C";
    ctx.fillText(TX.brandSub, 56 + bw + 12, 86);

    ctx.save();
    ctx.textAlign = "right";
    font(ctx, 19, 800);
    ctx.fillStyle = "#B4484C";
    ctx.fillText(TX.stampTag, W - 56, 52);
    font(ctx, 28, 900);
    ctx.fillStyle = INK;
    ctx.fillText(TX.stampDate.replace("{d}", D.date), W - 56, 86);
    ctx.restore();

    font(ctx, 27, 800);
    ctx.fillStyle = "#5A4E3A";
    ctx.fillText(TX.title, 56, 134);

    /* 패널 */
    var panel = { x: 44, y: 160, w: W - 88, h: 600 };
    ctx.save();
    rr(ctx, panel.x, panel.y, panel.w, panel.h, 22);
    ctx.fillStyle = "#F3E7D3";
    ctx.fill();
    ctx.strokeStyle = INK;
    ctx.lineWidth = 12;
    ctx.stroke();
    ctx.clip();

    var scene = { x: panel.x + 18, y: panel.y + 18, w: panel.w * 0.585, h: panel.h - 36 };
    if (D.tier === 1) sceneCalm(ctx, scene);
    else if (D.tier === 2) sceneHelmet(ctx, scene);
    else if (D.tier === 3) sceneBull(ctx, scene);
    else sceneSpace(ctx, scene);
    ctx.restore();

    /* 오른쪽 칸: 말풍선 + 배수 별 */
    var rx = panel.x + panel.w * 0.615;
    var rw = panel.w - (rx - panel.x) - 26;
    var lines = [TX.bubble1, TX.bubble2, TX.bubble3, TX.bubble4][D.tier - 1];
    bubble(ctx, rx + 8, panel.y + 32, rw - 16, lines, 29, {
      fromX: rx + rw * 0.46, dx: -74, dy: 62
    });

    var badgeCx = rx + rw * 0.5, badgeCy = panel.y + panel.h * 0.76;
    badge(ctx, badgeCx, badgeCy, 104, D.mult.toFixed(1) + TX.unitTimes,
      [TX.tierName1, TX.tierName2, TX.tierName3, TX.tierName4][D.tier - 1]);

    /* 효과음 */
    ctx.save();
    var sfx = [TX.sfx1, TX.sfx2, TX.sfx3, TX.sfx4][D.tier - 1];
    ctx.translate(panel.x + panel.w * 0.24, panel.y + panel.h * 0.16);
    ctx.rotate(-0.18);
    font(ctx, 40, 900);
    ctx.fillStyle = ORANGE;
    ctx.strokeStyle = INK;
    ctx.lineWidth = 7;
    ctx.strokeText(sfx, 0, 0);
    ctx.fillText(sfx, 0, 0);
    ctx.restore();

    /* 수치 띠 */
    var sy = 786, sh = 178;
    ctx.save();
    rr(ctx, 44, sy, W - 88, sh, 18);
    ctx.fillStyle = "#FFF1D8";
    ctx.fill();
    ink(ctx, 8);
    ctx.stroke();
    var cells = [
      { k: TX.lowLabel, v: usd(D.low) },
      { k: TX.multLabel, v: D.mult.toFixed(1) + TX.unitTimes },
      { k: TX.targetLabel, v: usd(D.target), big: true },
      { k: TX.nowLabel, v: D.now ? usd(D.now) : "—" }
    ];
    var cw = (W - 88) / cells.length;
    cells.forEach(function (c, i) {
      var x = 44 + cw * i;
      if (i) {
        ctx.beginPath();
        ctx.moveTo(x, sy + 28);
        ctx.lineTo(x, sy + sh - 28);
        ctx.strokeStyle = "rgba(20,22,28,0.16)";
        ctx.lineWidth = 3;
        ctx.stroke();
      }
      ctx.textAlign = "center";
      font(ctx, 21, 800);
      ctx.fillStyle = "#8A7A5F";
      ctx.fillText(c.k, x + cw / 2, sy + 52);
      fit(ctx, c.v, cw - 26, c.big ? 50 : 40, 900, 22);
      ctx.fillStyle = c.big ? "#C2410C" : INK;
      ctx.fillText(c.v, x + cw / 2, sy + 124);
      ctx.textAlign = "left";
    });
    ctx.restore();

    /* 꼬리말 */
    font(ctx, 22, 800);
    ctx.fillStyle = "#6B5A3E";
    ctx.fillText(TX.caveat, 56, 1022);
    font(ctx, 24, 900);
    ctx.textAlign = "right";
    ctx.fillStyle = INK;
    ctx.fillText(TX.site, W - 56, 1022);
    ctx.textAlign = "left";
  }

  function canvasOf(w, h) {
    var c = document.createElement("canvas");
    c.width = w;
    c.height = h;
    return c;
  }

  function drawSquare(D) {
    var c = canvasOf(1080, 1080);
    var ctx = c.getContext("2d");
    if (!ctx) return null;
    drawPage(ctx, D);
    return c;
  }

  function drawWide(D) {
    var W = 1200, H = 630;
    var c = canvasOf(W, H);
    var ctx = c.getContext("2d");
    if (!ctx) return null;
    ctx.fillStyle = PAPER;
    ctx.fillRect(0, 0, W, H);
    halftone(ctx, 980, 20, 200, 60, "rgba(247,147,26,0.14)", 16, 2.2);
    ctx.save();
    var s = 580 / 1080;
    ctx.translate(18, 25);
    ctx.scale(s, s);
    drawPage(ctx, D);
    ctx.restore();

    var x = 626;
    ctx.strokeStyle = INK;
    ctx.lineWidth = 9;
    ctx.beginPath();
    ctx.moveTo(606, 34);
    ctx.lineTo(606, H - 34);
    ctx.stroke();

    font(ctx, 24, 900);
    ctx.fillStyle = ORANGE;
    ctx.fillText(TX.brand + "  " + TX.brandSub, x, 84);

    var words = TX.title.split(" ");
    var lineText = "", ly = 142;
    font(ctx, 40, 900);
    words.forEach(function (w) {
      var t = lineText ? lineText + " " + w : w;
      font(ctx, 40, 900);
      if (ctx.measureText(t).width * 1.1 > W - x - 40 && lineText) {
        ctx.fillStyle = INK;
        ctx.fillText(lineText, x, ly);
        ly += 48;
        lineText = w;
      } else lineText = t;
    });
    if (lineText) { ctx.fillStyle = INK; ctx.fillText(lineText, x, ly); ly += 48; }

    font(ctx, 26, 800);
    ctx.fillStyle = "#5A4E3A";
    ctx.fillText([TX.bubble1, TX.bubble2, TX.bubble3, TX.bubble4][D.tier - 1].join(" "), x, ly + 14);

    font(ctx, 82, 900);
    ctx.fillStyle = "#C2410C";
    ctx.fillText(usd(D.target), x, ly + 118);

    font(ctx, 24, 800);
    ctx.fillStyle = "#4B4234";
    ctx.fillText(TX.lowLabel + " " + usd(D.low) + "  ×  " + D.mult.toFixed(1) + TX.unitTimes, x, ly + 164);
    if (D.now) {
      ctx.fillText(TX.nowLabel + " " + usd(D.now) + "  ·  " + TX.upLabel + " " + (D.up > 0 ? "+" : "") + D.up.toFixed(1) + "%", x, ly + 200);
    }

    font(ctx, 22, 900);
    ctx.fillStyle = "#8A7A5F";
    ctx.fillText(TX.stampDate.replace("{d}", D.date) + " · " + TX.stampTag, x, H - 88);
    font(ctx, 18, 800);
    ctx.fillStyle = "#6B5A3E";
    ctx.fillText(TX.caveat, x, H - 58);
    font(ctx, 20, 900);
    ctx.fillStyle = INK;
    ctx.fillText(TX.site + "/peak", x, H - 28);
    return c;
  }

  /* ---------------------------------------------------------------- 미리보기 */
  function paint() {
    var D = data();
    if (!D) return;
    var c = drawSquare(D);
    if (!c) return;
    var ctx = host.getContext("2d");
    if (!ctx) return;
    ctx.clearRect(0, 0, 1080, 1080);
    ctx.drawImage(c, 0, 0);
    var tierEl = document.getElementById("comicTier");
    if (tierEl) {
      tierEl.textContent = [TX.tierName1, TX.tierName2, TX.tierName3, TX.tierName4][D.tier - 1] +
        " · " + D.mult.toFixed(1) + TX.unitTimes;
    }
    document.querySelectorAll("#comicTiers span").forEach(function (el) {
      el.classList.toggle("is-on", Number(el.getAttribute("data-tier")) === D.tier);
    });
  }

  var timer = null;
  function bump() {
    if (timer) clearTimeout(timer);
    timer = setTimeout(function () { timer = null; paint(); }, 40);
  }

  ["multLow", "multValue"].forEach(function (id) {
    var el = document.getElementById(id);
    if (el) el.addEventListener("input", bump);
  });
  document.querySelectorAll(".pk-preset").forEach(function (b) { b.addEventListener("click", bump); });
  ["multUseCycleLow", "multUseNow"].forEach(function (id) {
    var el = document.getElementById(id);
    if (el) el.addEventListener("click", bump);
  });
  if (window.BTCData && window.BTCData.on) window.BTCData.on(bump);

  /* ---------------------------------------------------------------- 저장 · 공유 */
  function captionOf(D) {
    return [
      "[" + TX.brand + "] " + TX.captionTitle + " — " + D.mult.toFixed(1) + TX.unitTimes,
      TX.lowLabel + " " + usd(D.low) + " × " + D.mult.toFixed(1) + TX.unitTimes + " = " + usd(D.target),
      D.now ? TX.nowLabel + " " + usd(D.now) + " → " + TX.upLabel + " " + (D.up > 0 ? "+" : "") + D.up.toFixed(1) + "%" : "",
      [TX.captionBubble1, TX.captionBubble2, TX.captionBubble3, TX.captionBubble4][D.tier - 1],
      D.date + " · " + TX.stampTag,
      "https://www.bitcyclelab.com/peak.html#multiple",
      TX.hashtags
    ].filter(Boolean).join("\n");
  }

  function fileName(D, mode) {
    return "bitcyclelab-peak-comic-" + (mode === "wide" ? "1200x630" : "1080x1080") + "-" +
      D.date.replace(/\./g, "") + ".png";
  }
  function download(canvas, name) {
    var a = document.createElement("a");
    a.href = canvas.toDataURL("image/png");
    a.download = name;
    a.rel = "noopener";
    document.body.appendChild(a);
    a.click();
    setTimeout(function () { if (a.parentNode) a.parentNode.removeChild(a); }, 1000);
  }
  function fileOf(canvas, name) {
    try {
      var b64 = canvas.toDataURL("image/png").split(",")[1];
      var bin = atob(b64);
      var u8 = new Uint8Array(bin.length);
      for (var i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);
      return new File([u8], name, { type: "image/png" });
    } catch (e) { return null; }
  }
  function copyText(text, done, fail) {
    var legacy = function () {
      try {
        var ta = document.createElement("textarea");
        ta.value = text;
        ta.setAttribute("readonly", "");
        ta.style.position = "fixed";
        ta.style.top = "-1000px";
        ta.style.opacity = "0";
        document.body.appendChild(ta);
        ta.select();
        var ok = document.execCommand("copy");
        document.body.removeChild(ta);
        ok ? (done || function () {})() : (fail || function () {})();
      } catch (e) { (fail || function () {})(); }
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      try { navigator.clipboard.writeText(text).then(done || function () {}, legacy); return; } catch (e) { /* 폴백 */ }
    }
    legacy();
  }

  var note = document.getElementById("comicNote");
  function say(msg, ok) {
    if (!note) return;
    note.textContent = msg;
    note.className = "comic-note" + (ok === true ? " is-ok" : ok === false ? " is-err" : "");
  }
  function pageUrl() { return "https://www.bitcyclelab.com/peak.html#multiple"; }

  var actions = {
    share: function (D) {
      var c = drawSquare(D);
      if (!c) { say(TX.noteFail, false); return; }
      var file = fileOf(c, fileName(D, "square"));
      var can = false;
      try { can = !!(file && navigator.share && navigator.canShare && navigator.canShare({ files: [file] })); } catch (e) { can = false; }
      if (!can) {
        download(c, fileName(D, "square"));
        copyText(captionOf(D));
        say(TX.noteShareFallback, true);
        return;
      }
      try {
        navigator.share({ files: [file], text: captionOf(D) }).then(function () {
          say(TX.noteShareOk, true);
        }).catch(function (err) {
          if (err && (err.name === "AbortError" || err.name === "NotAllowedError")) return;
          download(c, fileName(D, "square"));
          copyText(captionOf(D));
          say(TX.noteShareFallback, true);
        });
      } catch (e) {
        download(c, fileName(D, "square"));
        say(TX.noteShareFallback, true);
      }
    },
    square: function (D) {
      var c = drawSquare(D);
      if (!c) { say(TX.noteFail, false); return; }
      download(c, fileName(D, "square"));
      say(TX.noteSquare, true);
    },
    wide: function (D) {
      var c = drawWide(D);
      if (!c) { say(TX.noteFail, false); return; }
      download(c, fileName(D, "wide"));
      say(TX.noteWide, true);
    },
    threads: function (D) {
      var c = drawSquare(D);
      if (!c) { say(TX.noteFail, false); return; }
      download(c, fileName(D, "square"));
      var w = window.open("https://www.threads.net/intent/post?text=" + encodeURIComponent(captionOf(D)), "_blank");
      if (w) { try { w.opener = null; } catch (e) { /* 무시 */ } }
      if (!w) { copyText(captionOf(D)); say(TX.noteThreadsBlocked, false); return; }
      say(TX.noteThreads, true);
    },
    facebook: function (D) {
      var w = window.open("https://www.facebook.com/sharer/sharer.php?u=" + encodeURIComponent(pageUrl()), "_blank");
      if (w) { try { w.opener = null; } catch (e) { /* 무시 */ } }
      if (!w) { copyText(pageUrl()); say(TX.noteFbBlocked, false); return; }
      say(TX.noteFacebook, true);
    },
    caption: function (D) {
      copyText(captionOf(D), function () { say(TX.noteCopy, true); }, function () { say(TX.noteCopyFail, false); });
    }
  };

  var bar = document.getElementById("comicActions");
  if (bar) {
    bar.addEventListener("click", function (e) {
      var btn = e.target && e.target.closest ? e.target.closest("button[data-comic]") : null;
      if (!btn) return;
      var D = data();
      if (!D) { say(TX.noteReady, false); return; }
      var act = btn.getAttribute("data-comic");
      if (actions[act]) actions[act](D);
    });
  }

  var hint = document.getElementById("comicHint");
  if (hint) hint.textContent = TX.previewHint;

  paint();
  setTimeout(paint, 900);

  /* QA·디버깅용 */
  window.BTCComic = {
    data: data,
    png: function (mode) {
      var D = data();
      if (!D) return null;
      var c = mode === "wide" ? drawWide(D) : drawSquare(D);
      return c ? c.toDataURL("image/png") : null;
    },
    tier: function () { var D = data(); return D ? D.tier : null; }
  };
})();
