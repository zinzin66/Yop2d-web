T = {
 "titre_page": "Domande sul 3D | Yop2D Next",
 "description": "Fare un gioco 3D con Yop2D Next: primo gioco, telecamera, cielo, scenario a blocchi, modelli importati e animati, nemici, luci, auto, gioco più fluido sul telefono.",
 "h1": "Domande sul 3D",
 "carte": ["Domande sul 3D", "Telecamera, cielo, modelli, nemici, auto…"],
 "blocs": [
  ["p", "Il 3D è la grande novità di Yop2D Next. Crei una scena 3D con **{N:Nouvelle scène}** → **{N:Scène 3D}**. Le impostazioni di tutta la scena (telecamera, cielo, comandi, minimappa, qualità…) sono dietro il pulsante ⚙ **{N:Scène}**, in cima all'**{N:INSPECTEUR}**: la finestra **{N:Réglages de la scène 3D}**."],
  ["tip", "L'**eroe** è l'oggetto che il giocatore comanda: un oggetto con il comportamento **{N:Personnage à la 3e personne}** o **{N:Véhicule (voiture, kart… conduit au joystick)}**. Una parola che non capisci? Guarda [Le parole di Yop2D](guide:glossaire)."],

  ["h2", "Come faccio il mio primo gioco 3D?", "premier-jeu-3d"],
  ["bloc", [["ol", [
    "Pannello **{N:RESSOURCES}**, parte **{N:SCÈNES}**: **{N:Nouvelle scène}** → **{N:Scène 3D}**, dagli un nome, poi **{N:Créer}**.",
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Sol (plaque)}** → **{N:Ajouter}**: il terreno.",
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Chevalier animé}**: il primo personaggio che metti diventa l'**eroe** (joystick, salto, telecamera che lo segue).",
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Pièce à ramasser}**, più volte. Nel **{N:Blueprint}**: **{N:Quand un objet touche un tag}** (Oggetto **{N:Chevalier}**, Tag **piece**) → **{N:Détruire un objet}** (Oggetto **{N:L'objet impliqué (l'objet touché)}**).",
    "**{N:Jouer}**: joystick a sinistra, pulsante di salto a destra, un dito in qualsiasi altro punto gira la telecamera."]],
   ["tip", "Perché il gioco finito parta da questa scena: toccala di nuovo nella lista delle scene → **{N:Scène de départ du jeu}**."]]],

  ["h2", "Come sposto, giro o ridimensiono un oggetto 3D nell'editor?", "deplacer-objet-3d"],
  ["bloc", [["ul", [
    "Tocca l'oggetto: in basso nella vista appare una barra: **{N:Glisser}** (lungo il terreno), **{N:Hauteur}** (su, giù), **{N:Tourner}**, **{N:Taille}**, **{N:Au sol}** (lo rimette a terra), **{N:Copier}**.",
    "Accendi uno strumento, poi fai scorrere un dito in qualsiasi punto della vista: l'oggetto segue. Con **{N:Tourner}**, il pulsante **{N:Crans 15°}** gira a piccoli scatti.",
    "I numeri esatti sono nell'Ispettore: **{N:Position (cm)}**, **{N:Rotation (degrés)}**, **{N:Taille}**. 100 cm = 1 metro; Y = altezza.",
    "Senza strumento: un dito sullo spazio vuoto gira intorno alla scena, due dita fanno lo zoom e spostano la vista. Più oggetti insieme: pulsante **{N:Choisir}**."]]]],

  ["h2", "Come costruisco uno scenario blocco per blocco?", "decor-en-blocs"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Décor en blocs}**: c'è già un pavimento d'erba di 16 × 16.",
    "Nell'Ispettore, tocca **{N:Construire…}**: la finestra **{N:Construire le décor en blocs}** mostra il pavimento visto dall'alto e un'anteprima 3D.",
    "Scegli un blocco in **{N:Blocs}** (erba, terra, pietra, legno, rampa, scale) e uno strumento: **{N:Poser}**, **{N:Rectangle}**, **{N:Remplir}**, **{N:Gomme}**, **{N:Pipette}**. Tocca le caselle.",
    "**−** e **+** cambiano il piano: sali di un piano per costruire un muro, una torre, un ponte.",
    "**{N:Nouveau bloc…}**: la tua forma (**{N:Cube}**, **{N:Demi-bloc}**, **{N:Rampe}**, **{N:Marches}**) e la sua **{N:Matière}**, oppure **{N:Ou un modèle de la bibliothèque 3D}**. **{N:Taille du décor}**: colonne, righe, piani."]],
   ["tip", "Tutto è solido: l'eroe ci cammina sopra e sale su rampe e scale."]]],

  ["h2", "Come faccio un terreno con le colline?", "terrain-collines"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Terrain}**: un terreno d'erba di 40 m con le colline. (Anche in **{N:RESSOURCES}**, scheda **{N:Objets}**.)",
    "Ispettore, parte **{N:RELIEF}**: **{N:Hauteur des collines (mètres)}** (0 = tutto piatto), **{N:Taille des collines}** (**{N:Petites}**, **{N:Moyennes}**, **{N:Grandes}**), **{N:Taille du terrain (mètres)}**. **{N:Nouvelle forme au hasard}** disegna altre colline.",
    "Parte **{N:MATIÈRE}**: **{N:Herbe}**, **{N:Sable}**, **{N:Neige}**, **{N:Terre}**… L'eroe, i nemici e le auto salgono e scendono dalle colline.",
    "Nella stessa famiglia: **{N:Rampe}**, **{N:Escalier}**, **{N:Eau}**."]]]],

  ["h2", "Come importo un modello 3D (.glb, .fbx, .obj)?", "importer-modele-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Importer un modèle 3D}** → **{N:Ajouter}**: la finestra **{N:Modèles 3D}** si apre su **{N:Mes modèles}**. Tocca **{N:Importer}** e scegli il file sul tuo tablet.",
    "**.glb** è il migliore (un solo file con le sue texture). Vanno bene anche: .gltf, .fbx, .obj, oppure un **.zip** che contiene il modello e le sue texture.",
    "Il modello va in **{N:Mes modèles}**: toccalo per metterlo nella scena. Lo trovi anche in **{N:RESSOURCES}** → **{N:Objets}** → **{N:Mes modèles}**.",
    "Al massimo 40 MB. Yop2D ti avvisa se il modello è molto dettagliato: per un personaggio, punta a 5.000-30.000 triangoli.",
    "Il tuo personaggio cammina di lato o all'indietro? Ispettore, riga **{N:Devant du modèle}**: prova **{N:Gauche}**, **{N:Droite}** o **{N:Derrière}**."]]]],

  ["h2", "Come animo un personaggio 3D che ho importato?", "animer-modele-importe"],
  ["bloc", [["ol", [
    "Importa il tuo modello e mettilo nella scena (domanda qui sopra). Toccalo: nell'Ispettore, la riga **{N:Animations}** dice quante ne ha. Un modello senza animazioni resta fermo.",
    "Tocca **{N:Animations}**: si apre la finestra **{N:Animations du modèle}**. Per ogni momento (**{N:Repos (immobile)}**, **{N:Marche}**, **{N:Course}**, **{N:Saut (départ)}**, **{N:En l'air}**, **{N:Atterrissage}**, **{N:Attaque}**), scegli una delle animazioni del modello, **{N:Aucune}** o **{N:Automatique}** (Yop2D indovina dal nome inglese: idle, walk, run, jump…).",
    "Dagli un comportamento (parte **{N:Comportement}**, riga **{N:Comment il bouge}**): **{N:Personnage à la 3e personne}**, **{N:Ennemi qui poursuit le héros}**… Poi fa partire da solo l'animazione giusta quando cammina, corre o salta.",
    "Un'animazione in un momento preciso (salutare, ballare, colpire): nodo **{N:Jouer une animation du modèle (3D)}**. Scegli prima l'**{N:Objet}**, poi l'**{N:Animation}** nella lista; **{N:En boucle}** se deve ripetersi. Senza ripetizione, dopo torna alle sue animazioni di sempre."]]]],

  ["h2", "Come scelgo la telecamera: dietro l'eroe, dai suoi occhi o vista dall'alto?", "choisir-camera"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** (in cima all'Ispettore) → parte **{N:CAMÉRA DU HÉROS}**: **{N:Derrière le héros}** (terza persona), **{N:Par ses yeux}** (prima persona) o **{N:Vue de dessus}**. **{N:Distance}**: 0 = secondo la grandezza dell'eroe.",
    "Queste scelte funzionano solo se la scena ha un **eroe** (**{N:Personnage à la 3e personne}** o **{N:Véhicule (voiture, kart… conduit au joystick)}**). Senza eroe, il gioco tiene la vista dell'editor: **{N:Vue}** → **{N:Utiliser cette vue pour le jeu}**.",
    "Durante il gioco: nodo **{N:Caméra 3D du héros}** (per esempio: dai suoi occhi quando entra in una casa). Altre telecamere: **{N:Caméra qui suit un objet (3D)}**, **{N:Caméra libre (3D)}**."]]]],

  ["h2", "Come aggiungo i pulsanti Salta, Corri e Azione in 3D?", "boutons-sauter-courir-action"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → parte **{N:COMMANDES DU HÉROS}**, scelta **{N:Toutes prêtes}**: Yop2D mette il joystick e i pulsanti durante il gioco.",
    "Spunta **{N:Bouton Sauter}** (già spuntato), **{N:Bouton Action (attaque, parler, ouvrir…)}**, **{N:Bouton Courir (tenir appuyé)}**. Regola anche **{N:Taille du joystick}**, **{N:Taille des boutons}**, **{N:Joystick à droite (gaucher)}**, **{N:Transparence}**.",
    "Il pulsante Azione fa partire l'evento **{N:Au bouton Action}** nel Blueprint, con un'animazione a tua scelta: **{N:Coup (épée, poing)}**, **{N:Lancer un sort}** o **{N:Aucune animation}**.",
    "I tuoi pulsanti: scelta **{N:Celles de mon HUD}**. Metti un **{N:Joystick}** e dei pulsanti nella tua scena HUD, e chiama i pulsanti Jump, Run, Action."]]]],

  ["h2", "Come cambio il cielo, l'ora del giorno e la nebbia?", "ciel-heure-brouillard"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:Réglages de la scène 3D}**: la scena cambia dal vivo lì accanto.",
    "**{N:MOMENT DE LA JOURNÉE}**: **{N:Matin}**, **{N:Midi}**, **{N:Soir}**, **{N:Nuit}** regolano il sole, la luce e il cielo in un colpo solo. Poi sistema **{N:SOLEIL}** e **{N:LUMIÈRE D'AMBIANCE}** se vuoi.",
    "**{N:CIEL}**: **{N:Ciel dégradé}**, **{N:Couleur unie}** o **{N:Image}** (un'immagine larga il doppio di quanto è alta, come una foto panoramica).",
    "**{N:BROUILLARD}**: **{N:Épaisseur}** (0 % = niente) e **{N:Couleur du brouillard}**.",
    "Durante il gioco: nodo **{N:Ambiance 3D}** (scende la notte quando l'eroe entra nella foresta)."]]]],

  ["h2", "Come aggiungo una minimappa?", "mini-carte"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → parte **{N:MINI-CARTE}**: **{N:En haut à gauche}** o **{N:En haut à droite}** (**{N:Aucune}** per toglierla).",
    "Durante il gioco, una piccola mappa rotonda vista dall'alto mostra 25 m intorno all'eroe: scenario in grigio, nemici in rosso, monete in giallo, checkpoint in blu.",
    "Appare solo durante il gioco, non nell'editor."]]]],

  ["h2", "Come raccolgo le monete in 3D?", "ramasser-3d"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Pièce à ramasser}**: una moneta d'oro che gira, ci si può passare attraverso, con il tag **piece**. Mettine diverse (**{N:Copier}** nella barra in basso).",
    "Blueprint: **{N:Quand un objet touche un tag}**: Oggetto = il tuo eroe (per esempio **{N:Chevalier}**), **{N:Tag (famille d'objets touchée)}** **piece**.",
    "→ **{N:Détruire un objet}**: Oggetto **{N:L'objet impliqué (l'objet touché)}** → **{N:Ajouter à une variable}**: variabile **score**, 1."]],
   ["tip", "Crei la variabile **score** in **{N:VARIABLES DU JEU}**: guarda [Creare e usare una variabile](guide:faire-variable). Per mostrarla, guarda la domanda sull'HUD qui sotto."]]],

  ["h2", "Come faccio un nemico 3D che fa la ronda e attacca?", "ennemi-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Squelette ennemi}**: fa la sua ronda, corre verso l'eroe quando lo vede e attacca da vicino. Ha già il tag **ennemi**.",
    "Ispettore, parte **{N:Comportement}**: **{N:Vitesse (mètres par seconde)}**, **{N:Il voit le héros à (mètres, 0 = toujours)}**, **{N:Il attaque à (mètres, 0 = jamais)}**, **{N:Une attaque toutes les (secondes)}**, **{N:Longueur de sa ronde (mètres, 0 = reste à sa place)}**. Cammina nella direzione in cui guarda: cambia il 2° numero (Y) di **{N:Rotation (degrés)}**.",
    "Quando attacca, parte l'evento **{N:Quand un ennemi attaque}**: collegalo a **{N:Ajouter à une variable}** (vite, -1).",
    "Qualsiasi modello può diventare un nemico: **{N:Comment il bouge}** → **{N:Ennemi qui poursuit le héros}**, oppure **{N:Ennemi qui patrouille (va-et-vient)}** (avanti e indietro in linea retta, senza inseguire)."]]]],

  ["h2", "Come impedisco all'eroe di cadere nel vuoto (o lo lascio cadere)?", "tomber-dans-le-vide"],
  ["bloc", [["ul", [
    "All'inizio, una scena 3D ha un pavimento invisibile dappertutto: non si cade mai, anche senza terreno.",
    "Per un gioco con dei buchi: ⚙ **{N:Scène}** → parte **{N:SOL}** → **{N:Vide autour des sols}**. Un eroe che esce dal terreno cade. **{N:Sol invisible partout}** rimette il pavimento invisibile.",
    "Torna all'ultimo **{N:Point de passage}** che ha toccato (**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Point de passage}**), altrimenti al suo posto di partenza.",
    "A ogni caduta, parte l'evento **{N:Quand le héros tombe}**: collegalo a **{N:Ajouter à une variable}** (vite, -1)."]]]],

  ["h2", "Come mostro un punteggio o le vite (un HUD) in un gioco 3D?", "hud-3d"],
  ["bloc", [["ol", [
    "Pannello **{N:RESSOURCES}**, parte **{N:SCÈNES}**: **{N:Nouvelle scène}** → **{N:Scène 2D}**, chiamala **HUD**. Aggiungi un testo (**{N:Ajouter}** → **{N:Textes}** → **{N:Texte}**) chiamato **score_label**.",
    "Blueprint dell'HUD: **{N:Quand une variable change}** (variabile **score**) → **{N:Modifier un texte}**: Oggetto **score_label**, `=score`.",
    "Blueprint della scena 3D: **{N:Au démarrage}** → **{N:Ouvrir un HUD}**: Scena **HUD**.",
    "**{N:Jouer}**: l'HUD appare sopra il 3D, e il testo cambia a ogni punto vinto."]],
   ["tip", "Una barra della vita sopra un personaggio 3D, senza HUD: Ispettore, parte **{N:Vie}**, **{N:Au-dessus de lui (pendant le jeu)}** → **{N:Barre de vie}**."]]],

  ["h2", "Come aggiungo una lampada, una torcia o un faro?", "lumieres-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Lumières}**: **{N:Lampe}** (luce rotonda), **{N:Torche}** (fiamma), **{N:Projecteur}** (cono di luce). Anche in **{N:RESSOURCES}**, scheda **{N:Objets}**.",
    "Ispettore, parte **{N:LUMIÈRE}**: **{N:Sorte}**, **{N:Force (%)}**, **{N:Portée (m)}**, **{N:Vacille comme une flamme}**; più in alto, il suo **{N:Couleur}**.",
    "Una luce si vede meglio di notte: ⚙ **{N:Scène}** → **{N:MOMENT DE LA JOURNÉE}** → **{N:Nuit}**. Un faro illumina verso il basso: giralo (**{N:Rotation (degrés)}**, X o Z). Non più di 8 luci vicine tra loro.",
    "Durante il gioco: nodo **{N:Régler une lumière (3D)}**: **{N:Allumer}**, **{N:Éteindre}**, colore, forza, portata, piano piano con una durata."]]]],

  ["h2", "Come cambio il materiale di un oggetto (erba, legno, metallo, acqua)?", "matiere-3d"],
  ["bloc", [["ul", [
    "Tocca una forma (cubo, palla, pavimento, rampa, terreno…): Ispettore, parte **{N:MATIÈRE}**: **{N:Couleur unie}**, **{N:Herbe}**, **{N:Pierre}**, **{N:Sable}**, **{N:Bois}**, **{N:Briques}**, **{N:Terre}**, **{N:Neige}**, **{N:Métal}**. **{N:Taille du motif (mètres)}** rende il disegno più grande o più fitto.",
    "**{N:Brille (éclaire autour de lui)}**: per una palla magica, un cristallo, una lampada.",
    "L'acqua è un oggetto a parte: **{N:Ajouter}** → **{N:Formes 3D}** → **{N:Eau}** (una superficie trasparente con le onde; l'eroe ci si muove più piano).",
    "Durante il gioco, o su un modello importato: nodo **{N:Matière d'un objet (3D)}** (lucido o opaco, metallo, luce propria)."]]]],

  ["h2", "Come metto una spada in mano al personaggio?", "epee-dans-la-main"],
  ["bloc", [["ol", [
    "Metti la spada nella scena: **{N:Ajouter}** → **{N:Bibliothèque 3D}** → scheda **{N:Armes}** (spada, spadone, scudi), o un modello importato. Girala nell'editor come deve essere tenuta.",
    "Blueprint: **{N:Au démarrage}** → **{N:Accrocher à une main (3D)}**: Oggetto = la spada, **{N:Objet B}** = il personaggio (un modello 3D animato), **{N:Comment}**: **{N:Accrocher}**, **{N:Où}**: **{N:Main droite}**.",
    "La spada segue ogni movimento del personaggio. Altri posti: **{N:Main gauche}**, **{N:Tête}** (un cappello), **{N:Dos}** (uno zaino), **{N:Pied droit}**, **{N:Pied gauche}**.",
    "Per staccarla: lo stesso nodo con **{N:Comment}**: **{N:Décrocher}**. Se la mano non viene trovata: scrivi il nome dell'osso in **{N:Nom exact de l'os (facultatif)}**."]]]],

  ["h2", "Come faccio una telecamera da film (una breve scena)?", "camera-cinema"],
  ["bloc", [["ul", [
    "Nodo **{N:Caméra cinéma (3D)}**: **{N:Objet}** = quello che vuoi mostrare (una porta che si apre, un boss che arriva), **{N:Durée (secondes)}**, **{N:Distance (mètres)}**, **{N:Hauteur (mètres)}**. Poi la telecamera torna da sola sull'eroe.",
    "**{N:Le héros attend}** = sì: il giocatore non può muoversi in quel momento. I nodi dopo partono alla fine.",
    "Esempio: l'eroe tocca una leva → **{N:Bouger en douceur (3D)}** (la porta sale) → **{N:Caméra cinéma (3D)}** sulla porta.",
    "Più inquadrature: **{N:Caméra à la place d'un objet (3D)}** (piccoli oggetti nascosti fanno da telecamera) o **{N:Caméra libre (3D)}**. **{N:Caméra 3D du héros}** poi ridà la telecamera all'eroe."]]]],

  ["h2", "Come so cosa c'è davanti a un oggetto (o se vede l'eroe)?", "devant-un-objet"],
  ["bloc", [["ul", [
    "**{N:Rayon : qu'y a-t-il devant ? (3D)}**: un raggio invisibile parte dall'oggetto (**{N:Direction}**: **{N:Devant}**, **{N:Derrière}**, **{N:À gauche}**, **{N:À droite}**, **{N:En haut}**, **{N:En bas}**) fino alla **{N:Portée (mètres)}**. Uscita **{N:Touche quelque chose}**: l'oggetto colpito diventa l'oggetto coinvolto; altrimenti **{N:Rien}**.",
    "**{N:Seulement les objets du tag (vide = tout)}**: gli altri oggetti vengono ignorati (un muro davanti? un colpo laser?).",
    "**{N:Si l'objet en voit un autre (3D)}**: l'oggetto vede **{N:Objet B}**? Abbastanza vicino, nel suo **{N:Champ de vision (degrés, 360 = tout autour)}**, non nascosto dietro un muro (**{N:Les murs cachent la vue}**). Uscite **{N:Le voit}** / **{N:Ne le voit pas}**.",
    "Mettili dopo **{N:À chaque image}** per controllare sempre (una guardia che dà l'allarme). Tutti gli oggetti intorno: **{N:Pour chaque objet proche (3D)}**."]]]],

  ["h2", "Come faccio un gioco di auto in 3D?", "jeu-de-voiture"],
  ["bloc", [["ul", [
    "Il modo più facile: **{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Voiture}**. Diventa l'eroe se non ce n'è ancora uno: joystick in alto = accelera, in basso = frena e poi va indietro, sinistra / destra = sterza. La telecamera si mette dietro di lei.",
    "Ispettore: **{N:Vitesse maxi (mètres par seconde)}** e **{N:Maniabilité (%)}**. Il tuo modello di auto: **{N:Comment il bouge}** → **{N:Véhicule (voiture, kart… conduit au joystick)}**.",
    "Aggiungi un **{N:Terrain}** con le colline, qualche **{N:Caisse qui tombe}** e **{N:Ballon qui rebondit}**: l'auto li spinge.",
    "Esempi da aprire: schermata iniziale → **{N:Exemples de jeux}** → **{N:Slalom en voiture}**, **{N:Course dans les collines}**.",
    "Per guidare qualcos'altro (una biglia, un'astronave): **{N:Déplacer au joystick (3D)}** e **{N:Caméra qui suit un objet (3D)}**, con un **{N:Joystick}** nell'HUD."]]]],

  ["h2", "Come rendo il mio gioco 3D più fluido su un telefono piccolo?", "jeu-3d-fluide"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:NIVEAU DE QUALITÉ}**: **{N:Bas}** (così parte ogni nuova scena 3D). E poi: **{N:OMBRES}** **{N:Aucune}**, **{N:DISTANCE D'AFFICHAGE}** **{N:Proche}**, **{N:LUMIÈRE}** **{N:Simple (rapide)}**.",
    "Parte **{N:QUALITÉ}**: spunta **{N:Limiter à 30 images par seconde}** (più regolare, il telefono si scalda meno) e abbassa **{N:Finesse de l'image}**.",
    "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Qualité de l'image 3D}**: **{N:Automatique}** abbassa la nitidezza solo se il dispositivo del giocatore non ce la fa. **{N:Bouton ⚙ du joueur (scènes 3D)}**: è il giocatore a scegliere **{N:Bas}**, **{N:Moyen}** o **{N:Haut}**.",
    "Meno oggetti e personaggi animati, modelli meno dettagliati. L'indicatore **{N:Charge}** dell'editor 3D ti dice se la tua scena è troppo pesante per il tuo dispositivo (verde, arancione, rosso): toccalo per avere consigli."]]]],

  ["tip", "Non funziona come previsto? Guarda [Il mio gioco non funziona](guide:depannage) e [Dove trovo…?](guide:ou-trouver)."]
 ]
}
