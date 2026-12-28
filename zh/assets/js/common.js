/*================================================================================== common.js — 共享 UI（移动菜单、当前年份、当前页面）+数字输入千位逗号+图表常用助手 ===================================================================================*/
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

    /* external links */
    var ext = document.querySelectorAll('a[href^="http"]');
    for (var k = 0; k < ext.length; k++) {
      if (ext[k].hostname && ext[k].hostname !== location.hostname) {
        ext[k].setAttribute("rel", "noopener noreferrer");
      }
    }
  });
})();

/*============================================================================== 输入数字 — 千位逗号·<input type="number">更改为文本，因为浏览器不允许逗号。 · 仅在整数部分插入逗号，保留小数位 (0.618, 3.25)。 · 所有计算都使用使用 window.BCNum.parse() 删除逗号的数字。 ===============================================================================*/
(function () {
  "use strict";

  var PROTO = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, "value");

  function group(digits) {
    return String(digits).replace(/\B(?=(\d{3})+(?!\d))/g, ",");
  }

  /*字符串 → 逗号表示法（小数不接触小数点）*/
  function format(raw, dec) {
    var s = String(raw == null ? "" : raw).replace(/,/g, "");
    var neg = s.charAt(0) === "-";
    if (neg) s = s.slice(1);
    s = s.replace(/[^\d.]/g, "");
    if (dec) {
      var dot = s.indexOf(".");
      if (dot < 0) return (neg ? "-" : "") + group(s.replace(/^0+(?=\d)/, ""));
      var int = s.slice(0, dot).replace(/^0+(?=\d)/, "");
      var frac = s.slice(dot + 1).replace(/\./g, "").slice(0, 8);
      return (neg ? "-" : "") + group(int) + "." + frac;
    }
    s = s.replace(/\./g, "").replace(/^0+(?=\d)/, "");
    return (neg ? "-" : "") + group(s);
  }

  /*纯数字（删除逗号、货币符号、空格）*/
  function parse(v, fallback) {
    if (typeof v === "number") return isFinite(v) ? v : (fallback === undefined ? NaN : fallback);
    var s = String(v == null ? "" : v).replace(/,/g, "").replace(/[^\d.eE+-]/g, "");
    var n = parseFloat(s);
    return isFinite(n) ? n : (fallback === undefined ? NaN : fallback);
  }

  function isDecimal(el) {
    if (el.getAttribute("data-thousand") === "decimal") return true;
    var step = el.getAttribute("step") || "";
    if (step.indexOf(".") >= 0) return true;
    if ((el.getAttribute("inputmode") || "") === "decimal") return true;
    return /\.\d/.test(String(PROTO.get.call(el) || ""));
  }

  function caretFor(text, digits) {
    if (!digits) return 0;
    var seen = 0;
    for (var i = 0; i < text.length; i++) {
      if (text.charAt(i) >= "0" && text.charAt(i) <= "9") {
        seen++;
        if (seen === digits) return i + 1;
      }
    }
    return text.length;
  }

  function enhance(el) {
    if (!el || el.tagName !== "INPUT" || el.getAttribute("data-thousand")) return;
    var dec = isDecimal(el);
    el.setAttribute("data-thousand", dec ? "decimal" : "int");
    /*如果先将类型更改为文本，浏览器将清空该值，因此保留该值并返回它。*/
    var keep = PROTO.get.call(el);
    el.type = "text";
    el.setAttribute("inputmode", dec ? "decimal" : "numeric");
    el.setAttribute("autocomplete", "off");
    el.setAttribute("spellcheck", "false");
    if (!el.getAttribute("aria-describedby")) el.setAttribute("data-comma", "on");
    Object.defineProperty(el, "value", {
      configurable: true,
      enumerable: true,
      get: function () { return PROTO.get.call(this); },
      set: function (v) { PROTO.set.call(this, v === null || v === undefined ? "" : format(v, dec)); }
    });
    if (keep) PROTO.set.call(el, format(keep, dec));
  }

  function scan(root) {
    var list = (root || document).querySelectorAll('input[type="number"]');
    for (var i = 0; i < list.length; i++) enhance(list[i]);
  }

  /*输入时重新计算逗号。由于它是在文档捕获阶段首先处理的，因此每个工具的输入处理程序都会看到带有逗号的值（解析器会删除逗号）。*/
  document.addEventListener("input", function (e) {
    var el = e.target;
    if (!el || el.tagName !== "INPUT" || !el.getAttribute("data-thousand")) return;
    var dec = el.getAttribute("data-thousand") === "decimal";
    var before = PROTO.get.call(el);
    var next = format(before, dec);
    if (next === before) return;
    var start = el.selectionStart;
    if (start == null) start = before.length;
    var digits = (before.slice(0, start).match(/\d/g) || []).length;
    PROTO.set.call(el, next);
    var pos = caretFor(next, digits);
    try { el.setSelectionRange(pos, pos); } catch (err) { /*输入不可选择*/ }
  }, true);

  /*它还捕获动态绘制的输入（高点指标等）。*/
  var scanTimer = null;
  function queueScan() {
    if (scanTimer) return;
    scanTimer = setTimeout(function () { scanTimer = null; scan(); }, 30);
  }
  document.addEventListener("DOMContentLoaded", function () { scan(); queueScan(); });
  document.addEventListener("focusin", queueScan);
  if (window.MutationObserver) {
    var mo = new MutationObserver(queueScan);
    var start = function () { mo.observe(document.body, { childList: true, subtree: true }); };
    if (document.body) start();
    else document.addEventListener("DOMContentLoaded", start);
  }
  if (document.readyState !== "loading") scan();

  window.BCNum = {
    format: format,
    parse: parse,
    scan: scan
  };
})();

/*================================================================================================ BCChart — SVG 图表工具页面常用助手 ===================================================================================*/
(function () {
  "use strict";

  var cache = {};

  function fetchJson(url) {
    if (cache[url]) return cache[url];
    cache[url] = fetch(url, { cache: "default" })
      .then(function (r) {
        if (!r.ok) throw new Error("HTTP " + r.status);
        return r.json();
      })
      .catch(function (e) {
        delete cache[url];
        throw e;
      });
    return cache[url];
  }

  /*适合页面语言的数据路径（英语，在 /en/ 到 ../assets 下）*/
  function dataUrl(path) {
    var en = true;
    return (en ? "../" : "") + path;
  }

  function pct(v, d) {
    if (!isFinite(v)) return "—";
    return (v > 0 ? "+" : "") + Number(v).toFixed(d === undefined ? 1 : d) + "%";
  }

  function usd(v) {
    if (!isFinite(v)) return "—";
    if (Math.abs(v) >= 1000) return "$" + Math.round(v).toLocaleString("en-US");
    return "$" + Number(v).toFixed(Math.abs(v) < 1 ? 4 : 2);
  }

  /*1k·10k等短轴刻度*/
  function usdShort(v) {
    if (!isFinite(v)) return "";
    var a = Math.abs(v);
    if (a >= 1e6) return "$" + (v / 1e6).toFixed(a >= 1e7 ? 0 : 1) + "M";
    if (a >= 1e3) return "$" + Math.round(v / 1e3) + "K";
    return "$" + Math.round(v);
  }

  function ticks(min, max, count) {
    if (!(max > min)) return [min];
    var span = max - min;
    var step = span / count;
    var mag = Math.pow(10, Math.floor(Math.log10(step)));
    var norm = step / mag;
    var mult = norm <= 1 ? 1 : norm <= 2 ? 2 : norm <= 2.5 ? 2.5 : norm <= 5 ? 5 : 10;
    step = mult * mag;
    var out = [];
    for (var v = Math.ceil(min / step) * step; v <= max + 1e-9; v += step) out.push(Number(v.toFixed(8)));
    return out;
  }

  function ticksFromZero(max, count) {
    if (!(max > 0)) return [0, 1];
    var raw = max / (count || 4);
    var mag = Math.pow(10, Math.floor(Math.log10(raw)));
    var norm = raw / mag;
    var mult = norm <= 1 ? 1 : norm <= 2 ? 2 : norm <= 2.5 ? 2.5 : norm <= 5 ? 5 : 10;
    var step = mult * mag;
    var out = [];
    for (var v = 0; v <= max + 1e-9; v += step) out.push(Number(v.toFixed(8)));
    if (out[out.length - 1] < max - 1e-9) out.push(Number((out[out.length - 1] + step).toFixed(8)));
    return out;
  }

  function logTicks(min, max) {
    var out = [];
    var lo = Math.floor(Math.log10(min));
    var hi = Math.ceil(Math.log10(max));
    for (var p = lo; p <= hi; p++) {
      [1, 2, 5].forEach(function (m) {
        var v = m * Math.pow(10, p);
        if (v >= min * 0.999 && v <= max * 1.001) out.push(v);
      });
    }
    return out;
  }

  function path(pts, mapX, mapY) {
    var d = "";
    for (var i = 0; i < pts.length; i++) {
      if (pts[i] == null) continue;
      d += (i ? " L" : "M") + mapX(pts[i].x).toFixed(1) + " " + mapY(pts[i].y).toFixed(1);
    }
    return d;
  }

  /*容器宽度变化时重绘（移动设备旋转/窗口大小）*/
  function watch(host, render) {
    if (!host) return;
    var last = 0;
    var run = function () {
      var w = Math.round(host.clientWidth || host.parentNode.clientWidth || 0);
      if (!w || Math.abs(w - last) < 8) return;
      last = w;
      try { render(w); } catch (e) { /*绘图失败不会留下控制台错误*/ }
    };
    run();
    if (window.ResizeObserver) {
      var ro = new ResizeObserver(function () { run(); });
      ro.observe(host);
    } else {
      window.addEventListener("resize", run);
    }
    /*如果字体/布局设置较晚，请再进行一次。*/
    setTimeout(run, 120);
    setTimeout(run, 600);
  }

  /*测量 SVG 文本宽度（隐藏画布）*/
  var mctx = null;
  var FONT_STACK = '"Pretendard","Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",system-ui,-apple-system,sans-serif';
  function measure(text, size, weight) {
    if (!mctx) {
      var c = document.createElement("canvas");
      mctx = c.getContext ? c.getContext("2d") : null;
    }
    if (!mctx) return String(text).length * size * 0.6;
    mctx.font = (weight || 600) + " " + size + "px " + FONT_STACK;
    return mctx.measureText(String(text)).width;
  }

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  window.BCChart = {
    fetchJson: fetchJson,
    dataUrl: dataUrl,
    pct: pct,
    usd: usd,
    usdShort: usdShort,
    ticks: ticks,
    ticksFromZero: ticksFromZero,
    logTicks: logTicks,
    path: path,
    watch: watch,
    measure: measure,
    esc: esc
  };
})();

/* ==========================================================================
   즉시 화면 전환 — Speculation Rules(크롬·엣지·안드로이드 크롬) + hover/touchstart
   프리페치 폴백(사파리·파이어폭스 등).
   · 같은 출처의 내부 HTML 링크만 대상으로 한다(외부·파일·#앵커·같은 페이지 제외).
   · 데이터 절약 모드(saveData)·2G 환경에서는 동작하지 않는다.
   ========================================================================== */
(function () {
  "use strict";
  if (typeof document === "undefined" || !document.addEventListener) return;
  var conn = navigator.connection || navigator.mozConnection || navigator.webkitConnection;
  if (conn && conn.saveData) return;
  if (conn && /(^|-)2g$/.test(String(conn.effectiveType || ""))) return;

  function eligible(a) {
    if (!a || !a.getAttribute) return null;
    var href = a.getAttribute("href");
    if (!href || href.charAt(0) === "#") return null;
    if (/^(mailto:|tel:|javascript:|blob:|data:)/i.test(href)) return null;
    if (a.target && a.target !== "_self") return null;
    if (a.hasAttribute("download")) return null;
    var u;
    try { u = new URL(a.href, location.href); } catch (e) { return null; }
    if (u.origin !== location.origin) return null;
    if (u.protocol !== "http:" && u.protocol !== "https:") return null;
    if (u.pathname === location.pathname && u.search === location.search) return null;
    if (/\.(json|xml|txt|png|jpe?g|webp|gif|svg|ico|pdf|zip|css|js|mp4|webm|mp3|csv|woff2?)$/i.test(u.pathname)) return null;
    if (/^\/(qa|tools|api|_vercel)\//.test(u.pathname)) return null;
    u.hash = "";
    return u.href;
  }

  var seen = {}, urls = [];
  var links = document.querySelectorAll("a[href]");
  for (var i = 0; i < links.length && urls.length < 24; i++) {
    var h = eligible(links[i]);
    if (h && !seen[h]) { seen[h] = 1; urls.push(h); }
  }
  if (!urls.length) return;

  var supportsSpeculation =
    typeof HTMLScriptElement !== "undefined" &&
    HTMLScriptElement.supports &&
    HTMLScriptElement.supports("speculationrules");

  if (supportsSpeculation) {
    try {
      var spec = {
        prefetch: [{ urls: urls, eagerness: "moderate" }],
        prerender: [{ urls: urls, eagerness: "moderate" }]
      };
      var s = document.createElement("script");
      s.type = "speculationrules";
      s.textContent = JSON.stringify(spec);
      document.head.appendChild(s);
      return;
    } catch (e) { /* 폴백으로 진행 */ }
  }

  /* Safari·Firefox 등: hover·touchstart 즉시 프리페치로 HTTP 캐시·연결을 미리 데운다. */
  var done = {};
  function prefetch(a) {
    var h = eligible(a);
    if (!h || done[h]) return;
    done[h] = 1;
    try {
      if (window.fetch) {
        var opts = { credentials: "same-origin" };
        try { opts.priority = "low"; } catch (e) {}
        fetch(h, opts).then(function (r) {
          if (r && r.body && r.body.cancel) { try { r.body.cancel(); } catch (e) {} }
        }).catch(function () {});
      }
    } catch (e) {}
  }
  document.addEventListener("pointerover", function (e) {
    var a = e.target && e.target.closest ? e.target.closest("a[href]") : null;
    if (a) prefetch(a);
  }, { capture: true, passive: true });
  document.addEventListener("touchstart", function (e) {
    var t = e.target;
    var a = t && t.closest ? t.closest("a[href]") : null;
    if (a) prefetch(a);
  }, { capture: true, passive: true });
})();
