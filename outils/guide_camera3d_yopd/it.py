"""Guide « Caméra d'une scène 3D » (YopNext), langue : it. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Regolare la telecamera di una scena 3D in YopNext"
MENU = "Telecamera di una scena 3D"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "Scegliere la vista di un gioco 3D in YopNext: dietro l'eroe, dai suoi occhi, dall'alto o come nell'editor, senza nessun nodo."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, a partire dalla versione di prova 254. Le schermate sono in francese."
PIED = "YopNext · Telecamera di una scena 3D"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "Scegli tu come il giocatore vede il tuo gioco 3D: dietro l'eroe, dai suoi occhi, dall'alto... **Non serve nessun nodo**."),

 ('h2', "Aprire la finestra", 'ouvrir'),
 ('img', 'camera3d_1.jpg', "Il pulsante {N:Réglages de la scène...} è a destra, sotto il tag dell'oggetto"),
 ('ol', [
  "Nella finestra **{N:Réglages}**, a destra, tocca **{N:Réglages de la scène...}**, poi la scheda **{N:Caméra}**.",
  "In **{N:Suivre l'objet}**, scegli il tuo eroe o la tua auto.",
  "In **{N:Vue}**, scegli una delle 4 viste, poi avvia il gioco per vederla.",
 ]),

 ('h2', "Le 4 viste", 'vues'),
 ('ul', [
  "**{N:Comme dans l'éditeur}**: la telecamera mantiene l'angolo che hai nell'editor e segue l'oggetto.",
  "**{N:Derrière lui}**: la telecamera resta alle sue spalle e gira con lui. Comoda per una corsa o un'avventura.",
  "**{N:Dans ses yeux}**: si vede quello che vede lui. Comoda per esplorare o per uno sparatutto.",
  "**{N:De dessus}**: la telecamera guarda il suolo, proprio sopra di lui. Comoda per un labirinto.",
 ]),
 ('img', 'camera3d_3.jpg', "Il menu {N:Vue} e le sue 4 scelte"),
 ('tip', "Provale una per una e tieni quella che ti piace. La distanza si adatta da sola alla dimensione dell'oggetto."),

 ('h2', "Vedere più largo o più lontano", 'champ'),
 ('img', 'camera3d_2.jpg', "La scheda {N:Caméra} di una scena 3D"),
 ('ul', [
  "**{N:Champ de vision}**: un numero grande mostra più scenario, uno piccolo fa uno zoom. All'inizio: 50°.",
  "**{N:Distance de vue}**: oltre, lo scenario non viene più disegnato. Un numero piccolo può rendere il gioco più fluido. All'inizio: 300 m.",
 ]),

 ('h2', "Scegliere la vista iniziale", 'depart'),
 ('p', "Questi pulsanti servono quando **{N:Suivre l'objet}** è su **{N:Aucun}**, o con la vista **{N:Comme dans l'éditeur}**. Senza di loro, il gioco parte dalla vista che hai nell'editor quando tocchi Gioca."),
 ('ul', [
  "**{N:Garder la vue actuelle}**: prima sistema la vista come vuoi nella scena. Il gioco partirà sempre da lì.",
  "**{N:Revoir la vue gardée}**: l'editor torna a quella vista.",
  "**{N:Oublier la vue gardée}**: il gioco riparte dalla vista dell'editor.",
 ]),

 ('h2', "Cambiare vista durante il gioco", 'jeu'),
 ('p', "Il nodo **{N:Vue de la caméra (3D)}** cambia la vista quando vuoi, per esempio quando si tocca un pulsante. Ha le stesse scelte; **{N:Vue normale}** rimette la telecamera come nell'editor."),

 ('h2', "Ruotare la telecamera con il dito", 'doigt'),
 ('p', "Dalla prova 278: un pollice fa camminare l'eroe, l'altro ruota la telecamera intorno a lui."),
 ('ol', [
  "Nella scheda **{N:Caméra}**, spunta **{N:Tourner la caméra au doigt}**.",
  "Avvia il gioco: un pollice sul joystick, l'altro scorre in qualsiasi altro punto dello schermo.",
 ]),
 ('img', 'camera3d_4.jpg', "Un pollice sul joystick, l'altro che scorre: la telecamera ruota intorno al cavaliere"),
 ('ul', [
  "**La telecamera segue sempre l'eroe**, e il joystick lo porta dove lei guarda.",
  "**Le viste possibili**: **{N:Comme dans l'éditeur}**, **{N:Derrière lui}** e **{N:Dans ses yeux}**. Con **{N:De dessus}**, il dito non ruota nulla.",
  "**Vicino a un muro solido**, la telecamera si avvicina o sale sopra l'eroe. Un oggetto che non è solido non la ferma.",
  "**Durante il gioco**: il nodo **{N:Caméra au doigt}**, con la scelta **{N:Autour du héros (3D)}**, la attiva quando vuoi; **{N:Non}** la spegne.",
 ]),

 ('h2', "Una telecamera che respira", 'respiration'),
 ('p', "In un gioco horror, la vista può salire e scendere dolcemente, come un respiro. Con la vista **{N:Dans ses yeux}**, la telecamera è all'altezza degli occhi dell'eroe: se cresce pochissimo, la vista sale."),
 ('img', 'camera3d/{langue}/respiration.png', "L'eroe cresce per 2 secondi, poi torna alla sua dimensione"),
 ('ul', [
  "**{N:Répéter toutes les}**: `4` secondi, e `0` volte per non fermarsi mai. Collega la sua uscita **{N:chaque}**. Il primo respiro comincia dopo 4 secondi.",
  "**{N:Grandir en douceur}**: scegli il tuo eroe. Dimensione `1.05` per salire, poi `1` per scendere. Più discreto: `1.02`. Più forte: `1.08`.",
  "Per un eroe senza fiato, metti `2` secondi in **{N:Répéter toutes les}** e `1` secondo negli altri tre nodi. Tieni questa regola: **{N:Répéter toutes les}** dura il doppio degli altri.",
 ]),
 ('tip', "Per un momento di paura, aggiungi il nodo **{N:Tremblement}**: è una scossa, non un movimento dolce. Nessun nodo inclina ancora la telecamera."),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**La vista scelta non cambia nulla**: **{N:Suivre l'objet}** è rimasto su **{N:Aucun}**.",
  "**Non si muove nulla nell'editor**: è normale, la vista scelta si vede solo avviando il gioco.",
  "**La vista cambia da sola nel gioco**: un nodo della telecamera agisce dopo questa impostazione, e vince il nodo.",
  "**Lo scenario sparisce in lontananza**: aumenta **{N:Distance de vue}** e guarda anche la nebbia nella scheda **{N:Ambiance}**.",
 ]),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "Per il cielo, il sole e la nebbia, leggi [Le impostazioni della scena](guide:scene). Per muovere il tuo eroe, leggi [Il comportamento di un oggetto](guide:comportement)."),
]
