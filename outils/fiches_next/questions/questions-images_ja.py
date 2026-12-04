# questions-images.py の日本語訳（形は T["en"] と同じ。{N:...} の中はフランス語のまま）。
# アニメーションの名前の例（idle, walk, walk_up…）は、Yop2D が読めるように英語のままにしてあるよ。
T = {
 "titre_page": "画像、アニメーション、絵の道具についての質問 | Yop2D Next",
 "description": "アニメーションを作る、スプライトシートを切る、画像の背景を消す、くっきりしたドット絵、タイルマップ、パララックス背景、かげ、ぼかし：Yop2D Next の答え。",
 "h1": "画像、アニメーション、絵の道具についての質問",
 "carte": ["画像とアニメーション", "アニメーション、スプライトシート、背景、タイル、ドット絵…"],
 "blocs": [
  ["p", "Yop2D Next の**画像**、**アニメーション**、**絵の道具**についての質問に、みじかく答えるよ。**太字**の名前は、画面に出ている名前だよ。"],
  ["tip", "わからない言葉がある？[Yop2D の用語集](guide:glossaire) を見てね。"],
  ["h2", "アニメーション（歩く、ジャンプ）を作るには？", "creer-animation"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Animations}** をタッチしてね。",
   "**+** をタッチして、アニメーションに名前をつけてね（たとえば **hero_walk**）。",
   "**{N:+ Ajouter des images (plusieurs d'un coup)}** をタッチ：画像をじゅんばんにえらんで（**{N:Projet}**、ライブラリ、または **{N:Importer depuis la tablette}**）、**{N:Valider}**。",
   "もっとはやく：**{N:Bibliothèque Yop2D Next}** のキャラクターを「アニメーションつき」でおく、切りわけたスプライトシート（つぎの質問）、または **{N:Atelier personnage}**。",
   "動かすには：動き方（質問「アニメーションに名前をつける」）か、ノード **{N:Jouer l'animation}**。"]]]],
  ["h2", "スプライトシートをアニメーションにするには？", "planche-animation"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Découper une planche}** をタッチして、大きな画像をえらんでね（または読みこんでね）。",
   "**{N:Colonnes}** と **{N:Lignes}** を決めてね：Yop2D がもう数をおすすめしているよ。からっぽのマスはとばすよ。",
   "**{N:Une animation par ligne}**（Yop2D が walk_down、walk_left のような名前をおすすめするよ；✎ で変えられるよ）か、**{N:Choisir les images à la main}**（マスをじゅんばんにタッチ）をえらんでね。",
   "**Create…** ボタンをタッチ（アニメーションの数が書いてあるよ）：アニメーションが **{N:Animations}** と、ノード **{N:Jouer l'animation}** に出てくるよ。",
   "ほかにも：**{N:RESSOURCES}** パネルの **{N:Fichiers}** タブで、画像をタッチ → **{N:Découper en animations}**。"]]]],
  ["h2", "アニメーションが自分で動くように名前をつけるには？", "noms-animations"],
  ["bloc", [["ul", [
   "**{N:Personnage de plateforme}** なら：名前に **idle**、**walk**、**jump**、**climb**、**crouch** を入れてね（フランス語の repos、marche、saut、grimpe、accroupi でもいいよ）。",
   "**{N:Personnage vu de dessus}** なら：向きもつけてね。たとえば **walk_up**、**walk_down**、**walk_left**、**walk_right**。",
   "キャラクターがいくつもいる？オブジェクトの名前ではじめてね：**hero_walk**、**villain_walk**。",
   "たしかめるには：**{N:⚙ Comportement de l'objet}** の **{N:ANIMATIONS JOUÉES TOUTES SEULES}** の部分。行をタッチすると、自分でアニメーションをえらべるよ；**{N:(automatique, par le nom)}** で、名前でえらぶやり方にもどるよ。",
   "ぜんぶのやり方：[動きに合わせてアニメーション](guide:faire-animations)。"]]]],
  ["h2", "ノードでアニメーションを動かすには？", "jouer-animation-noeud"],
  ["bloc", [["ul", [
   "ノード **{N:Jouer l'animation}**：オブジェクト、アニメーション、速さ（1 秒あたりのコマ数）、くりかえすかどうかをえらんでね。たとえば：**{N:Au démarrage}** → **{N:Jouer l'animation}**。",
   "**{N:Arrêter l'animation}** で最初の画像にもどるよ；**{N:Pause de l'animation}** と **{N:Reprendre l'animation}** で止めたり、またはじめたりするよ；**{N:Vitesse de l'animation}** でおそくしたり、速くしたりするよ。",
   "ノードではじめたアニメーションは、動いているあいだ、動き方の自動のアニメーションより先になるよ（こうげきにべんりだよ）。"]]]],
  ["h2", "画像の背景を消すには？", "effacer-fond"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Retoucher une image}** をタッチして、画像をえらんでね。または、オブジェクトをタッチして、インスペクターで **{N:Retoucher l'image…}**。",
   "道具 **{N:Effacer le fond}**：背景をタッチすると、すけるよ。ふちがのこったら、**{N:Tolérance}** を変えてね。",
   "**{N:Gomme}** で仕上げて、**{N:Rogner les bords vides}** でまわりのあいているところをとってね。",
   "**{N:Enregistrer}** で画像がおきかわるよ（その画像を使うオブジェクトも変わるよ）；**{N:Enregistrer une copie}** だと、もとの画像ものこるよ。"]]]],
  ["h2", "ドット絵がぼやけるのはなぜ？", "pixel-art-flou"],
  ["bloc", [["ul", [
   "小さな画像を大きくすると、なめらかにされるよ：ドットがぼやけるんだ。",
   "**{N:Menu}** ボタン → **{N:Réglages du jeu}** → **{N:Pixel art : pixels nets}** にチェックして、**{N:Valider}**。ドットがくっきりした四角のままになるよ。",
   "この設定はプロジェクトぜんぶにかかるよ：画像がきれいな高画質でかいてあるなら、チェックしないでね。"]]]],
  ["h2", "指で草や花をぬるには？", "peindre-herbe"],
  ["bloc", [["ol", [
   "2D シーンで、**{N:Ajouter}** → **{N:Outils}** → **{N:Pinceau de décor}** をタッチしてね。",
   "**{N:Ajouter des images…}**：草、花、小石。1 つか、いくつかタッチしてね（まぜてぬるよ）。",
   "指 1 本 = ぬる、指 2 本 = 動かす・ズーム。消すのは **{N:Gomme}**。キャラクターの **{N:Devant}** か **{N:Derrière}** をえらんでね。",
   "**{N:Terminé}** をタッチ：ぬったものぜんぶが、1 つの **{N:Décor peint}** オブジェクトになるよ。**{N:Bloque les personnages}** にチェックしないかぎり、何もじゃましないよ。"]]]],
  ["h2", "木を風でゆらすには？", "arbre-vent"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Animer un décor}** をタッチして、木の画像をえらんでね（はた、ほのお…でもいいよ）。",
   "ステップ **{N:1 Squelette}**：**{N:Poser pour moi}** で、ほねのくさりがおかれるよ。1 つめの点はくっついたまま、さきっぽがいちばん動くよ。",
   "ステップ **{N:3 Animer}**：動きをえらんでね（**{N:Balancer au vent}**、**{N:Drapeau, tissu}**、**{N:Flamme, bougie}**…）。",
   "ステップ **{N:4 Dans le jeu}**：**{N:Bouge dès le départ du jeu}** にチェックして（しないと動かないよ）、**{N:Poser dans la scène}**。"]]]],
  ["h2", "タイルマップを作るには？", "decor-tuiles"],
  ["bloc", [["ol", [
   "2D シーンで、**{N:Ajouter}** → **{N:Décors}** → **{N:Décor en tuiles}** をタッチ：**{N:Configurer les tuiles}** のまどが開くよ。",
   "**{N:Changer d'image}**：タイルがいっぱいの画像をえらんでね。**{N:Taille d'une case}**（Yop2D がよくあててくれるよ）と **{N:Taille de la carte (en cases)}** をたしかめてね。",
   "**{N:Marquer les tuiles solides}**：プレイヤーを止めるタイル（地面、かべ）をタッチすると、オレンジになるよ。そして **{N:Valider}**。",
   "インスペクターで **{N:Peindre}** をタッチ：指でタイルをおいてね（**{N:Gomme}**、**{N:Rectangle}**、**{N:Remplir}**、**{N:Pipette}**）。"]]]],
  ["h2", "Tiled で作ったステージを読みこむには？", "niveau-tiled"],
  ["bloc", [["ul", [
   "ステージ（.tmx か .tmj）とタイルの画像を、**.zip** に入れてね。",
   "2D シーンで：**{N:Ajouter}** → **{N:Fichiers}** → **{N:Niveau Tiled}**、そして zip をえらんでね。",
   "タイルのレイヤーはそれぞれ **{N:Décor en tuiles}** になるよ。「solid」か「collision」の設定があるタイルは、かたくなるよ。オブジェクトのレイヤーはゾーンになって、そのタイプがタグになるよ。"]]]],
  ["h2", "オブジェクトをステップごとに動かすには（動き）？", "mouvement-etapes"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Créer un mouvement}** をタッチして、動かす **{N:Objet de la scène}** をえらんでね。",
   "**{N:+ Étape}** をタッチして、そのステップでいてほしい場所にオブジェクトを動かしてね。**{N:Durée jusqu'à l'étape suivante}** と **{N:Allure}** を決めてね（回転、大きさ、すけぐあいもできるよ）。",
   "**{N:Voir}** でできあがりが見られるよ；**{N:Boucle}** でくりかえすよ。**{N:Enregistrer}** をタッチして名前をつけてね。",
   "**{N:Blueprint}** で：**{N:Jouer le mouvement (étapes)}**（オブジェクト + 動きの名前）。**{N:Arrêter le mouvement}** で、その場で止まるよ。",
   "行ったり来たりするだけのかんたんな足場なら：[動く足場](guide:faire-plateforme-mobile)。"]]]],
  ["h2", "ゆっくり動く背景（パララックス）を作るには？", "fond-parallaxe"],
  ["bloc", [["ul", [
   "動くカメラがいるよ：[主人公についていくカメラ](guide:faire-camera)。",
   "そのあと **{N:Au démarrage}** → **{N:Défilement du décor (profondeur)}**：背景のオブジェクト（山、空）をえらんで、**0.5** と書いてね。半分の速さで動くから、遠くにあるように見えるよ。",
   "**1** = ふつう；小さいほど遠い（**0** = 画面にくっつく）；1 より大きい = 前、手前に見えるよ。",
   "背景のそうごとにノードを 1 つ入れてね（たとえば、空は 0.2、山は 0.5）。"]]]],
  ["h2", "オブジェクトの下にかげをつけるには？", "ombre-objet"],
  ["bloc", [["ul", [
   "ノード **{N:Ombre sous l'objet}**：オブジェクトの下にやわらかいかげができて、動くとついていくよ。たとえば：主人公に **{N:Au démarrage}** → **{N:Ombre sous l'objet}**。",
   "こさ、はば、高さを決められるよ。消すには：同じノードで **いいえ**。",
   "タグを使うと、そのタグのオブジェクトぜんぶに、いっぺんにかげがつくよ。"]]]],
  ["h2", "画像をぼかすには（背景）？", "image-floue"],
  ["bloc", [["ul", [
   "ノード **{N:Flou de l'objet}**：遠くの景色を少しぼかす（3 から 6）と、おくゆきが出るよ。**0** = またくっきり。タグを使うと、なかまぜんぶがぼやけるよ。",
   "画像そのものに、いつもぼかしを入れておくなら：**{N:Retoucher une image}** → **{N:Contour, ombre, flou…}** → **{N:Flou}**。"]]]],
  ["tip", "歩いて、ジャンプして、止まって、そのたびに合ったアニメーションになる主人公なら：[動きに合わせてアニメーション](guide:faire-animations)。"]
 ]
}
