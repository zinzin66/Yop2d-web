"""Guide « Prefab » (YopNext), en italien. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Creare un prefab in YopNext"
MENU = "Prefab"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "In YopNext, un prefab è una scena trasformata in un solo oggetto: un personaggio con il suo nome, un nemico, un pulsante... Si crea una volta e si mette ovunque, con i suoi nodi."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, a partire dalla versione di prova 254. Le schermate sono in francese."
PIED = "YopNext · i prefab"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "Un **prefab** è una piccola scena che metti dentro un'altra **come un solo oggetto**. Crei il tuo nemico, il tuo pulsante o il tuo personaggio **una volta sola**, poi lo metti quante volte vuoi. Immagini, testi, nodi e variabili vengono con lui."),
 ('p', "L'esempio di questa guida: un personaggio con il nome sopra la testa. Quando il personaggio si muove, il nome lo segue."),

 ('h2', "1. Preparare la scena del prefab", 'preparer'),
 ('ol', [
  "Tocca il nome della scena, in alto: si apre la finestra **{N:Scènes}**. Tocca **{N:+ Scène 2D}**.",
  "Tocca **{N:Renommer...}** e scegli un nome chiaro, per esempio «player»: sarà il nome del prefab.",
  "In questa scena metti prima il **personaggio**, poi il **testo** sopra la sua testa. Aggiungi dei nodi se ti servono.",
  "Riapri la finestra **{N:Scènes}**, scegli la tua scena e tocca **{N:→ Prefab}**. Fatto.",
 ]),
 ('img', 'prefab_1.jpg', "La scena «player» e la finestra {N:Scènes}: il pulsante {N:→ Prefab} è a destra"),
 ('att', "Metti il personaggio **per primo**. È il primo oggetto della scena a guidare: durante il gioco, tutti gli altri lo seguono."),

 ('h2', "2. Mettere il prefab nel tuo gioco", 'poser'),
 ('ol', [
  "Apri la scena del tuo gioco e tocca **{N:+ Ajouter...}**.",
  "Nella famiglia **{N:Prefabs}**, scegli **{N:Prefab (une scène posée ici)}**, poi tocca **{N:Ajouter}**.",
  "In basso si apre una striscia con tutti i tuoi prefab. Tocca il tuo: arriva al centro della vista, davanti a ciò che c'è già.",
 ]),
 ('img', 'prefab_2.jpg', "La famiglia {N:Prefabs} della finestra di aggiunta"),
 ('img', 'prefab_3.jpg', "La striscia dei prefab, in basso. Nell'elenco, «player» occupa una sola riga"),

 ('h2', "3. Un solo blocco", 'bloc'),
 ('p', "Il prefab messo nella scena si comporta come **un solo oggetto**. Una cornice arancione lo circonda. Se lo trascini, lo giri o lo ingrandisci, tutto quello che contiene lo segue."),
 ('img', 'prefab_4.jpg', "Il blocco «player» aperto: la sua immagine e il suo testo sono elencati sotto"),
 ('ul', [
  "**Il piccolo «+»** in fondo alla riga mostra gli oggetti che contiene, «−» li richiude. Toccane uno per regolarlo o spostarlo **da solo**.",
  "**{N:Dupliquer}** mette il prefab una seconda volta, proprio accanto, con i suoi nodi.",
  "**{N:Supprimer}** toglie l'intero blocco.",
  "**{N:Défaire}** scioglie il blocco: i suoi oggetti tornano oggetti normali.",
 ]),

 ('h2', "4. Durante il gioco", 'jeu'),
 ('p', "Il pulsante **{N:En jeu : ensemble}** è già impostato: quando il personaggio avanza, il suo nome avanza con lui, **senza nessun nodo**."),
 ('img', 'prefab_5.jpg', "Il gioco avviato: il nome resta sopra il personaggio"),
 ('p', "Vuoi che ogni oggetto si muova per conto suo? Tocca questo pulsante: diventa **{N:En jeu : libres}**."),
 ('att', "Gli oggetti seguono gli **spostamenti** del primo. Se durante il gioco gira o cambia dimensione, gli altri non lo fanno."),

 ('h2', "5. Modificare un prefab", 'modifier'),
 ('p', "Apri la sua scena, cambia quello che vuoi e basta: la prossima volta che metti il prefab, è aggiornato."),
 ('att', "Le copie **già messe** non cambiano. Eliminale e rimetti il prefab per avere la nuova versione."),

 ('h2', "Qualche idea", 'idees'),
 ('ul', [
  "**Un personaggio e la sua vita**: nel testo scrivi `{life}` per mostrare la variabile «life». Il numero resta sopra la sua testa.",
  "**Un nemico**: la sua immagine e i nodi che lo fanno camminare. Mettilo dieci volte nel tuo livello.",
  "**Un pulsante di menu**: lo sfondo, il testo e il nodo che cambia scena, pronti per tutte le tue schermate.",
 ]),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**Gli oggetti si muovono separatamente**: questo prefab è stato messo prima della versione di prova 254. Elimina i suoi oggetti e mettilo di nuovo.",
  "**Il prefab è grigio nella striscia**: un prefab 2D va in una scena 2D, un prefab 3D in una scena 3D.",
 ]),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "Dai vita al tuo personaggio con [lo strumento Animazione](guide:animation), o cura il suo nome con [la finestra Testo](guide:texte)."),
]
