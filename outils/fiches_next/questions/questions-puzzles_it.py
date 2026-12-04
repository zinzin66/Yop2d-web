T = {
 "titre_page": "Domande su puzzle, carte e giochi a turni | Yop2D Next",
 "description": "Allinea 3, memory, giochi di carte, collega i punti, tirare un dado, giochi a turni, il computer che gioca, nebbia di guerra, caselle esagonali: i nodi di Yop2D Next.",
 "h1": "Domande su puzzle, carte e giochi a turni",
 "carte": ["Puzzle, carte e giochi a turni", "Allinea 3, memory, carte, dadi, strategia…"],
 "blocs": [
  ["p", "Yop2D Next ha dei nodi già pronti per i giochi di puzzle, i giochi di carte e i giochi di strategia. I nomi in **grassetto** sono quelli che vedi sullo schermo."],
  ["tip", "Una parola che non capisci? Guarda [Le parole di Yop2D](guide:glossaire)."],
  ["h2", "Come faccio un gioco « allinea 3 » (come Candy Crush)?", "aligner-3"],
  ["bloc", [["ol", [
   "Metti un oggetto che fa da tabellone (un **{N:Carré}** per esempio), e qualche oggetto modello: i pezzi (almeno 3, uno per colore), fuori dallo schermo.",
   "**{N:Au démarrage}** → **{N:Remplir la grille}**: Oggetto = il tabellone, il numero di colonne e di righe, e i nomi dei pezzi separati da virgole. All'inizio non c'è mai un allineamento.",
   "**{N:Doigt appuyé}** → **{N:Jouer sur la grille (aligner 3)}** (Oggetto = il tabellone). Il giocatore scambia due pezzi vicini; i pezzi allineati spariscono, gli altri cadono giù.",
   "Un'uscita parte per ogni pezzo allineato (per aggiungere punti), un'altra quando la mossa è finita (per contare le mosse). Un pulsante « Mescola »: **{N:Mélanger la grille}**."]]]],
  ["tip", "Per vedere un gioco completo: **{N:Accueil}** → **{N:Exemples de jeux}** → « Candy match »."],
  ["h2", "Come faccio un gioco di memory (trovare le coppie)?", "memory"],
  ["bloc", [["ul", [
   "Ogni carta = un'immagine (la sua faccia) con il tag « carte ». Mettici sopra un'immagine del suo dorso, con il tag « dos », e scegli la carta come suo **{N:Objet Parent}** (Ispettore, parte **{N:Pour les nœuds (tag, parent)}**).",
   "**{N:Au démarrage}** → **{N:Mélanger les places}** su « # carte »: le carte cambiano posto, i loro dorsi le seguono.",
   "**{N:Au clic sur un objet}** su « # dos » → **{N:Visibilité}** (l'oggetto coinvolto, no): la carta si gira. Poi delle variabili ricordano la prima carta per confrontarla con la seconda.",
   "Il modo più facile: apri l'esempio già pronto **{N:Accueil}** → **{N:Exemples de jeux}** → « Memory cards » e guarda il suo **{N:Blueprint}**."]]]],
  ["h2", "Come faccio un gioco di carte (poker, pescare carte, scegliere carte)?", "jeu-cartes"],
  ["bloc", [["ul", [
   "Ogni carta = un'immagine con il tag del mazzo (« paquet »). Dalle il suo **valore** (da 2 a 14, l'Asso vale 14) e il suo **seme** (un numero per seme) con **{N:Modifier une statistique}**.",
   "**{N:Piocher des cartes}** riempie la mano del giocatore fino al numero che vuoi e mette le carte in fila.",
   "**{N:Ranger les cartes}** rimette in ordine la mano; le carte scelte (tag « choisie ») sono un po' più in alto.",
   "**{N:Combinaison de cartes (poker)}** guarda le carte scelte ed esce dall'uscita giusta: coppia, tris, scala, colore, full…",
   "Esempio completo: **{N:Exemples de jeux}** → « Assi e jolly »."]]]],
  ["h2", "Come faccio un gioco « collega i punti »?", "relier-points"],
  ["bloc", [["ol", [
   "Metti un oggetto che fa da griglia (un **{N:Carré}**), e dei punti sopra: forme **{N:Rond}** con il tag « point ». Due punti dello **stesso colore** fanno una coppia.",
   "**{N:Doigt appuyé}** → **{N:Relier les points}**: Oggetto = la griglia, il numero di colonne e di righe.",
   "Il giocatore tira un filo da un punto al suo gemello, casella per casella. Un'uscita parte per ogni coppia collegata, un'altra quando tutto è collegato (livello successivo!)."]]]],
  ["tip", "Esempio completo: **{N:Exemples de jeux}** → « Collega i punti »."],
  ["h2", "Come tiro un dado?", "lancer-de"],
  ["bloc", [["ol", [
   "Crea una variabile « dice » (**{N:Nouvelle variable}**).",
   "Un pulsante « Tira »: **{N:Au clic sur un objet}** → **{N:Modifier une variable}** « dice » = `=random(1, 6)`: un numero da 1 a 6, 6 compreso.",
   "**{N:Modifier un texte}** = `=dice` per mostrare il risultato.",
   "Per spostare una pedina di quel numero di caselle: **{N:Répéter}** (numero di volte `=dice`) → ogni volta → **{N:Déplacer le pion d'une case}**."]]]],
  ["tip", "Un modello già pronto: **{N:Accueil}** → **{N:Comment faire ?}** → « Se / Altrimenti: tira un dado »."],
  ["h2", "Come faccio un gioco a turni (strategia)?", "tour-par-tour"],
  ["bloc", [["ol", [
   "Metti un **{N:Décor en tuiles}** (la mappa) e le tue unità: tag « joueur » per le tue, « ennemi » per le altre.",
   "**{N:Au démarrage}** → **{N:Donner une fiche d'unité}** per ogni unità (vita, attacco, movimento…), poi **{N:Passer au tour suivant}** (squadre « joueur,ennemi »).",
   "Quando tocchi un'unità: **{N:Si c'est le tour de…}** « joueur » → **{N:Sélectionner l'objet}** → **{N:Montrer les cases accessibles}**.",
   "Quando tocchi la mappa: **{N:Si la case est accessible}** → **{N:Aller à la case (chemin)}**. Poi **{N:Attaquer}**, **{N:Marquer comme ayant joué}**, e **{N:Passer au tour suivant}**.",
   "All'inizio di ogni turno, l'**{N:Quand un événement est appelé}** « tour_joueur » o « tour_ennemi » parte da solo: è lì che fai giocare ogni squadra."]]]],
  ["tip", "Tutti questi nodi sono nella categoria **{N:Tour par tour (stratégie)}**. Esempio passo passo: **{N:Exemples de jeux}** → « Tactics tutorial »."],
  ["h2", "Come faccio giocare il computer in un gioco a turni?", "ordinateur-joue"],
  ["bloc", [["ul", [
   "Nell'**{N:Quand un événement est appelé}** « tour_ennemi »: **{N:Jouer comme un ordinateur (IA)}** sull'unità nemica, con i tag dei nemici da colpire (« joueur »).",
   "L'unità sceglie da sola la casella migliore e ci va. Scegli il suo stile: aggressivo, prudente o difensivo.",
   "Quando è arrivata, il bersaglio scelto diventa l'oggetto coinvolto: collega **{N:Attaquer}** (l'unità attacca l'oggetto coinvolto), poi **{N:Passer au tour suivant}**.",
   "L'unità ha bisogno di una scheda (**{N:Donner une fiche d'unité}**): il computer usa il suo movimento e la sua gittata."]]]],
  ["h2", "Come faccio una nebbia di guerra?", "brouillard"],
  ["bloc", [["ul", [
   "**{N:Mettre à jour le brouillard de guerre}**: le caselle che la tua squadra non vede diventano scure, e i nemici nascosti spariscono.",
   "Scrivi il tag della tua squadra (« joueur ») e il tag dei nemici da nascondere (« ennemi »). Ogni unità vede 3 caselle intorno a sé (puoi cambiarlo).",
   "Rilancia questo nodo all'inizio di ogni turno e dopo ogni movimento.",
   "**{N:Enlever le brouillard de guerre}** mostra tutta la mappa (alla fine della partita, per esempio)."]]]],
  ["h2", "Come do delle statistiche alle unità (attacco, difesa, munizioni)?", "statistiques"],
  ["bloc", [["ul", [
   "**{N:Donner une fiche d'unité}** (sotto **{N:Au démarrage}**): vita, attacco, difesa, movimento e gittata. Puoi leggerle dappertutto, per esempio `=archer.attaque`.",
   "Una statistica tutta tua (munizioni, mana, armatura…): **{N:Modifier une statistique}** la aumenta, la diminuisce o la imposta. Si crea da sola.",
   "Per controllarla: **{N:Si la statistique…}** (per esempio « munizioni maggiori di 0 » prima di sparare).",
   "**{N:Attaquer}** usa queste schede da solo: danni = l'attacco di chi attacca meno la difesa del bersaglio."]]]],
  ["h2", "Come faccio caselle esagonali o isometriche (a rombo)?", "hexagones"],
  ["bloc", [["ul", [
   "Con un **{N:Décor en tuiles}**: toccalo, poi nell'Ispettore **{N:Configurer les tuiles}** → **{N:Forme des cases}**: **{N:Carrées}**, **{N:Hexagones (plat en haut)}**, **{N:Hexagones (pointe en haut)}** o **{N:Losanges (vue iso)}**.",
   "Senza sfondo a tessere: **{N:Au démarrage}** → **{N:Forme de la grille (hexagones, isométrique)}**, e metti tu le immagini delle tue caselle.",
   "Poi tutti i nodi della griglia seguono la forma scelta: **{N:Montrer les cases accessibles}**, **{N:Aller à la case (chemin)}**, **{N:Déplacer le pion d'une case}**, **{N:Placer sur une case (colonne, ligne)}**…"]]]],
  ["tip", "Non trovi un nodo? Nel **{N:Blueprint}**, guarda le categorie **{N:Puzzles et cartes}** e **{N:Tour par tour (stratégie)}**, oppure leggi [Il mio gioco non funziona](guide:depannage)."]
 ]
}
