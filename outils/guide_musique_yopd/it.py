"""Guide « Créer une musique » (YopNext), en italien (mêmes blocs que fr.py)."""
TITRE = "Creare una musica per il tuo gioco"
MENU = "Musica"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "In YopNext, lo strumento Musica crea la musica del tuo gioco senza conoscere il solfeggio: metti dei blocchi già pronti, scegli tra 34 strumenti musicali, oppure lasci che YopNext inventi una musica."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, dalla versione di prova 243. Le schermate sono in francese."
PIED = "YopNext · lo strumento Musica"
BLOCS = [
 ('h2', "Che cosa faremo", 'but'),
 ('p', "Lo strumento **Musica** crea la musica del tuo gioco, **senza conoscere il solfeggio**. Una musica è fatta di **blocchi** già pronti (una melodia, degli accordi, un basso, un ritmo) messi uno accanto all'altro, come mattoncini. Ogni riga è suonata da uno **strumento musicale**."),
 ('tip', "Hai fretta? Tocca **{N:Inventer...}**, scegli un'atmosfera, poi **{N:Créer le son}**: la tua musica è pronta in tre tocchi."),

 ('h2', "1. Aprire lo strumento", 'ouvrir'),
 ('p', "In un progetto aperto, tocca **{N:Outils}**, poi **{N:Musique...}**."),
 ('img', 'menus/{langue}/outils.png', "Il menu {N:Outils}: {N:Musique...} è nel gruppo {N:Effets et sons}"),
 ('p', "Puoi anche passare dagli **{N:Assets}**: cartella **{N:Musiques}**, pulsante **{N:Créer}**. Per ritoccare una musica già fatta, sceglila in quella cartella e tocca **{N:Modifier}**."),

 ('h2', "2. La schermata dello strumento", 'ecran'),
 ('img', 'musique_2.jpg', "Una musica: a sinistra gli strumenti musicali, a destra i loro blocchi, battuta dopo battuta"),
 ('ul', [
  "**A sinistra**, gli **{N:Instruments}**: una riga per ogni strumento musicale. **{N:Muet}** lo fa tacere, **{N:Seul}** fa tacere tutti gli altri, il **cursore verde** regola il suo volume.",
  "**A destra**, la griglia: le colonne numerate sono le **battute** (il tempo che passa). Un rettangolo colorato è un **blocco**.",
  "**In alto**: il **nome** della musica, **{N:▶ Écouter}**, la **{N:Vitesse}**, il numero di battute (pulsanti **–** e **+**) e **{N:Boucle}** (la musica ricomincia dall'inizio, senza interruzioni).",
  "**↶** e **↷** tornano indietro o rifanno, tutte le volte che serve (dalla versione di prova 259).",
 ]),
 ('tip', "Con **due dita** sulla griglia, ti sposti e ingrandisci. Un dito che scorre sulla colonna degli strumenti musicali la fa scorrere."),

 ('h2', "3. Lasciare che YopNext inventi", 'inventer'),
 ('ol', [
  "Tocca **{N:Inventer...}**.",
  "Scegli un'atmosfera: **{N:Joyeux}**, **{N:Calme}**, **{N:Mystère}**, **{N:Donjon}**, **{N:Pirate}**…",
  "La musica parte subito. Tocca **di nuovo la stessa atmosfera** per avere un'altra idea.",
  "Quando ti piace, tocca **{N:Garder celle-ci}**.",
 ]),
 ('img', 'musique_3.jpg', "{N:Inventer une musique}: un'atmosfera, e YopNext sceglie i blocchi e gli strumenti musicali"),
 ('p', "Niente va perso: **↶** ti riporta la musica di prima."),

 ('h2', "4. Mettere un blocco", 'bloc'),
 ('ol', [
  "Tocca una **casella vuota** della griglia, sulla riga di uno strumento musicale.",
  "Scegli la famiglia: **{N:Mélodies}**, **{N:Accords}** o **{N:Lignes de basse}** (per una batteria: **{N:Rythmes}**).",
  "Il piccolo pulsante **▶** ti fa ascoltare un blocco. Tocca il suo nome per metterlo.",
 ]),
 ('img', 'musique_4.jpg', "{N:Poser un bloc}: ▶ per ascoltare, il nome per metterlo; le atmosfere filtrano l'elenco"),
 ('p', "Tocca un blocco già messo per regolarlo: **{N:Modifier les notes}**, **{N:Répéter à la suite}**, oppure toglierlo. Per **spostarlo**, trascinalo."),
 ('img', 'musique_9.jpg', "Un blocco scelto (cornice bianca): le sue regolazioni appaiono in basso"),
 ('tip', "Una musica piacevole ha spesso quattro righe: una melodia, degli accordi, un basso e un ritmo, nella **stessa atmosfera**."),

 ('h2', "5. Cambiare strumento musicale", 'instrument'),
 ('ol', [
  "Tocca il **nome di uno strumento musicale**, a sinistra.",
  "Tocca **▶** per ascoltarlo, poi il suo nome per sceglierlo.",
 ]),
 ('img', 'musique_5.jpg', "{N:Changer d'instrument}: 34 strumenti musicali ordinati per famiglie"),
 ('p', "Sette strumenti musicali ci sono **sempre** ({N:Synthé}, {N:Nappe}, {N:Basse synthé}, {N:Boîte à rythmes}…). I **27 strumenti veri** (pianoforte, chitarre, violino, flauti, batteria…) sono in un piccolo modulo: tocca **{N:Télécharger}** una volta sola, con Internet."),
 ('p', "Per una riga in più: **{N:+ Instrument}**, in fondo alla colonna. Per toglierne una: tocca il suo nome, poi **{N:Enlever cette piste}**."),

 ('h2', "6. Disegnare le tue note", 'notes'),
 ('p', "Nella finestra {N:Poser un bloc}, tocca **{N:Dessiner mes notes}** (oppure **{N:Modifier les notes}** su un blocco già messo)."),
 ('img', 'musique_6.jpg', "Le note di un blocco: più un trattino è in alto, più la nota è acuta; più è lungo, più la nota dura"),
 ('ul', [
  "**Tocca** una casella per mettere una nota. **Trascina verso destra** per allungarla. **Toccala di nuovo** per toglierla.",
  "**{N:Faciles}** tiene solo le note che suonano sempre bene insieme: l'ideale per cominciare. **{N:Blanches}** mostra i tasti bianchi del pianoforte, **{N:Toutes (musique)|Toutes}** mostra tutto.",
  "**{N:Une idée ?}** scrive una piccola melodia al posto tuo.",
  "**{N:Défiler}**: il dito sposta la griglia invece di disegnare. Toccalo di nuovo per tornare a disegnare.",
  "**{N:Vider}** cancella tutte le note del blocco.",
 ]),
 ('att', "Un blocco messo più volte nella musica cambia **dappertutto** quando modifichi le sue note. YopNext ti propone allora **{N:Seulement celui-ci}**."),

 ('h2', "7. Creare il suono e sentirlo nel gioco", 'son'),
 ('ol', [
  "Tocca **{N:Créer le son}**: si apre una finestra con il nome, la durata e la dimensione della musica.",
  "Cambia il **nome** se vuoi, poi tocca **{N:Valider}**. YopNext scrive allora il file: pochi secondi.",
  "Tocca **{N:Musique de cette scène}**: la scena aperta suonerà questa musica.",
 ]),
 ('img', 'musique_10.jpg', "La finestra {N:Créer le son}: il nome, poi {N:Valider} o {N:Annuler}"),
 ('img', 'musique_7.jpg', "La musica è pronta: si trova negli {N:Assets}, cartella {N:Musiques}"),
 ('p', "Con i nodi, è **{N:Jouer une musique}**: per esempio **{N:Au démarrage}** → **{N:Jouer une musique}**."),
 ('tip', "Il gioco esportato porta con sé solo il suono: non ha bisogno né degli strumenti musicali né dello strumento Musica."),

 ('h2', "8. Una musica nuova, o riaprirne una", 'nouvelle'),
 ('img', 'musique_8.jpg', "Una musica nuova di zecca, dopo {N:Nouvelle (musique)|Nouvelle}"),
 ('ul', [
  "**{N:Nouvelle (musique)|Nouvelle}** riparte da una musica vuota. Quella di prima torna con ↶.",
  "**{N:Ouvrir...}** mostra le musiche del tuo progetto e dieci musiche **già pronte**, da ascoltare e poi trasformare.",
 ]),
 ('p', "Le musiche fatte con Yop2D o Yop2D Next (file `.musique.json`) si aprono anche con **{N:Ouvrir...}**."),
]
