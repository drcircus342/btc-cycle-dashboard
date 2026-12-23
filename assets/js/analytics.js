/* ==========================================================================
   analytics.js — GA4 이벤트 공통 연결 (GTM dataLayer)
   · window.dataLayer.push({ event: ... })로만 보낸다. 개인정보(PII)는 보내지 않는다.
   · 이벤트: tool_open · calculator_submit · calculator_result_view ·
             guide_click · related_tool_click · data_refresh
   · 페이지 스크립트는 document에 "bc:calc" 이벤트를 던져 계산 실행/결과 확인을 알린다.
       detail = { tool, calculator, action: "submit" | "result" }
   ========================================================================== */
(function () {
  "use strict";

  var dl = (window.dataLayer = window.dataLayer || []);
  var _L = String(document.documentElement.lang || "ko").toLowerCase();
  var LANG = _L.indexOf("en") === 0 ? "en" : _L.indexOf("de") === 0 ? "de" : _L.indexOf("ja") === 0 ? "ja" : "ko";

  /* 도구 페이지 식별자: 언어 접두어(/en)를 떼고 파일명으로만 구분한다. */
  function toolOf(path) {
    var p = String(path || location.pathname).split("#")[0].split("?")[0];
    p = p.replace(/^\/(en|de|ja)(?=\/|$)/, "");
    if (p === "/" || p === "" || p === "/index.html") return "bottom-dashboard";
    var m = p.match(/\/(peak|cashflow|halving|altcoins|strategies|why-bitcoin|pulse)\.html$/);
    if (m) return m[1];
    if (/^\/guides\//.test(p) || p === "/guides") return "guides";
    if (/^\/(about|privacy|contact)/.test(p)) return "info";
    return "";
  }

  /* 링크 주소에서 해시만 떼고 경로·쿼리만 남긴다(개인 식별 정보 없음). */
  function linkPath(href) {
    try {
      var u = new URL(href, location.href);
      return u.pathname + (u.search || "");
    } catch (e) { return ""; }
  }

  function text(el) {
    return String((el && el.textContent) || "").replace(/\s+/g, " ").trim().slice(0, 80);
  }

  function track(event, params) {
    if (!event) return;
    var payload = { event: event, page_language: LANG, page_path: location.pathname };
    if (params && typeof params === "object") {
      Object.keys(params).forEach(function (k) {
        var v = params[k];
        if (v === null || v === undefined) return;
        if (typeof v === "string") payload[k] = v.slice(0, 120);
        else if (typeof v === "number" || typeof v === "boolean") payload[k] = v;
      });
    }
    /* GTM 컨테이너가 없어도(로컬 테스트) 조용히 쌓이기만 한다. */
    dl.push(payload);
  }

  function bind() {
    var tool = toolOf();

    /* 1) 도구 열기 */
    if (tool && tool !== "info") track("tool_open", { tool_id: tool });

    /* 2) 링크 클릭: 가이드 / 다른 도구 */
    document.addEventListener("click", function (e) {
      var t = e.target;
      var el = t && t.closest ? t.closest("a[href], [data-refresh]") : null;
      if (!el) return;

      if (el.hasAttribute && el.hasAttribute("data-refresh")) {
        track("data_refresh", { tool_id: tool });
        return;
      }
      if (el.tagName !== "A") return;
      var href = el.getAttribute("href") || "";
      if (!href || href.charAt(0) === "#" || /^(mailto|tel):/.test(href)) return;

      var dest = toolOf(linkPath(href));
      var isGuide = dest === "guides" || /\/guides\//.test(linkPath(href));
      if (isGuide) {
        /* 같은 페이지 안에서 다른 가이드를 가리키는 경우만 guide_click,
           도구 페이지에서 가이드로 나가는 링크도 guide_click으로 센다. */
        track("guide_click", { link_url: linkPath(href), link_text: text(el), from_tool: tool });
      } else if (dest && dest !== tool && dest !== "info") {
        track("related_tool_click", { link_url: linkPath(href), link_text: text(el), from_tool: tool, to_tool: dest });
      }
    }, true);

    /* 3) 계산 실행 / 결과 확인: 각 도구 스크립트가 bc:calc 이벤트로 알린다. */
    document.addEventListener("bc:calc", function (e) {
      var d = (e && e.detail) || {};
      var t = d.tool || tool;
      var name = d.calculator || "";
      if (d.action === "result") track("calculator_result_view", { tool_id: t, calculator: name });
      else track("calculator_submit", { tool_id: t, calculator: name });
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", bind);
  else bind();

  window.BCAnalytics = { track: track, tool: toolOf };
})();
