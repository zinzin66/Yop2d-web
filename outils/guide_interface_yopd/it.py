"""Guide « Boutons et interface » (YopNext), en italien. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Pulsanti, cursori e barre: l'interfaccia in YopNext"
MENU = "Pulsanti e interfaccia"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "Posare e regolare gli elementi di interfaccia di YopNext: pulsante con testo, cursore, interruttore, barra di avanzamento, il loro colore e il loro stile, con immagini."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, a partire dalla versione di prova 254."
PIED = "YopNext · Pulsanti e interfaccia"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "Gli elementi di interfaccia sono ciò che il giocatore tocca o legge sullo schermo: un pulsante, un cursore, una barra della vita, un contatore."),

 ('h2', "Posare un elemento", 'poser'),
 ('ol', [
  "In una scena 2D, tocca **{N:+ Ajouter}**.",
  "Scegli un elemento, per esempio **{N:Bouton avec texte}**, **{N:Curseur}**, **{N:Interrupteur}**, **{N:Case à cocher}** o **{N:Barre de progression}**.",
  "Trascinalo al suo posto, poi regolalo nella finestra **{N:Réglages}**, a destra.",
 ]),
 ('tip', "Se la telecamera si muove nel tuo gioco, spunta **{N:Fixé à l'écran}**: l'elemento resta al suo posto sullo schermo."),

 ('h2', "Regolare un pulsante", 'bouton'),
 ('img', 'interface_1.jpg', "Le impostazioni di un pulsante, nella parte {N:Apparence}"),
 ('ul', [
  "**{N:Le texte}**: ciò che c'è scritto sopra. Il pulsante **{N:Modifier le texte...}** apre la finestra grande, spiegata in [Testo](guide:texte).",
  "**{N:Bouton ON / OFF}**: su Sì, il pulsante resta premuto, come un interruttore.",
  "**{N:Couleur}**: il colore del pulsante.",
 ]),

 ('h2', "Cambiare lo stile", 'style'),
 ('p', "Sotto il colore, il pulsante **{N:Style...}** apre una piccola finestra."),
 ('img', 'interface_2.jpg', "La finestra dello stile di un pulsante"),
 ('ul', [
  "**{N:Couleur du texte}**: **{N:Auto}** sceglie da solo lettere chiare o scure.",
  "**{N:Police}**: il carattere del testo.",
  "**{N:Couleur du cadre}**: una linea intorno al pulsante. Con uno spessore di 0, non c'è nessuna linea.",
  "**Gli angoli arrotondati**: da quadrati a completamente tondi.",
  "**{N:Image}**: un'immagine nel pulsante, accanto al testo, sopra o da sola.",
 ]),
 ('p', "**{N:Style de départ}** rimette tutto come all'inizio."),
 ('tip', "Anche il joystick e il pulsante d'azione hanno **{N:Style...}** (dalla versione di prova 260): colori, immagine della base e della pallina, testo e immagine del pulsante."),

 ('h2', "Cambiare il joystick e i pulsanti del giocatore", 'hud'),
 ('p', "YopNext mostra da solo un joystick e un pulsante di salto. Per mettere i tuoi, fai un **HUD**: una scena posata sopra il gioco."),
 ('img', 'interface_5.jpg', "Un joystick e due pulsanti con i nostri colori, sopra un gioco in 3D"),
 ('ol', [
  "Crea una **scena 2D** (anche se il tuo gioco è in 3D) e chiamala `HUD`.",
  "Aggiungi un **{N:Joystick}** e uno o più **{N:Bouton d'action}**. Mettili dove vuoi.",
  "Per ogni pulsante, scegli il suo ruolo in **{N:Ce bouton fait}**: **{N:Saut}**, **{N:Action}**...",
  "Tocca **{N:Style...}** per cambiare i colori, le immagini e il testo.",
  "Nella scena del gioco, aggiungi questi due nodi:",
 ]),
 ('img', 'prendre/{langue}/hud.png', "L'HUD si apre con il gioco"),
 ('p', "Il joystick e il pulsante di YopNext spariscono: i tuoi li sostituiscono. Il nodo **{N:Bouton appuyé}**, impostato su **{N:Action}**, avvia quello che vuoi. Esempio: [Prendere e lanciare un oggetto](guide:prendre)."),
 ('tip', "Metti in questo HUD anche il punteggio o la barra della vita: resteranno sullo schermo."),

 ('h2', "Un cursore o una barra", 'curseur'),
 ('p', "**{N:Départ, min, max}**: il valore all'inizio del gioco, il più piccolo e il più grande."),
 ('img', 'interface_3.jpg', "Un cursore che parte da 25, tra 0 e 100"),

 ('h2', "Scegliere un colore", 'couleur'),
 ('p', "Prendi un colore già pronto, fai scorrere il dito nel quadrato grande, o scrivi il suo codice. Il contagocce prende un colore dalla scena."),
 ('img', 'interface_4.jpg', "La scelta del colore, aperta da {N:Couleur}"),

 ('h2', "Collegarli con i nodi", 'noeuds'),
 ('ul', [
  "**{N:Au clic sur un objet}**: il giocatore tocca un pulsante.",
  "**{N:Quand un élément d'interface change}**: il giocatore ha cambiato un interruttore, una casella o un cursore.",
  "**{N:Valeur d'un objet}**, impostato su **{N:Progression}**: leggere il valore di un cursore o di una barra.",
  "**{N:Modifier la progression}**: riempire o svuotare una barra.",
 ]),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**Il pulsante non fa niente**: gli serve un nodo **{N:Au clic sur un objet}**.",
  "**Il pulsante è nascosto**: dagli un **Z** più grande.",
  "**Nessun pulsante per lo stile**: la scena è in 3D.",
 ]),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "Per il posto, la dimensione e l'opacità, leggi [Impostazioni di un oggetto](guide:objet). Per ricordare un punteggio o una scelta, leggi [Variabili](guide:variables)."),
]
