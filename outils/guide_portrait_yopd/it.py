"""Guide « Portrait animé » (YopNext), italiano (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Il ritratto animato: un'immagine che sbatte le palpebre e parla"
MENU = "Ritratto animato"
SOUS_TITRE = "Guida · con un video e schermate"
DESCRIPTION = "In YopNext, una sola immagine di un personaggio visto di fronte diventa un ritratto vivo: sbatte le palpebre, respira, inclina la testa e parla. Basta contornare con il dito la testa, gli occhi e la bocca."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, dalla versione di prova 210. Il video e le schermate vengono dalla versione di prova 211, in francese."
PIED = "YopNext · il ritratto animato"
BLOCS = [
 ('h2', "Che cosa faremo", 'but'),
 ('p', "Con **una sola immagine** di un personaggio, YopNext crea un ritratto vivo: **sbatte le palpebre**, **respira**, **inclina la testa** e **parla** (la bocca si apre e si chiude). Devi solo mostrare a YopNext dove sono la testa, gli occhi, la bocca e il collo."),
 ('video', 'k1eGkgPxdeE', "Il video: creare un ritratto animato dall'inizio alla fine"),
 ('tip', "Scegli un'immagine in cui il personaggio è **visto di fronte**, con gli occhi ben aperti. Con uno sfondo trasparente il risultato è più pulito."),

 ('h2', "1. Importare l'immagine del personaggio", 'image'),
 ('ol', [
  "Apri gli **{N:Assets}**, poi la cartella **{N:Images}**.",
  "Tocca **{N:Importer...}** e scegli l'immagine sul tuo tablet.",
 ]),
 ('img', 'portrait_1.jpg', "L'immagine «femme1» (donna 1) nella cartella {N:Images}"),

 ('h2', "2. Aprire lo strumento Ritratto animato", 'ouvrir'),
 ('ol', [
  "Sempre negli {N:Assets}, scendi fino alla cartella **{N:Portraits}**.",
  "Tocca **{N:Créer}**.",
 ]),
 ('img', 'portrait_2.jpg', "La cartella {N:Portraits}, ancora vuota, e il pulsante {N:Créer}"),
 ('p', "Puoi aprire lo strumento anche con **{N:Outils}** → **{N:Portrait animé...}**. Per cambiare un ritratto già fatto: sceglilo in {N:Portraits}, poi tocca **{N:Modifier}**."),

 ('h2', "3. Scegliere l'immagine e dare un nome", 'choisir'),
 ('ol', [
  "Tocca **{N:Image...}**: le immagini del progetto appaiono in miniatura. Tocca la tua.",
  "Scrivi un **{N:Nom}** (qui «Portrait», ritratto).",
 ]),
 ('img', 'portrait_3.jpg', "Lo strumento {N:Portrait animé}: a sinistra i pulsanti, in alto le 5 parti, in basso la barra degli strumenti"),
 ('p', "In alto, cinque schede: **{N:Tête}**, **{N:Œil gauche}**, **{N:Œil droit}**, **{N:Bouche}** e **{N:Cou}**. Quando una parte è fatta appare un segno di spunta ✓."),

 ('h2', "4. Contornare la testa, gli occhi e la bocca", 'entourer'),
 ('p', "Inizia dalla scheda **{N:Tête}**. La barra degli strumenti, in basso, serve a tracciare il contorno:"),
 ('ul', [
  "**{N:Points (outil)|Points}**: tocca l'immagine per mettere un punto. Trascina un punto per sistemarlo. Trascina un **cerchietto** (a metà di un lato) per aggiungere un punto.",
  "**{N:Entourer}**: fai il giro della parte con il dito, in un solo tratto.",
  "**{N:Main}**: sposta l'immagine senza disegnare nulla.",
  "**{N:Bouger}**: fa scorrere un'intera parte in una volta (un occhio fuori posto, per esempio).",
  "**{N:Enlever}**: tocca un punto senza muovere il dito, diventa bianco; {N:Enlever} lo elimina.",
  "**↶** e **↷** tornano indietro o rifanno, tutte le volte che serve (dalla versione di prova 259). **{N:Tout voir}**: mostra l'immagine intera.",
 ]),
 ('tip', "Per lo **zoom**, allarga due dita sull'immagine, con qualsiasi strumento. Durante lo zoom non si disegna nulla."),
 ('img', 'portrait_4.jpg', "Il contorno dell'occhio sinistro, a punti: il punto bianco è selezionato, {N:Enlever} è pronto"),
 ('p', "Una volta contornata la testa, YopNext mette **da solo** gli occhi e la bocca una prima volta (il pulsante **{N:Trouver pour moi}** fa lo stesso). Controlla ogni scheda e correggi quello che è fuori posto. Tocca un occhio o la bocca sull'immagine per passare direttamente a quella parte."),
 ('att', "Contorna la testa **con un po' di margine**, capelli compresi: una ciocca che esce dal contorno resta ferma quando la testa si inclina."),
 ('img', 'portrait_5.jpg', "Tutte le parti sono fatte: ogni scheda ha il suo segno di spunta ✓"),
 ('p', "Ultima scheda, **{N:Cou}**: c'è un punto giallo sotto il mento. La testa si inclina intorno a quel punto. Trascinalo se serve."),

 ('h2', "5. Provare, salvare, mettere nella scena", 'finir'),
 ('ul', [
  "**{N:Essayer}**: il ritratto si anima (palpebre, respiro, testa che si inclina). **{N:Retoucher}** torna al contorno.",
  "**{N:Parler}**: la bocca si apre e si chiude, per controllare che vada bene.",
  "**{N:Enregistrer}**: il ritratto va nella cartella {N:Portraits} degli {N:Assets}.",
  "**{N:Poser dans la scène}**: un oggetto **{N:Portrait}** appare nella scena, già animato.",
 ]),
 ('tip', "Il ritratto è un unico file, con la sua immagine: parte da solo insieme al tuo gioco esportato."),

 ('h2', "6. Farlo parlare con i nodi", 'noeuds'),
 ('p', "Senza che tu faccia nulla, il ritratto sbatte le palpebre, respira e ogni tanto inclina la testa. Per andare oltre, due nodi:"),
 ('ul', [
  "**{N:Faire parler (portrait)}**: la bocca si muove per il numero di secondi scelto (0 = smette di parlare).",
  "**{N:Pencher la tête (portrait)}**: {N:À gauche}, {N:À droite}, {N:Tout droit} o {N:Toute seule}.",
 ]),
 ('p', "Per esempio: **{N:Au démarrage}** → **{N:Faire parler (portrait)}** per 3 secondi, mentre appare un testo."),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "Un ritratto è perfetto per le storie: leggi [La modalità Novel](guide:novel) per costruire una storia fatta di carte."),
]
