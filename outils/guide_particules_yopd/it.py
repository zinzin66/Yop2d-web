"""Guide "Create your own particle effects" for YopNext, in Italian."""
TITRE = "Crea i tuoi effetti di particelle"
MENU = "Effetti di particelle"
SOUS_TITRE = "Guida · fuoco, neve, scintille, magia… in 2D e in 3D"
DESCRIPTION = "Con lo strumento Particelle di YopNext crei i tuoi effetti senza scrivere niente: parti da un modello (fuoco, fumo, neve, esplosione…), lo regoli con dei cursori guardando il risultato dal vivo, poi lo metti nella scena o lo lanci con un nodo. In 2D e in 3D."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, dalla versione di prova 247 (lo strumento esiste dalla versione di prova 235, il 3D dalla versione di prova 243). Le schermate sono in francese."
PIED = "YopNext · crea i tuoi effetti di particelle"
BLOCS = [
 ('h2', "Che cosa sono le particelle?", 'quoi'),
 ('p', "Un effetto di particelle è **una piccola immagine ripetuta decine di volte**, che si muove, cresce, cambia colore e poi sparisce. Con l'immagine di una fiamma che sale, ottieni un fuoco. Con un fiocco che cade, la neve. Con una stella che parte in tutte le direzioni, un lampo di magia."),
 ('p', "In YopNext crei i tuoi effetti in uno strumento a parte, **senza scrivere niente**: sposti dei cursori e vedi subito il risultato."),

 ('h2', "1. Aprire lo strumento", 'ouvrir'),
 ('ol', [
  "Apri un progetto, poi tocca **{N:Outils}** nella barra in alto.",
  "Tocca **{N:Particules...}**: si apre la finestra **{N:Particules}**.",
 ]),
 ('img', 'particules_1.jpg', "La finestra {N:Particules}: i modelli a sinistra, l'anteprima al centro, le regolazioni a destra"),
 ('ul', [
  "**A sinistra**, i **{N:Modèles}** e, sotto, **{N:Mes effets}** (quelli che hai già salvato).",
  "**Al centro**, l'**{N:Aperçu en direct}**: il tuo effetto vive davanti a te.",
  "**A destra**, le regolazioni, su due pagine: **{N:Mouvement}** e **{N:Apparence}**.",
 ]),
 ('tip', "Su un telefono tenuto in verticale, le stesse parti sono una sotto l'altra: l'anteprima in alto, i modelli e le regolazioni sotto."),

 ('h2', "2. Partire da un modello", 'modeles'),
 ('p', "Ci sono **12 modelli**. Ogni pulsante mostra il suo effetto **in miniatura e in movimento**: vedi quello che scegli prima di toccare."),
 ('ul', [
  "Effetti **che durano**: {N:Feu}, {N:Fumée}, {N:Étincelles}, {N:Magie}, {N:Neige}, {N:Bulles}, {N:Pluie}, {N:Cœurs}.",
  "Effetti **in una sola raffica**: {N:Explosion}, {N:Confettis}, {N:Poussière}, {N:Étoiles}.",
 ]),
 ('p', "Tocca un modello: l'anteprima lo mostra subito. Puoi tenerlo così com'è o cambiarlo del tutto."),

 ('h2', "3. Regolare il movimento", 'mouvement'),
 ('p', "Nella pagina **{N:Mouvement}**, ogni riga ha un cursore e due pulsanti, **–** e **+**, per regolare con precisione:"),
 ('ul', [
  "**{N:Quantité}**: poche o tante particelle.",
  "**{N:Vitesse}**: partono piano o molto veloci.",
  "**{N:Direction}**: verso l'alto, verso il basso, a sinistra, a destra…",
  "**{N:Étalement}**: un getto stretto, un ventaglio o tutte le direzioni (360°).",
  "**{N:Durée de vie}**: per quanto tempo una particella resta visibile.",
  "**{N:Poids}**: le particelle ricadono (come le scintille) o salgono (come il fumo).",
  "**{N:Zone de départ}**: nascono tutte nello stesso punto o in una zona larga (per una pioggia su tutto lo schermo, per esempio).",
 ]),
 ('tip', "Sotto l'anteprima: **{N:Sans arrêt}** mostra un effetto che dura, **{N:Une salve}** mostra una sola raffica, **{N:Rejouer}** lo fa ripartire e **{N:Fond}** cambia lo sfondo per vedere bene un effetto chiaro o uno scuro."),

 ('h2', "4. Regolare l'aspetto", 'apparence'),
 ('img', 'particules_2.jpg', "La pagina {N:Apparence}: l'immagine, le dimensioni, l'opacità, i colori"),
 ('ul', [
  "**{N:Choisir une image...}**: l'immagine che viene ripetuta (vedi il passo seguente).",
  "**{N:Taille au départ}** e **{N:Taille à la fin}**: una fiamma nasce grande e finisce piccola; il fumo fa il contrario.",
  "**{N:Opacité}**: particelle ben visibili o quasi trasparenti.",
  "**{N:Couleur au départ}** e **{N:Couleur à la fin}**: ogni particella passa dall'uno all'altro durante la sua vita (giallo e poi rosso per un fuoco).",
  "**{N:Lumineux}**: le particelle si sommano e brillano, ideale per il fuoco e la magia. Disattivalo per il fumo o la polvere.",
  "**{N:Tourne}**: ogni particella gira su se stessa.",
  "**{N:Couleurs au hasard}**: ogni particella prende un colore diverso, come i coriandoli.",
 ]),

 ('h2', "5. Scegliere l'immagine delle particelle", 'image'),
 ('p', "Tocca **{N:Choisir une image...}**. Un menu, in cima, dice da dove vengono le immagini mostrate:"),
 ('ul', [
  "**{N:Images fournies avec YopNext (libres de droits)}**: alcune forme semplici e 34 immagini già dentro YopNext.",
  "**Un tema di un modulo installato**: per esempio il modulo **Particelle** (50 immagini: foglie, fiocchi, gocce, stelle, bagliori di luce, cuori, note…), ordinate in quattro temi.",
  "**{N:Plus d'images (Modules)...}**: ti porta nella scheda **{N:Modules}** della pagina iniziale per installarne altre. Prima salva il tuo effetto.",
 ]),
 ('img', 'particules_3.jpg', "Scegliere l'immagine: qui, il tema «Luce» del modulo Particelle"),
 ('p', "In fondo, **{N:Mes images}** propone le immagini del tuo progetto, e **{N:Importer...}** ne va a prendere una nel tuo dispositivo."),
 ('tip', "Le immagini bianche sono le più comode: prendono esattamente il colore che scegli. Un'immagine già colorata tiene i suoi colori, mescolati con quelli dell'effetto."),
 ('p', "L'immagine scelta viene **copiata nel tuo effetto**: dopo puoi eliminare il modulo o l'immagine del progetto, e l'effetto continua a funzionare."),

 ('h2', "6. Salvare e mettere nella scena", 'enregistrer'),
 ('ol', [
  "Scrivi un nome nella casella in alto a sinistra (per esempio «Falò»).",
  "Tocca **{N:Enregistrer}**: l'effetto compare in **{N:Mes effets}**.",
  "Tocca **{N:Poser dans la scène}**: alla scena viene aggiunto un oggetto **{N:Particules}** che porta il tuo effetto. Spostalo dove vuoi.",
 ]),
 ('p', "**{N:Nouveau}** riparte da un effetto nuovo; **{N:Supprimer}** toglie dalla lista l'effetto scelto (bisogna toccare due volte, per evitare incidenti)."),
 ('p', "Più tardi, per cambiare un effetto già messo nella scena: tocca l'oggetto nella scena poi, nell'Ispettore, la riga **{N:Effet}** ti permette di sceglierne un altro e **{N:Régler cet effet...}** riapre lo strumento su quell'effetto. Dopo **{N:Enregistrer}**, l'oggetto nella scena prende le nuove regolazioni."),

 ('h2', "7. Lanciare un effetto con i nodi", 'noeuds'),
 ('p', "Un oggetto messo nella scena mostra il suo effetto tutto il tempo. Per un effetto che arriva **in un momento preciso**, usa due nodi. I tuoi effetti sono proposti nella loro lista, accanto a quelli di YopNext."),
 ('ul', [
  "**{N:Particules}**: accende un effetto che dura su un oggetto (una torcia che prende fuoco, il motore di un razzo).",
  "**{N:Salve de particules}**: lancia una sola raffica nel punto in cui si trova l'oggetto (un'esplosione, delle stelle quando si raccoglie una moneta).",
 ]),
 ('p', "Esempio: delle stelle quando l'eroe raccoglie una moneta."),
 ('ol', [
  "Nello strumento, scegli il modello {N:Étoiles}, regolalo, dagli un nome e tocca **{N:Enregistrer}**.",
  "Apri i nodi della moneta.",
  "Dopo l'evento che scatta quando l'eroe tocca la moneta, aggiungi il nodo **{N:Salve de particules}**.",
  "Nelle regolazioni del nodo, scegli il tuo effetto nella lista.",
 ]),
 ('tip', "Un effetto in una sola raffica ({N:Explosion}, {N:Confettis}, {N:Poussière}, {N:Étoiles}) va con **{N:Salve de particules}**. Un effetto che dura ({N:Feu}, {N:Neige}, {N:Pluie}…) va con l'oggetto o con il nodo **{N:Particules}**."),

 ('h2', "8. E in 3D?", 'trois-d'),
 ('p', "È **lo stesso strumento**. Quando la tua scena è in 3D, l'anteprima è in 3D: fai scorrere il dito su di essa per **girare intorno all'effetto**."),
 ('img', 'particules_4.jpg', "Lo stesso strumento in una scena 3D: giri intorno all'effetto con il dito"),
 ('p', "Nella pagina **{N:Mouvement}** si aggiungono due regolazioni:"),
 ('ul', [
  "**{N:Avant / arrière}**: le particelle partono anche in avanti o all'indietro, non più solo di lato e verso l'alto.",
  "La forma della zona di partenza: **{N:Zone de départ : un disque au sol}** (per pioggia o neve che cade su un terreno) o **{N:Zone de départ : une boule}** (per un'esplosione).",
 ]),
 ('p', "Un effetto salvato funziona **nei due mondi**: puoi metterlo in una scena 2D come in una scena 3D."),

 ('h2', "Qualche consiglio", 'conseils'),
 ('ul', [
  "**Resta leggero.** Su un telefono piccolo, troppe particelle insieme rallentano il gioco. Abbassa prima la **{N:Quantité}**, poi la **{N:Durée de vie}**: spesso la differenza non si vede.",
  "**Un bel fuoco**: {N:Lumineux} attivato, giallo all'inizio, rosso alla fine, grande all'inizio, piccolo alla fine.",
  "**Un bel fumo**: {N:Lumineux} disattivato, grigio, piccolo all'inizio, grande alla fine, poca opacità.",
  "**Pioggia e neve**: una {N:Zone de départ} grande, una direzione verso il basso, e metti l'effetto sopra lo schermo.",
  "**↶** e **↷** tornano indietro o rifanno, tutte le volte che serve (dalla versione di prova 259).",
 ]),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "I tuoi effetti possono anche abbellire una storia: leggi [La modalità Novel](guide:novel). E per dare vita a un personaggio, [Ritratto animato](guide:portrait)."),
]
