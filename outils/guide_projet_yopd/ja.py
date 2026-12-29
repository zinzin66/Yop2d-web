"""Guide « Le menu Projet » (YopNext), en japonais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext の「プロジェクト」メニュー：画面、共有、公開"
MENU = "プロジェクトメニュー"
SOUS_TITRE = "ガイド · スクリーンショット付き"
DESCRIPTION = "YopNext の「プロジェクト」メニューでは、ゲーム画面の設定、zip ファイルへの保存、Android の APK やウェブページとしての書き出しができます。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext テスト版 254 以降。スクリーンショットは英語です。"
PIED = "YopNext · プロジェクトメニュー"
BLOCS = [
 ('h2', "何に使うの？", 'but'),
 ('p', "ゲーム全体に関わることは、左上の**{N:Projet}**メニューにまとまっています。"),
 ('img', 'menus/{langue}/projet.png', "{N:Projet}メニュー。いちばん上はプロジェクトの名前"),

 ('h2', "ゲーム画面", 'ecran'),
 ('p', "**{N:Écran du jeu...}**ウィンドウで、プレイヤーに見える範囲を決めます。"),
 ('img', 'projet_2.jpg', "シーンの黄色い枠が、プレイヤーに見える範囲です"),
 ('ul', [
  "**{N:Forme de l'écran}**：横向きか縦向き。すべてのシーンで共通です。",
  "**{N:Taille de l'écran (toutes les scènes)}**：黄色い枠の大きさ（ピクセル）。この大きさの画像なら枠いっぱいになります。",
  "**{N:Adapter à l'écran du joueur}**：プレイヤーの画面の形がちがうとき。**{N:Garder la forme}**は黒い帯を付け、**{N:Étirer}**は画像が少しゆがみ、**{N:Remplir}**は枠の外の背景も見せます。",
  "**{N:Vitesse de « Déplacer de »}**：**{N:La même partout}**を選ぶと、どの端末でもオブジェクトが同じ速さで動きます。",
 ]),
 ('tip', "形は最初に決めましょう。あとで変えると、オブジェクトを置き直すことになります。"),

 ('h2', "プロジェクトを共有する", 'partager'),
 ('p', "**{N:Partager le projet (zip)...}**ウィンドウは、コピーを残したり、YopNext を持っている人にプロジェクトを渡したりするときに使います。"),
 ('img', 'projet_3.jpg', "プロジェクトの書き出しと読み込み"),
 ('ul', [
  "**{N:Exporter le projet (zip)}**：画像や音も含めて、全部が 1 つのファイルになります。保存する場所を選びます。",
  "**{N:Importer un projet (zip)...}**：受け取ったプロジェクトが自分のプロジェクトに加わります。開いているものは変わりません。",
 ]),
 ('tip', "ときどきコピーを作り、タブレット以外の場所にも置いておきましょう。"),
 ('tip', "**プロジェクトをインターネットに保管**：書き出すとき、保存先をたずねる画面で **Google Drive** か **Dropbox** を選びます（アプリのインストールが必要です）。タブレットが壊れても、プロジェクトは残ります。"),

 ('h2', "ゲームを公開する", 'publier'),
 ('p', "**{N:Publier le jeu (APK, page web)...}**ウィンドウは完成したゲームを作ります。プレイヤーに YopNext は必要ありません。"),
 ('img', 'projet_4.jpg', "ゲームの名前と、種類ごとのボタン"),
 ('ul', [
  "**{N:Nom du jeu}**：アイコンの下に出る名前です。",
  "**{N:Identifiant Android (vide = automatique)}**：空のままで、YopNext におまかせです。書く場合は、英字の言葉を空白なしで、点で区切ります：`myname.mygame`。",
  "**{N:Exporter le jeu en APK (Android)}**：Android のスマホやタブレットに入れるファイルです。",
  "**{N:Exporter le jeu web (un fichier HTML)}**：パソコンやスマホのブラウザで開くページです。",
  "**{N:Exporter le jeu pour Windows (.exe)}**：Windows 用のゲームです。パソコン版の YopNext にだけあります。[パソコン版 YopNext](guide:pc) を読んでください。",
 ]),
 ('tip', "すでに入れてあるゲームを更新するには、同じ名前と同じ ID のまま、同じ YopNext から書き出してください。"),

 ('h2', "うまくいかないとき", 'souci'),
 ('ul', [
  "**ゲームのまわりに黒い帯が出る**：画面の形が枠とちがいます。**{N:Remplir}**を試してください。",
  "**Android が APK を入れさせてくれない**：聞かれたら、不明なアプリのインストールを許可します。",
  "**ウェブ版で音楽が鳴らない**：画面を 1 回タップします。ブラウザがそれを待っています。",
  "**ID が受け付けられない**：点で区切った言葉が 2 つ以上必要です。",
 ]),

 ('h2', "さらに先へ", 'plus'),
 ('p', "プロジェクトを切り替えるには[ホーム画面](guide:accueil)を、1 つのシーンだけを設定するには[シーンの設定](guide:scene)を読んでください。"),
]
