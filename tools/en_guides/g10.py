NUM = "10"
SLUG = "dxy-bitcoin.html"
KO = "dxy-bitcoin.html"
CATEGORY = "Flows &amp; macro"
BADGE = "Macro"
DATE = "2026-12-08"
MINUTES = 8
TITLE = "DXY and Bitcoin Correlation: Weekly Data Since 2018 | BT Cycle"
H1 = "The dollar index (DXY) and Bitcoin's correlation"
OG = "The dollar index (DXY) and Bitcoin's correlation"
DESC = "What DXY measures, why a stronger dollar sits on a weaker bitcoin, weekly correlations from 2018 to 2026, and the two years the link broke."
BLURB = "What DXY actually measures, weekly correlations from 2018 to 2026, and the two years the inverse relationship failed."

BODY = """
          <p>
            "A stronger dollar means a weaker bitcoin" is broadly right in direction and <strong>badly exaggerated in
            strength</strong>. The long-run correlation between DXY and bitcoin's weekly returns is around -0.1: dollar
            moves explain barely 2% of bitcoin's weekly variance. Yet there are moments when the indicator earns its
            place — phases when the dollar moves hard. This guide draws that boundary with the numbers.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/#bottom-score">See the current readings →</a>
            <a class="btn btn-sm btn-ghost" href="/en/guides/fomc-cpi-bitcoin.html">FOMC and CPI days explained →</a>
          </div>

          <h2 id="what">1. What the dollar index measures</h2>
          <p>
            DXY tracks how strong the US dollar is against six major currencies. The euro is more than half the basket,
            so in practice it is close to <strong>a measure of the dollar against the euro</strong>.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Currencies and weights in the dollar index</caption>
              <thead>
                <tr><th scope="col">Currency</th><th scope="col">Weight</th><th scope="col">Note</th></tr>
              </thead>
              <tbody>
                <tr><td>Euro (EUR)</td><td>57.6%</td><td>A majority on its own</td></tr>
                <tr><td>Yen (JPY)</td><td>13.6%</td><td>Tied to carry funding</td></tr>
                <tr><td>Pound (GBP)</td><td>11.9%</td><td></td></tr>
                <tr><td>Canadian dollar (CAD)</td><td>9.1%</td><td>Moves with commodities</td></tr>
                <tr><td>Swedish krona (SEK)</td><td>4.2%</td><td></td></tr>
                <tr><td>Swiss franc (CHF)</td><td>3.6%</td><td>Safe-haven character</td></tr>
              </tbody>
            </table>
            <div class="table-note">The weights were fixed when the euro was introduced in 1999. The yuan and the Australian dollar are not included.</div>
          </div>
          <p>
            Note that <strong>the Korean won is not in DXY</strong>. The USD/KRW rate a Korean investor watches and DXY
            are different indicators; DXY can fall while USD/KRW rises.
          </p>

          <h2 id="why">2. Why an inverse relationship appears at all</h2>
          <p>There are three channels.</p>
          <ul>
            <li><strong>Liquidity</strong> — a stronger dollar usually means global liquidity is shrinking, and money that went into risk assets returns to cash.</li>
            <li><strong>Discount rates</strong> — dollar strength often comes with higher US rates. Higher rates lower the present value of future cash flows, which hurts an asset that has none.</li>
            <li><strong>Risk appetite</strong> — in a scare, capital moves to dollars and short Treasuries, and bitcoin is sold alongside equities.</li>
          </ul>
          <p>
            When all three work at once the relationship is obvious — in the first half of 2022, for example: from
            January to September the dollar index rose 17% and bitcoin fell 53%.
          </p>

          <h2 id="data">3. What the correlation actually is</h2>
          <p>
            Weekly return correlations, by year. Near -1 means they moved in opposite directions; 0 means no
            relationship.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Annual weekly-return correlation between Bitcoin and the dollar index</caption>
              <thead>
                <tr><th scope="col">Year</th><th scope="col">Correlation</th><th scope="col">Dollar</th><th scope="col">Bitcoin</th></tr>
              </thead>
              <tbody>
                <tr><td>2018</td><td>-0.23</td><td>Strong</td><td>Down</td></tr>
                <tr><td>2019</td><td>-0.23</td><td>Slightly weaker</td><td>Up</td></tr>
                <tr><td>2020</td><td>-0.27</td><td>Weak</td><td>Surged</td></tr>
                <tr><td>2021</td><td>-0.07</td><td>Strong</td><td>Up</td></tr>
                <tr><td>2022</td><td>-0.15</td><td>Strong</td><td>Crashed</td></tr>
                <tr><td>2023</td><td>-0.20</td><td>Weak</td><td>Up</td></tr>
                <tr><td>2024</td><td>0.00</td><td>Strong</td><td>Up</td></tr>
                <tr><td>2025</td><td>-0.26</td><td>Weak</td><td>Down</td></tr>
                <tr><td>2026 (to October)</td><td>-0.22</td><td>Strong</td><td>Down</td></tr>
              </tbody>
            </table>
            <div class="table-note">Correlations of weekly close-to-close returns. The second decimal shifts with the window and the provider.</div>
          </div>
          <p>
            The sign was negative in eight of nine years, which makes it look like a rule. Look at the
            <strong>size</strong>, though: a coefficient around -0.2 says two variables only weakly move together, and
            across the whole period it drops to about -0.14. Correlation squared is explanatory power, so the dollar
            accounts for roughly 2% of bitcoin's weekly variation.
          </p>

          <h2 id="exceptions">4. The years the inverse relationship broke</h2>
          <div class="callout callout-accent">
            <h3>Two years that moved together</h3>
            <p>
              <strong>2024</strong> printed 0.00. The dollar rose more than 5% and bitcoin rose more than 100%; ETF inflows
              and post-election risk appetite overwhelmed dollar strength.<br>
              <strong>2025</strong> was the reverse. The dollar index fell 10%, its weakest year in the data, and bitcoin
              fell too. "Weak dollar, strong bitcoin" simply did not hold.
            </p>
          </div>
          <p>
            Both years make the same point: the inverse correlation is <strong>a feature of phases when macro shocks
            dominate</strong>, not a permanent law. When bitcoin-specific flows such as ETF money are large, the dollar's
            pull weakens.
          </p>

          <h2 id="size">5. The information is in the big moves</h2>
          <p>
            In an ordinary week the dollar says almost nothing, but in a big week the relationship sharpens. In weeks
            when DXY rose more than 1%, bitcoin fell more than 60% of the time; in weeks when DXY fell more than 1%,
            bitcoin rose slightly more often than not. The odds are not strong, but the direction and the median mean
            something.
          </p>
          <p>In practice:</p>
          <ul>
            <li>Only act on DXY when the <strong>weekly move exceeds 1%</strong>. Below that, treat it as noise.</li>
            <li>Check whether dollar strength comes <strong>with rising rates</strong>. If only the dollar moves and rates are calm, the effect is weak.</li>
            <li>If bitcoin-specific flows (ETF flows, on-chain) point strongly the other way, drop the dollar signal.</li>
          </ul>

          <h2 id="krw">6. What a non-US investor should watch separately</h2>
          <p>
            Buying bitcoin with another currency means two exchange rates decide the return: bitcoin's dollar price and
            the local currency against the dollar. If the dollar index rises and the local currency weakens with it, a
            dollar loss can shrink in local terms. If dollar weakness comes with local strength, part of a dollar gain is
            given back.
          </p>
          <p>
            So "sell bitcoin when the dollar strengthens" does not transfer unchanged to every investor.
            Compare it with the local-currency figures in the <a href="/en/#mdd">MDD calculator</a> and the difference is
            visible.
          </p>

          <h2 id="limits">7. Limits and cautions</h2>
          <ul>
            <li><strong>Correlation is not causation.</strong> Dollar and bitcoin often move together because they respond to the same cause — rates and liquidity.</li>
            <li><strong>The correlation moves by regime.</strong> 0.00 in 2024 and -0.26 in 2025. You cannot set the future from past coefficients.</li>
            <li><strong>The euro is 57.6% of DXY.</strong> Euro-area news alone shifts it, and it does not represent global dollar liquidity.</li>
            <li><strong>Local exchange rates are separate.</strong> USD/KRW is a pair DXY does not contain and reacts more to domestic factors.</li>
            <li><strong>The explanatory power is small.</strong> Build a trading rule from the coefficient alone and you miss most of the variation.</li>
          </ul>

          <h2 id="checklist">8. What to check now</h2>
          <p>
            Through this decline the dollar has been strong and bitcoin has fallen more than 60% from its high — a
            textbook inverse phase. What to check now: ① whether DXY turns on a weekly basis, ② whether that turn comes
            with expectations of rate cuts, ③ whether ETF flows stop leaving
            (<a href="/en/guides/spot-etf-flows.html">how to read ETF flows</a>). When all three turn together, the macro
            backdrop has genuinely improved.
          </p>

          <div class="disclaimer-box">
            <strong>Important</strong> — This article is analysis for information only and not a recommendation to buy or
            sell any asset. Correlations are computed from past data and do not guarantee future relationships; the
            figures here are reference values from public sources. Crypto assets can lose their entire value; every
            decision is yours.
          </div>
"""

RELATED = [
    ("GUIDE 11", "/en/guides/fomc-cpi-bitcoin.html", "FOMC and CPI days: what they do to crypto markets"),
    ("GUIDE 09", "/en/guides/spot-etf-flows.html", "How to read Bitcoin spot ETF flows"),
    ("GUIDE 12", "/en/guides/btc-dominance.html", "Bitcoin dominance: how to read rotation with BTC.D"),
]

ASIDE = """<div class="cta-box">
          <strong>Dollar moves, drawdown in your currency</strong>
          <p class="small muted mt-1 mb-0">The MDD calculator shows the loss in dollars and at the live FX rate.</p>
          <p class="mt-1 mb-0"><a href="/en/#mdd">Open the MDD calculator →</a></p>
        </div>"""
