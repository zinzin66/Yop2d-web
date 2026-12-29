"""Guide « Retoucher une image » (YopNext), en français. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Retoucher une image dans YopNext"
MENU = "Retouche"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Dans YopNext, l'outil Retouche corrige les petits défauts d'une image sans quitter le moteur : gommer un trait en trop, rendre un fond transparent, repeindre un détail, rogner, retourner, éclaircir. On y dessine aussi en pixel art, image par image."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 279. Les captures sont en français."
PIED = "YopNext · l'outil Retouche"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "Une image importée a souvent un **petit défaut** : un trait en trop, un fond blanc qui cache le décor, du vide autour du personnage, des couleurs trop sombres. L'outil **{N:Retouche}** le corrige **dans YopNext**, au doigt, sans logiciel de dessin."),
 ('img', 'retouche_1.jpg', "L'outil {N:Retouche} : l'image à gauche, la barre des 8 outils posée dessus, les réglages à droite"),
 ('tip', "Le damier gris derrière l'image n'est pas dans l'image : il montre ce qui est **transparent**. Dans le jeu, on verra le décor à cet endroit."),

 ('h2', "1. Ouvrir une image", 'ouvrir'),
 ('p', "Il y a trois chemins, prends celui qui t'arrange :"),
 ('ul', [
  "**Depuis la scène** : touche un objet qui montre une de tes images, puis touche l'**icône pinceau** sous son nom, dans la fenêtre des réglages de l'objet.",
  "**Depuis les {N:Assets}** : ouvre le dossier **{N:Images}**, touche une image, puis **{N:Modifier}**.",
  "**Depuis le menu {N:Outils}** : touche **{N:Retouche...}**. Si aucun objet image n'est choisi, des vignettes s'affichent : touche l'image à retoucher.",
 ]),
 ('p', "Pour passer à une autre image sans fermer l'outil, touche l'**icône dossier** en haut à droite. La **feuille avec un +**, juste à côté, commence un dessin neuf."),
 ('att', "On retouche les images **de ton projet** (celles que tu as importées). Une très grande image est ramenée à 2048 points de côté."),

 ('h2', "2. Se déplacer et zoomer", 'zoom'),
 ('ul', [
  "**Deux doigts** écartés ou resserrés : zoomer et dézoomer, avec n'importe quel outil.",
  "L'outil **{N:Main}** : un doigt déplace l'image, rien ne se dessine. Pratique pour regarder sans risque.",
  "Le bouton au cadre (à droite des deux flèches) : revoir **toute l'image**.",
 ]),
 ('img', 'retouche_3.jpg', "De très près, on voit chaque point de l'image : idéal pour nettoyer un bord"),
 ('tip', "La barre des outils te gêne ? Attrape-la par sa **poignée à trois traits**, à gauche, et pose-la ailleurs."),

 ('h2', "3. Les huit outils", 'outils'),
 ('ul', [
  "**{N:Main}** : déplacer l'image.",
  "**{N:Pinceau}** : peindre avec la couleur choisie.",
  "**{N:Gomme}** : effacer. Ce qui est gommé devient transparent.",
  "**{N:Formes}** : tracer une **ligne**, un **rectangle** ou un **rond**. Choisis la forme en haut de la fenêtre, tire du doigt, puis lâche. **{N:Contour}** : juste le bord. **{N:Plein}** : tout rempli.",
  "**{N:Pipette}** : touche l'image pour **prendre sa couleur** ; l'outil d'avant revient tout seul.",
  "**{N:Pot}** : touche une zone, elle se remplit de la couleur.",
  "**{N:Fond}** : touche le fond, il devient **transparent**. C'est l'outil qu'il faut pour enlever un fond blanc.",
  "**{N:Sélection}** : glisse le doigt pour tracer un cadre, puis **{N:Rogner}** (ne garder que le cadre), **{N:Effacer}** ou **{N:Remplir}**. **{N:Tout}** prend toute l'image. **{N:Copier}** ou **{N:Couper}**, puis **{N:Coller}** : glisse le morceau où tu veux, même dans une autre image, et touche à côté pour le poser.",
 ]),
 ('img', 'retouche_7.jpg', "L'outil {N:Formes} : la forme se voit pendant qu'on tire, et sa taille s'écrit à droite (ici 12 × 12)"),
 ('p', "Sous les boutons du haut, à droite, la page **{N:Outil}** ne montre que les réglages utiles à l'outil choisi :"),
 ('ul', [
  "**{N:Couleur}** : touche le bouton pour ouvrir la fenêtre des couleurs, une pastille toute prête, ou écris un code comme `#F5D94A`. Le plus simple pour une retouche : la **{N:Pipette}**, qui prend la couleur juste à côté du défaut.",
  "**{N:Taille}** : de 1 point (un détail) à 200 points (une grande zone). Les boutons **−** et **+** changent la taille pas à pas.",
  "**{N:Opacité}** : à 100, le trait couvre tout ; plus bas, il laisse voir ce qu'il y a dessous.",
  "**{N:Bord net}** / **{N:Bord doux}** : touche le bouton pour changer. Net pour du pixel art, doux pour un dessin lisse.",
  "**{N:Tolérance}** (pour {N:Pot} et {N:Fond}) : à 0, seule la couleur exacte est prise ; plus haut, les couleurs proches aussi. Monte-la si le fond n'est pas d'une seule couleur.",
  "**{N:Zone touchée}** / **{N:Toute l'image}** : remplir seulement la zone qu'on touche, ou tous les endroits de cette couleur d'un coup.",
 ]),

 ('h2', "4. Changer toute l'image", 'image'),
 ('p', "Touche **{N:Image}** (à côté de **{N:Outil}**) pour les réglages qui touchent l'image entière :"),
 ('img', 'retouche_2.jpg', "La page {N:Image}"),
 ('ul', [
  "**{N:Miroir}** : retourner l'image de gauche à droite. **{N:Tête en bas}** : de haut en bas.",
  "**{N:Tourner}** : un quart de tour.",
  "**{N:Rogner le vide}** : enlever le vide transparent tout autour. L'objet a alors la vraie taille du dessin, ses contacts sont plus justes.",
  "**{N:Clarté}**, **{N:Contraste}**, **{N:Saturation}** : glisse un curseur, le résultat se voit tout de suite. **{N:Valider}** le garde, **{N:Remettre}** revient comme avant.",
 ]),

 ('p', "Pour **changer une couleur partout**, sans repeindre, touche **{N:Remplacer une couleur...}** :"),
 ('img', 'retouche_8.jpg', "Le rouge du cœur va devenir blanc, dans une image ou dans toute l'animation"),
 ('ol', [
  "**{N:Cette couleur}** : touche dans le dessin la couleur à changer.",
  "**{N:devient}** : touche une pastille, ou une autre couleur du dessin. Touche encore la case pour ouvrir la fenêtre des couleurs.",
  "**{N:Cette image}** change le dessin ouvert. Dans une animation, le bouton d'à côté change **toutes les images** d'un coup, et les enregistre tout de suite.",
 ]),
 ('tip', "Pas content du résultat ? Une seule fois la flèche vers la gauche, et tout revient, même pour une animation entière."),

 ('h2', "5. Se tromper sans risque", 'annuler'),
 ('p', "La **flèche vers la gauche** annule le dernier geste, la **flèche vers la droite** le refait. On peut revenir jusqu'à 30 gestes en arrière."),
 ('tip', "Tant que tu n'as pas touché **{N:Enregistrer}**, ton image d'origine n'a pas changé."),

 ('h2', "6. Enregistrer ou faire une copie", 'enregistrer'),
 ('ul', [
  "**{N:Enregistrer}** **remplace** l'image. Tous les objets de ton jeu qui la montrent changent tout de suite.",
  "**{N:Dupliquer}** écrit une **nouvelle image** à côté (son nom finit par « copie ») et laisse l'ancienne intacte. Pratique pour faire une variante : le même personnage avec un autre tee-shirt.",
 ]),
 ('p', "Une petite étoile (*) à côté du nom de l'image signale des retouches pas encore enregistrées. Si tu fermes à ce moment-là, la croix demande d'être touchée une deuxième fois."),
 ('att', "**{N:Enregistrer}** ne se défait pas une fois l'outil fermé. Dans le doute, touche d'abord **{N:Dupliquer}**."),

 ('h2', "7. Dessiner en pixel art", 'pixel'),
 ('p', "Touche **{N:Outils}**, puis **{N:Pixel art...}**. C'est le même outil, déjà réglé pour dessiner **point par point**. Choisis un **{N:Nouveau dessin}** ou une **{N:Nouvelle animation}** de 16, 32 ou 64 points de côté."),
 ('img', 'retouche_4.jpg', "{N:Pixel art...} : choisir la taille du dessin, ou ouvrir une image du projet"),
 ('ul', [
  "**{N:Pixel art}** : un pinceau carré, sans flou. Il s'allume tout seul sur une petite image (64 points de côté au plus).",
  "**{N:Grille}** : voir chaque case du dessin.",
  "**{N:Miroir}** : ce que tu dessines se fait aussi de l'autre côté. **↔** : à gauche et à droite. **↕** : en haut et en bas. **+** : les deux.",
  "**{N:Pixels nets}** : dans le jeu, l'image agrandie garde ses carrés bien nets au lieu de devenir floue. C'est déjà allumé pour un dessin neuf.",
 ]),
 ('tip', "Commence petit : 16 × 16 pour une pièce ou un cœur, 32 × 32 pour un personnage."),
 ('att', "Un dessin neuf n'existe dans ton projet qu'après **{N:Enregistrer}**. Tu le retrouves dans **{N:Assets}**, dossier **{N:Images}**."),

 ('h2', "8. Faire une animation", 'animer'),
 ('p', "À gauche, le panneau **{N:Images}** montre les images de l'animation, de haut en bas. Avec un dessin seul, touche la languette pour l'ouvrir, puis **+**, et donne deux noms : le personnage et l'animation. Une animation nommée « marche » ou « saut » se joue toute seule au bon moment."),
 ('img', 'retouche_5.jpg', "Le panneau {N:Images} à gauche. On voit l'image d'avant en transparence derrière le dessin"),
 ('ul', [
  "Touche une vignette pour dessiner cette image. Celle que tu quittes est **enregistrée toute seule**.",
  "**+** : ajouter une copie de l'image, juste après. Change un peu le dessin, puis recommence.",
  "**Garde le doigt** sur une vignette pour la déplacer.",
  "**▶** : voir l'animation. Les **deux carrés** : voir l'image d'avant en transparence, pour bien placer la suivante.",
  "**•••** : **{N:Copier}**, **{N:Coller}**, **{N:Image vide}**, **{N:Supprimer}**, la **{N:Vitesse}**, et **{N:Poser dans la scène}**.",
 ]),

 ('h2', "9. Utiliser une palette de couleurs", 'palette'),
 ('p', "Un beau pixel art utilise souvent **peu de couleurs**. Touche l'**icône palette**, à côté du code de la couleur."),
 ('img', 'retouche_6.jpg', "La petite fenêtre des palettes"),
 ('ul', [
  "**{N:Fichier...}** : importer une palette `.hex`, `.gpl`, `.pal` ou `.txt`. Le site [Lospec](https://lospec.com/palette-list) en propose beaucoup.",
  "**{N:Depuis l'image}** : faire une palette avec les couleurs du dessin.",
  "**{N:+ Ma couleur}** et **{N:Enlever}** : ajouter la couleur choisie, ou en retirer une.",
  "**{N:Mettre l'image dans ces couleurs}** : chaque point prend la couleur la plus proche dans la palette. La flèche vers la gauche annule.",
 ]),

 ('h2', "10. Dessiner sur des calques", 'calques'),
 ('p', "Un **calque** est une feuille transparente posée sur ton dessin. Mets le corps sur une feuille et les yeux sur une autre : tu peux refaire les yeux sans abîmer le corps. Touche l'**icône aux feuilles empilées**, à côté de **{N:Image}**."),
 ('img', 'retouche_9.jpg', "Trois calques : le corps, les yeux et la couronne. On dessine sur celui qui est en bleu"),
 ('ul', [
  "**+** : ajouter une feuille vide par-dessus. Tu dessines dessus tout de suite. Une image a 16 calques au plus, moins si elle est très grande.",
  "**Touche un calque** pour dessiner sur lui. Touche-le encore une fois pour changer son nom.",
  "**L'œil** : cacher ou montrer le calque. On ne peut pas dessiner sur un calque caché.",
  "**Les boutons du bas**, de gauche à droite : ajouter, dupliquer, monter, descendre, **réunir** avec le calque du dessous, supprimer.",
  "**{N:Opacité}** : rendre tout le calque plus ou moins transparent.",
 ]),
 ('p', "Dans la page **{N:Image}**, **{N:Miroir}**, **{N:Tourner}**, **{N:Rogner le vide}** et **{N:Remplacer une couleur...}** changent **tous les calques**. **{N:Clarté}**, **{N:Contraste}** et **{N:Saturation}** ne changent que le calque choisi."),
 ('tip', "Dans une animation, chaque image a ses propres calques. Le **+** du panneau **{N:Images}** copie l'image avec les siens : il ne reste qu'à bouger ce qui change."),
 ('p', "Dans le jeu, on voit **une seule image** : les calques réunis, sans ceux que tu as cachés. Touche **{N:Enregistrer}** : tes calques sont gardés à part, tu les retrouves en rouvrant l'image."),

 ('h2', "Trois retouches courantes", 'exemples'),
 ('ol', [
  "**Enlever un fond blanc** : outil **{N:Fond}**, touche le blanc. S'il reste un liseré clair, monte un peu la **{N:Tolérance}** et recommence, ou finis à la **{N:Gomme}** en zoomant.",
  "**Effacer un trait en trop** : zoome à deux doigts, **{N:Pipette}** sur la couleur d'à côté, puis **{N:Pinceau}** en petite taille. Sur un bord, utilise plutôt la **{N:Gomme}**.",
  "**Un personnage trop petit dans son image** : page **{N:Image}**, **{N:Rogner le vide}**, puis **{N:Enregistrer}**.",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Ton image est propre ? Donne-lui vie avec [l'outil Animation](guide:animation), ou transforme un visage en [portrait animé](guide:portrait)."),
]
