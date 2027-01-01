#!/usr/bin/env python3
"""수동으로만 갱신하던 스냅샷 3종을 refresh-data.yml 한 번의 실행 안에서 함께 갱신한다.

  1) assets/data/btc-history.json      ← tools/build-btc-history.py   (Bitstamp 주봉 + ECB 환율)
  2) assets/data/gold-btc-cycles.json  ← tools/build-gold-btc-cycles.py (위 btc-history.json 을 이어붙임)
  3) assets/data/st-1d/4h/1h.json      ← tools/build-short-term-metrics.py (Binance·Coinbase·Upbit·ETF)

· refresh-data.yml 은 .github/workflows 에 있어 GitHub App(workflows 권한 없음)이 push 로 고칠 수 없다.
  그래서 워크플로가 이미 실행하는 tools/prerender-static.py 가 GitHub Actions 일 때(GITHUB_ACTIONS=true)
  이 스크립트를 부른다. 워크플로의 정식 스텝 사본은 tools/github-workflows/refresh-data.yml 에 있으며,
  그 워크플로를 적용하면 job env BCL_SNAPSHOT_STEPS=1 로 이 훅은 건너뛴다.
· 워크플로의 스텝들처럼 각각 독립: 하나가 실패해도 나머지를 계속 시도하고, 실패한 파일은 기존 사본이 남는다.
· 로컬에서 직접 돌려도 된다: python3 tools/refresh-manual-snapshots.py
"""
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STEPS = [
    ("btc-history.json", ["tools/build-btc-history.py", "assets/data/btc-history.json"]),
    ("gold-btc-cycles.json", ["tools/build-gold-btc-cycles.py"]),
    ("st-1d/4h/1h.json", ["tools/build-short-term-metrics.py"]),
]


def main():
    failed = []
    for name, args in STEPS:
        t0 = time.time()
        print(f"== refresh {name}", flush=True)
        rc = subprocess.run([sys.executable] + args, cwd=ROOT).returncode
        print(f"== {name}: {'ok' if rc == 0 else f'FAILED rc={rc}'} ({time.time() - t0:.0f}s)", flush=True)
        if rc != 0:
            failed.append(name)
    if failed:
        print("snapshot refresh failed (기존 파일 유지):", ", ".join(failed))
        return 1
    print("snapshot refresh done: btc-history, gold-btc-cycles, st-1d/4h/1h")
    return 0


if __name__ == "__main__":
    sys.exit(main())
