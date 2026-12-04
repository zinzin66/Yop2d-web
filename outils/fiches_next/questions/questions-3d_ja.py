# questions-3d.py の日本語訳（形は T["en"] と同じ。{N:...} の中はフランス語のまま）。
T = {
 "titre_page": "3D についての質問 | Yop2D Next",
 "description": "Yop2D Next で 3D ゲームを作ろう：はじめてのゲーム、カメラ、空、ブロックの景色、とりこんだ・動くモデル、てき、ライト、車、スマホでなめらかに動かすコツ。",
 "h1": "3D についての質問",
 "carte": ["3D についての質問", "カメラ、空、モデル、てき、車…"],
 "blocs": [
  ["p", "3D は Yop2D Next の大きな新しいきのうだよ。3D シーンは **{N:Nouvelle scène}** → **{N:Scène 3D}** で作るよ。シーンぜんたいの設定（カメラ、空、そうさ、ミニマップ、画質…）は、**{N:INSPECTEUR}** のいちばん上にある ⚙ **{N:Scène}** ボタンの中にあるよ：**{N:Réglages de la scène 3D}** ウィンドウだよ。"],
  ["tip", "**主人公**は、プレイヤーが動かすオブジェクトだよ：**{N:Personnage à la 3e personne}** か **{N:Véhicule (voiture, kart… conduit au joystick)}** の動き方のオブジェクトだよ。わからない言葉がある？[Yop2D の用語集](guide:glossaire) を見てね。"],

  ["h2", "はじめての 3D ゲームを作るには？", "premier-jeu-3d"],
  ["bloc", [["ol", [
    "**{N:RESSOURCES}** パネルの **{N:SCÈNES}** の部分：**{N:Nouvelle scène}** → **{N:Scène 3D}**、名前をつけて、**{N:Créer}**。",
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Sol (plaque)}** → **{N:Ajouter}**：これが地面だよ。",
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Chevalier animé}**：さいしょにおいたキャラクターが**主人公**になるよ（ジョイスティック、ジャンプ、ついていくカメラ）。",
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Pièce à ramasser}** を何回か。**{N:Blueprint}** で：**{N:Quand un objet touche un tag}**（オブジェクト **{N:Chevalier}**、タグ **piece**）→ **{N:Détruire un objet}**（オブジェクト **{N:L'objet impliqué (l'objet touché)}**）。",
    "**{N:Jouer}**：左にジョイスティック、右にジャンプボタン。ほかの場所に指をおくとカメラが回るよ。"]],
   ["tip", "できあがったゲームをこのシーンからはじめるなら：シーンのリストでもう一度タッチ → **{N:Scène de départ du jeu}**。"]]],

  ["h2", "エディターで 3D のオブジェクトを動かす・回す・大きさを変えるには？", "deplacer-objet-3d"],
  ["bloc", [["ul", [
    "オブジェクトをタッチすると、画面の下にバーが出るよ：**{N:Glisser}**（地面にそって）、**{N:Hauteur}**（上、下）、**{N:Tourner}**、**{N:Taille}**、**{N:Au sol}**（地面にもどす）、**{N:Copier}**。",
    "どうぐをオンにして、画面のどこでもいいから指をすべらせてね：オブジェクトがついてくるよ。**{N:Tourner}** なら、**{N:Crans 15°}** ボタンで少しずつ回るよ。",
    "ぴったりの数はインスペクターにあるよ：**{N:Position (cm)}**、**{N:Rotation (degrés)}**、**{N:Taille}**。100 cm = 1 メートル。Y = 高さ。",
    "どうぐなしなら：何もない場所に指 1 本でシーンのまわりを回る、指 2 本でズームと画面の移動。いくつものオブジェクトをいっぺんに：**{N:Choisir}** ボタン。"]]]],

  ["h2", "ブロックで景色を作るには？", "decor-en-blocs"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Décor en blocs}**：16 × 16 の草のゆかが、もうあるよ。",
    "インスペクターで **{N:Construire…}** をタッチしてね：**{N:Construire le décor en blocs}** ウィンドウに、上から見たゆかと 3D の見本が出るよ。",
    "**{N:Blocs}** でブロックをえらんで（草、土、石、木、坂、階段）、どうぐをえらんでね：**{N:Poser}**、**{N:Rectangle}**、**{N:Remplir}**、**{N:Gomme}**、**{N:Pipette}**。マスをタッチしてね。",
    "**−** と **+** でゆかの高さを変えるよ：1 だん上がると、かべ、とう、橋が作れるよ。",
    "**{N:Nouveau bloc…}**：自分の形（**{N:Cube}**、**{N:Demi-bloc}**、**{N:Rampe}**、**{N:Marches}**）とその **{N:Matière}**、または **{N:Ou un modèle de la bibliothèque 3D}**。**{N:Taille du décor}**：たての列、よこの列、だんの数。"]],
   ["tip", "ぜんぶかたいよ：主人公はその上を歩いて、坂や階段をのぼれるよ。"]]],

  ["h2", "丘のある地面を作るには？", "terrain-collines"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Terrain}**：丘のある 40 m の草の地面だよ。（**{N:RESSOURCES}** の **{N:Objets}** タブにもあるよ。）",
    "インスペクターの **{N:RELIEF}** の部分：**{N:Hauteur des collines (mètres)}**（0 = まったく平ら）、**{N:Taille des collines}**（**{N:Petites}**、**{N:Moyennes}**、**{N:Grandes}**）、**{N:Taille du terrain (mètres)}**。**{N:Nouvelle forme au hasard}** でべつの丘ができるよ。",
    "**{N:MATIÈRE}** の部分：**{N:Herbe}**、**{N:Sable}**、**{N:Neige}**、**{N:Terre}**… 主人公、てき、車は丘をのぼったりおりたりするよ。",
    "同じなかまに：**{N:Rampe}**、**{N:Escalier}**、**{N:Eau}**。"]]]],

  ["h2", "3D モデル（.glb、.fbx、.obj）をとりこむには？", "importer-modele-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Importer un modèle 3D}** → **{N:Ajouter}**：**{N:Modèles 3D}** ウィンドウが **{N:Mes modèles}** で開くよ。**{N:Importer}** をタッチして、タブレットのファイルをえらんでね。",
    "いちばんいいのは **.glb** だよ（テクスチャも入った 1 つのファイル）。これも使えるよ：.gltf、.fbx、.obj、またはモデルとテクスチャが入った **.zip**。",
    "モデルは **{N:Mes modèles}** に入るよ：タッチするとシーンにおけるよ。**{N:RESSOURCES}** → **{N:Objets}** → **{N:Mes modèles}** にもあるよ。",
    "いちばん大きくて 40 MB。モデルがとてもこまかいと、Yop2D が教えてくれるよ：キャラクターなら、三角形 5,000 から 30,000 くらいがいいよ。",
    "キャラクターが横向きやうしろ向きに歩く？インスペクターの **{N:Devant du modèle}** の行：**{N:Gauche}**、**{N:Droite}**、**{N:Derrière}** をためしてね。"]]]],

  ["h2", "とりこんだ 3D キャラクターを動かすには？", "animer-modele-importe"],
  ["bloc", [["ol", [
    "モデルをとりこんでおいてね（上の質問）。タッチすると：インスペクターの **{N:Animations}** の行に、アニメーションがいくつあるか出るよ。アニメーションのないモデルは動かないよ。",
    "**{N:Animations}** をタッチすると、**{N:Animations du modèle}** ウィンドウが開くよ。それぞれのとき（**{N:Repos (immobile)}**、**{N:Marche}**、**{N:Course}**、**{N:Saut (départ)}**、**{N:En l'air}**、**{N:Atterrissage}**、**{N:Attaque}**）に、モデルのアニメーションを 1 つ、または **{N:Aucune}** か **{N:Automatique}** をえらんでね（Yop2D が英語の名前から見つけるよ：idle、walk、run、jump…）。",
    "動き方をつけてね（**{N:Comportement}** の部分、**{N:Comment il bouge}** の行）：**{N:Personnage à la 3e personne}**、**{N:Ennemi qui poursuit le héros}**… そうすると、歩く、走る、ジャンプするときに、ひとりでちょうどいいアニメーションになるよ。",
    "決まったときのアニメーション（手をふる、おどる、こうげき）：**{N:Jouer une animation du modèle (3D)}** ノード。先に **{N:Objet}** をえらんで、それからリストの **{N:Animation}**。くりかえすなら **{N:En boucle}**。くりかえさないなら、おわったらいつものアニメーションにもどるよ。"]]]],

  ["h2", "カメラをえらぶには：主人公のうしろ、主人公の目、上から？", "choisir-camera"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}**（インスペクターのいちばん上）→ **{N:CAMÉRA DU HÉROS}** の部分：**{N:Derrière le héros}**（うしろから）、**{N:Par ses yeux}**（主人公の目で）、**{N:Vue de dessus}**。**{N:Distance}**：0 = 主人公の大きさに合わせる。",
    "これは、シーンに**主人公**（**{N:Personnage à la 3e personne}** か **{N:Véhicule (voiture, kart… conduit au joystick)}**）がいるときだけ使えるよ。主人公がいないと、ゲームはエディターの見え方のままだよ：**{N:Vue}** → **{N:Utiliser cette vue pour le jeu}**。",
    "ゲーム中に：**{N:Caméra 3D du héros}** ノード（たとえば、家に入ったら主人公の目で）。ほかのカメラ：**{N:Caméra qui suit un objet (3D)}**、**{N:Caméra libre (3D)}**。"]]]],

  ["h2", "3D でジャンプ、走る、アクションのボタンを入れるには？", "boutons-sauter-courir-action"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:COMMANDES DU HÉROS}** の部分、**{N:Toutes prêtes}** をえらんでね：ゲーム中に Yop2D がジョイスティックとボタンをおいてくれるよ。",
    "**{N:Bouton Sauter}**（もうチェックしてあるよ）、**{N:Bouton Action (attaque, parler, ouvrir…)}**、**{N:Bouton Courir (tenir appuyé)}** にチェックしてね。**{N:Taille du joystick}**、**{N:Taille des boutons}**、**{N:Joystick à droite (gaucher)}**、**{N:Transparence}** も決めてね。",
    "アクションボタンは Blueprint の **{N:Au bouton Action}** イベントをはじめるよ。アニメーションもえらべるよ：**{N:Coup (épée, poing)}**、**{N:Lancer un sort}**、**{N:Aucune animation}**。",
    "自分のボタンなら：**{N:Celles de mon HUD}** をえらんでね。HUD シーンに **{N:Joystick}** とボタンをおいて、ボタンに Jump、Run、Action という名前をつけてね。"]]]],

  ["h2", "空、時間、きりを変えるには？", "ciel-heure-brouillard"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:Réglages de la scène 3D}**：となりのシーンがその場で変わるよ。",
    "**{N:MOMENT DE LA JOURNÉE}**：**{N:Matin}**、**{N:Midi}**、**{N:Soir}**、**{N:Nuit}** で、太陽、光、空がいっぺんに決まるよ。好きなら、そのあと **{N:SOLEIL}** と **{N:LUMIÈRE D'AMBIANCE}** を変えてね。",
    "**{N:CIEL}**：**{N:Ciel dégradé}**、**{N:Couleur unie}**、**{N:Image}**（はばが高さの 2 ばいの画像。パノラマ写真みたいなもの）。",
    "**{N:BROUILLARD}**：**{N:Épaisseur}**（0 % = なし）と **{N:Couleur du brouillard}**。",
    "ゲーム中に：**{N:Ambiance 3D}** ノード（主人公が森に入ると夜になる）。"]]]],

  ["h2", "ミニマップを入れるには？", "mini-carte"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:MINI-CARTE}** の部分：**{N:En haut à gauche}** か **{N:En haut à droite}**（なくすなら **{N:Aucune}**）。",
    "ゲーム中、上から見た小さな丸い地図に、主人公のまわり 25 m が出るよ：景色ははい色、てきは赤、コインは黄色、チェックポイントは青。",
    "出るのはゲーム中だけで、エディターでは出ないよ。"]]]],

  ["h2", "3D でコインをひろうには？", "ramasser-3d"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Pièce à ramasser}**：回る金のコインで、すりぬけられて、タグ **piece** がついているよ。いくつかおいてね（下のバーの **{N:Copier}**）。",
    "Blueprint：**{N:Quand un objet touche un tag}**：オブジェクト = 主人公（たとえば **{N:Chevalier}**）、**{N:Tag (famille d'objets touchée)}** **piece**。",
    "→ **{N:Détruire un objet}**：オブジェクト **{N:L'objet impliqué (l'objet touché)}** → **{N:Ajouter à une variable}**：変数 **score**、1。"]],
   ["tip", "**score** 変数は **{N:VARIABLES DU JEU}** で作るよ：[変数を作って使う](guide:faire-variable) を見てね。見せるなら、下の HUD の質問を見てね。"]]],

  ["h2", "見回りしてこうげきする 3D のてきを作るには？", "ennemi-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Squelette ennemi}**：見回りをして、主人公を見つけると走ってきて、近くでこうげきするよ。タグ **ennemi** はもうついているよ。",
    "インスペクターの **{N:Comportement}** の部分：**{N:Vitesse (mètres par seconde)}**、**{N:Il voit le héros à (mètres, 0 = toujours)}**、**{N:Il attaque à (mètres, 0 = jamais)}**、**{N:Une attaque toutes les (secondes)}**、**{N:Longueur de sa ronde (mètres, 0 = reste à sa place)}**。てきは向いている方向に歩くよ：**{N:Rotation (degrés)}** の 2 つ目の数（Y）を変えてね。",
    "こうげきすると、**{N:Quand un ennemi attaque}** イベントがはじまるよ：**{N:Ajouter à une variable}**（ライフ、-1）につなげてね。",
    "どのモデルでもてきにできるよ：**{N:Comment il bouge}** → **{N:Ennemi qui poursuit le héros}**、または **{N:Ennemi qui patrouille (va-et-vient)}**（まっすぐ行ったり来たりで、追いかけない）。"]]]],

  ["h2", "主人公があなに落ちないようにするには（落ちるようにするには）？", "tomber-dans-le-vide"],
  ["bloc", [["ul", [
    "さいしょ、3D シーンにはどこにでも見えないゆかがあるよ：地面がなくても、ぜったいに落ちないよ。",
    "あなのあるゲームなら：⚙ **{N:Scène}** → **{N:SOL}** の部分 → **{N:Vide autour des sols}**。地面から出た主人公は落ちるよ。**{N:Sol invisible partout}** で見えないゆかがもどるよ。",
    "主人公は、さいごにさわった **{N:Point de passage}**（**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Point de passage}**）にもどるよ。なければスタートの場所にもどるよ。",
    "落ちるたびに、**{N:Quand le héros tombe}** イベントがはじまるよ：**{N:Ajouter à une variable}**（ライフ、-1）につなげてね。"]]]],

  ["h2", "3D ゲームにスコアやライフ（HUD）を見せるには？", "hud-3d"],
  ["bloc", [["ol", [
    "**{N:RESSOURCES}** パネルの **{N:SCÈNES}** の部分：**{N:Nouvelle scène}** → **{N:Scène 2D}**、名前は **HUD**。文字（**{N:Ajouter}** → **{N:Textes}** → **{N:Texte}**）を入れて、名前を **score_label** にしてね。",
    "HUD の Blueprint：**{N:Quand une variable change}**（変数 **score**）→ **{N:Modifier un texte}**：オブジェクト **score_label**、`=score`。",
    "3D シーンの Blueprint：**{N:Au démarrage}** → **{N:Ouvrir un HUD}**：シーン **HUD**。",
    "**{N:Jouer}**：HUD が 3D の上に出て、点をとるたびに文字が変わるよ。"]],
   ["tip", "HUD なしで、3D キャラクターの上に体力バーを出すなら：インスペクターの **{N:Vie}** の部分、**{N:Au-dessus de lui (pendant le jeu)}** → **{N:Barre de vie}**。"]]],

  ["h2", "ランプ、たいまつ、スポットライトを入れるには？", "lumieres-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Lumières}**：**{N:Lampe}**（丸い光）、**{N:Torche}**（ほのお）、**{N:Projecteur}**（光のコーン）。**{N:RESSOURCES}** の **{N:Objets}** タブにもあるよ。",
    "インスペクターの **{N:LUMIÈRE}** の部分：**{N:Sorte}**、**{N:Force (%)}**、**{N:Portée (m)}**、**{N:Vacille comme une flamme}**。もっと上に、その **{N:Couleur}**。",
    "光は夜のほうがよく見えるよ：⚙ **{N:Scène}** → **{N:MOMENT DE LA JOURNÉE}** → **{N:Nuit}**。スポットライトは下をてらすよ：回してね（**{N:Rotation (degrés)}**、X か Z）。近くにおく光は 8 つまでにしてね。",
    "ゲーム中に：**{N:Régler une lumière (3D)}** ノード：**{N:Allumer}**、**{N:Éteindre}**、色、強さ、とどく長さ。時間をつけるとなめらかに変わるよ。"]]]],

  ["h2", "オブジェクトのそざい（草、木、金属、水）を変えるには？", "matiere-3d"],
  ["bloc", [["ul", [
    "形（立方体、ボール、ゆか、坂、地面…）をタッチ：インスペクターの **{N:MATIÈRE}** の部分：**{N:Couleur unie}**、**{N:Herbe}**、**{N:Pierre}**、**{N:Sable}**、**{N:Bois}**、**{N:Briques}**、**{N:Terre}**、**{N:Neige}**、**{N:Métal}**。**{N:Taille du motif (mètres)}** でもようを大きくしたり、こまかくしたりできるよ。",
    "**{N:Brille (éclaire autour de lui)}**：まほうの玉、クリスタル、ランプに。",
    "水はべつのオブジェクトだよ：**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Eau}**（すきとおって、なみがある面。中では主人公がゆっくり動くよ）。",
    "ゲーム中や、とりこんだモデルには：**{N:Matière d'un objet (3D)}** ノード（ぴかぴか、つやなし、金属、自分で光る）。"]]]],

  ["h2", "キャラクターの手に剣を持たせるには？", "epee-dans-la-main"],
  ["bloc", [["ol", [
    "剣をシーンにおこう：**{N:Ajouter}** → **{N:Bibliothèque 3D}** → **{N:Armes}** タブ（剣、大剣、盾）、または読みこんだモデル。持つ向きになるように、エディターで回しておこう。",
    "Blueprint：**{N:Au démarrage}** → **{N:Accrocher à une main (3D)}**：オブジェクト = 剣、**{N:Objet B}** = キャラクター（動く 3D モデル）、**{N:Comment}**：**{N:Accrocher}**、**{N:Où}**：**{N:Main droite}**。",
    "剣はキャラクターの動きにぜんぶついていくよ。ほかの場所：**{N:Main gauche}**、**{N:Tête}**（ぼうし）、**{N:Dos}**（かばん）、**{N:Pied droit}**、**{N:Pied gauche}**。",
    "はなすなら：同じノードで **{N:Comment}**：**{N:Décrocher}**。手が見つからないなら：**{N:Nom exact de l'os (facultatif)}** にほねの名前を書いてね。"]]]],

  ["h2", "映画みたいなカメラ（みじかいムービー）を作るには？", "camera-cinema"],
  ["bloc", [["ul", [
    "**{N:Caméra cinéma (3D)}** ノード：**{N:Objet}** = 見せたいもの（開くドア、やってくるボス）、**{N:Durée (secondes)}**、**{N:Distance (mètres)}**、**{N:Hauteur (mètres)}**。そのあと、カメラはひとりで主人公にもどるよ。",
    "**{N:Le héros attend}** = はい：そのあいだ、プレイヤーは動けないよ。つぎのノードは、そのあとにはじまるよ。",
    "れい：主人公がレバーにさわる → **{N:Bouger en douceur (3D)}**（ドアが上がる）→ ドアに **{N:Caméra cinéma (3D)}**。",
    "いくつものカット：**{N:Caméra à la place d'un objet (3D)}**（かくした小さなオブジェクトがカメラになる）か **{N:Caméra libre (3D)}**。そのあと **{N:Caméra 3D du héros}** で、カメラを主人公にもどすよ。"]]]],

  ["h2", "オブジェクトの前に何があるか（主人公が見えているか）を知るには？", "devant-un-objet"],
  ["bloc", [["ul", [
    "**{N:Rayon : qu'y a-t-il devant ? (3D)}**：見えない光線がオブジェクトから出て（**{N:Direction}**：**{N:Devant}**、**{N:Derrière}**、**{N:À gauche}**、**{N:À droite}**、**{N:En haut}**、**{N:En bas}**）、**{N:Portée (mètres)}** までとどくよ。**{N:Touche quelque chose}** の出口：あたったオブジェクトが、かかわったオブジェクトになるよ。あたらなければ **{N:Rien}**。",
    "**{N:Seulement les objets du tag (vide = tout)}**：ほかのオブジェクトは気にしないよ（前にかべがある？レーザーのたま？）。",
    "**{N:Si l'objet en voit un autre (3D)}**：オブジェクトに **{N:Objet B}** が見えている？じゅうぶん近くて、**{N:Champ de vision (degrés, 360 = tout autour)}** の中で、かべのうしろにかくれていない（**{N:Les murs cachent la vue}**）。出口は **{N:Le voit}** / **{N:Ne le voit pas}**。",
    "ずっとしらべるなら **{N:À chaque image}** のあとにおいてね（けいほうを鳴らす見はり）。まわりのオブジェクトぜんぶなら：**{N:Pour chaque objet proche (3D)}**。"]]]],

  ["h2", "3D の車のゲームを作るには？", "jeu-de-voiture"],
  ["bloc", [["ul", [
    "いちばんかんたんなのは：**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Voiture}**。まだ主人公がいなければ、主人公になるよ：ジョイスティック上 = はやくなる、下 = ブレーキ、それからバック、左 / 右 = 曲がる。カメラは車のうしろにさがるよ。",
    "インスペクター：**{N:Vitesse maxi (mètres par seconde)}** と **{N:Maniabilité (%)}**。自分の車のモデルなら：**{N:Comment il bouge}** → **{N:Véhicule (voiture, kart… conduit au joystick)}**。",
    "丘のある **{N:Terrain}**、**{N:Caisse qui tombe}** と **{N:Ballon qui rebondit}** をいくつか入れてね：車がおしていくよ。",
    "開いてみるれい：さいしょの画面 → **{N:Exemples de jeux}** → **{N:Slalom en voiture}**、**{N:Course dans les collines}**。",
    "ほかのものを動かすなら（ビー玉、うちゅうせん）：**{N:Déplacer au joystick (3D)}** と **{N:Caméra qui suit un objet (3D)}**、HUD に **{N:Joystick}** をおいてね。"]]]],

  ["h2", "小さなスマホで 3D ゲームをなめらかにするには？", "jeu-3d-fluide"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:NIVEAU DE QUALITÉ}**：**{N:Bas}**（新しい 3D シーンはみんなさいしょはこれ）。それと：**{N:OMBRES}** **{N:Aucune}**、**{N:DISTANCE D'AFFICHAGE}** **{N:Proche}**、**{N:LUMIÈRE}** **{N:Simple (rapide)}**。",
    "**{N:QUALITÉ}** の部分：**{N:Limiter à 30 images par seconde}** にチェックして（もっと安定して、スマホがあつくなりにくい）、**{N:Finesse de l'image}** を下げてね。",
    "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Qualité de l'image 3D}**：**{N:Automatique}** は、プレイヤーのきかいがついていけないときだけ、くっきりさを下げるよ。**{N:Bouton ⚙ du joueur (scènes 3D)}**：プレイヤーが自分で **{N:Bas}**、**{N:Moyen}**、**{N:Haut}** をえらぶよ。",
    "オブジェクトや動くキャラクターを少なく、モデルをかんたんにしてね。3D エディターの **{N:Charge}** メーターで、シーンがきかいに重すぎないかわかるよ（緑、オレンジ、赤）：タッチするとアドバイスが出るよ。"]]]],

  ["tip", "思ったとおりに動かない？[ゲームが動かない](guide:depannage) と [どこにあるの？](guide:ou-trouver) を見てね。"]
 ]
}
