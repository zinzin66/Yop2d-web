"""Guide « Écrire et placer un texte » (YopNext), en italien (mêmes blocs que fr.py)."""
TITRE = "Scrivere e posizionare un testo nel tuo gioco"
MENU = "Testo"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "In YopNext, la finestra Testo serve a scrivere un punteggio, un'istruzione o un messaggio, a metterlo con il dito sulla scena vera e a scegliere il suo font, il suo colore e il suo contorno."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, dalla versione di prova 252. Le schermate sono in francese."
PIED = "YopNext · la finestra Testo"
BLOCS = [
 ('h2', "Che cosa faremo", 'but'),
 ('p', "Un punteggio, un'istruzione, il nome di un pulsante: la finestra **Testo** permette di **scrivere**, **posizionare** e **decorare** un testo in un posto solo, vedendo la tua scena vera mentre lo regoli."),
 ('tip', "Per un grande titolo con rilievo, oro o fiamme, guarda piuttosto [Fare un bel titolo](guide:titres)."),

 ('h2', "1. Aprire la finestra", 'ouvrir'),
 ('ol', [
  "In una scena 2D, tocca **{N:+ Ajouter}** e metti un oggetto **{N:Texte}**.",
  "**Toccalo due volte**: la finestra si apre.",
 ]),
 ('p', "Un'altra strada: scegli il testo, poi tocca **{N:Modifier le texte...}** nelle sue regolazioni, a destra."),
 ('img', 'texte_1.jpg', "A destra, sotto la casella del testo: il pulsante {N:Modifier le texte...}"),
 ('p', "Funziona anche con i pulsanti, i pannelli, le note e i fumetti. In una scena 3D, il testo si scrive direttamente nelle sue regolazioni."),

 ('h2', "2. Scrivere", 'ecrire'),
 ('ol', [
  "Resta sulla pagina **{N:Écrire}** e tocca **{N:Écrire...}**: si apre la tastiera.",
  "Scrivi il tuo testo. Il tasto Invio va a capo. La scena cambia mentre scrivi.",
  "Tocca **{N:Valider}** quando hai finito.",
 ]),
 ('p', "Per mostrare un numero che cambia, come un punteggio, tocca **{N:+ Variable}** e scegli la tua variabile. Si scrive tra parentesi graffe, per esempio `{score}`, e il gioco la sostituisce con il suo valore."),
 ('tip', "Un punteggio può diventare molto lungo. Tocca **{N:Essai : grands nombres}** per vedere subito se lo spazio basta."),

 ('h2', "3. Posizionare", 'placer'),
 ('img', 'texte_2.jpg', "La pagina {N:Placer}: la cornice gialla è lo schermo del gioco, la cornice blu è il riquadro del testo"),
 ('ul', [
  "**Con il dito**: trascina il testo. Delle guide rosa appaiono quando è proprio al centro o allineato vicino a un bordo.",
  "**{N:Dans l'écran}**: nove piccole caselle per mandarlo con un tocco in un angolo, contro un bordo o al centro.",
  "**I quadrati blu** cambiano la dimensione del riquadro, non quella delle lettere. Se il riquadro è stretto, il testo va a capo da solo.",
  "**Il cerchio** sopra fa ruotare il testo.",
  "**{N:Toute la largeur}** allarga il riquadro da un bordo all'altro dello schermo. **{N:Ajuster au texte}** lo stringe intorno alle parole.",
  "**{N:Dans la boîte}**: il testo si mette a sinistra, al centro o a destra, e in alto, in mezzo o in basso.",
  "**{N:Entre les lignes}** distanzia le righe, **{N:Marge}** lascia uno spazio vuoto intorno al testo.",
 ]),
 ('p', "**{N:Voir de près}** ingrandisce la vista intorno al testo. Toccalo di nuovo per rivedere tutto lo schermo."),
 ('att', "Una fascia rossa ti avvisa quando il testo esce dal suo riquadro o dallo schermo. I suoi pulsanti correggono con un tocco: **{N:Agrandir la boîte}**, **{N:Rapetisser}** o **{N:Ramener dans l'écran}**."),
 ('tip', "**{N:Rapetisser pour tenir}** è utile per un punteggio o un gioco in più lingue: le lettere diventano più piccole solo quando manca lo spazio."),

 ('h2', "4. Dare stile", 'style'),
 ('img', 'texte_3.jpg', "La pagina {N:Style}: font, dimensione, colori e contorno"),
 ('ul', [
  "**{N:Départ rapide}**: quattro stili già pronti, **{N:Score}**, **{N:Dialogue}**, **{N:Comique}** e **{N:Pixel}**. Il modo più semplice per cominciare.",
  "**{N:Taille}** cambia la dimensione delle lettere.",
  "**{N:Couleur du texte}**: dodici colori, e il pulsante **...** per sceglierne uno qualsiasi.",
  "**{N:Contour}**, **{N:Ombre}** o **{N:Sans contour}**: un contorno scuro rende il testo leggibile su qualsiasi sfondo.",
 ]),
 ('p', "Per un pulsante o un pannello, questa pagina regola solo il font e il colore del testo."),

 ('h2', "5. Scegliere il font", 'police'),
 ('p', "Tocca **{N:Police}** in alto nella pagina **{N:Style}**. Ogni nome è scritto con il proprio font."),
 ('img', 'texte_4.jpg', "I 14 font inclusi, e {N:Importer...} per i tuoi"),
 ('p', "I font inclusi sono liberi: puoi usarli in un gioco gratuito o in vendita. **{N:Importer...}** prende un file `.ttf` o `.otf` dal tuo tablet."),
 ('p', "Puoi anche cambiare il font senza aprire la finestra, nelle regolazioni del testo, a destra."),
 ('att', "Prima di importare un font trovato su Internet, controlla che la sua licenza permetta di usarlo in un gioco."),

 ('h2', "6. Tenere o annullare", 'garder'),
 ('ul', [
  "**↶** e **↷** tornano indietro o rifanno, tutte le volte che serve.",
  "**{N:Valider}** tiene tutto e chiude la finestra.",
  "**{N:Annuler}** chiude la finestra e rimette il testo com'era prima.",
 ]),
 ('p', "Nel gioco, il nodo **{N:Modifier le texte}** cambia le parole. Il riquadro, il font e i colori restano."),
]
