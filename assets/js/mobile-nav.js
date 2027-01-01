/* ==========================================================================
   mobile-nav.js — 공통 모바일 하단 탭 바(≤768px) + 더보기 시트 + PWA 서비스워커 등록
   탭: 홈 · 저점 · 과열 · FIRE · 더보기
   더보기 시트: 반감기 · 시장 펄스 · 알트코인 · 비트코인 입문 · 지갑·장비 · 전략 · 언어 변경
   · 6개 언어(/en /de /ja /es /zh)에 맞는 라벨·경로를 자동 선택한다.
   · 데스크톱에서는 CSS(@media max-width:768px)가 숨긴다.
   · 이 파일은 각 HTML 페이지가 window.load 이후 유휴 시간(requestIdleCallback)에 불러온다
     (첫 렌더링·DOMContentLoaded 를 막지 않도록). 서비스워커 등록도 그 뒤 유휴 시간에 한다.
   ========================================================================== */
(function () {
  "use strict";

  var doc = document;
  var langs = ["ko", "en", "de", "ja", "es", "zh"];

  var I18N = {
    ko: {
      nav: "빠른 이동",
      home: "홈", bottom: "저점", peak: "과열", fire: "FIRE", more: "더보기",
      sheetTitle: "더보기", close: "닫기", sheetNav: "더보기 메뉴", lang: "언어 변경",
      halving: "반감기", pulse: "시장 펄스", altcoins: "알트코인",
      why: "비트코인 입문", wallets: "지갑·장비", strategies: "전략",
      tip: "홈 화면에 추가하면 앱처럼 전체화면으로 열립니다."
    },
    en: {
      nav: "Quick navigation",
      home: "Home", bottom: "Bottom", peak: "Peak", fire: "FIRE", more: "More",
      sheetTitle: "More", close: "Close", sheetNav: "More menu", lang: "Language",
      halving: "Halving", pulse: "Market Pulse", altcoins: "Altcoins",
      why: "Bitcoin 101", wallets: "Wallets & gear", strategies: "Strategies",
      tip: "Add to Home Screen to open it full-screen like an app."
    },
    de: {
      nav: "Schnellnavigation",
      home: "Start", bottom: "Tief", peak: "Top", fire: "FIRE", more: "Mehr",
      sheetTitle: "Mehr", close: "Schließen", sheetNav: "Mehr-Menü", lang: "Sprache",
      halving: "Halving", pulse: "Marktpuls", altcoins: "Altcoins",
      why: "Bitcoin 101", wallets: "Wallets & Geräte", strategies: "Strategien",
      tip: "Zum Startbildschirm hinzufügen und wie eine App im Vollbild öffnen."
    },
    ja: {
      nav: "クイックナビ",
      home: "ホーム", bottom: "底値", peak: "過熱", fire: "FIRE", more: "もっと",
      sheetTitle: "もっと", close: "閉じる", sheetNav: "もっと見る", lang: "言語",
      halving: "半減期", pulse: "市場パルス", altcoins: "アルトコイン",
      why: "ビットコイン入門", wallets: "ウォレット", strategies: "戦略",
      tip: "ホーム画面に追加すると、アプリのように全画面で開きます。"
    },
    es: {
      nav: "Navegación rápida",
      home: "Inicio", bottom: "Suelo", peak: "Pico", fire: "FIRE", more: "Más",
      sheetTitle: "Más", close: "Cerrar", sheetNav: "Menú adicional", lang: "Idioma",
      halving: "Halving", pulse: "Pulso de mercado", altcoins: "Altcoins",
      why: "Introducción", wallets: "Carteras", strategies: "Estrategias",
      tip: "Añádelo a la pantalla de inicio para abrirlo a pantalla completa como una app."
    },
    zh: {
      nav: "快捷导航",
      home: "首页", bottom: "底部", peak: "过热", fire: "FIRE", more: "更多",
      sheetTitle: "更多", close: "关闭", sheetNav: "更多菜单", lang: "语言",
      halving: "减半", pulse: "市场脉搏", altcoins: "山寨币",
      why: "比特币入门", wallets: "钱包与装备", strategies: "策略",
      tip: "添加到主屏幕后，可像应用一样全屏打开。"
    }
  };

  var ICONS = {
    home: '<path d="M3 11.2 12 3l9 8.2"/><path d="M5.5 9.8V20h13V9.8"/><path d="M10 20v-5h4v5"/>',
    bottom: '<path d="M12 3.5v12.5"/><path d="m6.2 10.8 5.8 5.8 5.8-5.8"/><path d="M4.5 20.5h15"/>',
    peak: '<path d="M3.5 17.5 9.5 11l4 3.8 7-7.3"/><path d="M15 7.5h5.5V13"/>',
    fire: '<rect x="3" y="6" width="18" height="12" rx="2.5"/><circle cx="12" cy="12" r="2.4"/><path d="M6.6 12h.01M17.4 12h.01"/>',
    more: '<circle cx="5.5" cy="12" r="1.9" fill="currentColor" stroke="none"/><circle cx="12" cy="12" r="1.9" fill="currentColor" stroke="none"/><circle cx="18.5" cy="12" r="1.9" fill="currentColor" stroke="none"/>'
  };

  function icon(name) {
    return '<svg class="mnav-ico" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" ' +
      'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">' +
      ICONS[name] + '</svg>';
  }

  function detectLang() {
    var m = location.pathname.match(/^\/(en|de|ja|es|zh)(\/|$)/);
    if (m) return m[1];
    var hl = (doc.documentElement.getAttribute("lang") || "").toLowerCase();
    if (hl.indexOf("zh") === 0) return "zh";
    var p = hl.slice(0, 2);
    return langs.indexOf(p) >= 0 ? p : "ko";
  }

  function pageKey(pathname) {
    var p = pathname.replace(/^\/(en|de|ja|es|zh)(?=\/|$)/, "");
    if (!p) p = "/";
    p = p.replace(/\/index\.html?$/i, "/").replace(/\.html?$/i, "").replace(/\/+$/, "");
    return p || "/";
  }

  function build() {
    if (doc.getElementById("mnav")) return;
    var lang = detectLang();
    var t = I18N[lang] || I18N.ko;
    var base = lang === "ko" ? "" : "/" + lang;
    var home = lang === "ko" ? "/" : "/" + lang + "/";
    var key = pageKey(location.pathname);

    var TABS = [
      { id: "home", label: t.home, href: home },
      { id: "bottom", label: t.bottom, href: base + "/bottom.html" },
      { id: "peak", label: t.peak, href: base + "/peak.html" },
      { id: "fire", label: t.fire, href: base + "/cashflow.html" }
    ];

    var activeTab = null;
    if (key === "/") activeTab = "home";
    else if (key === "/bottom") activeTab = "bottom";
    else if (key === "/peak") activeTab = "peak";
    else if (key === "/cashflow") activeTab = "fire";

    var SHEET = [
      { id: "halving", label: t.halving, href: base + "/halving.html" },
      { id: "pulse", label: t.pulse, href: base + "/pulse.html" },
      { id: "altcoins", label: t.altcoins, href: base + "/altcoins.html" },
      { id: "why", label: t.why, href: base + "/why-bitcoin.html" },
      { id: "wallets", label: t.wallets, href: base + "/wallets.html" },
      { id: "strategies", label: t.strategies, href: base + "/strategies.html" }
    ];
    var sheetActive = SHEET.some(function (s) { return s.href === location.pathname || s.href.replace(/\.html$/, "") === location.pathname.replace(/\.html$/, ""); });

    var html = "";
    html += '<nav class="mnav" id="mnav" aria-label="' + t.nav + '">';
    TABS.forEach(function (tab) {
      var cur = activeTab === tab.id;
      html += '<a class="mnav-item' + (cur ? " is-active" : "") + '" data-nav="' + tab.id + '" href="' + tab.href + '"' + (cur ? ' aria-current="page"' : "") + '>' +
        icon(tab.id) + '<span class="mnav-lbl">' + tab.label + '</span></a>';
    });
    html += '<button type="button" class="mnav-item mnav-more' + (sheetActive ? " is-active" : "") + '" id="mnavMore" aria-haspopup="dialog" aria-expanded="false" aria-controls="mnavSheet">' +
      icon("more") + '<span class="mnav-lbl">' + t.more + '</span></button>';
    html += '</nav>';

    html += '<div class="mnav-scrim" id="mnavScrim" hidden></div>';
    html += '<div class="mnav-sheet" id="mnavSheet" role="dialog" aria-modal="true" aria-labelledby="mnavSheetTitle" hidden>';
    html += '<div class="mnav-sheet-grip" aria-hidden="true"></div>';
    html += '<div class="mnav-sheet-head"><strong id="mnavSheetTitle">' + t.sheetTitle + '</strong>' +
      '<button type="button" class="mnav-close" id="mnavClose" aria-label="' + t.close + '"><span aria-hidden="true">✕</span></button></div>';
    html += '<nav class="mnav-sheet-list" aria-label="' + t.sheetNav + '">';
    SHEET.forEach(function (s) {
      html += '<a class="mnav-sheet-item" href="' + s.href + '"><span>' + s.label + '</span><span class="mnav-chev" aria-hidden="true">›</span></a>';
    });
    html += '</nav>';
    html += '<div class="mnav-lang" role="group" aria-label="' + t.lang + '"><span class="mnav-lang-title">' + t.lang + '</span><div class="mnav-lang-list" id="mnavLangList"></div></div>';
    html += '<p class="mnav-install-tip">' + t.tip + '</p>';
    html += '</div>';

    var holder = doc.createElement("div");
    holder.innerHTML = html;
    while (holder.firstChild) doc.body.appendChild(holder.firstChild);

    /* 언어 변경 링크 — 헤더의 .lang-switch(같은 페이지의 번역본으로 연결)를 그대로 옮겨 온다 */
    var langList = doc.getElementById("mnavLangList");
    var src = doc.querySelectorAll(".lang-switch a");
    var added = 0;
    for (var i = 0; i < src.length; i++) {
      var a = doc.createElement("a");
      a.href = src[i].href;
      a.hreflang = src[i].getAttribute("hreflang") || "";
      a.lang = src[i].getAttribute("lang") || "";
      a.textContent = src[i].getAttribute("aria-label") || src[i].textContent;
      if (src[i].classList.contains("is-active") || src[i].getAttribute("aria-current") === "true") {
        a.className = "is-active";
        a.setAttribute("aria-current", "true");
      }
      langList.appendChild(a);
      added++;
    }
    if (!added) {
      var names = { ko: "한국어", en: "English", de: "Deutsch", ja: "日本語", es: "Español", zh: "中文" };
      var prefixes = { ko: "/", en: "/en/", de: "/de/", ja: "/ja/", es: "/es/", zh: "/zh/" };
      langs.forEach(function (l) {
        var a = doc.createElement("a");
        a.href = prefixes[l]; a.hreflang = l === "zh" ? "zh-CN" : l; a.lang = l === "zh" ? "zh-CN" : l;
        a.textContent = names[l];
        if (l === lang) { a.className = "is-active"; a.setAttribute("aria-current", "true"); }
        langList.appendChild(a);
      });
    }

    bind();
  }

  var sheet, scrim, moreBtn, closeBtn, lastFocus = null, isOpen = false;

  function openSheet() {
    if (!sheet || isOpen) return;
    isOpen = true;
    lastFocus = doc.activeElement;
    scrim.hidden = false;
    sheet.hidden = false;
    /* 강제 리플로우 후 is-open → 슬라이드 업 애니메이션 */
    void sheet.offsetHeight;
    scrim.classList.add("is-open");
    sheet.classList.add("is-open");
    doc.body.classList.add("mnav-open");
    moreBtn.setAttribute("aria-expanded", "true");
    if (closeBtn) closeBtn.focus();
    doc.addEventListener("keydown", onKey);
  }

  function closeSheet(restoreFocus) {
    if (!sheet || !isOpen) return;
    isOpen = false;
    scrim.classList.remove("is-open");
    sheet.classList.remove("is-open");
    doc.body.classList.remove("mnav-open");
    moreBtn.setAttribute("aria-expanded", "false");
    doc.removeEventListener("keydown", onKey);
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var delay = reduce ? 0 : 220;
    window.setTimeout(function () {
      if (isOpen) return;
      sheet.hidden = true;
      scrim.hidden = true;
    }, delay);
    if (restoreFocus !== false) {
      if (lastFocus && lastFocus.focus) lastFocus.focus();
      else if (moreBtn) moreBtn.focus();
    }
  }

  function onKey(e) {
    if (e.key === "Escape") { e.preventDefault(); closeSheet(); return; }
    if (e.key === "Tab") {
      /* 시트 안에서 포커스 가두기 */
      var f = sheet.querySelectorAll('a[href], button:not([disabled])');
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && doc.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && doc.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  }

  function bind() {
    sheet = doc.getElementById("mnavSheet");
    scrim = doc.getElementById("mnavScrim");
    moreBtn = doc.getElementById("mnavMore");
    closeBtn = doc.getElementById("mnavClose");
    if (!sheet || !moreBtn) return;
    moreBtn.addEventListener("click", function () {
      if (isOpen) closeSheet(); else openSheet();
    });
    if (closeBtn) closeBtn.addEventListener("click", function () { closeSheet(); });
    scrim.addEventListener("click", function () { closeSheet(); });
    sheet.addEventListener("click", function (e) {
      var a = e.target && e.target.closest ? e.target.closest("a[href]") : null;
      if (a) closeSheet(false);
    });
    window.addEventListener("pageshow", function () {
      if (isOpen) closeSheet(false);
    });
  }

  /* 서비스워커(PWA) 등록 — 첫 화면 렌더링이 끝난 뒤(window.load) 유휴 시간에 조용히 등록한다.
     · requestIdleCallback 이 없으면 setTimeout(1500ms) 폴백.
     · 등록 자체는 화면·기능에 관여하지 않으므로 늦어도 사용자에게 보이는 영향이 없다. */
  function registerSW() {
    if (!("serviceWorker" in navigator)) return;
    var go = function () {
      navigator.serviceWorker.register("/sw.js").catch(function () { /* 등록 실패는 조용히 무시 */ });
    };
    var idle = function () {
      if (window.requestIdleCallback) {
        window.requestIdleCallback(go, { timeout: 2000 });
      } else {
        window.setTimeout(go, 1500);
      }
    };
    if (doc.readyState === "complete") idle();
    else window.addEventListener("load", idle, { once: true });
  }

  window.BCMobileNav = {
    open: openSheet,
    close: closeSheet,
    isOpen: function () { return isOpen; },
    lang: detectLang
  };

  if (doc.readyState === "loading") doc.addEventListener("DOMContentLoaded", build);
  else build();
  registerSW();
})();
