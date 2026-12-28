"""Guide « Le mode Novel » (YopD), italiano (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "La modalità Novel: una storia fatta di carte"
MENU = "La modalità Novel"
SOUS_TITRE = "Presentazione · con schermate"
DESCRIPTION = "In YopD, costruisci una visual novel come un fumetto: ogni carta è una vera scena, colleghi le carte, scegli quando passare alla successiva e aggiungi nodi solo se ne hai voglia."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopD. Le schermate vengono dalla versione di prova 206, in francese. Questa pagina crescerà poco a poco."
PIED = "YopD · la modalità Novel"
BLOCS = [
 ('h2', "Una storia che si costruisce come un fumetto", 'idee'),
 ('p', "In modalità **{N:Novel}**, la tua storia è una **mappa**: ogni carta è una scena, e delle frecce le collegano. Vedi tutta la storia con un colpo d'occhio, con i suoi percorsi e i suoi finali."),
 ('p', "Ogni carta è una **vera scena di YopD**: sfondo, personaggi, dialogo… e tutto quello che il motore sa fare. Una storia completa, con scelte e più finali, si crea **senza nemmeno un nodo**. I nodi sono un di più, per rendere una scena ancora più viva."),

 ('h2', "1. Creare un progetto Novel", 'creer'),
 ('ol', [
  "Nella pagina iniziale di YopD, tocca **{N:+ Créer un projet...}**.",
  "Scrivi il **{N:Nom du jeu}**.",
  "Sotto **{N:Première scène}**, scegli **{N:Novel}**.",
  "Scegli lo schermo: **{N:Paysage (couché)}** o **{N:Portrait (debout)}**.",
  "Tocca **{N:Créer}**.",
 ]),
 ('img', 'novel_1.jpg', "La finestra {N:Nouveau projet}, con {N:Novel} selezionato"),
 ('tip', "YopD prepara per te una **{N:Écran titre}** (la scena {N:Départ}) e il **{N:Menu du joueur}** (salvataggi, cronologia, lettura automatica…). Sono scene normali: modificale come vuoi."),

 ('h2', "2. La mappa della storia", 'carte'),
 ('p', "Il pulsante **{N:Histoire}**, in alto, apre la mappa. Ogni carta mostra un'immagine della sua scena."),
 ('img', 'novel_2.jpg', "La mappa: {N:Écran titre}, poi «La rencontre» (l'incontro), poi «Lina et Tom» (Lina e Tom), che porta a due scene"),
 ('ul', [
  "**Tocca** una carta per sceglierla; **toccala di nuovo** per aprirla.",
  "**Trascina** una carta per spostarla; trascina lo sfondo per muoverti nella mappa.",
  "Il pannello **{N:Scènes}**, a sinistra: {N:+ Nouvelle}, {N:Ouvrir}, {N:Dupliquer}, {N:Renommer}, {N:Départ} (la scena da cui parte il gioco), {N:Dupliquer sans les textes} (la copia conserva lo sfondo, i personaggi e le frecce, ma non le battute) e {N:Supprimer}.",
  "Il **{N:Menu du joueur}** sta a parte (etichetta «HUD»): si vede sopra tutta la storia, non va collegato.",
 ]),

 ('h2', "3. Collegare le carte", 'relier'),
 ('ol', [
  "Trascina la piccola freccia **▶**, a destra di una carta, fino a un'altra carta: le due scene sono collegate.",
  "Lascia la freccia in un punto vuoto: YopD crea una **nuova scena**, già collegata.",
  "Due frecce che partono dalla stessa carta fanno una **scelta**: i fili diventano arancioni.",
 ]),

 ('h2', "4. Dentro una carta: una vera scena", 'scene'),
 ('p', "Apri una carta: è una scena di YopD, con il suo sfondo e i suoi personaggi. Una barra in basso raccoglie tutto quello che serve per raccontare:"),
 ('img', 'novel_4.jpg', "La scena «Dans la maison» (Nella casa) e la barra in basso"),
 ('ul', [
  "**{N:Personnages}**: chi c'è nella scena.",
  "**{N:Dialogue}**: le battute, in una tabella (chi parla, il testo, al tocco o dopo qualche secondo).",
  "**{N:Suite de la scène|Suite}**: quando e verso quale scena continua la storia (vedi più sotto).",
  "**{N:Ambiance}**, **{N:Style}**: l'atmosfera della scena e l'aspetto dei testi.",
  "**{N:Chrono}**: un tempo limite per rispondere.",
  "**{N:Champ de texte}**: il giocatore scrive qualcosa (il suo nome, un codice…).",
  "**{N:Langues}**: la storia in più lingue.",
 ]),

 ('h2', "5. La finestra Seguito: quando passare alla scena successiva", 'suite'),
 ('p', "Ogni freccia della mappa appare qui, con il nome della scena a cui porta. Per ognuna, **{N:quand :}** dice che cosa la fa partire:"),
 ('img', 'novel_5.jpg', "I 5 modi di passare alla scena successiva"),
 ('ul', [
  "**{N:fin du dialogue}**: la storia continua appena letta l'ultima battuta.",
  "**{N:une réponse}**: appare un pulsante, con il testo che scrivi tu (qui «Je vais vous aider !», Vi aiuterò!).",
  "**{N:un chrono}**: la storia continua dopo qualche secondo.",
  "**{N:un toucher}**: il giocatore tocca un oggetto della scena (una porta, una chiave…).",
  "**{N:une variable}**: la storia continua se una variabile ha il valore giusto (il codice corretto, abbastanza cuori…).",
 ]),
 ('p', "Sotto una risposta, **{N:donne :}** cambia una variabile quando il giocatore la sceglie: per esempio «amitie» (amicizia) {N:ajoute} 1. È così che si contano i cuori dell'amicizia."),
 ('img', 'novel_3.jpg', "Due risposte: la prima dà +1 a «amitie»"),
 ('ul', [
  "**{N:Choisir sur l'image}**: metti i pulsanti delle risposte dove vuoi sull'immagine.",
  "**{N:Voir la carte}**: torna alla mappa della storia.",
  "**{N:+ Lancer mon nœud}**: invece di andare a una scena, la freccia avvia uno dei tuoi nodi (per esempio una piccola animazione prima di proseguire).",
 ]),
 ('tip', "Tutto questo funziona **senza nodi**: YopD legge le frecce da solo. Un'intera storia, con le sue scelte, i suoi timer e più finali, si costruisce con la mappa e la finestra {N:Suite de la scène|Suite}."),

 ('h2', "6. I nodi, per andare oltre (se vuoi)", 'noeuds'),
 ('p', "Dato che ogni carta è una vera scena, puoi aprire la sua pagina **{N:Nœuds}** e aggiungere tutto quello che YopD sa fare. Qualche idea:"),
 ('ul', [
  "**Un video**: metti un oggetto {N:Vidéo} nella scena, poi il nodo {N:Jouer la vidéo} (un'introduzione, un ricordo, un televisore…).",
  "**Animazioni**: un personaggio che saltella, una porta che si apre, con {N:Jouer une animation}.",
  "**Un minigioco**: una scena può essere un vero piccolo gioco 2D. Vedi [Un minigioco nella tua storia](guide:novel#mini-jeu).",
  "**I nodi del Novel**: {N:Quand le dialogue est fini}, {N:Lancer le dialogue}, {N:Aller à la ligne du dialogue}, {N:Poser un choix}…",
 ]),
 ('p', "Largo all'immaginazione: la mappa racconta la storia, i nodi le danno vita."),

 ('h2', "7. Un minigioco nella tua storia", 'mini-jeu'),
 ('p', "Un minigioco è una scena come le altre: sulla mappa, tocca **{N:+ Nouvelle}** e costruisci lì il tuo gioco. Poi scegli come entra nella storia:"),
 ('ul', [
  "**Al posto dell'immagine** (il più semplice): collega la scena precedente al minigioco con una freccia, come qualsiasi scheda.",
  "**Sopra l'immagine**: nella scena della storia, il nodo {N:Quand le dialogue est fini}, poi {N:Ouvrir le HUD} con la scena del minigioco. Lo sfondo resta dietro.",
  "**Dentro la scena**: allo stesso modo, con {N:Placer une scène} al posto di {N:Ouvrir le HUD}. I suoi oggetti si aggiungono alla tua scena, come un prefab (il pulsante {N:→ Prefab} non esiste in un progetto Novel).",
 ]),
 ('img', 'novel_6.jpg', "Il minigioco aperto sopra l'immagine della storia"),
 ('img', 'novel/{langue}/lancer.png', "Nella scena della storia"),
 ('p', "**Per tornare alla storia**, decide il minigioco. Quando il giocatore ha vinto, usa {N:Aller à la scène} e scegli il seguito. Le variabili conservano il loro valore: un punteggio o una scelta conta ancora dopo."),
 ('img', 'novel/{langue}/gagner.png', "Nel minigioco: il giocatore tocca l'orso e la storia continua"),
 ('att', "Può essere aperto un solo HUD. Se il tuo minigioco è un HUD, riapri il **{N:Menu du joueur}** subito prima di {N:Aller à la scène}, come nell'immagine. Altrimenti il minigioco ricomincia nella scena successiva."),
 ('att', "Con {N:Ouvrir le HUD} o {N:Placer une scène}, YopD non mostra il suo joystick. Aggiungi un **{N:Joystick}** e un **{N:Bouton d'action}** nella scena del minigioco."),
 ('att', "La freccia «{N:une variable}» viene controllata una sola volta, alla fine del dialogo. Non fa uscire da un minigioco: usa {N:Aller à la scène}."),
 ('p', "**E in 3D?** Le schede di un progetto Novel sono in 2D. Per unire una storia e un gioco in 3D, crea un progetto 2D o 3D: accetta i due tipi di scene. Racconta la tua storia con i nodi {N:Dire} e {N:Poser un choix}, senza la mappa."),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "Per vedere una storia completa, apri la scheda **{N:Exemples}** della pagina iniziale di YopD e scarica «Dov'è Pompon?»: timer, chiave nascosta, forziere con codice, nome del giocatore e 4 finali."),
 ('p', "Vuoi un nodo tutto tuo? Leggi [Creare un nodo con uno script](guide:noeud-script)."),
]
