T = {
 "titre_page": "Domande su nemici e combattimenti | Yop2D Next",
 "description": "Perdere una vita, saltare su un nemico, nemici che sparano, scappano o seguono un percorso, missili guidati, un boss, combattimento, tower defense: Yop2D Next.",
 "h1": "Domande su nemici e combattimenti",
 "carte": ["Nemici e combattimenti", "Perdere una vita, nemici che sparano, un boss, combattere, tower defense…"],
 "blocs": [
  ["p", "Risposte brevi alle domande su **nemici**, **spari** e **combattimenti** in Yop2D Next. I nomi in **grassetto** sono quelli che vedi sullo schermo."],
  ["tip", "Una parola che non capisci? Guarda [Le parole di Yop2D](guide:glossaire)."],
  ["h2", "Come perdo una vita quando un nemico tocca l'eroe?", "perdre-vie-ennemi"],
  ["bloc", [["ul", [
   "Crea una variabile del gioco **lives** (pulsante **{N:Nouvelle variable}**, valore iniziale 3) e dai il tag **enemy** ai tuoi nemici (riga **{N:Tag (famille d'objets)}** nell'Ispettore).",
   "Nodi: **{N:Quand un objet touche un tag}** (Oggetto **hero**, Tag **enemy**) → **{N:Ajouter à une variable}** (**lives**, **-1**) → **{N:Clignoter}** (Oggetto **hero**, Durata **1500**).",
   "Questo evento parte una sola volta per ogni contatto: l'eroe perde una vita, non tutte, anche se resta attaccato al nemico.",
   "In 3D, un nemico che insegue l'eroe attacca da solo quando è vicino: usa l'evento **{N:Quand un ennemi attaque}**.",
   "La ricetta completa, con il testo delle vite e la fine del gioco: [Come avere 3 vite?](guide:faire-vies)."]]]],
  ["h2", "Come elimino un nemico saltandoci sopra?", "sauter-sur-ennemi"],
  ["bloc", [["ol", [
   "L'eroe ha il comportamento **{N:Personnage de plateforme}**. Il nemico ha il tag **enemy** (per esempio un nemico **{N:Patrouille (va-et-vient)}**).",
   "**{N:Quand un objet touche un tag}**: Oggetto **hero**, Tag **enemy**, **{N:Côté touché}** = « Il basso dell'oggetto (appoggiato su qualcosa) ». L'evento parte solo quando il basso dell'eroe tocca il nemico.",
   "Poi: **{N:Détruire un objet}** (Oggetto = **{N:L'objet impliqué (l'objet touché)}**, il nemico schiacciato) → **{N:Impulsion (saut)}** (Oggetto **hero**, Forza **-12**): l'eroe rimbalza.",
   "Per perdere una vita quando il nemico ti tocca di lato: altri due **{N:Quand un objet touche un tag}**, uno sul lato sinistro, uno sul lato destro. Non « Ovunque »: altrimenti anche saltargli sulla testa costerebbe una vita."]]]],
  ["h2", "Come faccio sparare un nemico da solo?", "ennemi-qui-tire"],
  ["bloc", [["ol", [
   "Il modello del colpo: un piccolo oggetto chiamato **enemy_shot**, con il tag **enemy_shot**. Mettilo fuori dallo schermo e togli la spunta a **{N:Visible en jeu}**: Yop2D ne fa una copia per ogni colpo.",
   "**{N:Au démarrage}** → **{N:Répéter}** (ogni **2** secondi, numero di volte **0** = senza fine).",
   "Uscita « Ogni volta » → **{N:Tirer un objet}**: Oggetto A **enemy**, **{N:Objet B}** **hero**, Nome del modello **enemy_shot**, **{N:Direction}** « Verso un oggetto (scelto in Oggetto B) ». Il colpo vola verso l'eroe.",
   "Quando il colpo tocca l'eroe: **{N:Quand un objet touche un tag}** (**hero**, **enemy_shot**) → **{N:Détruire un objet}** (l'oggetto coinvolto: il colpo) → **{N:Ajouter à une variable}** (**lives**, **-1**).",
   "Più nemici? In **{N:Tirer un objet}**, scegli Oggetto A « # enemy »: ogni oggetto con questo tag spara. Più dettagli: [Come sparare un proiettile?](guide:faire-tirer)."]]]],
  ["h2", "Come faccio un nemico che scappa?", "ennemi-qui-fuit"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Fuir un objet}**: Oggetto A = quello che scappa (una gallina), **{N:Objet B}** = l'eroe, Velocità **3**.",
   "Si allontana dall'eroe da solo, senza fine, e si ferma contro i muri.",
   "Perché non esca dallo schermo: **{N:Garder dans l'écran}**. Per fermarlo (è stato preso): **{N:Arrêter l'objet}**.",
   "Il contrario, un nemico che ti corre dietro: **{N:Poursuivre un objet}** (guarda [Un nemico che insegue l'eroe](guide:faire-poursuite))."]]]],
  ["h2", "Come faccio un nemico che trova la strada in un labirinto?", "ennemi-labyrinthe"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Aller vers un objet (chemin)}**: Oggetto A = il fantasma, **{N:Objet B}** = l'eroe. Una volta basta: la strada viene ricalcolata quando l'eroe si muove.",
   "Trova da solo la strada più corta, casella per casella, e gira intorno ai muri: gli oggetti **{N:Sol / mur}** e le **{N:Tuiles solides}** di uno scenario a tessere.",
   "L'uscita « Arrivato » parte quando tocca l'eroe. Diagonali = sì: si muove anche in diagonale. Per fermarlo: **{N:Arrêter le chemin}**.",
   "Per andare in un punto preciso (non verso un oggetto): **{N:Aller à un point (chemin)}**."]]]],
  ["h2", "Come faccio seguire un percorso a un nemico?", "ennemi-suit-chemin"],
  ["bloc", [["ol", [
   "Tocca **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un parcours}**. Dai un **{N:Nom du parcours}** (per esempio **road**).",
   "Con **{N:Poser des points}**, tocca la scena punto dopo punto, dall'inizio alla fine. ▶ **{N:Voir passer}** mostra il tragitto. Un punto con più uscite è un incrocio.",
   "Nel Blueprint: **{N:Au démarrage}** → **{N:Suivre le parcours}** (Oggetto = il nemico, percorso **road**, velocità **150**). Viene messo all'inizio, poi va da un punto all'altro.",
   "L'uscita « Arrivato alla fine » parte alla fine del percorso. Per fermarlo prima: **{N:Arrêter le parcours}**. In 3D: **{N:Suivre un parcours (3D)}**.",
   "Basta un semplice avanti e indietro? Guarda [Un nemico che va avanti e indietro](guide:faire-patrouille)."]]]],
  ["h2", "Come faccio un missile che segue il suo bersaglio?", "missile-guide"],
  ["bloc", [["ul", [
   "Il modello: un oggetto nascosto chiamato **missile**, fuori dallo schermo, con l'immagine girata verso **destra**. Dagli il tag **missile**.",
   "**{N:Lancer un missile guidé (courbe)}**: Oggetto A = quello che spara, **{N:Objet B}** = il bersaglio, Nome del modello **missile**. Il missile parte dritto, poi gira piano piano verso il bersaglio: una vera curva.",
   "Virata piccola (2) = curva larga; virata grande (8) = gira di colpo. Alla fine della sua durata, se non ha colpito niente, esplode da solo.",
   "Il missile non fa niente quando tocca: aggiungi **{N:Quand un objet touche un tag}** (il bersaglio, tag **missile**) → **{N:Détruire un objet}** (l'oggetto coinvolto) → perdere una vita."]]]],
  ["h2", "Come faccio un boss con una barra della vita?", "boss-barre-vie"],
  ["bloc", [["ol", [
   "Il boss si chiama **boss**. La barra: **{N:Ajouter}** → **{N:Interface (HUD)}** → **{N:Barre de progression}**, chiamata **boss_bar**, con **{N:Valeur maxi}** 20 e **{N:Valeur de départ}** 20.",
   "**{N:Au démarrage}** → **{N:Donner de la vie à l'objet}** (Oggetto **boss**, Punti vita **20**).",
   "**{N:Quand un objet touche un tag}** (Oggetto **boss**, Tag **bullet**) → **{N:Détruire un objet}** (l'oggetto coinvolto: il proiettile) → **{N:Infliger des dégâts}** (Oggetto **boss**, Danni **1**).",
   "Uscita « Ancora vivo » → **{N:Définir la progression}** (Oggetto **boss_bar**, Nuovo progresso `=boss.vie`). Uscita « Senza vita »: il boss sparisce → **{N:Changer de scène}** verso la tua schermata di vittoria.",
   "In 3D è più corto: nell'Ispettore del boss, parte **{N:Vie}**, imposta **{N:Points de vie (0 = aucun)}** e **{N:Au-dessus de lui (pendant le jeu)}** = **{N:Barre de vie}**. Poi **{N:Enlever des points de vie}** e l'evento **{N:Quand un objet n'a plus de vie}**."]]]],
  ["h2", "Come sparo verso il punto che tocco sullo schermo?", "tirer-vers-doigt"],
  ["bloc", [["ul", [
   "**{N:Fin de clic}** → **{N:Tirer un objet}**: Oggetto A **hero**, Nome del modello **bullet**, **{N:Direction}** « Verso il dito (dove si tocca lo schermo) ».",
   "Il proiettile parte dall'eroe verso l'ultimo punto toccato. Un dito sul joystick non conta: puoi muoverti e mirare insieme.",
   "Funziona anche in 3D: il colpo vola in piano, verso il punto toccato sul terreno.",
   "Il modello del proiettile, la velocità, le altre direzioni: [Come sparare un proiettile?](guide:faire-tirer)."]]]],
  ["h2", "Come faccio un gioco di combattimento (pugni, zone di colpo)?", "jeu-de-combat"],
  ["bloc", [["ol", [
   "L'avversario ha il tag **enemy**. **{N:Au démarrage}** → **{N:Donner de la vie à l'objet}** (Oggetto **opponent**, Punti vita **100**).",
   "Un pulsante **Punch** (**{N:Bouton avec texte}**): **{N:Au clic sur un objet}** (**Punch**) → **{N:Jouer l'animation}** (l'eroe, la sua animazione di attacco) → **{N:Zone de coup (combat)}** (Oggetto **hero**).",
   "Impostazioni della zona: Chi viene colpito **enemy**, Danni **0** (è il nodo dopo a togliere la vita). Metti « Mostra la zona nel gioco » su Sì per vedere la sua grandezza e sistemarla. La zona appare davanti all'eroe, solo per il tempo del colpo.",
   "Uscita « Colpito » → **{N:Infliger des dégâts}** (Oggetto = l'oggetto coinvolto, l'avversario colpito; Danni **10**). « Ancora vivo » → **{N:Arrêt sur image (impact)}** e **{N:Jouer un son}**. « Senza vita » → il KO: **{N:Changer de scène}**, per esempio.",
   "L'avversario risponde? La stessa cosa su di lui, fatta partire da un **{N:Répéter}**, con Chi viene colpito = il tag dell'eroe (e la vita data all'eroe)."]]]],
  ["h2", "Come faccio un gioco tower defense?", "tower-defense"],
  ["bloc", [["ol", [
   "La strada dei nemici: **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un parcours}**, chiamato **road** (guarda « seguire un percorso » qui sopra).",
   "Due modelli fuori dallo schermo, **{N:Visible en jeu}** senza spunta: **enemy** (tag **enemy**) e **bullet** (tag **bullet**).",
   "Le ondate: **{N:Au démarrage}** → **{N:Répéter}** (ogni 2 s) → **{N:Faire apparaître une copie sur un objet}** (Oggetto A e **{N:Objet B}** = **enemy**) → **{N:Suivre le parcours}** (l'oggetto coinvolto = la copia, **road**). Uscita « Arrivato alla fine » → **{N:Ajouter à une variable}** (**lives**, **-1**) → **{N:Détruire un objet}** (l'oggetto coinvolto).",
   "Una torre: **{N:Au démarrage}** → **{N:Répéter}** (ogni 1 s) → **{N:Choisir une cible}** (Oggetto **tower**, tag **enemy**, il più vicino, portata in pixel **300**) → « Bersaglio trovato » → **{N:Tirer un objet}** (Oggetto A **tower**, **{N:Objet B}** = l'oggetto coinvolto, modello **bullet**, direzione « Verso un oggetto »). La torre non mira mai a un oggetto nascosto: il modello **enemy** fuori dallo schermo non viene preso di mira.",
   "Il proiettile colpisce: **{N:Quand un objet touche un tag}** (Oggetto « # enemy », Tag **bullet**) → **{N:Détruire un objet}** (l'oggetto coinvolto: il proiettile) → **{N:Détruire un objet}** (**{N:L'objet de l'événement}**: il nemico)."]]]],
  ["tip", "Per i nemici che appaiono da soli, guarda [Nemici che appaiono](guide:faire-apparitions); per la barra della vita dell'eroe, [Una barra della vita](guide:faire-barre-vie)."]
 ]
}
