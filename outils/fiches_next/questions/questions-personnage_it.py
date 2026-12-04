T = {
 "titre_page": "Domande sul personaggio e sui comandi | Yop2D Next",
 "description": "Joystick, pulsante d'azione, corsa, doppio salto, due giocatori, controller, personaggio a pezzi, ritratto che parla, checkpoint, trampolino: le risposte per Yop2D Next.",
 "h1": "Domande sul personaggio e sui comandi",
 "carte": ["Domande sul personaggio", "Joystick, pulsanti, doppio salto, controller, checkpoint…"],
 "blocs": [
  ["p", "Il tuo eroe, i suoi comandi sullo schermo e i suoi movimenti: ecco le domande più frequenti. Le impostazioni dell'eroe sono in **{N:⚙ Comportement de l'objet}** (guarda [Domande sul Comportamento](guide:questions-comportement))."],
  ["tip", "Una parola che non capisci? Guarda [Le parole di Yop2D](guide:glossaire)."],
  ["h2", "Come aggiungo un joystick?", "ajouter-joystick"],
  ["bloc", [["ul", [
    "Pulsante **{N:Ajouter}** (+) → **{N:Interactifs}** → **{N:Joystick}**, poi **{N:Ajouter}**. Mettilo in basso a sinistra dello schermo.",
    "Il tuo eroe deve essere un **{N:Personnage de plateforme}** o un **{N:Personnage vu de dessus}**, con **{N:Commandes}** su **{N:Joystick}**: lo segue da solo, non serve nessun nodo.",
    "In 3D, il **{N:Personnage à la 3e personne}** ha già il suo joystick sullo schermo. Per un altro oggetto 3D: il nodo **{N:Déplacer au joystick (3D)}**.",
    "Per i tuoi nodi: **{N:Si joystick}**, oppure le formule `=joystick.x` e `=joystick.y` (da -1 a 1)."]]]],
  ["h2", "Come aggiungo un pulsante d'azione (sparare, saltare)?", "bouton-action"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton d'action}**: un pulsante rotondo, come su un controller. Dagli un nome, per esempio **shoot**.",
    "Nel **{N:Blueprint}**: **{N:Au clic sur un objet}** (Oggetto **shoot**) → quello che vuoi: **{N:Tirer un objet}**, **{N:Jouer un son}**…",
    "Per sparare di continuo finché il dito resta sopra: **{N:Doigt maintenu sur un objet}** → **{N:Pas plus d'une fois toutes les…}** (0,3 secondi) → **{N:Tirer un objet}**.",
    "Per saltare, non serve nessun nodo: [Saltare con un pulsante](guide:faire-sauter-bouton). Per sparare: [Sparare un proiettile](guide:faire-tirer)."]]]],
  ["h2", "Come faccio correre l'eroe mentre tengo premuto un pulsante?", "courir"],
  ["bloc", [["ol", [
    "Metti un **{N:Bouton d'action}** e chiamalo **run**.",
    "**{N:Doigt maintenu sur un objet}** (run) → **{N:Changer le comportement}** (il tuo eroe, **{N:Vitesse}**: **{N:Rapide}**).",
    "**{N:Fin de clic}** → **{N:Changer le comportement}** (il tuo eroe, **{N:Vitesse}**: **{N:Normale}**): quando il dito si alza, torna a camminare.",
    "Per velocità più precise (fango, bonus): **{N:La vitesse suit une variable (en %)}**, in **{N:⚙ Comportement de l'objet}**."]]]],
  ["h2", "Come faccio un doppio salto?", "double-saut"],
  ["bloc", [["ol", [
    "L'eroe (**hero**): **{N:Personnage de plateforme}**, con un pulsante **jump** in **{N:Bouton pour sauter}** (guarda [Saltare con un pulsante](guide:faire-sauter-bouton)). Questa impostazione fa il primo salto.",
    "Crea una variabile **jumps**: **{N:Nombre entier}**, valore iniziale 0.",
    "**{N:Au clic sur un objet}** (jump) → **{N:Si au sol}** (hero) → uscita Falso → **{N:Si une variable…}** (jumps uguale a 0) → uscita Vero → **{N:Impulsion (saut)}** (hero, -15) → **{N:Modifier une variable}** (jumps = 1).",
    "**{N:À chaque image}** → **{N:Si au sol}** (hero) → uscita Vero → **{N:Modifier une variable}** (jumps = 0): tornato a terra, può di nuovo saltare due volte."]]]],
  ["h2", "Come giocano due giocatori sullo stesso tablet?", "deux-joueurs"],
  ["bloc", [["ul", [
    "Eroe 1: **{N:Commandes}** su **{N:Joystick}**, con un **{N:Joystick}** a sinistra dello schermo.",
    "Eroe 2: **{N:Commandes}** su **{N:Boutons}**, con i suoi pulsanti a destra: **{N:Bouton gauche}**, **{N:Bouton droite}**, **{N:Bouton pour sauter}**…",
    "Ogni giocatore mette le dita dalla sua parte: funziona anche con più dita insieme.",
    "Yop2D Next non sa ancora collegare un secondo joystick a un secondo eroe: gli eroi su **{N:Joystick}** seguono tutti il primo."]]]],
  ["h2", "Come gioco con un controller?", "manette"],
  ["bloc", [["ul", [
    "Collega il controller (cavo USB o Bluetooth): niente da impostare, funziona subito, in 2D e in 3D.",
    "La levetta sinistra o la croce fanno come il joystick sullo schermo: l'eroe su **{N:Joystick}** li segue.",
    "Pulsante A = salto, B = azione, X = corsa: fanno come un dito sui pulsanti del tuo gioco il cui nome comincia con **jump** (o saut), **action**, **run** (o courir). B fa partire anche l'evento **{N:Au bouton Action}**.",
    "In 3D, la levetta destra gira la telecamera."]]]],
  ["h2", "Come faccio un personaggio a pezzi che cammina?", "personnage-morceaux"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Outils}** → **{N:Atelier personnage}**.",
    "**{N:Nouveau : découper mon image (une seule image)}** (un personaggio visto di lato), oppure **{N:Nouveau : j'ai déjà les morceaux (une image par morceau)}**.",
    "Ritaglia i pezzi con il dito (testa, corpo, braccia, gambe), poi metti i cerchi sulle articolazioni: **{N:Poser pour moi}** lo fa per te.",
    "**{N:3 Animer}**: spunta i **{N:Mouvements prêts}** che vuoi (camminare, saltare, attaccare…).",
    "**{N:4 Dans le jeu}**: **{N:Poser dans la scène}** (è animato dal vivo), oppure **{N:Créer les animations}**: animazioni che il **{N:Personnage de plateforme}** riconosce da solo."]]]],
  ["h2", "Come faccio un ritratto che parla e sbatte gli occhi?", "portrait"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Outils}** → **{N:Portrait animé}** → **{N:Nouveau portrait (une image d'un personnage vu de face)}**.",
    "**{N:1 Visage}**: disegna intorno alla testa, agli occhi e alla bocca (oppure **{N:Trouver pour moi}**). **{N:2 Expressions}**: aggiungi felice, triste… con **{N:Nouvelle expression}**.",
    "**{N:4 Dans le jeu}** → **{N:Poser dans la scène}**: sbatte gli occhi, piega la testa e respira da solo.",
    "Nodi: **{N:Faire parler (portrait)}** (la bocca si muove per il tempo scelto), **{N:Changer l'expression (portrait)}**, **{N:Pencher la tête (portrait)}**. Con **{N:Dire une phrase}**, la bocca si muove già da sola."]]]],
  ["h2", "Come faccio guardare o mirare un personaggio verso qualcosa?", "regarder-viser"],
  ["bloc", [["ul", [
    "Per un personaggio dell'**{N:Atelier personnage}** messo nella scena (non una semplice immagine).",
    "**{N:Regarder vers (personnage)}**: gira la testa verso il dito o verso un oggetto (**{N:Objet B}**), senza smettere di camminare.",
    "**{N:Viser avec le bras (personnage)}**: punta il braccio davanti verso il dito o l'oggetto, per sparare o per indicare. Metti « Attivo » su no per fermarlo.",
    "Per una semplice immagine, gira tutto l'oggetto: **{N:Orienter vers}** (una torretta che mira al giocatore)."]]]],
  ["h2", "Come so se l'eroe è a terra o si sta muovendo?", "au-sol-en-mouvement"],
  ["bloc", [["ul", [
    "**{N:Si au sol}**: uscita Vero se l'oggetto sta su un terreno (**{N:Sol / mur}**, piattaforma), Falso se è in aria. Funziona anche in 3D.",
    "**{N:Si en mouvement}**: Vero se l'oggetto si è mosso dall'immagine precedente.",
    "Mettili dopo **{N:À chaque image}** o dopo un tocco: saltare solo a terra, rumore di passi solo quando cammina…"]]]],
  ["h2", "Come faccio tornare l'eroe all'ultima bandiera (checkpoint)?", "checkpoint"],
  ["bloc", [["ol", [
    "Il tuo eroe si chiama **heros**. Crea 2 variabili **posx** e **posy** (**{N:Nombre à virgule}**).",
    "**{N:Au démarrage}** → **{N:Modifier une variable}** (posx, `=heros.x`) → **{N:Modifier une variable}** (posy, `=heros.y`).",
    "Una bandiera con il tag **flag**: **{N:Quand un objet touche un tag}** (heros, flag) → gli stessi due **{N:Modifier une variable}**.",
    "Una **{N:Zone}** proprio in fondo al livello, con il tag **void**: **{N:Quand un objet touche un tag}** (heros, void) → **{N:Déplacer un objet}** (heros, X `=posx`, Y `=posy`).",
    "In 3D è già pronto: metti un **{N:Point de passage}** (**{N:Ajouter}** → **{N:Formes 3D}**) e scegli **{N:Vide autour des sols}** in **{N:Réglages de la scène 3D}**. Un eroe che cade ci torna da solo, e parte **{N:Quand le héros tombe}**."]]]],
  ["h2", "Come faccio un trampolino che manda l'eroe molto in alto?", "trampoline"],
  ["bloc", [["ul", [
    "Metti il trampolino, dagli il tag **trampoline** e il comportamento **{N:Sol / mur}**: l'eroe ci atterra sopra.",
    "**{N:Quand un objet touche un tag}** (hero, trampoline) → **{N:Impulsion (saut)}** (hero, -28).",
    "Un numero negativo va verso l'alto: più è grande, più il salto è alto (un salto **{N:Moyen}** è circa -18).",
    "Per rimbalzare solo quando ci cade sopra: l'impostazione **{N:Côté touché}** dello stesso nodo, messa sul basso."]]]],
  ["tip", "Già spiegato passo dopo passo: [Saltare con un pulsante](guide:faire-sauter-bouton), [Cambiare l'altezza del salto](guide:faire-hauteur-saut), [Animazione che segue il movimento](guide:faire-animations), [Una telecamera che segue l'eroe](guide:faire-camera), [Un gioco visto dall'alto](guide:faire-vue-dessus), [Un oggetto che cade](guide:faire-chute)."]
 ]
}
