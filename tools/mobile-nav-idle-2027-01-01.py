#!/usr/bin/env python3
"""mobile-nav.js 를 첫 렌더링 경로(DOMContentLoaded 이전 defer 실행)에서 빼고
window.load 이후 유휴 시간에 불러오도록 모든 HTML 페이지를 바꾼다 (idempotent).

바꾸기 전: <script src="/assets/js/mobile-nav.js?v=20261229a" defer></script>
바꾼 뒤  : 인라인 로더 — window.load → requestIdleCallback(timeout 1200ms) → 스크립트 삽입
           (requestIdleCallback 이 없으면 setTimeout 200ms 폴백)

· mobile-nav.js 는 하단 탭 바 DOM 을 만들고 서비스워커를 등록한다. 둘 다 첫 화면에 필요 없으므로
  유휴 시간으로 미루면 FCP·DCL 이 빨라진다.
· 하단 바가 차지할 자리(body padding-bottom)는 CSS 에서 이미 잡고 있어 레이아웃이 밀리지 않는다.
· 새 페이지 생성 스크립트(tools/build-pulse-i18n.py)도 같은 로더를 쓰도록 함께 고쳤다.

사용: python3 tools/mobile-nav-idle-2027-01-01.py
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {"qa", "tools", ".git", "node_modules"}

OLD = '<script src="/assets/js/mobile-nav.js?v=20261229a" defer></script>'
LOADER = (
    '<script>(function(){function g(){var s=document.createElement("script");'
    's.src="/assets/js/mobile-nav.js?v=20270101a";s.async=true;document.body.appendChild(s)}'
    'function i(){if(window.requestIdleCallback)window.requestIdleCallback(g,{timeout:1200});'
    'else setTimeout(g,200)}'
    'if(document.readyState==="complete")i();else window.addEventListener("load",i,{once:true})})();</script>'
)


def main():
    changed = 0
    already = 0
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in sorted(filenames):
            if not fn.endswith(".html"):
                continue
            path = os.path.join(dirpath, fn)
            with open(path, encoding="utf-8") as fh:
                s = fh.read()
            n = s.count(OLD)
            if n == 0:
                if "mobile-nav.js?v=20270101a" in s:
                    already += 1
                continue
            s = s.replace(OLD, LOADER)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(s)
            changed += 1
            print("patched", os.path.relpath(path, ROOT), n)
    print("changed files:", changed, "| already:", already)


if __name__ == "__main__":
    main()
