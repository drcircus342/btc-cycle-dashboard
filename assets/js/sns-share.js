/* ==========================================================================
   sns-share.js — 결과값을 인스타그램 · 스레드 · 페이스북 이미지로 공유
   1) HTML5 Canvas로 규격별 PNG를 그립니다.
      · 1080×1080 정사각형 — 인스타그램 피드 · 스레드용(큰 글씨)
      · 1200×630 가로형 — 페이스북 링크 · 일반 공유용
      · FIRE 계산기 전용: 1080×1920 9:16 스토리·릴스 카드(인스타 공유) + 1080×1350 4:5 피드 카드
   2) '이미지 공유' — Web Share API가 파일 공유를 지원하면(iPhone·Android 등) OS 공유 시트를
      열어 인스타·스레드·페북 앱으로 바로 보내고, 지원하지 않는 PC 브라우저에서는
      1:1 PNG 저장 + 캡션 복사로 대체한 뒤 안내 문구를 띄웁니다.
   3) '스레드 올리기'는 1:1 PNG를 저장한 뒤 threads.net 글쓰기 창을 열고,
      '페이스북 공유'는 sharer.php, '캡션 복사'는 클립보드에 넣습니다.
   페이지별 수치는 각 도구가 이미 화면에 그린 값에서 읽으며, 서버로 보내는 데이터는 없습니다.
   ========================================================================== */
(function () {
  "use strict";

  /* @@SNS-TX@@ */
  var TX = {
    brand: "비트사이클",
    brandSub: "BTCYCLE",
    site: "bitcyclelab.com",
    barTitle: "이 결과, 이미지로 공유하기",
    barHint: "인스타 · 스레드 · 페이스북에 바로 올려보세요",
    sizeBadge: "1080×1080 · 1200×630",
    sizeBadgeCard: "9:16 · 4:5 · 1200×630",
    actShare: "이미지 공유",
    actSquare: "인스타용 1:1 저장",
    actCard: "4:5 카드 저장",
    actStory: "9:16 스토리 저장",
    actInstagram: "인스타 공유",
    actWide: "가로형 저장",
    actThreads: "스레드 올리기",
    actFacebook: "페이스북 공유",
    actCaption: "캡션 복사",
    noteReady: "결과값을 불러온 뒤 다시 눌러 주세요.",
    noteFail: "이미지를 만들지 못했습니다. 잠시 뒤 다시 시도해 주세요.",
    noteShareOk: "공유 시트를 열었습니다. 인스타·스레드·페북 앱을 골라 올려보세요.",
    noteShareFallback: "이미지를 저장하고 공유 문구를 복사했어요. 인스타·스레드에 붙여넣어 올려보세요!",
    noteSquare: "1:1(1080×1080) 이미지를 저장했습니다.",
    noteCard: "4:5(1080×1350) 공유 카드를 저장했습니다.",
    noteStory: "9:16(1080×1920) 스토리·릴스 이미지를 저장했습니다.",
    noteInstaPc: "인스타 공유 준비 완료! 캡션이 복사됐고 9:16 이미지가 저장됐어요. 인스타에서 스토리/릴스로 올리고 붙여넣기 하세요.",
    noteInstaSheet: "인스타 공유 준비 완료! 공유 시트에서 인스타그램을 골라 스토리/릴스로 올리고 캡션을 붙여넣으세요.",
    linkInsta: "인스타그램 열기 ↗",
    noteWide: "가로형(1200×630) 이미지를 저장했습니다.",
    noteThreads: "1:1 이미지를 저장했어요. 열린 스레드 글에 사진을 첨부해 주세요.",
    noteThreadsBlocked: "새 창이 막혔습니다. 캡션은 복사해 두었으니 스레드 앱에서 붙여넣어 주세요.",
    noteFacebook: "페이스북 공유 창을 열었습니다.",
    noteFbBlocked: "새 창이 막혔습니다. 주소를 복사해 페이스북에 붙여넣어 주세요.",
    noteCopy: "캡션과 해시태그를 복사했습니다.",
    noteCopyFail: "복사가 막혔습니다. 화면의 수치를 직접 선택해 주세요.",
    asOf: "기준",
    tz: "KST",
    rowsTitle: "핵심 수치",
    bestPrefix: "",
    bestSuffix: " 최고",
    lblPrice: "BTC 현재가",
    lblMdd: "고점 대비 (MDD)",
    lblAth: "사상 최고가",
    lblMa: "200주선 배수",
    lblTarget: "예상 고점",
    lblVsAth: "ATH 대비",
    lblProgress: "5차 반감기 진행률",
    lblDday: "남은 날짜",
    lblEst: "예상 시점",
    lblSince: "4차 반감기 경과",
    lblBlock: "현재 블록 높이",
    lblGoal: "목표 월 현금흐름",
    lblAsset: "예상 총자산",
    lblMonthly: "그해 월 현금흐름",
    lblDominance: "BTC 도미넌스",
    peakLowCoverage: "지표 4종 이상 입력 시 점수 표시",
    peakLowMain: "지표 부족",
    kinds: {
      bottom: {
        label: "비트코인 저점 유사도 점수",
        rowsTitle: "지금 수치",
        caveat: "통계적 확률·매수 신호 아님",
        hash: "#비트코인저점 #비트코인 #비트사이클 #암호화폐",
        head: "[비트사이클] 저점 유사도 점수 {main}/100 · {band}",
        detail: "BTC {price} · 고점 대비 {mdd} · ATH {ath}"
      },
      peak: {
        label: "비트코인 고점 과열 점수",
        rowsTitle: "지금 수치",
        caveat: "통계적 과열 점수 · 확률 아님",
        hash: "#비트코인고점 #비트코인 #비트사이클 #암호화폐",
        head: "[비트사이클] 고점 과열 점수 {main}/100 · {band}",
        detail: "200주선 {ma} · 예상 고점 {target} · 지금 {price}"
      },
      halving: {
        label: "5차 반감기까지 남은 날",
        rowsTitle: "사이클 지표",
        caveat: "예상 날짜 기준 · 실제 날짜는 블록 생성 속도에 따라 달라집니다",
        hash: "#비트코인반감기 #비트코인 #비트사이클 #암호화폐",
        head: "[비트사이클] 5차 반감기까지 D-{main} · 진행률 {progress}",
        detail: "예상일 {est} · 4차 반감기 경과 {since} · 지금 {phase}"
      },
      strategies: {
        label: "전략 백테스트 최고 수익률",
        rowsTitle: "전략별 총수익률",
        caveat: "과거 가격 단순화 시뮬레이션 · 수수료·세금 0 가정",
        hash: "#비트코인백테스트 #비트코인 #비트사이클 #암호화폐",
        head: "[비트사이클] 백테스트 최고 {main}% · {band}",
        detail: "{period}"
      },
      cashflow: {
        label: "FIRE 계산기 — 내 포트폴리오 세후 월 현금흐름",
        rowsTitle: "내 포트폴리오 요약",
        caveat: "실제 최근 1년 분배율·최근 3년 시세 기반 · 계좌 세금 가정 반영 · 투자 권유 아님",
        hash: "#FIRE계산기 #배당투자 #월배당 #ETF #비트사이클",
        head: "[비트사이클] FIRE 계산기 · {preset} {acc} 세후 월 {main} · 달성률 {rate}",
        detail: "목돈 {principal} · 최근 1년 가중 분배율 {yield} · 백테스트 1년 {r1} / 2년 {r2} / 3년 {r3}"
      },
      altcoins: {
        label: "비트코인 도미넌스와 10일 상위",
        rowsTitle: "10일 수익률 상위",
        caveat: "투자 주의 · 변동성 경고 · 투자 권유 아님",
        band: "10일 상승 {up}",
        hash: "#알트코인 #비트코인도미넌스 #암호화폐 #비트사이클",
        head: "[비트사이클] BTC 도미넌스 {main} · 10일 상위 {top}",
        detail: "10일 중간값 {median} · 10일 최대 상승 {best}"
      }
    }
  };
  /* @@SNS-TX-END@@ */

  var SITE_URL = "https://www.bitcyclelab.com";
  var FONT_STACK = '"Pretendard","Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic","Noto Sans CJK KR",system-ui,-apple-system,sans-serif';
  var SIZE = { square: [1080, 1080], wide: [1200, 630], card: [1080, 1350], story: [1080, 1920] };

  function $(id) { return document.getElementById(id); }
  function txt(id) {
    var el = $(id);
    return el ? String(el.textContent || "").replace(/\s+/g, " ").trim() : "";
  }
  function isNum(v) { return typeof v === "number" && isFinite(v); }
  function clamp(n, a, b) { return n < a ? a : n > b ? b : n; }
  function pad2(n) { return String(n).padStart(2, "0"); }
  function numOf(s) {
    var m = String(s == null ? "" : s).replace(/,/g, "").match(/-?\d+(\.\d+)?/);
    return m ? parseFloat(m[0]) : null;
  }
  function usd(v) {
    if (!isNum(v)) return "—";
    return "$" + Math.round(v).toLocaleString("en-US");
  }
  function pct(v, d) {
    if (!isNum(v)) return "—";
    return (v > 0 ? "+" : "") + Number(v).toFixed(d === undefined ? 1 : d) + "%";
  }
  function fmt(tpl, map) {
    return String(tpl).replace(/\{(\w+)\}/g, function (m, k) {
      return map[k] === undefined || map[k] === null || map[k] === "" ? "—" : String(map[k]);
    });
  }
  function stamp(d) {
    return d.getFullYear() + "." + pad2(d.getMonth() + 1) + "." + pad2(d.getDate()) +
      " " + pad2(d.getHours()) + ":" + pad2(d.getMinutes());
  }
  /* 점수(0~100)를 색으로
     · 고점 과열 점수(rev 없음): 높을수록 빨강, 낮을수록 초록
     · 저점 유사도 점수(rev=true): 0점 빨강 → 100점 초록 */
  function toneOfScore(s, rev) {
    var stops = rev
      ? [[0, [239, 68, 68]], [25, [249, 115, 22]], [50, [250, 204, 21]], [75, [132, 204, 22]], [100, [34, 197, 94]]]
      : [[0, [34, 197, 94]], [25, [132, 204, 22]], [50, [250, 204, 21]], [75, [249, 115, 22]], [100, [239, 68, 68]]];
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
    return rev ? "rgb(34,197,94)" : "rgb(239,68,68)";
  }
  function pageUrl() {
    var p = location.pathname.replace(/\/index\.html$/, "/");
    if (!/^\//.test(p)) p = "/" + p.replace(/^\.\//, "");
    return SITE_URL + p;
  }
  function finish(card, kind) {
    var K = TX.kinds[kind];
    card.kind = kind;
    card.at = card.at || new Date();
    card.stamp = stamp(card.at);
    card.url = pageUrl();
    card.site = TX.site;
    card.title = card.title || K.label;
    card.caveat = card.caveat || K.caveat;
    card.hash = K.hash;
    card.rowsTitle = card.rowsTitle || K.rowsTitle;
    card.tone = card.tone || "#f7931a";
    card.rows = (card.rows || []).filter(function (r) { return r && r.label; });
    card.head = fmt(K.head, card.map || {});
    card.detail = fmt(K.detail, card.map || {});
    return card;
  }

  /* ---------------------------------------------------------------- 페이지별 데이터 */
  function cardBottom() {
    var B = window.BTCBottom;
    if (!B || !B.state || !B.state.v) return null;
    var score = typeof B.total === "function" ? B.total() : null;
    if (!isNum(score)) return null;
    var v = B.state.v;
    var band = B.state.bandName || "";
    var mdd = isNum(v.mdd) ? v.mdd.toFixed(1) + "%" : "—";
    return finish({
      title: TX.kinds.bottom.label,
      main: String(Math.round(score)),
      unit: "/ 100",
      band: band,
      tone: toneOfScore(score, true),
      gauge: { pct: clamp(score, 0, 100), kind: "score", rev: true },
      rows: [
        { label: TX.lblPrice, value: usd(v.price) },
        { label: TX.lblMdd, value: mdd, tone: "neg" },
        { label: TX.lblAth, value: usd(v.ath) }
      ],
      map: { main: Math.round(score), band: band, price: usd(v.price), mdd: mdd, ath: usd(v.ath) },
      at: B.state.updatedAt || null
    }, "bottom");
  }

  function cardPeak() {
    var score = numOf(txt("pkScore"));
    var band = txt("pkVerdict");
    if (!isNum(score) || !band) return null;
    /* 화면에서 점수를 숨긴 상태(반영 지표 4종 미만)면 이미지에도 숫자를 넣지 않는다. */
    var card = document.querySelector(".pk-score-card");
    var lowCov = !!(card && card.classList.contains("is-lowcov"));
    if (lowCov) {
      var maInp = $("ind-ma");
      var maNow = maInp && maInp.value !== "" ? (parseFloat(maInp.value) || 0).toFixed(2) + "×" : "—";
      var gapNow = txt("pkAthGap");
      return finish({
        title: TX.kinds.peak.label,
        main: TX.peakLowMain,
        unit: "",
        band: TX.peakLowCoverage,
        tone: "#eab308",
        gauge: null,
        rows: [
          { label: TX.lblMa, value: maNow },
          { label: TX.lblTarget, value: txt("multTargetUsd") },
          { label: TX.lblProgress, value: txt("pkProgress") },
          { label: TX.lblVsAth, value: gapNow, tone: gapNow.charAt(0) === "-" ? "neg" : "pos" }
        ],
        map: { main: TX.peakLowMain, band: TX.peakLowCoverage, ma: maNow,
               target: txt("multTargetUsd"), price: txt("pkPriceUsd") }
      }, "peak");
    }
    var maEl = $("ind-ma");
    var ma = maEl && maEl.value !== "" ? parseFloat(maEl.value) : null;
    if (!isNum(ma)) ma = null;
    var price = txt("pkPriceUsd");
    var target = txt("multTargetUsd");
    var progress = txt("pkProgress");
    var vsAth = txt("pkAthGap");
    return finish({
      title: TX.kinds.peak.label,
      main: String(Math.round(score)),
      unit: "/ 100",
      band: band,
      tone: toneOfScore(score),
      gauge: { pct: clamp(score, 0, 100), kind: "score" },
      rows: [
        { label: TX.lblMa, value: ma === null ? "—" : ma.toFixed(2) + "×" },
        { label: TX.lblTarget, value: target },
        { label: TX.lblProgress, value: progress },
        { label: TX.lblVsAth, value: vsAth, tone: vsAth.charAt(0) === "-" ? "neg" : "pos" }
      ],
      map: { main: Math.round(score), band: band, ma: ma === null ? "—" : ma.toFixed(2) + "×", target: target, price: price }
    }, "peak");
  }

  function cardHalving() {
    var days = txt("hvDaysNum");
    var progress = txt("hvProgress");
    if (!days || !progress || progress.indexOf("%") < 0) return null;
    var est = txt("hvEstDate");
    var since = txt("hvSinceDays");
    var months = txt("hvSinceMonths");
    var phase = txt("hvPhaseNow");
    var prog = numOf(progress);
    return finish({
      title: TX.kinds.halving.label,
      main: days,
      unit: "일",
      band: phase,
      tone: "#f7931a",
      gauge: { pct: isNum(prog) ? clamp(prog, 0, 100) : 0, kind: "bar" },
      rows: [
        { label: TX.lblDday, value: "D-" + days + " · " + est },
        { label: TX.lblProgress, value: progress },
        { label: TX.lblSince, value: since + (months ? " · " + months : "") },
        { label: TX.lblEst, value: est }
      ],
      map: { main: days, progress: progress, est: est, since: since + (months ? " (" + months + ")" : ""), phase: phase }
    }, "halving");
  }

  function cardStrategies() {
    var bt = window.BTCBacktest;
    if (!bt || !bt.ready || typeof bt.results !== "function") return null;
    var all = (bt.results() || []).filter(function (r) { return r && isNum(r.ret); });
    if (!all.length) return null;
    var sorted = all.slice().sort(function (a, b) { return b.ret - a.ret; });
    var best = sorted[0];
    var period = txt("btRangeSummary");
    var rows = sorted.slice(0, 3).map(function (r) {
      return {
        label: r.name,
        sub: "CAGR " + (isNum(r.cagr) ? pct(r.cagr) : "—") + " · MDD " + (isNum(r.mdd) ? r.mdd.toFixed(1) + "%" : "—"),
        value: pct(r.ret),
        tone: r.ret >= 0 ? "pos" : "neg"
      };
    });
    return finish({
      title: TX.kinds.strategies.label,
      main: (best.ret >= 0 ? "+" : "") + best.ret.toFixed(1),
      unit: "%",
      band: TX.bestPrefix + best.name + TX.bestSuffix,
      tone: best.ret >= 0 ? "#22c55e" : "#ef4444",
      rows: rows,
      map: { main: (best.ret >= 0 ? "+" : "") + best.ret.toFixed(1), band: TX.bestPrefix + best.name + TX.bestSuffix, period: period }
    }, "strategies");
  }

  function cardCashflow() {
    /* FIRE 계산기 v2 (2026-12-27): 옛 v1 입력칸(needPrincipal·endAsset…) 대신 현재 포트폴리오 요약을 읽는다. */
    var F = window.BTCFire && typeof window.BTCFire.shareData === "function" ? window.BTCFire.shareData() : null;
    if (!F || !F.monthlyNetTxt || F.monthlyNetTxt === "—") return null;
    var per = F.periods || {};
    var fmtRet = function (p) {
      if (!p || !isNum(p.retPct)) return "—";
      return (p.retPct >= 0 ? "+" : "−") + Math.abs(p.retPct).toFixed(1) + "%";
    };
    var r1 = fmtRet(per[12]), r2 = fmtRet(per[24]), r3 = fmtRet(per[36]);
    var p3 = per[36] || {};
    var late = F.lateNow && F.lateNow.length ? " · 상장 3년 미만 종목(" + F.lateNow.join("·") + ")은 실제 상장일부터 편입" : "";
    var rateNum = numOf(F.rateTxt);
    var tone = (isNum(rateNum) && rateNum >= 100) ? "#22c55e" : "#f7931a";
    return finish({
      title: TX.kinds.cashflow.label,
      main: F.monthlyNetTxt,
      unit: "",
      band: "FIRE 달성률 " + F.rateTxt + " · 목표 월 " + F.goalTxt,
      tone: tone,
      gauge: { pct: clamp(isNum(rateNum) ? rateNum : 0, 0, 100), kind: "bar" },
      rows: [
        { label: "투자 목돈", value: F.principalTxt },
        { label: "가중평균 분배율(최근 1년)", value: F.yieldTxt },
        { label: "세전 월 현금흐름", value: F.monthlyGrossTxt },
        { label: "3년 백테스트 총수익", value: r3 + (p3.lateCount ? "*" : ""), tone: (p3.retPct >= 0 ? "pos" : "neg") }
      ],
      caveat: "세금 가정 " + F.taxShort + " · 실제 최근 1년 분배율·최근 3년 시세 기반 · 투자 권유 아님" + late,
      map: {
        main: F.monthlyNetTxt, rate: F.rateTxt, preset: F.presetLabel, acc: F.accountLabel,
        principal: F.principalTxt, yield: F.yieldTxt, r1: r1, r2: r2, r3: r3,
        goal: F.goalTxt
      },
      fire: F
    }, "cashflow");
  }

  function cardAltcoins() {
    var A = window.BTCAlts;
    if (!A || !A.state || !A.state.coins || !A.state.coins.length) return null;
    var coins = A.state.coins.slice(0, 30);
    var withRet = coins.filter(function (c) { return c && isNum(c.ch10); })
      .sort(function (a, b) { return b.ch10 - a.ch10; });
    var dom = A.state.dom;
    if (!isNum(dom) && !withRet.length) return null;
    var rows = withRet.slice(0, 3).map(function (c) {
      return {
        label: c.sym ? String(c.sym).toUpperCase() : "—",
        sub: c.name || "",
        value: pct(c.ch10),
        tone: c.ch10 >= 0 ? "pos" : "neg"
      };
    });
    var top3 = withRet.slice(0, 3).map(function (c) { return String(c.sym || "").toUpperCase(); }).join(" · ");
    var median = txt("altKpiMedian");
    var best = txt("altKpiBest");
    return finish({
      title: TX.kinds.altcoins.label,
      main: isNum(dom) ? dom.toFixed(1) : "—",
      unit: "%",
      band: txt("altKpiUp") ? fmt(TX.kinds.altcoins.band, { up: txt("altKpiUp") }) : "",
      tone: "#f7931a",
      rows: rows,
      map: { main: isNum(dom) ? dom.toFixed(1) + "%" : "—", top: top3 || "—", median: median, best: best },
      at: A.state.updatedAt || null
    }, "altcoins");
  }

  var GETTERS = {
    bottom: cardBottom,
    peak: cardPeak,
    halving: cardHalving,
    strategies: cardStrategies,
    cashflow: cardCashflow,
    altcoins: cardAltcoins
  };

  function cardFor(kind) {
    var g = GETTERS[kind];
    if (!g) return null;
    try { return g(); } catch (e) { return null; }
  }

  /* ---------------------------------------------------------------- 캡션 */
  function captionOf(card) {
    return [
      card.head,
      card.detail,
      TX.asOf + " " + card.stamp + " " + TX.tz + " · " + card.caveat,
      card.url,
      card.hash
    ].filter(function (s) { return s && s !== "—"; }).join("\n");
  }

  /* ---------------------------------------------------------------- 캔버스 그리기 */
  function roundRect(ctx, x, y, w, h, r) {
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }
  function setFont(ctx, weight, size) {
    ctx.font = weight + " " + size + "px " + FONT_STACK;
  }
  function fitFont(ctx, text, maxW, weight, size, min) {
    var s = size;
    while (s > min) {
      setFont(ctx, weight, s);
      if (ctx.measureText(text).width <= maxW) break;
      s -= 2;
    }
    setFont(ctx, weight, s);
    return s;
  }
  function ellipsis(ctx, text, maxW, weight, size) {
    setFont(ctx, weight, size);
    if (ctx.measureText(text).width <= maxW) return text;
    var t = String(text);
    while (t.length > 1 && ctx.measureText(t + "…").width > maxW) t = t.slice(0, -1);
    return t + "…";
  }
  function wrapLines(ctx, text, maxW, weight, size, maxLines) {
    setFont(ctx, weight, size);
    var words = String(text).split(" ");
    var lines = [], cur = "";
    for (var i = 0; i < words.length; i++) {
      var next = cur ? cur + " " + words[i] : words[i];
      if (ctx.measureText(next).width <= maxW || !cur) cur = next;
      else { lines.push(cur); cur = words[i]; }
    }
    if (cur) lines.push(cur);
    if (lines.length > maxLines) {
      var kept = lines.slice(0, maxLines);
      kept[maxLines - 1] = ellipsis(ctx, kept[maxLines - 1] + " " + lines[maxLines], maxW, weight, size);
      return kept;
    }
    return lines;
  }
  function valueColor(card, row) {
    if (row.tone === "neg") return "#fca5a5";
    if (row.tone === "pos") return "#86efac";
    if (row.quiet) return "#c3cfdf";
    return "#e8eef7";
  }

  function paintBase(ctx, W, H, card) {
    var bg = ctx.createLinearGradient(0, 0, W, H);
    bg.addColorStop(0, "#080b12");
    bg.addColorStop(1, "#0f1726");
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, W, H);

    var glow = ctx.createRadialGradient(W * 0.12, H * 0.06, 10, W * 0.12, H * 0.06, W * 0.55);
    glow.addColorStop(0, "rgba(247,147,26,0.16)");
    glow.addColorStop(1, "rgba(247,147,26,0)");
    ctx.fillStyle = glow;
    ctx.fillRect(0, 0, W, H);

    var glow2 = ctx.createRadialGradient(W, H, 10, W, H, W * 0.6);
    glow2.addColorStop(0, "rgba(56,189,248,0.10)");
    glow2.addColorStop(1, "rgba(56,189,248,0)");
    ctx.fillStyle = glow2;
    ctx.fillRect(0, 0, W, H);

    ctx.textBaseline = "alphabetic";
    ctx.textAlign = "left";
    return card;
  }

  function paintBrand(ctx, W, pad, y, size) {
    ctx.textAlign = "left";
    ctx.fillStyle = "#f7931a";
    setFont(ctx, 800, size);
    ctx.fillText(TX.brand, pad, y);
    var bw = ctx.measureText(TX.brand).width;
    ctx.fillStyle = "#5f7288";
    setFont(ctx, 700, Math.round(size * 0.58));
    ctx.fillText(TX.brandSub, pad + bw + Math.round(size * 0.4), y - Math.round(size * 0.06));
    ctx.fillStyle = "#8fa3bb";
    setFont(ctx, 600, Math.round(size * 0.66));
    ctx.textAlign = "right";
    ctx.fillText(TX.site, W - pad, y - Math.round(size * 0.02));
    ctx.textAlign = "left";
  }

  function paintBand(ctx, card, x, y, size, maxW) {
    if (!card.band) return;
    var label = card.band;
    var s = size;
    setFont(ctx, 700, s);
    var tw = ctx.measureText(label).width;
    var padX = Math.round(s * 0.62);
    if (maxW && tw + padX * 2 > maxW) {
      while (s > 18) {
        s -= 2;
        padX = Math.round(s * 0.62);
        setFont(ctx, 700, s);
        tw = ctx.measureText(label).width;
        if (tw + padX * 2 <= maxW) break;
      }
    }
    var h = Math.round(s * 1.9);
    var w = tw + padX * 2;
    ctx.fillStyle = "rgba(255,255,255,0.05)";
    roundRect(ctx, x, y, w, h, h / 2);
    ctx.fill();
    ctx.strokeStyle = card.tone;
    ctx.globalAlpha = 0.45;
    ctx.lineWidth = 2;
    ctx.stroke();
    ctx.globalAlpha = 1;
    ctx.fillStyle = card.tone;
    setFont(ctx, 700, s);
    ctx.fillText(label, x + padX, y + h / 2 + s * 0.36);
    return { w: w, h: h };
  }

  function paintGauge(ctx, card, x, y, w, h, labelSize) {
    var g = card.gauge;
    if (!g) return y;
    var c = clamp(g.pct || 0, 0, 100);
    if (g.kind === "score") {
      var grad = ctx.createLinearGradient(x, 0, x + w, 0);
      /* g.rev: 저점 유사도 점수판 — 0점 빨강에서 100점 초록 */
      var keys = g.rev
        ? ["#ef4444", "#f97316", "#facc15", "#84cc16", "#22c55e"]
        : ["#22c55e", "#84cc16", "#facc15", "#f97316", "#ef4444"];
      grad.addColorStop(0, keys[0]);
      grad.addColorStop(0.25, keys[1]);
      grad.addColorStop(0.5, keys[2]);
      grad.addColorStop(0.75, keys[3]);
      grad.addColorStop(1, keys[4]);
      ctx.fillStyle = grad;
    } else {
      ctx.fillStyle = "rgba(255,255,255,0.10)";
    }
    roundRect(ctx, x, y, w, h, h / 2);
    ctx.fill();
    if (g.kind !== "score") {
      ctx.fillStyle = card.tone;
      roundRect(ctx, x, y, Math.max(h, w * c / 100), h, h / 2);
      ctx.fill();
    }
    var px = x + w * c / 100;
    ctx.fillStyle = "#ffffff";
    roundRect(ctx, px - Math.max(2, h * 0.22), y - h * 0.6, Math.max(4, h * 0.44), h * 2.2, h * 0.3);
    ctx.fill();
    if (labelSize) {
      ctx.fillStyle = "#6b7c93";
      setFont(ctx, 600, labelSize);
      ctx.textAlign = "left";
      ctx.fillText("0", x, y + h + labelSize * 1.5);
      ctx.textAlign = "center";
      ctx.fillText("50", x + w / 2, y + h + labelSize * 1.5);
      ctx.textAlign = "right";
      ctx.fillText("100", x + w, y + h + labelSize * 1.5);
      ctx.textAlign = "left";
    }
    return y + h + (labelSize ? labelSize * 2.2 : 0);
  }

  function paintRows(ctx, card, x, y, w, h, opt) {
    var rows = card.rows.slice(0, opt.maxRows || 4);
    if (!rows.length) return;
    var scale = rows.length >= 4 ? 0.88 : 1;
    var labelSize = Math.round(opt.labelSize * scale);
    var subSize = Math.round(opt.subSize * scale);
    var valueSize = Math.round(opt.valueSize * scale);
    ctx.fillStyle = "rgba(255,255,255,0.035)";
    roundRect(ctx, x, y, w, h, opt.radius || 24);
    ctx.fill();
    ctx.strokeStyle = "rgba(255,255,255,0.08)";
    ctx.lineWidth = 2;
    ctx.stroke();

    var padX = opt.padX;
    var top = y + opt.padY;
    if (card.rowsTitle) {
      ctx.fillStyle = "#6b7c93";
      setFont(ctx, 700, opt.titleSize);
      ctx.fillText(card.rowsTitle, x + padX, top + opt.titleSize);
      top += opt.titleSize + opt.titleGap;
    }
    var avail = (y + h - opt.padY) - top;
    var rh = avail / rows.length;
    for (var i = 0; i < rows.length; i++) {
      var r = rows[i];
      var cy = top + rh * i;
      var labelW = Math.round(w * (opt.labelRatio || 0.46));
      var label = ellipsis(ctx, r.label, labelW, 600, labelSize);
      var base = cy + rh * 0.44;
      ctx.fillStyle = "#93a3b8";
      setFont(ctx, 600, labelSize);
      ctx.fillText(label, x + padX, base);
      if (r.sub) {
        var sub = ellipsis(ctx, r.sub, labelW + Math.round(w * 0.1), 600, subSize);
        ctx.fillStyle = "#6b7c93";
        setFont(ctx, 600, subSize);
        ctx.fillText(sub, x + padX, base + subSize * 1.5);
      }
      var valMax = w - padX * 2 - labelW - 10;
      var raw = String(r.value);
      var vSize = fitFont(ctx, raw, valMax, 800, valueSize, Math.max(15, Math.round(valueSize * 0.68)));
      var v = ellipsis(ctx, raw, valMax, 800, vSize);
      ctx.fillStyle = valueColor(card, r);
      ctx.textAlign = "right";
      ctx.fillText(v, x + w - padX, base + vSize * 0.05);
      ctx.textAlign = "left";
      if (i < rows.length - 1) {
        ctx.fillStyle = "rgba(255,255,255,0.06)";
        ctx.fillRect(x + padX, cy + rh - 1, w - padX * 2, 2);
      }
    }
  }

  function paintFoot(ctx, card, W, H, pad, mainSize, noteSize) {
    ctx.textAlign = "left";
    ctx.fillStyle = "#f7931a";
    setFont(ctx, 800, mainSize);
    ctx.fillText(TX.site, pad, H - pad * 0.62);
    ctx.textAlign = "right";
    ctx.fillStyle = "#7f8fa6";
    setFont(ctx, 600, noteSize);
    ctx.fillText(TX.asOf + " " + card.stamp + " " + TX.tz, W - pad, H - pad * 0.62);
    ctx.textAlign = "left";
  }

  function mainCap(text, big, mid, small) {
    var n = String(text || "").length;
    return n <= 3 ? big : n <= 5 ? mid : small;
  }

  function drawSquare(card) {
    var W = SIZE.square[0], H = SIZE.square[1], pad = 72;
    var c = document.createElement("canvas");
    c.width = W;
    c.height = H;
    var ctx = c.getContext("2d");
    if (!ctx) return null;
    paintBase(ctx, W, H, card);

    /* 머리글 */
    paintBrand(ctx, W, pad, 104, 44);
    ctx.fillStyle = "rgba(255,255,255,0.07)";
    ctx.fillRect(pad, 138, W - pad * 2, 2);

    /* 제목 */
    var titleSize = 46;
    var lines = wrapLines(ctx, card.title, W - pad * 2, 700, titleSize, 2);
    ctx.fillStyle = "#e8eef7";
    setFont(ctx, 700, titleSize);
    var ty = 198 + titleSize * 0.78;
    for (var i = 0; i < lines.length; i++) {
      ctx.fillText(lines[i], pad, ty + i * titleSize * 1.24);
    }
    var titleBottom = ty + (lines.length - 1) * titleSize * 1.24;

    /* 큰 수치 */
    var unitSize = 46;
    setFont(ctx, 800, 120);
    var unitW = card.unit ? (setFont(ctx, 700, unitSize), ctx.measureText(card.unit).width) : 0;
    var mainMax = W - pad * 2 - unitW - 24;
    var cap = mainCap(card.main, 190, 166, 146);
    setFont(ctx, 800, cap);
    var mainSize = fitFont(ctx, card.main, mainMax, 800, cap, 84);
    var heroTop = titleBottom + 34;
    var baseline = heroTop + mainSize * 0.8;
    /* 수치가 한 줄에 들어가도록 위로 조금 올린다 */
    ctx.fillStyle = card.tone;
    ctx.fillText(card.main, pad, baseline);
    var mainW = ctx.measureText(card.main).width;
    if (card.unit) {
      ctx.fillStyle = "#7f93aa";
      setFont(ctx, 700, unitSize);
      ctx.fillText(card.unit, pad + mainW + 20, baseline - 8);
    }

    /* 구간 배지 */
    var pillY = baseline + Math.max(36, mainSize * 0.34);
    var pill = paintBand(ctx, card, pad, pillY, 34, W - pad * 2);
    var bandBottom = pill ? pillY + pill.h : baseline + 10;

    /* 게이지 — 수치 줄이 4개면 눈금 없이 얇게 그려 아래 표에 자리를 준다 */
    var many = card.rows.length >= 4;
    var gaugeBottom = bandBottom;
    if (card.gauge) {
      var ticks = card.gauge.kind === "score" && !many ? 22 : 0;
      gaugeBottom = paintGauge(ctx, card, pad, bandBottom + (many ? 26 : ticks ? 44 : 34), W - pad * 2, 16, ticks);
    }

    /* 수치 상자 */
    var panelTop = gaugeBottom + (many ? 26 : 38);
    var panelBottom = H - 150;
    if (panelBottom - panelTop < 150) panelTop = panelBottom - 150;
    paintRows(ctx, card, pad, panelTop, W - pad * 2, panelBottom - panelTop, {
      padX: 34, padY: 22, radius: 26,
      titleSize: 22, titleGap: 26,
      labelSize: 30, subSize: 20, valueSize: 40, labelRatio: 0.44
    });

    /* 주의 문구 */
    ctx.fillStyle = "#8fa3bb";
    fitFont(ctx, "※ " + card.caveat, W - pad * 2, 600, 25, 19);
    ctx.fillText("※ " + card.caveat, pad, H - 112);

    paintFoot(ctx, card, W, H, pad, 34, 22);
    return c;
  }

  function drawWide(card) {
    var W = SIZE.wide[0], H = SIZE.wide[1], pad = 64;
    var c = document.createElement("canvas");
    c.width = W;
    c.height = H;
    var ctx = c.getContext("2d");
    if (!ctx) return null;
    paintBase(ctx, W, H, card);

    paintBrand(ctx, W, pad, 82, 34);

    /* 제목 */
    var titleSize = 40;
    var lines = wrapLines(ctx, card.title, 560, 700, titleSize, 2);
    ctx.fillStyle = "#e8eef7";
    setFont(ctx, 700, titleSize);
    ctx.fillText(lines[0] || "", pad, 168);
    if (lines[1]) ctx.fillText(lines[1], pad, 168 + titleSize * 1.2);
    ctx.fillStyle = "#8fa3bb";
    ctx.fillRect(pad, 168 + (lines.length > 1 ? titleSize * 1.2 : 0) + 20, 96, 4);

    /* 큰 수치 */
    var panelX = 690, panelW = W - pad - panelX;
    var unitSize = 38;
    var unitW = 0;
    if (card.unit) { setFont(ctx, 700, unitSize); unitW = ctx.measureText(card.unit).width; }
    var mainMax = panelX - pad - unitW - 30;
    var cap = mainCap(card.main, 176, 150, 130);
    setFont(ctx, 800, cap);
    var mainSize = fitFont(ctx, card.main, mainMax, 800, cap, 60);
    var baseline = 400;
    ctx.fillStyle = card.tone;
    setFont(ctx, 800, mainSize);
    ctx.fillText(card.main, pad, baseline);
    var mainW = ctx.measureText(card.main).width;
    if (card.unit) {
      ctx.fillStyle = "#7f93aa";
      setFont(ctx, 700, unitSize);
      ctx.fillText(card.unit, pad + mainW + 16, baseline - 6);
    }

    /* 구간 배지 */
    var pillY = baseline + Math.max(28, mainSize * 0.22);
    var pill = paintBand(ctx, card, pad, pillY, 30, panelX - pad - 24);
    var bandBottom = pill ? pillY + pill.h : baseline;

    /* 주의 문구 */
    ctx.fillStyle = "#8fa3bb";
    fitFont(ctx, "※ " + card.caveat, panelX - pad - 20, 600, 22, 17);
    ctx.fillText("※ " + card.caveat, pad, bandBottom + 40);

    /* 게이지 */
    if (card.gauge && bandBottom + 40 < 512) {
      paintGauge(ctx, card, pad, H - 82, W - pad * 2, 12, 0);
    }

    /* 수치 상자 */
    var rowsH = card.rows.length >= 3 ? 340 : 260;
    paintRows(ctx, card, panelX, 196, panelW, rowsH, {
      padX: 28, padY: 22, radius: 22,
      titleSize: 20, titleGap: 14,
      labelSize: 21, subSize: 16, valueSize: 32, labelRatio: 0.58, maxRows: 3
    });

    paintFoot(ctx, card, W, H, pad, 24, 19);
    return c;
  }

  /* ---------------------------------------------------------------- FIRE 4:5 카드 (1080×1350) */
  function signedPct(v) {
    if (!isNum(v)) return "—";
    return (v >= 0 ? "+" : "−") + Math.abs(v).toFixed(1) + "%";
  }
  function shortWonKo(won) {
    if (!isNum(won)) return "—";
    var eok = won / 100000000;
    if (Math.abs(eok) >= 1) return (eok >= 100 ? Math.round(eok).toLocaleString("ko-KR") : (Math.round(eok * 100) / 100).toLocaleString("ko-KR", { maximumFractionDigits: 2 })) + "억 원";
    return Math.round(won / 10000).toLocaleString("ko-KR") + "만 원";
  }
  function paintMiniBars(ctx, flow, goalWon, x, y, w, h) {
    var rows = (flow || []).slice(-12);
    var n = rows.length;
    if (!n) return;
    var maxV = Math.max(goalWon || 0, 1);
    for (var i = 0; i < n; i++) if (rows[i].net > maxV) maxV = rows[i].net;
    var top = maxV * 1.22;
    var slot = w / n;
    var bw = Math.max(22, Math.min(58, slot * 0.58));
    var base = y + h;
    var gy = (goalWon > 0) ? (base - Math.min(h, goalWon / top * h)) : null;
    ctx.fillStyle = "rgba(255,255,255,0.10)";
    ctx.fillRect(x, base, w, 2);
    for (i = 0; i < n; i++) {
      var v = rows[i].net;
      var bh = Math.max(0, Math.min(h, v / top * h));
      var cx = x + slot * (i + 0.5);
      ctx.fillStyle = (goalWon > 0 && v >= goalWon) ? "#4ade80" : "#f7931a";
      roundRect(ctx, cx - bw / 2, base - bh, bw, Math.max(3, bh), 7);
      ctx.fill();
      /* 값 라벨 — 목표 점선과 겹치는 막대는 숫자를 생략한다 */
      if (gy === null || Math.abs((base - bh - 10) - gy) > 16) {
        ctx.fillStyle = "#93a3b8";
        setFont(ctx, 700, 19);
        ctx.textAlign = "center";
        ctx.fillText(String(Math.round(v / 10000)), cx, base - bh - 10);
      }
      var mon = +rows[i].ym.slice(5, 7);
      ctx.fillStyle = "#6b7c93";
      setFont(ctx, 600, 18);
      ctx.fillText(i === 0 ? (rows[i].ym.slice(2, 4) + "." + mon) : String(mon), cx, base + 26);
    }
    ctx.textAlign = "left";
    if (gy !== null) {
      ctx.strokeStyle = "#fbbf24";
      ctx.lineWidth = 2.5;
      ctx.setLineDash([9, 7]);
      ctx.beginPath();
      ctx.moveTo(x, gy);
      ctx.lineTo(x + w, gy);
      ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = "#fbbf24";
      setFont(ctx, 700, 20);
      ctx.textAlign = "right";
      ctx.fillText("목표 " + Math.round(goalWon / 10000).toLocaleString("ko-KR") + "만 원", x + w, gy - 8);
      ctx.textAlign = "left";
    }
  }
  function drawPortrait(card) {
    var W = SIZE.card[0], H = SIZE.card[1], pad = 64;
    var F = card.fire || {};
    var c = document.createElement("canvas");
    c.width = W;
    c.height = H;
    var ctx = c.getContext("2d");
    if (!ctx) return null;
    paintBase(ctx, W, H, card);
    var innerW = W - pad * 2;
    var per = F.periods || {};
    var i;

    /* 머리글 */
    paintBrand(ctx, W, pad, 96, 40);
    ctx.fillStyle = "rgba(255,255,255,0.07)";
    ctx.fillRect(pad, 128, innerW, 2);

    /* 제목: 프리셋 이름 */
    ctx.fillStyle = "#f7931a";
    setFont(ctx, 800, 24);
    ctx.fillText("FIRE PORTFOLIO CARD", pad, 180);
    ctx.fillStyle = "#e8eef7";
    fitFont(ctx, String(F.presetLabel || "내 포트폴리오"), innerW, 800, 60, 34);
    ctx.fillText(String(F.presetLabel || "내 포트폴리오"), pad, 248);
    ctx.fillStyle = "#8fa3bb";
    setFont(ctx, 600, 25);
    ctx.fillText([F.accountLabel ? F.accountLabel + " 세후" : "", (F.picks ? F.picks.length : 0) + "종 ETF·종목", "목표 월 " + (F.goalTxt || "—")].filter(Boolean).join("  ·  "), pad, 288);

    /* 큰 수치 패널 */
    var py = 316, ph = 262;
    ctx.fillStyle = "rgba(255,255,255,0.04)";
    roundRect(ctx, pad, py, innerW, ph, 28);
    ctx.fill();
    ctx.strokeStyle = "rgba(255,255,255,0.09)";
    ctx.lineWidth = 2;
    ctx.stroke();
    ctx.fillStyle = "#93a3b8";
    setFont(ctx, 700, 28);
    ctx.fillText("세후 월 현금흐름", pad + 34, py + 56);
    var mainTxt = String(card.main || F.monthlyNetTxt || "—");
    var mainSize = fitFont(ctx, mainTxt, innerW * 0.56, 800, 126, 56);
    ctx.fillStyle = card.tone || "#f7931a";
    setFont(ctx, 800, mainSize);
    ctx.fillText(mainTxt, pad + 34, py + 168);
    ctx.textAlign = "right";
    ctx.fillStyle = "#93a3b8";
    setFont(ctx, 700, 24);
    ctx.fillText("FIRE 달성률", W - pad - 34, py + 52);
    ctx.fillStyle = card.tone || "#f7931a";
    setFont(ctx, 800, 66);
    ctx.fillText(String(F.rateTxt || "—"), W - pad - 34, py + 122);
    ctx.fillStyle = "#8fa3bb";
    setFont(ctx, 600, 22);
    ctx.fillText("목표 월 " + (F.goalTxt || "—"), W - pad - 34, py + 156);
    ctx.textAlign = "left";

    /* 달성률 막대 */
    var bx = pad + 34, bw = innerW - 68, by = py + 196, bh = 16;
    ctx.fillStyle = "rgba(255,255,255,0.10)";
    roundRect(ctx, bx, by, bw, bh, bh / 2);
    ctx.fill();
    var pctv = clamp(isNum(F.rate) ? F.rate : 0, 0, 100);
    if (pctv > 0) {
      ctx.fillStyle = card.tone || "#f7931a";
      roundRect(ctx, bx, by, Math.max(bh, bw * pctv / 100), bh, bh / 2);
      ctx.fill();
    }
    ctx.fillStyle = "#8fa3bb";
    setFont(ctx, 600, 21);
    var taxYear = (isNum(F.annualGross) && isNum(F.annualNet)) ? Math.round((F.annualGross - F.annualNet) / 10000).toLocaleString("ko-KR") + "만 원" : "—";
    ctx.fillText("세전 월 " + (F.monthlyGrossTxt || "—") + "  ·  연 세금 " + taxYear, bx, py + 242);

    /* 지표 3칸 */
    var sy = 598, sh = 128, gap = 18, sw = (innerW - gap * 2) / 3;
    var stats = [
      ["투자 목돈", F.principalTxt || "—"],
      ["가중평균 분배율 (최근 1년)", F.yieldTxt || "—"],
      ["세전 월 현금흐름", F.monthlyGrossTxt || "—"]
    ];
    for (i = 0; i < 3; i++) {
      var sx = pad + i * (sw + gap);
      ctx.fillStyle = "rgba(255,255,255,0.035)";
      roundRect(ctx, sx, sy, sw, sh, 20);
      ctx.fill();
      ctx.strokeStyle = "rgba(255,255,255,0.08)";
      ctx.lineWidth = 2;
      ctx.stroke();
      ctx.fillStyle = "#6b7c93";
      setFont(ctx, 700, 20);
      ctx.fillText(ellipsis(ctx, stats[i][0], sw - 36, 700, 20), sx + 22, sy + 40);
      ctx.fillStyle = "#e8eef7";
      fitFont(ctx, stats[i][1], sw - 40, 800, 40, 22);
      ctx.fillText(stats[i][1], sx + 22, sy + 94);
    }

    /* 백테스트 1·2·3년 */
    var ty = 742, th = 214;
    ctx.fillStyle = "rgba(255,255,255,0.035)";
    roundRect(ctx, pad, ty, innerW, th, 24);
    ctx.fill();
    ctx.strokeStyle = "rgba(255,255,255,0.08)";
    ctx.lineWidth = 2;
    ctx.stroke();
    ctx.fillStyle = "#6b7c93";
    setFont(ctx, 700, 21);
    ctx.fillText("실제 데이터 백테스팅 — 기간별 총수익률 (가격+분배금, 세전)", pad + 28, ty + 40);
    var cols = [["1년", per[12]], ["2년", per[24]], ["3년", per[36]]];
    var cw = (innerW - 56) / 3;
    for (i = 0; i < 3; i++) {
      var cx0 = pad + 28 + i * cw;
      var p = cols[i][1] || {};
      var ret = p.retPct;
      ctx.fillStyle = "#93a3b8";
      setFont(ctx, 700, 22);
      ctx.fillText(cols[i][0], cx0, ty + 84);
      ctx.fillStyle = isNum(ret) ? (ret >= 0 ? "#4ade80" : "#f87171") : "#8fa3bb";
      fitFont(ctx, signedPct(ret), cw - 26, 800, 52, 30);
      ctx.fillText(signedPct(ret), cx0, ty + 138);
      ctx.fillStyle = "#6b7c93";
      setFont(ctx, 600, 19);
      var sub = isNum(p.endNav) ? ("평가액 " + shortWonKo(p.endNav)) : "";
      if (p.lateCount) sub += (sub ? " · " : "") + "상장 " + p.lateCount + "종";
      ctx.fillText(ellipsis(ctx, sub, cw - 22, 600, 19), cx0, ty + 170);
      if (i < 2) {
        ctx.fillStyle = "rgba(255,255,255,0.07)";
        ctx.fillRect(cx0 + cw - 14, ty + 60, 2, 100);
      }
    }
    if ((per[36] || {}).lateCount) {
      ctx.fillStyle = "#6b7c93";
      setFont(ctx, 600, 17);
      ctx.fillText("* 3년 구간은 상장 3년 미만 종목(" + (per[36].lateTickers || []).join("·") + ")을 실제 상장일부터 편입해 계산", pad + 28, ty + 196);
    }

    /* 월별 막대 */
    var my = 970, mh = 236;
    ctx.fillStyle = "rgba(255,255,255,0.035)";
    roundRect(ctx, pad, my, innerW, mh, 24);
    ctx.fill();
    ctx.strokeStyle = "rgba(255,255,255,0.08)";
    ctx.lineWidth = 2;
    ctx.stroke();
    ctx.fillStyle = "#6b7c93";
    setFont(ctx, 700, 21);
    ctx.fillText("최근 12개월 월별 세후 현금흐름 (만 원) · 노란 점선 = 목표 월 생활비", pad + 28, my + 38);
    paintMiniBars(ctx, F.flow12, isNum(F.goalWon) ? F.goalWon : 0, pad + 30, my + 58, innerW - 60, mh - 58 - 36);

    /* 담은 종목 (종목코드 + 비중) */
    var cy0 = 1214;
    var picks = F.picks || [];
    if (picks.length) {
      var pgap = 10;
      var pcw = (innerW - pgap * (picks.length - 1)) / picks.length;
      for (i = 0; i < picks.length; i++) {
        var pk = picks[i];
        var px0 = pad + i * (pcw + pgap);
        ctx.fillStyle = pk.color || "#f7931a";
        ctx.beginPath();
        ctx.arc(px0 + 10, cy0 + 14, 8, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = "#e8eef7";
        setFont(ctx, 800, 22);
        ctx.fillText(ellipsis(ctx, String(pk.ticker), pcw * 0.62, 800, 22), px0 + 26, cy0 + 22);
        ctx.textAlign = "right";
        ctx.fillStyle = "#f7931a";
        setFont(ctx, 800, 22);
        ctx.fillText(Math.round(pk.eff) + "%", px0 + pcw, cy0 + 22);
        ctx.textAlign = "left";
        ctx.fillStyle = "#6b7c93";
        setFont(ctx, 600, 16);
        ctx.fillText(ellipsis(ctx, String(pk.name || ""), pcw, 600, 16), px0, cy0 + 46);
      }
    }

    /* 꼬리: 주의 문구(최대 2줄) · 출처 · 기준일 */
    ctx.fillStyle = "rgba(255,255,255,0.07)";
    ctx.fillRect(pad, H - 84, innerW, 2);
    var cl = wrapLines(ctx, "※ " + (card.caveat || ""), innerW - 350, 600, 18, 2);
    ctx.fillStyle = "#8fa3bb";
    setFont(ctx, 600, 18);
    for (i = 0; i < cl.length; i++) ctx.fillText(cl[i], pad, H - 52 + i * 25);
    ctx.textAlign = "right";
    ctx.fillStyle = "#f7931a";
    setFont(ctx, 800, 21);
    ctx.fillText("bitcyclelab.com/cashflow.html", W - pad, H - 24);
    ctx.fillStyle = "#7f8fa6";
    setFont(ctx, 600, 16);
    ctx.fillText("기준 " + (F.asOf || "") + " · " + card.stamp + " " + TX.tz, W - pad, H - 50);
    ctx.textAlign = "left";
    return c;
  }

  /* ---------------------------------------------------------------- FIRE 9:16 스토리·릴스 카드 (1080×1920) */
  function drawStory(card) {
    var W = SIZE.story[0], H = SIZE.story[1], pad = 64;
    var F = card.fire || {};
    var c = document.createElement("canvas");
    c.width = W;
    c.height = H;
    var ctx = c.getContext("2d");
    if (!ctx) return null;
    paintBase(ctx, W, H, card);
    var innerW = W - pad * 2;
    var per = F.periods || {};
    var tone = card.tone || "#f7931a";
    var i;

    /* 인스타그램 스토리 UI 세이프존: 상단 프로필·진행 바(~250px) 아래에서 시작해
       하단 답장·공유 바(~250px) 위에서 끝난다. 배경은 전체를 채우고 글자·패널만 안쪽(268~1670)에 둔다. */
    var top = 268;

    /* 머리글 */
    paintBrand(ctx, W, pad, top + 40, 40);
    ctx.fillStyle = "rgba(255,255,255,0.08)";
    ctx.fillRect(pad, top + 64, innerW, 2);

    /* 제목: 프리셋 이름 */
    ctx.fillStyle = "#f7931a";
    setFont(ctx, 800, 24);
    ctx.fillText("FIRE PORTFOLIO CARD", pad, top + 110);
    var presetTxt = String(F.presetLabel || "내 포트폴리오");
    ctx.fillStyle = "#e8eef7";
    fitFont(ctx, presetTxt, innerW, 800, 62, 34);
    ctx.fillText(presetTxt, pad, top + 182);
    ctx.fillStyle = "#8fa3bb";
    setFont(ctx, 600, 26);
    ctx.fillText([F.accountLabel ? F.accountLabel + " 세후" : "", (F.picks ? F.picks.length : 0) + "종 ETF·종목", "목표 월 " + (F.goalTxt || "—")].filter(Boolean).join("  ·  "), pad, top + 224);

    /* 큰 수치 패널 */
    var py = 514, ph = 280;
    ctx.fillStyle = "rgba(255,255,255,0.04)";
    roundRect(ctx, pad, py, innerW, ph, 28);
    ctx.fill();
    ctx.strokeStyle = "rgba(255,255,255,0.09)";
    ctx.lineWidth = 2;
    ctx.stroke();
    ctx.fillStyle = "#93a3b8";
    setFont(ctx, 700, 28);
    ctx.fillText("세후 월 현금흐름", pad + 34, py + 54);
    var mainTxt = String(card.main || F.monthlyNetTxt || "—");
    var mainSize = fitFont(ctx, mainTxt, innerW * 0.56, 800, 118, 56);
    ctx.fillStyle = tone;
    setFont(ctx, 800, mainSize);
    ctx.fillText(mainTxt, pad + 34, py + 158);
    ctx.textAlign = "right";
    ctx.fillStyle = "#93a3b8";
    setFont(ctx, 700, 24);
    ctx.fillText("FIRE 달성률", W - pad - 34, py + 50);
    ctx.fillStyle = tone;
    setFont(ctx, 800, 66);
    ctx.fillText(String(F.rateTxt || "—"), W - pad - 34, py + 118);
    ctx.fillStyle = "#8fa3bb";
    setFont(ctx, 600, 22);
    ctx.fillText("목표 월 " + (F.goalTxt || "—"), W - pad - 34, py + 152);
    ctx.textAlign = "left";

    /* 달성률 막대 */
    var bx = pad + 34, bw = innerW - 68, by = py + 198, bh = 16;
    ctx.fillStyle = "rgba(255,255,255,0.10)";
    roundRect(ctx, bx, by, bw, bh, bh / 2);
    ctx.fill();
    var pctv = clamp(isNum(F.rate) ? F.rate : 0, 0, 100);
    if (pctv > 0) {
      ctx.fillStyle = tone;
      roundRect(ctx, bx, by, Math.max(bh, bw * pctv / 100), bh, bh / 2);
      ctx.fill();
    }
    ctx.fillStyle = "#8fa3bb";
    setFont(ctx, 600, 21);
    var taxYear = (isNum(F.annualGross) && isNum(F.annualNet)) ? Math.round((F.annualGross - F.annualNet) / 10000).toLocaleString("ko-KR") + "만 원" : "—";
    ctx.fillText("세전 월 " + (F.monthlyGrossTxt || "—") + "  ·  연 세금 " + taxYear, bx, py + 244);

    /* 지표 3칸 */
    var sy = 812, sh = 132, gap = 18, sw = (innerW - gap * 2) / 3;
    var stats = [
      ["투자 목돈", F.principalTxt || "—"],
      ["가중평균 분배율 (최근 1년)", F.yieldTxt || "—"],
      ["세전 월 현금흐름", F.monthlyGrossTxt || "—"]
    ];
    for (i = 0; i < 3; i++) {
      var sx = pad + i * (sw + gap);
      ctx.fillStyle = "rgba(255,255,255,0.035)";
      roundRect(ctx, sx, sy, sw, sh, 20);
      ctx.fill();
      ctx.strokeStyle = "rgba(255,255,255,0.08)";
      ctx.lineWidth = 2;
      ctx.stroke();
      ctx.fillStyle = "#6b7c93";
      setFont(ctx, 700, 20);
      ctx.fillText(ellipsis(ctx, stats[i][0], sw - 36, 700, 20), sx + 22, sy + 42);
      ctx.fillStyle = "#e8eef7";
      fitFont(ctx, stats[i][1], sw - 40, 800, 40, 22);
      ctx.fillText(stats[i][1], sx + 22, sy + 98);
    }

    /* 백테스트 1·2·3년 */
    var ty = 962, th = 236;
    ctx.fillStyle = "rgba(255,255,255,0.035)";
    roundRect(ctx, pad, ty, innerW, th, 24);
    ctx.fill();
    ctx.strokeStyle = "rgba(255,255,255,0.08)";
    ctx.lineWidth = 2;
    ctx.stroke();
    ctx.fillStyle = "#6b7c93";
    setFont(ctx, 700, 21);
    ctx.fillText("실제 데이터 백테스팅 — 기간별 총수익률 (가격+분배금, 세전)", pad + 28, ty + 42);
    var cols = [["1년", per[12]], ["2년", per[24]], ["3년", per[36]]];
    var cw = (innerW - 56) / 3;
    for (i = 0; i < 3; i++) {
      var cx0 = pad + 28 + i * cw;
      var p = cols[i][1] || {};
      var ret = p.retPct;
      ctx.fillStyle = "#93a3b8";
      setFont(ctx, 700, 22);
      ctx.fillText(cols[i][0], cx0, ty + 88);
      ctx.fillStyle = isNum(ret) ? (ret >= 0 ? "#4ade80" : "#f87171") : "#8fa3bb";
      fitFont(ctx, signedPct(ret), cw - 26, 800, 52, 30);
      ctx.fillText(signedPct(ret), cx0, ty + 146);
      ctx.fillStyle = "#6b7c93";
      setFont(ctx, 600, 19);
      var sub = isNum(p.endNav) ? ("평가액 " + shortWonKo(p.endNav)) : "";
      if (p.lateCount) sub += (sub ? " · " : "") + "상장 " + p.lateCount + "종";
      ctx.fillText(ellipsis(ctx, sub, cw - 22, 600, 19), cx0, ty + 182);
      if (i < 2) {
        ctx.fillStyle = "rgba(255,255,255,0.07)";
        ctx.fillRect(cx0 + cw - 14, ty + 64, 2, 104);
      }
    }
    if ((per[36] || {}).lateCount) {
      ctx.fillStyle = "#6b7c93";
      setFont(ctx, 600, 17);
      ctx.fillText("* 3년 구간은 상장 3년 미만 종목(" + (per[36].lateTickers || []).join("·") + ")을 실제 상장일부터 편입해 계산", pad + 28, ty + 216);
    }

    /* 월별 막대 */
    var my = 1216, mh = 240;
    ctx.fillStyle = "rgba(255,255,255,0.035)";
    roundRect(ctx, pad, my, innerW, mh, 24);
    ctx.fill();
    ctx.strokeStyle = "rgba(255,255,255,0.08)";
    ctx.lineWidth = 2;
    ctx.stroke();
    ctx.fillStyle = "#6b7c93";
    setFont(ctx, 700, 21);
    ctx.fillText("최근 12개월 월별 세후 현금흐름 (만 원) · 노란 점선 = 목표 월 생활비", pad + 28, my + 40);
    paintMiniBars(ctx, F.flow12, isNum(F.goalWon) ? F.goalWon : 0, pad + 30, my + 54, innerW - 60, mh - 54 - 32);

    /* 담은 종목 (비중 높은 순 최대 6종) */
    var allPicks = (F.picks || []).slice().sort(function (a, b) { return (b.eff || 0) - (a.eff || 0); });
    var picks = allPicks.slice(0, 6);
    if (picks.length) {
      var more = allPicks.length - picks.length;
      ctx.fillStyle = "#6b7c93";
      setFont(ctx, 700, 19);
      ctx.fillText("구성 종목 · 비중", pad, 1484);
      if (more > 0) {
        ctx.textAlign = "right";
        ctx.fillText("외 " + more + "종", W - pad, 1484);
        ctx.textAlign = "left";
      }
      var pgap = picks.length > 5 ? 8 : 10;
      var pcw = (innerW - pgap * (picks.length - 1)) / picks.length;
      var cy0 = 1500;
      var pfs = picks.length > 5 ? 21 : 23;
      for (i = 0; i < picks.length; i++) {
        var pk = picks[i];
        var px0 = pad + i * (pcw + pgap);
        ctx.fillStyle = pk.color || "#f7931a";
        ctx.beginPath();
        ctx.arc(px0 + 9, cy0 + 12, 8, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = "#e8eef7";
        setFont(ctx, 800, pfs);
        ctx.fillText(ellipsis(ctx, String(pk.ticker), pcw * 0.6, 800, pfs), px0 + 24, cy0 + 20);
        ctx.textAlign = "right";
        ctx.fillStyle = "#f7931a";
        setFont(ctx, 800, pfs);
        ctx.fillText(Math.round(pk.eff) + "%", px0 + pcw, cy0 + 20);
        ctx.textAlign = "left";
        ctx.fillStyle = "#6b7c93";
        setFont(ctx, 600, 16);
        ctx.fillText(ellipsis(ctx, String(pk.name || ""), pcw - 2, 600, 16), px0, cy0 + 44);
      }
    }

    /* 꼬리: 주의 문구(최대 2줄) · 구분선 · 출처·기준일 */
    var cl = wrapLines(ctx, "※ " + (card.caveat || ""), innerW, 600, 18, 2);
    ctx.fillStyle = "#8fa3bb";
    setFont(ctx, 600, 18);
    for (i = 0; i < cl.length; i++) ctx.fillText(cl[i], pad, 1576 + i * 24);
    ctx.fillStyle = "rgba(255,255,255,0.07)";
    ctx.fillRect(pad, 1618, innerW, 2);
    ctx.fillStyle = "#f7931a";
    setFont(ctx, 800, 24);
    ctx.fillText("bitcyclelab.com/cashflow.html", pad, 1652);
    ctx.textAlign = "right";
    ctx.fillStyle = "#7f8fa6";
    setFont(ctx, 600, 18);
    ctx.fillText("기준 " + (F.asOf || "") + " · " + card.stamp + " " + TX.tz, W - pad, 1652);
    ctx.textAlign = "left";
    return c;
  }

  function draw(card, mode) {
    if (!card) return null;
    if (mode === "card") return drawPortrait(card);
    if (mode === "story") return drawStory(card);
    return mode === "wide" ? drawWide(card) : drawSquare(card);
  }

  /* ---------------------------------------------------------------- 저장 · 공유 */
  function fileName(card, mode) {
    var d = card.at || new Date();
    var sz = mode === "wide" ? "1200x630" : mode === "card" ? "1080x1350" : mode === "story" ? "1080x1920" : "1080x1080";
    return "bitcyclelab-" + card.kind + "-" + sz + "-" +
      d.getFullYear() + pad2(d.getMonth() + 1) + pad2(d.getDate()) + "-" + pad2(d.getHours()) + pad2(d.getMinutes()) + ".png";
  }
  function download(canvas, name) {
    var a = document.createElement("a");
    a.href = canvas.toDataURL("image/png");
    a.download = name;
    a.rel = "noopener";
    document.body.appendChild(a);
    a.click();
    setTimeout(function () {
      if (a.parentNode) a.parentNode.removeChild(a);
    }, 1000);
  }
  /* 파일 객체를 동기로 만들어 사용자 제스처 안에서 곧바로 navigator.share를 부를 수 있게 한다. */
  function fileOf(canvas, name) {
    try {
      var url = canvas.toDataURL("image/png");
      var b64 = url.split(",")[1];
      var bin = atob(b64);
      var u8 = new Uint8Array(bin.length);
      for (var i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);
      return new File([u8], name, { type: "image/png" });
    } catch (e) { return null; }
  }
  /* 클립보드 복사: 최신 API를 먼저 쓰고, 막히면 예전 방식(textarea + execCommand)으로 내려간다. */
  function copyText(text, done, fail) {
    done = done || function () {};
    fail = fail || function () {};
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
        ok ? done() : fail();
      } catch (e) { fail(); }
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      try {
        navigator.clipboard.writeText(text).then(done).catch(legacy);
        return;
      } catch (e) { /* 아래 대체 경로 */ }
    }
    legacy();
  }

  /* 새 창으로 연다. window.open에 noopener를 넘기면 창 핸들이 null로 돌아와
     팝업 차단과 구분할 수 없으므로, 연 뒤에 opener를 끊는다. */
  function openExternal(url) {
    var w = window.open(url, "_blank");
    if (w) {
      try { w.opener = null; } catch (e) { /* 크로스 오리진: 무시 */ }
    }
    return w;
  }

  /* ---------------------------------------------------------------- 공유 바 */
  function mount(box, kind) {
    if (box.getAttribute("data-sns-ready") === "1") return;
    box.setAttribute("data-sns-ready", "1");
    box.className = box.className || "sns-share";
    if (box.className.indexOf("sns-share") < 0) box.className += " sns-share";
    box.innerHTML = "";

    var head = document.createElement("div");
    head.className = "sns-share-head";
    var tt = document.createElement("div");
    tt.className = "sns-share-title";
    var strong = document.createElement("strong");
    strong.textContent = TX.barTitle;
    var hint = document.createElement("span");
    hint.textContent = TX.barHint;
    tt.appendChild(strong);
    tt.appendChild(hint);
    var badge = document.createElement("span");
    badge.className = "sns-share-badge";
    /* FIRE 계산기는 9:16 스토리 카드(인스타 공유) + 4:5 피드 카드가 기본 (2026-12-27) */
    var useCard = kind === "cashflow" && !!TX.actCard;
    badge.textContent = useCard && TX.sizeBadgeCard ? TX.sizeBadgeCard : TX.sizeBadge;
    head.appendChild(tt);
    head.appendChild(badge);

    var btns = document.createElement("div");
    btns.className = "sns-share-btns";
    var acts = useCard ? [
      ["instagram", TX.actInstagram, "btn-primary"],
      ["share", TX.actShare, ""],
      ["story", TX.actStory, ""],
      ["card", TX.actCard, ""],
      ["wide", TX.actWide, ""],
      ["threads", TX.actThreads, ""],
      ["facebook", TX.actFacebook, ""],
      ["caption", TX.actCaption, ""]
    ] : [
      ["share", TX.actShare, "btn-primary"],
      ["square", TX.actSquare, ""],
      ["wide", TX.actWide, ""],
      ["threads", TX.actThreads, ""],
      ["facebook", TX.actFacebook, ""],
      ["caption", TX.actCaption, ""]
    ];
    var mainMode = useCard ? "card" : "square";
    for (var i = 0; i < acts.length; i++) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "btn btn-sm sns-btn" + (acts[i][2] ? " " + acts[i][2] : "");
      b.setAttribute("data-act", acts[i][0]);
      b.textContent = acts[i][1];
      btns.appendChild(b);
    }

    var note = document.createElement("div");
    note.className = "sns-share-note";
    note.setAttribute("role", "status");
    note.setAttribute("aria-live", "polite");

    box.appendChild(head);
    box.appendChild(btns);
    box.appendChild(note);

    function say(msg, ok, link) {
      note.textContent = "";
      note.appendChild(document.createTextNode(msg));
      if (link && link.href) {
        var a = document.createElement("a");
        a.href = link.href;
        a.target = "_blank";
        a.rel = "noopener noreferrer";
        a.className = "sns-share-link";
        a.textContent = link.text || link.href;
        note.appendChild(document.createTextNode(" "));
        note.appendChild(a);
      }
      note.className = "sns-share-note" + (ok === true ? " is-ok" : ok === false ? " is-err" : "");
    }
    function ready() {
      var card = cardFor(kind);
      if (!card) { say(TX.noteReady, false); return null; }
      return card;
    }
    function save(mode) {
      var card = ready();
      if (!card) return;
      var canvas = draw(card, mode);
      if (!canvas) { say(TX.noteFail, false); return; }
      download(canvas, fileName(card, mode));
      say(mode === "wide" ? TX.noteWide : mode === "card" ? (TX.noteCard || TX.noteSquare) : mode === "story" ? TX.noteStory : TX.noteSquare, true);
    }
    function share() {
      var card = ready();
      if (!card) return;
      var canvas = draw(card, mainMode);
      if (!canvas) { say(TX.noteFail, false); return; }
      var file = fileOf(canvas, fileName(card, mainMode));
      var canFiles = false;
      try {
        canFiles = !!(file && navigator.share && navigator.canShare && navigator.canShare({ files: [file] }));
      } catch (e) { canFiles = false; }
      if (!canFiles) { fallback(card, canvas); return; }
      var payload = { files: [file], text: captionOf(card) };
      try {
        navigator.share(payload).then(function () {
          say(TX.noteShareOk, true);
        }).catch(function (err) {
          if (err && (err.name === "AbortError" || err.name === "NotAllowedError")) return;
          fallback(card, canvas);
        });
      } catch (e) {
        fallback(card, canvas);
      }
    }
    function fallback(card, canvas) {
      download(canvas, fileName(card, mainMode));
      copyText(captionOf(card));
      say(TX.noteShareFallback, true);
    }
    /* 인스타그램은 웹 인텐트로 본문을 채울 수 없어 9:16 이미지를 만들어
       모바일은 OS 공유 시트로, PC는 이미지 저장 + 캡션 복사 + 인스타그램 링크로 안내한다. */
    var IG_URL = "https://www.instagram.com/";
    function instaPc(card, canvas, name) {
      download(canvas, name);
      copyText(captionOf(card));
      say(TX.noteInstaPc, true, { href: IG_URL, text: TX.linkInsta });
    }
    function instagram() {
      var card = ready();
      if (!card) return;
      var canvas = draw(card, "story");
      if (!canvas) { say(TX.noteFail, false); return; }
      var name = fileName(card, "story");
      var file = fileOf(canvas, name);
      var canFiles = false;
      try {
        canFiles = !!(file && navigator.share && navigator.canShare && navigator.canShare({ files: [file] }));
      } catch (e) { canFiles = false; }
      if (!canFiles) { instaPc(card, canvas, name); return; }
      var cap = captionOf(card);
      copyText(cap);
      try {
        navigator.share({ files: [file], text: cap }).then(function () {
          say(TX.noteInstaSheet, true, { href: IG_URL, text: TX.linkInsta });
        }).catch(function (err) {
          if (err && (err.name === "AbortError" || err.name === "NotAllowedError")) return;
          instaPc(card, canvas, name);
        });
      } catch (e) {
        instaPc(card, canvas, name);
      }
    }
    function threads() {
      var card = ready();
      if (!card) return;
      var canvas = draw(card, mainMode);
      if (!canvas) { say(TX.noteFail, false); return; }
      download(canvas, fileName(card, mainMode));
      var url = "https://www.threads.net/intent/post?text=" + encodeURIComponent(captionOf(card));
      var w = openExternal(url);
      if (!w) {
        copyText(captionOf(card));
        say(TX.noteThreadsBlocked, false);
        return;
      }
      say(TX.noteThreads, true);
    }
    function facebook() {
      var card = ready();
      if (!card) return;
      var url = "https://www.facebook.com/sharer/sharer.php?u=" + encodeURIComponent(card.url);
      var w = openExternal(url);
      if (!w) {
        copyText(card.url);
        say(TX.noteFbBlocked, false);
        return;
      }
      say(TX.noteFacebook, true);
    }
    function caption() {
      var card = ready();
      if (!card) return;
      copyText(captionOf(card),
        function () { say(TX.noteCopy, true); },
        function () { say(TX.noteCopyFail, false); });
    }

    btns.addEventListener("click", function (e) {
      var btn = e.target && e.target.closest ? e.target.closest("button[data-act]") : null;
      if (!btn) return;
      var act = btn.getAttribute("data-act");
      if (act === "instagram") instagram();
      else if (act === "share") share();
      else if (act === "square") save("square");
      else if (act === "card") save("card");
      else if (act === "story") save("story");
      else if (act === "wide") save("wide");
      else if (act === "threads") threads();
      else if (act === "facebook") facebook();
      else if (act === "caption") caption();
    });
  }

  function init() {
    var boxes = document.querySelectorAll("[data-sns]");
    for (var i = 0; i < boxes.length; i++) {
      var kind = boxes[i].getAttribute("data-sns");
      if (GETTERS[kind]) mount(boxes[i], kind);
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }

  /* QA·디버깅용 (헤드리스 브라우저에서 캔버스 결과를 확인할 때) */
  function modeOf(mode) {
    return mode === "wide" || mode === "card" || mode === "story" ? mode : "square";
  }
  window.BTCSns = {
    kinds: Object.keys(GETTERS),
    card: cardFor,
    caption: function (kind) { var c = cardFor(kind); return c ? captionOf(c) : ""; },
    png: function (kind, mode) {
      var c = cardFor(kind);
      var canvas = c ? draw(c, modeOf(mode)) : null;
      return canvas ? canvas.toDataURL("image/png") : null;
    },
    size: function (kind, mode) {
      var c = cardFor(kind);
      var canvas = c ? draw(c, modeOf(mode)) : null;
      return canvas ? [canvas.width, canvas.height] : null;
    }
  };
})();
