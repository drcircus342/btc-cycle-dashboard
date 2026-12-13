# -*- coding: utf-8 -*-
import re
"""ウォレット比較 /ja/wallets.html — 日本語（原本: en/wallets.html）。ID: tools/i18n/segments/en__wallets.json"""

ATTRS = {
    "title": """ビットコイン・ウォレット比較｜初心者向け3種類と移す4ステップ | BT Cycle""",
    "meta:description": """ウォレットが何かわからない人のための案内。取引所・モバイル・ハードウェアの3種類を図とゲージで比べ、自分のウォレットへコインを移す4ステップ、送金事故を防ぐチェックリスト、10秒で選べる診断を1ページにまとめました。""",
    "meta:keywords": """ビットコイン ウォレット, ウォレット 比較, おすすめ ウォレット, BlueWallet, Ledger Nano, Trezor Safe 3, 取引所 出金, ビットコイン 送金方法, リカバリーフレーズ, コールドウォレット, ホットウォレット, セルフカストディ""",
    "meta:author": """Chiyong Kim | BT Cycle 運営""",
    "meta:og:title": """ビットコイン・ウォレット比較｜初心者向け3種類と移す4ステップ | BT Cycle""",
    "meta:og:description": """ウォレットはコインを入れる箱ではなく、鍵の保管庫です。3種類を図で比べ、送金事故なく移す4ステップを確認してください。""",
    "meta:twitter:title": """ビットコイン・ウォレットを3分で理解し、安全に移す""",
    "meta:twitter:description": """取引所・モバイル・ハードウェアのウォレットを図で比較し、失敗しない4ステップのチェックリストを紹介します。""",
}

ALTS = {
    "Amount held": """保有金額""",
    "Holding purpose": """保管の目的""",
}

LD = {
    "Bitcoin wallet comparison: 3 wallet types and 4 transfer steps": """ビットコイン・ウォレット比較：3種類と移す4ステップ""",
    "Compares exchange, mobile and hardware wallets for beginners with pictures and gauges, and sets out the four steps that move bitcoin from an exchange to your own wallet.":
        """初心者向けに取引所・モバイル・ハードウェアのウォレットを図とゲージで比較し、取引所から自分のウォレットへ移す4ステップを示します。""",
    "Wallet comparison": """ウォレット比較""",
    "Four steps to move bitcoin from an exchange to your own wallet": """取引所から自分のウォレットへ移す4ステップ""",
    "The order that moves bitcoin from an exchange to your own wallet safely, where a small test transfer and a network check prevent an irreversible mistake.":
        """取引所から自分のウォレットへ安全に移す順番。少額テストとネットワーク確認で、取り返しのつかない事故を防ぎます。""",
    "A wallet to hold the bitcoin (mobile or hardware)": """ビットコインを保管するウォレット（モバイルまたはハードウェア）""",
    "An exchange account": """取引所の口座""",
    "Copy the receiving address from your wallet": """ウォレットの受け取りアドレスをコピーする""",
    "Tap Receive in the wallet app and copy the address that starts with bc1q. That address works as your account number.":
        """ウォレットアプリで受け取りを押し、bc1qから始まるアドレスをコピーします。このアドレスが口座番号の役割をします。""",
    "Check that the network says Bitcoin (BTC) on the exchange": """取引所でネットワークが Bitcoin (BTC) か確認する""",
    "On the exchange withdrawal screen keep the coin on BTC, set the network to Bitcoin (BTC) and paste the address. Any other network cannot be recovered.":
        """取引所の出金画面でコインをBTCのまま、ネットワークをBitcoin (BTC) にしてアドレスを貼り付けます。他のネットワークは復元できません。""",
    "Send a small test amount first": """まず少額をテスト送金する""",
    "Send $10-20 before the full amount and confirm the deposit appears in the wallet. It is usually recorded within ten minutes and credited after two or three confirmations.":
        """全額の前に10〜20ドルを送り、ウォレットに入金が表示されるか確認します。通常は10分ほどで記録され、2〜3回の確認後に反映されます。""",
    "Send the rest and write the seed phrase on paper": """残りを送り、リカバリーフレーズを紙に書く""",
    "Send the remaining amount, then write the 12-24 seed words on paper in order and keep the sheets in two separate places. Never photograph them or store them in a messenger, a notes app or the cloud.":
        """残りを送り、ウォレットが示す12〜24語を順番どおり紙に書いて別々の2か所に保管します。写真に撮ったり、メッセージ・メモ帳・クラウドに保存したりしないでください。""",
    "If I lose my phone, are the coins gone?": """スマホを失ったらコインも消えますか？""",
    "No. The coins are recorded on the blockchain, not on the phone. Install the same wallet app on a new phone and enter the 12-24 seed words in order and the same wallet comes back. Lose the seed words as well and nothing can restore it; with an exchange app, account login and identity verification restore access.":
        """いいえ。コインはスマホではなくブロックチェーンに記録されています。新しい端末に同じアプリを入れ、12〜24語を順番どおり入力すれば同じウォレットが戻ります。フレーズまで失うと復元できません。取引所アプリならログインと本人確認で戻ります。""",
    "How much does a Bitcoin transfer cost?": """ビットコインの送金手数料はいくらですか？""",
    "It depends on how busy the network is. The recommended fee on 14 December 2026 was 1 sat/vB, when an ordinary transfer cost about $0.10-0.20. When blocks fill, the same transfer can cost thousands of won. Exchanges charge their own withdrawal fee on top, which does not apply between your own wallets.":
        """ネットワークの混雑具合で変わります。2026年12月14日の推奨手数料は1 sat/vBで、通常の送金は0.10〜0.20ドル程度でした。混雑すると同じ送金に数千ウォンかかります。取引所は出金手数料を別途取り、自分のウォレット間ではかかりません。""",
    "Why is a small test transfer necessary?": """なぜ少額テストが必要なのですか？""",
    "Because a Bitcoin transfer cannot be cancelled. One wrong character or the wrong network and the coins cannot be recovered, so a small first transfer keeps the cost of a mistake small.":
        """ビットコインの送金は一度送ると取り消せないからです。1文字の誤りやネットワークの選択違いでコインは戻りません。少額で先に試せば、失敗の代償を小さくできます。""",
    "Can I just leave the coins on the exchange?": """取引所に置いたままではだめですか？""",
    "For small amounts you trade often, an exchange wallet is convenient. But the exchange holds the keys, so if it halts withdrawals or fails, you cannot take the coins out. Money you keep for years belongs in a wallet where you hold the keys.":
        """少額をよく売買するなら取引所ウォレットは便利です。ただし鍵は取引所が持つので、出金停止やサービス障害でコインを出せなくなります。何年も置くなら鍵を自分で持つウォレットへ。""",
    "What happens if I lose the seed phrase?": """リカバリーフレーズを失うとどうなりますか？""",
    "The seed phrase is the only spare key. Without it, a broken device or a lost phone means the assets cannot be reached, and no support desk can restore them. Anyone who asks you for it is a scammer.":
        """リカバリーフレーズが唯一の予備の鍵です。機器の故障や端末の紛失時にフレーズがなければ資産にたどり着けず、サポートでも復元できません。聞いてくる相手はすべて詐欺です。""",
    "Bitcoin wallets in 3 minutes, then move coins safely": """ビットコイン・ウォレットを3分で理解し、安全に移す""",
    "A wallet is not a bucket for coins but a holder for keys. Compare three wallet types in pictures, then follow the four steps that move coins without a lost transfer.":
        """ウォレットはコインを入れる箱ではなく、鍵の保管庫です。3種類を図で比べ、送金事故なく移す4ステップをたどってください。""",
}

POST = [
    (r">How the public Bitcoin ledger relates to my wallet<", ">ビットコインの公開台帳と自分のウォレットの関係<"),
    (r"The public blockchain ledger on the left records who owns which coins; my wallet on the right holds the key that can move them\. The wallet signs a transaction with the key and sends it to the ledger, and reads the balance back from the ledger\.",
     "左のブロックチェーンの公開台帳に誰がどのコインを持つかが記録され、右の自分のウォレットにはそれを動かせる鍵だけがあります。ウォレットは鍵で取引に署名して台帳へ送り、残高を台帳から読み取ります。"),
    (r">Blockchain public ledger<", ">ブロックチェーンの公開台帳<"),
    (r">Where the coins are actually recorded<", ">コインが実際に記録される場所<"),
    (r">Block #902,113<", ">ブロック #902,113<"),
    (r">Block #902,114<", ">ブロック #902,114<"),
    (r">Block #902,115<", ">ブロック #902,115<"),
    (r">Same copy<", ">同じ複製<"),
    (r">Thousands of nodes<", ">世界中に数千台<"),
    (r">A block every 10 minutes · nobody can rewrite it<", ">10分ごとに1ブロック · 誰も書き換えられない<"),
    (r"① signed with the key", "① 鍵で署名して送信"),
    (r"② balance read back", "② 残高を読み取る"),
    (r">My wallet \(app or device\)<", ">自分のウォレット（アプリ・機器）<"),
    (r">Keys only · no coins here<", ">鍵だけ · コインはここにない<"),
    (r">Key holder<", ">鍵の保管庫<"),
    (r">Seed phrase =<", ">リカバリーフレーズ =<"),
    (r">spare key<", ">予備の鍵<"),
    (r">Delete the app, coins stay\.<", ">アプリを消してもコインは残る。<"),
    (r">Lose the key, they stay locked\.<", ">鍵を失えば取り出せない。<"),
    (r">Network</text>", ">ネットワーク</text>"),
    (r">Confirmed, then the rest<", ">着金を確認してから残り<"),
    (r">On paper, in two places<", ">紙に書いて2か所に<"),
    (re.escape('>$750–7,500</button>'), '>$750〜7,500</button>'),
    # Kurzfassung in den drei Karten (steht in <b> neben einem <p>)
    (re.escape('>Your coins sit in a ledger<'), '>コインは台帳にあります<'),
    (re.escape('>A wallet is a key holder<'), '>ウォレットは鍵の保管庫<'),
    (re.escape('>The spare key is the seed phrase<'), '>予備の鍵はリカバリーフレーズ<'),
]

PAGE = {
    # ---- ヒーロー
    14: """ビットコイン・ウォレット入門""",
    15: """ビットコイン・ウォレットを<span class="hl">3分</span>で理解し、安全に移す""",
    16: """ウォレットはコインを入れる箱ではなく、コインを出せる<strong>「鍵の保管庫」</strong>です。
        難しい用語は使いません。まず図を見て、送金事故を防ぐ順番だけをたどってください。""",
    17: """<span class="cf-fact"><strong>3種類</strong>を比較</span>
        <span class="cf-fact">移す<strong>4ステップ</strong></span>
        <span class="cf-fact"><strong>10秒</strong>で選べる</span>
        <span class="cf-fact">基準 <strong>2026.12.14</strong></span>""",
    18: """<a class="btn btn-sm btn-primary" href="#move">4ステップを見る →</a>
        <a class="btn btn-sm" href="#finder">10秒でウォレット診断 →</a>
        <a class="btn btn-sm btn-ghost" href="#types">3種類の図 →</a>
        <a class="btn btn-sm btn-ghost" href="#faq">初心者の質問5つ →</a>""",

    # ---- 3行まとめ
    19: """ウォレットの中ではなく、ブロックチェーンという公開台帳に記録されます。""",
    20: """コインを入れる器ではなく、台帳の記録を開ける鍵を保管します。""",
    21: """12〜24語。失えば終わり、見せても終わりです。""",

    # ---- 01 図
    22: """01 · 図で理解する""",
    23: """ビットコイン・ウォレットはどこにあり、何をしているのか""",
    24: """アプリを消してもコインが消えない理由は、この1枚の図にあります。""",
    25: """銀行にたとえると""",
    26: None,
    27: """左右にスクロールすると大きく見られます。""",
    28: """<strong>1行まとめ</strong> — 左の台帳には「誰がいくら持っているか」が世界中の数千台で同じ内容で書かれ、右のウォレットにはその記録を開ける鍵だけが入っています。
          だから銀行のように残高を預ける場所ではなく、<strong>自分の金庫の鍵を自分で持つ</strong>ことに近いものです。""",

    # ---- 取引所ウォレット
    29: """① 取引所ウォレット""",
    30: """Coinbase・Kraken・Binance の口座""",
    31: """「他人が預かってくれる銀行」 <em>— 窓口に預けてカードだけ使う感覚</em>""",
    32: """自分の鍵はなし · 取引所が保管""",
    33: """登録するだけで終わり、現金での売買がいちばん簡単です。ただし鍵は自分のものではないので、取引所が出金を止めれば自分のお金を引き出せません。""",
    34: """<span>便利さ</span><i class="wl-g-track"><span class="wl-g-fill" style="width:100%"></span></i><b>100</b>""",
    35: """<span>安全性</span><i class="wl-g-track"><span class="wl-g-fill" style="width:35%;--c:#38bdf8"></span></i><b>35</b>""",
    36: """<b>こんな人に</b> · 始めたばかり、少額、よく売買する""",

    # ---- モバイルウォレット
    37: """② モバイルウォレット""",
    38: """BlueWallet などのスマホアプリ（ホットウォレット）""",
    39: """「ポケットの中のウォレット」 <em>— 出しやすいが、いつも持ち歩く</em>""",
    40: """自分の鍵あり · アプリ内""",
    41: """無料アプリで受け取りも送金も自分で行います。スマホを失っても、リカバリーフレーズがあれば新しい端末で同じウォレットが戻ります。""",
    42: """<span>便利さ</span><i class="wl-g-track"><span class="wl-g-fill" style="width:85%"></span></i><b>85</b>""",
    43: """<span>安全性</span><i class="wl-g-track"><span class="wl-g-fill" style="width:65%;--c:#22c55e"></span></i><b>65</b>""",
    44: """<b>こんな人に</b> · 750ドル以下、お小遣いのように使うビットコイン""",

    # ---- ハードウェアウォレット
    45: """③ ハードウェアウォレット""",
    46: """Ledger・Trezor などのコールドウォレット""",
    47: """「インターネットの切れた個人金庫」 <em>— 大きなお金は倉庫に入れる感覚</em>""",
    48: """自分の鍵あり · 端末内""",
    49: """鍵はインターネットにつながらない小さな機器の中にあります。送るときだけパソコンに接続し、金額とアドレスを機器の画面で確認します。""",
    50: """<span>便利さ</span><i class="wl-g-track"><span class="wl-g-fill" style="width:45%"></span></i><b>45</b>""",
    51: """<span>安全性</span><i class="wl-g-track"><span class="wl-g-fill" style="width:95%;--c:#f7931a"></span></i><b>95</b>""",
    52: """<b>こんな人に</b> · 7,500ドル以上、何年も置いておくビットコイン""",
    53: """便利さ・安全性の点数は正解ではなく、3種類を同じ土俵で並べた相対比較です（100点満点）。
        安全性は「鍵を自分で管理しているか」をいちばん重く見ています。""",

    # ---- 02 4ステップ
    54: """02 · いちばん大事なところ""",
    55: """コインを自分のウォレットへ移す<span style="color:var(--btc)">4ステップ</span>""",
    56: """初心者がいちばん怖い送金事故。順番さえ守れば、ほとんど起きません。""",
    57: """取り消し不可 · キャンセル不可""",
    58: """図解の詳しいガイドを開く →""",
    59: """送金ガイドのリンクをコピー""",
    60: """図だけで追える詳しい版 · そのまま友人に送れます""",
    61: """進捗 <b id="wlDoneCount">0</b>/4 ステップ""",
    62: """最初から""",
    63: """ウォレットで受け取りアドレスをコピーする""",
    64: """<span class="wl-check-box" aria-hidden="true">✓</span>このステップ完了""",
    65: """ウォレットアプリの最初の画面で<strong>受け取り（Receive）</strong>を押すと、<strong>bc1q…</strong>から始まる長いアドレスが出ます。これが自分の口座番号です。""",
    66: """<span class="wl-addr-tag">例 · 実際の送金には使わないでください</span>
                  <span><span class="pfx">bc1q</span>h8v3xk2m9p4t7r6s5d0c2z8q1w7e4n3b6y9u</span>""",
    67: """先頭の<strong style="color:var(--btc)">bc1q</strong>は「ビットコインのアドレス」という印です。人によって違い、同じアプリでも新しいアドレスを作れます。""",
    68: """<span class="wl-tip-i" aria-hidden="true">💡</span>
                  <span><b>手で打ち込まないでください。</b>コピー＆ペーストだけを使います。1文字違えばコインはそのアドレスへ永久に移ります。</span>""",
    69: None,
    70: """取引所の出金画面でネットワークが <span>= Bitcoin (BTC)</span> か確認する""",
    71: """<span class="wl-check-box" aria-hidden="true">✓</span>このステップ完了""",
    72: """取引所で<strong>出金</strong>を押し、①コイン<strong>BTC</strong> ②ネットワーク<strong>Bitcoin (BTC)</strong> ③ウォレットアドレスを貼り付け ④数量 の順に入力します。""",
    73: """<span class="wl-warn-i" aria-hidden="true">⚠</span>
                  <span><b>別のネットワークを選ぶとコインは消えます。</b>BEP-20・ERC-20・Lightning は別のシステムで、コインは自分のウォレットアドレスに届かず、取り戻す方法もありません。取引所も復元できません。</span>""",
    74: """<span class="wl-tip-i" aria-hidden="true">💡</span>
                  <span>「ネットワークを間違えると復元できません」という案内が出ても正常です。もう一度読んで先へ進んでください。</span>""",
    75: None,
    76: """まず少額だけ送って着金を確認する""",
    77: """<span class="wl-check-box" aria-hidden="true">✓</span>このステップ完了""",
    78: """全額を送る前に<strong>10〜20ドル</strong>だけ送ります。ウォレットアプリに入金が表示され、残高が増えたか確認します。""",
    79: """通常は10分ほどで記録され、取引所は2〜3回の確認後に反映します。<strong>10〜30分は待つものだと考えてください。</strong>""",
    80: """<span class="wl-warn-i" aria-hidden="true">⚠</span>
                  <span><b>30分経っても表示されないときは、もう一度送らないでください。</b>まず取引所の出金履歴で状態とアドレスを確認します。二度送れば二度出ていきます。</span>""",
    81: None,
    82: """残りを全部送り、リカバリーフレーズを紙に書く""",
    83: """<span class="wl-check-box" aria-hidden="true">✓</span>このステップ完了""",
    84: """着金を確認したら残りを送ります。そのあとウォレットが示す<strong>リカバリーフレーズ12〜24語</strong>を順番どおり紙に書きます。これが資産の唯一の予備の鍵です。""",
    85: """<span class="wl-warn-i" aria-hidden="true">📵</span>
                  <span><b>写真・メッセージ・メモ帳・クラウドへの保存は禁止。</b>フレーズを撮っておくと、スマホやアカウントが破られた瞬間にコインも消えます。</span>""",
    86: """<span class="wl-warn-i" aria-hidden="true">🚫</span>
                  <span><b>「フレーズを教えて」という連絡は100%詐欺です。</b>ウォレット会社・取引所・警察のどこも聞きません。</span>""",
    87: """<span class="wl-tip-i" aria-hidden="true">📄</span>
                  <span>紙に2枚書いて<b>別々の2か所</b>（家の引き出し、実家など）に分けて置けば、片方が焼けても残せます。</span>""",
    88: None,
    89: """<span class="wl-tip-i" aria-hidden="true">🎉</span>
        <span><b>4ステップをすべて確認しました。</b>ウォレットアドレスをもう一度見て、フレーズが2か所に分かれているか最後に確認してください。</span>""",
    90: """チェックはこのブラウザにだけ保存されます（サーバーには送りません）。別の端末やシークレットウィンドウでは初期化されます。""",

    # ---- 03 診断
    91: """03 · 10秒で見つかる""",
    92: """2つ選ぶだけで、あなたのウォレットが出ます""",
    93: """金額帯と保管の目的だけを押してください。合うウォレットの種類と機種がすぐに出ます。""",
    94: """正解はひとつではありません · あなたの状況が基準""",
    95: """<b>Q1.</b> ビットコインをいくらくらい持っていますか？""",
    96: """750ドル以下""",
    97: """7,500ドル以上""",
    98: """<b>Q2.</b> どう保管するつもりですか？""",
    99: """よく売買する""",
    100: """長期で持つ""",
    101: """金額は「いま持っているビットコイン」が基準です。買い足す予定なら一つ上を選んでください。
            提案は一般的な目安で、投資助言ではありません。""",
    102: """<em aria-hidden="true">👆</em>
            <b>左の2つの質問を押してください</b>
            <span>選ぶとすぐに、おすすめのウォレットと理由がここに出ます。</span>""",
    103: """03-2 · 比較""",
    104: """人気ウォレット4種をひと目で""",
    105: """安全性・便利さは相対比較、価格は2026年12月14日の公式ストア価格です。""",
    106: """アフィリエイトリンクなし""",
    107: """取引所ウォレット""",
    108: """Coinbase・Kraken・Binance""",
    109: """無料""",
    110: """他人が預かってくれる銀行""",
    111: """登録・入出金・売買が1画面""",
    112: """フレーズを覚えなくてよい""",
    113: """鍵が自分のものではない""",
    114: """出金停止やサービス障害で凍結""",
    115: """<span>安全性</span><i class="wl-g-track"><span class="wl-g-fill" style="width:35%;--c:#38bdf8"></span></i><b>35</b>""",
    116: """<span>便利さ</span><i class="wl-g-track"><span class="wl-g-fill" style="width:100%;--c:#f7931a"></span></i><b>100</b>""",
    117: """<span>費用</span><b>無料 · 出金手数料は別</b>""",
    118: """モバイルウォレット · ホットウォレット""",
    119: """BlueWallet""",
    120: """無料""",
    121: """ポケットの中のウォレット""",
    122: """自分の鍵を自分で保管""",
    123: """無料・オープンソース、iPhone も Android も""",
    124: """端末の紛失や悪意あるアプリは自己責任""",
    125: """フレーズは自分で管理""",
    126: """<span>安全性</span><i class="wl-g-track"><span class="wl-g-fill" style="width:65%;--c:#22c55e"></span></i><b>65</b>""",
    127: """<span>便利さ</span><i class="wl-g-track"><span class="wl-g-fill" style="width:85%;--c:#f7931a"></span></i><b>85</b>""",
    128: """<span>費用</span><b>0ドル</b>""",
    129: """ハードウェアウォレット · コールドウォレット""",
    130: """Ledger Nano S Plus""",
    131: """有料""",
    132: """インターネットの切れた個人金庫""",
    133: """鍵は端末内、画面で確認""",
    134: """PC・Android に USB-C 接続""",
    135: """iPhone 単体では使えない""",
    136: """本体価格・送料、サポートは海外""",
    137: """<span>安全性</span><i class="wl-g-track"><span class="wl-g-fill" style="width:95%;--c:#f7931a"></span></i><b>95</b>""",
    138: """<span>便利さ</span><i class="wl-g-track"><span class="wl-g-fill" style="width:48%;--c:#f7931a"></span></i><b>48</b>""",
    139: """<span>価格</span><b>公式ストア 69ドル</b>""",
    140: """ハードウェアウォレット · コールドウォレット""",
    141: """Trezor Safe 3""",
    142: """有料""",
    143: """インターネットの切れた個人金庫""",
    144: """設計が公開（オープンソース）なのが強み""",
    145: """端末の画面とボタンで確認""",
    146: """タッチスクリーンではない（2ボタン）""",
    147: """本体価格・送料、サポートは海外""",
    148: """<span>安全性</span><i class="wl-g-track"><span class="wl-g-fill" style="width:94%;--c:#f7931a"></span></i><b>94</b>""",
    149: """<span>便利さ</span><i class="wl-g-track"><span class="wl-g-fill" style="width:50%;--c:#f7931a"></span></i><b>50</b>""",
    150: """<span>価格</span><b>公式ストア 79ドル</b>""",
    151: """価格は2026年12月14日時点の各社公式ストア価格（69ドル・79ドル）で、ウォン表示の場合は1ドル=1,325ウォンで換算しています。
        送料・税金・為替で変わり、販売店ごとにも違います。このページはどの製品も購入を勧めず、アフィリエイト報酬も受け取りません。仕様は各社の公式案内で確認してください。""",

    # ---- 04 FAQ
    152: """04 · よくある質問""",
    153: """初心者がいちばん多く聞く5つ""",
    154: """質問を押すと答えが開きます。""",
    155: """JSON-LD を含む""",
    156: """<span class="wb-q-no">01</span>
            <span class="wb-q-text">
              <strong>スマホを失ったらコインも消えますか？</strong>
              <span class="wb-q-lead">いいえ。コインは端末ではなく台帳にあります。フレーズがあれば戻ります。</span>
            </span>""",
    157: """<strong>コインはブロックチェーンの台帳にそのままあります。</strong>失ったのは鍵を入れていた入れ物（スマホ）だけです。新しい端末に同じウォレットアプリを入れ、12〜24語を順番どおり入力すれば同じウォレットが戻ります。""",
    158: """<strong>ただしフレーズまで一緒に失うと終わりです。</strong>ウォレットに「パスワード再設定」はありません。フレーズが紙にあり、その紙がどこにあるか覚えている必要があります。取引所アプリならログインと本人確認で戻ります。""",
    159: """<span class="wb-q-no">02</span>
            <span class="wb-q-text">
              <strong>送金手数料はいくらですか？</strong>
              <span class="wb-q-lead">いまは1件0.10〜0.20ドル程度。混雑すると数千ウォンまで上がります。</span>
            </span>""",
    160: """<strong>手数料はネットワークの混み具合で変わります。</strong>2026年12月14日時点の推奨手数料は1 sat/vBで空いており、通常の送金は0.10〜0.20ドル程度でした。取引が集中すると同じ送金が数千ウォンになります。""",
    161: """<strong>取引所の出金手数料は別にかかります。</strong>Upbit や Bithumb で出金すると、画面に表示される手数料が別途かかります。逆に自分のウォレット間の移動は取引所の手数料がなく、ネットワーク手数料だけです。""",
    162: """<strong>手数料を惜しんでネットワークを変えないでください。</strong>「安いネットワーク」を選んだ瞬間、それはビットコインではない別のコインになります。""",
    163: """<span class="wb-q-no">03</span>
            <span class="wb-q-text">
              <strong>なぜ少額テストが必要なのですか？</strong>
              <span class="wb-q-lead">送金は取り消せません。失敗の代償を10〜20ドルに抑える仕組みです。</span>
            </span>""",
    164: """<strong>ビットコインの送金は一度送ると取り消せません。</strong>銀行振込のように「間違えたので戻してください」は通じません。相手が見知らぬ人ならなおさらです。""",
    165: """<strong>アドレス1文字、ネットワーク1つの違いでコインは消えます。</strong>コピー＆ペーストでも前後に空白が入ったり、取引所が別のネットワークを選んだままになっていることがあります。10〜20ドルで先に試せば、その誤りを小さな金額で確認できます。""",
    166: """<strong>着金を確認してから残りを送ってください。</strong>確認せず全額を送るのが、初心者にいちばん多い失敗です。""",
    167: """<span class="wb-q-no">04</span>
            <span class="wb-q-text">
              <strong>取引所に置いたままではだめですか？</strong>
              <span class="wb-q-lead">少額・売買用なら問題ありません。大きな金額を長く置くなら話が変わります。</span>
            </span>""",
    168: """<strong>取引所ウォレットは自分の金庫ではなく、取引所が貸している口座です。</strong>画面の残高は、鍵を持つコインではなく、取引所の台帳に「預けた金額」として書かれた数字です。""",
    169: """<strong>だから取引所が出金を止めればコインを出せません。</strong>ハッキング、サービス停止、入出金停止は実際に起きており、そのとき自分の鍵がなければ打つ手はありません。""",
    170: """<strong>現実的な基準はこうです。</strong>売買するお金は取引所に、数か月以上置くお金は自分のウォレットに。大きな金額ならモバイルよりハードウェアウォレットが向いています。""",
    171: """<span class="wb-q-no">05</span>
            <span class="wb-q-text">
              <strong>リカバリーフレーズを失うとどうなりますか？</strong>
              <span class="wb-q-lead">戻す方法はありません。だから「買う」より「保管」が大事です。</span>
            </span>""",
    172: """<strong>リカバリーフレーズが唯一の予備の鍵です。</strong>機器が壊れたり端末を失ったとき、フレーズがなければ資産にたどり着けません。ウォレット会社のサポートでも復元できません。""",
    173: """<strong>逆に、他人に見せればその人が全部持っていけます。</strong>フレーズはパスワードではなく、鍵そのものです。「確認が必要だ」とフレーズを聞く電話・メッセージ・サイトはすべて詐欺です。""",
    174: """<strong>安全な保管の順番。</strong>①紙に手書きする ②順番を確認する ③別々の2か所に分ける ④写真・メッセージ・メモ帳・クラウドに残さない。この4つだけ守ってください。""",

    # ---- 末尾
    175: """あわせて読みたい""",
    176: """<a class="related-item" href="/en/why-bitcoin.html"><span>入門</span><strong>ビットコインはなぜあるのか — 3分でわかる仕組み</strong></a>
          <a class="related-item" href="/en/guides/bitcoin-wallet-transfer.html"><span>ガイド</span><strong>ビットコインを自分のウォレットへ移す4ステップ — 画面ごとに</strong></a>
          <a class="related-item" href="/en/bottom.html"><span>ツール</span><strong>底値ダッシュボード — いまは安い場所か</strong></a>""",
    177: """<strong>投資上の注意</strong> — このページの数値と文章はすべて情報提供が目的で、特定の資産やウォレット製品の売買・購入を勧めるものではありません。
      手数料・価格は基準日（2026.12.14）の値で変更されることがあります。ウォレット利用中の鍵の管理と送金の責任は利用者本人にあります。
      暗号資産は元本の全額を失う可能性がある高リスク資産で、投資判断とその結果の責任は投資者本人にあります。
      <a href="/en/about.html#disclaimer">免責事項の全文</a>""",
    196: """<span>データ: CoinGecko · alternative.me · mempool.space</span>""",
}
