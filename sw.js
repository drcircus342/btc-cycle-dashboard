/* ==========================================================================
   BitCycle Lab Service Worker — 네트워크 우선(network-first) 전략
   · HTML·시세 JSON·JS 는 네트워크에서 먼저 받는다. (옛 캐시에 갇히지 않게)
     단, 브라우저 HTTP 캐시(vercel.json 의 max-age·stale-while-revalidate)와 프리페치는
     그대로 존중한다(cache:"no-store" 금지).
     네트워크가 끊겼을 때만 캐시의 마지막 사본으로 대신한다.
   · 정적 아이콘·CSS·manifest 만 캐시 우선(cache-first)으로 최소 캐싱한다.
   · 외부 도메인(애널리틱스·광고·시세 API) 요청은 가로채지 않는다.
   ========================================================================== */
"use strict";

var VERSION = "bcl-2027-01-01a";
var STATIC_CACHE = "bcl-static-" + VERSION;
var RUNTIME_CACHE = "bcl-runtime-" + VERSION;

/* 설치 시 미리 받아 두는 최소 자산 (아이콘·매니페스트만) */
var PRECACHE = [
  "/manifest.json",
  "/assets/img/logo-192.png",
  "/assets/img/logo-512.png",
  "/assets/img/icon-maskable-192.png",
  "/assets/img/icon-maskable-512.png",
  "/assets/img/apple-touch-icon.png",
  "/assets/img/favicon.svg"
];

self.addEventListener("install", function (event) {
  event.waitUntil(
    caches.open(STATIC_CACHE)
      .then(function (cache) {
        return Promise.all(PRECACHE.map(function (url) {
          return cache.add(new Request(url, { cache: "reload" })).catch(function () { /* 선택 자산 실패는 무시 */ });
        }));
      })
      .then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener("activate", function (event) {
  event.waitUntil(
    caches.keys()
      .then(function (keys) {
        return Promise.all(keys.map(function (k) {
          if (k !== STATIC_CACHE && k !== RUNTIME_CACHE) return caches.delete(k);
        }));
      })
      .then(function () { return self.clients.claim(); })
  );
});

function isStaticAsset(pathname) {
  return pathname.indexOf("/assets/img/") === 0 ||
         pathname.indexOf("/assets/css/") === 0 ||
         pathname === "/manifest.json";
}

function isLiveContent(req, url) {
  if (req.mode === "navigate") return true;
  if (url.pathname === "/" || url.pathname === "") return true;
  if (/\.html?$/i.test(url.pathname)) return true;
  if (url.pathname.indexOf("/assets/data/") === 0) return true;
  if (/\.json$/i.test(url.pathname)) return true;
  if (url.pathname.indexOf("/assets/js/") === 0) return true;
  if (url.pathname === "/sw.js") return true;
  return false;
}

/* 네트워크 우선: 성공하면 캐시를 최신 사본으로 덮어쓰고, 실패 시 캐시로 폴백
   · fetch(req) 는 브라우저 HTTP 캐시 규칙(vercel.json: HTML max-age=60 / data·js 300)을
     그대로 따른다. cache:"no-store" 를 주면 HTTP 캐시와 Speculation Rules 프리페치로 미리
     받아 둔 사본을 매번 우회해 왕복이 늘어나므로 쓰지 않는다(바뀐 파일은 ETag 재검증으로 바로 받는다). */
function networkFirst(req, cacheName) {
  return fetch(req)
    .then(function (res) {
      if (res && res.ok && res.type === "basic") {
        var copy = res.clone();
        caches.open(cacheName || RUNTIME_CACHE).then(function (cache) {
          cache.put(req, copy).catch(function () { /* 저장 실패는 무시 */ });
        });
      }
      return res;
    })
    .catch(function () {
      return caches.match(req, { ignoreSearch: true }).then(function (hit) {
        if (hit) return hit;
        if (req.mode === "navigate") {
          return caches.match("/", { ignoreSearch: true }).then(function (home) {
            if (home) return home;
            return new Response(
              "<!DOCTYPE html><html lang=\"ko\"><meta charset=\"utf-8\">" +
              "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">" +
              "<body style=\"background:#080b12;color:#e8eef8;font-family:sans-serif;padding:32px;text-align:center\">" +
              "<h1 style=\"font-size:20px\">오프라인 상태입니다</h1>" +
              "<p style=\"color:#93a3b8\">인터넷에 연결되면 최신 시세로 다시 불러옵니다.</p></body></html>",
              { status: 503, headers: { "Content-Type": "text/html; charset=utf-8" } }
            );
          });
        }
        return new Response("", { status: 504, statusText: "Offline" });
      });
    });
}

/* 정적 아이콘·매니페스트: 캐시에 있으면 바로, 없으면 네트워크 → 캐시 저장 */
function cacheFirst(req) {
  return caches.match(req, { ignoreSearch: true }).then(function (hit) {
    if (hit) return hit;
    return fetch(req).then(function (res) {
      if (res && res.ok && res.type === "basic") {
        var copy = res.clone();
        caches.open(STATIC_CACHE).then(function (cache) {
          cache.put(req, copy).catch(function () { /* 무시 */ });
        });
      }
      return res;
    });
  });
}

/* CSS: 캐시 사본을 바로 쓰되 뒤에서 최신본을 받아 캐시를 갱신한다 */
function staleWhileRevalidate(req) {
  return caches.match(req, { ignoreSearch: true }).then(function (hit) {
    var refresh = fetch(req).then(function (res) {
      if (res && res.ok && res.type === "basic") {
        var copy = res.clone();
        caches.open(STATIC_CACHE).then(function (cache) {
          cache.put(req, copy).catch(function () { /* 무시 */ });
        });
      }
      return res;
    }).catch(function () { return null; });
    if (hit) {
      refresh.catch(function () {});
      return hit;
    }
    return refresh.then(function (res) {
      return res || new Response("", { status: 504, statusText: "Offline" });
    });
  });
}

self.addEventListener("fetch", function (event) {
  var req = event.request;
  if (req.method !== "GET") return;

  var url;
  try { url = new URL(req.url); } catch (e) { return; }
  if (url.origin !== self.location.origin) return; /* 외부 요청은 손대지 않는다 */

  if (url.pathname.indexOf("/assets/css/") === 0) {
    event.respondWith(staleWhileRevalidate(req));
    return;
  }
  if (isStaticAsset(url.pathname)) {
    event.respondWith(cacheFirst(req));
    return;
  }
  if (isLiveContent(req, url)) {
    event.respondWith(networkFirst(req, RUNTIME_CACHE));
    return;
  }
  /* 그 밖의 자체 요청(예: /_vercel/*)은 브라우저 기본 동작 */ 
});
