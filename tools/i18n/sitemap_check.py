import xml.etree.ElementTree as ET
import os
import sys

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sitemap.xml")
try:
    tree = ET.parse(path)
    root = tree.getroot()
    urls = root.findall("{http://www.sitemaps.org/schemas/sitemap/0.9}url")
    locs = [u.find("{http://www.sitemaps.org/schemas/sitemap/0.9}loc").text for u in urls]
    dup = len(locs) - len(set(locs))
    print("XML OK · urls=%d · duplicates=%d" % (len(urls), dup))
    for u in urls:
        loc = u.find("{http://www.sitemaps.org/schemas/sitemap/0.9}loc").text
        alts = u.findall("{http://www.w3.org/1999/xhtml}link")
        if any("/de/" in a.get("href") for a in alts) and "/de/" not in loc:
            pass
    de = [l for l in locs if "/de/" in l]
    ja = [l for l in locs if "/ja/" in l]
    print("de urls", len(de), "ja urls", len(ja))
except Exception as e:
    print("XML ERROR:", e)
    sys.exit(1)
