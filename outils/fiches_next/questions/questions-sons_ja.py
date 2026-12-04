# questions-sons.py の日本語訳（形は T["en"] と同じ。{N:...} の中はフランス語のまま）。
T = {
 "titre_page": "音、音楽、ビデオについての質問 | Yop2D Next",
 "description": "自分の音楽や効果音を作る、音楽を止める・変える、音を消すボタン、近いと大きく聞こえる音、ゲームにビデオを入れる：Yop2D Next の答え。",
 "h1": "音、音楽、ビデオについての質問",
 "carte": ["音、音楽、ビデオ", "音楽や効果音を作る、音を消す、ビデオを入れる…"],
 "blocs": [
  ["p", "Yop2D Next の**音**、**音楽**、**ビデオ**についての質問に、みじかく答えるよ。**太字**の名前は、画面に出ている名前だよ。"],
  ["tip", "わからない言葉がある？[Yop2D の用語集](guide:glossaire) を見てね。"],
  ["h2", "自分の音楽を作るには？", "creer-musique"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Créer une musique}** をタッチしてね。",
   "**{N:Bloc}**（**+** のマーク）をタッチ：**{N:Mélodie}**、**{N:Accords}**、**{N:Ligne de basse}**、**{N:Batterie}** のための、できあがったブロック（しずか、アクション、なぞ…）があるよ。▶ で聞いて、ブロックの名前をタッチするともらえるよ：**{N:Mes blocs}** に入って、もうえらばれているよ。",
   "トラックのマスをタッチすると、そこにブロックがおかれるよ。べつのをおくなら、**{N:Mes blocs}** でそれをタッチしてね。**{N:Écouter}** で、できあがりを聞けるよ。",
   "自分で音を書きたい？**{N:Créer mon propre bloc…}**、またはブロックを変えるなら **{N:Modifier le bloc}**（**{N:Propose-moi une idée}** ボタンが手伝ってくれるよ）。",
   "**{N:Créer le son}** をタッチ：名前をつけると、音楽がプロジェクトの音に入るよ。ノード **{N:Jouer la musique}** で鳴らしてね（[くりかえす BGM](guide:faire-musique) を見てね）。"]]]],
  ["h2", "できあがった音楽を使うには？", "musiques-toutes-faites"],
  ["bloc", [["ul", [
   "**{N:Créer une musique}** の中で：**{N:Ouvrir}** ボタン → **{N:Musiques toutes faites (à modifier)…}**。はじめての時はインターネットがいるよ。",
   "▶ で聞くか、音楽をタッチして開いてね。好きなところを変えて、**{N:Créer le son}** をタッチしてね。",
   "インターネットがないなら：**{N:Ajouter}** → **{N:Fichiers}** → **{N:Sons et musiques}** → **{N:Bibliothèque Yop2D Next}**、**{N:Musiques}** のなかま。",
   "自分の音楽（.ogg、.mp3、.wav）：**{N:Sons et musiques}** → **{N:Importer des sons}**。"]]]],
  ["h2", "音楽を止める・変えるには？", "arreter-changer-musique"],
  ["bloc", [["ul", [
   "止めるには：ノード **{N:Arrêter la musique}**（たとえばゲームオーバーの画面で）。",
   "変えるには：べつの音楽で、もう 1 つ **{N:Jouer la musique}**。音楽は 1 つずつしか鳴らないよ：新しいのが古いのといれかわるよ。",
   "シーンを変えても、音楽は鳴りつづけるよ。つぎのシーンも同じ音楽なら、**{N:Jouer la musique}** をまた入れないでね：最初からはじまっちゃうよ。",
   "**{N:Mettre le jeu en pause}** で音楽も一時停止するよ；**{N:Reprendre le jeu}** で同じところからまた鳴るよ。"]]]],
  ["h2", "「音を消す」ボタンを作るには？", "bouton-son-coupe"],
  ["bloc", [["ul", [
   "**{N:Volume général}** ノード（**{N:Audio}** のなかま）：**0** = ゲームの音がぜんぶ消える、**100** = ふつうの音量。**{N:Interrupteur}**（**{N:Ajouter}** → **{N:Éléments d'interface}**）をおいて、その値を変数に入れてね。たとえば **sound**。",
   "ノード：**{N:Quand un élément d'interface change}** → **{N:Si une variable…}**（sound が 1 以上）→ **{N:Volume général}** **100**；そうでなければ → **{N:Volume général}** **0**。",
   "**{N:Volume général}** は、音楽、効果音、声、動画をいっぺんに消すよ。スイッチなしなら：2 つのボタン 🔇 / 🔊 に **{N:Au clic sur un objet}** → **{N:Volume général}** **0**（または **100**）。",
   "一歩ずつのやり方：[オン / オフのスイッチ](guide:faire-interrupteur)。オプション画面なら：[設定画面](guide:faire-reglages)。"]]]],
  ["h2", "効果音（レーザー、ジャンプ、ばくはつ）を作るには？", "creer-bruitage"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Créer un bruitage}** をタッチしてね。",
   "左に **{N:Tout prêts (réglables à fond)}**：**{N:Laser}**、**{N:Saut}**、**{N:Pièce}**、**{N:Explosion}**…音をタッチすると、すぐに聞こえるよ。**{N:Au hasard}** は音を考えてくれるよ。",
   "右で設定（高さ、長さ、こだま…）を変えてね：変えるたびに、音がまた鳴るよ。",
   "**{N:Enregistrer}** をタッチして名前をつけてね：効果音がプロジェクトの音に入るよ。**{N:Jouer un son}** で鳴らしてね（[さわったときの効果音](guide:faire-bruitage) を見てね）。"]]]],
  ["h2", "近いと大きく聞こえる音にするには？", "son-plus-fort-de-pres"],
  ["bloc", [["ul", [
   "**3D では**、くりかえす音（たき、たき火）：オブジェクトをタッチして、インスペクターの **{N:SON AUTOUR DE LUI}** の部分で **{N:Son en boucle}** をえらんで、**{N:S'entend jusqu'à (mètres)}** を決めてね。",
   "**3D では**、1 回だけの音（遠くのばくはつ、ギーッと鳴るドア）：ノード **{N:Jouer un son à cet endroit (3D)}**。カメラが近いと大きく聞こえるよ。",
   "**2D でも**できます：オブジェクトをタッチし、インスペクターの **{N:Avancé (contour, écran)}** → **{N:Son en boucle}** をえらんで、**{N:S'entend jusqu'à (pixels)}** を決めよう。オブジェクトが画面のまん中に近いほど音が大きくなるよ。"]]]],
  ["h2", "ゲームにビデオを入れるには？", "mettre-video"],
  ["bloc", [["ol", [
   "2D シーンで、**{N:Ajouter}** → **{N:Décors}** → **{N:Vidéo}** をタッチしてね。3D シーンでは：**{N:Ajouter}** → **{N:Effets}** → **{N:Écran vidéo}**（シーンに立つスクリーン）。",
   "インスペクターで、**{N:Vidéo}** の行 → **{N:Importer une vidéo de la tablette…}** をタッチ（.mp4 がおすすめ）。Yop2D がじゅんびするよ：少し時間がかかることもあるよ。",
   "**{N:Commence toute seule au début de la scène}** には、もうチェックが入っているよ。**{N:En boucle}** や **{N:Sans le son}** にもチェックできるよ。ムービーシーンなら、オブジェクトをゲームの画面いっぱいに広げてね。",
   "ノード：**{N:Jouer la vidéo}**、**{N:Mettre la vidéo en pause}**、**{N:Arrêter la vidéo}**。オープニングのあとは：**{N:Quand la vidéo est finie}** → **{N:Changer de scène}**。"]]]],
  ["tip", "ゲームがはじまるときに音楽を鳴らすなら：[くりかえす BGM](guide:faire-musique)。オブジェクトにさわったときの音なら：[さわったときの効果音](guide:faire-bruitage)。"]
 ]
}
