"""Guide « Animer un modèle 3D » (YopNext), langue : it. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Animare un modello 3D in YopNext"
MENU = "Animazione 3D"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "Aprire un forziere, far salutare un robot, muovere le braccia di un personaggio: lo strumento Animazione 3D di YopNext anima un modello 3D con il dito, senza installare altro."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, a partire dalla versione di prova 267. Le schermate sono in francese."
PIED = "YopNext · Animazione 3D"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "Un modello 3D arriva spesso immobile. Con lo strumento **{N:Animation 3D}** gli dai un movimento direttamente in YopNext. Ci sono 3 modi:"),
 ('ul', [
  "**{N:Pièces}**: muovere una parte del modello, come il coperchio di un forziere, una porta o una ruota.",
  "**{N:Squelette}**: piegare le braccia, le gambe o la testa di un personaggio che ha già le ossa.",
  "**{N:Prêter une animation}**: copiare il movimento di un personaggio su un altro.",
 ]),

 ('h2', "Aprire lo strumento", 'ouvrir'),
 ('ol', [
  "Tocca **{N:Outils}** in alto sullo schermo, poi **{N:Animation 3D...}**.",
  "Nella finestra **{N:Choisir un modèle}**, tocca l'immagine del modello da animare.",
  "Scegli la scheda **{N:Pièces}** o **{N:Squelette}**.",
 ]),
 ('img', 'menus/{langue}/outils.png', "{N:Animation 3D...} è nel menu {N:Outils}"),
 ('img', 'anim3d_2.jpg', "Tutti i modelli 3D del progetto, con la loro immagine"),
 ('tip', "L'elenco è vuoto? Importa prima un modello negli Assets. I formati accettati sono in [L'essenziale](guide:essentiel)."),

 ('h2', "La schermata dello strumento", 'ecran'),
 ('img', 'anim3d_3.jpg', "A sinistra i pezzi, al centro il modello, a destra le impostazioni, in basso il tempo"),
 ('ul', [
  "**A sinistra**: l'elenco dei pezzi o delle ossa. Puoi anche toccare il pezzo sul modello. Una pallina gialla mostra quello scelto.",
  "**Al centro**: trascina il dito per girare intorno al modello.",
  "**A destra**: i cursori del pezzo. La pagina **{N:Tourner}** lo inclina o lo ruota, la pagina **{N:Déplacer, taille}** lo sposta, lo ingrandisce o lo rimpicciolisce.",
  "**In basso**: i fotogrammi chiave. Un fotogramma chiave è una posa in un momento preciso. YopNext calcola da solo il movimento tra due pose.",
 ]),

 ('h2', "Esempio: un forziere che si apre", 'coffre'),
 ('ol', [
  "Apri il modello del forziere e tocca **{N:Nouvelle}**: hai 3 fotogrammi chiave, a 0, 0,5 e 1 secondo.",
  "Tocca l'ultimo (1), poi **{N:− Image clé}**. Ne restano 2: chiuso, poi aperto.",
  "Tocca il fotogramma chiave 0,5, poi il coperchio nell'elenco a sinistra.",
  "Trascina il cursore **{N:Pencher en avant / en arrière}** finché il coperchio è aperto.",
  "Togli la spunta a **{N:En boucle}**: il forziere si aprirà una volta e resterà aperto.",
  "Tocca **{N:Lecture}** per guardare, poi **{N:Enregistrer}**.",
 ]),
 ('img', 'anim3d_5.jpg', "Il coperchio è inclinato all'indietro nel 2º fotogramma chiave e {N:En boucle} è senza spunta"),
 ('tip', "Per vedere subito il risultato, apri il progetto online «Prova animazione 3D» (pagina **{N:Exemples}**): tocca il forziere e si apre. Il robot ti saluta."),

 ('h2', "Regolare il tempo", 'temps'),
 ('ul', [
  "Ogni fotogramma chiave mostra il suo momento, in secondi. **Trascinalo** per andare più veloce o più lento. Il primo resta a 0.",
  "Trascina l'**ultimo** verso destra per allungare l'animazione.",
  "**{N:+ Image clé}** aggiunge una posa, **{N:− Image clé}** toglie quella scelta.",
  "La linea gialla mostra a che punto è la riproduzione.",
  "Un errore? Le frecce **↶** e **↷** annullano e ripristinano.",
 ]),

 ('h2', "Muovere un personaggio con il suo scheletro", 'squelette'),
 ('img', 'anim3d_4.jpg', "In {N:Squelette}, l'elenco mostra le ossa del personaggio"),
 ('ol', [
  "Nella scheda **{N:Squelette}**, scegli un fotogramma chiave, poi un osso, per esempio la parte alta del braccio.",
  "Regola i cursori a destra. Tutto ciò che è attaccato a quell'osso lo segue: la mano segue il braccio.",
  "**{N:Copier la pose de l'autre côté}** fa la stessa cosa con l'altro braccio o l'altra gamba.",
 ]),

 ('h2', "Prestare un'animazione", 'preter'),
 ('p', "Prestare vuol dire **copiare un movimento da un personaggio a un altro**. Per esempio, lo scheletro sa alzare le braccia per la gioia e il cavaliere non sa fare niente. Presti quel movimento al cavaliere: ora lo sa fare anche lui, e lo scheletro non perde nulla. Prova con il progetto online «Prova animazione 3D»:"),
 ('ol', [
  "In **{N:Animation 3D...}**, tocca il **cavaliere**: è lui che deve imparare.",
  "Tocca la scheda **{N:Prêter une animation}**.",
  "In **{N:Autre modèle}**, scegli lo **scheletro**: è lui che sa già farlo.",
  "In **{N:Ses animations}**, tocca **Cheer** («esultare»).",
  "Tocca **{N:Prêter à ce modèle}**, poi **{N:Lecture}**: il cavaliere si muove.",
  "Tocca **{N:Enregistrer}** e avvia il gioco: si muove anche nel gioco.",
 ]),
 ('img', 'anim3d_6.jpg', "A destra: è scelto lo scheletro, poi la sua animazione «Cheer»"),
 ('img', 'anim3d_7.jpg', "Il cavaliere ora fa il gesto dello scheletro"),
 ('att', "I due personaggi devono avere gli **stessi nomi delle ossa**. Spesso è così quando vengono dallo stesso pacchetto. Un'animazione prestata si può rinominare, accorciare, allungare o eliminare, ma non ritoccare posa per posa."),

 ('h2', "Nel gioco", 'jeu'),
 ('p', "Se l'animazione si chiama «idle», «walk», «run» o «jump», il gioco la riproduce da solo al momento giusto. Se è l'unica animazione del modello, parte dall'inizio."),
 ('p', "**Aprire il forziere quando lo si tocca**: **{N:Au démarrage}** → **{N:Vitesse de l'animation}** a 0, e il forziere aspetta. Poi **{N:Au clic sur un objet}** → **{N:Vitesse de l'animation}** a 1, e si apre."),
 ('p', "Per avviare un'animazione precisa tra diverse, usa il nodo **{N:Jouer l'animation nommée}** e scrivi il suo nome."),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**La scheda {N:Squelette} è vuota**: questo modello non ha ossa. Lo strumento non ne crea: usa **{N:Pièces}**.",
  "**C'è un solo pezzo**: il modello è un blocco unico, il suo coperchio o la sua porta non può muoversi da solo.",
  "**Il forziere si richiude di continuo**: togli la spunta a **{N:En boucle}**.",
  "**L'animazione non si può prestare**: le ossa dei due modelli non hanno gli stessi nomi.",
  "**È stretto su un telefono**: giralo in orizzontale.",
 ]),

 ('h2', "Per approfondire", 'plus'),
 ('p', "Per animare un personaggio in 2D, leggi [Animazione](guide:animation). Per regolare un oggetto 3D nella scena, leggi [Impostazioni di un oggetto](guide:objet)."),
]
