# ajouts_differences.py の日本語訳（形は T["en"] と同じ。{N:...} の中はフランス語のまま）。
T = {
 "blocs": [
  ["h2", "{N:Au démarrage}、{N:À chaque image}、{N:À chaque nouvelle scène} のどれ？", "demarrage-chaque-image"],
  ["bloc", [["ul", [
    "**{N:Au démarrage}**：シーンがはじまるときに**1回だけ**（**{N:Recommencer la scène}** のあとにもう1回）。たとえば：スコアを 0 に、音楽、敵を置く。",
    "**{N:À chaque image}**：**ずっと**、1秒に約 60 回。たとえば：指についていく文字、`vies <= 0` かどうかのチェック。音、音楽、オブジェクトを作ることは、ぜったいここに入れないでね。",
    "**{N:À chaque nouvelle scène}**：シーンが開くたびに。シーンからシーンへずっと開いている **HUD** の中でも動くよ。たとえば：HUD で、ステージごとにストップウォッチを 0 にもどす。ふつうのシーンなら **{N:Au démarrage}** で十分だよ。",
    "ときどき（2秒ごとに）何かするなら：**{N:Répéter}**。"]]]],
  ["h2", "{N:Condition}、{N:Si une variable…}、{N:Si / Sinon} のどれ？", "condition-si-variable-si-sinon"],
  ["bloc", [["ul", [
    "**{N:Si une variable…}**：いちばんかんたん。変数をえらんで、リストからくらべ方（以上、以下、等しい…）と数をえらぶだけ：何も書かなくていいよ。たとえば：`vies` が 0 以下なら → **真** → 負け。くらべられるのは数だけだよ。",
    '**{N:Condition}**：くらべる式を**自分で書く**よ。式でできることはぜんぶ使えるよ：`score >= 10`、`player.x > 500`、`prenom = "Léa"`。出口は **真**、**偽**、**つぎに**（そのあと、どちらの場合も）。',
    "**{N:Si / Sinon}**：**2つ**の条件を順番に：1つ目が真なら **もし**、ちがえば2つ目が真なら **そうでなければもし**、どちらでもなければ **それ以外**。たとえば：スコアによって金、銀、銅メダル。",
    "数ごとに出口が1つ（1、2、3…）、6 通りまで：**{N:Selon la valeur}**。"]]]],
  ["h2", "{N:Déplacer un objet}、{N:Glisser vers}、{N:Pousser un objet}、{N:Pousser selon un angle}、{N:Pousser (force physique)} のどれ？", "deplacer-glisser-pousser"],
  ["bloc", [["ul", [
    "**{N:Déplacer un objet}**：オブジェクトを X、Y へ一気に**ワープ**させるよ。たとえば：プレイヤーをスタートにもどす。",
    "**{N:Glisser vers}**：きめた時間で、X、Y まで**なめらかに**運ぶよ。つぎのノードは待たないよ。たとえば：画面にすべりこむメニュー。この2つはかべをすりぬけるよ。",
    "**{N:Pousser un objet}**：**少しだけ**動かすよ（X と Y を今の位置にたす）。キャラクターはかべで止まるよ。くり返すと（**{N:Doigt maintenu sur un objet}**、**{N:À chaque image}**）前に進むよ。たとえば：主人公を動かす画面の矢印。",
    "**{N:Pousser selon un angle}**：ある方向に**送り出す**よ（0 = 右、90 = 下、180 = 左、270 = 上）：すべって、ゆっくりになって、止まるよ。かべでも止まるよ。落ちていなかったオブジェクトが落ちはじめることはないよ。たとえば：プレイヤーをななめに飛ばすバネ。",
    "**{N:Pousser (force physique)}**：**{N:Physique réaliste}** のオブジェクトだけ：本物の力だよ。「ひと押し」= 一回でぐっと押す（キック）。「ずっと押す」= 毎フレームくり返す（ロケット、風）。"]]]],
  ["h2", "{N:Arrêter l'objet}、{N:Stopper les mouvements}、{N:Arrêter le mouvement} のどれ？", "arreter-stopper"],
  ["bloc", [["ul", [
    "**{N:Arrêter l'objet}**：速さと押す力をすぐに0にして、**{N:Avancer en continu}**、**{N:Poursuivre un objet}**、**{N:Fuir un objet}** も止めるよ。たとえば：氷のまほうで固まった敵。",
    "**{N:Stopper les mouvements}**：それぜんぶ**にくわえて**、**{N:Aller vers un objet (chemin)}**、**{N:Faire tourner l'objet en continu}**、**{N:Jouer le mouvement (étapes)}** も止めるよ。いちばんしっかり止まるよ。たとえば：負けたときにぜんぶ固める。",
    "**{N:Arrêter le mouvement}**：**{N:Jouer le mouvement (étapes)}**（**{N:Créer un mouvement}** で作った動き）**だけ**を止めるよ。たとえば：ボタンをタッチしたら、動く橋を止める。",
    "3つとも **{N:Suivre le parcours}**（**{N:Arrêter le parcours}** を使ってね）と **{N:Glisser vers}** は止めないよ。ふるまい（ジョイスティック、**{N:Patrouille (va-et-vient)}**…）はつづくよ：変えるなら **{N:Changer le comportement}**。"]]]],
  ["h2", "{N:Nombre aléatoire}（ノード）、{N:Nombre au hasard}（緑の線）、random() のどれ？", "nombre-aleatoire-hasard"],
  ["bloc", [["ul", [
    "**{N:Nombre aléatoire}**（**{N:Variables & Inventaire}** の分類）：ランダムな数を**変数に入れる**ノード。たとえば：サイコロ、`random(1, 6)` を変数 `de` に。",
    "`random(1, 6)`：**どの式にも**書けるよ。= をつけてね：`=random(1, 6)`。たとえば：コインの X、`=random(0, 800)`。",
    "**{N:Nombre au hasard}**（**{N:Valeurs (fils verts)}** の分類）：緑のノード（値）で、**{N:Brancher une valeur}** で設定につなぐよ。何も書かなくていいよ。毎回えらびなおすよ。",
    "3つとも**整数**を出すよ。両はしの数もふくむよ：`random(1, 6)` は 1、2、3、4、5、6 のどれかだよ。"]]]],
  ["h2", "{N:Transparence}、{N:Fondu}、{N:Fondu de l'écran} のどれ？", "transparence-fondu"],
  ["bloc", [["ul", [
    "**{N:Transparence}**：オブジェクトの透明度を**すぐに**変えるよ（0 = 見えない、1 = ふつう）。たとえば：0.5 のおばけ。",
    "**{N:Fondu}**：同じことを、きめた時間で**ゆっくり**。つぎのノードは待たないよ。たとえば：1秒で消えるタイトル。",
    "**{N:Fondu de l'écran}**：**画面ぜんたい**がある色になる、またはもどるよ。シーンからシーンへつづくよ。たとえば：ステージの間で真っ暗にする。",
    "**{N:Transparence}** や **{N:Fondu}** で見えなくしたオブジェクトも、**タッチはとどく**よ：本当にかくすなら **{N:Visibilité}**。",
    "形つき（まる、星…）なら：**{N:Transition de l'écran (rond, étoile…)}** か **{N:Changer de scène avec transition}**。"]]]],
  ["h2", "{N:Objet Parent}、{N:Lier deux objets}、{N:Relier deux objets}（物理）、{N:Attacher deux objets (3D)} のどれ？", "parent-lier-relier-attacher"],
  ["bloc", [["ul", [
    "**{N:Objet Parent}**（インスペクターの **{N:Pour les nœuds (tag, parent)}** のところ）：オブジェクトがべつのオブジェクトの**子ども**になって、エディターでもゲームでも、どこへでもついていくよ。親といっしょにかくれるよ。オブジェクトのリストで名前を長押しして、親の上に引っぱってもいいよ。たとえば：キャラクターのぼうし。",
    "**{N:Lier deux objets}**（**{N:Objets (créer, détruire, tirer)}** の分類）：同じことを**ゲーム中に**：オブジェクト A が B の子どもになるよ（B についていき、いっしょに回る）。たとえば：主人公が剣をひろうと、剣がついてくる。はなすには **動作** を「はなす：A はもう何にもついていかない」に。",
    "**{N:Relier deux objets}**（**{N:Physique}** の分類）：2D の本物の**物理**のつなぎ（ちょうつがい、棒、バネ、ロープ、車輪…）で、**{N:Physique réaliste}** のオブジェクトどうしをつなぐよ：ゆれたり、引っぱったり、はねたりするよ。たとえば：ふりこ、板の橋。**{N:Couper une liaison}** ではずせるよ。",
    "**{N:Attacher deux objets (3D)}**：同じことを **3D** で（ちょうつがい、ボールのつなぎ目、バネ、くっつける）、3D の物理オブジェクトで。**{N:Détacher (3D)}** ではなすよ。たとえば：ゆれるドア。物を手に持たせるなら：**{N:Accrocher à une main (3D)}**。"]]]],
  ["h2", "{N:Mettre le jeu en pause}、{N:Vitesse du jeu (ralenti)}、{N:Arrêt sur image (impact)} のどれ？", "pause-ralenti-arret"],
  ["bloc", [["ul", [
    "**{N:Mettre le jeu en pause}**：シーンが止まるよ（動き、タイマー、音楽）。**{N:Reprendre le jeu}**（またはシーンが変わる）までずっと。ポーズのボタンは HUD に置いてね。たとえば：ポーズメニュー。[ポーズメニュー](guide:faire-pause) を見てね。",
    "**{N:Vitesse du jeu (ralenti)}**：ゲームぜんたいがおそく、または速くなるよ（1 = ふつう、0.5 = スローモーション、2 = 2倍の速さ）。もう一度 1 にするか、シーンが変わるまで**そのまま**だよ。たとえば：主人公がボスの上をとびこえるときのスローモーション。",
    "**{N:Arrêt sur image (impact)}**：ゲームを（ほぼ）ぜんぶ**ほんの一瞬**止めて、そのあとゲームは**自分で**つづくよ。たとえば：敵がばくはつしたとき 0.06 秒止めて、一撃を強く見せる。"]]]],
  ["h2", "ゲームの変数？シーンの変数？オブジェクトの変数？", "variable-jeu-objet"],
  ["bloc", [["ul", [
    "**ゲームの変数**（**{N:VARIABLES DU JEU}**、またはノードの設定の **{N:Nouvelle variable…}**）：ゲームぜんたいで**値は1つだけ**。シーンからシーンへのこるよ。たとえば：`score`、`vies`。",
    "**シーンの変数**（**{N:Nouvelle variable}** → **{N:De cette scène}**）：このシーンの中だけにあり、**シーンが開くたびに最初の値に戻ります**。たとえば：このレベルで倒す敵の数。",
    "**オブジェクトの変数**：**オブジェクトごとに1つずつ**あって、コピーにもそれぞれあるよ。たとえば：敵それぞれの `vie`（ライフ）。ノードで作るよ：**{N:Donner de la vie à l'objet}**（`vie`）、**{N:Modifier une statistique}**（好きな名前）、**{N:Donner les valeurs d'une ligne (tableau)}**。",
    "ノードなしで作るには：オブジェクトをタップし、インスペクターで **{N:Pour les nœuds (tag, parent)}** → **{N:VARIABLES DE L'OBJET}** → **{N:Ajouter une variable}**（名前、種類、最初の値）。",
    "式で読むには：オブジェクトの名前、点、それから変数：`=ennemi.vie`。かかわったオブジェクト（さわったオブジェクト）なら `=implique.vie`。",
    "変えるには：**{N:Modifier une statistique}**。たしかめるには：**{N:Si la statistique…}**。[変数を作って使う](guide:faire-variable) も見てね。",
    "**{N:Ajouter à une variable}** と **{N:Modifier une variable}** でも変えられるよ：**{N:Variable}** のリストで **{N:Variables des objets (colonnes des tableaux…)}** のグループからえらんで、**{N:①  Sur quoi ?}** でそのオブジェクトをねらってね。"]]]],
  ["h2", "{N:Sauvegarder l'état}？{N:Sauvegarder les variables dans un fichier}？", "sauvegarder-etat-fichier"],
  ["bloc", [["ul", [
    "**{N:Sauvegarder l'état}**：ゲーム中の**チェックポイント**。シーンのオブジェクトとゲームの変数をおぼえておくよ。**{N:Restaurer l'état}** で、ぜんぶそのときのままにもどるよ。チェックポイントは一度に1つだけで、ゲームをとじるとぜんぶ消えるよ。たとえば：ステージのまん中の旗。",
    "**{N:Sauvegarder les variables dans un fichier}**：変数を**スマホに**書きこむよ：プレイヤーがゲームをまた開いても、のこっているよ。**{N:Charger les variables depuis un fichier}** でとりもどすよ。オブジェクトの場所はのこらないよ。たとえば：ハイスコア、たどりついたステージ。",
    "作り方：[スコアを残す（セーブ）](guide:faire-sauvegarde)。"]]]],
  ["h2", "{N:Tombe et rebondit}？{N:Physique réaliste}？", "tombe-physique-realiste"],
  ["bloc", [["ul", [
    "**{N:Tombe et rebondit}**（**{N:⚙ Comportement de l'objet}** の中）：かんたんで軽いよ。オブジェクトはまっすぐ落ちて、はねて（**{N:Rebond}**、**{N:Gravité}**）、**{N:Sol / mur}** のオブジェクトの上で止まるよ。回ったり、ころがったりはしないよ。たとえば：落ちてくるくだもの、はねるコイン。",
    "**{N:Physique réaliste}**：本物みたい。オブジェクトがころがって、回って、つみかさなって、ほかのものを押すよ。設定：**{N:Type d'objet}**、**{N:Matière}**（木、氷、ゴム…）、**{N:Poids}**、**{N:Rebond}**…。たとえば：くずれる木箱の山。",
    "**{N:Relier deux objets}**、**{N:Pousser (force physique)}**、**{N:Explosion (souffle physique)}**、**{N:Au choc (physique)}** が使えるのは **{N:Physique réaliste}** のオブジェクトだけだよ。"]]]],
 ]
}
