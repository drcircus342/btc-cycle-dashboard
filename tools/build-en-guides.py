#!/usr/bin/env python3
"""Build the English guide hub and the five translated guides under en/guides/.

The English pages share the header, footer and <head> block below so that the
GTM tag, the site-verification metas, the AdSense account meta, the canonical
URL and the ko/en hreflang pairs stay identical across every page. Run it after
editing the body copy here:

    python3 tools/build-en-guides.py

Ad slots: AdSense has not approved the site yet, so the English guides carry no
empty ad placeholder at all (the stylesheet hides the remaining .ad-slot boxes
on the Korean pages until approval).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import en_guides  # noqa: E402  (tools/en_guides: the translated guides)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DST = os.path.join(ROOT, "en", "guides")

SITE = "https://www.bitcyclelab.com"

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-583KMQKX"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-adsense-account" content="ca-pub-5269886012356494">
<meta name="google-site-verification" content="JKORv9r5mbYk0DsGjeopg1cc8YV_ilF0mCA6feWlz6Q" />
<meta name="naver-site-verification" content="15ef0366ad24c88346e36aec59587d436caeef8c" />
<title>%%TITLE%%</title>
<meta name="description" content="%%DESC%%">
<meta name="author" content="Chiyong Kim | BitCycleLab">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="%%URL%%">
<link rel="alternate" hreflang="ko" href="%%KO_URL%%">
<link rel="alternate" hreflang="en" href="%%URL%%">
<link rel="alternate" hreflang="x-default" href="%%KO_URL%%">
<meta property="og:type" content="article">
<meta property="og:site_name" content="BT Cycle">
<meta property="og:title" content="%%OG_TITLE%%">
<meta property="og:description" content="%%DESC%%">
<meta property="og:url" content="%%URL%%">
<meta property="og:image" content="https://www.bitcyclelab.com/assets/img/og-cover.png">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%%OG_TITLE%%">
<meta name="twitter:description" content="%%DESC%%">
<meta name="twitter:image" content="https://www.bitcyclelab.com/assets/img/og-cover.png">
<meta name="theme-color" content="#080b12">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/img/favicon.svg">
<link rel="stylesheet" href="/assets/css/style.css">
<script type="application/ld+json">
%%LD_JSON%%
</script>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/en/"><span class="brand-mark" aria-hidden="true">₿</span>BT Cycle <span class="brand-sub">BTCYCLE</span></a>
    <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="siteNav">☰</button>
    <nav class="site-nav" id="siteNav" aria-label="Main menu">
      <a href="/en/">Dashboard</a>
      <a href="/en/halving.html">Halving</a>
      <a href="/en/altcoins.html">Altcoins</a>
      <a href="/en/peak.html">Peak</a>
      <a href="/en/cashflow.html">Cashflow</a>
      <a href="/en/strategies.html">Strategies</a>
      <a href="/en/guides/" aria-current="page">Guides</a>
      <a href="/en/about.html">About</a>
      <a href="/contact.html">Contact</a>
    </nav>
    <div class="lang-switch" aria-label="Language">
      <a href="%%KO_PATH%%" hreflang="ko" lang="ko" aria-label="한국어 버전">KR</a>
    </div>
  </div>
</header>
"""

FOOTER = """
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="brand" href="/en/">
          <span class="brand-mark" aria-hidden="true">₿</span>
          BT Cycle <span class="brand-sub">BTCYCLE</span>
        </a>
        <p>Free tools and guides for reading the Bitcoin cycle in numbers. Not a buy signal — a calculator so you can decide for yourself.</p>
      </div>
      <div class="footer-col">
        <h4>Tools</h4>
        <ul>
          <li><a href="/en/peak.html">Peak dashboard</a></li>
          <li><a href="/en/cashflow.html">Cashflow calculator</a></li>
          <li><a href="/en/strategies.html">Strategies &amp; backtest</a></li>
          <li><a href="/en/halving.html">Halving &amp; cycle</a></li>
          <li><a href="/en/altcoins.html">Altcoin top 30</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Guides</h4>
        <ul>
          <li><a href="/en/guides/">All guides</a></li>
          <li><a href="/en/guides/bitcoin-mdd-bear-market.html">Drawdown &amp; bear markets</a></li>
          <li><a href="/en/guides/200-week-moving-average.html">200-week moving average</a></li>
          <li><a href="/en/guides/fibonacci-retracement.html">Fibonacci retracement</a></li>
          <li><a href="/en/guides/halving-cycle-timing.html">Halving cycle timing</a></li>
          <li><a href="/en/guides/profit-taking-playbook.html">Staged profit taking</a></li>
        </ul>
      </div>
    </div>
    <p class="footer-disclaimer">
      For information only; not investment advice. Prices may be delayed or inaccurate.
      © <span data-year>2026</span> BT Cycle. All rights reserved.
    </p>
    <div class="footer-bottom">
      <span>Operator: Kim Chiyong · Data: CoinGecko, alternative.me, mempool.space, Coinbase</span>
      <span><a href="/en/privacy.html">Privacy</a> · <a href="/en/privacy.html#terms">Terms</a> · <a href="/en/about.html">About</a></span>
    </div>
  </div>
</footer>
<script src="../assets/js/common.js" defer></script>
<script src="/assets/js/analytics.js" defer></script>
</body>
</html>
"""


def ld_json(url, og_title, desc):
    """Article (or CollectionPage for the hub) plus the Home → Guides → page trail."""
    import json
    title = og_title.replace("&amp;", "&")
    plain = desc.replace("&amp;", "&")
    is_hub = url.endswith("/en/guides/")
    crumbs = [
        {"@type": "ListItem", "position": 1, "name": "BT Cycle", "item": f"{SITE}/en/"},
        {"@type": "ListItem", "position": 2, "name": "Guides", "item": f"{SITE}/en/guides/"},
    ]
    if is_hub:
        main = {"@type": "CollectionPage", "name": title, "url": url, "inLanguage": "en",
                "description": plain}
    else:
        crumbs.append({"@type": "ListItem", "position": 3, "name": title, "item": url})
        main = {
            "@type": "Article", "headline": title, "description": plain, "inLanguage": "en",
            "datePublished": "2026-12-09", "dateModified": "2026-12-09",
            "author": {"@type": "Person", "name": "Chiyong Kim", "url": f"{SITE}/en/about.html",
                       "jobTitle": "BitCycleLab operator"},
            "publisher": {"@type": "Organization", "name": "BT Cycle"},
            "mainEntityOfPage": url,
        }
    main["isPartOf"] = {"@type": "WebSite", "@id": f"{SITE}/en/#website",
                        "name": "BT Cycle", "url": f"{SITE}/en/"}
    graph = {
        "@context": "https://schema.org",
        "@graph": [main, {"@type": "BreadcrumbList", "@id": url + "#breadcrumb",
                           "itemListElement": crumbs}],
    }
    return json.dumps(graph, ensure_ascii=False, indent=2)


def page(slug, ko_slug, title, og_title, desc, body):
    if slug == "index.html":
        url = f"{SITE}/en/guides/"
        ko_url = f"{SITE}/guides/"
    else:
        url = f"{SITE}/en/guides/{slug}"
        ko_url = f"{SITE}/guides/{ko_slug}"
    head = HEAD
    for key, val in (
        ("%%TITLE%%", title),
        ("%%OG_TITLE%%", og_title),
        ("%%DESC%%", desc),
        ("%%URL%%", url),
        ("%%KO_URL%%", ko_url),
        ("%%KO_PATH%%", "/guides/" + ("" if ko_slug == "index.html" else ko_slug)),
        ("%%LD_JSON%%", ld_json(url, og_title, desc)),
    ):
        head = head.replace(key, val)
    return head + body + FOOTER


# ---------------------------------------------------------------- 01 MDD
MDD = """
<main id="main">
  <div class="wrap">
    <div class="article-layout">
      <article>
        <header class="article-header">
          <span class="badge badge-btc">Cycle analysis</span>
          <h1>Bitcoin MDD — drawdown from the high, and what recovery takes</h1>
          <div class="article-meta">
            <span><a class="article-author" href="/en/about.html">Chiyong Kim | BitCycleLab</a></span><span>·</span>
            <time datetime="2026-12-09">9 December 2026</time><span>·</span>
            <span>About 9 minutes</span>
          </div>
        </header>

        <div class="article-body">
          <p>
            Bitcoin's MDD (maximum drawdown) is <strong>how far price fell from the previous high to the lowest
            point afterwards</strong>, expressed as a percentage. A fall from $100,000 to $30,000 is a -70% drawdown,
            and getting back to the old high from there takes a +233% move. This guide sets out the drawdown formula
            and the recovery maths first, then lines up every past bear market on the same basis so you can see what
            this cycle shares with history and where it differs — a bear market drawdown comparison from 2011 to 2026
            in one table.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/#mdd">Open the MDD calculator →</a>
            <a class="btn btn-sm btn-ghost" href="/en/#cycles">See the bear-market table →</a>
          </div>

          <h2 id="definition">1. How MDD is calculated</h2>
          <p>
            MDD is the <strong>decline from the previous high to the lowest price after it</strong>. The formula is short.
          </p>
          <blockquote>
            <p>MDD (%) = (low ÷ high − 1) × 100</p>
          </blockquote>
          <p>
            With a high of $100,000 and a low of $30,000, (30,000 ÷ 100,000 − 1) × 100 = <strong>-70%</strong>.
            A day that falls 5% and a -70% MDD are different things entirely: the first is one day's move,
            the second is <em>the worst loss suffered by anyone who bought the top</em>.
          </p>
          <p>
            One caveat matters. An MDD is only final <strong>once the low is confirmed</strong>. The -62% you can
            calculate today is the drawdown so far; a lower price next week turns it into -68% or -75%.
            That is why the dashboard on this site recalculates the current-cycle row live instead of printing a
            fixed number.
          </p>

          <h2 id="history">2. Every Bitcoin bear market, on one basis</h2>
          <p>
            The major declines, measured from intraday high to intraday low, look like this. Figures differ slightly
            between exchanges and data providers; the widely quoted representative values are used here.
          </p>

          <div class="table-wrap">
            <table class="data">
              <caption class="visually-hidden">High, low, maximum drawdown and duration of past Bitcoin bear markets</caption>
              <thead>
                <tr><th scope="col">Cycle</th><th scope="col">High</th><th scope="col">Low</th><th scope="col">MDD</th><th scope="col">High → low</th></tr>
              </thead>
              <tbody>
                <tr><td>2011</td><td>$32</td><td>$2.05</td><td>-93.6%</td><td>About 160 days</td></tr>
                <tr><td>2013–2015</td><td>$1,163</td><td>$152</td><td>-86.9%</td><td>406 days</td></tr>
                <tr><td>2017–2018</td><td>$19,783</td><td>$3,122</td><td>-84.2%</td><td>363 days</td></tr>
                <tr><td>2021–2022</td><td>$69,000</td><td>$15,476</td><td>-77.6%</td><td>376 days</td></tr>
                <tr><td>2025–now</td><td>$126,080</td><td>$46,159 (so far)</td><td>-63.4% (so far)</td><td>428 days (so far)</td></tr>
              </tbody>
            </table>
            <div class="table-note">Intraday high and low. On daily closes the drawdown is 1–3 percentage points smaller.</div>
          </div>

          <p>Three patterns stand out.</p>
          <ul>
            <li><strong>Each drawdown was shallower than the last.</strong> -94% → -87% → -84% → -78%. As market cap grew and the holder base widened, the share of the market that can collapse at once fell.</li>
            <li><strong>The duration barely changed.</strong> All three major declines since 2013 bottomed 360–410 days after the high.</li>
            <li><strong>Recovery took longer.</strong> Getting back to the old high took about 1,177 days after the 2015 low, 1,080 days after 2018 and 847 days after 2022. Bottoming and recovering are separate problems.</li>
          </ul>

          <h2 id="why-shallow">3. Why the drawdowns keep getting shallower</h2>
          <p>
            The first reason is <strong>market size</strong>. Bitcoin's market cap was a few billion dollars in 2014;
            today it trades near a trillion. The same percentage of money leaving moves price far less.
          </p>
          <p>
            The second is <strong>who holds it</strong>. Until the 2017 cycle the market was mostly retail. Now
            exchange-traded funds, institutions and pension money make up part of the base, and they trim position
            sizes rather than dumping everything in a panic. That smooths the decline — and also dampens the rebound.
          </p>
          <p>
            The third is <strong>leverage</strong>. As futures and options grew, crashes became shorter and deeper but
            also liquidated and reversed faster. The 21 November 2026 sell-off pushed price down nearly $10,000
            within a day, then closed far above the low.
          </p>

          <div class="callout callout-accent">
            <h3>The story of this cycle: shallower, but longer</h3>
            <p>
              From the 6 October 2025 high ($126,080) to the 21 November 2026 low ($55,149) took <strong>411 days</strong>
              — longer than the 406 days of 2013–2015, and the <strong>longest decline on record</strong>.
              The drawdown at that point was -56.3%, shallower than the -87%, -84% and -78% of the three earlier cycles.
              This has been less a fast collapse than a long, grinding decline. Through December price fell further into
              the $46,000s, extending the drawdown to about -63%.
            </p>
          </div>

          <h2 id="how-to-use">4. Three ways to use MDD when judging a bottom</h2>
          <h3>① Look at the absolute drawdown</h3>
          <p>
            Past lows mostly formed between -75% and -87%. On that yardstick, -60% is "a long way down but not yet
            in the historical bottom zone". If drawdowns themselves are structurally getting shallower, this benchmark
            grows more conservative every cycle.
          </p>
          <h3>② Compare with the previous cycle</h3>
          <p>
            Ask what share of the last bear market's decline has been delivered. This cycle's -63.4% is about 82% of
            the 2021–2022 drawdown (-77.6%) and about 75% of 2017–2018 (-84.2%). Some investors treat the 80–90% mark
            as a reference signal.
          </p>
          <h3>③ Add the time axis</h3>
          <p>
            Depth alone says "not deep enough yet". Depth plus time says something different: past 400 days from the
            high is the far edge of the window in which past lows formed. <strong>Shallow in price but long in
            time</strong> is a combination no earlier cycle produced clearly, which makes "this time is the same as
            last time" the most dangerous assumption available.
          </p>

          <h2 id="limits">5. What MDD cannot do</h2>
          <ul>
            <li><strong>It keeps changing until the low is in.</strong> Do not treat today's number as a verdict on the bottom.</li>
            <li><strong>The reference high changes the answer.</strong> Intraday versus close, and one exchange versus another, move MDD by several percentage points.</li>
            <li><strong>It contains no future.</strong> MDD measures the depth of the past; it says nothing about where the next low will be.</li>
            <li><strong>It does not transfer.</strong> Applying Bitcoin's cycle pattern to altcoins or single stocks produces errors.</li>
          </ul>

          <h2 id="checklist">6. So what do you check now</h2>
          <p>
            MDD is one lens. It is far safer to look at what the <a href="/en/guides/200-week-moving-average.html">200-week
            moving average</a>, MVRV Z-Score, the Fear &amp; Greed Index and the mining indicators say at the same
            moment. The dashboard's <a href="/en/#bottom-score">bottom similarity score</a> puts those indicators on
            one screen with the current reading and a place to note your own.
          </p>
          <p>
            Finally, please do not use the table above as a bottom forecast. Past drawdowns give a <strong>reference
            range</strong>, not a stopping point. Decide your staged buying, cash weight and loss tolerance first, then
            use indicators as a supporting check.
          </p>

          <div class="disclaimer-box">
            <strong>Important</strong> — This article is analysis for information only, not a recommendation to buy or
            sell any asset. Figures are drawn from public sources and may differ from live prices. Crypto assets can
            lose their entire value; every decision and its consequences are yours.
          </div>
        </div>

        <div class="related">
          <h2>Read next</h2>
          <div class="related-list">
            <a class="related-item" href="/en/guides/fibonacci-retracement.html"><span>GUIDE 03</span><strong>Fibonacci retracement: sizing a rebound with 0.382 and 0.618</strong></a>
            <a class="related-item" href="/en/guides/halving-cycle-timing.html"><span>GUIDE 04</span><strong>How many months from a halving to the cycle peak?</strong></a>
            <a class="related-item" href="/en/#mdd"><span>TOOL</span><strong>Run your own scenario in the MDD calculator</strong></a>
          </div>
        </div>
      </article>

      <aside>
        <nav class="toc" aria-label="Contents">
          <h4>Contents</h4>
          <ul>
            <li><a href="#definition">1. How MDD is calculated</a></li>
            <li><a href="#history">2. Past bear markets</a></li>
            <li><a href="#why-shallow">3. Why drawdowns shrink</a></li>
            <li><a href="#how-to-use">4. Using MDD</a></li>
            <li><a href="#limits">5. Limits</a></li>
            <li><a href="#checklist">6. What to check now</a></li>
          </ul>
        </nav>
        <div class="cta-box">
          <strong>Run it with your own numbers</strong>
          <p class="small muted mt-1 mb-0">Enter a high and the current price to get the drawdown and the gain needed to recover.</p>
          <p class="mt-1 mb-0"><a href="/en/#mdd">Open the MDD calculator →</a></p>
        </div>
      </aside>
    </div>
  </div>
</main>
"""

# ---------------------------------------------------------------- 02 200W MA
MA200 = """
<main id="main">
  <div class="wrap">
    <div class="article-layout">
      <article>
        <header class="article-header">
          <span class="badge badge-btc">Technical analysis</span>
          <h1>The Bitcoin 200-week moving average, read properly</h1>
          <div class="article-meta">
            <span><a class="article-author" href="/en/about.html">Chiyong Kim | BitCycleLab</a></span><span>·</span>
            <time datetime="2026-12-09">9 December 2026</time><span>·</span>
            <span>About 9 minutes</span>
          </div>
        </header>

        <div class="article-body">
          <p>
            Bitcoin's 200-week moving average is the average of <strong>200 weekly closes</strong> — a very slow trend
            line covering about 3.8 years of price. Switch a chart to the weekly timeframe and set the moving average
            to 200 and it appears. Interpreting it is the hard part. The line attracts the phrase "the best buying zone
            in Bitcoin's history", yet in the actual data price has gone below it many times, sometimes for a long
            while, sometimes by a wide margin. This guide separates the judgements the line supports from the ones
            it does not.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/#bottom-score">See the current 200-week multiple →</a>
            <a class="btn btn-sm btn-ghost" href="/en/#mdd">Open the MDD calculator →</a>
          </div>

          <h2 id="what">1. What the line actually averages</h2>
          <p>
            A 200-week moving average is the simple average of the last 200 weekly closes: 1,400 days, or about three
            years and ten months. That is close to one halving cycle, which is why the line strips out short-term noise
            and shows the centre of the whole cycle. As of December 2026 it is rising slowly from just under $70,000.
          </p>
          <p>The calculation is plain.</p>
          <blockquote>
            <p>200-week MA = sum of the last 200 weekly closes ÷ 200</p>
          </blockquote>
          <p>
            One property matters more than the rest: <strong>each new week adds this week's close and drops the close
            from 200 weeks ago.</strong> The value dropping out today is from early 2023, in the low $20,000s. If this
            week's close is higher than that, the average rises automatically. Because Bitcoin has traded far above
            those levels for years, the line has essentially not fallen for a single week since 2020.
          </p>
          <div class="callout">
            <h3>The trap that creates</h3>
            <p>
              A rising line means <strong>price can fall below it while going nowhere sideways.</strong> "Buy when
              price touches the line" can trigger while price is flat, purely because the line climbed into it. Half
              the reason the line looks like support is this mechanical drift.
            </p>
          </div>

          <h2 id="history">2. Every past break below the line</h2>
          <p>
            On weekly closes, roughly 9% of all weeks have closed below the 200-week average, and those weeks group
            into a handful of short episodes.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Periods when Bitcoin traded below its 200-week moving average</caption>
              <thead>
                <tr><th scope="col">Period</th><th scope="col">Duration</th><th scope="col">Deepest break</th><th scope="col">Outcome</th></tr>
              </thead>
              <tbody>
                <tr><td>2015</td><td>Two spells of 2–3 weeks</td><td>Within -2%</td><td>End of the bear market, then higher</td></tr>
                <tr><td>December 2018</td><td>A touch, essentially</td><td>Level with the line</td><td>Bottom passed, rebound without a break</td></tr>
                <tr><td>March 2020</td><td>1 week</td><td>Around -3%</td><td>COVID crash, recovered in weeks</td></tr>
                <tr><td>June–July 2022</td><td>About 6 weeks</td><td>-20% range</td><td>Prelude to further decline</td></tr>
                <tr><td>August 2022 – March 2023</td><td>About 30 weeks</td><td>More than -30%</td><td>Longest and deepest break on record</td></tr>
                <tr><td>Second half of 2023</td><td>Three spells of 2–6 weeks</td><td>Within -7%</td><td>Repeated short breaks</td></tr>
                <tr><td>2026</td><td>Several times</td><td>Double digits below at the November low</td><td>Ongoing</td></tr>
              </tbody>
            </table>
            <div class="table-note">Weekly closes. The line's level and the size of each break vary slightly by exchange.</div>
          </div>
          <p>Three things follow from this table.</p>
          <ul>
            <li><strong>The line does not guarantee a bottom.</strong> From August 2022 to March 2023 price stayed below it for 30 weeks and the deepest break exceeded 30%. Anyone who bought there "because it's the line" had months of drawdown ahead.</li>
            <li><strong>Short breaks are routine.</strong> The 2015, 2020 and 2023 breaks mostly ended within weeks. The problem is that there is no way to tell a short break from a long one in advance.</li>
            <li><strong>The 2018 low is quoted as the textbook support case, but it was really a narrow bounce after a touch.</strong> One example became a rule, and "the 200-week MA never breaks" became a belief.</li>
          </ul>

          <h2 id="why">3. Why the line became famous</h2>
          <p>
            Simply because it <strong>worked in hindsight</strong>. Buying below the line and waiting a year mostly
            ended with a higher price, and some analyses put the median gain near double. That statistic, though, is not
            built from independent events: it counts weekly closes that overlap by days. What is genuinely tested is a
            handful of break episodes across three distinct periods.
          </p>
          <h3 id="mayer">The Mayer Multiple is not the same line</h3>
          <p>
            Two things get confused with the 200-week average. The <strong>Mayer Multiple</strong> is price divided by
            the <em>200-day</em> moving average — ten times faster than the 200-week line. It swings far more: readings
            above 2.4× have marked overheated phases and readings below 0.8× the undervalued zone used on this site's
            dashboard, which is why it works as a quick overheat gauge while the 200-week line sets the four-year
            context.
          </p>
          <p>
            A <strong>200-week heatmap</strong> keeps the same data and colours every week by how far price sits above or
            below the line. Instead of reading a chart, you see the depth and length of each break at a glance — which is
            exactly the point of the table above: several short breaks within a few percent, and one long one more than
            30% deep.
          </p>

          <p>
            The line also only makes sense on a <em>logarithmic</em> scale. Bitcoin rose more than a hundredfold in
            fifteen years, so on a linear chart the recent range is squashed and the distance between price and line is
            distorted. On a log chart the gap between price and line holds a similar ratio in each cycle. That ratio is
            the <strong>200-week multiple</strong>, and comparing how high it reached at each cycle peak is one way to
            read overheating.
          </p>

          <h2 id="how-to-use">4. How to use it in practice</h2>
          <h3>① Treat it as a marker of a zone, not a buy signal</h3>
          <p>
            Being below the line does not mean "cheap". It means "in a historically rare zone" — and that zone can last
            30 weeks. Plan staged buying on that assumption.
          </p>
          <h3>② Record the depth and the duration together</h3>
          <p>
            -5% below the line for two weeks and -30% for thirty weeks are different situations. If
            <a href="/en/guides/bitcoin-mdd-bear-market.html">MDD</a> measures the depth of a decline, the distance from
            the 200-week line measures how unusual that decline is relative to its long-run average.
          </p>
          <h3>③ Separate spot from leverage</h3>
          <p>
            Using the line as a reason to take leveraged positions is risky. In a 2022-style break, liquidation arrives
            first and recovery later. Spot accumulation and a leveraged entry can use the same signal and end with
            opposite results.
          </p>

          <h2 id="limits">5. Limits and cautions</h2>
          <ul>
            <li><strong>The sample is about five observations.</strong> Bitcoin is fifteen years old; this line has seen roughly three bear markets.</li>
            <li><strong>Definitions differ.</strong> Which exchange's close and which weekly cut-off you use shifts the line by a few percent.</li>
            <li><strong>It is a lagging indicator.</strong> A four-year average reflects what has already happened and does not call turns.</li>
            <li><strong>The line creates the condition itself.</strong> A sideways market can produce a break, so "price fell through" may be the wrong description.</li>
            <li><strong>It does not transfer to other assets.</strong> The statistic comes from the early price structure of a growth asset.</li>
          </ul>

          <h2 id="checklist">6. What to check in this cycle</h2>
          <p>
            After the October 2025 high ($126,080), price closed below the 200-week line several times, and the December
            2026 low ($46,159) was more than 30% below it. Once again the line did not hold as support. Four things are
            worth checking now: ① the current gap between price and the line (%), ② how many weeks have been spent below
            it, ③ whether the line itself is still rising, and ④ whether
            <a href="/en/guides/bitcoin-mdd-bear-market.html">drawdown</a> and the fear gauge point the same way.
          </p>
          <p>
            The conclusion is simple. The 200-week moving average <strong>measures how far the market has stretched from
            its average</strong>; it does not locate the bottom. Holding that distinction is most of using it safely.
          </p>

          <div class="disclaimer-box">
            <strong>Important</strong> — This article is analysis for information only, not a recommendation to buy or
            sell any asset. Moving averages and break depths differ by exchange and data provider, and the figures here
            are reference values compiled from public sources. Crypto assets can lose their entire value; every decision
            is yours.
          </div>
        </div>

        <div class="related">
          <h2>Read next</h2>
          <div class="related-list">
            <a class="related-item" href="/en/guides/bitcoin-mdd-bear-market.html"><span>GUIDE 01</span><strong>Bitcoin MDD — drawdown from the high and what recovery takes</strong></a>
            <a class="related-item" href="/en/guides/fibonacci-retracement.html"><span>GUIDE 03</span><strong>Fibonacci retracement: sizing a rebound with 0.382 and 0.618</strong></a>
            <a class="related-item" href="/en/#mdd"><span>TOOL</span><strong>Calculate your own drawdown scenario</strong></a>
          </div>
        </div>
      </article>

      <aside>
        <nav class="toc" aria-label="Contents">
          <h4>Contents</h4>
          <ul>
            <li><a href="#what">1. What it averages</a></li>
            <li><a href="#history">2. Past breaks</a></li>
            <li><a href="#why">3. Why it is famous</a></li>
            <li><a href="#how-to-use">4. Using it</a></li>
            <li><a href="#limits">5. Limits</a></li>
            <li><a href="#checklist">6. What to check now</a></li>
          </ul>
        </nav>
        <div class="cta-box">
          <strong>Read it with drawdown</strong>
          <p class="small muted mt-1 mb-0">Distance from the moving average and distance from the high tell you different things.</p>
          <p class="mt-1 mb-0"><a href="/en/#cycles">Compare past bear markets →</a></p>
        </div>
      </aside>
    </div>
  </div>
</main>
"""

# ---------------------------------------------------------------- 03 Fibonacci
FIB = """
<main id="main">
  <div class="wrap">
    <div class="article-layout">
      <article>
        <header class="article-header">
          <span class="badge badge-btc">Technical analysis</span>
          <h1>How to use the Fibonacci retracement calculator</h1>
          <div class="article-meta">
            <span><a class="article-author" href="/en/about.html">Chiyong Kim | BitCycleLab</a></span><span>·</span>
            <time datetime="2026-12-09">9 December 2026</time><span>·</span>
            <span>About 8 minutes</span>
          </div>
        </header>

        <div class="article-body">
          <p>
            Fibonacci retracement divides the fall between a high and a low by <strong>0.236, 0.382, 0.5, 0.618 and
            0.786</strong> to produce rebound targets and support levels. The arithmetic —
            <span class="mono">low + (high − low) × ratio</span> — is simple enough for a school pupil. The hard part is
            <strong>where you draw the lines</strong>. This guide covers the formula, a worked example with real Bitcoin
            numbers, and how far the tool can be trusted.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/#fibonacci">Open the Fibonacci calculator →</a>
            <a class="btn btn-sm btn-ghost" href="/en/guides/bitcoin-mdd-bear-market.html">Check the low with MDD →</a>
          </div>

          <h2 id="origin">1. From the sequence to retracement</h2>
          <p>
            1, 1, 2, 3, 5, 8, 13, 21, 34… — each number is the sum of the two before it. The ratio of neighbouring terms
            converges on 1.618 (the golden ratio), and of terms two apart on 0.618. Technical analysis's "Fibonacci
            retracement" began with the observation that a proportion found in nature also shows up in prices people set.
          </p>
          <p>Five ratios do most of the work.</p>
          <ul>
            <li><strong>0.236</strong> — a shallow pullback; a pause in a strong trend</li>
            <li><strong>0.382</strong> — a normal correction; less than half the move given back</li>
            <li><strong>0.5</strong> — exactly half; not a Fibonacci number, but conventionally used with them</li>
            <li><strong>0.618</strong> — the golden ratio; the most quoted rebound and support zone</li>
            <li><strong>0.786</strong> — a deep correction; the zone where a trend change is suspected</li>
          </ul>

          <h2 id="formula">2. The formula is two lines</h2>
          <p>For a <strong>rebound target</strong> after a decline, measure upward from the low.</p>
          <blockquote>
            <p>Rebound target = low + (high − low) × ratio</p>
          </blockquote>
          <p>For <strong>support</strong> in a decline, measure downward from the high.</p>
          <blockquote>
            <p>Support = high − (high − low) × ratio</p>
          </blockquote>
          <p>
            The key is that (high − low) — <strong>the width of the move</strong> — is the same in both. Because the same
            width is multiplied by different ratios, the 0.382 rebound level and the 0.618 support level often land on
            the same price from opposite directions.
          </p>

          <h2 id="example">3. Worked with real Bitcoin numbers</h2>
          <p>
            Take the October 2025 high of <strong>$126,080</strong> and the low confirmed in December 2026 of
            <strong>$46,159</strong>. The width of the move is 126,080 − 46,159 = <strong>$79,921</strong>.
          </p>

          <div class="table-wrap">
            <table class="data">
              <caption class="visually-hidden">Fibonacci levels for a high of $126,080 and a low of $46,159</caption>
              <thead>
                <tr><th scope="col">Ratio</th><th scope="col">Rebound target (from the low)</th><th scope="col">Support (from the high)</th><th scope="col">Meaning</th></tr>
              </thead>
              <tbody>
                <tr><td>0.236</td><td>$65,020</td><td>$107,219</td><td>Shallow retracement</td></tr>
                <tr><td>0.382</td><td>$76,689</td><td>$95,550</td><td>First target</td></tr>
                <tr><td>0.5</td><td>$86,120</td><td>$86,120</td><td>Midpoint (the crossover)</td></tr>
                <tr><td><strong>0.618</strong></td><td><strong>$95,550</strong></td><td><strong>$76,689</strong></td><td><strong>Golden zone</strong></td></tr>
                <tr><td>0.786</td><td>$108,977</td><td>$63,102</td><td>Deep retracement</td></tr>
              </tbody>
            </table>
            <div class="table-note">Example calculated on 9 December 2026. The calculators convert to KRW at the live rate.</div>
          </div>

          <p>
            The table shows a neat property: <strong>the 0.382 rebound level ($76,689) and the 0.618 support level are the
            same price</strong>. That is arithmetically inevitable (1 − 0.618 = 0.382). It is why people speak of the
            "0.382–0.618 zone", and why price often decides direction inside it.
          </p>
          <p>
            With price at $47,184, reaching the 0.236 target takes about +38%, the 0.382 about +63% and the 0.618 about
            +103%. On paper that looks attractive; there is no guarantee any of them is reached. Fibonacci levels are
            <strong>candidate points, not forecasts</strong>.
          </p>

          <h2 id="why-618">4. Why 0.618 gets all the attention</h2>
          <p>
            First, <strong>self-fulfilment</strong>. Many traders run the same calculation and place orders at the same
            place, so buying and selling really does cluster there. Price sometimes responds because the indicator is
            watched, not because the indicator is right.
          </p>
          <p>
            Second, <strong>the risk maths is convenient</strong>. A rebound to 0.618 has retraced close to two thirds of
            the decline, which counts as a meaningful rally even in a downtrend. Taking some profit there and leaving the
            rest to the trend is a widely used pattern.
          </p>
          <p>
            Third, <strong>it overlaps easily</strong>. A 0.618 level that coincides with previous resistance, the 200-day
            moving average or a round number ($100,000, say) is more credible. In practice, look for
            <strong>several reasons landing on one price</strong> rather than one line.
          </p>

          <h2 id="how-to-use">5. The order to do it in</h2>
          <ol>
            <li><strong>Pick a meaningful high and low.</strong> Any random high just adds lines. Use cycle highs and lows, or the clear start and end of a move.</li>
            <li><strong>Watch only 0.382, 0.5 and 0.618.</strong> Drawing all five mostly increases the illusion that "it always lands somewhere".</li>
            <li><strong>Check for overlap.</strong> Is volume, previous support or resistance, or a moving average in the same zone?</li>
            <li><strong>Decide what invalidates the idea first.</strong> The invalidation price comes before the target.</li>
          </ol>

          <div class="callout">
            <h3>Extensions exist too</h3>
            <p>
              Once a retracement passes 100%, ratios such as 1.272 and 1.618 are used as "extensions" — targets after a
              new high. They are candidate points as well, not probabilities. At the start, the five retracement levels
              are enough.
            </p>
          </div>

          <h2 id="limits">6. Limits you must know</h2>
          <ul>
            <li><strong>Change the anchors and every number changes.</strong> A high of $126,080 instead of $126,296 moves targets by hundreds of dollars.</li>
            <li><strong>In a downtrend a rebound can end early.</strong> Failing even the 0.382 and rolling over is common.</li>
            <li><strong>More levels produce more hindsight confidence.</strong> Wherever price stops, some line can be said to have caught it.</li>
            <li><strong>Fees and taxes are not in the maths.</strong> Touching a target and making a profit are different things.</li>
          </ul>

          <h2 id="summary">7. Summary</h2>
          <p>
            Fibonacci retracement is <strong>simple to calculate and transparent about its inputs</strong>. Put in the
            same high and low and everyone gets the same numbers, which makes it a useful anchor when emotions are loud:
            "where did I think the target was?" The number is not a promise from the market. To work out this cycle's
            levels, enter the high and low in the <a href="/en/#fibonacci">Fibonacci calculator</a>; it returns the
            levels and the distance from the current price.
          </p>

          <div class="disclaimer-box">
            <strong>Important</strong> — This article is for information only and does not recommend buying or selling at
            any price. Fibonacci levels are reference points derived from past price movement and do not predict future
            prices. Every decision and its outcome are yours.
          </div>
        </div>

        <div class="related">
          <h2>Read next</h2>
          <div class="related-list">
            <a class="related-item" href="/en/guides/bitcoin-mdd-bear-market.html"><span>GUIDE 01</span><strong>Bitcoin MDD — drawdown from the high and what recovery takes</strong></a>
            <a class="related-item" href="/en/guides/profit-taking-playbook.html"><span>GUIDE 05</span><strong>A three-stage plan for taking profit</strong></a>
            <a class="related-item" href="/en/#fibonacci"><span>TOOL</span><strong>Open the Fibonacci calculator</strong></a>
          </div>
        </div>
      </article>

      <aside>
        <nav class="toc" aria-label="Contents">
          <h4>Contents</h4>
          <ul>
            <li><a href="#origin">1. Sequence and retracement</a></li>
            <li><a href="#formula">2. The formula</a></li>
            <li><a href="#example">3. A worked example</a></li>
            <li><a href="#why-618">4. Why 0.618</a></li>
            <li><a href="#how-to-use">5. The order</a></li>
            <li><a href="#limits">6. Limits</a></li>
            <li><a href="#summary">7. Summary</a></li>
          </ul>
        </nav>
        <div class="cta-box">
          <strong>Try your own high and low</strong>
          <p class="small muted mt-1 mb-0">All five levels, plus the distance from the current price.</p>
          <p class="mt-1 mb-0"><a href="/en/#fibonacci">Open the calculator →</a></p>
        </div>
      </aside>
    </div>
  </div>
</main>
"""

# ---------------------------------------------------------------- 04 Halving timing
HALVING = """
<main id="main">
  <div class="wrap">
    <div class="article-layout">
      <article>
        <header class="article-header">
          <span class="badge badge-btc">Cycle theory</span>
          <h1>How many months from a Bitcoin halving to the cycle peak?</h1>
          <div class="article-meta">
            <span><a class="article-author" href="/en/about.html">Chiyong Kim | BitCycleLab</a></span><span>·</span>
            <time datetime="2026-12-09">9 December 2026</time><span>·</span>
            <span>About 10 minutes</span>
          </div>
        </header>

        <div class="article-body">
          <p>
            Bitcoin has taken <strong>12 to 18 months</strong> from a halving to the cycle peak: 12.2 months after the
            2012 halving, 17.3 months after 2016, 18.0 months after 2020 and 17.6 months after 2024. This guide compares
            those dates precisely and sets out the signals that move first when a peak turns into a decline.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/halving.html">Open the halving countdown →</a>
            <a class="btn btn-sm btn-ghost" href="/en/peak.html">Open the peak dashboard →</a>
          </div>

          <h2 id="history">1. Four halvings, actual dates</h2>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Bitcoin halving dates and the time from each halving to the cycle peak</caption>
              <thead>
                <tr>
                  <th scope="col">Halving</th>
                  <th scope="col">Block reward</th>
                  <th scope="col">Price at halving</th>
                  <th scope="col">Cycle peak</th>
                  <th scope="col">Time taken</th>
                  <th scope="col">Peak multiple</th>
                </tr>
              </thead>
              <tbody>
                <tr><td>28 Nov 2012</td><td>50 → 25 BTC</td><td>About $12</td><td>$1,163 (4 Dec 2013)</td><td><strong>12.2 months</strong></td><td>About 94×</td></tr>
                <tr><td>9 Jul 2016</td><td>25 → 12.5 BTC</td><td>About $650</td><td>$19,783 (17 Dec 2017)</td><td><strong>17.3 months</strong></td><td>About 30×</td></tr>
                <tr><td>11 May 2020</td><td>12.5 → 6.25 BTC</td><td>About $8,600</td><td>$69,000 (10 Nov 2021)</td><td><strong>18.0 months</strong></td><td>About 8×</td></tr>
                <tr><td>20 Apr 2024</td><td>6.25 → 3.125 BTC</td><td>About $63,800</td><td>$126,080 (6 Oct 2025)</td><td><strong>17.6 months</strong></td><td>About 2×</td></tr>
              </tbody>
            </table>
            <div class="table-note">Prices are approximate closes on the halving day. Peak multiple here is peak ÷ halving-day price, not peak ÷ cycle low.</div>
          </div>
          <p>
            The first cycle was short at 12 months; the next three were 17–18 months. "12 to 18 months" is the range that
            holds all four. In the other direction, <strong>peak to low</strong> has taken 363 to 406 days: 406 days from
            the 2013 high to the 2015 low, 363 from 2017 to 2018, and 376 from 2021 to 2022.
          </p>
          <p>
            Since the October 2025 high, <strong>428 days</strong> had passed as of 8 December 2026. On the same basis
            that is already the longest decline on record, with a drawdown in the mid -60s.
            The <a href="/en/guides/bitcoin-mdd-bear-market.html">MDD guide</a> puts past drawdowns and durations in one table.
          </p>

          <h2 id="why">2. Why four years — the mechanism and its weaknesses</h2>
          <p>
            Bitcoin produces a block roughly every ten minutes, and the reward halves every 210,000 blocks. That is about
            1,460 days, or four years. Less new supply means less selling pressure, a higher break-even price for miners,
            and a "supply is shrinking" narrative that draws demand.
          </p>
          <p>
            The explanation has a weak spot. New issuance is already under 1% of total supply and small next to what
            changes hands on exchanges. Since 2024, with spot ETFs bringing institutional money in,
            <strong>many analysts argue the price driver has moved from the halving to liquidity, rates and ETF flows</strong>.
            The peak multiple of the 2024–2025 cycle was about 2×, tiny beside the 8× to 94× of earlier cycles.
          </p>
          <div class="callout">
            <h3>Three observations are not a law</h3>
            <p>
              Four data points cannot make a rule. Peaks after halvings are a pattern, not a guarantee that the pattern
              repeats. Use the cycle as a <strong>calendar for when to be careful</strong>, and make buy and sell
              decisions with indicators and rules.
            </p>
          </div>

          <h2 id="signals">3. What switches on first when a peak turns</h2>
          <p>
            Cycle dates say roughly when, never exactly when. The actual turns have been observed as a sequence of
            signals.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Signals seen at cycle turns and how to check them</caption>
              <thead>
                <tr><th scope="col">Signal</th><th scope="col">Overheated reading</th><th scope="col">Character</th></tr>
              </thead>
              <tbody>
                <tr><td>MVRV Z-Score</td><td>7 or above (about 9 in 2017, 7 in 2021)</td><td>On-chain; cools first at a peak</td></tr>
                <tr><td>Price vs 200-week MA</td><td>3× or more (15× in 2017, 3.8× in 2021, 2.3× in 2025)</td><td>Distance from the long-term trend</td></tr>
                <tr><td>Pi Cycle Top</td><td>111-day MA &gt; 2 × 350-day MA</td><td>Lagging; often the last to fire</td></tr>
                <tr><td>Fear &amp; Greed Index</td><td>80 or above (extreme greed)</td><td>Sentiment; stays on for a long time</td></tr>
                <tr><td>Futures funding</td><td>0.05% or more per 8 hours</td><td>Leverage overheating, fuel for a slide</td></tr>
                <tr><td>Trend break</td><td>Close below the 50-week MA, -20% from the high</td><td>Price; late but reliable</td></tr>
              </tbody>
            </table>
            <div class="table-note">Values differ by provider. The <a href="/en/peak.html">peak dashboard</a> combines seven indicators into one weighted score.</div>
          </div>
          <p>
            At the 2021 peak, MVRV, the 200-week multiple and Pi Cycle Top all fired. The 2025 peak was different: MVRV
            reached only about 3, the 200-week multiple 2.3×, and Pi Cycle Top never fired at all. The same model scored
            the peaks at 100% in 2017, 92% in 2021 and 65% in 2025.
          </p>
          <p>
            That gap matters because it means <strong>"sell when the gauges get hot" would not have caught the 2025
            peak</strong>. What did work in that cycle were price rules: -20% from the high, and a break below the
            50-week average. Keep signals on both sides, indicators and price.
          </p>

          <h2 id="next">4. When is the next halving?</h2>
          <p>
            The next halving comes about 210,000 blocks after 20 April 2024. If the ten-minute average block time holds,
            that is <strong>around April 2028</strong>, and the reward falls from 3.125 BTC to 1.5625 BTC. The actual date
            shifts by days to weeks with block speed.
          </p>
          <p>
            Applying the same 12–18 month rule puts the next peak candidate between <strong>April and October 2029</strong>.
            That is only the average rhythm of the last four cycles; the macro backdrop and ETF flows at the time can
            change it substantially.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Next halving and candidate peak windows</caption>
              <thead>
                <tr><th scope="col">Item</th><th scope="col">Estimated timing</th><th scope="col">Basis</th></tr>
              </thead>
              <tbody>
                <tr><td>Next halving</td><td>Around April 2028</td><td>210,000 blocks × 10 minutes</td></tr>
                <tr><td>Peak candidate (12 months)</td><td>Around April 2029</td><td>The 2012 cycle</td></tr>
                <tr><td>Peak candidate (18 months)</td><td>Around October 2029</td><td>The 2020 cycle</td></tr>
                <tr><td>Low candidate (peak + 12–14 months)</td><td>First half of 2030</td><td>Past declines of 363–406 days</td></tr>
              </tbody>
            </table>
            <div class="table-note">Estimates for reference only. They guarantee neither prices nor timing.</div>
          </div>

          <h2 id="shape">5. How the decline after a peak has unfolded</h2>
          <p>
            Price does not collapse the moment it tops. The usual shape is months of retesting the high and then giving
            way. The four declines, by duration and depth:
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Time and depth from each cycle peak to its low</caption>
              <thead>
                <tr><th scope="col">Cycle</th><th scope="col">High</th><th scope="col">Low</th><th scope="col">Duration</th><th scope="col">Drawdown</th></tr>
              </thead>
              <tbody>
                <tr><td>2013–2015</td><td>$1,163</td><td>$152</td><td>406 days</td><td>−86.9%</td></tr>
                <tr><td>2017–2018</td><td>$19,783</td><td>$3,122</td><td>363 days</td><td>−84.2%</td></tr>
                <tr><td>2021–2022</td><td>$69,000</td><td>$15,476</td><td>376 days</td><td>−77.6%</td></tr>
                <tr><td>2025–now</td><td>$126,080</td><td>$46,159</td><td>428 days (ongoing)</td><td>−63.4%</td></tr>
              </tbody>
            </table>
            <div class="table-note">Intraday highs and lows. On daily closes the drawdown is 1–2 percentage points smaller.</div>
          </div>
          <p>
            All three completed declines took about a year, and the low typically arrived <strong>12 to 14 months after
            the peak</strong>. Rallies of 20–30% occurred repeatedly on the way down, so mistaking a rally for a new trend
            burns cash early. Until a rally reclaims the old high, treating the downtrend as intact is the safer default.
          </p>
          <p>
            This cycle is the longest at 428 days and the shallowest. The change is that duration and depth did not both
            shrink; <strong>duration lengthened while depth stayed shallow</strong>. A larger market and institutional
            flows plausibly turn crashes into long corrections, but that explanation is not settled.
          </p>

          <h2 id="use">6. How to use a cycle calendar</h2>
          <ol>
            <li><strong>Use it as a boundary marker only</strong> — check overheating indicators weekly from 12 months after the halving, and reduce new buying from 18 months.</li>
            <li><strong>Do not try to hit the peak in one trade</strong> — sell in three or more tranches, with each tranche's target and weight decided in advance.</li>
            <li><strong>Keep price rules alongside</strong> — against a weak-signal peak like 2025, have -20% from the high and a 50-week break ready.</li>
            <li><strong>Keep money that can survive the decline</strong> — peak to low has taken over a year. Set the cash weight beforehand.</li>
            <li><strong>Track tax and records</strong> — staged selling shifts gains between tax years. Korea's crypto tax is legislated for 2029 (not yet promulgated).</li>
          </ol>

          <h2 id="limits">7. Limits of this view</h2>
          <ul>
            <li><strong>Four observations.</strong> This is pattern observation, not statistical proof.</li>
            <li><strong>The halving's influence has faded.</strong> ETF and institutional flows may matter more to price.</li>
            <li><strong>Dates depend on block speed.</strong> Hashrate changes move the halving date.</li>
            <li><strong>Past peak indicator values are approximate.</strong> MVRV and Puell differ by provider.</li>
            <li><strong>This is not investment advice.</strong> Timing and position size depend on personal circumstances.</li>
          </ul>

          <div class="disclaimer-box">
            <strong>Important</strong> — This article is analysis for information only, not a recommendation to buy or sell
            any asset or investment advice. Cycle theory is a hypothesis drawn from past observations and guarantees
            nothing about the future. Crypto assets can lose their entire value; every decision is yours.
          </div>
        </div>

        <div class="related">
          <h2>Read next</h2>
          <div class="related-list">
            <a class="related-item" href="/en/guides/bitcoin-mdd-bear-market.html"><span>GUIDE 01</span><strong>Bitcoin MDD — drawdown from the high and what recovery takes</strong></a>
            <a class="related-item" href="/en/guides/profit-taking-playbook.html"><span>GUIDE 05</span><strong>A three-stage plan for taking profit</strong></a>
            <a class="related-item" href="/en/peak.html"><span>TOOL</span><strong>Peak dashboard — seven-indicator overheat score</strong></a>
          </div>
        </div>
      </article>

      <aside>
        <nav class="toc" aria-label="Contents">
          <h4>Contents</h4>
          <ul>
            <li><a href="#history">1. Four halvings</a></li>
            <li><a href="#why">2. Why four years</a></li>
            <li><a href="#signals">3. Turn signals</a></li>
            <li><a href="#next">4. The next halving</a></li>
            <li><a href="#shape">5. Shape of the decline</a></li>
            <li><a href="#use">6. Using the calendar</a></li>
            <li><a href="#limits">7. Limits</a></li>
          </ul>
        </nav>
        <div class="cta-box">
          <strong>What is the overheat score now?</strong>
          <p class="small muted mt-1 mb-0">Seven indicators — MVRV, the 200-week line, fear and greed and more — combined into one score.</p>
          <p class="mt-1 mb-0"><a href="/en/peak.html">Open the peak dashboard →</a></p>
        </div>
      </aside>
    </div>
  </div>
</main>
"""

# ---------------------------------------------------------------- 05 Profit taking
PLAYBOOK = """
<main id="main">
  <div class="wrap">
    <div class="article-layout">
      <article>
        <header class="article-header">
          <span class="badge badge-btc">Selling strategy</span>
          <h1>Taking profit in three stages: a manual for Bitcoin</h1>
          <div class="article-meta">
            <span><a class="article-author" href="/en/about.html">Chiyong Kim | BitCycleLab</a></span><span>·</span>
            <time datetime="2026-12-09">9 December 2026</time><span>·</span>
            <span>About 12 minutes</span>
          </div>
        </header>

        <div class="article-body">
          <p>
            The most common way to lose money in Bitcoin is not failing to buy — it is <strong>failing to sell</strong>.
            Set a single peak price and a cycle may never reach it (2025 did not), and if it does, there is always a
            reason to hold for more. This guide splits selling into <strong>three stages</strong> so that you sell
            according to a rule you set beforehand. The goal is not the top tick; it is being able to sell when you
            should.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/peak.html">Open the staged-exit simulator →</a>
            <a class="btn btn-sm btn-ghost" href="/en/strategies.html">Compare strategies →</a>
          </div>

          <h2 id="stage1">Stage 1 · Plan: five things to settle before you sell</h2>
          <p>
            A selling plan belongs <strong>before you buy</strong>, not while price rises. Rising prices tilt judgement
            toward optimism.
          </p>
          <h3>① Write the target return and the amount first</h3>
          <p>
            Write it as money, not a percentage: "recover the principal at double". Percentages feel different as the
            account grows; amounts connect to your life. Example: put in $8,000, take $8,000 back out when it reaches
            $16,000.
          </p>
          <h3>② Split the position into three blocks</h3>
          <p>
            Do not sell in one go. A common split is <strong>30% · 30% · 40%</strong>: the first two stages bank profit,
            the last 40% is what you clear out when the trend breaks. If holding that much keeps you awake, weight the
            front (40/30/30). There is no right answer except a split you will actually follow.
          </p>
          <h3>③ Write both an indicator test and a price test for each stage</h3>
          <p>
            Indicators alone missed the weak-signal 2025 peak; prices alone leave targets that are never touched. So each
            stage carries <strong>both</strong>.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Conditions and weights for a three-stage exit</caption>
              <thead>
                <tr><th scope="col">Stage</th><th scope="col">Indicator test (any one)</th><th scope="col">Price test (any one)</th><th scope="col">Weight sold</th></tr>
              </thead>
              <tbody>
                <tr>
                  <td><strong>1</strong></td>
                  <td>Overheat score 65+, fear &amp; greed 80+</td>
                  <td>Previous high +30%, or 3× the 200-week MA</td>
                  <td>30%</td>
                </tr>
                <tr>
                  <td><strong>2</strong></td>
                  <td>Overheat score 80+, MVRV Z 7+, Pi Cycle Top fires</td>
                  <td>Previous high +60%, or 3.5× the 200-week MA</td>
                  <td>30%</td>
                </tr>
                <tr>
                  <td><strong>3</strong></td>
                  <td>Three consecutive weekly falls with the score above 80</td>
                  <td>-20% from the high, or a close below the 50-week MA</td>
                  <td>40%</td>
                </tr>
              </tbody>
            </table>
            <div class="table-note">Values are examples. Adjust them to your own thresholds in the <a href="/en/peak.html">peak dashboard</a>.</div>
          </div>
          <h3>④ Work out tax and fees in advance</h3>
          <p>
            For Korean residents, crypto income tax is legislated to start in January 2029 (postponed by a vote on 2
            December 2026, not yet promulgated); the current statute's effective date is 1 January 2027. Once in force it
            is <strong>22%</strong> including local tax, after a 2.5 million won annual deduction. US-listed spot ETFs
            already face a <strong>22% capital gains tax</strong>, with overseas gains and losses offset within the same year.
          </p>
          <p>
            In practice the important point is that <strong>the annual deduction resets each year</strong>. Splitting sales
            across December and January uses it twice, which is worth checking before dumping everything at year end.
            Year-by-year gains and filing duties differ, so large amounts need an accountant.
          </p>
          <h3>⑤ Make a record sheet</h3>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">An example staged-exit record</caption>
              <thead>
                <tr><th scope="col">Date</th><th scope="col">Stage</th><th scope="col">Condition</th><th scope="col">Quantity</th><th scope="col">Price</th><th scope="col">Proceeds</th><th scope="col">Left</th></tr>
              </thead>
              <tbody>
                <tr><td>20 Oct 2025</td><td>1</td><td>Overheat score 65</td><td>0.30</td><td>$118,000</td><td>$35,400</td><td>0.70</td></tr>
                <tr><td>24 Nov 2025</td><td>3</td><td>-20% from high</td><td>0.40</td><td>$100,864</td><td>$40,346</td><td>0.30</td></tr>
                <tr><td>—</td><td>Held</td><td>Stage 2 never met</td><td>—</td><td>—</td><td>—</td><td>0.30</td></tr>
              </tbody>
            </table>
            <div class="table-note">These figures are an illustration, not a record of real trades.</div>
          </div>

          <h2 id="stage2">Stage 2 · Execute: mechanically, once the signal is on</h2>
          <p>
            With a plan written down, execution is <strong>confirmation</strong>, not judgement. Check the
            <a href="/en/peak.html">overheat score</a> and price once a week on the same day; when a test is met, sell the
            weight you set.
          </p>
          <h3>Stage 1 — 30% when overheating starts</h3>
          <p>
            Run stage 1 when the overheat score is 65 or above, or fear &amp; greed is 80 or above. The purpose is
            <strong>recovering principal or banking part of the gain</strong>. The feeling that it can go higher is
            precisely this stage's signal.
          </p>
          <h3>Stage 2 — 30% when overheating deepens</h3>
          <p>
            Stage 2 triggers on any one of: overheat score 80+, MVRV Z-Score 7+, Pi Cycle Top firing. The 2017 and 2021
            peaks came close to these. The 2025 peak did not.
          </p>
          <h3>Stage 3 — 40% when the trend breaks</h3>
          <p>
            This is the most important stage. <strong>-20% from the high</strong> or <strong>a close below the 50-week
            average</strong> are signals from price rather than indicators. They arrive late, but they arrive even at a
            weak-signal peak. Hesitating here is what turns the last 40% into a -60% round trip.
          </p>
          <div class="callout">
            <h3>What the 2025 peak taught</h3>
            <p>
              From the 6 October 2025 high of $126,080, price fell to the $47,000s by December 2026 — about -62%. The same
              model scored that peak at 65%, just touching stage 1 (65) and well short of stage 2 (80).
              <strong>Running only stages 1 and 3 would still have cleared 70% of the position above $100,000.</strong>
              Set only price targets at $150,000, $180,000 and $220,000 instead, and nothing would have filled at all.
            </p>
          </div>

          <h2 id="stage3">Stage 3 · Afterwards: what to do once you have sold</h2>
          <p>
            Selling does not end at the trade. How you handle the remaining position and the cash decides the final result.
          </p>
          <h3>① Decide the rule for what is left</h3>
          <p>
            Write it down: "the last 30% is permanent", or "buy back 10% at -40%". Judging the remainder case by case
            usually ends in either never selling or selling at the low.
          </p>
          <h3>② Write down re-entry conditions</h3>
          <p>
            Re-entry is decided by <strong>conditions, not price alone</strong> — for example a reclaim of the 200-week
            line, six months of sideways trading, or an overheat score of 25 or below. Rushing back in mid-decline repeats
            the same loss.
          </p>
          <h3>③ Decide what the cash is for</h3>
          <p>
            Split proceeds into living costs, tax and reinvestment. Tax falls due the following May, so keeping roughly
            20% of the proceeds aside is prudent. Reinvestment money is better spread over at least six months.
          </p>
          <h3>④ Keep the record</h3>
          <p>
            Stage, condition, price, quantity and proceeds. Especially note the cases where <strong>a condition was met
            and you did not sell</strong>: next time the same situation will be easier to act on.
          </p>

          <h2 id="reinvest">4. How to put the money back to work</h2>
          <p>
            Profit taking is not about holding cash for a long time; it is about <strong>funding the next cycle's
            buying</strong>. Re-entering at the start of a decline makes the exercise pointless. It is safer to wait until
            all three of these line up.
          </p>
          <ul>
            <li><strong>Price</strong> — -50% or more from the old high, or below the 200-week line. In a bear market price crosses that line repeatedly.</li>
            <li><strong>Time</strong> — at least six months after the peak. Past lows came at 12–14 months.</li>
            <li><strong>Indicators</strong> — overheat score 25 or below, fear &amp; greed 20 or below, or MVRV Z near zero.</li>
          </ul>
          <p>
            Do not put the cash in at once either. Split it into thirds, and if price falls another 20% after the first
            tranche, add the next. That lowers the average cost even without catching the bottom.
          </p>
          <p>
            Conversely, if the proceeds went on living costs there is nothing to reinvest. Ring-fencing part of every
            exit <strong>for the next cycle</strong> is part of the strategy.
          </p>

          <h2 id="mistakes">5. Five common mistakes</h2>
          <ol>
            <li><strong>Setting only a price target</strong> — in a cycle that never reaches it, nothing gets sold.</li>
            <li><strong>Selling everything at once</strong> — if price keeps rising you feel betrayed, and the next cycle sees a riskier bet.</li>
            <li><strong>Working out tax later</strong> — come May, a shortfall means selling something else.</li>
            <li><strong>Re-entering right after selling</strong> — the most common loss path early in a decline.</li>
            <li><strong>Keeping no record</strong> — the same mistake repeats every cycle.</li>
          </ol>

          <h2 id="tax">6. Staged selling and tax</h2>
          <p>
            Splitting sales helps on tax too: the annual deduction applies each year, and you can avoid stacking gains
            into a higher bracket in one year. Against that, waiting until next year risks a lower price. Do not delay
            purely for tax.
          </p>
          <p>
            Overseas ETFs let you offset gains and losses within the same year, so closing a loser alongside a winner
            reduces the taxable amount. Korea's crypto regime is set to allow three-year loss carry-forward once it starts.
          </p>

          <h2 id="checklist">7. Checklist before you start</h2>
          <div class="grid grid-2">
            <div class="card card-quiet">
              <h3>Plan</h3>
              <ul class="small mb-0">
                <li>The target amount is written down</li>
                <li>The position is split into three stages</li>
                <li>Each stage has an indicator and a price test</li>
                <li>Tax and fees are estimated</li>
              </ul>
            </div>
            <div class="card card-quiet">
              <h3>Execution</h3>
              <ul class="small mb-0">
                <li>A day and time to check each week is set</li>
                <li>Selling the set weight is automatic when a test is met</li>
                <li>The rule for the remainder is written</li>
                <li>A record sheet exists</li>
              </ul>
            </div>
          </div>

          <h2 id="limits">8. Limits of this manual</h2>
          <ul>
            <li><strong>It will not sell the top.</strong> It only raises the average exit price.</li>
            <li><strong>Signals can be wrong.</strong> Price sometimes keeps rising with a high overheat score.</li>
            <li><strong>Tax law changes.</strong> Dates and rates depend on legislation.</li>
            <li><strong>Exchange and wallet risk is separate.</strong> A selling plan does not prevent a custody accident.</li>
          </ul>

          <div class="disclaimer-box">
            <strong>Important</strong> — This article is a procedural guide for information only, not a recommendation to
            buy or sell any asset or investment or tax advice. The numbers are illustrations and public historical values,
            not actual trades. Crypto assets can lose their entire value; every decision is yours.
          </div>
        </div>

        <div class="related">
          <h2>Read next</h2>
          <div class="related-list">
            <a class="related-item" href="/en/guides/halving-cycle-timing.html"><span>GUIDE 04</span><strong>12–18 months from halving to peak, and the signals in between</strong></a>
            <a class="related-item" href="/en/guides/fibonacci-retracement.html"><span>GUIDE 03</span><strong>Fibonacci retracement: sizing a rebound with 0.382 and 0.618</strong></a>
            <a class="related-item" href="/en/peak.html#exit"><span>TOOL</span><strong>Staged-exit simulator</strong></a>
          </div>
        </div>
      </article>

      <aside>
        <nav class="toc" aria-label="Contents">
          <h4>Contents</h4>
          <ul>
            <li><a href="#stage1">Stage 1 · Plan</a></li>
            <li><a href="#stage2">Stage 2 · Execute</a></li>
            <li><a href="#stage3">Stage 3 · Afterwards</a></li>
            <li><a href="#reinvest">4. Re-entry</a></li>
            <li><a href="#mistakes">5. Five mistakes</a></li>
            <li><a href="#tax">6. Tax</a></li>
            <li><a href="#checklist">7. Checklist</a></li>
            <li><a href="#limits">8. Limits</a></li>
          </ul>
        </nav>
        <div class="cta-box">
          <strong>Run it on your own position</strong>
          <p class="small muted mt-1 mb-0">Enter your quantity and three targets to see proceeds per stage and the average exit price.</p>
          <p class="mt-1 mb-0"><a href="/en/peak.html#exit">Open the simulator →</a></p>
        </div>
      </aside>
    </div>
  </div>
</main>
"""

PAGES = [
    (
        "bitcoin-mdd-bear-market.html",
        "bitcoin-mdd-bear-market.html",
        "Bitcoin Bear Market Drawdown Comparison 2011-2026 | BT Cycle",
        "Bitcoin MDD — drawdown from the high and what recovery takes",
        "A bear market drawdown comparison from 2011 to 2026: how Bitcoin's MDD is calculated, the gain needed to recover, and why this cycle is long but shallow.",
        MDD,
    ),
    (
        "200-week-moving-average.html",
        "200-week-moving-average.html",
        "Bitcoin 200-Week Moving Average Heatmap and Mayer Multiple | BT Cycle",
        "The Bitcoin 200-week moving average, read properly",
        "What the 200-week moving average averages, a heatmap of every break below it, how the Mayer Multiple differs, and why it is a zone marker not a signal.",
        MA200,
    ),
    (
        "fibonacci-retracement.html",
        "fibonacci-retracement.html",
        "Bitcoin Fibonacci Retracement Calculator: 0.382 &amp; 0.618 | BT Cycle",
        "How to use the Fibonacci retracement calculator",
        "The Fibonacci formula, a worked example on the 2025 high and 2026 low, why 0.618 is the most watched level, and the limits of the tool.",
        FIB,
    ),
    (
        "halving-cycle-timing.html",
        "halving-cycle-timing.html",
        "Bitcoin Halving to Peak: How Many Months? | BT Cycle",
        "How many months from a Bitcoin halving to the cycle peak?",
        "Four halvings with exact dates: 12–18 months to the cycle peak, 363–406 days from peak to low, the signals that switch on first, and the next cycle.",
        HALVING,
    ),
    (
        "profit-taking-playbook.html",
        "profit-taking-playbook.html",
        "Bitcoin Staged Profit Taking: A Three-Stage Manual | BT Cycle",
        "Taking profit in three stages: a manual for Bitcoin",
        "A three-stage plan for selling Bitcoin: indicator and price tests per stage, how much to sell, tax timing, re-entry rules and the costliest mistakes.",
        PLAYBOOK,
    ),
]


# The five guides written by hand before the translation pass. They keep their
# own bodies; the metadata below places them on the hub alongside the
# translated guides.
HAND_WRITTEN = {
    "bitcoin-mdd-bear-market.html": ("01", "Cycle analysis &amp; strategy", 9,
        "Every bear market since 2011 compared on one basis, why drawdowns keep getting shallower, and why this cycle is long but shallow."),
    "fibonacci-retracement.html": ("02", "Technical analysis &amp; sentiment", 8,
        "The two-line formula, a worked example on the 2025–2026 range, why 0.618 dominates, and the four limits to keep in view."),
    "200-week-moving-average.html": ("07", "Technical analysis &amp; sentiment", 9,
        "What the line averages, every past break below it, why it rises on its own, and how the Mayer Multiple differs from it."),
    "halving-cycle-timing.html": ("18", "Cycle analysis &amp; strategy", 10,
        "Four halvings with exact dates, 12–18 months to the peak, the signals that turn first, and the next cycle's windows."),
    "profit-taking-playbook.html": ("19", "Cycle analysis &amp; strategy", 12,
        "Plan, execute and manage afterwards — indicator and price tests for each stage, tax timing, and re-entry rules."),
}

HUB_HERO = """
<main id="main">
  <div class="wrap">
    <section class="hero">
      <span class="eyebrow">Guides · 23</span>
      <h1>Bitcoin cycle <span class="hl">guides</span> in English</h1>
      <p class="hero-lead">
        All twenty-three explainers on the indicators and accounts this site uses:
        <strong>how each one is calculated, what the live numbers mean, and where the reading can mislead you</strong>.
        Each guide is a full edition of the Korean original, with the same tables and data.
      </p>
      <div class="guide-cta">
        <a class="btn btn-sm" href="/en/#bottom-score">See today's indicator readings →</a>
        <a class="btn btn-sm btn-ghost" href="/en/#mdd">Open the MDD calculator →</a>
      </div>
    </section>
"""

HUB_FOOT = """

    <h2 class="mt-2">How to read these guides</h2>
    <div class="prose-page">
        <p>
          Every guide follows the same structure: the calculation, the live data, and the failure modes. Figures come
          from public sources (CoinGecko, alternative.me, mempool.space, Coinbase, issuer disclosures) and are checked
          against the dashboard before publication. Where providers disagree, the guide says so instead of picking the
          most dramatic number.
        </p>
        <p>
          None of the guides says when to buy or sell. They describe conditions that were present near past extremes and
          are explicit that conditions do not repeat on schedule. Guides numbered 16 to 23 cover tax and account rules:
          those are written for a South Korean resident and say so, with a note on how a US filer's rules differ.
        </p>
    </div>
  </div>
</main>
"""


def main():
    os.makedirs(DST, exist_ok=True)
    entries = []

    for slug, ko_slug, title, og_title, desc, body in PAGES:
        html = page(slug, ko_slug, title, og_title, desc, body)
        with open(os.path.join(DST, slug), "w", encoding="utf-8") as fh:
            fh.write(html)
        num, category, minutes, blurb = HAND_WRITTEN[slug]
        entries.append({
            "num": num, "slug": slug, "category": category, "title": og_title,
            "blurb": blurb, "minutes": minutes, "date": "2026-12-09",
        })
        print(f"wrote en/guides/{slug} ({len(html.splitlines())} lines)")

    translated = en_guides.pages()
    for m in translated:
        html = page(m.SLUG, m.KO, m.TITLE, m.OG, m.DESC, en_guides.render_article(m))
        with open(os.path.join(DST, m.SLUG), "w", encoding="utf-8") as fh:
            fh.write(html)
        print(f"wrote en/guides/{m.SLUG} ({len(html.splitlines())} lines)")

    all_entries = en_guides.hub_entries(translated, entries)
    hub_body = HUB_HERO + "\n" + en_guides.render_hub(all_entries) + HUB_FOOT
    hub = page(
        "index.html",
        "index.html",
        "Bitcoin Cycle Guides: 23 English Guides to the Indicators | BT Cycle",
        "Bitcoin cycle guides in English",
        "All 23 English guides behind BT Cycle: drawdown 2011 to 2026, the 200-week moving average heatmap, MVRV, fear and greed, ETF flows and Korea's crypto tax.",
        hub_body,
    )
    with open(os.path.join(DST, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(hub)
    print(f"wrote en/guides/index.html ({len(hub.splitlines())} lines, {len(all_entries)} cards)")


if __name__ == "__main__":
    main()
