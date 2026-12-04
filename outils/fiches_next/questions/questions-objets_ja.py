# questions-objets.py の日本語訳（形は T["en"] と同じ。{N:...} の中はフランス語のまま）。
T = {
 "titre_page": "オブジェクトとインスペクターについての質問 | Yop2D Next",
 "description": "ゲーム中に見える、ロック、タグ、親オブジェクト、前 / 後ろ、大きさ、あらわれ方、コピー、プレハブ、ゾーン、消す：Yop2D Next のオブジェクトの設定。",
 "h1": "オブジェクトとインスペクターについての質問",
 "carte": ["オブジェクトについての質問", "タグ、親、コピー、プレハブ、ゾーン、色…"],
 "blocs": [
  ["p", "オブジェクトをおいたけど、その設定は何のため？よく聞かれる質問に、みじかく答えるよ。オブジェクトの設定は**インスペクター**にあるよ：オブジェクトをタッチして、**{N:INSPECTEUR}** パネルを開いてね（右上の矢印）。**太字**の名前は、画面に出ている名前だよ。"],
  ["tip", "わからない言葉がある？[Yop2D の用語集](guide:glossaire) を見てね。ボタンをさがしてる？[どこにあるの？](guide:ou-trouver) を見てね。"],

  ["h2", "「{N:Déplaçable avec le doigt (en jeu)}」は何のため？", "deplacable-doigt"],
  ["bloc", [["ul", [
    "オンにすると、**プレイヤー**が**ゲーム中**にそのオブジェクトを指でつかんで動かせるよ（パズルのピース、カード、マグネット…）。",
    "**{N:⚙ Comportement de l'objet}** の **{N:Glissé avec le doigt}** の動き方と同じだよ。オブジェクトはかべで止まるよ。",
    "プレイヤーがつかんだときや、はなしたときに何かしたいなら：イベント **{N:Début du glissement}** と **{N:Fin du glissement}**。[指でオブジェクトを動かす](guide:faire-glisser) を見てね。"]]]],

  ["h2", "「{N:Verrouillé (ne bouge pas au doigt)}」は何のため？", "verrouille"],
  ["bloc", [["ul", [
    "**かぎ**のマークだよ。**{N:RESSOURCES}** パネルのオブジェクトのリストで、オブジェクトの右にあるよ。インスペクターのいちばん上にもあるよ。",
    "とじていると、オブジェクトは**エディターの中で**動かなくなるよ：まちがえて指で動かしたり、大きさを変えたりしないよ。背景や大きな景色にべんりだよ。",
    "えらぶと、オレンジのわくが出るよ。**ゲームでは何も変わらない**よ。もう一度かぎをタッチすると、あくよ。"]]]],

  ["h2", "「{N:Visible en jeu}」は何のため？", "visible-en-jeu"],
  ["bloc", [["ul", [
    "オフにすると、オブジェクトはあるけど、ゲームがはじまるときは**かくれている**よ。エディターでは、うすく見えるだけだよ。オブジェクトのリストで、オブジェクトの右にある**目**のマークも同じだよ。",
    "ゲーム中に見せるには：ノード **{N:Visibilité}**（Visible = はい）。同時にアニメーションさせたいなら、下の「オブジェクトをふわっとあらわす」を見てね。",
    "かくした見本は、よく**コピー**を作るのに使うよ：コピーは見えるよ。[オブジェクトをかくす・見せる](guide:faire-cacher-montrer) を見てね。"]]]],

  ["h2", "タグ（オブジェクトのなかま）って何？", "tag"],
  ["bloc", [["ul", [
    "いくつかのオブジェクトにつける**ことば**で、**ぜんぶいっぺんに**ねらえるよ：「enemy」「coin」「wall」。インスペクターの **{N:Pour les nœuds (tag, parent)}** の部分、**{N:Tag (famille d'objets)}** の行で決めるよ。",
    "ノードで、オブジェクトのかわりに「# enemy」をえらんでね：**{N:Quand un objet touche un tag}**、**{N:Détruire par tag}**、**{N:Pour chaque objet (d'un tag)}**…",
    "1 つのオブジェクトに、カンマで分けていくつもタグをつけられるよ：「enemy, flying」。**コピー**は、見本のタグをそのまま持つよ。",
    "ゲーム中に、**{N:Donner un tag (famille d'objets)}** で新しいタグをあげられるよ。[「何に？」を知ろう](guide:faire-sur-quoi) を見てね。"]]]],

  ["h2", "「{N:Objet Parent}」は何のため？", "objet-parent"],
  ["bloc", [["ul", [
    "オブジェクトが、ほかのオブジェクトの**子**になるよ：親が動くと、子も**ついていく**よ。エディターでも、ゲームでもだよ。たとえば：キャラクターの上の名前や体力バー、手に持った剣。",
    "インスペクターの **{N:Pour les nœuds (tag, parent)}** の部分、**{N:Objet Parent}** の行：親をえらんでね（はずすなら **{N:Aucun}**）。",
    "もっとはやく：オブジェクトのリストで、オブジェクトを**長おし**して、親の上に動かしてね。",
    "親が消されると、子もいっしょに消えるよ。子は親の**位置**についていくよ（回転にはついていかないよ）。"]]]],

  ["h2", "オブジェクトをほかのオブジェクトの前に出すには？", "devant-derriere"],
  ["bloc", [["ul", [
    "インスペクターの **{N:Position et taille}** の部分、**{N:Devant / derrière (Z)}** の行：**{N:Devant}** でほかのぜんぶより前、**{N:Derrière}** でほかのぜんぶより後ろだよ。",
    "まん中の数字が、そのオブジェクトの場所だよ：**大きいほど、前に出る**よ。",
    "ゲーム中は：ノード **{N:Mettre devant / derrière}**（大きい = 前）。",
    "**{N:Interface (HUD)}** のオブジェクト（ボタン、スコア）は、いつもシーンの前にあるよ。"]]]],

  ["h2", "ボタンを画面のはしにくっつけるには？", "coller-bord"],
  ["bloc", [["ol", [
    "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}** で **{N:Remplir}** をえらんでね（ゲームが画面ぜんぶを使って、黒いおびが出ないよ）。",
    "ボタンをタッチして、インスペクターで **{N:Avancé (contour, écran)}** → **{N:Coller au bord de l'écran}** を開いてね。",
    "くっつけたいはしや角の矢印をタッチしてね（↖ ↑ ↗ ← → ↙ ↓ ↘）。「·」= 動かないよ。",
    "ゲームより長いスマホでも、ボタンはそのはしにくっついたままだよ。子もついていくよ。"]]]],

  ["h2", "オブジェクトの画像を変えるには？", "changer-image"],
  ["bloc", [["ul", [
    "エディターでは：画像のオブジェクトをタッチして、インスペクターの **{N:Réglages de l'objet}** の部分：**{N:Changer l'image…}**。**{N:Retoucher l'image…}** で、画像をなおす道具が開くよ（消しゴム、すけた背景…）。",
    "ゲーム中は：ノード **{N:Changer l'image}**（たとえば、しまったドアが開いたドアになる）。",
    "動く画像（歩く、ジャンプ）なら：アニメーションだよ。[動きに合わせてアニメーション](guide:faire-animations) を見てね。"]]]],

  ["h2", "形をくずさずに大きさを変えるには？", "taille-proportions"],
  ["bloc", [["ul", [
    "インスペクターの **{N:Position et taille}** の部分：**{N:Taille}** の行のおわりにある小さな**くさり**をタッチしてね（**{N:Garder les proportions}**）。**{N:Proportions gardées}** と出るよ。",
    "はばを変えてね：高さも自分でついてくるから、画像がつぶれないよ。",
    "**{N:Choisir}** でいくつかのオブジェクトをえらんだら：**{N:Taille %}** の行で、ぜんぶいっしょに大きくできるよ（200 = 2 ばいの大きさ）。",
    "ゲーム中は：ノード **{N:Agrandir / rétrécir}** で、よこの大きさとたての大きさに**同じ**数字を入れてね。"]]]],

  ["h2", "オブジェクトをふわっとあらわすには？", "apparition-douce"],
  ["bloc", [["ul", [
    "インスペクター → **{N:Avancé (contour, écran)}** → **{N:Apparition / disparition animée}**：**{N:Fondu}**、**{N:Glisse depuis le haut}**（下、左、右もあるよ）、**{N:Grandit}**、**{N:Grandit avec un rebond}**。**{N:Durée (secondes)}** も決めてね。",
    "ノードがオブジェクトを**見せたり、かくしたり**するとき（たとえば **{N:Visibilité}**）に、アニメーションが動くよ。**{N:Aussi au début de la scène}** をつけると、はじめにも動くよ。",
    "ほかのやり方：ノード **{N:Fondu}** で、すけぐあいをゆっくり変えられるよ（0 = 見えない、1 = ふつう）。",
    "この設定は **2D** のオブジェクトにあるよ。"]]]],

  ["h2", "オブジェクトに体力をあげるには？", "points-de-vie"],
  ["bloc", [["ul", [
    "**3D では**：インスペクターの **{N:Vie}** の部分 → **{N:Points de vie (0 = aucun)}**。**{N:Au-dessus de lui (pendant le jeu)}** で、**{N:Barre de vie}**、**{N:Son nom}**、**{N:Son nom et sa barre de vie}** を見せられるよ。ノード **{N:Enlever des points de vie}** でへらせるよ；0 になると、**{N:Quand un objet n'a plus de vie}** がはじまって、オブジェクトは消えるよ。",
    "**2D では**：この行はインスペクターにないよ。はじめに **{N:Donner de la vie à l'objet}** を使って、当たるたびに **{N:Infliger des dégâts}**（出口は「まだ生きてる」と「もう体力がない」）、くすりには **{N:Soigner}** を使ってね。**{N:Enlever des points de vie}** もこの体力に使えるよ。体力はひとつだけ：0 になると **{N:Quand un objet n'a plus de vie}** もはじまるよ（**{N:Infliger des dégâts}** や **{N:Zone de coup (combat)}** でも同じ）。",
    "画面にバーを出して**主人公**の体力を見せるなら：[体力バーを作る](guide:faire-barre-vie) か [ライフを 3 つ](guide:faire-vies)。"]]]],

  ["h2", "オブジェクトに音をつけるには（たき、火）？", "son-objet"],
  ["bloc", [["ul", [
    "**3D では**：インスペクターの **{N:SON AUTOUR DE LUI}** の部分 → **{N:Son en boucle}**：プロジェクトの音をえらんでね。**{N:S'entend jusqu'à (mètres)}** と **{N:Volume (%)}** も決めてね。",
    "ゲーム中、音はオブジェクトのある場所でくりかえし鳴るよ：近づくと大きくなるよ。同じ場所で 1 回だけ鳴らすなら：**{N:Jouer un son à cet endroit (3D)}**。",
    "**2D でも**できます：オブジェクトをタッチし、インスペクターの **{N:Avancé (contour, écran)}** → **{N:Son en boucle}** をえらんで、**{N:S'entend jusqu'à (pixels)}** を決めよう。オブジェクトが画面のまん中に近いほど音が大きくなるよ。"]]]],

  ["h2", "オブジェクトを光らせるには？", "briller"],
  ["bloc", [["ul", [
    "**2D では**：ノード **{N:Halo lumineux}**（光の色と大きさ）。たとえばボーナスに。まわりを本当にてらす光（たいまつ、ランタン）なら：**{N:Source de lumière (torche, lanterne…)}**。",
    "**3D では**、形（立方体、ボール…）なら：インスペクターの **{N:Matière}** の部分 → **{N:Brille (éclaire autour de lui)}**：自分の色で光るよ（クリスタル、まほうの玉）。",
    "ノード **{N:Mélange des couleurs (effet lumineux)}** を「Additive」にしても、ほのおに光の感じが出るよ。[夜とランプ](guide:faire-nuit-lampe) を見てね。"]]]],

  ["h2", "「{N:Zone}」は何のため？", "zone"],
  ["bloc", [["ul", [
    "**ゲームでは見えない**四角で、**さわったかどうか**を見るためのものだよ：ゴールの線、わな、出口のドア。ボタン **{N:Ajouter}** → **{N:Formes de base}** → **{N:Zone}**。",
    "オブジェクトが中に入ったら：イベント **{N:Quand un objet en touche un autre}**（A = 主人公、B = ゾーン）。出たら：**{N:Sortie de zone}**。",
    "いくつかのゾーンにタグ（「trap」）をつけると、**{N:Quand un objet touche un tag}** でぜんぶ見はれるよ。",
    "だれもじゃましないよ。好きな形のかべなら、つぎの質問を見てね。"]]]],

  ["h2", "「{N:Zone à plusieurs points}」は何のため？", "zone-plusieurs-points"],
  ["bloc", [["ul", [
    "好きな形の**かべ**や**かこい**だよ（おか、どうくつ、みずうみのふち）。**{N:Ajouter}** → **{N:Formes de base}** → **{N:Zone à plusieurs points}**。",
    "まるを動かすと形が変わるよ；2 つの点のあいだの小さなまるをタッチすると、点がふえるよ。まるを見るには、上のバーの **{N:Déplacer}** をオフにしてね。",
    "モードのボタンで、**{N:Mode : interdit d'entrer (mur)}** と **{N:Mode : interdit de sortir (enclos)}** を切りかえるよ。主人公も敵も、このさかいを守るよ。地面のように、上に立って歩くこともできるよ（丘など）。**{N:Patrouille (va-et-vient)}** はそのはしで落ちずにふりかえるよ。",
    "ゲームでは見えないよ。見える地面にするなら：**{N:Terrain : invisible en jeu  (touche pour le remplir)}**。"]]]],

  ["h2", "プレハブって何？", "prefab"],
  ["bloc", [["ul", [
    "ほかのシーンに **1 つのオブジェクトとしておいたシーン**だよ：敵、ボタン、家…**1 回**作って、**どこにでも**おけるよ。",
    "**{N:Ajouter}** → **{N:Prefabs}** → **{N:Prefab (une scène posée ici)}**：おくシーンをえらぶか、**{N:Nouvelle scène vide pour ce prefab}**。",
    "**{N:Modifier sa scène}**（インスペクター）で、そのシーンが開くよ：**{N:Ce que tu changes dans sa scène change tous ses exemplaires.}** そのノードは、どのコピーでも動くよ。",
    "ゲーム中は：**{N:Placer une copie d'une scène}** で新しいのをおいて、**{N:Détruire les copies d'une scène}** で消すよ。"]]]],

  ["h2", "プレハブのコピーごとにちがう値をあげるには？", "prefab-valeurs"],
  ["bloc", [["ul", [
    "プレハブのインスペクターの **{N:VALEURS DE CET EXEMPLAIRE}** の部分で、**そのシーンの**変数のはじめの値を変えられるよ。",
    "これらの変数はそのシーンで作ります：**{N:Modifier sa scène}**、次に **{N:Nouvelle variable}** → **{N:De cette scène}**。すると各コピーの **{N:VALEURS DE CET EXEMPLAIRE}** に出てきます。",
    "もっとちがうコピー（別の画像、別のノード）にしたいなら、**{N:Dupliquer la scène}** でシーンをコピーして、コピーを変えて、この新しいプレハブを置いてね。"]]]],

  ["h2", "ゲーム中にオブジェクトのコピーを作るには？", "creer-copies"],
  ["bloc", [["ul", [
    "**見本**のオブジェクトをおいて（よくかくしておくよ：**{N:Visible en jeu}** をオフ）、つぎの 3 つのノードから 1 つえらんでね：",
    "**{N:Créer un objet}**：**{N:Objet}** の行のオブジェクトをコピーして、X, Y の位置におくよ。**{N:L'objet impliqué (l'objet touché)}** をコピーするのにべんりだよ。",
    "**{N:Faire apparaître une copie sur un objet}**：X, Y はないよ。**{N:Objet B}**（見本）のコピーが、オブジェクト A（大ほう、ドア）の**まん中**にあらわれて、A と同じ向きになるよ。",
    "**{N:Placer une copie d'une scène}**：**シーン**（プレハブ）をまるごと、オブジェクトとノードといっしょに X, Y にコピーするよ。消すのは **{N:Détruire les copies d'une scène}**。"]],
   ["ul", [
    "はじめの 2 つでは、コピーが **{N:L'objet impliqué (l'objet touché)}** になるよ：つぎのノードで設定できるよ（速さ、アニメーション…）。コピーは見えていて、ほかのものより前にあるよ。",
    "コピーは見本と**ちがう名前**だけど、**タグ**はそのままだよ：さわったときなどに動かしたいなら、名前ではなくタグ（「# enemy」）をねらってね。",
    "たまをうつなら **{N:Tirer un objet}** もあるよ：[うつ](guide:faire-tirer) を見てね。どんどん出てくる敵なら：[敵を出す](guide:faire-apparitions)。"]]]],

  ["h2", "オブジェクト（や敵ぜんぶ）を消すには？", "detruire"],
  ["bloc", [["ul", [
    "1 つのオブジェクト：**{N:Détruire un objet}**。さわったあとなら、**{N:L'objet impliqué (l'objet touché)}** をえらぶと、さわったコインや敵を消せるよ。",
    "あるなかまのオブジェクトぜんぶ：**{N:Détruire par tag}**（たとえば、ばくだんでタグ「enemy」）。",
    "あとで：**{N:Détruire l'objet après un délai (secondes)}**（0.5 秒で消えるばくはつ）。",
    "その子（**{N:Objet Parent}**）もいっしょに消えるよ。プレハブのコピーなら：**{N:Détruire les copies d'une scène}**。"]]]],

  ["h2", "角をまるくするには？", "arrondir-angles"],
  ["bloc", [["ul", [
    "**画面のパーツ**（ボタン、パネル、リスト…）：インスペクター → **{N:Réglages et style…}** → **{N:Forme}**：**{N:Coins arrondis}**、そして **{N:Arrondi des coins}**。**{N:Pilule}** と **{N:Rond}** もあるよ。",
    "**{N:Zone à plusieurs points}**（おか、さか）：インスペクター → **{N:Arrondir les angles…}**：**{N:Un peu (petite courbe)}**、**{N:Moyen}**、**{N:Beaucoup (grande courbe, rampe)}**。",
    "ふつうの**画像**は、Yop2D Next ではまるくできないよ：読みこむ前に、まるくしておいてね（角をすけさせておく）。"]]]],

  ["h2", "ゲーム中にオブジェクトの色を変えるには？", "changer-couleur"],
  ["bloc", [["ul", [
    "**形**（四角、まる）、**テキスト**、ボタン：ノード **{N:Modifier la couleur}**。名前（red, green, blue, yellow, black, white…）か、`#FF8800` のようなコードを書いてね。",
    "**画像**：**{N:Modifier la couleur}** で、えらんだ色にそめられるよ（白 = もとの色）。**{N:Filtre de couleur}**（白黒、セピア、反転；もどすには「None」）か、絵の一部に色をぬる **{N:Couleur d'équipe (remplace le rose du dessin)}** を使ってね。",
    "すけさせるなら：**{N:Fondu}** か **{N:Transparence}**。"]]]],

  ["h2", "オブジェクトをチカチカさせるには（当たったとき）？", "clignoter"],
  ["bloc", [["ul", [
    "ノード **{N:Clignoter}**：オブジェクト、速さ、長さを**ミリ秒**でえらんでね（1000 = 1 秒；0 = ずっと）。止める設定にしたもう 1 つの **{N:Clignoter}** で止まるよ。",
    "チカチカするだけでは、むてきに**ならない**よ。むてきにするには：当たったら変数「invincible」を 1 にして、**{N:Attendre}** 1 秒、それから 0 にもどしてね。",
    "ライフをへらす前に、**{N:Si une variable…}** で「invincible」が 0 かどうか見てね。[ライフを 3 つ](guide:faire-vies) を見てね。"]]]],

  ["h2", "画像を反対向きにするには（左を見る）？", "retourner-image"],
  ["bloc", [["ul", [
    "**{N:⚙ Comportement de l'objet}**（**{N:Personnage de plateforme}**、**{N:Patrouille (va-et-vient)}**、**{N:Personnage vu de dessus}**）で動く**キャラクター**は、**自分で**向きを変えるよ。絵がどっちを見ているかを教えるだけでいいよ：**{N:Son image regarde}** **{N:à gauche}** か **{N:à droite}**。",
    "そうでなければ：ノード **{N:Effet miroir (retourner)}**（Horizontal = 左 / 右、Vertical = 上 / 下）。**{N:Sens}** の設定：「反転（毎回入れかわる）」は動くたびに画像がひっくりかえるよ（2 回 = もとにもどる）；「反転した向き」はいつも反対むき；「ふつうの向き」はもとにもどすよ。",
    "向きをきちんと決めるなら、**{N:Modifier une propriété}**：よこの大きさを -1（反対）か 1（ふつう）にしてね。"]]]],

  ["h2", "オブジェクトをずっと回すには？", "tourner-continu"],
  ["bloc", [["ul", [
    "ノード **{N:Faire tourner l'objet en continu}**。たとえば **{N:Au démarrage}** に：速さは 1 秒あたりの角度だよ（360 = 1 秒で 1 回転、マイナス = 反対回り、0 = 止まる）。のこぎり、車輪、プロペラに。",
    "**3D では**、コインやボーナスなら：インスペクター → **{N:Tourne sur lui-même (degrés par seconde)}**（景色か、通りぬけるオブジェクト）。決まった角度だけ回すなら：**{N:Tourner (3D)}**。",
    "ゲームを一時停止すると、回るのも止まるよ。"]]]],

  ["h2", "ゲーム中にオブジェクトをほかのオブジェクトにくっつけるには？", "accrocher"],
  ["bloc", [["ul", [
    "オブジェクトがほかのオブジェクトに**ついていく**ように：**{N:Lier deux objets}**（A = ついていくほう、B = ついていかれるほう）。インスペクターの **{N:Objet Parent}** と同じだけど、ゲーム中に使うよ。B が動くときも**回るときも**、A はついていくよ。はなすには：同じノードで、**動作** の設定を「はなす：A はもう何にもついていかない」にしてね。",
    "**物理**を使うなら（ふりこ、はし、ロープ、車）：2D では **{N:Relier deux objets}**（2 つとも物理の動き方にしてね）、3D では **{N:Attacher deux objets (3D)}**；はずすには **{N:Couper une liaison}** か **{N:Détacher (3D)}**。",
    "**3D では**、アニメーションするキャラクターの手に剣やたいまつを持たせるなら：**{N:Accrocher à une main (3D)}**。"]]]],

  ["tip", "見つからない？[「どうやるの？」シート](comment-faire.html) と [ゲームが動かない](guide:depannage) を見てね。"]]}
