#!/usr/bin/env python3
"""
assets/css/style.css 경량(미니파이) 빌드 — 원본은 tools/css-src/style.css

· 원본(tools/css-src/style.css)을 읽어 주석 제거 + 불필요한 공백 축소만 해서
  assets/css/style.css 로 쓴다. 규칙·선언·선택자 내용은 바꾸지 않는다.
· 문자열·url()·calc() 안의 필요한 공백과 선택자 자손 결합자(공백)는 건드리지 않는다.
  - '{' '}' ';' ',' ':' 뒤, '{' '}' ';' ',' 앞의 공백만 제거
  - '>' '+' '~' 주변, 그리고 토큰 사이의 한 칸 공백은 유지 (calc 연산자·결합자 안전)
  - 함수괄호() 안쪽 앞뒤 공백은 제거
· 안전장치: 마지막 빌드 결과물(assets/css/style.css)의 해시를
  tools/css-src/style.min.sha256 에 기록한다. 그 뒤 assets/css/style.css 가
  손으로 바뀌었다면(해시 불일치) 덮어쓰지 않고 멈춘다. → 그 변경을 원본에 먼저 옮기거나,
  일부러 덮어쓰려면 --force 를 준다.

사용:
  python3 tools/minify-css.py            # 원본 → assets/css/style.css 빌드
  python3 tools/minify-css.py --force    # 해시 검사 무시하고 다시 빌드
  python3 tools/minify-css.py --check    # 쓰지 않고 원본/결과 크기만 확인
"""
import hashlib
import os
import sys

import tinycss2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "tools", "css-src", "style.css")
OUT = os.path.join(ROOT, "assets", "css", "style.css")
HASH = os.path.join(ROOT, "tools", "css-src", "style.min.sha256")

# 공백을 없애도 뜻이 바뀌지 않는 이웃 문자
DROP_AFTER = ("{", "}", ";", ",", ":")
DROP_BEFORE = ("{", "}", ";", ",")


def _is_ws(tok):
    return tok.type == "whitespace"


def _is_comment(tok):
    return tok.type == "comment"


def serialize(tokens):
    """토큰 목록을 최소 공백으로 직렬화한다."""
    out = []
    pending_ws = False
    for tok in tokens:
        if _is_comment(tok):
            # 주석은 공백 하나로 취급(앞뒤에 공백이 있으면 그 공백이 이미 있다)
            pending_ws = True
            continue
        if _is_ws(tok):
            pending_ws = True
            continue
        if tok.type == "function":
            # 함수괄호: 안쪽을 재귀로 직렬화 (앞뒤 공백은 자연히 제거됨)
            text = tok.name + "(" + serialize(tok.arguments) + ")"
        elif tok.type in ("{} block", "[] block", "() block"):
            opening = tok.type[0]
            closing = {"{": "}", "[": "]", "(": ")"}[opening]
            text = opening + serialize(tok.content) + closing
        else:
            text = tok.serialize()

        if pending_ws and out:
            prev = out[-1]
            if prev and prev[-1] not in DROP_AFTER and text[:1] not in DROP_BEFORE:
                out.append(" ")
        pending_ws = False
        out.append(text)
    return "".join(out)


def minify(src):
    tokens = tinycss2.parse_component_value_list(src, skip_comments=False)
    return serialize(tokens).strip()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main(argv):
    check = "--check" in argv
    force = "--force" in argv
    with open(SRC, encoding="utf-8") as fh:
        src = fh.read()
    src_bytes = src.encode("utf-8")
    try:
        import brotli
    except Exception:  # noqa: BLE001
        brotli = None

    result = minify(src)
    out_bytes = result.encode("utf-8")

    print(f"source : {len(src_bytes):,} bytes  (br {len(brotli.compress(src_bytes)):,})" if brotli else f"source : {len(src_bytes):,} bytes")
    print(f"min    : {len(out_bytes):,} bytes  (br {len(brotli.compress(out_bytes)):,})" if brotli else f"min    : {len(out_bytes):,} bytes")

    if check:
        return 0

    cur = None
    if os.path.exists(OUT):
        with open(OUT, "rb") as fh:
            cur = fh.read()
        if cur == out_bytes:
            print("이미 최신입니다:", os.path.relpath(OUT, ROOT))
            with open(HASH, "w", encoding="utf-8") as fh:
                fh.write(sha(out_bytes) + "\n")
            return 0
        prev_hash = None
        if os.path.exists(HASH):
            prev_hash = open(HASH, encoding="utf-8").read().strip()
        if not force and cur == src_bytes:
            pass  # 원본과 같은 상태(아직 미니파이 안 됨) → 첫 빌드
        elif not force and prev_hash and sha(cur) != prev_hash:
            print("중단: assets/css/style.css 가 마지막 빌드 이후 직접 바뀌었습니다.", file=sys.stderr)
            print("  그 변경을 원본 tools/css-src/style.css 에 먼저 옮긴 뒤 다시 실행하세요.", file=sys.stderr)
            print("  (assets/css/style.css 를 일부러 덮어쓰려면 --force)", file=sys.stderr)
            return 2

    with open(OUT, "wb") as fh:
        fh.write(out_bytes)
    with open(HASH, "w", encoding="utf-8") as fh:
        fh.write(sha(out_bytes) + "\n")
    print("wrote", os.path.relpath(OUT, ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
