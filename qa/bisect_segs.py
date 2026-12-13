#!/usr/bin/env python3
"""Find which slice of an English page wedges the segment parser."""
import sys, os, time, signal
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools", "i18n"))
from segs import segments, strip_lang_switch

rel = sys.argv[1]
text = strip_lang_switch(open(os.path.join(ROOT, rel), encoding="utf-8").read())
print("chars", len(text))
step = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
for i in range(0, len(text), step):
    chunk = text[: i + step]
    class TO(Exception):
        pass
    def handler(s, f):
        raise TO()
    signal.signal(signal.SIGALRM, handler)
    signal.alarm(5)
    t0 = time.time()
    try:
        segments(chunk)
        signal.alarm(0)
        print("ok   %6d  %.2fs" % (i + step, time.time() - t0))
    except TO:
        print("HANG at prefix %d (offset %d-%d)" % (i + step, i, i + step))
        break
