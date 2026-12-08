/* ==========================================================================
   common.js — shared UI (mobile menu, current year, current page)
   ========================================================================== */
(function () {
  "use strict";

  document.addEventListener("DOMContentLoaded", function () {
    /* mobile menu toggle */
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

    /* year */
    var yearEls = document.querySelectorAll("[data-year]");
    var y = String(new Date().getFullYear());
    for (var i = 0; i < yearEls.length; i++) yearEls[i].textContent = y;

    /* highlight the current page */
    var path = location.pathname.replace(/\/index\.html$/, "/").replace(/\.html$/, "");
    var links = document.querySelectorAll(".site-nav a");
    for (var j = 0; j < links.length; j++) {
      var href = links[j].getAttribute("href") || "";
      var norm = href.replace(/\/index\.html$/, "/").replace(/\.html$/, "");
      if (norm === "/" || norm === "" || norm === "./" || norm === "../") {
        if (path === "/" || path === "" || /\/$/.test(path)) links[j].setAttribute("aria-current", "page");
        continue;
      }
      if (norm !== "" && path.indexOf(norm.replace(/^\.\.?/, "")) !== -1) {
        links[j].setAttribute("aria-current", "page");
      }
    }

    /* external links */
    var ext = document.querySelectorAll('a[href^="http"]');
    for (var k = 0; k < ext.length; k++) {
      if (ext[k].hostname && ext[k].hostname !== location.hostname) {
        ext[k].setAttribute("rel", "noopener noreferrer");
      }
    }
  });
})();
