/* ==========================================================================
   mini-calc.js — 가이드 본문 미니 계산기
   1) 배당/현금흐름: 목표 월 세후 금액 + 연 배당률 → 필요 원금 · 세후 배당 · 종합과세 경계
   2) 가상자산 양도세: 매수·매도 금액 → 과세표준 · 예상 세액(22%) · 세후 수익
   결과 하단의 버튼은 계산값을 /cashflow.html 로 넘겨 전체 시뮬레이터와 연결합니다.
   외부 라이브러리 없이 동작하며, 위젯이 없는 페이지에서는 아무 것도 하지 않습니다.
   ========================================================================== */
(function () {
  "use strict";

  var DIV_TAX = 0.154;      // 국내 배당소득세 (소득세 14% + 지방소득세 1.4%)
  var US_TAX = 0.15;        // 미국 원천징수 (한미조세조약). 국내 추가 원천징수는 0
  var FIN_LIMIT = 2000;     // 금융소득종합과세 기준 (만 원)
  var CRYPTO_TAX = 0.22;    // 소득세 20% + 지방소득세 2%
  var CRYPTO_CUT = 250;     // 기본공제 (만 원)

  function num(v, min, max, fallback) {
    var n = parseFloat(String(v).replace(/[,\s]/g, ""));
    if (!isFinite(n)) return fallback;
    if (n < min) return min;
    if (n > max) return max;
    return n;
  }
  function comma(n) {
    return Math.round(Math.abs(n)).toLocaleString("ko-KR");
  }
  function won(n) {
    var neg = n < 0;
    return (neg ? "−" : "") + "₩" + comma(n);
  }
  /** 원 단위를 "12억 1,581만 원" 형태로 */
  function eokman(amount) {
    var neg = amount < 0;
    var man = Math.round(Math.abs(amount) / 10000);
    var eok = Math.floor(man / 10000);
    var rest = man % 10000;
    var s;
    if (eok === 0) s = comma(man) + "만 원";
    else if (rest === 0) s = comma(eok) + "억 원";
    else s = comma(eok) + "억 " + comma(rest) + "만 원";
    return (neg ? "−" : "") + s;
  }
  /** 만 원 단위 숫자를 "4,255만 원" 형태로 */
  function man(amount) {
    var neg = amount < 0;
    return (neg ? "−" : "") + comma(amount) + "만 원";
  }
  function pct(n) {
    var neg = n < 0;
    return (neg ? "−" : "") + Math.abs(n).toFixed(1) + "%";
  }
  function out(root, key) {
    return root.querySelector('[data-out="' + key + '"]');
  }
  function setOut(root, key, text) {
    var el = out(root, key);
    if (el) el.textContent = text;
  }

  function query(params) {
    var q = [];
    Object.keys(params).forEach(function (k) {
      var v = params[k];
      if (v === undefined || v === null || v === "") return;
      q.push(encodeURIComponent(k) + "=" + encodeURIComponent(v));
    });
    return q.length ? "/cashflow.html?" + q.join("&") : "/cashflow.html";
  }

  /* ---------------- 1. 배당 / 현금흐름 ---------------- */
  function initDividend(root) {
    var inTarget = root.querySelector('[data-in="target"]');
    var inYield = root.querySelector('[data-in="yield"]');
    var taxRadios = root.querySelectorAll('input[name]');
    var radios = [];
    for (var i = 0; i < taxRadios.length; i++) {
      if (taxRadios[i].type === "radio" && taxRadios[i].name.indexOf("mcTax") === 0) radios.push(taxRadios[i]);
    }
    var cta = root.querySelector(".mc-cta");
    var preset = root.getAttribute("data-preset") || "dividend";

    function taxMode() {
      for (var k = 0; k < radios.length; k++) if (radios[k].checked) return radios[k].value;
      return "kr";
    }

    function calc() {
      if (!inTarget || !inYield) return;
      var goalMan = num(inTarget.value, 10, 100000, 300);            // 목표 월 세후 (만 원)
      var yieldPct = num(inYield.value, 1, 20, 3);                    // 연 배당률 (%)
      var mode = taxMode();
      var rate = mode === "us" ? US_TAX : DIV_TAX;

      var annualNet = goalMan * 12;                 // 연 세후 배당 (만 원)
      var annualGross = annualNet / (1 - rate);     // 연 세전 배당 (만 원)
      var principalMan = annualGross / (yieldPct / 100);
      var principalWon = principalMan * 10000;
      var over = annualGross - FIN_LIMIT;

      setOut(root, "principal", eokman(principalWon));
      setOut(root, "principalWon", won(principalWon));
      setOut(root, "annualGross", man(annualGross));
      setOut(root, "annualNet", man(annualNet));
      setOut(root, "monthlyNet", man(annualNet / 12));
      setOut(root, "rateEcho", (mode === "us" ? "미국 원천징수 " : "배당소득세 ") + (rate * 100).toFixed(1) + "% 기준");

      var flag = out(root, "flag");
      if (flag) {
        if (over > 0) {
          flag.className = "mc-flag is-over";
          flag.textContent =
            "금융소득 2,000만 원 초과 (+" + comma(over) + "만 원) — 종합과세 대상입니다. " +
            "다른 소득과 합산해 6~45% 누진세율로 정산합니다.";
        } else {
          flag.className = "mc-flag is-ok";
          flag.textContent =
            "금융소득 2,000만 원 이내 (−" + comma(-over) + "만 원 여유) — 분리과세로 종결됩니다.";
        }
      }

      if (cta) {
        cta.setAttribute(
          "href",
          query({
            preset: preset,
            target: Math.round(goalMan),
            yield: Math.round(yieldPct * 10) / 10,
            tax: "net"
          })
        );
      }
    }

    inTarget.addEventListener("input", calc);
    inYield.addEventListener("input", calc);
    for (var j = 0; j < radios.length; j++) radios[j].addEventListener("change", calc);
    calc();
  }

  /* ---------------- 2. 가상자산 양도세 ---------------- */
  function initCrypto(root) {
    var inBuy = root.querySelector('[data-in="buy"]');
    var inSell = root.querySelector('[data-in="sell"]');
    var inFee = root.querySelector('[data-in="fee"]');
    var cta = root.querySelector(".mc-cta");
    var preset = root.getAttribute("data-preset") || "btc";

    function calc() {
      if (!inBuy || !inSell) return;
      var buy = num(inBuy.value, 0, 1000000, 1000);      // 만 원
      var sell = num(inSell.value, 0, 1000000, 3000);    // 만 원
      var fee = inFee ? num(inFee.value, 0, 10000, 0) : 0;

      var gain = sell - buy - fee;                        // 양도차익 (만 원)
      var taxable = Math.max(0, gain - CRYPTO_CUT);
      var tax = taxable * CRYPTO_TAX;
      var net = gain - tax;
      var netRate = buy > 0 ? (net / buy) * 100 : 0;

      setOut(root, "gain", man(gain));
      setOut(root, "taxable", man(taxable));
      setOut(root, "tax", man(tax));
      setOut(root, "net", man(net));
      setOut(root, "netRate", "원금 대비 " + pct(netRate));

      var flag = out(root, "flag");
      if (flag) {
        if (gain <= 0) {
          flag.className = "mc-flag is-ok";
          flag.textContent =
            "양도차익이 없어 세액은 0원입니다. 손실은 같은 해 다른 가상자산의 이익과 통산할 수 있습니다.";
        } else if (gain <= CRYPTO_CUT) {
          flag.className = "mc-flag is-ok";
          flag.textContent =
            "기본공제 250만 원 이내 — 세액은 0원입니다. 차익 " + comma(CRYPTO_CUT - gain) + "만 원이 더 남아 있습니다.";
        } else {
          flag.className = "mc-flag is-over";
          flag.textContent =
            "과세 대상입니다. 차익에서 250만 원을 뺀 " + man(taxable) + "에 22%를 적용합니다(2029년 시행 예정 기준).";
        }
      }

      if (cta) cta.setAttribute("href", query({ preset: preset }));
    }

    inBuy.addEventListener("input", calc);
    inSell.addEventListener("input", calc);
    if (inFee) inFee.addEventListener("input", calc);
    calc();
  }

  function init() {
    var dividend = document.querySelectorAll('.mini-calc[data-calc="dividend"]');
    for (var i = 0; i < dividend.length; i++) {
      try { initDividend(dividend[i]); } catch (e) { /* 한 위젯의 오류가 페이지를 멈추지 않게 */ }
    }
    var crypto = document.querySelectorAll('.mini-calc[data-calc="crypto"]');
    for (var j = 0; j < crypto.length; j++) {
      try { initCrypto(crypto[j]); } catch (e) { /* noop */ }
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
