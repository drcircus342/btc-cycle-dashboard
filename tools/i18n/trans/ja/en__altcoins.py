# -*- coding: utf-8 -*-
import json
import os

"""アルトコイン /ja/altcoins.html — 日本語（原本: en/altcoins.html）。ID: tools/i18n/segments/en__altcoins.json"""

ATTRS = {
    "title": """時価総額トップ30アルトコイン：10日間リターンとリスク | BT Cycle""",
    "meta:description": """時価総額で最大のアルトコイン30銘柄：リアルタイムの順位、10日間リターン、過去最高値からの下落率、ビットコイン・ドミナンス、FDVによる希薄化リスク。USDとKRW。""",
    "meta:keywords": """アルトコイン ランキング, トップ30 アルトコイン, アルトコイン 時価総額, 10日間リターン, アルトコイン リスク, FDV, トークン アンロック, ビットコイン ドミナンス, アルトシーズン""",
    "meta:author": """Chiyong Kim | BT Cycle 運営""",
    "meta:og:title": """時価総額トップ30アルトコイン：10日間リターンとリスク | BT Cycle""",
    "meta:og:description": """時価総額で最大のアルトコイン30銘柄：リアルタイムの順位、10日間リターン、過去最高値からの下落率、ビットコイン・ドミナンス、FDVによる希薄化リスク。USDとKRW。""",
    "meta:twitter:title": """アルトコイン時価総額トップ30""",
    "meta:twitter:description": """時価総額で最大のアルトコイン30銘柄：リアルタイムの順位、10日間リターン、過去最高値からの下落率、ビットコイン・ドミナンス、FDVによる希薄化リスク。USDとKRW。""",
}

ALTS = {
    "Sort by": """並び順""",
    "Currency": """通貨""",
    "Category": """カテゴリ""",
    "Search coins": """コインを検索""",
    "10-day trend": """10日間の推移""",
    "Bitcoin dominance from 2013 to now": """2013年から現在までのビットコイン・ドミナンス""",
    "Search name or ticker": """名前またはティッカーで検索""",
}

LD = {
    "Altcoin Market Cap Top 30": """アルトコイン時価総額トップ30""",
    "The 30 largest altcoins by market cap: live ranking, 10-day returns, drawdown from ATH, Bitcoin dominance and FDV dilution risk. USD and KRW.":
        """時価総額で最大のアルトコイン30銘柄：リアルタイムの順位、10日間リターン、過去最高値からの下落率、ビットコイン・ドミナンス、FDVによる希薄化リスク。USDとKRW。""",
}

POST = [
    (r">10일<", ">10日<"),
    (r"Market cap \$", "時価総額 $"),
    (r"vs ATH", "ATH比"),
    (r" · circ ", " · 流通 "),
    (r"smart contracts", "スマートコントラクト"),
    (r"exchange chain", "取引所チェーン"),
    (r"high-throughput chain", "高スループットチェーン"),
    (r"on-chain exchange", "オンチェーン取引所"),
    (r"Privacy coin", "プライバシーコイン"),
    (r"thin liquidity", "薄い流動性"),
    (r"Exchange token", "取引所トークン"),
    (r"meme · high vol", "ミーム · 高ボラ"),
    (r"high risk", "高リスク"),
    (r"Meme · the original", "ミーム · 元祖"),
    (r"Oracle · data", "オラクル · データ"),
    (r"Payments · Bitcoin fork", "決済 · ビットコインフォーク"),
    (r"AI-friendly chain", "AI向けチェーン"),
    (r"New listing · high dilution", "新規上場 · 高い希薄化"),
    (r"Institutional chain", "機関向けチェーン"),
    (r"Move language", "Move言語"),
    (r"Telegram ecosystem", "Telegramエコシステム"),
    (r"enterprise hashgraph", "企業向けハッシュグラフ"),
    (r"Crypto.com chain", "Crypto.comチェーン"),
    (r"AI · decentralized training", "AI · 分散学習"),
    (r"Infra · interoperability", "インフラ · 相互運用性"),
    (r"DeFi · lending", "DeFi · 貸付"),
    (r"L1 · payments", "L1 · 決済"),
    (r"Payments", "決済"),
]

PAGE = {
    14: """アルトコイン トップ30""",
    15: """<span class="hl">アルトコイン30銘柄</span>と10日間リターン""",
    16: """
        <strong>時価総額で最大のアルトコイン30銘柄</strong>からビットコインとステーブルコインを除き、リアルタイムで並べています。
        価格、時価総額、直近10日間のリターン、過去最高値からの下落率を1つの表で比較したうえで、
        <strong>アルトコインを買う前に必ず確認したいリスク</strong>も読んでください。
      """,
    17: """
        <span class="hv-fact">対象 <strong>アルトコイン30銘柄</strong></span>
        <span class="hv-fact">基準 <strong id="altBasisFact">2026年12月1日終値</strong></span>
        <span class="hv-fact">更新 <strong>3分ごと</strong></span>
        <span class="hv-fact">通貨 <strong>USD · KRW</strong></span>
      """,
    18: """
           <span class="k">10日間で上昇</span>
           <span class="v" id="altKpiUp">1 / 30</span>
           <span class="s" id="altKpiUpSub">30銘柄中プラス</span>
        """,
    19: """
           <span class="k">10日間の中央値</span>
           <span class="v" id="altKpiMedian">-14.04%</span>
           <span class="s">30銘柄のリターンの中央値</span>
        """,
    20: """
           <span class="k">最大の上昇（10日）</span>
           <span class="v" id="altKpiBest">+79.72%</span>
           <span class="s" id="altKpiBestSub">BTW</span>
        """,
    21: """
           <span class="k">ビットコイン・ドミナンス</span>
           <span class="v" id="altKpiDom">54.0%</span>
           <span class="s" id="altKpiDomSub">高いほどアルトコインに不利</span>
        """,
    22: """01 · まずこれを""",
    23: """アルトコインはビットコインよりはるかにリスクが高い""",
    24: """表を読む前にこの4点を確認してください。見栄えのよい数字がリスクを消すわけではありません。""",
    25: """警告 — アルトコイン投資には本当の慎重さが要ります""",
    26: """
              アルトコインはビットコインよりずっと大きく上がり、ずっと激しく崩れます。<strong>トップ30のコインも例外ではありません</strong>。
              元本の大半を失う例は何度も繰り返されてきました。
            """,
    27: """
            <b>1. ボラティリティが違う</b>
            過去の弱気相場では、大型アルトコインは高値から<strong>80〜99%</strong>下落しました。ビットコインの
            70〜85%より深く、回復も遅いのです。
          """,
    28: """
            <b>2. 供給が解放され続ける — FDVの希薄化</b>
            流通時価総額がFDVの一部にすぎないなら、供給はこれから増えます。アンロック、財団のウォレット、
            初期投資家への割当が価格を希薄化し得ます。
          """,
    29: """
            <b>3. 上場廃止と流動性の枯渇</b>
            板が薄いと、少しの売りで価格が大きく動きます。上場廃止になれば、元本を取り戻すこと自体が難しくなります。
          """,
    30: """
            <b>4. ビットコイン・ドミナンスの上昇がアルトコインを押し下げる</b>
            リスクオフの局面では資金がビットコインへ向かいます。ドミナンスが上がると、アルトコインはたいていビットコインより深く下がります。
          """,
    31: """アルトコインを買う前に確認する5項目""",
    32: """ビットコインとのリターン比較""",
    33: """同じ期間をビットコインと比べてください。アルトコインのほうが悪ければ、保有する理由は説明しにくくなります。""",
    34: """時価総額とFDV""",
    35: """FDVのうちどれだけがすでに流通しているかを確認します。差が大きいほど、これから出てくる供給が多いということです。時価総額の下に表示しています。""",
    36: """アンロックの予定""",
    37: """トークンのアンロックの時期と規模を把握しておきます。大きなアンロックは価格の重荷になります。""",
    38: """収益と存続力""",
    39: """プロジェクトは手数料を稼いでいるか。財団は何年も自己資金で運営できるか。値上がりだけで支えられているコインは長続きしません。""",
    40: """小さなサイズ、分散、損切り""",
    41: """失ってもよい金額だけを入れ、複数のコインに分散し、買う前に損切りの水準を書き留めておきます。""",
    42: """02 · リアルタイムの順位""",
    43: """時価総額トップ30のアルトコイン""",
    44: """
            時価総額順で、ビットコイン、ステーブルコイン、金トークンは除いています。
            10日間リターンは<strong>（現在価格 ÷ 10日前の終値 − 1）</strong>。
            KRWは他のページと同じ共通レートを使います。<span class="fx-note" id="fxSource">1USD = 1,326ウォン · CoinGeckoのレート · 2026年12月10日終値</span>
          """,
    45: """<input type="radio" name="altSort" value="cap" checked><span>時価総額</span>""",
    46: """<input type="radio" name="altSort" value="ret"><span>10日間リターン</span>""",
    47: """<input type="radio" name="altSort" value="dd"><span>下落率</span>""",
    48: """<input type="radio" name="altCur" value="usd" checked><span>USD</span>""",
    49: """<input type="radio" name="altCur" value="krw"><span>KRW</span>""",
    50: """<input type="radio" name="altCat" value="all" checked><span>すべて</span>""",
    51: """<input type="radio" name="altCat" value="l1"><span>L1/インフラ</span>""",
    52: """<input type="radio" name="altCat" value="defi"><span>DeFi</span>""",
    53: """<input type="radio" name="altCat" value="ai"><span>AI/データ</span>""",
    54: """<input type="radio" name="altCat" value="risk"><span>ミーム/リスク</span>""",
    55: """
        <span class="dot" id="altStatusDot"></span>
        <span id="altStatusText">保存済みスナップショット · 2026-12-11 更新</span>
      """,
    56: """時価総額トップ30アルトコインの順位、価格、時価総額、10日間リターン、24時間の変化、過去最高値からの下落率""",
    57: """コイン""",
    58: """価格""",
    59: """時価総額""",
    60: """10日""",
    61: """24時間""",
    62: """ATH比""",
    63: """10日間の推移""",
    154: """横にスクロールするとATHからの下落率と推移が見られます →""",
    245: """
        <strong>基準</strong> <span id="altBasisNote">2026-12-01</span> の終値。
        除外：ビットコイン、ラップドBTCとETH、ステーブルコイン（USDT、USDC、DAI、USDe、PYUSD、RLUSD など1ドル付近に固定されたトークン）、
        金トークン（XAUT、PAXG）、トークン化ファンド（BUIDL、USYC など）、リキッドステーキングのデリバティブ。
        時価総額の下の<em>FDV</em>は完全希薄化後の評価額、<em>流通</em>はすでに流通しているFDVの割合です。
      """,
    246: """03 · サイクルと資金フロー""",
    247: """アルトコインの波を決めるのはビットコイン・ドミナンス""",
    248: """アルトコインは単独では動きません。同じコインでも、ビットコインがサイクルのどこにいて、ドミナンスがどちらへ向かうかで倍にも半分にもなります。""",
    249: """現在のビットコイン・ドミナンス""",
    250: """
           <span class="v" id="altDomValue">54.05%</span>
           <span class="u">暗号資産全体の時価総額に占めるビットコインの割合</span>
        """,
    251: """
          ドミナンスが上がるときは、資金がビットコインへ移っています。アルトコインの時価総額は縮み、同じ売りの局面で
          アルトコインはたいていより深く下がります。ドミナンスが反転すると資金はアルトコインへ広がり、「アルトシーズン」が
          訪れることがあります。これは過去のサイクルで見られたパターンで、保証ではありません。
        """,
    252: """CoinMarketCapによる週次サンプル（2013年4月以降、7日ごと）。上のリアルタイム値はCoinGecko（失敗時はCoinPaprika）から取得しており、対象となるコインの範囲が違うため2〜3ポイントずれることがあります。""",
    253: """1. ビットコインが先に動く""",
    254: """流動性が戻るとき、大きな資金はまず最も深い市場に入ります。アルトコインの上昇は、ビットコインの動きが固まってから続くのが通常です。""",
    255: """2. アルトコインが波及を受ける""",
    256: """ビットコインが止まると、残った資金がより安いアルトコインへ移ります。ローテーションは速く激しいことがありますが、短命に終わりがちです。""",
    257: """3. リスクオフではアルトコインから売られる""",
    258: """金利が上がる、あるいは市場が揺れると、資金はビットコインへ戻り、最も薄いアルトコインから売られます。アルトコインのポジションは失ってもよい金額で組み立ててください。""",
    259: """あわせて読む""",
    260: """
          アルトコインはビットコインの位置と一緒に読んでください。
          <a href="/en/bottom.html">底値確率ダッシュボード</a>はサイクルの位置を、
          <a href="/en/halving.html">半減期と4年サイクルのページ</a>は次の半減期までの時間を、
          <a href="/en/guides/btc-dominance.html">ドミナンスのガイド</a>は資金がアルトコインへ移るときにBTC.Dがどう動くかを示します。
        """,
    261: """04 · 数字の読み方""",
    262: """自分を欺かずにこの表を読む""",
    263: """10日間リターン""",
    264: """
            現在価格を10日前の終値で割ったものです。10日は短く、1回の急騰で数字が大きく振れます。
            30銘柄全体の中央値と比べると、市場の方向が読めます。
          """,
    265: """過去最高値からの下落率""",
    266: """
            価格が最高値からどれだけ下にあるか。-90%は高値の10分の1という意味で、戻るには10倍が必要です。
            下落率が大きいこと自体は、安いという意味ではありません。
          """,
    267: """時価総額とFDV""",
    268: """
            時価総額はすでに流通しているコインの評価額、FDVは最大供給量を現在価格で評価した額です。
            流通割合が低いほど、これから供給が増えることを意味します。
          """,
    269: """出典と更新""",
    270: """
            価格と時価総額はCoinGeckoの公開API（失敗時はCoinPaprika）から1回の呼び出しで取得し、3分ごとに更新します。
            10日間の基準は、ページ作成時に保存した日足の終値です。
            APIがブロックされた場合、ページは保存済みスナップショットに切り替え、表の上にその旨を表示します。
          """,
    271: """計算式と計算例""",
    272: """10日間リターン = （価格 ÷ 10日前の終値 − 1）× 100""",
    273: """ATHからの下落率 = （価格 ÷ 過去最高値 − 1）× 100""",
    274: """流通割合 = 時価総額 ÷ FDV""",
    275: """<span>10日前は1.60ドル → 現在2.00ドル</span><span>+25%</span>""",
    276: """<span>ATH 5.00ドル → 現在2.00ドル</span><span>−60%（回復には+150%必要）</span>""",
    277: """<span>時価総額2億ドル、FDV10億ドル</span><span>流通20%</span>""",
    278: """数字が誤解を招く4つの場面""",
    279: """<strong>大きな下落は安さの証明ではありません。</strong>−90%から回復するコインもあれば、さらに下がり続けるコインもあります。""",
    280: """<strong>時価総額だけでは供給が見えません。</strong>流通割合が低いと、次のアンロックで価格が希薄化します。""",
    281: """<strong>10日間リターンは熱を測るもので、方向を測るものではありません。</strong>1回の急騰で順位が入れ替わります。""",
    282: """<strong>アルトシーズンにはドミナンスの反転が必要です。</strong>ドミナンスが上がっている間は、大半のアルトコインが一緒に下がります。""",
    283: """よくある質問""",
    284: """よくある質問""",
    285: """ここでアルトコインとは何を指しますか？""",
    286: """
            ビットコイン以外のすべてです。このページは時価総額で最大の30銘柄を並べますが、ステーブルコイン（USDT、USDC、DAI
            など1ドル付近に固定されたトークン）、金トークン（XAUT、PAXG）、ラップドビットコイン、リキッドステーキングのデリバティブは除きます。
            ドルに固定されたトークンには比較できる意味のあるリターンがなく、ビットコインはアルトコインを測る基準だからです。
          """,
    287: """10日間リターンはどう計算しますか？""",
    288: """
            （現在価格 ÷ 10日前の終値 − 1）× 100。基準の終値はページと一緒に保存した日足データから取ります
            （基準日は表の下に表示）。現在価格は3分ごとに更新します。無料APIに30銘柄を1つずつ問い合わせると
            レート制限（429）に当たるため、ページは250銘柄を1回で取得し、並べ直して各銘柄を保存した基準終値と比較します。
          """,
    289: """FDVはなぜ重要ですか？""",
    290: """
            FDV（完全希薄化後の評価額）は、最大供給量がすでに流通していた場合の市場価値です。流通時価総額がFDVを大きく
            下回るなら、供給の多くがこれから出てきます。需要が変わらなくても、アンロックや財団・初期投資家への割当が
            価格を希薄化し得るため、時価総額とFDVの差はまず確認する価値があります。
          """,
    291: """なぜアルトコインはビットコインよりリスクが高いのですか？""",
    292: """
            第一に、下落がより深いこと。過去の弱気相場では多くの大型アルトコインが高値から80〜99%下落しました。
            第二に、トークンのアンロックとFDVの希薄化が供給を増やします。第三に、上場廃止と流動性の流出は現実のリスクです。
            第四に、ビットコイン・ドミナンスが上がると資金がビットコインへ移り、アルトコインは一緒に弱くなる傾向があります。
          """,
    293: """アルトコインを買う前に何を確認すべきですか？""",
    294: """
            5つです。同じ期間のリターンをビットコインと比べる、流通時価総額をFDVと比べる、アンロックの予定を確認する、
            プロジェクトに実際の収益と資金の余裕があるかを確認する、そして買う前にポジションの大きさ、分散、損切りの水準を決めること。
          """,
    295: """このリストの上位を買えばよいのですか？""",
    296: """
            いいえ。この表は時価総額の順位と直近の値動きを示す情報ツールであり、推奨でも投資助言でもありません。
            時価総額が大きいことは安全を意味せず、過去のリターンは将来のリターンを保証しません。
          """,
    297: """
        <strong>投資助言ではありません</strong> — このページは情報提供のみを目的としており、いずれの資産の売買を推奨するものでもありません。
        アルトコインはビットコインよりボラティリティが高く、元本をすべて失う可能性があります。表示価格は遅延したり不正確な場合があり、
        時価総額の順位が高いことは安全を意味しません。すべての判断とその結果は投資家ご自身のものです。
      """,
    299: """ビットコインのサイクルを数字で読む無料ツールとガイド。買いの推奨ではなく、ご自身で判断するための計算機です。""",
}

LABELS = {
    "Ethereum · L1 · smart contracts": """Ethereum · L1 · スマートコントラクト""",
    "BNB · L1 · exchange chain": """BNB · L1 · 取引所チェーン""",
    "XRP · L1 · payments": """XRP · L1 · 決済""",
    "Solana · L1 · high-throughput chain": """Solana · L1 · 高スループットチェーン""",
    "Hyperliquid · L1 · on-chain exchange": """Hyperliquid · L1 · オンチェーン取引所""",
    "Zcash · Privacy coin": """Zcash · プライバシーコイン""",
    "LEO Token · Exchange token": """LEO Token · 取引所トークン""",
    "Dogecoin · Meme · the original": """Dogecoin · ミーム · 元祖""",
    "Monero · Privacy · Monero": """Monero · プライバシー · Monero""",
    "Chainlink · Oracle · data": """Chainlink · オラクル · データ""",
    "Stellar · L1 · payments": """Stellar · L1 · 決済""",
    "Bitcoin Cash · L1 · Bitcoin fork": """Bitcoin Cash · L1 · ビットコインフォーク""",
    "NEAR Protocol · L1 · AI-friendly chain": """NEAR Protocol · L1 · AI向けチェーン""",
    "Litecoin · Payments · Bitcoin fork": """Litecoin · 決済 · ビットコインフォーク""",
    "Bitway · New listing · high dilution": """Bitway · 新規上場 · 高い希薄化""",
    "Canton · Institutional chain": """Canton · 機関向けチェーン""",
    "Avalanche · L1 · subnets": """Avalanche · L1 · サブネット""",
    "Sui · L1 · Move language": """Sui · L1 · Move言語""",
    "Gram (prev. Toncoin) · L1 · Telegram ecosystem": """Gram（旧Toncoin） · L1 · Telegramエコシステム""",
    "Hedera · L1 · enterprise hashgraph": """Hedera · L1 · 企業向けハッシュグラフ""",
    "Shiba Inu · Meme · Shiba Inu": """Shiba Inu · ミーム · Shiba Inu""",
    "Cronos · L1 · Crypto.com chain": """Cronos · L1 · Crypto.comチェーン""",
    "OKB · Exchange token · OKX": """OKB · 取引所トークン · OKX""",
    "Bittensor · AI · decentralized training": """Bittensor · AI · 分散学習""",
    "Quant · Infra · interoperability": """Quant · インフラ · 相互運用性""",
    "Pepe · Meme · PEPE": """Pepe · ミーム · PEPE""",
    "Aave · DeFi · lending": """Aave · DeFi · 貸付""",
}

ALLOW = set("""
ethereum binance solana tron hyperliquid zcash leo dogecoin monero chainlink cardano stellar near
protocol litecoin bitway canton avalanche sui uniswap gram toncoin hedera shiba inu cronos crypto
com okb okx bittensor quant pepe aave subnets hashgraph move meme defi dex privacy coin token chain
fork listing
""".split())


def _locate(s):
    for _en, _tr in LABELS.items():
        s = s.replace(_en, _tr)
    s = s.replace(" · circ ", " · 流通 ")
    s = s.replace(">10일<", ">10日<")
    s = s.replace("Market cap<b>", "時価総額<b>")
    s = s.replace("vs ATH<b>", "ATH比<b>")
    return s


_SEG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..",
                                   "segments", "en__altcoins.json"), encoding="utf-8"))
for _s in _SEG["segments"]:
    if any(k in _s["en"] for k in ("alt-sub", "alt-cap-sub", "alt-card-id", "alt-cat-line", "10일")):
        PAGE[_s["id"]] = _locate(_s["en"])
