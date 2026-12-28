/* ==========================================================================
   ux-tabs.js — 3초 직관성 UX 공통: sticky 알약 3탭 · URL 해시(#tab-*) · 모바일 하단 고정 바
   사용: why-bitcoin.html(body.page-why) · altcoins.html(body.page-alt)
   · [data-ux-tab] 버튼(탭 바 · 하단 바)을 누르면 [data-ux-panel] 패널을 즉시 전환한다.
   · DOM 은 지우지 않고 hidden + aria-hidden 으로만 숨긴다. 숨은 탭의 차트는
     ResizeObserver(BCChart.watch)가 폭을 다시 재서 그린다.
   · #tab-<이름> 해시 · 패널 안 요소의 id 해시(#money 등)로 바로 진입할 수 있다.
   ========================================================================== */
(function () {
  "use strict";

  var doc = document;
  var TABS = [];
  var current = null;
  var wrapEl = null;
  var inited = false;

  function $(id) { return doc.getElementById(id); }

  function collect() {
    var panels = doc.querySelectorAll("[data-ux-panel]");
    TABS = [];
    for (var i = 0; i < panels.length; i++) TABS.push(panels[i].getAttribute("data-ux-panel"));
  }

  /* 사이트 공통 scroll-behavior: smooth 를 무시하고 즉시 이동(탭 전환 0ms 유지) */
  function instantScrollTo(y) {
    try { window.scrollTo({ top: y, left: 0, behavior: "instant" }); }
    catch (e) { try { window.scrollTo(0, y); } catch (e2) { /* noop */ } }
  }
  function instantScrollToEl(el) {
    try { el.scrollIntoView({ behavior: "instant", block: "start" }); }
    catch (e) { try { el.scrollIntoView(); } catch (e2) { /* noop */ } }
  }

  function setHeadVar() {
    var head = doc.querySelector(".site-header");
    if (head && head.offsetHeight && doc.documentElement.style) {
      doc.documentElement.style.setProperty("--ux-head-h", head.offsetHeight + "px");
    }
  }

  function activateTab(name, opts) {
    if (TABS.indexOf(name) < 0) name = TABS[0];
    current = name;
    var panels = doc.querySelectorAll("[data-ux-panel]");
    for (var i = 0; i < panels.length; i++) {
      var on = panels[i].getAttribute("data-ux-panel") === name;
      panels[i].hidden = !on;
      panels[i].setAttribute("aria-hidden", on ? "false" : "true");
    }
    var btns = doc.querySelectorAll("[data-ux-tab]");
    for (var j = 0; j < btns.length; j++) {
      var b = btns[j], sel = b.getAttribute("data-ux-tab") === name;
      if (b.getAttribute("role") === "tab") {
        b.setAttribute("aria-selected", sel ? "true" : "false");
        b.setAttribute("tabindex", sel ? "0" : "-1");
      } else {
        b.setAttribute("aria-pressed", sel ? "true" : "false");
      }
      if (b.classList) b.classList.toggle("is-active", sel);
    }
    if (!opts || !opts.noHash) {
      try { history.replaceState(null, "", "#tab-" + name); } catch (e) { /* noop */ }
    }
  }

  function scrollToPanel(name) {
    var panel = doc.querySelector('[data-ux-panel="' + name + '"]');
    if (!panel) return;
    var head = doc.querySelector(".site-header");
    var offset = (head && head.offsetHeight ? head.offsetHeight : 65) + (wrapEl ? wrapEl.offsetHeight : 54);
    var y = panel.getBoundingClientRect().top + (window.pageYOffset || doc.documentElement.scrollTop || 0) - offset;
    instantScrollTo(Math.max(0, y));
  }

  function applyHashTarget(hash, scroll) {
    var h = String(hash || "").replace(/^#/, "");
    if (!h) return false;
    if (h.indexOf("tab-") === 0) {
      var nm = h.slice(4);
      if (TABS.indexOf(nm) >= 0) {
        activateTab(nm, { noHash: true });
        if (scroll) scrollToPanel(nm);
        return true;
      }
      return false;
    }
    var el = doc.getElementById(h);
    if (!el) return false;
    var panel = el.closest ? el.closest("[data-ux-panel]") : null;
    if (!panel) return false;
    activateTab(panel.getAttribute("data-ux-panel"), { noHash: true });
    if (scroll) { try { instantScrollToEl(el); } catch (e) { /* noop */ } }
    return true;
  }

  function init() {
    if (inited) return;
    inited = true;
    wrapEl = doc.querySelector(".ux-tabs-wrap");
    collect();
    if (!TABS.length) return;
    setHeadVar();

    var btns = doc.querySelectorAll("[data-ux-tab]");
    for (var i = 0; i < btns.length; i++) {
      (function (btn) {
        var name = btn.getAttribute("data-ux-tab");
        btn.addEventListener("click", function () {
          activateTab(name);
          scrollToPanel(name);
        });
        if (btn.getAttribute("role") === "tab") {
          btn.addEventListener("keydown", function (e) {
            var idx = TABS.indexOf(name), next = null;
            if (e.key === "ArrowRight") next = TABS[(idx + 1) % TABS.length];
            else if (e.key === "ArrowLeft") next = TABS[(idx - 1 + TABS.length) % TABS.length];
            else if (e.key === "Home") next = TABS[0];
            else if (e.key === "End") next = TABS[TABS.length - 1];
            if (!next) return;
            e.preventDefault();
            activateTab(next);
            var nb = $("uxTabBtn-" + next);
            if (nb) nb.focus();
          });
        }
      })(btns[i]);
    }

    /* 본문 안의 앵커(#money · #tab-start · #faq …)를 누르면 그 요소가 속한 탭을 먼저 연다 */
    doc.addEventListener("click", function (e) {
      var a = e.target && e.target.closest ? e.target.closest('a[href^="#"]') : null;
      if (!a) return;
      var href = a.getAttribute("href") || "";
      if (href.length < 2) return;
      var id = href.slice(1);
      if (id.indexOf("tab-") === 0) {
        var nm = id.slice(4);
        if (TABS.indexOf(nm) < 0) return;
        e.preventDefault();
        activateTab(nm, { noHash: true });
        try { history.replaceState(null, "", "#" + id); } catch (err) { /* noop */ }
        scrollToPanel(nm);
        return;
      }
      var el = doc.getElementById(id);
      if (!el) return;
      var panel = el.closest ? el.closest("[data-ux-panel]") : null;
      if (!panel) return;
      e.preventDefault();
      activateTab(panel.getAttribute("data-ux-panel"), { noHash: true });
      try { history.replaceState(null, "", "#" + id); } catch (err) { /* noop */ }
      try { instantScrollToEl(el); } catch (err2) { /* noop */ }
    });

    window.addEventListener("hashchange", function () { applyHashTarget(location.hash, true); });
    window.addEventListener("resize", setHeadVar);

    /* 첫 진입: #tab-start · #money 같은 해시에 맞는 탭을 연다 */
    var opened = applyHashTarget(location.hash, true);
    if (!opened) activateTab(TABS[0], { noHash: true });
  }

  window.UXTabs = {
    tabs: function () { return TABS.slice(); },
    current: function () { return current; },
    activate: activateTab,
    scrollToPanel: scrollToPanel
  };

  if (doc.readyState === "loading") doc.addEventListener("DOMContentLoaded", init);
  else init();
})();
