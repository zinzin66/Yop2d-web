T = {
 "titre_page": "Domande su immagini, animazioni e strumenti di disegno | Yop2D Next",
 "description": "Creare un'animazione, tagliare un foglio di sprite, togliere lo sfondo, pixel art nitida, tessere, sfondo in parallasse, ombra, sfocatura: le risposte per Yop2D Next.",
 "h1": "Domande su immagini, animazioni e strumenti di disegno",
 "carte": ["Immagini e animazioni", "Animazioni, fogli di sprite, sfondi, tessere, pixel art…"],
 "blocs": [
  ["p", "Risposte brevi alle domande su **immagini**, **animazioni** e **strumenti di disegno** di Yop2D Next. I nomi in **grassetto** sono quelli che vedi sullo schermo."],
  ["tip", "Una parola che non capisci? Guarda [Le parole di Yop2D](guide:glossaire)."],
  ["h2", "Come creo un'animazione (camminare, saltare)?", "creer-animation"],
  ["bloc", [["ol", [
   "Tocca **{N:Ajouter}** → **{N:Outils}** → **{N:Animations}**.",
   "Tocca **+** e dai un nome all'animazione (per esempio **hero_walk**).",
   "Tocca **{N:+ Ajouter des images (plusieurs d'un coup)}**: scegli le immagini in ordine (in **{N:Projet}**, nella Libreria, o **{N:Importer depuis la tablette}**), poi **{N:Valider}**.",
   "Più veloce: un personaggio della **{N:Bibliothèque Yop2D Next}** messo « con le sue animazioni », un foglio di sprite tagliato (domanda seguente) o l'**{N:Atelier personnage}**.",
   "Per farla partire: un comportamento (domanda « dare un nome alle animazioni ») o il nodo **{N:Jouer l'animation}**."]]]],
  ["h2", "Come trasformo un foglio di sprite in un'animazione?", "planche-animation"],
  ["bloc", [["ol", [
   "Tocca **{N:Ajouter}** → **{N:Outils}** → **{N:Découper une planche}**, poi scegli l'immagine grande (o importala).",
   "Regola **{N:Colonnes}** e **{N:Lignes}**: Yop2D propone già un numero. I quadratini vuoti vengono saltati.",
   "Scegli **{N:Une animation par ligne}** (Yop2D propone nomi come walk_down, walk_left; tocca ✎ per cambiarli) oppure **{N:Choisir les images à la main}** (tocca i quadratini in ordine).",
   "Tocca il pulsante **Crea…** (c'è scritto sopra il numero di animazioni): le animazioni compaiono in **{N:Animations}** e nel nodo **{N:Jouer l'animation}**.",
   "Anche: pannello **{N:RESSOURCES}**, scheda **{N:Fichiers}**, tocca l'immagine → **{N:Découper en animations}**."]]]],
  ["h2", "Come do il nome alle animazioni perché partano da sole?", "noms-animations"],
  ["bloc", [["ul", [
   "Con **{N:Personnage de plateforme}**: metti **idle**, **walk**, **jump**, **climb** o **crouch** nel nome (funzionano anche le parole francesi repos, marche, saut, grimpe, accroupi).",
   "Con **{N:Personnage vu de dessus}**: aggiungi la direzione, per esempio **walk_up**, **walk_down**, **walk_left**, **walk_right**.",
   "Più personaggi? Comincia con il nome dell'oggetto: **hero_walk**, **villain_walk**.",
   "Per controllare: **{N:⚙ Comportement de l'objet}**, parte **{N:ANIMATIONS JOUÉES TOUTES SEULES}**. Tocca una riga per scegliere tu un'animazione; **{N:(automatique, par le nom)}** torna alla scelta con il nome.",
   "Ricetta completa: [Animazione che segue il movimento](guide:faire-animations)."]]]],
  ["h2", "Come faccio partire un'animazione con un nodo?", "jouer-animation-noeud"],
  ["bloc", [["ul", [
   "Nodo **{N:Jouer l'animation}**: scegli l'oggetto, l'animazione, la sua velocità (immagini al secondo) e se va in loop. Esempio: **{N:Au démarrage}** → **{N:Jouer l'animation}**.",
   "**{N:Arrêter l'animation}** torna alla prima immagine; **{N:Pause de l'animation}** e **{N:Reprendre l'animation}** la bloccano e la fanno ripartire; **{N:Vitesse de l'animation}** la rende più lenta o più veloce.",
   "Un'animazione fatta partire da un nodo passa prima delle animazioni automatiche del comportamento finché è in corso (comodo per un attacco)."]]]],
  ["h2", "Come tolgo lo sfondo di un'immagine?", "effacer-fond"],
  ["bloc", [["ol", [
   "Tocca **{N:Ajouter}** → **{N:Outils}** → **{N:Retoucher une image}** e scegli l'immagine. Oppure tocca l'oggetto, poi **{N:Retoucher l'image…}** nell'Ispettore.",
   "Strumento **{N:Effacer le fond}**: tocca lo sfondo, diventa trasparente. Regola **{N:Tolérance}** se restano dei bordi.",
   "Finisci con la **{N:Gomme}**, poi **{N:Rogner les bords vides}** per togliere lo spazio vuoto intorno.",
   "**{N:Enregistrer}** sostituisce l'immagine (cambiano anche gli oggetti che la usano); **{N:Enregistrer une copie}** tiene l'originale."]]]],
  ["h2", "Perché la mia pixel art è sfocata?", "pixel-art-flou"],
  ["bloc", [["ul", [
   "Un'immagine piccola che viene ingrandita viene ammorbidita: i pixel diventano sfocati.",
   "Pulsante **{N:Menu}** → **{N:Réglages du jeu}** → spunta **{N:Pixel art : pixels nets}**, poi **{N:Valider}**. I pixel restano quadratini nitidi.",
   "Questa impostazione vale per tutto il progetto: lasciala senza spunta se le tue immagini sono disegnate in alta definizione."]]]],
  ["h2", "Come dipingo erba e fiori con il dito?", "peindre-herbe"],
  ["bloc", [["ol", [
   "In una scena 2D, tocca **{N:Ajouter}** → **{N:Outils}** → **{N:Pinceau de décor}**.",
   "**{N:Ajouter des images…}**: erba, fiori, sassolini. Toccane una o più (vengono mescolate).",
   "Un dito = dipingere, due dita = spostare e zoomare. **{N:Gomme}** per togliere. Scegli **{N:Devant}** o **{N:Derrière}** i personaggi.",
   "Tocca **{N:Terminé}**: tutto quello che hai dipinto diventa un solo oggetto **{N:Décor peint}**. Non blocca niente, a meno che spunti **{N:Bloque les personnages}**."]]]],
  ["h2", "Come faccio muovere un albero nel vento?", "arbre-vent"],
  ["bloc", [["ol", [
   "Tocca **{N:Ajouter}** → **{N:Outils}** → **{N:Animer un décor}**, poi scegli l'immagine dell'albero (o una bandiera, una fiamma…).",
   "Passo **{N:1 Squelette}**: **{N:Poser pour moi}** mette delle catene di ossa. Il 1° punto resta attaccato, la punta si muove di più.",
   "Passo **{N:3 Animer}**: scegli il movimento (**{N:Balancer au vent}**, **{N:Drapeau, tissu}**, **{N:Flamme, bougie}**…).",
   "Passo **{N:4 Dans le jeu}**: spunta **{N:Bouge dès le départ du jeu}** (altrimenti resta fermo), poi **{N:Poser dans la scène}**."]]]],
  ["h2", "Come faccio uno sfondo a tessere?", "decor-tuiles"],
  ["bloc", [["ol", [
   "In una scena 2D, tocca **{N:Ajouter}** → **{N:Décors}** → **{N:Décor en tuiles}**: si apre la finestra **{N:Configurer les tuiles}**.",
   "**{N:Changer d'image}**: scegli l'immagine piena di tessere. Controlla **{N:Taille d'une case}** (Yop2D spesso la indovina) e la **{N:Taille de la carte (en cases)}**.",
   "**{N:Marquer les tuiles solides}**: tocca le tessere che bloccano il giocatore (terreno, muri), diventano arancioni. Poi **{N:Valider}**.",
   "Nell'Ispettore, tocca **{N:Peindre}**: metti le tessere con il dito (**{N:Gomme}**, **{N:Rectangle}**, **{N:Remplir}**, **{N:Pipette}**)."]]]],
  ["h2", "Come importo un livello fatto con Tiled?", "niveau-tiled"],
  ["bloc", [["ul", [
   "Metti il livello (.tmx o .tmj) e le sue immagini di tessere in un **.zip**.",
   "In una scena 2D: **{N:Ajouter}** → **{N:Fichiers}** → **{N:Niveau Tiled}**, poi scegli lo zip.",
   "Ogni livello di tessere diventa un **{N:Décor en tuiles}**. Le tessere con una proprietà « solid » o « collision » diventano solide. I livelli di oggetti diventano zone, con il loro tipo come tag."]]]],
  ["h2", "Come faccio muovere un oggetto a passi (movimento)?", "mouvement-etapes"],
  ["bloc", [["ol", [
   "Tocca **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un mouvement}**, poi scegli l'**{N:Objet de la scène}** da muovere.",
   "Tocca **{N:+ Étape}**, poi trascina l'oggetto dove deve essere in questo passo. Regola **{N:Durée jusqu'à l'étape suivante}** e l'**{N:Allure}** (anche rotazione, dimensione, trasparenza).",
   "**{N:Voir}** mostra il risultato; **{N:Boucle}** lo fa ricominciare. Tocca **{N:Enregistrer}** e dagli un nome.",
   "Nel **{N:Blueprint}**: **{N:Jouer le mouvement (étapes)}** (oggetto + nome del movimento). **{N:Arrêter le mouvement}** lo ferma dov'è.",
   "Per una semplice piattaforma che va avanti e indietro: [Una piattaforma che si muove](guide:faire-plateforme-mobile)."]]]],
  ["h2", "Come faccio uno sfondo che scorre più piano (parallasse)?", "fond-parallaxe"],
  ["bloc", [["ul", [
   "Ti serve una telecamera che si muove: [Una telecamera che segue l'eroe](guide:faire-camera).",
   "Poi **{N:Au démarrage}** → **{N:Défilement du décor (profondeur)}**: scegli l'oggetto dello sfondo (montagne, cielo) e scrivi **0.5**. Scorre due volte più piano: sembra lontano.",
   "**1** = normale; più piccolo = più lontano (**0** = attaccato allo schermo); più grande di 1 = davanti, in primo piano.",
   "Aggiungi un nodo per ogni livello dello sfondo (per esempio 0.2 per il cielo, 0.5 per le montagne)."]]]],
  ["h2", "Come metto un'ombra sotto un oggetto?", "ombre-objet"],
  ["bloc", [["ul", [
   "Nodo **{N:Ombre sous l'objet}**: un'ombra morbida sotto l'oggetto, che lo segue quando si muove. Esempio: **{N:Au démarrage}** → **{N:Ombre sous l'objet}** sull'eroe.",
   "Regoli la sua forza, la sua larghezza e la sua altezza. Per toglierla: lo stesso nodo con **no**.",
   "Con un tag, tutti gli oggetti del tag ricevono la loro ombra in una volta."]]]],
  ["h2", "Come rendo sfocata un'immagine (sfondo)?", "image-floue"],
  ["bloc", [["ul", [
   "Nodo **{N:Flou de l'objet}**: una leggera sfocatura (da 3 a 6) sullo sfondo lontano dà profondità. **0** = di nuovo nitido. Con un tag, tutto il gruppo diventa sfocato.",
   "Per una sfocatura sempre presente, dentro l'immagine stessa: **{N:Retoucher une image}** → **{N:Contour, ombre, flou…}** → **{N:Flou}**."]]]],
  ["tip", "Per un eroe che cammina, salta e si ferma con l'animazione giusta: [Animazione che segue il movimento](guide:faire-animations)."]
 ]
}
