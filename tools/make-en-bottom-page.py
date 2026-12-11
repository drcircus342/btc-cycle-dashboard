#!/usr/bin/env python3
"""Create en/bottom.html from the previous en/index.html (git HEAD) — 2026-12-11.

Same move as the Korean page: the bottom-similarity dashboard keeps its sections,
ids and scripts, and only the head metadata, navigation and hero copy change.
"""
import re
import subprocess

OLD = subprocess.run(["git", "show", "HEAD:en/index.html"], capture_output=True, text=True, check=True).stdout
s = OLD

NAV = """    <nav class="site-nav" id="siteNav" aria-label="Main menu">
      <a href="/en/">Dashboard</a>
      <a href="/en/bottom.html">Bottom</a>
      <a href="/en/peak.html">Peak</a>
      <a href="/en/halving.html">Halving</a>
      <a href="/en/strategies.html">Strategies</a>
      <a href="/en/altcoins.html">Altcoins</a>
      <a href="/en/cashflow.html">Cashflow</a>
      <a href="/en/guides/">Guides</a>
      <a href="/en/about.html">About</a>
      <a href="/contact.html">Contact</a>
    </nav>"""
s = re.sub(r'<nav class="site-nav" id="siteNav".*?</nav>', NAV, s, flags=re.S)

s = s.replace("<title>Bitcoin Bottom Indicators: MDD, Fear &amp; Greed, 200W MA | BT Cycle</title>",
              "<title>Bitcoin Bottom Dashboard: Similarity Score, MDD, Fibonacci | BT Cycle</title>")
s = s.replace('content="Bottom similarity score, drawdown from the ATH, past bear markets and Fibonacci targets on one screen. Eight indicators refreshed every 60 seconds. Free."',
              'content="Bottom similarity score (0-100), drawdown from the ATH, past bear markets overlaid, and Fibonacci targets on one screen. Eight indicators refreshed every 60 seconds. Free, no sign-up."')
s = s.replace('href="https://www.bitcyclelab.com/en/">', 'href="https://www.bitcyclelab.com/en/bottom.html">')
s = s.replace('hreflang="ko" href="https://www.bitcyclelab.com/"', 'hreflang="ko" href="https://www.bitcyclelab.com/bottom.html"')
s = s.replace('hreflang="en" href="https://www.bitcyclelab.com/en/"', 'hreflang="en" href="https://www.bitcyclelab.com/en/bottom.html"')
s = s.replace('hreflang="x-default" href="https://www.bitcyclelab.com/"', 'hreflang="x-default" href="https://www.bitcyclelab.com/"')
s = s.replace('property="og:url" content="https://www.bitcyclelab.com/en/"', 'property="og:url" content="https://www.bitcyclelab.com/en/bottom.html"')
s = s.replace('property="og:title" content="Bitcoin Bottom Indicators: MDD, Fear &amp; Greed, 200W MA | BT Cycle"',
              'property="og:title" content="Bitcoin Bottom Dashboard: Similarity Score, MDD, Fibonacci | BT Cycle"')

s = s.replace('"name": "Bitcoin bottom dashboard",\n      "url": "https://www.bitcyclelab.com/en/",',
              '"name": "Bitcoin bottom dashboard",\n      "url": "https://www.bitcyclelab.com/en/bottom.html",')

s = s.replace('<span class="eyebrow">Bitcoin Cycle Dashboard</span>', '<span class="eyebrow">Bitcoin Bottom Dashboard</span>')
s = s.replace('<h1>Read the Bitcoin <span class="hl">bottom</span> in numbers</h1>',
              '<h1>Read the Bitcoin <span class="hl">bottom</span> in numbers</h1>')
s = s.replace('''      <div class="hero-jump">
        <a class="btn btn-sm btn-primary" href="#bottom-score">See current indicators →</a>
        <a class="btn btn-sm" href="#mdd">Calculate drawdown →</a>
        <a class="btn btn-sm btn-ghost" href="/en/guides/">Read the guides →</a>
        <a class="btn btn-sm btn-ghost" href="#bottom-breakdown">Compare with past lows →</a>
      </div>''', '''      <div class="hero-jump">
        <a class="btn btn-sm btn-primary" href="#bottom-score">See the bottom score →</a>
        <a class="btn btn-sm" href="#bottom-breakdown">Overlay past lows →</a>
        <a class="btn btn-sm" href="#mdd">Calculate drawdown →</a>
        <a class="btn btn-sm btn-ghost" href="/en/#rainbow">Six cycle charts →</a>
      </div>''')

s = s.replace('''        <p>
          Once you have looked at the bottom, the next question is when to sell.''', '''        <p>
          Once you have looked at the bottom, the next question is when to sell.''')
s = s.replace('''<a href="/en/peak.html">peak heat indicators</a>''', '''<a href="/en/peak.html">peak dashboard</a>''')

# footer anchors
s = s.replace('href="/en/#bottom-score"', 'href="/en/bottom.html#bottom-score"')
s = s.replace('href="/en/#bottom-breakdown"', 'href="/en/bottom.html#bottom-breakdown"')
s = s.replace('href="/en/#mdd"', 'href="/en/bottom.html#mdd"')
s = s.replace('href="/en/#fibonacci"', 'href="/en/bottom.html#fibonacci"')
s = s.replace('href="/en/#cycles"', 'href="/en/bottom.html#cycles"')
s = s.replace('<li><a href="/en/peak.html">Peak heat dashboard</a></li>',
              '<li><a href="/en/">Cycle dashboard</a></li>\n          <li><a href="/en/bottom.html">Bottom dashboard</a></li>\n          <li><a href="/en/peak.html">Peak heat dashboard</a></li>')

with open("en/bottom.html", "w", encoding="utf-8") as fh:
    fh.write(s)
print("en/bottom.html written", len(s), "bytes")
