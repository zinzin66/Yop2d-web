"""Guide « Zone de contact » (YopNext), langue it. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Regolare la zona di contatto di un oggetto"
MENU = "Zona di contatto"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "In YopNext, lo strumento Zona di contatto dice dove un'immagine tocca davvero le altre: rettangolo, cerchio, contorno automatico o punti a mano. Basta contatti nel vuoto intorno al disegno."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, a partire dalla versione di prova 286."
PIED = "YopNext · Zona di contatto"
BLOCS = [

 ('h2', "A cosa serve", 'but'),
 ('p', "Un'immagine è sempre un rettangolo, ma il tuo disegno non lo riempie. La **zona di contatto** è la parte che tocca davvero: una palla si ferma sul disegno, non sul vuoto intorno. Non serve più nascondere un cerchio invisibile dietro il personaggio."),

 ('h2', "1. Aprire lo strumento", 'ouvrir'),
 ('p', "Ci sono tre strade e portano alla stessa schermata (solo in 2D):"),
 ('ul', [
  "Da un oggetto: toccalo, poi tocca l'icona con i punti agli angoli, in alto nella finestra **{N:Réglages}**. Il pulsante **{N:Zone de contact...}** è anche nella parte **{N:Comportement}**.",
  "Dal menu: **{N:Outils}**, poi **{N:Zone de contact...}**.",
  "Dalle tue immagini: **{N:Outils}**, **{N:Assets...}**, tocca un'immagine, poi **{N:Zone}**.",
 ]),
 ('img', 'zone_1.jpg', "L'icona in alto a destra e il pulsante {N:Zone de contact...} nella parte {N:Comportement}"),

 ('h2', "2. Scegliere una forma", 'forme'),
 ('ul', [
  "**{N:Rectangle}**: trascina i cerchi bianchi. **{N:Serrer sur le dessin}** gli dà subito la misura giusta.",
  "**{N:Rond}**: la scelta migliore per una palla o un personaggio rotondo.",
  "**{N:Automatique}**: YopNext segue il contorno del disegno, senza la parte trasparente. **{N:Simple}**, **{N:Moyen}** o **{N:Précis}** regola la finezza.",
  "**{N:À la main}**: metti tu i punti.",
 ]),
 ('img', 'zone_2.jpg', "{N:Automatique} ha seguito il disegno a L: la rientranza non conta più"),
 ('tip', "Niente da salvare: tutto viene conservato subito. Un errore? Tocca **↶**."),

 ('h2', "3. Mettere i punti a mano", 'points'),
 ('p', "Comincia con **{N:Automatique}**, poi tocca **{N:Retoucher les points}**: ti resta solo da correggere."),
 ('ul', [
  "Trascina un punto per spostarlo.",
  "Tocca un piccolo **+** tra due punti per aggiungerne uno.",
  "Scegli un punto, poi tocca **{N:Enlever le point}**.",
  "Con due dita ingrandisci per essere più preciso.",
 ]),
 ('img', 'zone_3.jpg', "Il punto arancione è quello che si sta spostando"),

 ('h2', "4. Tutte le immagini o un solo oggetto?", 'qui'),
 ('p', "La zona è legata all'immagine: tutti gli oggetti che la mostrano la usano, è **{N:Cette image partout}**. Se apri lo strumento da un oggetto, puoi scegliere **{N:Cet objet seulement}**: gli altri non cambiano."),

 ('h2', "5. Provare senza avviare il gioco", 'essayer'),
 ('p', "Tocca **{N:Essayer}**, poi trascina la palla arancione contro il disegno: YopNext ti dice se tocca. **{N:Faire tomber des balles}** mostra come rotolano sopra."),
 ('img', 'zone_4.jpg', "La palla arancione è sulla zona: tocca"),

 ('h2', "Buono a sapersi", 'savoir'),
 ('ul', [
  "**Personaggio di un platform**: meglio un cerchio o un rettangolo. Con un contorno preciso può impigliarsi negli angoli piccoli.",
  "**Personaggio animato**: una sola zona vale per tutte le sue immagini.",
  "**Immagine nuova**: la prima volta che la metti, YopNext crea un rettangolo stretto intorno al disegno. Le immagini già usate nel progetto non cambiano.",
  "**Il dito**: **{N:Au clic sur un objet}** reagisce sempre su tutta l'immagine.",
 ]),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**Si passa attraverso**: l'oggetto è su **{N:Décor (traversable)}**. Scegli **{N:Solide (ne bouge pas)}** nella parte **{N:Comportement}**.",
  "**Al contatto non succede nulla**: la zona dà solo la forma. È il nodo **{N:Quand se touchent}** che fa succedere qualcosa.",
 ]),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "Scegli come si muove il tuo oggetto con [il comportamento](guide:comportement), oppure togli lo sfondo dell'immagine con [Ritocco](guide:retouche)."),
]
