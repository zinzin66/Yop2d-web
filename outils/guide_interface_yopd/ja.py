"""Guide « Boutons et interface » (YopD), en japonais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "ボタン、スライダー、バー：YopD のインターフェース"
MENU = "ボタンと画面の部品"
SOUS_TITRE = "ガイド · スクリーンショット付き"
DESCRIPTION = "YopD の画面の部品の置き方と設定：テキスト付きボタン、スライダー、スイッチ、進行バー、その色とスタイルを画像付きで説明します。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopD テスト版 254 以降。"
PIED = "YopD · ボタンと画面の部品"
BLOCS = [
 ('h2', "何に使うの？", 'but'),
 ('p', "画面の部品とは、プレイヤーがタップしたり読んだりするものです。ボタン、スライダー、体力バー、カウンターなどです。"),

 ('h2', "部品を置く", 'poser'),
 ('ol', [
  "2D のシーンで**{N:+ Ajouter}**をタップします。",
  "部品を選びます。例：**{N:Bouton avec texte}**、**{N:Curseur}**、**{N:Interrupteur}**、**{N:Case à cocher}**、**{N:Barre de progression}**。",
  "置きたい場所へ引き、右の**{N:Réglages}**ウィンドウで設定します。",
 ]),
 ('tip', "ゲーム中にカメラが動くなら、**{N:Fixé à l'écran}**にチェックします。部品が画面の同じ場所に残ります。"),

 ('h2', "ボタンを設定する", 'bouton'),
 ('img', 'interface_1.jpg', "ボタンの設定（{N:Apparence}の部分）"),
 ('ul', [
  "**{N:Le texte}**：ボタンに書く文字です。**{N:Modifier le texte...}**ボタンで大きなウィンドウが開きます。説明は[テキスト](guide:texte)にあります。",
  "**{N:Bouton ON / OFF}**：「はい」にすると、スイッチのように押されたままになります。",
  "**{N:Couleur}**：ボタンの色です。",
 ]),

 ('h2', "スタイルを変える", 'style'),
 ('p', "色の下の**{N:Style...}**ボタンで、小さなウィンドウが開きます。"),
 ('img', 'interface_2.jpg', "ボタンのスタイルのウィンドウ"),
 ('ul', [
  "**{N:Couleur du texte}**：**{N:Auto}**なら、明るい文字か暗い文字を自動で選びます。",
  "**{N:Police}**：文字の書体です。",
  "**{N:Couleur du cadre}**：ボタンのまわりの線です。太さが 0 なら線は出ません。",
  "**角の丸み**：四角から完全な丸まで。",
  "**{N:Image}**：ボタンの中の画像です。文字の横、上、または画像だけにできます。",
 ]),
 ('p', "**{N:Style de départ}**で、すべて最初の状態に戻ります。"),
 ('p', "テスト版 260 から、ほかの部品にも**{N:Style...}**ボタンがあり、それぞれの設定ができます："),
 ('ul', [
  "**{N:Barre de progression}**：枠、角の丸み、**{N:Image}**：バーがあなたの画像になり、少しずつ見えてきます。",
  "**{N:Interrupteur}**と**{N:Curseur}**：枠、角の丸み、**{N:Couleur de la piste}**、**{N:Couleur du rond}**。",
  "**{N:Case à cocher}**：枠、角の丸み、**{N:Couleur du signe}**。",
  "**{N:Étoiles}**：**{N:Étoiles vides}**と**{N:Image}**（星のかわりに自分の絵を使えます）。",
  "**{N:Joystick}**：**{N:Couleur de la boule}**、**{N:Image du socle}**、**{N:Image de la boule}**。",
  "**{N:Bouton d'action}**：文字の色、フォント、枠、**{N:Texte (vide = auto)}**、画像。",
 ]),

 ('h2', "スライダーやバー", 'curseur'),
 ('p', "**{N:Départ, min, max}**：ゲーム開始時の値、いちばん小さい値、いちばん大きい値です。"),
 ('img', 'interface_3.jpg', "25 から始まるスライダー（0 から 100 まで）"),

 ('h2', "色を選ぶ", 'couleur'),
 ('p', "用意された色を選ぶか、大きな四角の中で指をすべらせるか、色のコードを書きます。スポイトはシーンから色を取ります。"),
 ('img', 'interface_4.jpg', "{N:Couleur}から開いた色の選択"),

 ('h2', "ノードとつなぐ", 'noeuds'),
 ('ul', [
  "**{N:Au clic sur un objet}**：プレイヤーがボタンをタップしたとき。",
  "**{N:Quand un élément d'interface change}**：プレイヤーがスイッチ、チェックボックス、スライダーを変えたとき。",
  "**{N:Valeur d'un objet}**を**{N:Progression}**にする：スライダーやバーの値を読みます。",
  "**{N:Modifier la progression}**：バーを増やしたり減らしたりします。",
 ]),

 ('h2', "うまくいかないとき", 'souci'),
 ('ul', [
  "**ボタンが何もしない**：**{N:Au clic sur un objet}**ノードが必要です。",
  "**ボタンが隠れている**：**Z** を大きくします。",
  "**スタイルのボタンがない**：YopD を更新してください（テスト版 260 以降）。3D シーンにはありません。",
 ]),

 ('h2', "さらに先へ", 'plus'),
 ('p', "場所、大きさ、不透明度は[オブジェクトの設定](guide:objet)を、スコアや選択を覚えるには[変数](guide:variables)を読んでください。"),
]
