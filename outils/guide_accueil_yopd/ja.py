"""Guide « L'écran d'accueil » (YopNext), en japonais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext のホーム画面"
MENU = "ホーム画面"
SOUS_TITRE = "ガイド · スクリーンショット付き"
DESCRIPTION = "YopNext の最初の画面：プロジェクトを探す、ゲームを作る、サンプルを開く、モジュールを入れる、言語やボタンの大きさを決める。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext テスト版 254 以降。スクリーンショットは英語です。"
PIED = "YopNext · ホーム画面"
BLOCS = [
 ('h2', "何のための画面？", 'but'),
 ('p', "YopNext の最初の画面です。上に 3 つのタブがあります：**{N:Mes projets}**、**{N:Exemples}**、**{N:Modules}**。左で選び、右でくわしい内容とボタンを見ます。"),
 ('img', 'accueil_1.jpg', "{N:Mes projets} タブ：左がプロジェクト、右が選んだプロジェクト"),

 ('h2', "{N:Mes projets}", 'projets'),
 ('p', "プロジェクトをタッチすると選べます。もう一度タッチすると開きます。右側には："),
 ('ul', [
  "**{N:Ouvrir}**：プロジェクトを編集します。**{N:▶  Jouer}**：すぐにゲームを始めます。",
  "**{N:Renommer...}**：名前を変えます。",
  "**{N:Dupliquer}**：コピーを作ります。大きな変更の前に便利です。",
  "**{N:Copies...}**：YopNext は最新の 3 つのバージョンを自動で残します（作業 10 分ごとに 1 つ）。**{N:Revenir à cette version}** をタッチすると前のバージョンに戻れます。",
  "**{N:Supprimer}**：YopNext が先に確認します。",
  "上の **{N:Importer (zip)...}**：.zip ファイルで受け取った YopNext のプロジェクトを追加します。",
 ]),
 ('att', "削除したプロジェクトは、バックアップもふくめて**二度と**戻りません。"),

 ('h2', "{N:Nouveau projet}", 'nouveau'),
 ('ol', [
  "上の **{N:+ Créer un projet...}** をタッチします。",
  "ゲームの名前を書きます。",
  "最初のシーンを選びます：**2D**、**3D**、または **{N:Novel}**（選択肢のある物語）。",
  "画面の向き **{N:Paysage (couché)}** か **{N:Portrait (debout)}** を選び、**{N:Créer}** をタッチします。",
 ]),
 ('img', 'accueil_2.jpg', "{N:Nouveau projet} ウィンドウ"),
 ('tip', "向きをまちがえた？ あとからプロジェクトの中で変えられます：**{N:Projet}** → **{N:Écran du jeu...}**。"),

 ('h2', "{N:Exemples}", 'exemples'),
 ('p', "できあがったゲームやデモです。開いて遊んだり、しくみを見たりできます。"),
 ('img', 'accueil_3.jpg', "{N:Exemples} タブ：右が選んだサンプル"),
 ('ol', [
  "フィルターか **{N:Chercher}** でサンプルを探します。",
  "タッチして説明を読み、**{N:Ouvrir}** をタッチします。必要ならダウンロードされます。",
  "あなたのコピーが **{N:Mes projets}** に入りました。中身はすべて変えられます。",
 ]),
 ('tip', "✓ は、すでに端末にあるサンプルの印です。**{N:Ouvrir}** はあなたのコピーをもう一度開き、**{N:Nouvelle copie}** は元のサンプルから始め直します。"),

 ('h2', "{N:Modules}", 'modules'),
 ('p', "ゲームに使える追加の画像、音、楽器です。必要なものだけ入れるので、YopNext は軽いままです。"),
 ('img', 'accueil_4.jpg', "{N:Modules} タブ：大きさは名前の下に書いてあります"),
 ('ol', [
  "モジュールをタッチし、**{N:Installer}** をタッチします。",
  "プロジェクトの中で **{N:Outils}** → **{N:Assets...}** → **{N:Bibliothèque YopNext}** を開きます。楽器は **{N:Outils}** → **{N:Musique...}** にあります。",
  "必要なものを選ぶと、プロジェクトにコピーされます。",
 ]),
 ('tip', "空きを増やすためにモジュールを削除できます。プロジェクトですでに使っているものは残ります。"),

 ('h2', "{N:Réglages} ⚙", 'reglages'),
 ('p', "右上の歯車 ⚙ をタッチします。"),
 ('img', 'reglages/{langue}.png', "{N:Réglages} ウィンドウ"),
 ('ul', [
  "**{N:Langue}**：13 の言語から選べます。[言語を選ぶ](guide:langue) を見てください。",
  "**{N:Taille}**：**{N:Petite}**、**{N:Normale}**、**{N:Grande}**、**{N:Très grande}** から選び、YopNext の文字とボタンの大きさを決めます。**{N:Petite}** はゲームの場所がいちばん広く、パソコン向けです。ゲームは変わりません。",
  "**{N:Statistiques anonymes}**：送りたくないときはチェックを外します。",
  "**{N:Guides}** と **Discord**：ヘルプを読んだり、質問したりできます。",
 ]),

 ('h2', "うまくいかないとき", 'souci'),
 ('ul', [
  "**サンプルがほとんどない**：インターネットが必要です。接続を確かめて ↻ をタッチします。",
  "**赤い字で「{N:Mettez YopNext à jour}」と出る**：そのサンプルには、お使いのものより新しい YopNext が必要です。",
  "**文字が小さすぎる**：⚙ をタッチし、**{N:Taille}** で **{N:Grande}** を選びます。",
  "**失敗してプロジェクトがこわれた**：そのプロジェクトを選び、**{N:Copies...}** をタッチします。",
 ]),

 ('h2', "さらに先へ", 'plus'),
 ('p', "最初のシーンを設定するには [シーンの設定](guide:scene)、主人公を動かすには [オブジェクトの動き方](guide:comportement) を読んでください。"),
]
