T = {
 "blocs": [
  ["h2", "{N:Au démarrage}, {N:À chaque image} o {N:À chaque nouvelle scène}?", "demarrage-chaque-image"],
  ["bloc", [["ul", [
    "**{N:Au démarrage}**: **una volta**, quando la scena parte (e di nuovo dopo **{N:Recommencer la scène}**). Per esempio: punteggio a 0, musica, posizionare i nemici.",
    "**{N:À chaque image}**: **senza sosta**, circa 60 volte al secondo. Per esempio: un testo che segue il dito, controllare se `vies <= 0`. Non metterci mai un suono, una musica o la creazione di oggetti.",
    "**{N:À chaque nouvelle scène}**: ogni volta che si apre una scena, anche nell'**HUD**, che resta aperto da una scena all'altra. Per esempio: nell'HUD, azzerare il cronometro a ogni livello. In una scena normale basta **{N:Au démarrage}**.",
    "Per fare qualcosa ogni tanto (ogni 2 secondi): **{N:Répéter}**."]]]],
  ["h2", "{N:Condition}, {N:Si une variable…} o {N:Si / Sinon}?", "condition-si-variable-si-sinon"],
  ["bloc", [["ul", [
    "**{N:Si une variable…}**: il più semplice. Scegli la variabile, il confronto in un elenco (è almeno, è al massimo, è uguale a…) e il numero: niente da scrivere. Per esempio: se `vies` è al massimo 0 → **Vero** → hai perso. Confronta solo numeri.",
    "**{N:Condition}**: **scrivi** tu il confronto, con tutto quello che una formula permette: `score >= 10`, `player.x > 500`, `prenom = \"Léa\"`. Uscite **Vero**, **Falso** e **Poi** (dopo, in entrambi i casi).",
    "**{N:Si / Sinon}**: **due** condizioni di fila: **Se** la 1ª è vera, altrimenti **Altrimenti se** la 2ª è vera, altrimenti **Altrimenti**. Per esempio: medaglia d'oro, d'argento o di bronzo in base al punteggio.",
    "Un'uscita per ogni numero (1, 2, 3…), fino a 6 casi: **{N:Selon la valeur}**."]]]],
  ["h2", "{N:Déplacer un objet}, {N:Glisser vers}, {N:Pousser un objet}, {N:Pousser selon un angle} o {N:Pousser (force physique)}?", "deplacer-glisser-pousser"],
  ["bloc", [["ul", [
    "**{N:Déplacer un objet}**: **teletrasporta** subito l'oggetto in X, Y. Per esempio: rimettere il giocatore alla partenza.",
    "**{N:Glisser vers}**: lo porta **dolcemente** in X, Y, nel tempo scelto; i nodi seguenti non aspettano. Per esempio: un menu che scivola dentro lo schermo. Questi due attraversano i muri.",
    "**{N:Pousser un objet}**: lo sposta di un **piccolo passo** (X e Y si aggiungono alla sua posizione); un personaggio si ferma contro i muri. Ripetilo (**{N:Doigt maintenu sur un objet}**, **{N:À chaque image}**) per avanzare. Per esempio: una freccia sullo schermo che muove l'eroe.",
    "**{N:Pousser selon un angle}**: lo **lancia** in una direzione (0 = destra, 90 = giù, 180 = sinistra, 270 = su): scivola, rallenta e poi si ferma; anche un muro lo ferma. Un oggetto che non cadeva non comincia a cadere. Per esempio: una molla che lancia il giocatore in diagonale.",
    "**{N:Pousser (force physique)}**: solo per un oggetto **{N:Physique réaliste}**: una vera forza. «Un colpo» = una spinta istantanea (un calcio); «Spinta continua» = da ripetere a ogni frame (razzo, vento)."]]]],
  ["h2", "{N:Arrêter l'objet}, {N:Stopper les mouvements} o {N:Arrêter le mouvement}?", "arreter-stopper"],
  ["bloc", [["ul", [
    "**{N:Arrêter l'objet}**: azzera subito la sua velocità e le spinte, e ferma anche **{N:Avancer en continu}**, **{N:Poursuivre un objet}** e **{N:Fuir un objet}**. Per esempio: un nemico congelato da un incantesimo di ghiaccio.",
    "**{N:Stopper les mouvements}**: tutto questo, **più** **{N:Aller vers un objet (chemin)}**, **{N:Faire tourner l'objet en continu}** e **{N:Jouer le mouvement (étapes)}**. Il più completo. Per esempio: bloccare tutto quando la partita è persa.",
    "**{N:Arrêter le mouvement}**: ferma **solo** **{N:Jouer le mouvement (étapes)}** (un movimento fatto con **{N:Créer un mouvement}**). Per esempio: fermare un ponte mobile quando si tocca un pulsante.",
    "Nessuno dei tre ferma **{N:Suivre le parcours}** (usa **{N:Arrêter le parcours}**) o **{N:Glisser vers}**. Il comportamento (joystick, **{N:Patrouille (va-et-vient)}**…) continua: per cambiarlo, **{N:Changer le comportement}**."]]]],
  ["h2", "{N:Nombre aléatoire} (nodo), {N:Nombre au hasard} (filo verde) o random()?", "nombre-aleatoire-hasard"],
  ["bloc", [["ul", [
    "**{N:Nombre aléatoire}** (categoria **{N:Variables & Inventaire}**): un nodo che mette un numero a caso **in una variabile**. Per esempio: un tiro di dado, `random(1, 6)` nella variabile `de`.",
    "`random(1, 6)`: da scrivere **in qualsiasi formula**, con il segno =: `=random(1, 6)`. Per esempio: la X di una moneta, `=random(0, 800)`.",
    "**{N:Nombre au hasard}** (categoria **{N:Valeurs (fils verts)}**): un nodo verde (un valore) da collegare a un'impostazione con **{N:Brancher une valeur}**, senza scrivere niente. Viene estratto di nuovo ogni volta.",
    "Tutti e tre danno **numeri interi**, compresi i due limiti: `random(1, 6)` dà 1, 2, 3, 4, 5 o 6."]]]],
  ["h2", "{N:Transparence}, {N:Fondu} o {N:Fondu de l'écran}?", "transparence-fondu"],
  ["bloc", [["ul", [
    "**{N:Transparence}**: cambia la trasparenza di un oggetto **subito** (0 = invisibile, 1 = normale). Per esempio: un fantasma a 0.5.",
    "**{N:Fondu}**: la stessa cosa, ma **dolcemente**, nel tempo scelto; i nodi seguenti non aspettano. Per esempio: un titolo che sparisce in 1 secondo.",
    "**{N:Fondu de l'écran}**: **tutto lo schermo** sfuma verso un colore, o ritorna; continua da una scena all'altra. Per esempio: una dissolvenza al nero tra due livelli.",
    "Un oggetto reso invisibile con **{N:Transparence}** o **{N:Fondu}** **riceve ancora i tocchi**: per nasconderlo davvero, **{N:Visibilité}**.",
    "Con una forma (cerchio, stella…): **{N:Transition de l'écran (rond, étoile…)}** o **{N:Changer de scène avec transition}**."]]]],
  ["h2", "{N:Objet Parent}, {N:Lier deux objets}, {N:Relier deux objets} (fisica) o {N:Attacher deux objets (3D)}?", "parent-lier-relier-attacher"],
  ["bloc", [["ul", [
    "**{N:Objet Parent}** (Ispettore, parte **{N:Pour les nœuds (tag, parent)}**): l'oggetto diventa il **figlio** di un altro e lo segue dappertutto, nell'editor e nel gioco; viene nascosto insieme a lui. Si può anche tenere premuto il suo nome nell'elenco degli oggetti, poi trascinarlo sul genitore. Per esempio: un cappello su un personaggio.",
    "**{N:Lier deux objets}** (categoria **{N:Objets (créer, détruire, tirer)}**): la stessa cosa, **durante il gioco**: l'oggetto A diventa il figlio di B (lo segue e gira con lui). Per esempio: l'eroe raccoglie una spada, che poi lo segue. Impostazione **Azione** « Stacca: A non segue più nessuno » per staccarlo.",
    "**{N:Relier deux objets}** (categoria **{N:Physique}**): un vero collegamento **fisico**, in 2D (cerniera, asta, molla, corda, ruota…), tra oggetti **{N:Physique réaliste}**: oscillano, tirano, rimbalzano. Per esempio: un pendolo, un ponte di assi. **{N:Couper une liaison}** lo scioglie.",
    "**{N:Attacher deux objets (3D)}**: la stessa cosa in **3D** (cerniera, snodo sferico, molla, saldato), con oggetti fisici 3D; **{N:Détacher (3D)}** li separa. Per esempio: una porta che oscilla. Per tenere un oggetto in mano: **{N:Accrocher à une main (3D)}**."]]]],
  ["h2", "{N:Mettre le jeu en pause}, {N:Vitesse du jeu (ralenti)} o {N:Arrêt sur image (impact)}?", "pause-ralenti-arret"],
  ["bloc", [["ul", [
    "**{N:Mettre le jeu en pause}**: la scena si ferma (movimenti, timer, musica) fino a **{N:Reprendre le jeu}** (o a un cambio di scena). I pulsanti di pausa vanno in un HUD. Per esempio: un menu di pausa, guarda [Un menu di pausa](guide:faire-pause).",
    "**{N:Vitesse du jeu (ralenti)}**: tutto il gioco va più piano o più veloce (1 = normale, 0.5 = rallentatore, 2 = due volte più veloce) e **resta così** finché non rimetti 1, o fino a un cambio di scena. Per esempio: il rallentatore quando l'eroe salta sopra il boss.",
    "**{N:Arrêt sur image (impact)}**: blocca (quasi) tutto il gioco per un **attimo brevissimo**, poi il gioco riparte **da solo**. Per esempio: 0.06 secondi quando un nemico esplode, per dare più forza al colpo."]]]],
  ["h2", "Variabile del gioco, della scena o dell'oggetto?", "variable-jeu-objet"],
  ["bloc", [["ul", [
    "**Variabile del gioco** (**{N:VARIABLES DU JEU}**, o **{N:Nouvelle variable…}** nelle impostazioni di un nodo): **un solo valore** per tutto il gioco, che resta da una scena all'altra. Per esempio: `score`, `vies`.",
    "**Variabile della scena** (**{N:Nouvelle variable}** → **{N:De cette scène}**): esiste solo in questa scena e **torna al suo valore iniziale ogni volta che la scena si apre**. Per esempio: il numero di nemici da battere in questo livello.",
    "**Variabile dell'oggetto**: **ogni oggetto ha la sua**, e anche ogni copia. Per esempio: la vita (`vie`) di ogni nemico. Si crea con un nodo: **{N:Donner de la vie à l'objet}** (`vie`), **{N:Modifier une statistique}** (il nome che vuoi) o **{N:Donner les valeurs d'une ligne (tableau)}**.",
    "Per crearla senza nodo: tocca l'oggetto, poi nell'Ispettore **{N:Pour les nœuds (tag, parent)}** → **{N:VARIABLES DE L'OBJET}** → **{N:Ajouter une variable}** (nome, tipo, valore iniziale).",
    "Per leggerla in una formula: il nome dell'oggetto, un punto, poi la variabile: `=ennemi.vie`, o `=implique.vie` per l'oggetto coinvolto (l'oggetto toccato).",
    "Per cambiarla: **{N:Modifier une statistique}**; per controllarla: **{N:Si la statistique…}**. Guarda anche [Creare e usare una variabile](guide:faire-variable).",
    "Anche **{N:Ajouter à une variable}** e **{N:Modifier une variable}** la cambiano: nella lista **{N:Variable}**, sceglila nel gruppo **{N:Variables des objets (colonnes des tableaux…)}** e punta all'oggetto in **{N:①  Sur quoi ?}**."]]]],
  ["h2", "{N:Sauvegarder l'état} o {N:Sauvegarder les variables dans un fichier}?", "sauvegarder-etat-fichier"],
  ["bloc", [["ul", [
    "**{N:Sauvegarder l'état}**: un **checkpoint** durante il gioco. Tiene in memoria gli oggetti della scena e le variabili del gioco; **{N:Restaurer l'état}** rimette tutto com'era in quel momento. Un solo checkpoint alla volta, e tutto si perde quando il gioco viene chiuso. Per esempio: una bandiera a metà livello.",
    "**{N:Sauvegarder les variables dans un fichier}**: scrive le variabili **sul telefono**: ci sono ancora quando il giocatore riapre il gioco. **{N:Charger les variables depuis un fichier}** le recupera. La posizione degli oggetti non viene tenuta. Per esempio: il punteggio migliore, il livello raggiunto.",
    "Come fare: [Tenere il punteggio (salvataggio)](guide:faire-sauvegarde)."]]]],
  ["h2", "{N:Tombe et rebondit} o {N:Physique réaliste}?", "tombe-physique-realiste"],
  ["bloc", [["ul", [
    "**{N:Tombe et rebondit}** (in **{N:⚙ Comportement de l'objet}**): semplice e leggero. L'oggetto cade dritto, rimbalza più o meno (**{N:Rebond}**, **{N:Gravité}**) e si ferma sugli oggetti **{N:Sol / mur}**. Non gira e non rotola. Per esempio: un frutto che cade, una moneta che rimbalza.",
    "**{N:Physique réaliste}**: come nella vita vera. L'oggetto rotola, gira, si impila, spinge gli altri. Impostazioni: **{N:Type d'objet}**, **{N:Matière}** (legno, ghiaccio, gomma…), **{N:Poids}**, **{N:Rebond}**… Per esempio: una pila di casse che crolla.",
    "Solo gli oggetti **{N:Physique réaliste}** funzionano con **{N:Relier deux objets}**, **{N:Pousser (force physique)}**, **{N:Explosion (souffle physique)}** e **{N:Au choc (physique)}**."]]]],
 ],
}
