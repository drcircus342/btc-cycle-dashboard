#!/usr/bin/env python3
"""Run segments() on a page under faulthandler timeout to locate the stuck frame."""
import faulthandler, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools", "i18n"))
from segs import segments, strip_lang_switch

rel = sys.argv[1]
text = strip_lang_switch(open(os.path.join(ROOT, rel), encoding="utf-8").read())
faulthandler.dump_traceback_later(8, exit=True)
t0 = time.time()
segs = segments(text)
faulthandler.cancel_dump_traceback_later()
print(len(segs), "segments in %.2fs" % (time.time() - t0))
