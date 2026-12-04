# questions-puzzles.py の日本語訳（形は T["en"] と同じ。{N:...} の中はフランス語のまま）。
T = {
 "titre_page": "パズル、カード、ターン制のゲームについての質問 | Yop2D Next",
 "description": "3 つそろえる、神経すいじゃく、カードゲーム、点つなぎ、サイコロ、ターン制、コンピューターの相手、戦場のきり、六角形のマス：Yop2D Next のできあがったノード。",
 "h1": "パズル、カード、ターン制のゲームについての質問",
 "carte": ["パズル、カード、ターン制", "3 つそろえる、神経すいじゃく、カード、サイコロ、作戦…"],
 "blocs": [
  ["p", "Yop2D Next には、パズル、カードゲーム、作戦ゲームのための、できあがったノードがあるよ。**太字**の名前は、画面に出ている名前だよ。"],
  ["tip", "わからない言葉がある？[Yop2D の用語集](guide:glossaire) を見てね。"],
  ["h2", "3 つそろえるゲーム（キャンディクラッシュみたいな）を作るには？", "aligner-3"],
  ["bloc", [["ol", [
   "ボードになるオブジェクト（たとえば **{N:Carré}**）と、見本のオブジェクトをいくつかおいてね：ピース（3 つ以上、色ごとに 1 つ）は画面の外においてね。",
   "**{N:Au démarrage}** → **{N:Remplir la grille}**：オブジェクト = ボード、列と行の数、ピースの名前をカンマで分けて書いてね。はじめから 3 つそろっていることはないよ。",
   "**{N:Doigt appuyé}** → **{N:Jouer sur la grille (aligner 3)}**（オブジェクト = ボード）。プレイヤーがとなりどうしのピースを 2 つ入れかえるよ；そろったピースは消えて、ほかのは下に落ちるよ。",
   "そろったピース 1 つごとに出口が 1 つ動くよ（点をたすため）。手がおわったときには、べつの出口が動くよ（手の数をかぞえるため）。「まぜる」ボタンなら：**{N:Mélanger la grille}**。"]]]],
  ["tip", "できあがったゲームを見るには：**{N:Accueil}** → **{N:Exemples de jeux}** → 「Candy match」。"],
  ["h2", "神経すいじゃく（ペアさがし）を作るには？", "memory"],
  ["bloc", [["ul", [
   "カード 1 まい = タグ「carte」をつけた画像（おもて）だよ。その上にうらの画像をおいて、タグ「dos」をつけて、カードをその **{N:Objet Parent}** にしてね（インスペクターの **{N:Pour les nœuds (tag, parent)}** の部分）。",
   "**{N:Au démarrage}** → 「# carte」に **{N:Mélanger les places}**：カードの場所がいれかわって、うらもついていくよ。",
   "「# dos」に **{N:Au clic sur un objet}** → **{N:Visibilité}**（かかわったオブジェクト、いいえ）：カードがめくれるよ。そのあと、変数で 1 まいめのカードをおぼえて、2 まいめとくらべるよ。",
   "いちばんかんたんなのは：できあがった例 **{N:Accueil}** → **{N:Exemples de jeux}** → 「Memory cards」を開いて、その **{N:Blueprint}** を見ることだよ。"]]]],
  ["h2", "カードゲーム（ポーカー、カードをひく、カードをえらぶ）を作るには？", "jeu-cartes"],
  ["bloc", [["ul", [
   "カード 1 まい = 山札のタグ（「paquet」）をつけた画像だよ。**{N:Modifier une statistique}** で、**数**（2 から 14、エースは 14）と**マーク**（マークごとに 1 つの数）をあげてね。",
   "**{N:Piocher des cartes}** で、プレイヤーの手札がほしい数になるまでカードをひいて、1 列にならべるよ。",
   "**{N:Ranger les cartes}** で、手札をならべなおすよ；えらんだカード（タグ「choisie」）は少し上に出るよ。",
   "**{N:Combinaison de cartes (poker)}** は、えらんだカードを見て、合った出口から出るよ：ワンペア、スリーカード、ストレート、フラッシュ、フルハウス…",
   "ぜんぶできた例：**{N:Exemples de jeux}** → 「エースとジョーカー」。"]]]],
  ["h2", "「点をつなぐ」ゲームを作るには？", "relier-points"],
  ["bloc", [["ol", [
   "グリッドになるオブジェクト（**{N:Carré}**）と、その上に点をおいてね：タグ「point」をつけた **{N:Rond}** の形だよ。**同じ色**の点 2 つがペアだよ。",
   "**{N:Doigt appuyé}** → **{N:Relier les points}**：オブジェクト = グリッド、列と行の数。",
   "プレイヤーは、点からそのペアまで、マスごとに線をひっぱるよ。ペアがつながるたびに出口が 1 つ動いて、ぜんぶつながったらべつの出口が動くよ（つぎのステージへ！）。"]]]],
  ["tip", "ぜんぶできた例：**{N:Exemples de jeux}** → 「点をつなごう」。"],
  ["h2", "サイコロをふるには？", "lancer-de"],
  ["bloc", [["ol", [
   "変数「dice」を作ってね（**{N:Nouvelle variable}**）。",
   "「ふる」ボタン：**{N:Au clic sur un objet}** → **{N:Modifier une variable}**「dice」= `=random(1, 6)`：1 から 6 までの数だよ。6 も出るよ。",
   "**{N:Modifier un texte}** = `=dice` で、出た数を見せてね。",
   "コマをその数だけ進めるには：**{N:Répéter}**（回数 `=dice`）→ 毎回 → **{N:Déplacer le pion d'une case}**。"]]]],
  ["tip", "できあがったモデル：**{N:Accueil}** → **{N:Comment faire ?}** → 「もし / ちがえば：サイコロ」。"],
  ["h2", "ターン制のゲーム（作戦）を作るには？", "tour-par-tour"],
  ["bloc", [["ol", [
   "**{N:Décor en tuiles}**（マップ）とユニットをおいてね：自分のユニットにはタグ「joueur」、ほかには「ennemi」。",
   "**{N:Au démarrage}** → ユニットごとに **{N:Donner une fiche d'unité}**（体力、こうげき、動ける数…）、そして **{N:Passer au tour suivant}**（チームは「joueur,ennemi」）。",
   "ユニットをタッチしたら：**{N:Si c'est le tour de…}**「joueur」→ **{N:Sélectionner l'objet}** → **{N:Montrer les cases accessibles}**。",
   "マップをタッチしたら：**{N:Si la case est accessible}** → **{N:Aller à la case (chemin)}**。そのあと **{N:Attaquer}**、**{N:Marquer comme ayant joué}**、そして **{N:Passer au tour suivant}**。",
   "ターンがはじまるたびに、**{N:Quand un événement est appelé}**「tour_joueur」か「tour_ennemi」が自分で動くよ：そこで、それぞれのチームを動かしてね。"]]]],
  ["tip", "このノードはぜんぶ **{N:Tour par tour (stratégie)}** のなかまにあるよ。一歩ずつの例：**{N:Exemples de jeux}** → 「Tactics tutorial」。"],
  ["h2", "ターン制のゲームで、コンピューターに動かしてもらうには？", "ordinateur-joue"],
  ["bloc", [["ul", [
   "**{N:Quand un événement est appelé}**「tour_ennemi」の中で：敵のユニットに **{N:Jouer comme un ordinateur (IA)}**。ねらう相手のタグ（「joueur」）も書いてね。",
   "ユニットはいちばんいいマスを自分でえらんで、そこへ行くよ。やり方をえらんでね：せめる、用心ぶかい、まもる。",
   "着いたら、えらばれた相手がかかわったオブジェクトになるよ：**{N:Attaquer}**（ユニットがかかわったオブジェクトをこうげき）をつないで、そのあと **{N:Passer au tour suivant}**。",
   "ユニットにはシートがいるよ（**{N:Donner une fiche d'unité}**）：コンピューターは、その動ける数ととどく長さを使うよ。"]]]],
  ["h2", "戦場のきりを作るには？", "brouillard"],
  ["bloc", [["ul", [
   "**{N:Mettre à jour le brouillard de guerre}**：自分のチームから見えないマスが暗くなって、かくれた敵が消えるよ。",
   "自分のチームのタグ（「joueur」）と、かくす敵のタグ（「ennemi」）を書いてね。ユニットはまわり 3 マスが見えるよ（変えられるよ）。",
   "ターンのはじめと、動いたあとに、毎回このノードを動かしてね。",
   "**{N:Enlever le brouillard de guerre}** で、マップがぜんぶ見えるよ（たとえばゲームのおわりに）。"]]]],
  ["h2", "ユニットに数値（こうげき、ぼうぎょ、たま）をあげるには？", "statistiques"],
  ["bloc", [["ul", [
   "**{N:Donner une fiche d'unité}**（**{N:Au démarrage}** の下）：体力、こうげき、ぼうぎょ、動ける数、とどく長さ。どこでも読めるよ。たとえば `=archer.attaque`。",
   "自分で決めた数値（たま、まりょく、よろい…）：**{N:Modifier une statistique}** で、たしたり、へらしたり、決めたりできるよ。自分で作られるよ。",
   "しらべるには：**{N:Si la statistique…}**（たとえば、うつ前に「たまが 0 より大きい」）。",
   "**{N:Attaquer}** は、このシートを自分で使うよ：ダメージ = こうげきする側のこうげき − 相手のぼうぎょ。"]]]],
  ["h2", "六角形やななめ（ひし形）のマスを作るには？", "hexagones"],
  ["bloc", [["ul", [
   "**{N:Décor en tuiles}** なら：タッチして、インスペクターで **{N:Configurer les tuiles}** → **{N:Forme des cases}**：**{N:Carrées}**、**{N:Hexagones (plat en haut)}**、**{N:Hexagones (pointe en haut)}**、**{N:Losanges (vue iso)}**。",
   "タイルの景色がないなら：**{N:Au démarrage}** → **{N:Forme de la grille (hexagones, isométrique)}**。マスの画像は自分でおいてね。",
   "そうすると、グリッドのノードはぜんぶ、えらんだ形に合わせて動くよ：**{N:Montrer les cases accessibles}**、**{N:Aller à la case (chemin)}**、**{N:Déplacer le pion d'une case}**、**{N:Placer sur une case (colonne, ligne)}**…"]]]],
  ["tip", "ノードが見つからない？**{N:Blueprint}** で、**{N:Puzzles et cartes}** と **{N:Tour par tour (stratégie)}** のなかまを見てね。または [ゲームが動かない](guide:depannage) を読んでね。"]
 ]
}
