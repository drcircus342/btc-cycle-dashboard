NUM = "06"
SLUG = "mvrv-z-score.html"
KO = "mvrv-z-score.html"
CATEGORY = "On-chain"
BADGE = "On-chain indicator"
DATE = "2026-12-08"
MINUTES = 9
TITLE = "MVRV Z-Score: Formula, Readings and This Cycle | BT Cycle"
H1 = "MVRV Z-Score: how it is calculated, and how to read it"
OG = "MVRV Z-Score: how it is calculated, and how to read it"
DESC = "MVRV Z-Score is market cap minus realized cap over its standard deviation. What 0 and 7 have meant, and why the peak reading fell from 10.7 to 3.4."
BLURB = "Market cap versus realized cap, what 0 and 7 have meant, and why the peak reading fell from 10.7 to 3.4 this cycle."

BODY = """
          <p>
            MVRV Z-Score is <strong>(market cap − realized cap) ÷ the standard deviation of market cap</strong>.
            Below 0 the whole market sits under its cost basis; 7 and above is the overheating zone seen at past peaks.
            The arithmetic is simple; the interpretation is where people go wrong. The most common mistake is applying
            "below 0 means a bottom" to a cycle that never got there. This guide covers the calculation, the historical
            readings, and why the top signal has weakened.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/#bottom-score">See the current readings →</a>
            <a class="btn btn-sm btn-ghost" href="/en/peak.html">Open the overheat score →</a>
          </div>

          <h2 id="what">1. What it measures: two prices</h2>
          <p>
            Every bitcoin last moved on-chain on some date. Adding up the price on that date for every coin gives
            <strong>realized cap</strong>. <strong>Market cap</strong>, the number in the news, values every coin at
            today's price. The difference between them is the unrealized profit or loss the market as a whole is
            carrying.
          </p>
          <p>
            When market cap exceeds realized cap, the average holder is in profit; when it is lower, they are underwater.
            Dividing the gap by realized cap gives the MVRV ratio; dividing it by the standard deviation of market cap
            gives the Z-Score. The standard deviation is there so the reading stays comparable as the market grows.
            A $500 million gap in 2013 and a $500 million gap in 2026 are entirely different events, but dividing by the
            standard deviation puts them on one scale.
          </p>

          <h2 id="formula">2. The formula and what the number says</h2>
          <blockquote>
            <p>MVRV Z-Score = (market cap − realized cap) ÷ standard deviation of market cap</p>
          </blockquote>
          <p>
            A high value means the market's unrealized profit is unusually large relative to its normal spread; a low
            value means unrealized losses are unusual. Two lines have been used in practice for years.
          </p>
          <div class="callout callout-accent">
            <h3>The two traditional lines</h3>
            <p>
              <strong>7 and above</strong> — overheated. The 2013 and 2017 peaks reached this zone.<br>
              <strong>0 and below</strong> — market cap below realized cap, the average holder underwater. Seen at the
              2015, 2018, March 2020 and 2022 lows.
            </p>
          </div>
          <p>
            What matters is that 7 and 0 are not rules the market sets but <em>summaries of past observation</em>.
            Providers calculate realized cap slightly differently and choose different windows for the standard
            deviation, so the same day can print differently on two sites. That is why the dashboard here never presents
            one value as the answer, and uses the reading to confirm direction alongside other indicators.
          </p>

          <h2 id="history">3. Readings across past cycles</h2>
          <p>
            Compiled from public on-chain data, the pattern looks like this. Values vary by method, so representative
            figures and ranges are given.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">MVRV Z-Score highs and lows by Bitcoin cycle</caption>
              <thead>
                <tr><th scope="col">Cycle</th><th scope="col">Bull-market high</th><th scope="col">Bear-market low</th><th scope="col">Note</th></tr>
              </thead>
              <tbody>
                <tr><td>2011–2012</td><td>7–8</td><td>Around -0.6</td><td>Few exchanges; coarse data</td></tr>
                <tr><td>2012–2016</td><td>Around 10 (2013)</td><td>-0.6</td><td>When "7+ = top" became established</td></tr>
                <tr><td>2016–2020</td><td>Around 10 (2017)</td><td>-0.5</td><td>The reading's peak almost matched the price peak</td></tr>
                <tr><td>2020–2024</td><td>Around 7 (February 2021)</td><td>-0.35</td><td>The reading peaked nine months before the price</td></tr>
                <tr><td>2024–now</td><td>3.4–3.9 (Dec 2024, Oct 2025)</td><td>Never below 0</td><td>Only 3–4 even at the price peak</td></tr>
              </tbody>
            </table>
            <div class="table-note">Values differ by provider and by the window used for the standard deviation. A tenth here or there is normal.</div>
          </div>
          <p>Two things follow from the table.</p>
          <ul>
            <li><strong>The bottom signal worked repeatedly.</strong> All four major lows from 2015 to 2022 took the reading below 0, within days of the price low.</li>
            <li><strong>The top signal weakened every cycle.</strong> 10.7 (2013) → 10.1 (2017) → 7.2 (February 2021) → 3.4–3.9 (December 2024 and October 2025).</li>
          </ul>

          <h2 id="this-cycle">4. What changed in this cycle</h2>
          <p>
            The 2021 cycle already gave warning. The reading peaked in February 2021 while price peaked that November.
            Anyone following "sell above 7" sold in February and missed nine months of gains. In 2024–2026 the tendency
            is clearer still: 3.4 in December 2024 was the cycle's high, and the reading at the October 2025 price peak
            was lower.
          </p>
          <p>
            The reason is that realized cap changed character. Coins held through spot ETFs and institutional custody do
            not move for long periods. Realized cap pins them at the price they came in at, so as price rises market cap
            grows while realized cap follows slowly. This cycle that slowly-following figure was already enormous, so
            the same price rise produced a smaller gap relative to the standard deviation.
            <strong>The indicator did not break; the thing it measures changed structure.</strong>
          </p>
          <div class="callout">
            <h3>The oddity of this decline</h3>
            <p>
              Through the decline after the October 2025 peak the Z-Score never went below 0. Even around the 2026 low
              most analyses put it at a small positive number. Given that all four previous lows went under 0,
              <strong>a strategy of "wait for below 0" may never have given a buying point this cycle.</strong>
              That single fact is why the reading has to be used relatively, not as an absolute line.
            </p>
          </div>

          <h2 id="how-to-use">5. Four ways to use it in practice</h2>
          <h3>① Watch direction, not the band</h3>
          <p>
            Whether the reading is near 0, 3 or 5 matters less than whether it has been rising or falling over the past
            months. A falling reading while price rises has appeared many times near tops, and reads as fading upside.
          </p>
          <h3>② Read it against the realized price line</h3>
          <p>
            Realized cap divided by circulating supply is the <strong>realized price</strong> — the market's average cost
            basis. Whether price is above or below that line is often more intuitive than the Z-Score, because it is the
            point where the average holder turns from profit to loss.
          </p>
          <h3>③ Add the time axis</h3>
          <p>
            Spells below 0 have lasted from a week to several months. Do not conclude from a day or two; check whether
            the reading holds for several days or weeks.
          </p>
          <h3>④ Cross-check with unrelated indicators</h3>
          <p>
            See whether indicators with completely different arithmetic — the
            <a href="/en/guides/puell-multiple.html">Puell Multiple</a>,
            <a href="/en/guides/pi-cycle-bottom.html">Pi Cycle Bottom</a>, the
            <a href="/en/guides/200-week-moving-average.html">200-week moving average</a> — point the same way. The odds
            only improve when indicators built on different logic fire together.
          </p>

          <h2 id="limits">6. Limits you must know</h2>
          <ul>
            <li><strong>Values differ by provider.</strong> Realized cap is computed from UTXOs, and how lost or very old coins are treated changes the result.</li>
            <li><strong>The sample is small.</strong> "A bottom below 0" is four or five non-independent observations. It is a tendency, not a probability.</li>
            <li><strong>In-exchange transfers are invisible.</strong> Trades that never move on-chain do not change realized price. Derivatives sit outside the metric too.</li>
            <li><strong>It contains no future.</strong> Nothing guarantees that a low reading cannot go lower.</li>
            <li><strong>It lags.</strong> The bottom signal tends to arrive with the low, but is usually confirmed only after the rebound has started.</li>
          </ul>

          <h2 id="checklist">7. The order to check it in</h2>
          <p>
            Do not conclude from one number. ① Which band is the Z-Score in, ② which way has it moved over three months,
            ③ is price above or below the realized price line, ④ do Puell, the 200-week line and drawdown tell the same
            story — then write it up in the <a href="/en/#bottom-score">bottom similarity score</a>. That order cuts
            mistakes.
          </p>
          <p>
            The indicator's real use is not catching the bottom but <strong>describing the market's state without
            exaggeration</strong>. From that description, set the amount and weight you can actually carry.
          </p>

          <div class="disclaimer-box">
            <strong>Important</strong> — This article is analysis for information only and not a recommendation to buy or
            sell any asset. MVRV Z-Score values vary by provider and method; the figures here are reference values from
            public sources. Crypto assets can lose their entire value; every decision is yours.
          </div>
"""

RELATED = [
    ("GUIDE 03", "/en/guides/puell-multiple.html", "The Puell Multiple: miner revenue and the capitulation zone"),
    ("GUIDE 07", "/en/guides/200-week-moving-average.html", "The Bitcoin 200-week moving average, read properly"),
    ("GUIDE 13", "/en/guides/exchange-reserve-lth.html", "Exchange reserves and long-term holder supply"),
]

ASIDE = """<div class="cta-box">
          <strong>Read it next to the others</strong>
          <p class="small muted mt-1 mb-0">MVRV sits in the bottom checklist with drawdown, Puell and the 200-week line.</p>
          <p class="mt-1 mb-0"><a href="/en/#bottom-score">Open the similarity score →</a></p>
        </div>"""
