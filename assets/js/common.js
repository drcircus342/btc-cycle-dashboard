/* ==========================================================================
   common.js — 공통 UI (모바일 메뉴, 현재 연도, 현재 페이지 표시)
   ========================================================================== */
(function () {
  "use strict";

  document.addEventListener("DOMContentLoaded", function () {
    /* 모바일 메뉴 토글 */
    var toggle = document.querySelector(".nav-toggle");
    var nav = document.querySelector(".site-nav");
    if (toggle && nav) {
      toggle.addEventListener("click", function () {
        var open = nav.classList.toggle("is-open");
        toggle.setAttribute("aria-expanded", open ? "true" : "false");
      });
      nav.addEventListener("click", function (e) {
        if (e.target.tagName === "A") {
          nav.classList.remove("is-open");
          toggle.setAttribute("aria-expanded", "false");
        }
      });
    }

    /* 연도 */
    var yearEls = document.querySelectorAll("[data-year]");
    var y = String(new Date().getFullYear());
    for (var i = 0; i < yearEls.length; i++) yearEls[i].textContent = y;

    /* 현재 페이지 표시 */
    var path = location.pathname.replace(/\/index\.html$/, "/").replace(/\.html$/, "");
    if (path.length > 1 && path.charAt(path.length - 1) === "/") path = path.slice(0, -1);
    var links = document.querySelectorAll(".site-nav a");
    for (var j = 0; j < links.length; j++) {
      var href = links[j].getAttribute("href") || "";
      if (!href || href.charAt(0) === "#") continue;
      var norm = href.split("#")[0].replace(/\/index\.html$/, "/").replace(/\.html$/, "");
      if (norm.length > 1 && norm.charAt(norm.length - 1) === "/") norm = norm.slice(0, -1);
      if (!norm) norm = "/";
      var exact = path === norm;
      var section = norm !== "/" && norm !== "/en" && path.indexOf(norm + "/") === 0;
      if (exact || section) links[j].setAttribute("aria-current", "page");
    }

    /* 외부 링크 새 창 */
    var ext = document.querySelectorAll('a[href^="http"]');
    for (var k = 0; k < ext.length; k++) {
      if (ext[k].hostname && ext[k].hostname !== location.hostname) {
        ext[k].setAttribute("rel", "noopener noreferrer");
      }
    }
  });
})();
