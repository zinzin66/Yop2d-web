"""Guide « Réglages de la scène » (YopNext), en italien. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Le impostazioni della scena in YopNext"
MENU = "Impostazioni della scena"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "La finestra delle impostazioni della scena di YopNext: immagini al secondo, telecamera che segue l'eroe, sfondo, cielo, gravità, musica e stile dell'immagine, senza nessun nodo."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, a partire dalla versione di prova 254. Le schermate sono in inglese."
PIED = "YopNext · Impostazioni della scena"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "Questa finestra regola ciò che riguarda **tutta la scena** e non un solo oggetto: la telecamera, lo sfondo, la gravità, la musica, i colori dell'immagine."),

 ('h2', "Aprire la finestra", 'ouvrir'),
 ('ol', [
  "Nella finestra **{N:Réglages}**, a destra, tocca **{N:Réglages de la scène...}**, in alto. Il pulsante c'è anche se nessun oggetto è selezionato.",
  "Tocca una delle 5 schede: **{N:Affichage}**, **{N:Caméra}**, **{N:Ambiance}**, **{N:Physique, son}** o **{N:Image}**.",
 ]),
 ('img', 'scene_1.jpg', "Il pulsante {N:Réglages de la scène...} è subito sotto il nome e il tag dell'oggetto"),
 ('tip', "È lo stato **all'inizio** della scena. Un nodo può cambiarlo dopo, durante il gioco, e vince il nodo."),

 ('h2', "{N:Affichage}", 'affichage'),
 ('p', "Attenzione: questa scheda vale per **tutto il gioco**, le altre solo per la scena aperta."),
 ('img', 'scene_2.jpg', "La scheda {N:Affichage}"),
 ('ul', [
  "**{N:Images par seconde}**: **{N:Maximum}** per la massima fluidità, 60 o 30 per consumare meno batteria.",
  "**{N:Montrer les images par seconde}**: un piccolo contatore durante il gioco, comodo per vedere se rallenta.",
  "**{N:Le joueur peut changer la qualité}**: durante il gioco appare un ingranaggio e il giocatore sceglie da solo.",
  "**{N:Qualité 3D}** (in 3D): con **{N:Automatique}**, la qualità si abbassa da sola se il dispositivo fa fatica.",
 ]),

 ('h2', "{N:Caméra}", 'camera'),
 ('p', "Perché la telecamera segua il tuo eroe, sceglilo in **{N:Suivre l'objet}**. Tutto qui."),
 ('img', 'scene_3.jpg', "La scheda {N:Caméra} di una scena 2D"),
 ('img', 'scene_6.jpg', "La scheda {N:Caméra} di una scena 3D"),
 ('ul', [
  "**{N:Vue}** (in 3D): **{N:Comme dans l'éditeur}**, **{N:Derrière lui}**, **{N:Dans ses yeux}** o **{N:De dessus}**. Prima bisogna scegliere un oggetto da seguire.",
  "**{N:Champ de vision}** (in 3D): un numero grande mostra più scenario, uno piccolo ingrandisce.",
  "**{N:Distance de vue}** (in 3D): oltre, lo scenario non viene più disegnato.",
  "**{N:Garder la vue actuelle}** (in 3D): il gioco partirà sempre dalla vista che hai adesso nell'editor.",
 ]),
 ('p', "Per sapere tutto sulle 4 viste, leggi [Telecamera di una scena 3D](guide:camera-3d)."),

 ('h2', "{N:Ambiance}", 'ambiance'),
 ('p', "**In 2D** c'è una sola impostazione: **{N:Fond pendant le jeu}**. Tocca **{N:Changer}** per prendere un colore diverso dal nero. Lo vedrai avviando il gioco."),
 ('p', "**In 3D**, scegli prima un cielo tra le miniature: luce e nebbia si regolano da sole con lui. Poi puoi ritoccare:"),
 ('img', 'scene_7.jpg', "La scheda {N:Ambiance} di una scena 3D"),
 ('ul', [
  "**{N:Ciel}**: il colore del cielo, se hai scelto **{N:Couleur unie}**.",
  "**{N:Lumière générale}**: la luce nelle zone in ombra.",
  "**{N:Brouillard}**: da **{N:Aucun}** a fitta.",
  "**{N:Soleil}**: altezza, direzione e forza. Basso sull'orizzonte, fa ombre lunghe.",
 ]),

 ('h2', "{N:Physique, son}", 'physique'),
 ('p', "Qui regoli come cadono gli oggetti e che cosa si sente."),
 ('img', 'scene_4.jpg', "La scheda {N:Physique, son}"),
 ('ul', [
  "**{N:Gravité}**: più il numero è grande, più tutto cade in fretta. 0 = tutto galleggia.",
  "**{N:Musique}**: una musica dei tuoi Assets, **{N:Silence}**, oppure **{N:Rien ne change}** per tenere quella della scena precedente.",
  "**{N:Volume}**: il volume della musica.",
 ]),

 ('h2', "{N:Image}", 'image'),
 ('p', "Questa scheda cambia i colori di tutta l'immagine, come al cinema. Comincia da **{N:Style tout prêt}**, per esempio **{N:Cinéma}** o **{N:Rêve}**, poi ritocca i cursori se vuoi."),
 ('img', 'scene_5.jpg', "La scheda {N:Image} e la sua prima pagina, {N:Couleurs et netteté}"),
 ('ul', [
  "**{N:Bords lissés}**: i bordi degli oggetti sono meno a scalini.",
  "**{N:Exposition}**: l'immagine è più chiara o più scura.",
  "**{N:Saturation}**: 100 = normale, 0 = bianco e nero.",
  "**{N:Température}**: a sinistra colori freddi, a destra colori caldi.",
  "**{N:Lumières et objectif}**: la seconda pagina, con l'alone delle luci, gli angoli scuri, la grana e la sfocatura di movimento (visibile solo durante il gioco).",
 ]),
 ('tip', "Per togliere tutto in una volta, scegli lo stile **{N:Aucun effet}**."),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**La telecamera non segue l'eroe**: **{N:Suivre l'objet}** è rimasto su **{N:Aucun}**, oppure un nodo cambia la telecamera.",
  "**Lo sfondo resta nero durante il gioco**: in 2D, cambia **{N:Fond pendant le jeu}** nella scheda **{N:Ambiance}**.",
  "**La musica non si sente**: guarda **{N:Musique}** e **{N:Volume}**, poi l'audio del dispositivo.",
  "**Il gioco va a scatti**: scegli lo stile **{N:Aucun effet}** e, in 3D, metti **{N:Qualité 3D}** su **{N:Basse}**.",
 ]),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "Per regolare un solo oggetto, leggi [Il comportamento di un oggetto](guide:comportement). Per comporre la tua musica, leggi [Creare una musica](guide:musique)."),
]
