"""Page « Les bases avec les nœuds » (YopD), langue : ja. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "ノードの基本"
MENU = "ノードの基本"
SOUS_TITRE = "ミニカード：画像1枚、ノード数個、その設定。それだけです。"
DESCRIPTION = "YopD 初心者向けミニカード：オブジェクトの移動、ジャンプ、スコア、ライフ、シーンの切り替え、音の再生など。つないだノードの画像と設定を紹介します。"
DEPUIS = "**btn1**、**player**、**coin** などの名前は例です。自分のオブジェクトの名前を使ってください。"
PIED = "YopD · ノードの基本"
BLOCS = [
 ('ul', [
  "[ボタンでオブジェクトを動かす](#deplacer-bouton)",
  "[押している間だけ進む](#tenir)",
  "[ボタンでジャンプする](#sauter)",
  "[スコアを表示する](#afficher-score)",
  "[コインを拾う](#ramasser)",
  "[ライフを失う](#perdre-vie)",
  "[ライフがなくなったら最初から始める](#recommencer)",
  "[スコアが10になったら何かする](#score-10)",
  "[シーンを切り替える](#changer-scene)",
  "[オブジェクトを隠す、表示する](#cacher-montrer)",
  "[音を鳴らす](#jouer-son)",
  "[待ってから動かす](#attendre)",
 ]),

 ('h2', "ボタンでオブジェクトを動かす", 'deplacer-bouton'),
 ('p', "**btn1** をタップするたびに、**player** が右へ1メートル進みます。"),
 ('img', 'bases/{langue}/deplacer_bouton.png', "{N:Au clic sur un objet} → {N:Déplacer de}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Déplacer de}**：選ぶもの：**player**、**{N:X en plus}** = 1、**{N:Y en plus}** = 0。",
 ]),
 ('tip', "左へは X = -1。上へは X = 0、Y = 1。距離の単位はメートルです。10 にすると、すぐに画面の外へ出てしまいます。"),

 ('h2', "押している間だけ進む", 'tenir'),
 ('p', "指が **btn1** の上にある間 **player** が進み、指を離すと止まります。"),
 ('img', 'bases/{langue}/tenir.png', "{N:Au clic sur un objet} → {N:Avancer} · {N:Fin de clic sur un objet} → {N:Arrêter}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Avancer}**：選ぶもの：**player**、3 m/s。",
  "**{N:Fin de clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Arrêter}**：選ぶもの：**player**。",
 ]),
 ('tip', "2つの短い流れに分かれています。左へ進むには -3 にします。"),

 ('h2', "ボタンでジャンプする", 'sauter'),
 ('p', "**btn1** をタップするたびに、**player** がジャンプします。"),
 ('img', 'bases/{langue}/sauter.png', "{N:Au clic sur un objet} → {N:Sauter}"),
 ('ul', [
  "**準備**：**player** の動き方は **{N:Tombe (gravité)}**、地面は **{N:Solide (ne bouge pas)}** にします。",
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Sauter}**：選ぶもの：**player**、2 m。",
 ]),
 ('tip', "[動き方](guide:comportement)が **{N:Personnage de plateforme}** なら、ジャンプボタンは最初からあります。ノードは不要です。"),

 ('h2', "スコアを表示する", 'afficher-score'),
 ('p', "**btn1** をタップするたびに1点増え、画面の文字は自動で変わります。"),
 ('img', 'bases/{langue}/afficher_score.png', "{N:Au clic sur un objet} → {N:Ajouter à variable}"),
 ('ul', [
  "**準備**：変数 **score** を作ります。0 から始まる整数です（[作り方](guide:variables)）。",
  "**{N:Texte}**：**{N:Texte}** オブジェクトを置き、`Score: {score}` と書きます。ゲーム中は `{score}` が数字に変わります。ノードは不要です！",
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Ajouter à variable}**：選ぶもの：**score**、**{N:Combien en plus}** = 1。",
 ]),
 ('tip', "どの変数でも使えます。例：`Lives: {lives}`。"),

 ('h2', "コインを拾う", 'ramasser'),
 ('p', "**player** がコインに触れると、コインが消えてスコアが1増えます。この3つのノードで、すべてのコインに使えます。"),
 ('img', 'bases/{langue}/ramasser.png', "{N:Quand touche un tag} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**準備**：それぞれのコインの設定で、**{N:Tag}** の欄に **coin** と書きます。複数のオブジェクトに共通の目印です。",
  "**{N:Quand touche un tag}**：選ぶもの：**player**、**{N:Tag}** = **coin**。",
  "**{N:Détruire}**：選ぶもの：**{N:L'objet concerné}**。今触れたコインのことです。",
  "**{N:Ajouter à variable}**：選ぶもの：**score**、**{N:Combien en plus}** = 1。",
 ]),
 ('tip', "音を付けるには、最後に **{N:Jouer un son}** をつなぎます。"),

 ('h2', "ライフを失う", 'perdre-vie'),
 ('p', "**player** が敵に触れると、ライフが1つ減ります。"),
 ('img', 'bases/{langue}/perdre_vie.png', "{N:Quand touche un tag} → {N:Ajouter à variable}"),
 ('ul', [
  "**準備**：3 から始まる変数 **lives** を作り、それぞれの敵の **{N:Tag}** の欄に **enemy** と書きます。",
  "**{N:Quand touche un tag}**：選ぶもの：**player**、**{N:Tag}** = **enemy**。",
  "**{N:Ajouter à variable}**：選ぶもの：**lives**、**{N:Combien en plus}** = -1。",
 ]),
 ('tip', "ライフを増やすには、-1 の代わりに 1 にします。"),

 ('h2', "ライフがなくなったら最初から始める", 'recommencer'),
 ('p', "**lives** が 0 になると、ライフが元に戻り、ゲームが最初から始まります。"),
 ('img', 'bases/{langue}/recommencer.png', "{N:Variable changée} → {N:Si variable} → {N:Recommencer le jeu}"),
 ('ul', [
  "**{N:Variable changée}**：選ぶもの：**lives**。",
  "**{N:Si variable}**：選ぶもの：**lives**、**{N:est au plus}**、0。",
 ]),
 ('tip', "最後のノードは **{N:oui}** の出口につなぎます。「ライフを失う」と組み合わせて使います。"),

 ('h2', "スコアが10になったら何かする", 'score-10'),
 ('p', "**score** が 10 になると、メッセージが出ます。"),
 ('img', 'bases/{langue}/score_10.png', "{N:Variable changée} → {N:Si variable} → {N:Petit message}"),
 ('ul', [
  "**{N:Variable changée}**：選ぶもの：**score**。",
  "**{N:Si variable}**：選ぶもの：**score**、**{N:est égale à}**、10。",
  "**{N:Petit message}**：**{N:Le texte}** = **クリア！**",
 ]),
 ('tip', "スコアが 9 から 12 に飛ぶことがあるなら、**{N:est égale à}** の代わりに **{N:est au moins}** を選びます。最後のノードは **{N:oui}** の出口につなぎます。"),

 ('h2', "シーンを切り替える", 'changer-scene'),
 ('p', "**btn1** をタップすると、別のシーンが開きます。"),
 ('img', 'bases/{langue}/changer_scene.png', "{N:Au clic sur un objet} → {N:Aller à la scène}"),
 ('ul', [
  "**準備**：2つ目のシーンを作ります。",
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Aller à la scène}**：選ぶもの：**Level 2**。",
 ]),
 ('tip', "なめらかに切り替えるには、**{N:Aller à la scène en fondu}** ノードを使います。"),

 ('h2', "オブジェクトを隠す、表示する", 'cacher-montrer'),
 ('p', "**btn1** で **player** を隠し、**btn2** で元に戻します。"),
 ('img', 'bases/{langue}/cacher_montrer.png', "{N:Au clic sur un objet} → {N:Cacher} · {N:Au clic sur un objet} → {N:Montrer}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Cacher}**：選ぶもの：**player**。",
  "**{N:Au clic sur un objet}**：選ぶもの：**btn2**。",
  "**{N:Montrer}**：選ぶもの：**player**。",
 ]),
 ('tip', "**{N:Détruire}** だとオブジェクトは完全に消えます。**{N:Cacher}** なら、また表示できます。"),

 ('h2', "音を鳴らす", 'jouer-son'),
 ('p', "**btn1** をタップするたびに音が鳴ります。"),
 ('img', 'bases/{langue}/jouer_son.png', "{N:Au clic sur un objet} → {N:Jouer un son}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Jouer un son}**：選ぶもの：**{N:Pièce}**。",
 ]),
 ('tip', "プロジェクトに追加した音も、同じリストにあります。"),

 ('h2', "待ってから動かす", 'attendre'),
 ('p', "**btn1** をタップした2秒後に、**player** が消えます。"),
 ('img', 'bases/{langue}/attendre.png', "{N:Au clic sur un objet} → {N:Attendre} → {N:Cacher}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Attendre}**：2 s。",
  "**{N:Cacher}**：選ぶもの：**player**。",
 ]),
 ('tip', "待っている間も、ゲームのほかの部分は動き続けます。"),
]
