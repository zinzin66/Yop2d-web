# Questions « 3D » pour Yop2D Next (fiches T-1 à T-20 et DC-4 de PROPOSITION_FICHES.md). Voir CONSIGNES.md.
T = {}
T["fr"] = {
 "titre_page": "Questions sur la 3D | Yop2D Next",
 "description": "Faire un jeu 3D avec Yop2D Next : premier jeu, caméra, ciel, décor en blocs, modèles importés et animés, ennemis, lumières, voiture, jeu plus fluide.",
 "h1": "Questions sur la 3D",
 "carte": ["Questions sur la 3D", "Caméra, ciel, modèles, ennemis, voiture…"],
 "blocs": [
  ["p", "La 3D est la grande nouveauté de Yop2D Next. Une scène 3D se crée avec **{N:Nouvelle scène}** → **{N:Scène 3D}**. Les réglages de toute la scène (caméra, ciel, commandes, mini-carte, qualité…) sont derrière le bouton ⚙ **{N:Scène}**, en haut de l'**{N:INSPECTEUR}** : la fenêtre **{N:Réglages de la scène 3D}**."],
  ["tip", "Le **héros**, c'est l'objet que le joueur dirige : un objet avec le comportement **{N:Personnage à la 3e personne}** ou **{N:Véhicule (voiture, kart… conduit au joystick)}**. Un mot que tu ne comprends pas ? Voir [Les mots de Yop2D](guide:glossaire)."],

  ["h2", "Comment faire mon premier jeu 3D ?", "premier-jeu-3d"],
  ["bloc", [["ol", [
    "Panneau **{N:RESSOURCES}**, partie **{N:SCÈNES}** : **{N:Nouvelle scène}** → **{N:Scène 3D}**, donne-lui un nom, puis **{N:Créer}**.",
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Sol (plaque)}** → **{N:Ajouter}** : le sol.",
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Chevalier animé}** : le premier personnage posé devient le **héros** (joystick, saut, caméra qui le suit).",
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Pièce à ramasser}**, plusieurs fois. Dans le **{N:Blueprint}** : **{N:Quand un objet touche un tag}** (Objet **{N:Chevalier}**, Tag **piece**) → **{N:Détruire un objet}** (Objet **{N:L'objet impliqué (l'objet touché)}**).",
    "**{N:Jouer}** : joystick à gauche, bouton de saut à droite, un doigt ailleurs fait tourner la caméra."]],
   ["tip", "Pour que le jeu créé commence par cette scène : touche-la encore dans la liste des scènes → **{N:Scène de départ du jeu}**."]]],

  ["h2", "Comment déplacer, tourner ou agrandir un objet en 3D dans l'éditeur ?", "deplacer-objet-3d"],
  ["bloc", [["ul", [
    "Touche l'objet : une barre apparaît en bas de la vue : **{N:Glisser}** (sur le sol), **{N:Hauteur}** (monter, descendre), **{N:Tourner}**, **{N:Taille}**, **{N:Au sol}** (le reposer par terre), **{N:Copier}**.",
    "Allume un outil, puis fais glisser un doigt n'importe où dans la vue : l'objet suit. Avec **{N:Tourner}**, le bouton **{N:Crans 15°}** tourne par petits sauts.",
    "Les nombres exacts sont dans l'Inspecteur : **{N:Position (cm)}**, **{N:Rotation (degrés)}**, **{N:Taille}**. 100 cm = 1 mètre ; Y = la hauteur.",
    "Sans outil : un doigt dans le vide tourne autour de la scène, deux doigts zooment et déplacent la vue. Plusieurs objets d'un coup : bouton **{N:Choisir}**."]]]],

  ["h2", "Comment construire un décor bloc par bloc ?", "decor-en-blocs"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Décor en blocs}** : un sol d'herbe de 16 × 16 cases est déjà posé.",
    "Dans l'Inspecteur, touche **{N:Construire…}** : la fenêtre **{N:Construire le décor en blocs}** montre l'étage vu de dessus et un aperçu 3D.",
    "Choisis un bloc dans **{N:Blocs}** (herbe, terre, pierre, bois, rampe, marches) et un outil : **{N:Poser}**, **{N:Rectangle}**, **{N:Remplir}**, **{N:Gomme}**, **{N:Pipette}**. Touche les cases.",
    "**−** et **+** changent d'étage : monte d'un étage pour poser un mur, une tour, un pont.",
    "**{N:Nouveau bloc…}** : ta propre forme (**{N:Cube}**, **{N:Demi-bloc}**, **{N:Rampe}**, **{N:Marches}**) et sa **{N:Matière}**, ou **{N:Ou un modèle de la bibliothèque 3D}**. **{N:Taille du décor}** : colonnes, lignes, étages."]],
   ["tip", "Tout est solide : le héros marche dessus, monte les rampes et les marches."]]],

  ["h2", "Comment faire un terrain avec des collines ?", "terrain-collines"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Terrain}** : un terrain d'herbe de 40 m avec des collines. (Aussi dans **{N:RESSOURCES}**, onglet **{N:Objets}**.)",
    "Inspecteur, partie **{N:RELIEF}** : **{N:Hauteur des collines (mètres)}** (0 = tout plat), **{N:Taille des collines}** (**{N:Petites}**, **{N:Moyennes}**, **{N:Grandes}**), **{N:Taille du terrain (mètres)}**. **{N:Nouvelle forme au hasard}** dessine d'autres collines.",
    "Partie **{N:MATIÈRE}** : **{N:Herbe}**, **{N:Sable}**, **{N:Neige}**, **{N:Terre}**… Le héros, les ennemis et les voitures montent et descendent les collines.",
    "Dans la même famille : **{N:Rampe}**, **{N:Escalier}**, **{N:Eau}**."]]]],

  ["h2", "Comment importer un modèle 3D (.glb, .fbx, .obj) ?", "importer-modele-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Importer un modèle 3D}** → **{N:Ajouter}** : la fenêtre **{N:Modèles 3D}** s'ouvre sur **{N:Mes modèles}**. Touche **{N:Importer}** et choisis le fichier sur la tablette.",
    "**.glb** conseillé (un seul fichier avec ses textures). Marchent aussi : .gltf, .fbx, .obj, ou un **.zip** qui contient le modèle et ses textures.",
    "Le modèle arrive dans **{N:Mes modèles}** : touche-le pour le poser dans la scène. Tu le retrouves aussi dans **{N:RESSOURCES}** → **{N:Objets}** → **{N:Mes modèles}**.",
    "Pas plus de 40 Mo. Yop2D prévient si le modèle est très détaillé : pour un personnage, vise 5 000 à 30 000 triangles.",
    "Ton personnage marche de côté ou à reculons ? Inspecteur, ligne **{N:Devant du modèle}** : essaie **{N:Gauche}**, **{N:Droite}** ou **{N:Derrière}**."]]]],

  ["h2", "Comment animer un personnage 3D que j'ai importé ?", "animer-modele-importe"],
  ["bloc", [["ol", [
    "Importe ton modèle et pose-le (question au-dessus). Touche-le : dans l'Inspecteur, la ligne **{N:Animations}** dit combien il en a. Un modèle sans animation reste immobile.",
    "Touche **{N:Animations}** : la fenêtre **{N:Animations du modèle}** s'ouvre. Pour chaque moment (**{N:Repos (immobile)}**, **{N:Marche}**, **{N:Course}**, **{N:Saut (départ)}**, **{N:En l'air}**, **{N:Atterrissage}**, **{N:Attaque}**), choisis une animation du modèle, **{N:Aucune}** ou **{N:Automatique}** (Yop2D devine d'après le nom anglais : idle, walk, run, jump…).",
    "Donne-lui un comportement (partie **{N:Comportement}**, ligne **{N:Comment il bouge}**) : **{N:Personnage à la 3e personne}**, **{N:Ennemi qui poursuit le héros}**… Il joue alors tout seul la bonne animation quand il marche, court ou saute.",
    "Une animation à un moment précis (salut, danse, coup) : nœud **{N:Jouer une animation du modèle (3D)}**. Choisis d'abord l'**{N:Objet}**, puis l'**{N:Animation}** dans la liste ; **{N:En boucle}** si elle doit recommencer. Sans boucle, il reprend ensuite ses animations habituelles."]]]],

  ["h2", "Comment choisir la caméra : derrière le héros, par ses yeux ou vue de dessus ?", "choisir-camera"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** (en haut de l'Inspecteur) → partie **{N:CAMÉRA DU HÉROS}** : **{N:Derrière le héros}** (3e personne), **{N:Par ses yeux}** (1re personne) ou **{N:Vue de dessus}**. **{N:Distance}** : 0 = selon la taille du héros.",
    "Ces choix ne marchent que s'il y a un **héros** dans la scène (**{N:Personnage à la 3e personne}** ou **{N:Véhicule (voiture, kart… conduit au joystick)}**). Sans héros, le jeu garde la vue de l'éditeur : **{N:Vue}** → **{N:Utiliser cette vue pour le jeu}**.",
    "Pendant le jeu : nœud **{N:Caméra 3D du héros}** (par exemple : par ses yeux en entrant dans une maison). Autres caméras : **{N:Caméra qui suit un objet (3D)}**, **{N:Caméra libre (3D)}**."]]]],

  ["h2", "Comment ajouter les boutons Sauter, Courir et Action en 3D ?", "boutons-sauter-courir-action"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → partie **{N:COMMANDES DU HÉROS}**, choix **{N:Toutes prêtes}** : Yop2D pose le joystick et les boutons pendant le jeu.",
    "Coche **{N:Bouton Sauter}** (déjà coché), **{N:Bouton Action (attaque, parler, ouvrir…)}**, **{N:Bouton Courir (tenir appuyé)}**. Règle aussi **{N:Taille du joystick}**, **{N:Taille des boutons}**, **{N:Joystick à droite (gaucher)}**, **{N:Transparence}**.",
    "Le bouton Action lance l'événement **{N:Au bouton Action}** du Blueprint, avec une animation au choix : **{N:Coup (épée, poing)}**, **{N:Lancer un sort}** ou **{N:Aucune animation}**.",
    "Tes propres boutons : choix **{N:Celles de mon HUD}**. Pose un **{N:Joystick}** et des boutons dans ta scène HUD, et nomme les boutons Sauter, Courir, Action."]]]],

  ["h2", "Comment changer le ciel, l'heure du jour et le brouillard ?", "ciel-heure-brouillard"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:Réglages de la scène 3D}** : la scène change en direct à côté.",
    "**{N:MOMENT DE LA JOURNÉE}** : **{N:Matin}**, **{N:Midi}**, **{N:Soir}**, **{N:Nuit}** règlent le soleil, la lumière et le ciel d'un coup. Ensuite, ajuste **{N:SOLEIL}** et **{N:LUMIÈRE D'AMBIANCE}** si tu veux.",
    "**{N:CIEL}** : **{N:Ciel dégradé}**, **{N:Couleur unie}** ou **{N:Image}** (une image 2 fois plus large que haute, comme une photo panoramique).",
    "**{N:BROUILLARD}** : **{N:Épaisseur}** (0 % = aucun) et **{N:Couleur du brouillard}**.",
    "Pendant le jeu : nœud **{N:Ambiance 3D}** (la nuit tombe quand le héros entre dans la forêt)."]]]],

  ["h2", "Comment ajouter une mini-carte ?", "mini-carte"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → partie **{N:MINI-CARTE}** : **{N:En haut à gauche}** ou **{N:En haut à droite}** (**{N:Aucune}** pour l'enlever).",
    "Pendant le jeu, une petite carte ronde vue du dessus montre 25 m autour du héros : décors en gris, ennemis en rouge, pièces en jaune, points de passage en bleu.",
    "Elle n'apparaît que pendant le jeu, pas dans l'éditeur."]]]],

  ["h2", "Comment ramasser des pièces en 3D ?", "ramasser-3d"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Pièce à ramasser}** : une pièce dorée qui tourne, traversable, avec le tag **piece**. Pose-en plusieurs (**{N:Copier}** dans la barre du bas).",
    "Blueprint : **{N:Quand un objet touche un tag}** : Objet = ton héros (par exemple **{N:Chevalier}**), **{N:Tag (famille d'objets touchée)}** **piece**.",
    "→ **{N:Détruire un objet}** : Objet **{N:L'objet impliqué (l'objet touché)}** → **{N:Ajouter à une variable}** : variable **score**, 1."]],
   ["tip", "La variable **score** se crée dans **{N:VARIABLES DU JEU}** : voir [Créer et utiliser une variable](guide:faire-variable). Pour l'afficher, voir la question sur le HUD plus bas."]]],

  ["h2", "Comment faire un ennemi 3D qui patrouille et attaque ?", "ennemi-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Squelette ennemi}** : il fait sa ronde, court vers le héros quand il le voit et l'attaque de près. Il a déjà le tag **ennemi**.",
    "Inspecteur, partie **{N:Comportement}** : **{N:Vitesse (mètres par seconde)}**, **{N:Il voit le héros à (mètres, 0 = toujours)}**, **{N:Il attaque à (mètres, 0 = jamais)}**, **{N:Une attaque toutes les (secondes)}**, **{N:Longueur de sa ronde (mètres, 0 = reste à sa place)}**. Il part dans la direction où il regarde : change le 2e nombre (Y) de **{N:Rotation (degrés)}**.",
    "Quand il attaque, l'événement **{N:Quand un ennemi attaque}** part : relie-le à **{N:Ajouter à une variable}** (vies, -1).",
    "N'importe quel modèle peut devenir un ennemi : **{N:Comment il bouge}** → **{N:Ennemi qui poursuit le héros}**, ou **{N:Ennemi qui patrouille (va-et-vient)}** (allers-retours tout droit, sans poursuivre)."]]]],

  ["h2", "Comment empêcher le héros de tomber dans le vide (ou le faire tomber) ?", "tomber-dans-le-vide"],
  ["bloc", [["ul", [
    "Au départ, une scène 3D a un sol invisible partout : on ne tombe jamais, même sans sol.",
    "Pour un jeu avec du vide : ⚙ **{N:Scène}** → partie **{N:SOL}** → **{N:Vide autour des sols}**. Le héros qui sort des sols tombe. **{N:Sol invisible partout}** remet le sol invisible.",
    "Il revient au dernier **{N:Point de passage}** touché (**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Point de passage}**), sinon à sa place de départ.",
    "À chaque chute, l'événement **{N:Quand le héros tombe}** part : relie-le à **{N:Ajouter à une variable}** (vies, -1)."]]]],

  ["h2", "Comment afficher un score ou des vies (un HUD) sur un jeu 3D ?", "hud-3d"],
  ["bloc", [["ol", [
    "Panneau **{N:RESSOURCES}**, partie **{N:SCÈNES}** : **{N:Nouvelle scène}** → **{N:Scène 2D}**, nomme-la **HUD**. Ajoute un texte (**{N:Ajouter}** → **{N:Textes}** → **{N:Texte}**) nommé **score_label**.",
    "Blueprint du HUD : **{N:Quand une variable change}** (variable **score**) → **{N:Modifier un texte}** : Objet **score_label**, `=score`.",
    "Blueprint de la scène 3D : **{N:Au démarrage}** → **{N:Ouvrir un HUD}** : Scène **HUD**.",
    "**{N:Jouer}** : le HUD s'affiche par-dessus la 3D, et le texte change à chaque point gagné."]],
   ["tip", "Une barre de vie au-dessus d'un personnage 3D, sans HUD : Inspecteur, partie **{N:Vie}**, **{N:Au-dessus de lui (pendant le jeu)}** → **{N:Barre de vie}**."]]],

  ["h2", "Comment mettre une lampe, une torche ou un projecteur ?", "lumieres-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Lumières}** : **{N:Lampe}** (lumière ronde), **{N:Torche}** (flamme), **{N:Projecteur}** (cône de lumière). Aussi dans **{N:RESSOURCES}**, onglet **{N:Objets}**.",
    "Inspecteur, partie **{N:LUMIÈRE}** : **{N:Sorte}**, **{N:Force (%)}**, **{N:Portée (m)}**, **{N:Vacille comme une flamme}** ; plus haut, sa **{N:Couleur}**.",
    "Une lumière se voit surtout la nuit : ⚙ **{N:Scène}** → **{N:MOMENT DE LA JOURNÉE}** → **{N:Nuit}**. Un projecteur éclaire vers le bas : tourne-le (**{N:Rotation (degrés)}**, X ou Z). Pas plus de 8 lumières proches les unes des autres.",
    "Pendant le jeu : nœud **{N:Régler une lumière (3D)}** : **{N:Allumer}**, **{N:Éteindre}**, couleur, force, portée, en douceur avec une durée."]]]],

  ["h2", "Comment changer la matière d'un objet (herbe, bois, métal, eau) ?", "matiere-3d"],
  ["bloc", [["ul", [
    "Touche une forme (cube, boule, sol, rampe, terrain…) : Inspecteur, partie **{N:MATIÈRE}** : **{N:Couleur unie}**, **{N:Herbe}**, **{N:Pierre}**, **{N:Sable}**, **{N:Bois}**, **{N:Briques}**, **{N:Terre}**, **{N:Neige}**, **{N:Métal}**. **{N:Taille du motif (mètres)}** agrandit ou resserre le dessin.",
    "**{N:Brille (éclaire autour de lui)}** : pour une boule de magie, un cristal, une lampe.",
    "L'eau est un objet à part : **{N:Ajouter}** → **{N:Formes 3D}** → **{N:Eau}** (une surface qui ondule, transparente ; le héros y avance moins vite).",
    "Pendant le jeu, ou sur un modèle importé : nœud **{N:Matière d'un objet (3D)}** (brillant ou mat, métal, lumière propre)."]]]],

  ["h2", "Comment mettre une épée dans la main du personnage ?", "epee-dans-la-main"],
  ["bloc", [["ol", [
    "Pose l'épée dans la scène : **{N:Ajouter}** → **{N:Bibliothèque 3D}** → onglet **{N:Armes}** (épée, grande épée, boucliers), ou un modèle importé. Tourne-la dans l'éditeur comme elle doit être tenue.",
    "Blueprint : **{N:Au démarrage}** → **{N:Accrocher à une main (3D)}** : Objet = l'épée, **{N:Objet B}** = le personnage (un modèle 3D animé), **{N:Comment}** : **{N:Accrocher}**, **{N:Où}** : **{N:Main droite}**.",
    "L'épée suit tous les gestes du personnage. Autres places : **{N:Main gauche}**, **{N:Tête}** (un chapeau), **{N:Dos}** (un sac), **{N:Pied droit}**, **{N:Pied gauche}**.",
    "Pour la lâcher : le même nœud avec **{N:Comment}** : **{N:Décrocher}**. Si la main n'est pas trouvée : écris le nom de l'os dans **{N:Nom exact de l'os (facultatif)}**."]]]],

  ["h2", "Comment faire une caméra de cinéma (une petite cinématique) ?", "camera-cinema"],
  ["bloc", [["ul", [
    "Nœud **{N:Caméra cinéma (3D)}** : **{N:Objet}** = ce qu'on veut montrer (une porte qui s'ouvre, un boss qui arrive), **{N:Durée (secondes)}**, **{N:Distance (mètres)}**, **{N:Hauteur (mètres)}**. Ensuite, la caméra revient toute seule au héros.",
    "**{N:Le héros attend}** = oui : le joueur ne bouge pas pendant ce temps. Les nœuds suivants partent après.",
    "Exemple : le héros touche un levier → **{N:Bouger en douceur (3D)}** (la porte monte) → **{N:Caméra cinéma (3D)}** sur la porte.",
    "Plusieurs plans : **{N:Caméra à la place d'un objet (3D)}** (de petits objets cachés servent de caméras) ou **{N:Caméra libre (3D)}**. **{N:Caméra 3D du héros}** rend ensuite la caméra au héros."]]]],

  ["h2", "Comment savoir ce qu'il y a devant un objet (ou s'il voit le héros) ?", "devant-un-objet"],
  ["bloc", [["ul", [
    "**{N:Rayon : qu'y a-t-il devant ? (3D)}** : un rayon invisible part de l'objet (**{N:Direction}** : **{N:Devant}**, **{N:Derrière}**, **{N:À gauche}**, **{N:À droite}**, **{N:En haut}**, **{N:En bas}**) jusqu'à la **{N:Portée (mètres)}**. Sortie **{N:Touche quelque chose}** : l'objet touché devient l'objet impliqué ; sinon **{N:Rien}**.",
    "**{N:Seulement les objets du tag (vide = tout)}** : les autres objets sont traversés (un mur devant ? un tir laser ?).",
    "**{N:Si l'objet en voit un autre (3D)}** : l'objet voit-il l'**{N:Objet B}** ? Assez près, dans son **{N:Champ de vision (degrés, 360 = tout autour)}**, pas caché derrière un mur (**{N:Les murs cachent la vue}**). Sorties **{N:Le voit}** / **{N:Ne le voit pas}**.",
    "Mets-les après **{N:À chaque image}** pour regarder tout le temps (un garde qui donne l'alerte). Tous les objets autour : **{N:Pour chaque objet proche (3D)}**."]]]],

  ["h2", "Comment faire un jeu de voiture en 3D ?", "jeu-de-voiture"],
  ["bloc", [["ul", [
    "Le plus simple : **{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Voiture}**. Elle devient le héros s'il n'y en a pas encore : joystick vers le haut = accélérer, vers le bas = freiner puis reculer, gauche / droite = tourner. La caméra se replace derrière elle.",
    "Inspecteur : **{N:Vitesse maxi (mètres par seconde)}** et **{N:Maniabilité (%)}**. Ton propre modèle de voiture : **{N:Comment il bouge}** → **{N:Véhicule (voiture, kart… conduit au joystick)}**.",
    "Ajoute un **{N:Terrain}** à collines, des **{N:Caisse qui tombe}** et des **{N:Ballon qui rebondit}** : la voiture les pousse.",
    "Exemples à ouvrir : accueil → **{N:Exemples de jeux}** → **{N:Slalom en voiture}**, **{N:Course dans les collines}**.",
    "Piloter autre chose (une bille, un vaisseau) : **{N:Déplacer au joystick (3D)}** et **{N:Caméra qui suit un objet (3D)}**, avec un **{N:Joystick}** dans le HUD."]]]],

  ["h2", "Comment rendre mon jeu 3D plus fluide sur un petit téléphone ?", "jeu-3d-fluide"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:NIVEAU DE QUALITÉ}** : **{N:Bas}** (le départ de chaque nouvelle scène 3D). Et : **{N:OMBRES}** **{N:Aucune}**, **{N:DISTANCE D'AFFICHAGE}** **{N:Proche}**, **{N:LUMIÈRE}** **{N:Simple (rapide)}**.",
    "Partie **{N:QUALITÉ}** : coche **{N:Limiter à 30 images par seconde}** (plus régulier, le téléphone chauffe moins) et baisse **{N:Finesse de l'image}**.",
    "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Qualité de l'image 3D}** : **{N:Automatique}** baisse la finesse seulement si l'appareil du joueur n'arrive pas à suivre. **{N:Bouton ⚙ du joueur (scènes 3D)}** : le joueur choisit lui-même **{N:Bas}**, **{N:Moyen}** ou **{N:Haut}**.",
    "Moins d'objets et de personnages animés, des modèles peu détaillés. La jauge **{N:Charge}** de l'éditeur 3D dit si ta scène est trop lourde pour ton appareil (verte, orange, rouge) : touche-la pour des conseils."]]]],

  ["tip", "Ça ne marche pas comme prévu ? Voir [Mon jeu ne marche pas](guide:depannage) et [Où trouver… ?](guide:ou-trouver)."]
 ]
}

T["en"] = {
 "titre_page": "Questions about 3D | Yop2D Next",
 "description": "Make a 3D game with Yop2D Next: first game, camera, sky, block scenery, imported and animated models, enemies, lights, cars, and a smoother game on phones.",
 "h1": "Questions about 3D",
 "carte": ["Questions about 3D", "Camera, sky, models, enemies, cars…"],
 "blocs": [
  ["p", "3D is the big new feature of Yop2D Next. You create a 3D scene with **{N:Nouvelle scène}** → **{N:Scène 3D}**. The settings of the whole scene (camera, sky, controls, mini-map, quality…) are behind the ⚙ **{N:Scène}** button, at the top of the **{N:INSPECTEUR}**: the **{N:Réglages de la scène 3D}** window."],
  ["tip", "The **hero** is the object the player controls: an object with the **{N:Personnage à la 3e personne}** or **{N:Véhicule (voiture, kart… conduit au joystick)}** behavior. A word you don't understand? See [Yop2D words](guide:glossaire)."],

  ["h2", "How do I make my first 3D game?", "premier-jeu-3d"],
  ["bloc", [["ol", [
    "**{N:RESSOURCES}** panel, **{N:SCÈNES}** part: **{N:Nouvelle scène}** → **{N:Scène 3D}**, give it a name, then **{N:Créer}**.",
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Sol (plaque)}** → **{N:Ajouter}**: the ground.",
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Chevalier animé}**: the first character you place becomes the **hero** (joystick, jump, camera that follows him).",
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Pièce à ramasser}**, several times. In the **{N:Blueprint}**: **{N:Quand un objet touche un tag}** (Object **{N:Chevalier}**, Tag **piece**) → **{N:Détruire un objet}** (Object **{N:L'objet impliqué (l'objet touché)}**).",
    "**{N:Jouer}**: joystick on the left, jump button on the right, a finger anywhere else turns the camera."]],
   ["tip", "To make the finished game start with this scene: touch it again in the scene list → **{N:Scène de départ du jeu}**."]]],

  ["h2", "How do I move, turn or resize an object in 3D in the editor?", "deplacer-objet-3d"],
  ["bloc", [["ul", [
    "Touch the object: a bar appears at the bottom of the view: **{N:Glisser}** (along the ground), **{N:Hauteur}** (up, down), **{N:Tourner}**, **{N:Taille}**, **{N:Au sol}** (put it back on the ground), **{N:Copier}**.",
    "Switch on a tool, then slide a finger anywhere in the view: the object follows. With **{N:Tourner}**, the **{N:Crans 15°}** button turns in small steps.",
    "The exact numbers are in the Inspector: **{N:Position (cm)}**, **{N:Rotation (degrés)}**, **{N:Taille}**. 100 cm = 1 meter; Y = height.",
    "Without a tool: one finger on empty space turns around the scene, two fingers zoom and move the view. Several objects at once: **{N:Choisir}** button."]]]],

  ["h2", "How do I build scenery block by block?", "decor-en-blocs"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Décor en blocs}**: a 16 × 16 grass floor is already there.",
    "In the Inspector, touch **{N:Construire…}**: the **{N:Construire le décor en blocs}** window shows the floor seen from above and a 3D preview.",
    "Pick a block in **{N:Blocs}** (grass, dirt, stone, wood, ramp, stairs) and a tool: **{N:Poser}**, **{N:Rectangle}**, **{N:Remplir}**, **{N:Gomme}**, **{N:Pipette}**. Touch the squares.",
    "**−** and **+** change the floor level: go up one level to build a wall, a tower, a bridge.",
    "**{N:Nouveau bloc…}**: your own shape (**{N:Cube}**, **{N:Demi-bloc}**, **{N:Rampe}**, **{N:Marches}**) and its **{N:Matière}**, or **{N:Ou un modèle de la bibliothèque 3D}**. **{N:Taille du décor}**: columns, rows, levels."]],
   ["tip", "Everything is solid: the hero walks on it and climbs the ramps and stairs."]]],

  ["h2", "How do I make terrain with hills?", "terrain-collines"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Terrain}**: a 40 m grass terrain with hills. (Also in **{N:RESSOURCES}**, **{N:Objets}** tab.)",
    "Inspector, **{N:RELIEF}** part: **{N:Hauteur des collines (mètres)}** (0 = completely flat), **{N:Taille des collines}** (**{N:Petites}**, **{N:Moyennes}**, **{N:Grandes}**), **{N:Taille du terrain (mètres)}**. **{N:Nouvelle forme au hasard}** draws other hills.",
    "**{N:MATIÈRE}** part: **{N:Herbe}**, **{N:Sable}**, **{N:Neige}**, **{N:Terre}**… The hero, enemies and cars go up and down the hills.",
    "In the same family: **{N:Rampe}**, **{N:Escalier}**, **{N:Eau}**."]]]],

  ["h2", "How do I import a 3D model (.glb, .fbx, .obj)?", "importer-modele-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Importer un modèle 3D}** → **{N:Ajouter}**: the **{N:Modèles 3D}** window opens on **{N:Mes modèles}**. Touch **{N:Importer}** and pick the file on your tablet.",
    "**.glb** is best (one single file with its textures). These work too: .gltf, .fbx, .obj, or a **.zip** that contains the model and its textures.",
    "The model goes into **{N:Mes modèles}**: touch it to place it in the scene. You also find it in **{N:RESSOURCES}** → **{N:Objets}** → **{N:Mes modèles}**.",
    "40 MB at most. Yop2D warns you if the model is very detailed: for a character, aim for 5,000 to 30,000 triangles.",
    "Your character walks sideways or backwards? Inspector, **{N:Devant du modèle}** line: try **{N:Gauche}**, **{N:Droite}** or **{N:Derrière}**."]]]],

  ["h2", "How do I animate a 3D character I imported?", "animer-modele-importe"],
  ["bloc", [["ol", [
    "Import your model and place it (question above). Touch it: in the Inspector, the **{N:Animations}** line says how many it has. A model with no animation stays still.",
    "Touch **{N:Animations}**: the **{N:Animations du modèle}** window opens. For each moment (**{N:Repos (immobile)}**, **{N:Marche}**, **{N:Course}**, **{N:Saut (départ)}**, **{N:En l'air}**, **{N:Atterrissage}**, **{N:Attaque}**), pick one of the model's animations, **{N:Aucune}** or **{N:Automatique}** (Yop2D guesses from the English name: idle, walk, run, jump…).",
    "Give it a behavior (**{N:Comportement}** part, **{N:Comment il bouge}** line): **{N:Personnage à la 3e personne}**, **{N:Ennemi qui poursuit le héros}**… It then plays the right animation by itself when it walks, runs or jumps.",
    "An animation at a precise moment (wave, dance, hit): **{N:Jouer une animation du modèle (3D)}** node. First pick the **{N:Objet}**, then the **{N:Animation}** in the list; **{N:En boucle}** if it must repeat. Without a loop, it then goes back to its usual animations."]]]],

  ["h2", "How do I choose the camera: behind the hero, through his eyes or top view?", "choisir-camera"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** (at the top of the Inspector) → **{N:CAMÉRA DU HÉROS}** part: **{N:Derrière le héros}** (third person), **{N:Par ses yeux}** (first person) or **{N:Vue de dessus}**. **{N:Distance}**: 0 = based on the hero's size.",
    "These choices only work if the scene has a **hero** (**{N:Personnage à la 3e personne}** or **{N:Véhicule (voiture, kart… conduit au joystick)}**). Without a hero, the game keeps the editor view: **{N:Vue}** → **{N:Utiliser cette vue pour le jeu}**.",
    "During the game: **{N:Caméra 3D du héros}** node (for example: through his eyes when he enters a house). Other cameras: **{N:Caméra qui suit un objet (3D)}**, **{N:Caméra libre (3D)}**."]]]],

  ["h2", "How do I add Jump, Run and Action buttons in 3D?", "boutons-sauter-courir-action"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:COMMANDES DU HÉROS}** part, **{N:Toutes prêtes}** choice: Yop2D places the joystick and the buttons during the game.",
    "Tick **{N:Bouton Sauter}** (already ticked), **{N:Bouton Action (attaque, parler, ouvrir…)}**, **{N:Bouton Courir (tenir appuyé)}**. Also set **{N:Taille du joystick}**, **{N:Taille des boutons}**, **{N:Joystick à droite (gaucher)}**, **{N:Transparence}**.",
    "The Action button starts the **{N:Au bouton Action}** event in the Blueprint, with an animation of your choice: **{N:Coup (épée, poing)}**, **{N:Lancer un sort}** or **{N:Aucune animation}**.",
    "Your own buttons: **{N:Celles de mon HUD}** choice. Place a **{N:Joystick}** and buttons in your HUD scene, and name the buttons Jump, Run, Action."]]]],

  ["h2", "How do I change the sky, the time of day and the fog?", "ciel-heure-brouillard"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:Réglages de la scène 3D}**: the scene changes live next to it.",
    "**{N:MOMENT DE LA JOURNÉE}**: **{N:Matin}**, **{N:Midi}**, **{N:Soir}**, **{N:Nuit}** set the sun, the light and the sky in one go. Then adjust **{N:SOLEIL}** and **{N:LUMIÈRE D'AMBIANCE}** if you like.",
    "**{N:CIEL}**: **{N:Ciel dégradé}**, **{N:Couleur unie}** or **{N:Image}** (an image twice as wide as it is high, like a panoramic photo).",
    "**{N:BROUILLARD}**: **{N:Épaisseur}** (0 % = none) and **{N:Couleur du brouillard}**.",
    "During the game: **{N:Ambiance 3D}** node (night falls when the hero enters the forest)."]]]],

  ["h2", "How do I add a mini-map?", "mini-carte"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:MINI-CARTE}** part: **{N:En haut à gauche}** or **{N:En haut à droite}** (**{N:Aucune}** to remove it).",
    "During the game, a small round map seen from above shows 25 m around the hero: scenery in gray, enemies in red, coins in yellow, checkpoints in blue.",
    "It only appears during the game, not in the editor."]]]],

  ["h2", "How do I pick up coins in 3D?", "ramasser-3d"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Pièce à ramasser}**: a spinning gold coin, you can walk through it, with the tag **piece**. Place several (**{N:Copier}** in the bottom bar).",
    "Blueprint: **{N:Quand un objet touche un tag}**: Object = your hero (for example **{N:Chevalier}**), **{N:Tag (famille d'objets touchée)}** **piece**.",
    "→ **{N:Détruire un objet}**: Object **{N:L'objet impliqué (l'objet touché)}** → **{N:Ajouter à une variable}**: variable **score**, 1."]],
   ["tip", "You create the **score** variable in **{N:VARIABLES DU JEU}**: see [Create and use a variable](guide:faire-variable). To show it, see the HUD question below."]]],

  ["h2", "How do I make a 3D enemy that patrols and attacks?", "ennemi-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Squelette ennemi}**: it walks its round, runs toward the hero when it sees him and attacks up close. It already has the tag **ennemi**.",
    "Inspector, **{N:Comportement}** part: **{N:Vitesse (mètres par seconde)}**, **{N:Il voit le héros à (mètres, 0 = toujours)}**, **{N:Il attaque à (mètres, 0 = jamais)}**, **{N:Une attaque toutes les (secondes)}**, **{N:Longueur de sa ronde (mètres, 0 = reste à sa place)}**. It walks in the direction it faces: change the 2nd number (Y) of **{N:Rotation (degrés)}**.",
    "When it attacks, the **{N:Quand un ennemi attaque}** event starts: connect it to **{N:Ajouter à une variable}** (lives, -1).",
    "Any model can become an enemy: **{N:Comment il bouge}** → **{N:Ennemi qui poursuit le héros}**, or **{N:Ennemi qui patrouille (va-et-vient)}** (straight back and forth, no chasing)."]]]],

  ["h2", "How do I stop the hero from falling into the void (or let him fall)?", "tomber-dans-le-vide"],
  ["bloc", [["ul", [
    "At the start, a 3D scene has an invisible floor everywhere: you never fall, even without ground.",
    "For a game with gaps: ⚙ **{N:Scène}** → **{N:SOL}** part → **{N:Vide autour des sols}**. A hero who leaves the ground falls. **{N:Sol invisible partout}** puts the invisible floor back.",
    "He comes back to the last **{N:Point de passage}** he touched (**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Point de passage}**), otherwise to his starting place.",
    "At each fall, the **{N:Quand le héros tombe}** event starts: connect it to **{N:Ajouter à une variable}** (lives, -1)."]]]],

  ["h2", "How do I show a score or lives (a HUD) on a 3D game?", "hud-3d"],
  ["bloc", [["ol", [
    "**{N:RESSOURCES}** panel, **{N:SCÈNES}** part: **{N:Nouvelle scène}** → **{N:Scène 2D}**, name it **HUD**. Add a text (**{N:Ajouter}** → **{N:Textes}** → **{N:Texte}**) named **score_label**.",
    "Blueprint of the HUD: **{N:Quand une variable change}** (variable **score**) → **{N:Modifier un texte}**: Object **score_label**, `=score`.",
    "Blueprint of the 3D scene: **{N:Au démarrage}** → **{N:Ouvrir un HUD}**: Scene **HUD**.",
    "**{N:Jouer}**: the HUD shows on top of the 3D, and the text changes with each point won."]],
   ["tip", "A health bar above a 3D character, without a HUD: Inspector, **{N:Vie}** part, **{N:Au-dessus de lui (pendant le jeu)}** → **{N:Barre de vie}**."]]],

  ["h2", "How do I add a lamp, a torch or a spotlight?", "lumieres-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Lumières}**: **{N:Lampe}** (round light), **{N:Torche}** (flame), **{N:Projecteur}** (cone of light). Also in **{N:RESSOURCES}**, **{N:Objets}** tab.",
    "Inspector, **{N:LUMIÈRE}** part: **{N:Sorte}**, **{N:Force (%)}**, **{N:Portée (m)}**, **{N:Vacille comme une flamme}**; higher up, its **{N:Couleur}**.",
    "A light shows best at night: ⚙ **{N:Scène}** → **{N:MOMENT DE LA JOURNÉE}** → **{N:Nuit}**. A spotlight shines downward: turn it (**{N:Rotation (degrés)}**, X or Z). No more than 8 lights close to each other.",
    "During the game: **{N:Régler une lumière (3D)}** node: **{N:Allumer}**, **{N:Éteindre}**, color, strength, range, smoothly with a duration."]]]],

  ["h2", "How do I change an object's material (grass, wood, metal, water)?", "matiere-3d"],
  ["bloc", [["ul", [
    "Touch a shape (cube, ball, floor, ramp, terrain…): Inspector, **{N:MATIÈRE}** part: **{N:Couleur unie}**, **{N:Herbe}**, **{N:Pierre}**, **{N:Sable}**, **{N:Bois}**, **{N:Briques}**, **{N:Terre}**, **{N:Neige}**, **{N:Métal}**. **{N:Taille du motif (mètres)}** makes the pattern bigger or tighter.",
    "**{N:Brille (éclaire autour de lui)}**: for a magic ball, a crystal, a lamp.",
    "Water is a separate object: **{N:Ajouter}** → **{N:Formes 3D}** → **{N:Eau}** (a see-through surface with ripples; the hero moves slower in it).",
    "During the game, or on an imported model: **{N:Matière d'un objet (3D)}** node (shiny or matte, metal, its own light)."]]]],

  ["h2", "How do I put a sword in the character's hand?", "epee-dans-la-main"],
  ["bloc", [["ol", [
    "Put the sword in the scene: **{N:Ajouter}** → **{N:Bibliothèque 3D}** → **{N:Armes}** tab (sword, great sword, shields), or an imported model. Turn it in the editor the way it should be held.",
    "Blueprint: **{N:Au démarrage}** → **{N:Accrocher à une main (3D)}**: Object = the sword, **{N:Objet B}** = the character (an animated 3D model), **{N:Comment}**: **{N:Accrocher}**, **{N:Où}**: **{N:Main droite}**.",
    "The sword follows every move of the character. Other places: **{N:Main gauche}**, **{N:Tête}** (a hat), **{N:Dos}** (a bag), **{N:Pied droit}**, **{N:Pied gauche}**.",
    "To let go: the same node with **{N:Comment}**: **{N:Décrocher}**. If the hand is not found: write the bone's name in **{N:Nom exact de l'os (facultatif)}**."]]]],

  ["h2", "How do I make a movie camera (a short cutscene)?", "camera-cinema"],
  ["bloc", [["ul", [
    "**{N:Caméra cinéma (3D)}** node: **{N:Objet}** = what you want to show (a door opening, a boss arriving), **{N:Durée (secondes)}**, **{N:Distance (mètres)}**, **{N:Hauteur (mètres)}**. Then the camera goes back to the hero by itself.",
    "**{N:Le héros attend}** = yes: the player can't move during that time. The next nodes start afterwards.",
    "Example: the hero touches a lever → **{N:Bouger en douceur (3D)}** (the door goes up) → **{N:Caméra cinéma (3D)}** on the door.",
    "Several shots: **{N:Caméra à la place d'un objet (3D)}** (small hidden objects act as cameras) or **{N:Caméra libre (3D)}**. **{N:Caméra 3D du héros}** then gives the camera back to the hero."]]]],

  ["h2", "How do I know what is in front of an object (or whether it sees the hero)?", "devant-un-objet"],
  ["bloc", [["ul", [
    "**{N:Rayon : qu'y a-t-il devant ? (3D)}**: an invisible ray leaves the object (**{N:Direction}**: **{N:Devant}**, **{N:Derrière}**, **{N:À gauche}**, **{N:À droite}**, **{N:En haut}**, **{N:En bas}**) up to the **{N:Portée (mètres)}**. **{N:Touche quelque chose}** output: the object hit becomes the involved object; otherwise **{N:Rien}**.",
    "**{N:Seulement les objets du tag (vide = tout)}**: other objects are ignored (a wall in front? a laser shot?).",
    "**{N:Si l'objet en voit un autre (3D)}**: does the object see **{N:Objet B}**? Close enough, in its **{N:Champ de vision (degrés, 360 = tout autour)}**, not hidden behind a wall (**{N:Les murs cachent la vue}**). Outputs **{N:Le voit}** / **{N:Ne le voit pas}**.",
    "Put them after **{N:À chaque image}** to check all the time (a guard who raises the alarm). All objects around: **{N:Pour chaque objet proche (3D)}**."]]]],

  ["h2", "How do I make a 3D car game?", "jeu-de-voiture"],
  ["bloc", [["ul", [
    "The easiest way: **{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Voiture}**. It becomes the hero if there isn't one yet: joystick up = speed up, down = brake then reverse, left / right = steer. The camera moves back behind it.",
    "Inspector: **{N:Vitesse maxi (mètres par seconde)}** and **{N:Maniabilité (%)}**. Your own car model: **{N:Comment il bouge}** → **{N:Véhicule (voiture, kart… conduit au joystick)}**.",
    "Add a **{N:Terrain}** with hills, some **{N:Caisse qui tombe}** and **{N:Ballon qui rebondit}**: the car pushes them.",
    "Examples to open: home screen → **{N:Exemples de jeux}** → **{N:Slalom en voiture}**, **{N:Course dans les collines}**.",
    "To drive something else (a marble, a spaceship): **{N:Déplacer au joystick (3D)}** and **{N:Caméra qui suit un objet (3D)}**, with a **{N:Joystick}** in the HUD."]]]],

  ["h2", "How do I make my 3D game smoother on a small phone?", "jeu-3d-fluide"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:NIVEAU DE QUALITÉ}**: **{N:Bas}** (the start of every new 3D scene). And: **{N:OMBRES}** **{N:Aucune}**, **{N:DISTANCE D'AFFICHAGE}** **{N:Proche}**, **{N:LUMIÈRE}** **{N:Simple (rapide)}**.",
    "**{N:QUALITÉ}** part: tick **{N:Limiter à 30 images par seconde}** (steadier, the phone heats up less) and lower **{N:Finesse de l'image}**.",
    "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Qualité de l'image 3D}**: **{N:Automatique}** lowers the sharpness only if the player's device can't keep up. **{N:Bouton ⚙ du joueur (scènes 3D)}**: the player chooses **{N:Bas}**, **{N:Moyen}** or **{N:Haut}** himself.",
    "Fewer objects and animated characters, less detailed models. The **{N:Charge}** gauge of the 3D editor tells you if your scene is too heavy for your device (green, orange, red): touch it for advice."]]]],

  ["tip", "It doesn't work as expected? See [My game doesn't work](guide:depannage) and [Where to find…?](guide:ou-trouver)."]
 ]
}
