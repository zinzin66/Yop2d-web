# questions-ennemis.py の日本語訳（形は T["en"] と同じ。{N:...} の中はフランス語のまま）。
T = {
 "titre_page": "てきとたたかいについての質問 | Yop2D Next",
 "description": "ライフがへる、てきをふむ、うってくる・にげる・道をすすむてき、追いかけるミサイル、ボス、格闘ゲーム、タワーディフェンス：Yop2D Next の答え。",
 "h1": "てきとたたかいについての質問",
 "carte": ["てきとたたかい", "ライフがへる、うってくるてき、ボス、格闘、タワーディフェンス…"],
 "blocs": [
  ["p", "Yop2D Next の**てき**、**うつこと**、**たたかい**についての質問に、みじかく答えるよ。**太字**の名前は、画面に出ている名前だよ。"],
  ["tip", "わからない言葉がある？[Yop2D の用語集](guide:glossaire) を見てね。"],

  ["h2", "てきが主人公にさわったらライフをへらすには？", "perdre-vie-ennemi"],
  ["bloc", [["ul", [
    "ゲームの変数 **lives** を作って（**{N:Nouvelle variable}** ボタン、さいしょの数は 3）、てきにタグ **enemy** をつけてね（インスペクターの **{N:Tag (famille d'objets)}** の行）。",
    "ノード：**{N:Quand un objet touche un tag}**（オブジェクト **hero**、タグ **enemy**）→ **{N:Ajouter à une variable}**（**lives**、**-1**）→ **{N:Clignoter}**（オブジェクト **hero**、長さ **1500**）。",
    "このイベントは、さわるたびに 1 回だけ動くよ：主人公がてきにくっついたままでも、へるのはライフ 1 つだけだよ。",
    "3D では、主人公を追いかけるてきは、近くに来るとひとりでこうげきするよ：**{N:Quand un ennemi attaque}** イベントを使ってね。",
    "ライフの文字やゲームのおわりまで入った作り方：[ライフを 3 つにするには？](guide:faire-vies)。"]]]],

  ["h2", "てきをふんでたおすには？", "sauter-sur-ennemi"],
  ["bloc", [["ol", [
    "主人公は **{N:Personnage de plateforme}** の動き方だよ。てきにはタグ **enemy** がついているよ（たとえば **{N:Patrouille (va-et-vient)}** のてき）。",
    "**{N:Quand un objet touche un tag}**：オブジェクト **hero**、タグ **enemy**、**{N:Côté touché}** = 「オブジェクトの下（何かの上に立っている）」。主人公の下がてきにさわったときだけ、イベントが動くよ。",
    "それから：**{N:Détruire un objet}**（オブジェクト = **{N:L'objet impliqué (l'objet touché)}**、ふまれたてき）→ **{N:Impulsion (saut)}**（オブジェクト **hero**、力 **-12**）：主人公がはねるよ。",
    "てきに横からさわられたらライフをへらすなら：**{N:Quand un objet touche un tag}** をあと 2 つ、1 つは左がわ、1 つは右がわ。「どこでも」にはしないでね：そうすると、頭をふんでもライフがへってしまうよ。"]]]],

  ["h2", "てきにひとりでうたせるには？", "ennemi-qui-tire"],
  ["bloc", [["ol", [
    "たまの見本：**enemy_shot** という名前の小さなオブジェクトに、タグ **enemy_shot** をつけてね。画面の外において、**{N:Visible en jeu}** のチェックをはずしてね：Yop2D がうつたびにそのコピーを作るよ。",
    "**{N:Au démarrage}** → **{N:Répéter}**（**2** 秒ごと、回数 **0** = ずっと）。",
    "「毎回」の出口 → **{N:Tirer un objet}**：オブジェクト A **enemy**、**{N:Objet B}** **hero**、見本の名前 **enemy_shot**、**{N:Direction}** 「オブジェクトのほうへ（オブジェクト B でえらぶ）」。たまは主人公のほうにとんでいくよ。",
    "たまが主人公にさわったら：**{N:Quand un objet touche un tag}**（**hero**、**enemy_shot**）→ **{N:Détruire un objet}**（かかわったオブジェクト：たま）→ **{N:Ajouter à une variable}**（**lives**、**-1**）。",
    "てきがいくつもいる？**{N:Tirer un objet}** で、オブジェクト A を「# enemy」にしてね：このタグのオブジェクトがみんなうつよ。もっとくわしく：[たまをうつには？](guide:faire-tirer)。"]]]],

  ["h2", "にげるてきを作るには？", "ennemi-qui-fuit"],
  ["bloc", [["ul", [
    "**{N:Au démarrage}** → **{N:Fuir un objet}**：オブジェクト A = にげるもの（ニワトリ）、**{N:Objet B}** = 主人公、はやさ **3**。",
    "ひとりで主人公からはなれて、ずっとにげて、かべで止まるよ。",
    "画面から出ないようにするなら：**{N:Garder dans l'écran}**。止めるなら（つかまえたとき）：**{N:Arrêter l'objet}**。",
    "はんたいに、追いかけてくるてきなら：**{N:Poursuivre un objet}**（[主人公を追いかけるてき](guide:faire-poursuite) を見てね）。"]]]],

  ["h2", "めいろで道を見つけるてきを作るには？", "ennemi-labyrinthe"],
  ["bloc", [["ul", [
    "**{N:Au démarrage}** → **{N:Aller vers un objet (chemin)}**：オブジェクト A = おばけ、**{N:Objet B}** = 主人公。1 回でいいよ：主人公が動くと、道をまた考えなおすよ。",
    "いちばん近い道を、1 マスずつひとりで見つけて、かべをよけるよ：**{N:Sol / mur}** のオブジェクトと、タイルの景色の **{N:Tuiles solides}**。",
    "「ついた」の出口は、主人公にさわったときに動くよ。ななめ = はい：ななめにも動くよ。止めるには：**{N:Arrêter le chemin}**。",
    "決まった場所に行くなら（オブジェクトのほうではなく）：**{N:Aller à un point (chemin)}**。"]]]],

  ["h2", "てきに道をすすませるには？", "ennemi-suit-chemin"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Outils}** → **{N:Créer un parcours}** をタッチしてね。**{N:Nom du parcours}** をつけてね（たとえば **road**）。",
    "**{N:Poser des points}** で、スタートからゴールまで、シーンを 1 点ずつタッチしてね。▶ **{N:Voir passer}** で道が見られるよ。出口がいくつもある点は、分かれ道だよ。",
    "Blueprint で：**{N:Au démarrage}** → **{N:Suivre le parcours}**（オブジェクト = てき、道 **road**、はやさ **150**）。スタートにおかれて、点から点へ動くよ。",
    "「さいごについた」の出口は、道のおわりで動くよ。とちゅうで止めるなら：**{N:Arrêter le parcours}**。3D では：**{N:Suivre un parcours (3D)}**。",
    "かんたんな行ったり来たりでいい？[行ったり来たりするてき](guide:faire-patrouille) を見てね。"]]]],

  ["h2", "目当てを追いかけるミサイルを作るには？", "missile-guide"],
  ["bloc", [["ul", [
    "見本：画面の外にかくした **missile** という名前のオブジェクトで、画像は**右**を向いているもの。タグ **missile** をつけてね。",
    "**{N:Lancer un missile guidé (courbe)}**：オブジェクト A = うつもの、**{N:Objet B}** = 目当て、見本の名前 **missile**。ミサイルはまっすぐ出て、少しずつ目当てのほうへ曲がるよ：ほんとうのカーブだよ。",
    "小さな曲がり（2）= 大きなカーブ、大きな曲がり（8）= きゅうに曲がる。とべる時間がおわっても何にもあたらなければ、ひとりでばくはつするよ。",
    "ミサイルはさわっても何もしないよ：**{N:Quand un objet touche un tag}**（目当て、タグ **missile**）→ **{N:Détruire un objet}**（かかわったオブジェクト）→ ライフをへらす、を入れてね。"]]]],

  ["h2", "体力バーのあるボスを作るには？", "boss-barre-vie"],
  ["bloc", [["ol", [
    "ボスの名前は **boss** だよ。バー：**{N:Ajouter}** → **{N:Interface (HUD)}** → **{N:Barre de progression}**、名前は **boss_bar**、**{N:Valeur maxi}** 20、**{N:Valeur de départ}** 20。",
    "**{N:Au démarrage}** → **{N:Donner de la vie à l'objet}**（オブジェクト **boss**、体力 **20**）。",
    "**{N:Quand un objet touche un tag}**（オブジェクト **boss**、タグ **bullet**）→ **{N:Détruire un objet}**（かかわったオブジェクト：たま）→ **{N:Infliger des dégâts}**（オブジェクト **boss**、ダメージ **1**）。",
    "「まだ生きている」の出口 → **{N:Définir la progression}**（オブジェクト **boss_bar**、新しい進み `=boss.vie`）。「体力がない」の出口：ボスが消える → **{N:Changer de scène}** で勝ちの画面へ。",
    "3D ではもっとみじかいよ：ボスのインスペクターの **{N:Vie}** の部分で、**{N:Points de vie (0 = aucun)}** を決めて、**{N:Au-dessus de lui (pendant le jeu)}** = **{N:Barre de vie}** にしてね。それから **{N:Enlever des points de vie}** と **{N:Quand un objet n'a plus de vie}** イベント。"]]]],

  ["h2", "画面でタッチした場所にうつには？", "tirer-vers-doigt"],
  ["bloc", [["ul", [
    "**{N:Fin de clic}** → **{N:Tirer un objet}**：オブジェクト A **hero**、見本の名前 **bullet**、**{N:Direction}** 「指のほうへ（画面をタッチした場所）」。",
    "たまは主人公から、さいごにタッチした場所へとんでいくよ。ジョイスティックの上の指はかぞえないよ：動きながらねらえるよ。",
    "3D でも使えるよ：たまは地面と平らにとんで、地面のタッチした場所へ行くよ。",
    "たまの見本、はやさ、ほかの向き：[たまをうつには？](guide:faire-tirer)。"]]]],

  ["h2", "格闘ゲーム（パンチ、こうげきの場所）を作るには？", "jeu-de-combat"],
  ["bloc", [["ol", [
    "あいてにはタグ **enemy** がついているよ。**{N:Au démarrage}** → **{N:Donner de la vie à l'objet}**（オブジェクト **opponent**、体力 **100**）。",
    "**Punch** ボタン（**{N:Bouton avec texte}**）：**{N:Au clic sur un objet}**（**Punch**）→ **{N:Jouer l'animation}**（主人公、こうげきのアニメーション）→ **{N:Zone de coup (combat)}**（オブジェクト **hero**）。",
    "場所の設定：あたるもの **enemy**、ダメージ **0**（体力をへらすのはつぎのノードだよ）。「ゲームで場所を見せる」をはいにすると、大きさが見えて合わせられるよ。場所は主人公の前に、こうげきのあいだだけあらわれるよ。",
    "「あたった」の出口 → **{N:Infliger des dégâts}**（オブジェクト = かかわったオブジェクト、あたったあいて。ダメージ **10**）。「まだ生きている」→ **{N:Arrêt sur image (impact)}** と **{N:Jouer un son}**。「体力がない」→ ノックアウト：たとえば **{N:Changer de scène}**。",
    "あいてもやりかえす？あいてにも同じものを **{N:Répéter}** ではじめて、あたるもの = 主人公のタグにしてね（主人公にも体力をあげてね）。"]]]],

  ["h2", "タワーディフェンスを作るには？", "tower-defense"],
  ["bloc", [["ol", [
    "てきの道：**{N:Ajouter}** → **{N:Outils}** → **{N:Créer un parcours}**、名前は **road**（上の「道をすすませる」を見てね）。",
    "画面の外に 2 つの見本、**{N:Visible en jeu}** のチェックははずしてね：**enemy**（タグ **enemy**）と **bullet**（タグ **bullet**）。",
    "てきの波：**{N:Au démarrage}** → **{N:Répéter}**（2 秒ごと）→ **{N:Faire apparaître une copie sur un objet}**（オブジェクト A と **{N:Objet B}** = **enemy**）→ **{N:Suivre le parcours}**（かかわったオブジェクト = コピー、**road**）。「さいごについた」の出口 → **{N:Ajouter à une variable}**（**lives**、**-1**）→ **{N:Détruire un objet}**（かかわったオブジェクト）。",
    "タワー：**{N:Au démarrage}** → **{N:Répéter}**（1 秒ごと）→ **{N:Choisir une cible}**（オブジェクト **tower**、タグ **enemy**、いちばん近いもの、とどく長さ（ピクセル）**300**）→ 「目当てが見つかった」→ **{N:Tirer un objet}**（オブジェクト A **tower**、**{N:Objet B}** = かかわったオブジェクト、見本 **bullet**、向き「オブジェクトのほうへ」）。タワーはかくれたオブジェクトはねらわないよ：画面の外の見本 **enemy** はねらわれないよ。",
    "たまがあたる：**{N:Quand un objet touche un tag}**（オブジェクト「# enemy」、タグ **bullet**）→ **{N:Détruire un objet}**（かかわったオブジェクト：たま）→ **{N:Détruire un objet}**（**{N:L'objet de l'événement}**：てき）。"]]]],

  ["tip", "ひとりであらわれるてきは [あらわれるてき](guide:faire-apparitions) を、主人公の体力バーは [体力バー](guide:faire-barre-vie) を見てね。"]
 ]
}
