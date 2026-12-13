# -*- coding: utf-8 -*-
import re
"""ビットコイン送金ガイド /ja/guides/bitcoin-wallet-transfer.html — 日本語（原本: en/guides/bitcoin-wallet-transfer.html）"""

ATTRS = {
    "title": """ビットコインを自分のウォレットへ移す4ステップ｜画面図でそのまま | BT Cycle""",
    "meta:description": """取引所から自分のウォレット（BlueWallet・Ledger）へビットコインを移す手順を画面図で1つずつ案内します。出金手数料の比較、ネットワーク Bitcoin の確認、10〜20ドルの少額テスト、リカバリーフレーズの保管まで4ステップ。""",
    "meta:keywords": """ビットコイン 移す方法, 取引所 出金, Binance 出金手数料, ウォレット 送金, BlueWallet 受け取り, ネットワーク Bitcoin, トラベルルール, リカバリーフレーズ""",
    "meta:author": """Chiyong Kim | BT Cycle 運営""",
    "meta:og:title": """ビットコインを自分のウォレットへ移す4ステップ｜画面図でそのまま""",
    "meta:og:description": """ネットワークは Bitcoin、まず10〜20ドルでテスト、フレーズは紙に。画面図だけで追える送金ガイドと取引所別の出金手数料比較。""",
    "meta:twitter:title": """ビットコインを自分のウォレットへ移す4ステップ""",
    "meta:twitter:description": """画面図だけで追える送金ガイド。取引所の出金手数料比較とネットワーク選択の注意点まで。""",
}

ALTS = {
    "On this page": """このページの目次""",
}

LD = {
    "How to move Bitcoin to your own wallet in 4 steps, screen by screen": """ビットコインを自分のウォレットへ移す4ステップ（画面図つき）""",
    "The order for moving bitcoin from an exchange to your own wallet, drawn screen by screen: a fee comparison, the Bitcoin network check, a small test transfer and seed-phrase storage.":
        """取引所から自分のウォレットへビットコインを移す順番を画面ごとに図示します。手数料比較、Bitcoinネットワークの確認、少額テスト、フレーズの保管まで。""",
    "Moving coins to your wallet": """コインを自分のウォレットへ移す""",
    "Move bitcoin from an exchange to your own wallet": """取引所から自分のウォレットへビットコインを移す""",
    "Four steps that move bitcoin from an exchange to your own wallet safely: copy the address, check the network, test with a small amount, then send the rest and store the seed phrase.":
        """取引所から自分のウォレットへ安全に移す4ステップ：アドレスをコピーし、ネットワークを確認し、少額で試し、残りを送ってフレーズを保管します。""",
    "Copy the bc1q receiving address from the wallet app": """ウォレットアプリで bc1q の受け取りアドレスをコピーする""",
    "In a wallet such as BlueWallet or Ledger Live, tap Receive and copy the address that starts with bc1q.":
        """BlueWallet や Ledger Live で受け取りを押し、bc1q から始まるアドレスをコピーします。""",
    "Check the network says Bitcoin (BTC) on the exchange": """取引所でネットワークが Bitcoin (BTC) か確認する""",
    "Paste the address on the exchange withdrawal screen and make sure the network is Bitcoin (BTC). BEP-20, ERC-20 or Lightning cannot be recovered.":
        """取引所の出金画面にアドレスを貼り、ネットワークが Bitcoin (BTC) か確認します。BEP-20・ERC-20・Lightning は復元できません。""",
    "Send a small amount first and confirm it arrives": """まず少額を送って着金を確認する""",
    "Send $10-20 before the full amount and check that the deposit appears in the wallet. It usually takes 10-30 minutes.":
        """全額の前に10〜20ドルを送り、ウォレットに入金が表示されるか確認します。通常10〜30分かかります。""",
    "Send the rest and write the seed phrase on paper": """残りを送り、フレーズを紙に書く""",
    "Once the test has arrived, send the remaining amount, then write the 12-24 seed words on paper in order and keep the sheets in two separate places.":
        """テストの着金を確認したら残りを送り、12〜24語を順番どおり紙に書いて別々の2か所に保管します。""",
    "Korea's 22% crypto tax — when and how much": """韓国の暗号資産22%課税 — いつ、いくら""",
    "Bitcoin: moving it to your own wallet in 4 steps": """ビットコインを自分のウォレットへ移す4ステップ""",
    "You do not have to read this. <strong>Follow the screen pictures.</strong> One wrong network choice and the coins never come back, so every step is drawn out in order.":
        """読む必要はありません。<strong>画面の図のとおりに進めてください。</strong>ネットワークを1つ間違えるとコインは戻らないので、順番を1つずつ図にしました。""",
}

POST = [
    # 図1
    (r">Copying the receiving address in a wallet app<", ">ウォレットアプリで受け取りアドレスをコピーする画面<"),
    (r"On the wallet app's Receive screen, the copy button and the bc1q address beside it are highlighted in green\.",
     "ウォレットアプリの受け取り画面。コピーボタンと、その横の bc1q アドレスを緑で強調しています。"),
    (r">← Receive<", ">← 受け取り<"),
    (r">My bitcoin address<", ">自分のビットコインアドレス<"),
    (r">Copy address<", ">アドレスをコピー<"),
    (r">Only this address receives · delete the app and the coins stay<", ">このアドレスだけが受け取る · アプリを消してもコインは残る<"),
    (r">Tap Receive<", ">受け取りを押す<"),
    (r">At the bottom of the wallet's first screen<", ">ウォレットの最初の画面の下にあります<"),
    (r">bc1q… is your account number<", ">bc1q… が自分の口座番号<"),
    (r">The QR is for checking; use the text<", ">QRは確認用、文字を使います<"),
    (r">Tap “Copy address”<", ">「アドレスをコピー」を押す<"),
    (r">Never type it by hand\. One wrong<", ">手で打ち込まない。1文字違えば<"),
    (r">character sends the coins there for good<", ">コインはそのアドレスへ永久に移ります<"),
    (r">Addresses differ per person, and you can make a new one\.<", ">アドレスは人によって違い、新しく作ることもできます。<"),
    (r">A receiving address only receives\. It cannot send\.<", ">受け取りアドレスは受け取るだけ。送金には使えません。<"),
    # 図2
    (r">Choosing Bitcoin as the network on an exchange withdrawal screen<", ">取引所の出金画面でネットワークに Bitcoin を選ぶ<"),
    (r"An exchange withdrawal screen\. In the network list Bitcoin \(BTC\) is marked green while BEP-20, ERC-20 and Lightning carry a red cross\. The place to paste the bc1q address is marked\.",
     "取引所の出金画面。ネットワーク一覧で Bitcoin (BTC) は緑、BEP-20・ERC-20・Lightning には赤い×が付いています。bc1q アドレスを貼る位置も示しました。"),
    (r">exchange\.com / withdraw<", ">exchange.com / 出金<"),
    (r">Withdraw BTC<", ">BTC 出金<"),
    (r">A withdrawal cannot be cancelled once submitted<", ">出金申請が完了すると取り消せません<"),
    (r">Network</text>", ">ネットワーク</text>"),
    (r">✓ this one<", ">✓ これ<"),
    (r">✕ choose this and coins vanish<", ">✕ 選ぶとコインが消える<"),
    (r">Receiving address<", ">受け取りアドレス<"),
    (r">Paste<", ">貼り付け<"),
    (r">Amount<", ">数量<"),
    (r">≈ \$15<", ">≈ 15ドル<"),
    (r">Submit withdrawal<", ">出金申請<"),
    (r">② Does it say Bitcoin\?<", ">② ここが Bitcoin か<"),
    (r">Read it with your own eyes<", ">必ず自分の目で確認<"),
    (r">BEP-20 and ERC-20 are other coins<", ">BEP-20・ERC-20 は別のコイン<"),
    (r">① Paste the address<", ">① アドレスは貼り付けで<"),
    (r">Make sure no space was<", ">前後に空白が<"),
    (r">picked up at either end<", ">入っていないか確認<"),
    (r">③ Check the amount, submit<", ">③ 数量を確認して申請<"),
    (r">The first transfer stays small<", ">最初の送金は少額だけ<"),
    (r">The fee is shown as well<", ">手数料も一緒に表示される<"),
    (r">Binance needs extra care<", ">Binance はとくに注意<"),
    (r">The network list has several<", ">ネットワークが複数あるので<"),
    (r">entries, so pick BTC \(Bitcoin\)<", ">BTC（Bitcoin）を自分で選び<"),
    (r">yourself\. Leaving the default<", ">ます。初期値のままだと<"),
    (r">can end in an accident\.<", ">事故につながります。<"),
    (r">Upbit and Bithumb in Korea support Bitcoin only\.<", ">韓国の Upbit・Bithumb は Bitcoin のみ対応です。<"),
    # 図3
    (r">Confirming arrival after a small test transfer<", ">少額テスト送金のあと着金を確認する画面<"),
    (r"On the left, the exchange's withdrawal receipt with three stages: request, block record, waiting for arrival\. On the right, the wallet app showing the deposit notification\.",
     "左は取引所の出金完了画面で、申請・ブロック記録・着金待ちの3段階。右はウォレットアプリの入金通知です。"),
    (r">Withdrawal submitted<", ">出金申請が完了<"),
    (r">It cannot be cancelled, but it has not arrived yet<", ">取り消しはできませんが、まだ着金前です<"),
    (r">Amount sent<", ">送った数量<"),
    (r">Withdrawal fee<", ">出金手数料<"),
    (r">To address<", ">受け取りアドレス<"),
    (r">Request received<", ">申請を受け付け<"),
    (r">The exchange has sent it<", ">取引所が送信しました<"),
    (r">Being recorded in a block<", ">ブロックに記録中<"),
    (r">About once every 10 minutes<", ">通常10分に1回<"),
    (r">Arrival confirmed \(10–30 min\)<", ">着金確認（10〜30分）<"),
    (r">Exchanges credit after 2–3 confirmations<", ">取引所は2〜3回の確認後に反映<"),
    (r">Wallet app · just now<", ">ウォレットアプリ · たった今<"),
    (r">Deposit received<", ">入金完了<"),
    (r">Balance 0\.0003 BTC · now held by your key<", ">残高 0.0003 BTC · これからは自分の鍵で保管<"),
    (r">2/2 confirmations<", ">2/2 確認完了<"),
    (r">Nothing after 30 minutes\?<", ">30分たっても表示されないとき<"),
    (r">Do not send again\. It goes out twice\.<", ">もう一度送らないでください。二度出ます。<"),
    (r">① Check the status in the withdrawal history<", ">① 出金履歴で状態を確認<"),
    (r">② Check the address was your wallet's<", ">② 送ったアドレスが自分のウォレットか確認<"),
    (r">③ Contact the exchange's support<", ">③ 取引所のサポートに問い合わせ<"),
    (r">Arrived\? Go to STEP 4<", ">着金したら STEP 4 へ<"),
    (r">Send the rest to the same address<", ">同じアドレスへ残りを送ります<"),
    # 図4
    (r">Writing the seed phrase on paper and keeping it in two places<", ">リカバリーフレーズを紙に書いて2か所に保管する図<"),
    (r"On the left, a sheet with the seed words numbered 1 to 12\. On the right, photographs, messengers and cloud storage are crossed out in red\. Below, a note to keep two sheets in two separate places\.",
     "左は1〜12番のフレーズが書かれた紙。右は写真・メッセージ・クラウド保存を赤い禁止印で消した図。下には紙2枚を別々の2か所に保管する案内があります。"),
    (r">Seed phrase \(12 words\) · example<", ">リカバリーフレーズ（12語）· 例<"),
    (r">Write them in the order the wallet showed<", ">ウォレットが示した順番のまま書きます<"),
    (r">The words above are only an example\. Yours differ\.<", ">上の単語は説明用の例です。実際は人によって違います。<"),
    (r">Change the order and it will not restore\.<", ">順番が変わると復元できません。<"),
    (r">Photo<", ">写真撮影<"),
    (r">Messenger<", ">メッセージ<"),
    (r">Notes &amp; cloud<", ">メモ・クラウド<"),
    (r">Keep the seed phrase digitally and the coins go with the phone\.<", ">フレーズをデジタルで残すと、端末が破られたときにコインも消えます。<"),
    (r">Two sheets → two separate places<", ">紙2枚 → 別々の2か所<"),
    (r">Home drawer<", ">家の引き出し<"),
    (r">Parents' house<", ">実家<"),
    (r">split<", ">分散<"),
    (r">Last check — practise a restore on a new device<", ">最後の点検 — 新しい端末で復元を一度練習<"),
    (r">Wipe the wallet and restore it from the words: if the balance comes back unchanged, the paper is right\.<", ">ウォレットを初期化し、フレーズで復元します。残高がそのまま出れば紙は正しい。<"),
    (r">Avoid pasting the words into a desktop screen\. Type them on the device only\.<", ">パソコンの画面に貼り付けるのは避けてください。端末に直接入力します。<"),
    (r">Scroll sideways to see the screen larger\.<", ">左右にスクロールすると大きく見られます。<"),
    (re.escape('>$750–7,500</button>'), '>$750〜7,500</button>'),
]

PAGE = {
    # ---- ヒーロー
    14: """送金ガイド""",
    15: """ビットコインを自分のウォレットへ移す<span class="hl">4ステップ</span>""",
    16: """読まなくても大丈夫です。<strong>画面の図のとおりに進めてください。</strong>
        ネットワークを1つ間違えるとコインは戻らないので、順番を1つずつ図にしました。""",
    17: """<span class="cf-fact">ステップ <strong>4つ</strong></span>
        <span class="cf-fact">所要時間 <strong>約30分</strong></span>
        <span class="cf-fact">取引所手数料 <strong>比較表</strong></span>
        <span class="cf-fact">基準 <strong>2026.12.14</strong></span>""",
    18: """このガイドを送る""",
    19: """知り合いにそのまま送る""",
    20: """ガイドのリンクをコピー""",
    21: """ほかのアプリで共有""",
    22: """ボタンを押すと要約とリンクがコピーされます。メッセージに貼り付けて送ってください。""",
    23: """1 · アドレスをコピー""",
    24: """2 · ネットワーク確認""",
    25: """3 · 少額テスト""",
    26: """4 · 全額 + フレーズ""",
    27: """取引所の手数料比較""",
    28: """よくある質問""",
    29: """<span class="tg-strip-i">1</span><span><b>ネットワークは Bitcoin (BTC)</b>別の名前を選ぶとコインが消えます。</span>""",
    30: """<span class="tg-strip-i">2</span><span><b>まず少額で</b>10〜20ドルを送って着金を確認してから全額を送ります。</span>""",
    31: """<span class="tg-strip-i">3</span><span><b>フレーズは紙に</b>写真・メッセージ・メモ帳への保存は禁止です。</span>""",

    # ---- STEP 1
    32: """ステップ 1""",
    33: """ウォレットで <span style="color:var(--btc)">bc1q…</span> の受け取りアドレスをコピーする""",
    34: """BlueWallet や Ledger Live などのウォレットアプリで「受け取り」を押すと、自分の口座番号が出ます。""",
    35: None,
    36: """左右にスクロールすると大きく見られます。""",
    37: """BlueWallet の画面をもとに描きました。Ledger Live も「Receive」に同じアドレスが出ます。""",
    38: """この順番で押してください""",
    39: """<b>1</b><span>ウォレットアプリを開いて<strong>受け取り（Receive）</strong>を押します。</span>""",
    40: """<b>2</b><span><strong>bc1q</strong> から始まるアドレスが出たら<strong>アドレスをコピー</strong>を押します。</span>""",
    41: """<b>3</b><span>コピーしたアドレスを取引所の出金画面に貼り付けます（ステップ2）。</span>""",
    42: """<span class="wl-tip-i" aria-hidden="true">💡</span>
              <span><b>bc1p から始まるアドレスも正常</b>です。どちらもビットコインのアドレスで、新しい方式（bc1p）のほうが手数料が少し安くなります。</span>""",
    43: """コピー＆ペーストだけを使う""",
    44: """先頭4文字（bc1q）と末尾4文字を目で照合する""",
    45: """手で書き写す""",
    46: """メッセージで受け取ったアドレスを使う""",

    # ---- STEP 2
    47: """ステップ 2""",
    48: """取引所の出金画面で <span style="color:var(--up)">ネットワーク = Bitcoin (BTC)</span> を確認""",
    49: """韓国の取引所は Bitcoin だけなので安全ですが、Binance は複数出るので自分で選びます。""",
    50: None,
    51: """左右にスクロールすると大きく見られます。""",
    52: """Upbit・Bithumb のウェブ画面をもとに描きました。Binance はネットワークが複数あるので、赤い案内を必ず確認してください。""",
    53: """この順番で押してください""",
    54: """<b>1</b><span>取引所で<strong>入出金 → BTC → 出金</strong>を押します。</span>""",
    55: """<b>2</b><span><strong>ネットワークが Bitcoin (BTC)</strong> か確認します。1つだけならそのままで大丈夫です。</span>""",
    56: """<b>3</b><span>ステップ1でコピーしたアドレスを<strong>受け取りアドレス</strong>欄に貼り付けます。</span>""",
    57: """<b>4</b><span>数量を入れて<strong>出金申請</strong>を押します。</span>""",
    58: """<span class="wl-warn-i" aria-hidden="true">⚠</span>
              <span><b>別のネットワークを選ぶとコインは消えます。</b>BEP-20（BSC）・ERC-20（ETH）・Lightning はビットコインではない別のシステムです。自分のウォレットアドレスに届かず、取引所も返せません。</span>""",
    59: """<span class="wl-warn-i" aria-hidden="true">🏦</span>
              <span><b>韓国の取引所では、100万ウォン（約750ドル）を超える個人ウォレットへの出金が止まることがあります。</b>トラベルルールにより Upbit は<b>登録済みの個人ウォレット</b>にしか送れず、登録できるウォレットも限られています（2026-12-14 時点のサポート案内）。大きな金額は分けて送るか、先にサポートへ確認してください。詳しくは<a href="#fees">手数料・ポリシーの比較</a>にまとめました。</span>""",

    # ---- STEP 3
    60: """ステップ 3""",
    61: """まず<span style="color:var(--btc)">少額</span>だけ送って着金を確認する""",
    62: """全額の前に10〜20ドルだけ送ります（韓国の取引所なら3〜5万ウォンが現実的です）。""",
    63: None,
    64: """左右にスクロールすると大きく見られます。""",
    65: """取引所は通常2〜3回の確認後に反映します。確認前は残高が0に見えることがあります。""",
    66: """この順番で確認してください""",
    67: """<b>1</b><span>全額ではなく<strong>少額</strong>だけ出金申請します。</span>""",
    68: """<b>2</b><span>ウォレットアプリを開いて<strong>入金が表示されるか</strong>見ます（10〜30分）。</span>""",
    69: """<b>3</b><span>着金したら<strong>同じアドレス</strong>へ残りを送ります。</span>""",
    70: """<span class="wl-tip-i" aria-hidden="true">💸</span>
              <span><b>韓国の取引所は手数料が定額</b>なので、2万ウォンを送っても1.3万ウォンがかかります。だからテストを3〜5万ウォンにする人が多いのです。</span>""",
    71: """<span class="wl-warn-i" aria-hidden="true">🔁</span>
              <span><b>全額を2回に分けると手数料も2回</b>です（0.0002 BTC × 2 ≈ 20ドル）。手数料が惜しければテスト金額を少し上げてください。</span>""",

    # ---- STEP 4
    72: """ステップ 4""",
    73: """残りを全部送り、<span style="color:var(--btc)">リカバリーフレーズ</span>を紙に書く""",
    74: """12〜24語のフレーズが、資産の唯一の予備の鍵です。""",
    75: None,
    76: """左右にスクロールすると大きく見られます。""",
    77: """手で書いて2か所に分けます。写真・メッセージ・メモ・クラウドはすべて禁止です。""",
    78: """この順番で進めてください""",
    79: """<b>1</b><span>ステップ3と<strong>同じアドレス</strong>へ残りを送ります。</span>""",
    80: """<b>2</b><span>ウォレットが示す<strong>フレーズ12〜24語</strong>を順番どおり紙に書きます。</span>""",
    81: """<b>3</b><span>1枚は家に、1枚は別の場所（実家・金庫）に分けて置きます。</span>""",
    82: """<span class="wl-warn-i" aria-hidden="true">📵</span>
              <span><b>写真・メッセージ・メモ帳・クラウドは禁止。</b>フレーズはパスワードではなく、鍵そのものです。</span>""",
    83: """<span class="wl-warn-i" aria-hidden="true">🚫</span>
              <span><b>「フレーズを教えて」という連絡は100%詐欺です。</b>ウォレット会社・取引所・警察のどこも聞きません。</span>""",

    # ---- 手数料
    84: """取引所の比較""",
    85: """出金手数料と難易度、2026年12月時点""",
    86: """ビットコインを個人ウォレットへ送るときにかかる費用と、初心者がつまずきやすいところをまとめました。""",
    87: """出金直前の画面が最終""",
    88: """<span class="badge">Upbit 0.0002 BTC</span>
        <span class="badge">Bithumb 0.0002 BTC</span>
        <span class="badge">Binance 0.00002 BTC</span>
        <span class="badge badge-up">ネットワーク手数料は別</span>""",
    89: """取引所""",
    90: """BTC 出金手数料""",
    91: """ドル換算（参考）""",
    92: """ネットワーク選択""",
    93: """ウォン入金""",
    94: """初心者の難易度""",
    95: """必ず知っておくこと""",
    96: """Upbit（韓国）""",
    97: """0.0002 BTC""",
    98: """<strong>Bitcoin のみ</strong>""",
    99: """可（ウォン）""",
    100: """<span class="badge badge-up">やさしい</span>""",
    101: """100万ウォン（≈750ドル）未満はアドレス登録後に出金。100万ウォン以上の個人ウォレットは<strong>登録済みウォレットのみ</strong>""",
    102: """Bithumb（韓国）""",
    103: """0.0002 BTC""",
    104: """<strong>Bitcoin のみ</strong>""",
    105: """可（ウォン）""",
    106: """<span class="badge badge-up">やさしい</span>""",
    107: """最低出金数量が0.001 BTC（≈50ドル）と案内されており、少額テストが難しいことがあります""",
    108: """Binance""",
    109: """0.00002 BTC""",
    110: """<strong style="color:var(--down)">複数</strong>（BTC · BSC · ETH · Lightning）""",
    111: """<strong style="color:var(--down)">不可</strong>（ウォン）""",
    112: """<span class="badge badge-down">注意が必要</span>""",
    113: """手数料は最も安いですが、<strong>必ず BTC（Bitcoin）を自分で選択</strong>。初期値が別のネットワークだとコインが消えます""",
    114: """<b>10ドルと1ドル</b> <span>同じ 0.0002 と 0.00002 BTC の違い</span> <em>韓国の取引所は定額0.0002 BTCなので、10回送ると約100ドルです。</em>""",
    115: """<b>ネットワーク手数料は別</b> <span>ウォレットから自分で送るとき</span> <em>2026-12-14 時点は 1 sat/vB、通常の送金で0.10〜0.20ドル程度です。</em>""",
    116: """<b>Upbit 会員同士は無料</b> <span>「すぐ出金」機能</span> <em>ただし自分の個人ウォレットへ移すのは通常の出金なので手数料がかかります。</em>""",
    117: """<span class="wl-warn-i" aria-hidden="true">🏦</span>
        <span>
          <b>100万ウォンを超える個人ウォレットへの出金は、取引所の方針を先に確認してください。</b>
          Upbit のサポート案内（2026-12-14 確認）によると、ウォン換算100万ウォン以上の個人ウォレット出金は<b>Upbit に登録した個人ウォレット</b>にのみ可能で、登録できるのは MetaMask・Kaia・Phantom・Polkadot・Kepler に限られ、<b>ハードウェアウォレットの登録はできません。</b>
          ビットコインを大きな金額で個人ウォレットへ移すなら、出金画面の案内を先に読み、止まる場合はサポート（1588-5682）に問い合わせるか金額を分けてください。
        </span>""",
    118: """<span class="wl-tip-i" aria-hidden="true">📌</span>
        <span>
          <b>ルールが変わりつつあります。</b>2026年8月、特定金融情報法の施行令改正でトラベルルールの基準額（100万ウォン）をなくし、すべての移転取引に広げる内容が議決されました。施行までは今のとおり100万ウォン基準ですが、移す前に取引所のお知らせを一度確認してください。
        </span>""",
    119: """手数料は Upbit の公開手数料表（2026-12-13 06:00 時点、BTC 0.0002・最小 0.00001 BTC）と各取引所の公開案内、Binance の出金画面の表示値を参照しました。
        ドル換算はビットコイン6,457万ウォン（2026-12-14 00:20 Bithumb 終値）と1ドル=1,325ウォンで計算しています。手数料・最低数量・方針は予告なく変わるため、<strong>出金直前の画面に表示される値</strong>が最終です。""",

    # ---- FAQ
    120: """よくある質問""",
    121: """移すときに詰まりやすいところ""",
    122: """<span class="wb-q-no">01</span>
            <span class="wb-q-text">
              <strong>出金できないと表示されます。なぜですか？</strong>
              <span class="wb-q-lead">ほとんどは3つのどれか — 2チャネル認証、アドレス未登録、100万ウォン基準。</span>
            </span>""",
    123: """<strong>① 2チャネル認証</strong>がないと、PCのウェブでしか出金できません。アプリで行うなら先に認証を設定してください。""",
    124: """<strong>② 出金アドレスの未登録。</strong>登録していないアドレスは100万ウォン未満でも止まります。取引所の「出金アドレス管理」で自分のウォレットアドレスを登録します。""",
    125: """<strong>③ 100万ウォン以上の個人ウォレット出金</strong>は、取引所に登録されたウォレットにのみ許可されます。ビットコインの個人ウォレットを登録できない取引所なら、金額を分けるかサポートに問い合わせてください。""",
    126: """<span class="wb-q-no">02</span>
            <span class="wb-q-text">
              <strong>10ドルの手数料が惜しいです。安く送る方法はありますか？</strong>
              <span class="wb-q-lead">送る回数を減らすのがいちばん確実です。</span>
            </span>""",
    127: """<strong>韓国の取引所の手数料は定額</strong>なので、金額に関係なく0.0002 BTC が引かれます。5万ウォンを送っても、500万ウォンを送っても同じです。""",
    128: """<strong>だから少額を何度も送ると損</strong>です。まとめて1回で送り、テストは1回だけにしてください。""",
    129: """<strong>Binance は 0.00002 BTC</strong> でずっと安いのですが、ウォン入金ができず、ネットワークも自分で選ぶ必要があります。初めてなら国内の取引所が安全です。""",
    130: """<span class="wb-q-no">03</span>
            <span class="wb-q-text">
              <strong>ネットワークを間違えました。取り戻せますか？</strong>
              <span class="wb-q-lead">ほぼ不可能です。だからステップ2がこのガイドの核心です。</span>
            </span>""",
    131: """<strong>別のネットワークで送ったコインは自分のウォレットアドレスに届きません。</strong>ビットコインのウォレットはビットコインネットワークの記録だけを読むからです。""",
    132: """<strong>受け取る側が同じネットワークに対応した取引所なら</strong>、その取引所が復元を手伝えることがあります。しかし個人ウォレットや未対応の取引所に届いた場合は事実上終わりです。""",
    133: """<strong>送る前にもう一度</strong> — ネットワーク欄の文字が<strong>Bitcoin (BTC)</strong> か、目で読んでから進んでください。""",
    134: """<span class="wb-q-no">04</span>
            <span class="wb-q-text">
              <strong>ウォレットアドレスは人に教えても大丈夫ですか？</strong>
              <span class="wb-q-lead">受け取りアドレスは教えて大丈夫。フレーズは絶対にだめです。</span>
            </span>""",
    135: """<strong>bc1q… のアドレスは「口座番号」</strong>です。知られても入金はできますが、コインを引き出すことはできません。支援や精算の受け取りに使って構いません。""",
    136: """<strong>フレーズは「パスワード＋鍵」</strong>です。教えればその人が全部持っていけます。""",
    137: """アドレスを教えるときは、<strong>ネットワークが Bitcoin</strong> であることも一緒に伝えてください。相手が別のネットワークで送ると届きません。""",

    # ---- 末尾
    138: """<a class="btn btn-primary" href="/en/wallets.html">ウォレット3種類の比較・10秒診断 →</a>
        <a class="btn" href="/en/wallets.html#move">4ステップの要点だけ見る →</a>""",
    139: """リンクを送る""",
    140: """要約 + リンクをコピー""",
    141: """ガイドのリンクをコピー""",
    142: """ほかのアプリで共有""",
    143: """あわせて読みたい""",
    144: """<a class="related-item" href="/en/wallets.html"><span>ツール</span><strong>ビットコイン・ウォレット比較 — 3種類の図と10秒診断</strong></a>
          <a class="related-item" href="/en/why-bitcoin.html"><span>入門</span><strong>ビットコインはなぜあるのか — 3分でわかる仕組み</strong></a>
          <a class="related-item" href="/en/guides/crypto-tax-22-percent-guide.html"><span>ガイド</span><strong>韓国の暗号資産22%課税 — いつ、いくら払うのか</strong></a>""",
    145: """<strong>投資上の注意</strong> — このページは情報提供が目的で、特定の取引所・ウォレット・資産の利用や売買を勧めるものではありません。
      手数料・方針・最低出金数量は基準日（2026.12.14）の値で変更されることがあり、実際の条件は各取引所の画面が優先します。
      送金アドレスとネットワークの確認、鍵の管理は利用者本人の責任です。
      <a href="/en/about.html#disclaimer">免責事項の全文</a>""",
    164: """<span>データ: Upbit・Bithumb の公開手数料表 · Binance 出金画面 · mempool.space</span>""",
}
