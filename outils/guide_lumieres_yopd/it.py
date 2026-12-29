"""Guide « Régler les lumières » (YopNext), langue : it. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Regolare le luci in 2D e in 3D in YopNext"
MENU = "Regolare le luci"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "Fare la notte, mettere una lampada e cambiarne la forza in YopNext, in 2D e in 3D, nell'editor o con i nodi, con immagini."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, a partire dalla versione di prova 276."
PIED = "YopNext · Regolare le luci"
BLOCS = [
 ('h2', "In 2D: la notte e gli oggetti che illuminano", '2d'),
 ('p', "In 2D, all'inizio tutto è illuminato. Prima fai la notte, poi scegli gli oggetti che illuminano."),
 ('img', 'lumieres_1.jpg', "L'eroe illumina a 4 metri, il fuoco a 2,5 metri"),
 ('img', 'lumieres/{langue}/nuit_2d.png', "Cala la notte, poi l'eroe illumina intorno a sé"),
 ('ul', [
  "**{N:Obscurité}**: `0` = pieno giorno, `100` = tutto nero. Prova `85`.",
  "**{N:Lumière}**: scegli l'oggetto che illumina, poi la distanza in metri. `2` = piccola luce, `8` = grande luce, `0` = spenta.",
 ]),
 ('tip', "La luce segue l'oggetto. Per più lampade, metti un nodo **{N:Lumière}** per ogni oggetto. Per cambiarla durante il gioco, usa di nuovo questo nodo con un altro numero."),
 ('h2', "In 3D: mettere una lampada", 'lampe'),
 ('p', "Tocca **{N:+ Ajouter...}** e apri la famiglia **{N:Lumières}**:"),
 ('ul', [
  "**{N:Lampe}**: illumina tutto intorno a sé.",
  "**{N:Torche}**: uguale, con una fiamma, e la sua luce trema un po'.",
  "**{N:Projecteur}**: illumina in una direzione. Gira l'oggetto per puntarlo. Il menu **{N:Effet}** propone **{N:Vers l'avant}**, **{N:Vers le bas}** o **{N:Spectacle (tache nette, ombres)}**.",
 ]),
 ('p', "Poi tocca la tua lampada. Nella finestra **{N:Réglages}**:"),
 ('ul', [
  "**{N:Couleur}**: dà il colore **e la forza** della luce. Un colore chiaro illumina molto, un colore scuro illumina poco.",
  "**{N:Largeur, hauteur, profondeur}**: più l'oggetto è grande, più illumina lontano. Tocca **{N:▶  Jouer}** per vedere bene il risultato.",
 ]),
 ('img', 'lumieres_2.jpg', "La stessa lampada con tre colori: `#ffffff`, `#808080` e `#303030`"),
 ('h2', "In 3D: fare la notte", 'nuit-3d'),
 ('p', "In pieno giorno una lampada si vede appena. Apri **{N:Réglages de la scène}**, scheda **{N:Ambiance}**:"),
 ('ul', [
  "**{N:Force}** (parte **{N:Soleil}**): abbassala. `0` = niente sole.",
  "**{N:Lumière générale}**: scegli un colore molto scuro, per esempio un blu notte.",
 ]),
 ('h2', "In 3D: cambiare la lampada durante il gioco", 'jeu'),
 ('p', "Il nodo **{N:Changer la couleur}** cambia anche la luce della lampada. Qui si tocca la lampada e illumina meno:"),
 ('img', 'lumieres/{langue}/lampe_couleur.png', "Un tocco abbassa la lampada"),
 ('ul', [
  "`#ffffff`: la forza massima, in bianco.",
  "`#808080`: più debole.",
  "`#303030`: molto debole.",
  "`#000000`: spenta.",
 ]),
 ('tip', "Per una luce calda, prova `#ffb060`, poi `#805830` per la stessa ma più debole."),
 ('p', "Per abbassare la luce in più passi, metti un nodo **{N:Attendre}** tra due colori:"),
 ('img', 'lumieres/{langue}/lampe_douce.png', "La lampada si abbassa in due passi"),
 ('p', "Anche i nodi **{N:Cacher}** e **{N:Montrer}** spengono e riaccendono la lampada, ma l'oggetto sparisce con la sua luce."),
 ('h2', "Una lampada che sfarfalla", 'gresille'),
 ('p', "La lampada illumina ora molto, ora poco, a caso, come una lampadina consumata:"),
 ('img', 'lumieres/{langue}/gresille.png', "Dieci volte al secondo, YopNext sceglie a caso: forte o debole"),
 ('ul', [
  "**{N:Répéter toutes les}**: `0.1` secondi, e `0` volte per non fermarsi mai. Collega la sua uscita **{N:chaque}**.",
  "**{N:Une chance sur 100}**: il `70` % delle volte la lampada illumina molto (uscita **{N:oui}**). Altrimenti illumina poco (uscita **{N:non}**).",
  "Per una lampada quasi guasta, metti `40` %. Per interruzioni complete, metti `#000000` al posto di `#303030`.",
 ]),
 ('tip', "Per una fiamma che trema, usa l'oggetto **{N:Torche}**: lo fa da solo, senza nodi."),
 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**La lampada 3D non illumina niente**: la scena è troppo chiara o lo sfondo è troppo lontano. Fai la notte o ingrandisci la lampada.",
  "**In 2D il nodo {N:Lumière} non fa niente**: manca il nodo **{N:Obscurité}**, oppure è a `0`.",
  "**La lampada non è abbastanza forte**: il bianco `#ffffff` è il massimo. Metti una seconda lampada accanto.",
  "**{N:Halo lumineux} non illumina lo sfondo**: è solo un bagliore disegnato intorno all'oggetto.",
 ]),
 ('h2', "Per andare oltre", 'plus'),
 ('p', "Leggi anche [Impostazioni della scena](guide:scene) · [Le basi con i nodi](guide:bases)"),
]
