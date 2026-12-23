"""Guide « Retoucher une image » (YopD), en français. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Retoucher une image dans YopD"
MENU = "Retouche"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Dans YopD, l'outil Retouche corrige les petits défauts d'une image sans quitter le moteur : gommer un trait en trop, rendre un fond transparent, repeindre un détail, rogner, retourner, éclaircir."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopD, à partir de l'essai 253. Les captures sont en français."
PIED = "YopD · l'outil Retouche"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "Une image importée a souvent un **petit défaut** : un trait en trop, un fond blanc qui cache le décor, du vide autour du personnage, des couleurs trop sombres. L'outil **{N:Retouche}** le corrige **dans YopD**, au doigt, sans logiciel de dessin."),
 ('img', 'retouche_1.jpg', "L'outil {N:Retouche} : l'image à gauche, la barre des 7 outils posée dessus, les réglages à droite"),
 ('tip', "Le damier gris derrière l'image n'est pas dans l'image : il montre ce qui est **transparent**. Dans le jeu, on verra le décor à cet endroit."),

 ('h2', "1. Ouvrir une image", 'ouvrir'),
 ('p', "Il y a trois chemins, prends celui qui t'arrange :"),
 ('ul', [
  "**Depuis la scène** : touche un objet qui montre une de tes images, puis touche l'**icône pinceau** sous son nom, dans la fenêtre des réglages de l'objet.",
  "**Depuis les {N:Assets}** : ouvre le dossier **{N:Images}**, touche une image, puis **{N:Modifier}**.",
  "**Depuis le menu {N:Outils}** : touche **{N:Retouche...}**. Si aucun objet image n'est choisi, des vignettes s'affichent : touche l'image à retoucher.",
 ]),
 ('p', "Pour passer à une autre image sans fermer l'outil, touche **{N:Image...}** en haut à droite."),
 ('att', "On retouche les images **de ton projet** (celles que tu as importées). Une très grande image est ramenée à 2048 points de côté."),

 ('h2', "2. Se déplacer et zoomer", 'zoom'),
 ('ul', [
  "**Deux doigts** écartés ou resserrés : zoomer et dézoomer, avec n'importe quel outil.",
  "L'outil **{N:Main}** : un doigt déplace l'image, rien ne se dessine. Pratique pour regarder sans risque.",
  "Le bouton au cadre (à droite des deux flèches) : revoir **toute l'image**.",
 ]),
 ('img', 'retouche_3.jpg', "De très près, on voit chaque point de l'image : idéal pour nettoyer un bord"),
 ('tip', "La barre des outils te gêne ? Attrape-la par sa **poignée à trois traits**, à gauche, et pose-la ailleurs."),

 ('h2', "3. Les sept outils", 'outils'),
 ('ul', [
  "**{N:Main}** : déplacer l'image.",
  "**{N:Pinceau}** : peindre avec la couleur choisie.",
  "**{N:Gomme}** : effacer. Ce qui est gommé devient transparent.",
  "**{N:Pipette}** : touche l'image pour **prendre sa couleur** ; l'outil d'avant revient tout seul.",
  "**{N:Pot}** : touche une zone, elle se remplit de la couleur.",
  "**{N:Fond}** : touche le fond, il devient **transparent**. C'est l'outil qu'il faut pour enlever un fond blanc.",
  "**{N:Sélection}** : glisse le doigt pour tracer un cadre, puis **{N:Rogner}** (ne garder que le cadre), **{N:Effacer}** ou **{N:Remplir}**. **{N:Tout}** prend toute l'image.",
 ]),
 ('p', "Sous les boutons du haut, à droite, la page **{N:Outil}** ne montre que les réglages utiles à l'outil choisi :"),
 ('ul', [
  "**{N:Couleur}** : 16 couleurs toutes prêtes, ou un code comme `#F5D94A`. Le plus simple pour une retouche : la **{N:Pipette}**, qui prend la couleur juste à côté du défaut.",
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

 ('h2', "5. Se tromper sans risque", 'annuler'),
 ('p', "La **flèche vers la gauche** annule le dernier geste, la **flèche vers la droite** le refait. On peut revenir jusqu'à 30 gestes en arrière."),
 ('tip', "Tant que tu n'as pas touché **{N:Enregistrer}**, ton image d'origine n'a pas changé."),

 ('h2', "6. Enregistrer ou faire une copie", 'enregistrer'),
 ('ul', [
  "**{N:Enregistrer}** **remplace** l'image. Tous les objets de ton jeu qui la montrent changent tout de suite.",
  "**{N:Copie}** écrit une **nouvelle image** à côté (son nom finit par « copie ») et laisse l'ancienne intacte. Pratique pour faire une variante : le même personnage avec un autre tee-shirt.",
 ]),
 ('p', "Une petite étoile (*) à côté du nom de l'image signale des retouches pas encore enregistrées. Si tu fermes à ce moment-là, la croix demande d'être touchée une deuxième fois."),
 ('att', "**{N:Enregistrer}** ne se défait pas une fois l'outil fermé. Dans le doute, fais d'abord une **{N:Copie}**."),

 ('h2', "Trois retouches courantes", 'exemples'),
 ('ol', [
  "**Enlever un fond blanc** : outil **{N:Fond}**, touche le blanc. S'il reste un liseré clair, monte un peu la **{N:Tolérance}** et recommence, ou finis à la **{N:Gomme}** en zoomant.",
  "**Effacer un trait en trop** : zoome à deux doigts, **{N:Pipette}** sur la couleur d'à côté, puis **{N:Pinceau}** en petite taille. Sur un bord, utilise plutôt la **{N:Gomme}**.",
  "**Un personnage trop petit dans son image** : page **{N:Image}**, **{N:Rogner le vide}**, puis **{N:Enregistrer}**.",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Ton image est propre ? Donne-lui vie avec [l'outil Animation](guide:animation), ou transforme un visage en [portrait animé](guide:portrait)."),
]
