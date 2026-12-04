T = {
 "titre_page": "Domande su scene, HUD e menu del gioco | Yop2D Next",
 "description": "HUD, pulsanti Rigioca ed Esci, tasto indietro, menu dei livelli, liste, schede, stelle, indicatori, rallentatore, vibrazione: le risposte per Yop2D Next, passo passo.",
 "h1": "Domande su scene, HUD e menu del gioco",
 "carte": ["Scene, HUD e menu", "HUD, Rigioca, Esci, liste, schede, stelle…"],
 "blocs": [
  ["p", "Le schermate del tuo gioco (menu, livelli, la fine) e gli elementi dell'interfaccia: HUD, pulsanti Rigioca ed Esci, liste, schede, stelle, indicatori… I nomi in **grassetto** sono quelli che vedi in Yop2D Next."],
  ["tip", "Una parola che non capisci? Guarda [Le parole di Yop2D](guide:glossaire)."],

  ["h2", "Che cos'è un HUD?", "c-est-quoi-hud"],
  ["bloc", [["ul", [
   "Un **HUD** è una **scena messa sopra il gioco**, come un vetro: punteggio, vite, pulsante di pausa, joystick… Ha il suo **{N:Blueprint}**.",
   "Non si muove con la telecamera, resta aperto quando cambi scena, e funziona anche mentre il gioco è in pausa. Funziona anche sopra una scena 3D.",
   "Per farne uno: **{N:Nouvelle scène}** → **{N:Scène 2D}**, chiamala **HUD**. Nel Blueprint della scena del gioco: **{N:Au démarrage}** → **{N:Ouvrir un HUD}** (Scena **HUD**). **{N:Fermer le HUD}** lo chiude.",
   "Un HUD alla volta: aprirne un altro chiude il primo. Esempio completo: [Un menu di pausa](guide:faire-pause)."]]]],

  ["h2", "Come faccio un pulsante « Rigioca »?", "bouton-rejouer"],
  ["bloc", [["ul", [
   "Aggiungi un pulsante (**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton avec texte}**) chiamato **rigioca**. Blueprint: **{N:Au clic sur un objet}** (Oggetto **rigioca**) → **{N:Modifier une variable}** (Variabile **score**, Valore **0**) → **{N:Recommencer la scène}**.",
   "**{N:Recommencer la scène}** rimette a posto gli oggetti, ma **non le variabili del gioco** (punteggio, vite…): rimettile a zero tu prima, come sopra.",
   "In un menu di pausa non serve **{N:Reprendre le jeu}** prima: **{N:Recommencer la scène}** e **{N:Changer de scène}** tolgono la pausa da soli e rimettono normale la velocità del gioco.",
   "Per rigiocare dal primo livello: **{N:Changer de scène}** (Scena **Livello1**) invece di **{N:Recommencer la scène}**."]]]],

  ["h2", "Come faccio un pulsante « Esci »?", "bouton-quitter"],
  ["bloc", [["ul", [
   "**{N:Au clic sur un objet}** (Oggetto **esci**) → **{N:Quitter le jeu}**. Il gioco creato (APK, Google Play) si chiude.",
   "Quando lo provi con **{N:Jouer}**, ferma solo il gioco, come il pulsante **■**: Yop2D resta aperto.",
   "In un **gioco web**, una pagina non può chiudersi da sola: il gioco ricomincia dall'inizio. Lì il pulsante Esci non serve."]]]],

  ["h2", "Come reagisco al tasto indietro del telefono?", "bouton-retour-telephone"],
  ["bloc", [["ul", [
   "Se non fai niente: il tasto indietro **ferma il gioco** (il gioco creato si chiude).",
   "Per scegliere cosa succede: l'evento **{N:Bouton retour pressé}**, nel Blueprint della scena o dell'HUD. Esempio: **{N:Bouton retour pressé}** → **{N:Mettre le jeu en pause}**, poi mostra il tuo menu di pausa ([Un menu di pausa](guide:faire-pause)).",
   "Appena questo evento esiste, il tasto indietro **non chiude più** il gioco: aggiungi un pulsante **{N:Quitter le jeu}** al tuo menu.",
   "Se è aperta una finestra della storia (cronologia, salvataggi…), si chiude prima lei. In un gioco web, il tasto **Esc** della tastiera fa la stessa cosa."]]]],

  ["h2", "Come faccio un menu dei livelli (con livelli da sbloccare)?", "menu-niveaux"],
  ["bloc", [["ol", [
   "Una scena per livello: **Livello1**, **Livello2**, **Livello3**. Crea una variabile del gioco **livello_max** che vale **1** all'inizio ([Creare una variabile](guide:faire-variable)).",
   "Nella scena del menu: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Liste qui défile}**, chiamata **menu**. **{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**: Livello1, Livello2, Livello3 (i nomi esatti delle scene).",
   "Blueprint del menu: **{N:Au démarrage}** → **{N:Charger les variables depuis un fichier}**.",
   "**{N:Quand un élément d'interface change}** (Oggetto **menu**) → **{N:Si une variable…}** (Variabile **livello_max**, Confronto **è maggiore di**, Valore `=menu.progression`) → Vero: **{N:Aller à la scène (par son nom)}** (Nome della scena `=menu.texte`). Falso: **{N:Afficher une fenêtre d'alerte}** (« Non ancora sbloccato! »).",
   "Alla fine del livello 1: **{N:Si une variable…}** (**livello_max** è minore di **2**) → Vero: **{N:Modifier une variable}** (**livello_max**, **2**) → **{N:Sauvegarder les variables dans un fichier}**. Lo stesso con **3** alla fine del livello 2."]]]],
  ["tip", "`=menu.progression` è il numero della riga toccata (0 per la prima), `=menu.texte` il suo testo. Guarda anche [Tenere il punteggio dopo la chiusura del gioco](guide:faire-sauvegarde)."],

  ["h2", "Come faccio le stelle di fine livello (★★★)?", "etoiles-fin-niveau"],
  ["bloc", [["ol", [
   "Nella scena di fine: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Étoiles}**, chiamato **stelle**.",
   "**{N:Réglages et style…}**: **{N:Nombre d'étoiles}** **3**, **{N:Étoiles allumées au départ}** **0**, e togli la spunta a **{N:Le joueur peut toucher les étoiles (pour noter)}**.",
   "Blueprint: **{N:Au démarrage}** → **{N:Définir la progression}** (Oggetto **stelle**, Nuova progressione `=score / 10`).",
   "Qui, 10 punti = 1 stella, 30 punti = 3 stelle (mai più del numero di stelle). Cambia il 10 per il tuo gioco."]]]],

  ["h2", "Come faccio una lista a tendina (difficoltà, lingua)?", "liste-deroulante"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Liste de choix}**. Nel gioco, il giocatore la tocca: la lista si apre in grande, e lui ne sceglie uno.",
   "**{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**: Facile, Normale, Difficile. **{N:Choix au départ (0 = le 1er, -1 = aucun)}**: quello mostrato all'inizio.",
   "Il modo più semplice: **{N:Variable qui reçoit la valeur (facultatif)}** → **{N:Nouvelle variable…}** (es. **mode**). Riceve il testo scelto. Per reagire: **{N:Selon la valeur}** (Valore da controllare `=mode`, Caso 1 **Facile**, Caso 2 **Normale**, Caso 3 **Difficile**).",
   "Per la lingua del gioco: scelte **fr**, **en**, **es**… e la variabile **langue**: le frasi scritte in più lingue seguono questa scelta ([Scrivere un testo in più lingue](guide:faire-langues)).",
   "Per cambiare la lista durante il gioco: **{N:Changer les choix d'une liste}** (scelte separate da virgole)."]]]],

  ["h2", "Come faccio delle schede (Opzioni / Suono / Comandi)?", "onglets"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Onglets}**. **{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**: Opzioni, Suono, Comandi.",
   "Metti un **{N:Panneau}** per ogni scheda (stessa categoria), chiamati **p_opzioni**, **p_suono**, **p_comandi**.",
   "Metti i tuoi pulsanti e testi nel loro pannello: nella lista degli oggetti del pannello di sinistra, tieni premuto l'oggetto, poi trascinalo sul pannello (diventa suo figlio).",
   "Nelle **{N:Réglages et style…}** delle schede → **{N:Le panneau de chaque onglet (un nom d'objet par ligne, dans le même ordre)}**: p_opzioni, p_suono, p_comandi.",
   "Nel gioco, toccare una scheda mostra il suo pannello e nasconde gli altri. Nessun nodo da aggiungere."]]]],

  ["h2", "Come faccio una casella da spuntare o una scelta unica?", "case-a-cocher-choix-unique"],
  ["bloc", [["ul", [
   "**{N:Case à cocher}**: sì / no (es. « Musica »). **{N:Choix unique}**: più scelte, una sola accesa (Facile / Normale / Difficile). Tutte e due sono in **{N:Ajouter}** → **{N:Éléments d'interface}**.",
   "In **{N:Réglages et style…}**: **{N:Variable qui reçoit la valeur (facultatif)}**. La casella ci mette **1** (spuntata) o **0**; la scelta unica ci mette il testo della scelta (scritto in **{N:Les choix (un par ligne)}**).",
   "Per reagire: **{N:Si une variable…}** (casella: uguale a **1**), **{N:Selon la valeur}** (scelta unica), oppure l'evento **{N:Quand un élément d'interface change}**.",
   "La variabile cambia quando il giocatore tocca l'elemento: dalle lo stesso valore di partenza dell'elemento. Lo stesso con un interruttore: [Un interruttore ON / OFF](guide:faire-interrupteur)."]]]],

  ["h2", "Come faccio un indicatore rotondo (ricarica)?", "jauge-ronde"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Jauge ronde}**, chiamato **ricarica**. **{N:Réglages et style…}**: **{N:Valeur mini}** **0**, **{N:Valeur maxi}** **100**.",
   "Blueprint: **{N:À chaque image}** → **{N:Ajouter à une variable}** (Variabile **charge**, Valore da aggiungere **1**) → **{N:Définir la progression}** (Oggetto **ricarica**, Nuova progressione `=charge`).",
   "Quando spari: **{N:Au clic sur un objet}** (il tuo pulsante) → **{N:Si une variable…}** (**charge** vale almeno **100**) → Vero: spara, poi **{N:Modifier une variable}** (**charge**, **0**).",
   "L'indicatore non va mai oltre il suo valore massimo. Per una ricarica più veloce, aggiungi **2** invece di **1**."]]]],

  ["h2", "Come rendo grigio un pulsante (non ancora disponibile)?", "griser-bouton"],
  ["bloc", [["ul", [
   "Il nodo **{N:Activer / désactiver un élément}**: Oggetto **compra**, L'elemento diventa **{N:Désactiver (grisé)}**. **{N:Activer}** lo rende di nuovo usabile, **{N:L'inverse de maintenant}** lo cambia.",
   "Esempio: **{N:Quand une variable change}** (**monete**) → **{N:Si une variable…}** (**monete** è minore di **10**) → Vero: disattiva; Falso: attiva.",
   "Grigio fin dall'inizio: **{N:Réglages et style…}** → **{N:Désactivé (grisé, ne réagit pas)}**. Un **{N:Bouton avec texte}** può anche avere un'**{N:Image quand il est désactivé}**.",
   "Quando è grigio, non reagisce più per niente: niente suono, niente vibrazione, e **{N:Au clic sur un objet}** (come gli altri eventi del tocco) non parte."]]]],

  ["h2", "Come mostro una finestra di messaggio (avviso)? E per Sì / No?", "fenetre-alerte"],
  ["bloc", [["ul", [
   "Il nodo **{N:Afficher une fenêtre d'alerte}**: un titolo, un messaggio e **un solo pulsante** (OK all'inizio, puoi cambiare il suo testo).",
   "Il gioco va in pausa mentre la finestra è mostrata (un'impostazione del nodo). Il resto della catena parte quando il giocatore tocca il pulsante.",
   "Per **Sì / No**: **{N:Poser un choix}** (due risposte, una strada per ciascuna), guarda [Fare una domanda con 2 risposte](guide:faire-question). Oppure una finestra tua con due **{N:Bouton avec texte}** in un HUD, come [il menu di pausa](guide:faire-pause)."]]]],

  ["h2", "Come faccio vibrare il telefono?", "vibrer"],
  ["bloc", [["ul", [
   "Il nodo **{N:Vibration}**: la durata in millisecondi (**100** = un piccolo colpo, **1000** = 1 secondo). Esempio: **{N:Quand un objet touche un tag}** (**eroe**, **nemico**) → **{N:Vibration}** (**200**).",
   "Per un elemento dell'interfaccia: **{N:Réglages et style…}** → **{N:Vibration quand on le touche}**.",
   "In **{N:Menu}** → **{N:Créer le jeu}**, la casella **{N:Autoriser les vibrations du jeu}** deve restare spuntata (lo è all'inizio). Un telefono senza vibrazione non fa niente."]]]],

  ["h2", "Come rallento il tempo (rallentatore)?", "ralenti"],
  ["bloc", [["ul", [
   "Il nodo **{N:Vitesse du jeu (ralenti)}**: **0.5** = due volte più lento, **1** = normale, **2** = due volte più veloce.",
   "Esempio: **{N:Vitesse du jeu (ralenti)}** (**0.3**) → **{N:Attendre}** (**1**) → **{N:Vitesse du jeu (ralenti)}** (**1**).",
   "Rimetti **1** dopo: la velocità resta finché non la cambi. Anche **{N:Changer de scène}** e **{N:Recommencer la scène}** la rimettono a **1**.",
   "Per un colpo cortissimo (un pugno, un'esplosione): **{N:Arrêt sur image (impact)}**, per esempio **0.06** secondi. Il gioco riprende la sua velocità da solo."]]]],

  ["h2", "Come cambio la schermata di avvio del gioco?", "ecran-demarrage"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Écran de démarrage du jeu}**. Oppure **{N:Menu}** → **{N:Créer le jeu}** → la parte **{N:Écran de démarrage du jeu}** → **{N:Créer ou modifier…}**.",
   "Scegli tu: **{N:Image}** (sfondo, logo), **{N:Titre et texte}**, **{N:Entrée, sortie et filtre}**, **{N:Son et durée}** (musica), **{N:Fait avec Yop2D Next (au choix)}**. Tutto si salva da solo.",
   "Si vede quando parte il **gioco creato** (APK, Google Play, gioco web), prima della prima scena, ma non con **{N:Jouer}**: per vederla, il pulsante **▶ {N:Voir}**. **{N:Ne pas en avoir}** la toglie.",
   "Non è la schermata del titolo con un pulsante Gioca: per quella, guarda [Una schermata del titolo](guide:faire-ecran-titre)."]]]],

  ["tip", "Per passare da una schermata all'altra: [Cambiare scena](guide:faire-changer-scene), [Una transizione tra due scene](guide:faire-transition), [Passare al livello successivo](guide:faire-niveau-suivant), [Una schermata delle impostazioni](guide:faire-reglages), [Un cursore e il suo valore](guide:faire-curseur)."]
 ]
}
