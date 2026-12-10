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


def ld_json(url, og_title, desc, published="2026-12-09", modified="2026-12-09", faq=None):
    """Article (or CollectionPage for the hub) plus the Home → Guides → page trail.

    A page that carries an FAQ section also gets a FAQPage node; the questions and
    answers must match the visible text.
    """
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
            "datePublished": published, "dateModified": modified,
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
    if faq and not is_hub:
        graph["@graph"].append({"@type": "FAQPage", "@id": url + "#faq",
                                "inLanguage": "en", "mainEntity": faq})
    return json.dumps(graph, ensure_ascii=False, indent=2)


def page(slug, ko_slug, title, og_title, desc, body,
         published="2026-12-09", modified="2026-12-09", faq=None):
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
        ("%%LD_JSON%%", ld_json(url, og_title, desc, published, modified, faq)),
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
            <span>About 11 minutes</span>
          </div>
          <p class="article-updated">Last updated: 2026-12-10</p>
          <p class="article-note-line">Educational reference only — not financial or investment advice.</p>
        </header>

        <div class="article-body">
          <p>
            Bitcoin's MDD (maximum drawdown) is <strong>how far price fell from the previous high to the lowest
            point afterwards</strong>, expressed as a percentage. A fall from $100,000 to $30,000 is a -70% drawdown,
            and getting back to the old high from there takes a +233% move. This guide sets out the drawdown formula
            and the recovery maths first, with worked examples you can check by hand, then lines up every past bear
            market on the same basis — a drawdown comparison from 2011 to 2026 in one table. It closes with the
            conditions you must attach before treating any of these numbers as a bottom, and the cases where they
            simply break.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/#mdd">Open the MDD calculator →</a>
            <a class="btn btn-sm btn-ghost" href="/en/#cycles">See the bear-market table →</a>
            <a class="btn btn-sm btn-ghost" href="/en/peak.html">Check the overheat score →</a>
          </div>

          <h2 id="definition">1. How MDD is calculated, and how to check it</h2>
          <p>
            MDD is the <strong>decline from the previous high to the lowest price after it</strong>. The formula is one line.
          </p>
          <blockquote>
            <p>MDD (%) = (low ÷ high − 1) × 100</p>
          </blockquote>
          <p>
            In two steps: divide the low by the high, then subtract 1 and multiply by 100. Here are three examples,
            each with the arithmetic shown so you can verify it.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Three MDD examples with the arithmetic shown</caption>
              <thead>
                <tr><th scope="col">High</th><th scope="col">Low</th><th scope="col">Working</th><th scope="col">MDD</th></tr>
              </thead>
              <tbody>
                <tr><td>$126,080</td><td>$40,832</td><td>40,832 ÷ 126,080 = 0.3239 → −1 = −0.6761</td><td><strong>−67.6%</strong></td></tr>
                <tr><td>$69,000</td><td>$15,476</td><td>15,476 ÷ 69,000 = 0.2243 → −1 = −0.7757</td><td><strong>−77.6%</strong></td></tr>
                <tr><td>$19,783</td><td>$3,122</td><td>3,122 ÷ 19,783 = 0.1578 → −1 = −0.8422</td><td><strong>−84.2%</strong></td></tr>
              </tbody>
            </table>
            <div class="table-note">Check it backwards: 126,080 × (1 − 0.676) = 40,850, eighteen dollars from the low in the table — rounding.</div>
          </div>
          <p>
            A day that falls 5% and a -68% MDD are different things entirely: the first is one day's move,
            the second is <em>the worst loss suffered by anyone who bought the top</em>. Two declines of the same depth
            are also different experiences: the May 2021 crash recovered in weeks, while the current one has run
            past 400 days. That is why an MDD figure should always be quoted <strong>with its duration</strong>.
          </p>
          <p>
            One caveat matters. An MDD is only final <strong>once the low is confirmed</strong>. The -67.6% you can
            calculate today is the drawdown so far; a lower price next week turns it into -70% or -75%. That is why the
            dashboard on this site recalculates the current-cycle row — low, drawdown and days — live instead of
            printing a fixed number.
          </p>

          <h2 id="recovery">2. Recovery is asymmetric</h2>
          <p>
            The gain needed to undo a loss is not the same as the loss. A 50% fall is not repaired by a 50% rise;
            it takes <strong>+100%</strong>. The formula:
          </p>
          <blockquote>
            <p>Required gain (%) = (high ÷ low − 1) × 100</p>
          </blockquote>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Gain required to recover each drawdown depth</caption>
              <thead>
                <tr><th scope="col">Drawdown</th><th scope="col">Price left</th><th scope="col">Gain to recover</th><th scope="col">Case</th></tr>
              </thead>
              <tbody>
                <tr><td>−30%</td><td>70% of the high</td><td>+42.9%</td><td>—</td></tr>
                <tr><td>−50%</td><td>50% of the high</td><td>+100.0%</td><td>—</td></tr>
                <tr><td>−67.6%</td><td>32.4% of the high</td><td>+208.8%</td><td>2025–2026 (in progress)</td></tr>
                <tr><td>−77.6%</td><td>22.4% of the high</td><td>+345.9%</td><td>2021–2022</td></tr>
                <tr><td>−84.2%</td><td>15.8% of the high</td><td>+533.7%</td><td>2017–2018</td></tr>
                <tr><td>−86.9%</td><td>13.1% of the high</td><td>+665.1%</td><td>2013–2015</td></tr>
                <tr><td>−93.6%</td><td>6.4% of the high</td><td>+1,461.0%</td><td>2011</td></tr>
              </tbody>
            </table>
            <div class="table-note">Working: 1 ÷ (1 − drawdown) − 1. For example 1 ÷ 0.224 − 1 = 3.459, i.e. +345.9%.</div>
          </div>
          <p>
            This asymmetry is the practical point. Going from -68% to -84% is about 17 percentage points deeper, but the
            gain required rises from +209% to +534% — roughly two and a half times. That is why "it only has to get back to
            break-even" is a dangerous thought late in a bear market. On the other hand, +209% from here is not
            extraordinary by Bitcoin's own record: after the 2022 low price ran +346%. It took 847 days from the peak
            to get there, which is the part people forget.
          </p>

          <h2 id="history">3. Every Bitcoin bear market, on one basis</h2>
          <p>
            The major declines, measured from intraday high to intraday low, look like this. Figures differ slightly
            between exchanges and data providers; the widely quoted representative values are used here. The recovery
            column counts days from the low until the old high was exceeded again.
          </p>

          <div class="table-wrap">
            <table class="data">
              <caption class="visually-hidden">High, low, maximum drawdown, duration and recovery of past Bitcoin bear markets</caption>
              <thead>
                <tr><th scope="col">Cycle</th><th scope="col">High</th><th scope="col">Low</th><th scope="col">MDD</th><th scope="col">High → low</th><th scope="col">Low → old high</th></tr>
              </thead>
              <tbody>
                <tr><td>2011</td><td>$32</td><td>$2.05</td><td>-93.6%</td><td>About 160 days</td><td>—</td></tr>
                <tr><td>2013–2015</td><td>$1,163</td><td>$152</td><td>-86.9%</td><td>406 days</td><td>About 771 days</td></tr>
                <tr><td>2017–2018</td><td>$19,783</td><td>$3,122</td><td>-84.2%</td><td>363 days</td><td>About 717 days</td></tr>
                <tr><td>2021–2022</td><td>$69,000</td><td>$15,476</td><td>-77.6%</td><td>376 days</td><td>About 471 days</td></tr>
                <tr class="is-current"><td>2025–now</td><td>$126,080</td><td>$40,832 (so far)</td><td>-67.6% (so far)</td><td>425 days (so far)</td><td>Not recovered</td></tr>
              </tbody>
            </table>
            <div class="table-note">Intraday high and low. On daily closes the drawdown is 1–3 percentage points smaller. The 2011 recovery is left out because exchange data for that period is fragmented.</div>
          </div>

          <p>Three patterns stand out.</p>
          <ul>
            <li><strong>Each drawdown was shallower than the last.</strong> -93.6% → -86.9% → -84.2% → -77.6% → -67.6% (in progress). As market cap grew and the holder base widened, the share of the market that can collapse at once fell.</li>
            <li><strong>The duration barely changed.</strong> All three major declines since 2013 bottomed 360–410 days after the high. This cycle bottomed 425 days after the high, outside that window.</li>
            <li><strong>Recovery took longer.</strong> Getting back to the old high took about 1,177 days from the high in 2015, 1,080 days after 2018 and 847 days after 2022. Bottoming and recovering are separate problems.</li>
          </ul>

          <h2 id="why-shallow">4. Why the drawdowns keep getting shallower</h2>
          <p>
            The first reason is <strong>market size</strong>. Bitcoin's market cap was a few billion dollars in 2014;
            today it trades near a trillion. Selling a billion dollars in 2014 meant absorbing a large share of the
            whole market; now it is a fraction of a day's turnover, so the same percentage of money leaving moves
            price far less.
          </p>
          <p>
            The second is <strong>who holds it</strong>. Until the 2017 cycle the market was mostly retail. Now
            exchange-traded funds, institutions and pension money make up part of the base, and they trim position
            sizes rather than dumping everything in a panic. That smooths the decline — and also dampens the rebound.
            The 2024–2025 cycle's peak multiple over the halving price was about 2×, against 8× to 94× in earlier cycles.
          </p>
          <p>
            The third is <strong>leverage</strong>. As futures and options grew, crashes became shorter and deeper but
            also liquidated and reversed faster. The 21 November 2026 sell-off pushed price down nearly $10,000
            within a day, then closed far above the low. Reading that intraday print as an annual MDD overstates the
            decline for anyone who was not forced out.
          </p>

          <h2 id="this-cycle">5. This cycle, checked in numbers</h2>
          <div class="callout callout-accent">
            <h3>The story of this cycle: shallower, but longer</h3>
            <p>
              From the 6 October 2025 high ($126,080) to the 21 November 2026 low ($55,149) took <strong>411 days</strong>
              — longer than the 406 days of 2013–2015, and the <strong>longest decline on record</strong>. The drawdown at
              that point was 55,149 ÷ 126,080 − 1 = <strong>-56.3%</strong>, shallower than the -87%, -84% and -78% of the
              three earlier cycles. Through December price fell further to $40,832 on 5 December, extending the drawdown to
              <strong>-67.6%</strong> and the elapsed time to <strong>425 days</strong>.
            </p>
          </div>
          <p>
            As a share of the previous bear markets, the current drawdown is 67.6 ÷ 77.6 = <strong>87.1%</strong> of
            2021–2022, 80.3% of 2017–2018, 77.8% of 2013–2015 and 72.2% of 2011. If you use an 80–90% yardstick,
            this is "eight to nine tenths of the last cycle's fall, in price". In time it is already past 100%
            (425 ÷ 376 = 113%).
          </p>
          <p>
            In short: <strong>shallow in price, long in time</strong>. The three earlier lows arrived "deep, at about
            400 days"; this one is arriving "shallow, at 425 days". Nobody knows which shape the next low takes, but a
            plan that waits for -80% because the table says so will do nothing in a cycle where -80% never prints.
            The reverse is just as costly.
          </p>

          <h2 id="how-to-use">6. Three ways to use MDD when judging a bottom</h2>
          <h3>① Look at the absolute drawdown</h3>
          <p>
            Past lows mostly formed between -75% and -87%. On that yardstick, -68% is "a long way down but not yet
            in the historical bottom zone". If drawdowns themselves are structurally getting shallower, this benchmark
            grows more conservative every cycle — so use it as a boundary, not a buy signal.
          </p>
          <h3>② Compare with the previous cycle</h3>
          <p>
            Ask what share of the last bear market's decline has been delivered: 87.1%, from the calculation above.
            Its strength is that the yardstick moves with the market; its weakness is that it assumes the previous
            cycle's depth is the right reference. Using 2018 as the reference would have started buying 8 percentage
            points early in 2022.
          </p>
          <h3>③ Add the time axis</h3>
          <p>
            Depth alone says "not deep enough yet". Depth plus time says something different: past 400 days from the
            high is the far edge of the window in which past lows formed. Add the <strong>speed of new lows</strong>.
            If the 21 November low was broken again on 5 December, the decline is not finished. Two or three weeks
            without a new low, on shrinking volume, is the price-only confirmation.
          </p>
          <p>
            A worked plan: split 10 million won into 400/300/300 and write three conditions — ① -70% drawdown (about
            $37,800), ② four or more weeks below the 200-week moving average, ③ Fear &amp; Greed at 10 or below for ten
            days. If price stops at -68%, conditions ② and ③ still let you act; if it falls to -80%, ① fills first.
            Never let one condition carry the whole position.
          </p>

          <h2 id="limits">7. When to be careful — limits and exceptions</h2>
          <ul>
            <li><strong>It keeps changing until the low is in.</strong> Today's -67.6% is progress, not a verdict. An article that quotes it as "the bottom" will be wrong in a month.</li>
            <li><strong>The reference high changes the answer.</strong> Intraday versus close, and one exchange versus another, move MDD by 1–3 percentage points. The same day can be -67.6% on Coinbase and -69% elsewhere.</li>
            <li><strong>Exchange failures are not in the number.</strong> In the 2022 FTX collapse the price drawdown was -77%, but anyone who held on the exchange lost -100%. A price indicator does not measure custody risk.</li>
            <li><strong>It does not transfer.</strong> Applying Bitcoin's cycle pattern to altcoins or single stocks produces errors; altcoins routinely fall two to three times deeper.</li>
            <li><strong>It is a spot measure.</strong> A 3× leveraged product is liquidated at -33%, so a -30% zone is not a survivable entry for it.</li>
            <li><strong>It contains no future.</strong> MDD measures the depth of the past; it says nothing about where the next low will be.</li>
          </ul>

          <h2 id="faq">8. Frequently asked questions</h2>
          <div class="faq-block">
            <div class="faq-item">
              <h3>Does a -68% MDD mean we are at the bottom?</h3>
              <p>No. An MDD only becomes final once the low is confirmed, and today's figure is in progress. Past lows formed at -75% to -87%, but if drawdowns are structurally getting shallower there is no guarantee that range repeats. A bottom claim needs drawdown, duration and on-chain readings together.</p>
            </div>
            <div class="faq-item">
              <h3>Should I use intraday lows or daily closes?</h3>
              <p>Closes are steadier for statements; intraday lows are better for risk. Closes filter out one-day wicks, while intraday prints show where liquidations actually happened. Quoting both — "intraday -65%, close -63%" — misleads least.</p>
            </div>
            <div class="faq-item">
              <h3>If price falls 50%, how much does it take to recover?</h3>
              <p>+100%. $100 becomes $50, so it has to double to get back. -67.6% needs +209%, -84.2% needs +534% and -93.6% needs +1,461%. The required gain accelerates as the drawdown deepens.</p>
            </div>
            <div class="faq-item">
              <h3>If drawdowns keep shrinking, will -80% ever happen again?</h3>
              <p>There is a case for that view, but no guarantee. Four consecutive shallower drawdowns is a fact; regulation, a large exchange failure or a macro shock can still change the structure in one move. Sizing leverage on the assumption that -80% cannot happen is the most dangerous use of this table.</p>
            </div>
          </div>

          <h2 id="checklist">9. So what do you check now</h2>
          <p>
            MDD is one lens. It is far safer to look at what the <a href="/en/guides/200-week-moving-average.html">200-week
            moving average</a>, <a href="/en/guides/mvrv-z-score.html">MVRV Z-Score</a>,
            <a href="/en/guides/puell-multiple.html">Puell Multiple</a> and the
            <a href="/en/guides/fear-greed-index.html">Fear &amp; Greed Index</a> say at the same moment. The dashboard's
            <a href="/en/#bottom-score">bottom similarity score</a> puts those indicators on one screen.
          </p>
          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/#mdd">Run your own high and current price →</a>
            <a class="btn btn-sm btn-ghost" href="/en/peak.html">Overheat score and staged selling →</a>
            <a class="btn btn-sm btn-ghost" href="/en/strategies.html">Backtest eight public strategies →</a>
          </div>
          <p>
            Finally, please do not use the table above as a bottom forecast. Past drawdowns give a <strong>reference
            range</strong>, not a stopping point. Decide your staged buying, cash weight and loss tolerance first, then
            use indicators as a supporting check.
          </p>

          <p class="article-foot-meta"><span class="upd">Last updated: 2026-12-10</span><span>Educational reference only — not financial or investment advice.</span></p>

          <div class="disclaimer-box">
            <strong>Important</strong> — This article is analysis for information only, not a recommendation to buy or
            sell any asset. Figures are drawn from public sources and may differ from live prices. Crypto assets can
            lose their entire value; every decision and its consequences are yours.
          </div>
        </div>

        <div class="related">
          <h2>Read next</h2>
          <div class="related-list">
            <a class="related-item" href="/en/guides/200-week-moving-average.html"><span>GUIDE 07</span><strong>The 200-week moving average: breaks, multiples and Mayer</strong></a>
            <a class="related-item" href="/en/guides/halving-cycle-timing.html"><span>GUIDE 18</span><strong>How many months from a halving to the cycle peak?</strong></a>
            <a class="related-item" href="/en/guides/dca-vs-dip-buying.html"><span>GUIDE 20</span><strong>DCA vs buying the crash: 624 weeks of data</strong></a>
            <a class="related-item" href="/en/guides/profit-taking-playbook.html"><span>GUIDE 19</span><strong>Taking profit in three stages</strong></a>
            <a class="related-item" href="/en/#mdd"><span>TOOL</span><strong>Run your own scenario in the MDD calculator</strong></a>
          </div>
        </div>
      </article>

      <aside>
        <nav class="toc" aria-label="Contents">
          <h4>Contents</h4>
          <ul>
            <li><a href="#definition">1. Calculation and check</a></li>
            <li><a href="#recovery">2. Recovery is asymmetric</a></li>
            <li><a href="#history">3. Past bear markets</a></li>
            <li><a href="#why-shallow">4. Why drawdowns shrink</a></li>
            <li><a href="#this-cycle">5. This cycle in numbers</a></li>
            <li><a href="#how-to-use">6. Using MDD</a></li>
            <li><a href="#limits">7. Limits and exceptions</a></li>
            <li><a href="#faq">8. FAQ</a></li>
            <li><a href="#checklist">9. What to check now</a></li>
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
            <span>About 11 minutes</span>
          </div>
          <p class="article-updated">Last updated: 2026-12-10</p>
          <p class="article-note-line">Educational reference only — not financial or investment advice.</p>
        </header>

        <div class="article-body">
          <p>
            Bitcoin's 200-week moving average is <strong>the mean of 200 weekly closes</strong> — roughly three years
            and ten months of price, the slowest line on the chart. Set the chart to weekly and the average to 200 and
            you can see it. Interpretation is the hard part. Touching the line is sold as a once-in-a-cycle buy, but in
            the actual record price has crossed below it many times, sometimes for months, sometimes by 30%. This guide
            covers the arithmetic, the multiples used to read distance, every past break, and the reading you cannot
            take from it.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/#bottom-score">See today's multiple →</a>
            <a class="btn btn-sm btn-ghost" href="/en/#mdd">Open the MDD calculator →</a>
            <a class="btn btn-sm btn-ghost" href="/en/peak.html">Overheat score →</a>
          </div>

          <h2 id="what">1. What the line averages</h2>
          <p>
            The 200-week moving average is the plain average of the last 200 weekly closes. 200 weeks is 1,400 days,
            about three years and ten months — almost exactly one halving cycle. That is why it clears out short-term
            noise and shows the centre price of the whole cycle. In December 2026 the line sits near <strong>$65,000</strong>
            and is still rising slowly.
          </p>
          <blockquote>
            <p>200W MA = sum of the last 200 weekly closes ÷ 200</p>
          </blockquote>
          <p>
            One property matters more than any other: <strong>each week the close from 200 weeks ago drops out and this
            week's close goes in.</strong> The weekly change is therefore:
          </p>
          <blockquote>
            <p>Weekly change = (this week's close − the close 200 weeks ago) ÷ 200</p>
          </blockquote>
          <p>
            In December 2026 the close dropping out is from early 2023, around $25,000. If this week's close is $46,000,
            the line rises by (46,000 − 25,000) ÷ 200 = <strong>$105</strong> in a week, and by about
            <strong>$5,460</strong> over a year at the same rate. Check it the other way: price can sit still at $46,000
            while the line climbs from $65,000 toward $70,000. Since 2020 the line has effectively never fallen.
          </p>
          <div class="callout">
            <h3>The trap this creates</h3>
            <p>
              Because the line rises, <strong>price can fall below it without falling.</strong> "Buy when price touches
              the line" can trigger while price is flat. Half of the reason the line looks like support is this
              mechanical rise — and the same mechanism can end a "break" without any rally at all.
            </p>
          </div>

          <h2 id="multiple">2. Reading it as a multiple: 0.63× and 2.31×</h2>
          <p>
            On a linear chart, fifteen years of a hundredfold rise flatten the recent range and distort the distance.
            So practitioners use <strong>price ÷ 200-week MA</strong>, the 200-week multiple.
          </p>
          <blockquote>
            <p>200-week multiple = price ÷ 200-week moving average</p>
          </blockquote>
          <p>
            Worked example: line $65,000, price $40,832 → 40,832 ÷ 65,000 = <strong>0.63×</strong>. The distance below the
            line is 1 − 0.63 = <strong>-37%</strong>. If price were $150,000 the multiple would be 2.31×, and 2.31× is
            exactly what it was at the October 2025 high of $126,080.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">200-week multiple at each cycle peak</caption>
              <thead>
                <tr><th scope="col">Point</th><th scope="col">Price</th><th scope="col">200W multiple</th><th scope="col">What followed</th></tr>
              </thead>
              <tbody>
                <tr><td>December 2017 peak</td><td>$19,783</td><td>About 15×</td><td>-84% by December 2018</td></tr>
                <tr><td>November 2021 peak</td><td>$69,000</td><td>About 3.8×</td><td>-78% by November 2022</td></tr>
                <tr><td>October 2025 peak</td><td>$126,080</td><td>2.31×</td><td>-67.6% so far</td></tr>
                <tr class="is-current"><td>December 2026</td><td>$40,832</td><td>0.63×</td><td>37% below the line</td></tr>
              </tbody>
            </table>
            <div class="table-note">Multiples move with the line's own value and with the exchange and weekly cutoff you use; expect a few per cent of difference between sources.</div>
          </div>
          <p>
            The upper end of this table fell three cycles in a row: 15× → 3.8× → 2.31×. The lower end is just as
            important. In December 2018 price touched the line (about 1×) and turned; in 2022 it went more than 30%
            below. The floor is not fixed, so "below 1× is the bottom" was, in 2022, a rule that asked you to sit
            through another 30% decline.
          </p>

          <h2 id="history">3. Every break below the line</h2>
          <p>
            On weekly closes, about 9% of all weeks have closed below the 200-week average, and those weeks clump into
            a few episodes.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Episodes when Bitcoin closed below its 200-week moving average</caption>
              <thead>
                <tr><th scope="col">Period</th><th scope="col">Duration</th><th scope="col">Deepest break</th><th scope="col">Result</th></tr>
              </thead>
              <tbody>
                <tr><td>2015</td><td>Two 2–3 week spells</td><td>Within -2%</td><td>End of the bear market, then a rally</td></tr>
                <tr><td>December 2018</td><td>Effectively a touch</td><td>Level with the line</td><td>The low passed without a real break</td></tr>
                <tr><td>March 2020</td><td>1 week</td><td>About -3%</td><td>COVID crash, recovered in weeks</td></tr>
                <tr><td>June–July 2022</td><td>About 6 weeks</td><td>-20% area</td><td>Prelude to further decline</td></tr>
                <tr><td>Aug 2022 – Mar 2023</td><td>About 30 weeks</td><td>More than -30%</td><td>Longest and deepest break on record</td></tr>
                <tr><td>H2 2023</td><td>Three spells of 2–6 weeks</td><td>Within -7%</td><td>Repeated short breaks</td></tr>
                <tr class="is-current"><td>2026</td><td>Several</td><td>Double digits below at the November low</td><td>In progress</td></tr>
              </tbody>
            </table>
            <div class="table-note">Weekly closes. The line's position and the size of any break move a little with the exchange used.</div>
          </div>
          <p>Three things follow.</p>
          <ul>
            <li><strong>The line does not guarantee a bottom.</strong> From August 2022 to March 2023 price stayed below it for about 30 weeks and went more than 30% below at the worst point. Anyone who bought "because it is the line" waited months.</li>
            <li><strong>Short breaks are common.</strong> 2015, 2020 and 2023 breaks ended within weeks. The problem is that there is no way to tell the two kinds apart in advance.</li>
            <li><strong>The 2018 low is the one support case everyone quotes</strong> — a marginal touch and turn. One example became a rule, and the rule became "the 200-week never breaks".</li>
          </ul>

          <h2 id="why">4. Why it became famous — and the statistics trap</h2>
          <p>
            Because it worked, in hindsight. Buying below the line and waiting a year usually produced a higher price,
            and some analyses put the median outcome near a double. But that statistic counts weekly closes that overlap
            by days, not independent events. What has actually been tested is a handful of episodes in three different
            periods — a sample of fewer than five.
          </p>
          <p>
            A second trap is <strong>survivorship</strong>. The statistic only holds because Bitcoin survived. Dozens of
            structurally similar assets existed in 2014 and most of them disappeared. Their "buy below the 200-week"
            outcomes are not in the sample.
          </p>

          <h2 id="mayer">5. Not the same as the Mayer Multiple</h2>
          <p>
            The <strong>Mayer Multiple</strong> divides price by the 200-<em>day</em> average. The 200-week line covers
            three years and ten months; the 200-day covers six to seven months. The Mayer Multiple therefore moves far
            faster and uses different thresholds.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">200-week multiple compared with the Mayer Multiple</caption>
              <thead>
                <tr><th scope="col">Measure</th><th scope="col">200-week multiple</th><th scope="col">Mayer Multiple (200-day)</th></tr>
              </thead>
              <tbody>
                <tr><td>Averaging window</td><td>1,400 days</td><td>200 days</td></tr>
                <tr><td>Overheated</td><td>3× and above (15× in 2017)</td><td>2.4× and above</td></tr>
                <tr><td>Cheap</td><td>Below 1×</td><td>0.8× and below</td></tr>
                <tr><td>December 2026</td><td>0.63×</td><td>0.61×</td></tr>
                <tr><td>Use</td><td>Position in the whole cycle</td><td>Short-term heat or freeze</td></tr>
              </tbody>
            </table>
            <div class="table-note">The Mayer Multiple is Trace Mayer's measure, with 2.4× as its long-standing overheated threshold.</div>
          </div>
          <p>
            Both readings being low at once — as now — means long and short averages agree that price is below trend.
            That is unusual, but it does not time a turn: the same combination held for months in 2022.
          </p>

          <h2 id="how-to-use">6. Using it in practice</h2>
          <h3>① A zone marker, not a buy signal</h3>
          <p>
            Being below the line does not mean "cheap"; it means "historically unusual". Plan for the zone to last
            30 weeks. Counting <strong>weeks below the line</strong> is more useful than the touch itself: week two and
            week thirty are different situations.
          </p>
          <h3>② Record depth and duration together</h3>
          <p>
            Note whether the break is -5% or -30%, and whether it is week two or week thirty. The
            <a href="/en/guides/bitcoin-mdd-bear-market.html">MDD</a> measures the depth from the high; the 200-week
            break measures how unusual that decline is against the average. Together they separate "shallow but long"
            from "short and violent".
          </p>
          <h3>③ Keep spot and leverage apart</h3>
          <p>
            Using this line as a reason to lever up is dangerous. In a 2022-type break liquidation arrives first and
            recovery comes after. A 3× product is wiped out at -33%, so a -30% break is already outside its survival
            range. Staged spot buying and leveraged entries can use the same signal and end in opposite places.
          </p>
          <h3>④ Watch the slope</h3>
          <p>
            If the line is rising, the same price gives a lower multiple next month. If it flattens, recovering the
            multiple depends entirely on price. The line is still rising in 2026, but less steeply than in 2021.
          </p>
          <h3>⑤ Keep a five-column log</h3>
          <p>
            Date / price / 200W MA / multiple / weeks below. Two rows make the point: 21 November 2026 (price $55,149,
            0.86×, week 3) and 5 December 2026 (price $40,832, 0.63×, week 7). The multiple got worse while the line
            itself rose about $900; a log makes that visible in a way a single number cannot.
          </p>

          <h2 id="limits">7. Limits and exceptions</h2>
          <ul>
            <li><strong>The sample is about five.</strong> Bitcoin is barely fifteen years old, so only three bear markets have tested this line.</li>
            <li><strong>Definitions differ.</strong> Exchange closes and weekly cutoffs move the line by a few per cent.</li>
            <li><strong>It lags.</strong> A four-year average describes what already happened; it does not announce a turn.</li>
            <li><strong>Its own rise creates signals.</strong> A flat market can produce a "break", so "price fell through the line" can be the wrong description.</li>
            <li><strong>ETFs may change the comparison.</strong> Institutional inflows can keep price above the average for longer than the old sample suggests.</li>
            <li><strong>It does not transfer.</strong> The statistics come from the early price structure of a growth asset.</li>
          </ul>

          <h2 id="faq">8. Frequently asked questions</h2>
          <div class="faq-block">
            <div class="faq-item">
              <h3>Is the 200-week moving average support?</h3>
              <p>It is a reference zone, not support. It held briefly in 2015 and 2020, but from August 2022 to March 2023 price stayed below it for about 30 weeks and went more than 30% below at the worst point. "Buy on the touch" lost heavily in 2022.</p>
            </div>
            <div class="faq-item">
              <h3>What multiple marks a top?</h3>
              <p>There is no fixed number. The peaks printed about 15× in 2017, 3.8× in 2021 and 2.31× in 2025. Higher means more stretched, but the ceiling has fallen each cycle, so a fixed "sell at 3×" rule did not work in the last two.</p>
            </div>
            <div class="faq-item">
              <h3>How is this different from the Mayer Multiple?</h3>
              <p>The window: 1,400 days versus 200 days. The 200-week multiple places the price within the whole cycle, the Mayer Multiple measures six to seven months of heat. Their thresholds differ too — 3× versus 2.4× for overheated.</p>
            </div>
            <div class="faq-item">
              <h3>Is buying below the 200-week line always profitable?</h3>
              <p>No. It usually worked in the past, but the sample is about three episodes and the statistic counts overlapping weeks. In 2022 price fell another 30% below the line and took more than a year to recover. Buy in stages, with money you can leave alone.</p>
            </div>
          </div>

          <h2 id="checklist">9. What to check in this cycle</h2>
          <p>
            After the October 2025 high ($126,080) price closed below the line several times, and the December 2026 low
            ($40,832) sits 37% under it. Once again the line did not act as support. Four things to check now:
            ① the gap between price and the line (%), ② weeks spent below it, ③ whether the line is still rising,
            ④ whether <a href="/en/guides/mvrv-z-score.html">MVRV Z-Score</a> and the
            <a href="/en/guides/puell-multiple.html">Puell Multiple</a> point the same way.
          </p>
          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/#bottom-score">See the live multiple →</a>
            <a class="btn btn-sm btn-ghost" href="/en/halving.html">Halving and four-year clock →</a>
            <a class="btn btn-sm btn-ghost" href="/en/strategies.html">Strategy backtests →</a>
          </div>
          <p>
            The conclusion is simple. The 200-week line tells you <strong>how far the market has stretched from its
            average</strong>; it does not tell you where the bottom is. Holding that distinction is enough to use it
            safely.
          </p>

          <p class="article-foot-meta"><span class="upd">Last updated: 2026-12-10</span><span>Educational reference only — not financial or investment advice.</span></p>

          <div class="disclaimer-box">
            <strong>Important</strong> — This article is analysis for information only, not a recommendation to buy or
            sell any asset. Moving averages and break depths differ by exchange and data provider; figures here are
            reference values from public sources. Crypto assets can lose their entire value; every decision and its
            consequences are yours.
          </div>
        </div>

        <div class="related">
          <h2>Read next</h2>
          <div class="related-list">
            <a class="related-item" href="/en/guides/bitcoin-mdd-bear-market.html"><span>GUIDE 01</span><strong>Bitcoin MDD: drawdown and the gain recovery takes</strong></a>
            <a class="related-item" href="/en/guides/mvrv-z-score.html"><span>GUIDE 06</span><strong>MVRV Z-Score: formula, readings and this cycle</strong></a>
            <a class="related-item" href="/en/guides/puell-multiple.html"><span>GUIDE 03</span><strong>Puell Multiple and miner capitulation</strong></a>
            <a class="related-item" href="/en/guides/dca-vs-dip-buying.html"><span>GUIDE 20</span><strong>DCA vs buying the crash: 624 weeks of data</strong></a>
            <a class="related-item" href="/en/#bottom-score"><span>TOOL</span><strong>See the multiple in the bottom score</strong></a>
          </div>
        </div>
      </article>

      <aside>
        <nav class="toc" aria-label="Contents">
          <h4>Contents</h4>
          <ul>
            <li><a href="#what">1. What it averages</a></li>
            <li><a href="#multiple">2. Reading the multiple</a></li>
            <li><a href="#history">3. Every break below</a></li>
            <li><a href="#why">4. The statistics trap</a></li>
            <li><a href="#mayer">5. Versus the Mayer Multiple</a></li>
            <li><a href="#how-to-use">6. In practice</a></li>
            <li><a href="#limits">7. Limits and exceptions</a></li>
            <li><a href="#faq">8. FAQ</a></li>
            <li><a href="#checklist">9. What to check now</a></li>
          </ul>
        </nav>
        <div class="cta-box">
          <strong>How far from the average?</strong>
          <p class="small muted mt-1 mb-0">The bottom score shows price ÷ 200-week average next to drawdown, MVRV and sentiment.</p>
          <p class="mt-1 mb-0"><a href="/en/#bottom-score">Open the bottom score →</a></p>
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
          <p class="article-updated">Last updated: 2026-12-09</p>
          <p class="article-note-line">Educational reference only — not financial or investment advice.</p>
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
            Take the October 2025 high of <strong>$126,080</strong> and the low confirmed on 5 December 2026 of
            <strong>$40,832</strong>. The width of the move is 126,080 − 40,832 = <strong>$85,248</strong>.
          </p>

          <div class="table-wrap">
            <table class="data">
              <caption class="visually-hidden">Fibonacci levels for a high of $126,080 and a low of $40,832</caption>
              <thead>
                <tr><th scope="col">Ratio</th><th scope="col">Rebound target (from the low)</th><th scope="col">Support (from the high)</th><th scope="col">Meaning</th></tr>
              </thead>
              <tbody>
                <tr><td>0.236</td><td>$60,951</td><td>$105,961</td><td>Shallow retracement</td></tr>
                <tr><td>0.382</td><td>$73,397</td><td>$93,515</td><td>First target</td></tr>
                <tr><td>0.5</td><td>$83,456</td><td>$83,456</td><td>Midpoint (the crossover)</td></tr>
                <tr><td><strong>0.618</strong></td><td><strong>$93,515</strong></td><td><strong>$73,397</strong></td><td><strong>Golden zone</strong></td></tr>
                <tr><td>0.786</td><td>$107,837</td><td>$59,075</td><td>Deep retracement</td></tr>
              </tbody>
            </table>
            <div class="table-note">Example calculated on 5 December 2026. The calculators convert to KRW at the live rate.</div>
          </div>

          <p>
            The table shows a neat property: <strong>the 0.382 rebound level ($73,397) and the 0.618 support level are the
            same price</strong>. That is arithmetically inevitable (1 − 0.618 = 0.382). It is why people speak of the
            "0.382–0.618 zone", and why price often decides direction inside it.
          </p>
          <p>
            With price at $47,184, reaching the 0.236 target takes about +29%, the 0.382 about +56% and the 0.618 about
            +98%. On paper that looks attractive; there is no guarantee any of them is reached. Fibonacci levels are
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

          <p class="article-foot-meta"><span class="upd">Last updated: 2026-12-09</span><span>Educational reference only — not financial or investment advice.</span></p>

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
            <span>About 11 minutes</span>
          </div>
          <p class="article-updated">Last updated: 2026-12-10</p>
          <p class="article-note-line">Educational reference only — not financial or investment advice.</p>
        </header>

        <div class="article-body">
          <p>
            The peak of a Bitcoin cycle has arrived <strong>12 to 18 months after each halving</strong>: 12.2 months
            after the 2012 halving, 17.3 after 2016, 18.0 after 2020 and 17.6 after 2024. This guide checks those dates
            in days, shows how the supply maths has shrunk to a rounding error, lists the signals that turn before the
            peak, and works through the next halving's calendar. It ends with what the calendar is good for and the
            exceptions that break it.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/halving.html">Open the halving countdown →</a>
            <a class="btn btn-sm btn-ghost" href="/en/peak.html">Overheat score →</a>
            <a class="btn btn-sm btn-ghost" href="/en/#mdd">MDD calculator →</a>
          </div>

          <h2 id="history">1. Four halvings, exact dates</h2>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Halving dates, price at the halving and months to the cycle peak</caption>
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
            <div class="table-note">Prices are approximate closing values on the halving day. The peak multiple is measured from the halving price, not from the previous low.</div>
          </div>
          <p>
            The first cycle was short at about 12 months; the next three were 17–18 months, so "12 to 18 months" is the
            band that contains all four. In the other direction, <strong>peak to low</strong> took 363–406 days: 406 days
            from the 2013 peak to the 2015 low, 363 from 2017 to 2018, and 376 from 2021 to 2022.
          </p>

          <h2 id="verify">2. How the month counts are verified</h2>
          <p>
            "17.6 months" is the gap between the halving and the peak divided by 30.4 days. Run the arithmetic yourself:
          </p>
          <blockquote>
            <p>Months taken = (peak date − halving date) ÷ 30.4</p>
          </blockquote>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Checking the days and months from each halving to its peak</caption>
              <thead>
                <tr><th scope="col">Period</th><th scope="col">Days</th><th scope="col">÷ 30.4</th><th scope="col">Quoted</th></tr>
              </thead>
              <tbody>
                <tr><td>28 Nov 2012 → 4 Dec 2013</td><td>371</td><td>12.20</td><td>12.2 months</td></tr>
                <tr><td>9 Jul 2016 → 17 Dec 2017</td><td>526</td><td>17.30</td><td>17.3 months</td></tr>
                <tr><td>11 May 2020 → 10 Nov 2021</td><td>548</td><td>18.03</td><td>18.0 months</td></tr>
                <tr><td>20 Apr 2024 → 6 Oct 2025</td><td>534</td><td>17.57</td><td>17.6 months</td></tr>
              </tbody>
            </table>
            <div class="table-note">Calendar days. A leap year shifts the same "18 months" by two or three days.</div>
          </div>
          <p>
            Three of the four sit in a 17–18 month cluster. The mean is (371+526+548+534) ÷ 4 = 494.8 days, about
            16.3 months, dragged down by the short first cycle; the median is (526+534) ÷ 2 = 530 days, 17.4 months.
            The <strong>range</strong> describes the data better than the mean does.
          </p>
          <p>
            And the range is wide: 12 months versus 18 months is half a year. A rule that says "sell 18 months after the
            halving" would have missed the 2012 peak entirely and bought into a 30% decline in 2013. That is why the
            calendar is a set of boundaries, not a trade date.
          </p>

          <h2 id="why">3. Why four years — mechanics and arithmetic</h2>
          <p>
            Bitcoin produces a block roughly every ten minutes, and the reward halves every 210,000 blocks.
            210,000 × 10 minutes = 2.1 million minutes = 1,458 days, about four years. Less new supply means less
            selling pressure, a higher break-even price for miners, and a narrative that attracts demand.
          </p>
          <p>
            Do the issuance maths. 24 hours ÷ 10 minutes = 144 blocks a day; × 365 = 52,560 blocks a year. At the current
            3.125 BTC reward that is <strong>164,250 BTC a year</strong>; after the next halving, at 1.5625 BTC, it is
            <strong>82,125 BTC</strong>. Against a supply near 19.8 million coins, annual inflation is about 0.83% now
            and about 0.41% after 2028.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Block reward, annual issuance and inflation by era</caption>
              <thead>
                <tr><th scope="col">Era</th><th scope="col">Block reward</th><th scope="col">Issued per year</th><th scope="col">Annual inflation</th></tr>
              </thead>
              <tbody>
                <tr><td>2020–2024</td><td>6.25 BTC</td><td>328,500 BTC</td><td>About 1.7%</td></tr>
                <tr class="is-current"><td>2024–2028</td><td>3.125 BTC</td><td>164,250 BTC</td><td>About 0.83%</td></tr>
                <tr><td>2028–2032</td><td>1.5625 BTC</td><td>82,125 BTC</td><td>About 0.41%</td></tr>
              </tbody>
            </table>
            <div class="table-note">Block time is not exactly ten minutes; faster blocks issue slightly more.</div>
          </div>
          <p>
            The table shows the halving's influence falling to an eighth over four cycles: annual issuance was more than
            20% of supply in 2012 and is under 1% now. Since 2024 many analysts argue that price is set more by
            liquidity, rates and ETF flows than by the halving. The 2024–2025 peak multiple of about 2×, against 8× to
            94× before, is consistent with that view.
          </p>
          <div class="callout">
            <h3>Four observations, not a law</h3>
            <p>
              A peak after every halving is a pattern, not a guarantee. Use the cycle to decide <strong>when to be
              careful</strong>, and decide buying and selling with indicators and written rules.
            </p>
          </div>

          <h2 id="signals">4. The signals that turn before the top</h2>
          <p>
            The calendar says "around when", not "which day". In the record, the turn showed up as these signals firing
            in roughly this order.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Signals seen at cycle turns and how to check them</caption>
              <thead>
                <tr><th scope="col">Signal</th><th scope="col">Overheated when</th><th scope="col">Character</th></tr>
              </thead>
              <tbody>
                <tr><td>MVRV Z-Score</td><td>7 or more (9s in 2017, 7s in 2021)</td><td>On-chain; cools first at the top</td></tr>
                <tr><td>200-week multiple</td><td>3× or more (15× in 2017, 3.8× in 2021, 2.31× in 2025)</td><td>Distance from the long trend</td></tr>
                <tr><td>Pi Cycle Top</td><td>111-day MA &gt; 350-day MA × 2</td><td>Lagging; often fires last</td></tr>
                <tr><td>Fear &amp; Greed</td><td>80 or more (extreme greed)</td><td>Sentiment; stays in a band for weeks</td></tr>
                <tr><td>Perp funding</td><td>0.05% or more per 8 hours</td><td>Leverage heat, fuel for a crash</td></tr>
                <tr><td>Trend break</td><td>Below the 50-week MA, -20% from the high</td><td>Price; late but certain</td></tr>
              </tbody>
            </table>
            <div class="table-note">Readings differ by provider. The <a href="/en/peak.html">peak dashboard</a> combines seven indicators into one score.</div>
          </div>
          <p>
            At the 2021 top MVRV, the 200-week multiple and Pi Cycle Top all fired. The 2025 top was different: MVRV was
            in the 3s, the 200-week multiple was 2.31×, and Pi Cycle Top never fired. The same model's overheat score
            read 100% in 2017, 92% in 2021 and <strong>65% in 2025</strong>.
          </p>
          <p>
            That difference matters: <strong>"sell when the indicators are hot" alone did not catch the 2025 top.</strong>
            Price rules did — -20% from the high and a 50-week break. Keep signals on both sides: indicators for the
            early warning, price for the confirmation.
          </p>

          <h2 id="now">5. Where this cycle stands</h2>
          <p>
            From the 20 April 2024 halving to 10 December 2026 is <strong>964 days (month 31.7)</strong>. The peak
            ($126,080) came on day 534, on 6 October 2025, and the low ($40,832) came 425 days later, on 5 December 2026. That is beyond the
            363–406 day window in which all three previous lows formed, and the drawdown is -67.6%.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Peak to low duration and drawdown by cycle</caption>
              <thead>
                <tr><th scope="col">Period</th><th scope="col">High</th><th scope="col">Low</th><th scope="col">Days</th><th scope="col">Drawdown</th></tr>
              </thead>
              <tbody>
                <tr><td>2013–2015</td><td>$1,163</td><td>$152</td><td>406</td><td>−86.9%</td></tr>
                <tr><td>2017–2018</td><td>$19,783</td><td>$3,122</td><td>363</td><td>−84.2%</td></tr>
                <tr><td>2021–2022</td><td>$69,000</td><td>$15,476</td><td>376</td><td>−77.6%</td></tr>
                <tr class="is-current"><td>2025–now</td><td>$126,080</td><td>$40,832</td><td>425 (in progress)</td><td>−67.6%</td></tr>
              </tbody>
            </table>
            <div class="table-note">Intraday high and low; on daily closes the drawdown is 1–2 points smaller.</div>
          </div>
          <p>
            All three earlier declines lasted about a year, with the low arriving 12–14 months after the peak. Each
            contained several 20–30% rallies, and treating those as a new trend is how cash runs out early. A rally
            that fails to reclaim the old high is best read as continuation.
          </p>
          <p>
            This cycle is the longest (425 days) and the shallowest (-67.6%). The change is not that both shrank, but
            that <strong>time stretched while depth compressed</strong>. A larger market with institutional flows
            plausibly produces long grinds instead of crashes, but that explanation is not settled.
          </p>

          <h2 id="next">6. The next halving and the next peak window</h2>
          <p>
            The next halving is 210,000 blocks away. Multiply the remaining blocks by the average block time. The 2024
            halving was block 840,000, so the next is 1,050,000: 210,000 × 10 minutes = 2.1 million minutes = 1,458 days
            ≈ 4.0 years, putting it in <strong>mid-April 2028</strong>, with the reward cut from 3.125 to 1.5625 BTC.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Next halving and candidate peak windows</caption>
              <thead>
                <tr><th scope="col">Item</th><th scope="col">Estimate</th><th scope="col">Basis</th></tr>
              </thead>
              <tbody>
                <tr><td>Next halving</td><td>Mid-April 2028</td><td>210,000 blocks × 10 min = 1,458 days</td></tr>
                <tr><td>Peak window (12 months)</td><td>Around April 2029</td><td>2012 cycle: 371 days</td></tr>
                <tr><td>Peak window (18 months)</td><td>Around October 2029</td><td>2020 cycle: 548 days</td></tr>
                <tr><td>Low window (peak + 12–14 months)</td><td>First half of 2030</td><td>Past declines: 363–406 days</td></tr>
              </tbody>
            </table>
            <div class="table-note">Estimates only. They do not promise a price or a date.</div>
          </div>
          <p>
            Applying the 12–18 month band gives a peak window of <strong>April to October 2029</strong>. That assumes
            ten-minute blocks: a surge in hashrate brings the halving forward, a miner exodus delays it.
          </p>

          <h2 id="use">7. How to use the calendar</h2>
          <ol>
            <li><strong>Use it for boundaries</strong> — check overheat indicators weekly from month 12, and reduce new buying after month 18.</li>
            <li><strong>Do not aim at one peak</strong> — split sales into three or more stages with written prices and weights (<a href="/en/guides/profit-taking-playbook.html">the staged-selling manual</a>).</li>
            <li><strong>Keep a price rule</strong> — for weak-signal tops like 2025, pre-write -20% from the high and a 50-week break.</li>
            <li><strong>Fund the wait</strong> — peak to low has taken over a year. Decide the cash weight in advance.</li>
            <li><strong>Include tax</strong> — staged selling lands in different tax years. Korea's crypto tax start date has been deferred; see the <a href="/en/guides/crypto-tax-22-percent-guide.html">22% guide</a>.</li>
          </ol>

          <h2 id="limits">8. When to be careful — limits and exceptions</h2>
          <ul>
            <li><strong>Four observations.</strong> This is pattern-watching, not statistics, and a cycle outside the band is easy to label an exception after the fact.</li>
            <li><strong>The halving's weight has fallen.</strong> With issuance below 1% of supply, ETF and institutional flows may matter more.</li>
            <li><strong>Dates move with block speed.</strong> Hashrate changes shift the halving by weeks, and every candidate peak date with it.</li>
            <li><strong>Past indicator readings are approximations.</strong> MVRV and Puell differ by provider, and so do overheat models.</li>
            <li><strong>This cycle already broke the rule.</strong> At 425 days peak-to-low it is the longest on record; reading "one year to the bottom" literally led to a wrong call in early 2026.</li>
          </ul>

          <h2 id="faq">9. Frequently asked questions</h2>
          <div class="faq-block">
            <div class="faq-item">
              <h3>Exactly how many months from a halving to the peak?</h3>
              <p>There is no exact number, only a range. The four readings were 12.2, 17.3, 18.0 and 17.6 months — median about 17.4, mean about 16.3. A four-month spread makes a specific date a poor trade trigger.</p>
            </div>
            <div class="faq-item">
              <h3>When is the next Bitcoin halving?</h3>
              <p>Around mid-April 2028. The 2024 halving was block 840,000 and the next is 1,050,000, so 210,000 blocks at ten minutes each is 1,458 days. Block speed moves it by a few weeks.</p>
            </div>
            <div class="faq-item">
              <h3>Does the halving still move price?</h3>
              <p>Historically reduced issuance lowered selling pressure. Today annual issuance is about 0.83% of supply and will fall to 0.41% after 2028. Most analysts now rank ETF flows and interest rates above it.</p>
            </div>
            <div class="faq-item">
              <h3>Can I trade on the cycle alone?</h3>
              <p>Not advised. The 2025 top scored 65% on overheat and the 2026 low took a record 425 days. Use the calendar to decide when to pay attention, and indicators plus written rules to decide what to do.</p>
            </div>
          </div>

          <h2 id="checklist">10. What to check now</h2>
          <p>
            Month 31.7 of the fourth cycle, in the back half where lows form. Check ① the block height and days to the
            next halving, ② 425 days and -67.6% from the high, ③ where the current phase sits on the
            <a href="/en/halving.html">four-year clock</a>, and ④ whether the overheat score has fallen to 25 or below.
          </p>
          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/halving.html">Halving countdown and cycle clock →</a>
            <a class="btn btn-sm btn-ghost" href="/en/strategies.html">Cycle strategy backtests →</a>
            <a class="btn btn-sm btn-ghost" href="/en/#cycles">Past cycle table →</a>
          </div>

          <p class="article-foot-meta"><span class="upd">Last updated: 2026-12-10</span><span>Educational reference only — not financial or investment advice.</span></p>

          <div class="disclaimer-box">
            <strong>Important</strong> — This article is analysis for information only and not investment advice. Cycle
            theory is a hypothesis drawn from past observation and does not guarantee the future. Crypto assets can lose
            their entire value; every decision and its consequences are yours.
          </div>
        </div>

        <div class="related">
          <h2>Read next</h2>
          <div class="related-list">
            <a class="related-item" href="/en/guides/bitcoin-mdd-bear-market.html"><span>GUIDE 01</span><strong>Bitcoin MDD: every bear market on one basis</strong></a>
            <a class="related-item" href="/en/guides/profit-taking-playbook.html"><span>GUIDE 19</span><strong>Taking profit in three stages</strong></a>
            <a class="related-item" href="/en/guides/halving-cycle-etf.html"><span>GUIDE 05</span><strong>Does the four-year cycle survive ETFs?</strong></a>
            <a class="related-item" href="/en/guides/cycle-return-multiple.html"><span>GUIDE 15</span><strong>Cycle return multiples: 567× to 8×</strong></a>
            <a class="related-item" href="/en/halving.html"><span>TOOL</span><strong>Halving countdown and four-year clock</strong></a>
          </div>
        </div>
      </article>

      <aside>
        <nav class="toc" aria-label="Contents">
          <h4>Contents</h4>
          <ul>
            <li><a href="#history">1. Four halvings</a></li>
            <li><a href="#verify">2. Checking the months</a></li>
            <li><a href="#why">3. Why four years</a></li>
            <li><a href="#signals">4. Signals at the turn</a></li>
            <li><a href="#now">5. This cycle</a></li>
            <li><a href="#next">6. Next halving</a></li>
            <li><a href="#use">7. Using the calendar</a></li>
            <li><a href="#limits">8. Limits and exceptions</a></li>
            <li><a href="#faq">9. FAQ</a></li>
            <li><a href="#checklist">10. What to check now</a></li>
          </ul>
        </nav>
        <div class="cta-box">
          <strong>Where are we in the cycle?</strong>
          <p class="small muted mt-1 mb-0">The clock shows days since the halving, the current phase and what each past cycle did next.</p>
          <p class="mt-1 mb-0"><a href="/en/halving.html">Open the cycle clock →</a></p>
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
            <span>About 13 minutes</span>
          </div>
          <p class="article-updated">Last updated: 2026-12-10</p>
          <p class="article-note-line">Educational reference only — not financial or investment advice.</p>
        </header>

        <div class="article-body">
          <p>
            The most common way to lose money in Bitcoin is not failing to buy — it is <strong>failing to sell</strong>.
            Set one price as "the top" and a cycle arrives that never reaches it, as 2025 did; or it reaches it and the
            fear of missing more keeps the position intact. This guide turns selling into a <strong>three-stage
            procedure</strong> with written conditions, then prices three choices side by side so you can see what the
            rules would have produced. The aim is not selling at the high; it is being able to sell when you should.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/peak.html">Open the staged-selling simulator →</a>
            <a class="btn btn-sm btn-ghost" href="/en/strategies.html">Compare strategies →</a>
            <a class="btn btn-sm btn-ghost" href="/en/#mdd">MDD calculator →</a>
          </div>

          <h2 id="stage1">1. Stage 1 · Plan: five things to settle before you sell</h2>
          <p>
            Write the plan <strong>before you buy</strong>, not while price is rising — that is when judgement leans
            optimistic.
          </p>
          <h3>① Put a number, not a percentage, on the goal</h3>
          <p>
            "Recover the principal at 2×" in money terms. Percentages feel different as the account grows; amounts
            connect to life plans. Example: 10 million won in, take the 10 million won out at 20 million. Write the
            <strong>after-tax, after-fee</strong> amount next to it, so a disappointing net figure does not tempt you to
            break the rule at the moment of selling.
          </p>
          <h3>② Split the position into three blocks</h3>
          <p>
            <strong>30% · 30% · 40%</strong> is the common split: the first two lock in profit, the last 40% is the part
            that leaves when the trend breaks. If holding through the first sale would keep you awake, use 40·30·30.
            There is no correct weight — only one you will actually follow.
          </p>
          <h3>③ Write each stage's conditions on both sides — indicator and price</h3>
          <p>
            Indicators alone sold nothing at a weak top like 2025; prices alone leave targets that are never touched.
            Put both into every stage.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Conditions and weights for a three-stage exit</caption>
              <thead>
                <tr><th scope="col">Stage</th><th scope="col">Indicator test (any one)</th><th scope="col">Price test (any one)</th><th scope="col">Sell</th></tr>
              </thead>
              <tbody>
                <tr><td><strong>1st</strong></td><td>Overheat score 65+, Fear &amp; Greed 80+</td><td>+30% over the previous high, 3× the 200-week line</td><td>30%</td></tr>
                <tr><td><strong>2nd</strong></td><td>Overheat 80+, MVRV Z 7+, Pi Cycle Top fires</td><td>+60% over the previous high, 3.5× the 200-week line</td><td>30%</td></tr>
                <tr><td><strong>3rd</strong></td><td>Overheat 80+ and three straight weekly declines</td><td>-20% from the high, break of the 50-week MA</td><td>40%</td></tr>
              </tbody>
            </table>
            <div class="table-note">Illustrative values. Replace them with your own in the <a href="/en/peak.html">peak dashboard</a>.</div>
          </div>
          <h3>④ Work out tax and fees in advance</h3>
          <p>
            For a Korean resident, crypto income tax is deferred and the statute currently starts on 1 January 2027.
            Once in force it allows a 2.5 million won deduction and taxes the rest at <strong>22%</strong> including
            local tax. A US-listed spot ETF already falls under capital gains at 22%, with overseas gains and losses
            netted within the same year.
          </p>
          <p>
            The practical detail is that <strong>the 2.5 million won allowance resets every year</strong>. Splitting a
            sale between December and January uses it twice — worth checking before dumping everything at year end.
            Structures differ by year and filing duty, so confirm with a tax professional on large amounts.
          </p>
          <h3>⑤ Build the record sheet</h3>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">A staged-sale record sheet</caption>
              <thead>
                <tr><th scope="col">Date</th><th scope="col">Stage</th><th scope="col">Condition</th><th scope="col">Size</th><th scope="col">Price</th><th scope="col">Proceeds</th><th scope="col">Left</th></tr>
              </thead>
              <tbody>
                <tr><td>20 Oct 2025</td><td>1st</td><td>Overheat 65</td><td>0.30</td><td>$118,000</td><td>$35,400</td><td>0.70</td></tr>
                <tr><td>24 Nov 2025</td><td>3rd</td><td>-20% from high</td><td>0.40</td><td>$100,864</td><td>$40,346</td><td>0.30</td></tr>
                <tr><td>—</td><td>Skipped</td><td>2nd never triggered</td><td>—</td><td>—</td><td>—</td><td>0.30</td></tr>
              </tbody>
            </table>
            <div class="table-note">Illustrative figures, not an actual trade record.</div>
          </div>

          <h2 id="math">2. Three choices, priced</h2>
          <p>
            Assume one BTC held from the October 2025 high to December 2026. Prices used: the first sale at $118,000,
            the trend-break sale at $100,864 (20% below the high), and $40,832 at the low.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Hold, single target, and staged exit compared</caption>
              <thead>
                <tr><th scope="col">Approach</th><th scope="col">Fills</th><th scope="col">Proceeds</th><th scope="col">Remaining value</th><th scope="col">Total</th></tr>
              </thead>
              <tbody>
                <tr><td>Hold everything</td><td>None</td><td>$0</td><td>1.00 × $40,832 = $40,832</td><td><strong>$40,832</strong></td></tr>
                <tr><td>Single $150,000 target</td><td>None</td><td>$0</td><td>$40,832</td><td><strong>$40,832</strong></td></tr>
                <tr><td>Three stages (1st and 3rd filled)</td><td>0.30 + 0.40</td><td>$35,400 + $40,346 = $75,746</td><td>0.30 × $40,832 = $12,250</td><td><strong>$87,996</strong></td></tr>
              </tbody>
            </table>
            <div class="table-note">Before fees and tax. Average sale price = $75,746 ÷ 0.70 = $108,208.</div>
          </div>
          <p>
            Check it: an average of $108,208 is 85.8% of the $126,080 high. Not the top, but "70% of the position out
            at 86% of the high". Holding the same period produced $40,832, a difference of $47,164 — and the difference
            came from <strong>procedure, not prediction</strong>. The first sale was triggered by a written score of 65,
            the third by a written -20% rule. Both could have been written down in advance.
          </p>
          <p>
            Price the opposite case too. Had price run to $180,000 after the first sale, selling 0.30 BTC at $118,000
            would have cost 0.30 × ($180,000 − $118,000) = <strong>$18,600</strong> in foregone gains. Staged selling
            leaves money on the table by design; accepting that number in advance is what lets you follow the rule next
            cycle.
          </p>

          <h2 id="stage2">3. Stage 2 · Execute: mechanically, when the signal fires</h2>
          <p>
            Once the plan exists, execution is <strong>checking</strong>, not deciding. Pick one day a week, look at the
            <a href="/en/peak.html">overheat score</a> and price, and sell the written weight when a condition is met.
          </p>
          <h3>First — 30% when heat begins</h3>
          <p>
            Fire this at an overheat score of 65 or more, or Fear &amp; Greed at 80 or more. The purpose is
            <strong>recovering principal or locking part of the gain</strong>. The feeling that it could go higher is
            precisely this stage's signal.
          </p>
          <h3>Second — 30% when heat is extreme</h3>
          <p>
            Overheat 80+, MVRV Z 7+, or Pi Cycle Top firing. The 2017 and 2021 tops came close to these; 2025 did not.
            Assume some cycles never trigger it and design the weights so the plan still works with stages one and three.
          </p>
          <h3>Third — 40% when the trend breaks</h3>
          <p>
            This is the stage that matters. <strong>-20% from the high</strong> or a <strong>break of the 50-week
            average</strong> is a price signal, not an indicator. It arrives late, but it arrives even at a weak top. Hesitating
            here leaves the last 40% to ride down to -60%.
          </p>
          <div class="callout">
            <h3>What the 2025 top taught</h3>
            <p>
              From $126,080 on 6 October 2025 to $40,832 on 5 December 2026 is about -68%. The overheat score at the top
              was 65% — barely at the first threshold and far from the second.
              <strong>Stages one and three alone would have cleared 70% of the position above $100,000.</strong> Set only
              $150,000·$180,000·$220,000 targets instead and nothing filled at all. The weaker the indicator signal at a
              top, the more weight the price rules carry.
            </p>
          </div>
          <p>
            If stage two never triggers, fold it into stage three: sell 70% instead of 40% on the trend break. Write
            that sentence into the plan — 2025 was exactly this case.
          </p>

          <h2 id="stage3">4. Stage 3 · Afterwards: what to do once you have sold</h2>
          <h3>① Decide what happens to the remainder in advance</h3>
          <p>
            "The last 30% is never sold" or "rebuy 10% at -40%". Deciding case by case is how people end up holding a
            full position into a bear market, or selling at the low.
          </p>
          <h3>② Write the re-entry conditions</h3>
          <p>
            Re-entry is a <strong>condition</strong>, not a price: a reclaim of the 200-week line, six months of
            sideways price, an overheat score of 25 or below. Rushing back in mid-decline repeats the same loss.
          </p>
          <h3>③ Apportion the cash</h3>
          <p>
            Split proceeds into living costs, tax and reinvestment. Korean tax is paid the following May, so keep about
            20% of the sale aside. Reinvest over at least six months.
          </p>
          <h3>④ Keep the record</h3>
          <p>
            Stage, condition, price, size, proceeds. Log the cases where <strong>a condition was met and you did not
            sell</strong> — that is the entry that makes the next decision faster.
          </p>

          <h2 id="reinvest">5. Putting the proceeds back to work</h2>
          <p>
            The point of taking profit is not holding cash forever; it is <strong>buying power for the next
            cycle</strong>. Re-entering at the start of a decline wastes the sale, so wait for three things together:
          </p>
          <ul>
            <li><strong>Price</strong> — 50% or more below the old high, or under the 200-week average.</li>
            <li><strong>Time</strong> — at least six months from the peak; past lows came 12–14 months after it.</li>
            <li><strong>Indicator</strong> — overheat score 25 or below, Fear &amp; Greed 20 or below, or MVRV Z near zero.</li>
          </ul>
          <p>
            Split the cash into thirds. A worked example: $100,000 into $33,333 at $53,000, $46,000 and $38,000 buys
            0.6289 + 0.7246 + 0.8772 = 2.2307 BTC, an average of <strong>$44,830</strong>. All-in at the $40,832 low
            would have bought 2.4490 BTC, so in this example the all-in wins. But knowing that was the low is hindsight;
            the staged route is the one you can run without that knowledge, and if price never fell below $38,000,
            the first third still bought something rather than nothing.
          </p>

          <h2 id="mistakes">6. Five common mistakes</h2>
          <ol>
            <li><strong>Only setting target prices</strong> — a top that never arrives means nothing is sold.</li>
            <li><strong>Selling everything at once</strong> — watching it go higher breeds regret and a bigger bet next cycle.</li>
            <li><strong>Leaving tax to later</strong> — a shortfall in May forces sales of something else.</li>
            <li><strong>Re-entering immediately</strong> — the most common loss path at the start of a decline.</li>
            <li><strong>No record</strong> — the same mistake repeats every cycle.</li>
          </ol>

          <h2 id="tax">7. Tax and staged selling</h2>
          <p>
            Staged selling spreads realisation across tax years: the 2.5 million won allowance applies each year and
            income is not bunched into one bracket. Delaying a sale purely to reach the next year, however, takes price
            risk. Do not let tax alone set the timing.
          </p>
          <p>
            Overseas ETFs allow gains and losses on overseas assets to be netted within the same year, so clearing
            winners and losers together can reduce the taxable amount. Korea's crypto regime is expected to add a
            three-year loss carry-forward once it starts. Rates and dates change by legislation — check the
            <a href="/en/guides/crypto-tax-22-percent-guide.html">22% guide</a> before selling.
          </p>

          <h2 id="limits">8. When to be careful — limits and exceptions</h2>
          <ul>
            <li><strong>You cannot sell the high.</strong> This raises the average, nothing more; a 50% rally after the first sale creates a real opportunity cost.</li>
            <li><strong>Signals are wrong sometimes.</strong> A high overheat score can go higher, and the -20% rule fires late.</li>
            <li><strong>Some cycles never trigger stage two.</strong> 2025 was one. Fold it into stage three in writing.</li>
            <li><strong>Tax law changes.</strong> Start dates and rates move with legislation; confirm with a professional.</li>
            <li><strong>Custody risk is separate.</strong> A selling plan does not protect against an exchange failure, as FTX holders learned in 2022.</li>
            <li><strong>Emotion beats rules.</strong> If the record shows you keep breaking the plan, shrink the weights until the plan is one you can follow.</li>
          </ul>

          <h2 id="faq">9. Frequently asked questions</h2>
          <div class="faq-block">
            <div class="faq-item">
              <h3>What if stage two never triggers?</h3>
              <p>Fold the stage-two weight into stage three: sell 70% instead of 40% on the trend break. Write that sentence into the plan from the start. The 2025 top was exactly this case — overheat peaked at 65%, far below the second threshold.</p>
            </div>
            <div class="faq-item">
              <h3>Is staged selling better than holding?</h3>
              <p>It depends on the cycle. In the 2025–2026 decline, stages one and three produced $87,996 against $40,832 for holding. Had price run to $180,000 after the first sale, the same plan would have cost $18,600 in foregone gains. Staged selling trades the chance of the exact top for a narrower range of outcomes.</p>
            </div>
            <div class="faq-item">
              <h3>How much of a sale should I hold back for tax?</h3>
              <p>Once Korean crypto tax applies, it is 22% including local tax after a 2.5 million won deduction; US-listed spot ETFs are already at 22%. Keeping about 20% of proceeds aside covers most cases, but check with a tax professional if other income is combined.</p>
            </div>
            <div class="faq-item">
              <h3>When should I re-enter after selling?</h3>
              <p>When price, time and indicator conditions all line up: 50% or more below the old high or under the 200-week average, at least six months from the peak, and an overheat score of 25 or below. Put cash in by thirds, adding on further declines.</p>
            </div>
          </div>

          <h2 id="checklist">10. Checklist before you start</h2>
          <div class="grid grid-2">
            <div class="card card-quiet">
              <h3>Plan</h3>
              <ul class="small mb-0">
                <li>Goal written as an amount, after tax</li>
                <li>Position split into three stages</li>
                <li>Indicator and price tests for each stage</li>
                <li>Stage-two skip folded into stage three</li>
                <li>Tax and fees calculated</li>
              </ul>
            </div>
            <div class="card card-quiet">
              <h3>Execution</h3>
              <ul class="small mb-0">
                <li>One day a week to check</li>
                <li>Sell the written weight when a test fires</li>
                <li>Rule for the remaining position</li>
                <li>Re-entry conditions written</li>
                <li>Record sheet ready</li>
              </ul>
            </div>
          </div>
          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/peak.html">Simulate your own stages →</a>
            <a class="btn btn-sm btn-ghost" href="/en/strategies.html">Backtest eight public strategies →</a>
            <a class="btn btn-sm btn-ghost" href="/en/cashflow.html">After-tax cashflow calculator →</a>
          </div>

          <p class="article-foot-meta"><span class="upd">Last updated: 2026-12-10</span><span>Educational reference only — not financial or investment advice.</span></p>

          <div class="disclaimer-box">
            <strong>Important</strong> — This article is a procedural guide for information only, not a recommendation to
            buy or sell any asset and not investment or tax advice. Figures are illustrative or drawn from public
            records, not actual trade results. Crypto assets can lose their entire value; every decision and its
            consequences are yours.
          </div>
        </div>

        <div class="related">
          <h2>Read next</h2>
          <div class="related-list">
            <a class="related-item" href="/en/guides/halving-cycle-timing.html"><span>GUIDE 18</span><strong>How many months from a halving to the peak?</strong></a>
            <a class="related-item" href="/en/guides/bitcoin-mdd-bear-market.html"><span>GUIDE 01</span><strong>Bitcoin MDD: drawdown and recovery</strong></a>
            <a class="related-item" href="/en/guides/crypto-tax-22-percent-guide.html"><span>GUIDE 22</span><strong>Korea's 22% crypto tax: formula and checklist</strong></a>
            <a class="related-item" href="/en/guides/mvrv-z-score.html"><span>GUIDE 06</span><strong>MVRV Z-Score: readings and this cycle</strong></a>
            <a class="related-item" href="/en/peak.html"><span>TOOL</span><strong>Overheat score and staged-selling simulator</strong></a>
          </div>
        </div>
      </article>

      <aside>
        <nav class="toc" aria-label="Contents">
          <h4>Contents</h4>
          <ul>
            <li><a href="#stage1">1. Stage 1 · Plan</a></li>
            <li><a href="#math">2. Three choices priced</a></li>
            <li><a href="#stage2">3. Stage 2 · Execute</a></li>
            <li><a href="#stage3">4. Stage 3 · Afterwards</a></li>
            <li><a href="#reinvest">5. Re-entry</a></li>
            <li><a href="#mistakes">6. Common mistakes</a></li>
            <li><a href="#tax">7. Tax</a></li>
            <li><a href="#limits">8. Limits and exceptions</a></li>
            <li><a href="#faq">9. FAQ</a></li>
            <li><a href="#checklist">10. Checklist</a></li>
          </ul>
        </nav>
        <div class="cta-box">
          <strong>Test the weights first</strong>
          <p class="small muted mt-1 mb-0">The simulator applies your stage thresholds to this cycle's prices before you commit money.</p>
          <p class="mt-1 mb-0"><a href="/en/peak.html">Open the simulator →</a></p>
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
        "2026-12-09", "2026-12-10",
        None,
    ),
    (
        "200-week-moving-average.html",
        "200-week-moving-average.html",
        "Bitcoin 200-Week Moving Average Heatmap and Mayer Multiple | BT Cycle",
        "The Bitcoin 200-week moving average, read properly",
        "What the 200-week moving average averages, a heatmap of every break below it, how the Mayer Multiple differs, and why it is a zone marker not a signal.",
        MA200,
        "2026-12-09", "2026-12-10",
        None,
    ),
    (
        "fibonacci-retracement.html",
        "fibonacci-retracement.html",
        "Bitcoin Fibonacci Retracement Calculator: 0.382 &amp; 0.618 | BT Cycle",
        "How to use the Fibonacci retracement calculator",
        "The Fibonacci formula, a worked example on the 2025 high and 2026 low, why 0.618 is the most watched level, and the limits of the tool.",
        FIB,
        "2026-12-09", "2026-12-09",
        None,
    ),
    (
        "halving-cycle-timing.html",
        "halving-cycle-timing.html",
        "Bitcoin Halving to Peak: How Many Months? | BT Cycle",
        "How many months from a Bitcoin halving to the cycle peak?",
        "Four halvings with exact dates: 12–18 months to the cycle peak, 363–406 days from peak to low, the signals that switch on first, and the next cycle.",
        HALVING,
        "2026-12-09", "2026-12-10",
        None,
    ),
    (
        "profit-taking-playbook.html",
        "profit-taking-playbook.html",
        "Bitcoin Staged Profit Taking: A Three-Stage Manual | BT Cycle",
        "Taking profit in three stages: a manual for Bitcoin",
        "A three-stage plan for selling Bitcoin: indicator and price tests per stage, how much to sell, tax timing, re-entry rules and the costliest mistakes.",
        PLAYBOOK,
        "2026-12-09", "2026-12-10",
        None,
    ),
]


# The five guides written by hand before the translation pass. They keep their
# own bodies; the metadata below places them on the hub alongside the
# translated guides.
HAND_WRITTEN = {
    "bitcoin-mdd-bear-market.html": ("01", "Cycle analysis &amp; strategy", 11,
        "Every bear market since 2011 compared on one basis, why drawdowns keep getting shallower, and why this cycle is long but shallow."),
    "fibonacci-retracement.html": ("02", "Technical analysis &amp; sentiment", 8,
        "The two-line formula, a worked example on the 2025–2026 range, why 0.618 dominates, and the four limits to keep in view."),
    "200-week-moving-average.html": ("07", "Technical analysis &amp; sentiment", 11,
        "What the line averages, every past break below it, why it rises on its own, and how the Mayer Multiple differs from it."),
    "halving-cycle-timing.html": ("18", "Cycle analysis &amp; strategy", 11,
        "Four halvings with exact dates, 12–18 months to the peak, the signals that turn first, and the next cycle's windows."),
    "profit-taking-playbook.html": ("19", "Cycle analysis &amp; strategy", 13,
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

    for slug, ko_slug, title, og_title, desc, body, published, modified, faq in PAGES:
        faq = faq or en_guides.faq_items(body) or None
        html = page(slug, ko_slug, title, og_title, desc, body, published, modified, faq)
        with open(os.path.join(DST, slug), "w", encoding="utf-8") as fh:
            fh.write(html)
        num, category, minutes, blurb = HAND_WRITTEN[slug]
        entries.append({
            "num": num, "slug": slug, "category": category, "title": og_title,
            "blurb": blurb, "minutes": minutes, "date": modified,
        })
        print(f"wrote en/guides/{slug} ({len(html.splitlines())} lines)")

    translated = en_guides.pages()
    for m in translated:
        html = page(m.SLUG, m.KO, m.TITLE, m.OG, m.DESC, en_guides.render_article(m),
                    m.DATE, getattr(m, "MODDATE", m.DATE),
                    en_guides.faq_items(m.BODY) or None)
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
