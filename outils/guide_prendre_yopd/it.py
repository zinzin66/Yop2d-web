"""Guide « Prendre, tenir et lancer un objet » (YopNext), langue : it. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Prendere, tenere e lanciare un oggetto in YopNext"
MENU = "Prendere e lanciare un oggetto"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "Raccogliere un oggetto, tenerlo in mano e lanciarlo ad arco in YopNext, in 2D, in 3D e in prima persona, con i nodi in immagini."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, a partire dalla versione di prova 280."
PIED = "YopNext · Prendere e lanciare un oggetto"
BLOCS = [
 ('p', "L'eroe tocca una palla: la prende. Il giocatore tocca un pulsante: la palla parte. Il metodo è lo stesso in 2D e in 3D."),
 ('img', 'prendre_1.jpg', "In 2D: la palla in mano, poi lanciata"),

 ('h2', "Preparare gli oggetti", 'objets'),
 ('p', "Il trucco: usiamo **tre palle**, e il giocatore crede che ce ne sia una sola."),
 ('ul', [
  "**ball**: quella da raccogliere. Scrivi `ball` nella sua casella **{N:Tag}**.",
  "**held ball**: mettila dove l'eroe deve tenerla, proprio accanto a lui.",
  "**ball to throw**: mettila a terra, lontano dal gioco. In **{N:Comportement}**, scegli **{N:Tombe (gravité)}**. Non darle nessun tag.",
 ]),
 ('p', "Crea anche una [variabile](guide:variables) `holding`, che parte da `0`. `0` = la mano è vuota, `1` = l'eroe tiene la palla."),
 ('p', "All'inizio del gioco, la palla in mano si aggancia all'eroe e si nasconde:"),
 ('img', 'prendre/{langue}/debut.png', "La palla seguirà l'eroe dappertutto"),

 ('h2', "Raccogliere", 'ramasser'),
 ('p', "L'eroe tocca la palla: sparisce, e appare quella nella sua mano."),
 ('img', 'prendre/{langue}/ramasser.png', "**{N:Si variable}**: non prende niente se ha già la mano piena"),
 ('p', "In **{N:Détruire}**, scegli **{N:L'objet concerné}**: è la palla toccata. Così puoi mettere più palle con lo stesso tag."),

 ('h2', "Lanciare in 2D", 'lancer-2d'),
 ('img', 'prendre/{langue}/lancer_2d.png', "Una copia della palla parte davanti all'eroe e sale un po'"),
 ('ul', [
  "**{N:Bouton appuyé}**: YopNext aggiunge da solo il pulsante **{N:Action}** sullo schermo. Per cambiarlo, leggi [Pulsanti e interfaccia](guide:interface#hud).",
  "**{N:Tirer}**: più la velocità è alta, più la palla va lontano.",
  "**{N:Pousser (angle, force)}**: `90` = verso l'alto. Più la forza è grande, più la palla sale. Per un tiro teso, togli questo nodo.",
  "**{N:Attendre}** poi **{N:Donner un tag}**: dopo mezzo secondo, si può raccogliere di nuovo la palla.",
 ]),

 ('h2', "Lanciare in 3D", 'lancer-3d'),
 ('p', "È la stessa catena, con due nodi diversi:"),
 ('img', 'prendre/{langue}/lancer_3d.png', "La copia appare nella mano, poi viene lanciata"),
 ('ul', [
  "**{N:Faire apparaître}**: la copia parte dalla palla in mano.",
  "**{N:Régler la vitesse (3D)}**: **{N:Devant}** = la distanza, **{N:Vers le haut}** = l'arco. Per un tiro teso, metti `0` o `1` verso l'alto.",
 ]),
 ('att', "In 3D, dai alla palla in mano la stessa **{N:Rotation (degrés)}** dell'eroe. Altrimenti la palla parte di lato o all'indietro."),

 ('h2', "Vedere l'oggetto in prima persona", 'yeux'),
 ('p', "In [Impostazioni della scena, scheda Telecamera](guide:camera-3d#vues), segui il tuo eroe e scegli la vista **{N:Dans ses yeux}**."),
 ('img', 'prendre_2.jpg', "In 3D, con gli occhi dell'eroe: la palla in mano, poi lanciata"),
 ('p', "Poi regola la palla in mano. Avrà questo aspetto per tutto il gioco:"),
 ('ul', [
  "**{N:Position}**: mettila davanti all'eroe, un po' di lato. Per l'altezza, trascina la freccia verde.",
  "**{N:Rotation (degrés)}**: girala. Per inclinarla, leggi [Spostare, ruotare, inclinare](guide:bandeau).",
  "**{N:Taille (%)}** per un modello, o le tre dimensioni per una forma.",
 ]),
 ('tip', "Avvia il gioco per vedere, poi correggi. Con un personaggio, spesso bisogna mettere l'oggetto abbastanza lontano davanti a lui, a circa 3 metri: più vicino, la telecamera non lo vede."),
 ('p', "Il tuo oggetto deve essere girato diversamente dall'eroe, come una spada? Aggiungi un cubetto, girato come l'eroe. Aggancia e nascondi anche lui all'inizio del gioco. Poi scegli questo cubo in **{N:Faire apparaître}**, al posto della palla in mano."),

 ('h2', "Nascondere il corpo dell'eroe", 'corps'),
 ('p', "Con la vista **{N:Dans ses yeux}**, di solito il corpo non si vede. Se dà fastidio lo stesso, rendilo trasparente:"),
 ('img', 'prendre/{langue}/corps.png', "L'eroe è invisibile, ma può ancora raccogliere"),
 ('p', "Per togliere anche la sua ombra, togli la spunta a **{N:Fait de l'ombre}** nelle sue impostazioni."),
 ('att', "Non usare **{N:Cacher}** sull'eroe: un oggetto nascosto non tocca più niente, quindi non potrebbe più raccogliere."),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**Non raccoglie niente**: controlla che il tag sia scritto uguale sulla palla e nel nodo.",
  "**Riprende la palla appena la lancia**: la palla da lanciare non deve avere tag, e serve il nodo **{N:Attendre}**.",
  "**La palla resta in aria**: dai alla palla da lanciare il comportamento **{N:Tombe (gravité)}**.",
  "**Non si vede la palla in mano**: allontanala un po' davanti all'eroe.",
 ]),
]
