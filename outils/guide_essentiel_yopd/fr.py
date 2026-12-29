"""Fiche « L'essentiel à savoir » (YopNext), en français. Mise en forme : voir outils/generer_yopd.py. Faits contrôlés dans le code de l'essai 259."""
TITRE = "L'essentiel à savoir sur YopNext : fichiers, unités, repères"
MENU = "L'essentiel à savoir"
SOUS_TITRE = "Fiche à garder sous la main"
DESCRIPTION = "Les fichiers que YopNext sait lire (images, sons, musiques, 3D, vidéos, polices), les unités (mètres, secondes, degrés), le centre de la scène et des objets, les limites."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 264."
PIED = "YopNext · L'essentiel à savoir"
BLOCS = [
 ('h2', "En 10 lignes", 'resume'),
 ('ul', [
  "**Les distances sont en mètres**, pas en pixels. 100 pixels d'une image = 1 mètre.",
  "**Le point 0 ; 0 est au milieu de l'écran du jeu**, pas dans un coin.",
  "**X va vers la droite, Y va vers le haut.** En 3D, Z va vers le fond.",
  "**La position d'un objet 2D, c'est son centre.** En 3D, c'est en général le bas de l'objet, posé sur le sol.",
  "**Le temps est en secondes**, les vitesses en mètres par seconde, les angles en degrés.",
  "**Images** : PNG, JPG ou WebP.",
  "**Sons et musiques** : OGG, WAV ou MP3.",
  "**Modèles 3D** : GLB, GLTF, FBX, OBJ, VRM ou STL, ou un `.zip` de modèles.",
  "**Vidéos** : MP4 ou WebM. **Polices** : TTF ou OTF.",
  "**Un calcul commence par** `=` : `=score + 1`.",
 ]),

 ('h2', "Les fichiers que YopNext sait lire", 'fichiers'),
 ('p', "On les ajoute avec **{N:Outils}** → **{N:Assets...}** : choisis le bon dossier à gauche, puis touche **{N:Importer...}**. Tu peux en prendre plusieurs d'un coup."),
 ('table', ["Pour quoi", "Fichiers acceptés", "Bon à savoir"], [
  ["Images", "`.png` `.jpg` `.webp` `.bmp`", "Dossier **{N:Images}**. Pour un personnage, prends un PNG : il garde le fond transparent."],
  ["Animations 2D", "Les mêmes que les images", "Dossier **{N:Animations}**. Plusieurs images numérotées, ou une planche que l'outil Animation découpe."],
  ["Sons", "`.ogg` `.wav` `.mp3`", "Dossier **{N:Sons}**. Pour les bruits courts : saut, pièce, explosion."],
  ["Musiques", "`.ogg` `.wav` `.mp3`", "Dossier **{N:Musiques}**. Une musique se répète toute seule."],
  ["Modèles 3D", "`.glb` `.gltf` `.fbx` `.obj` `.vrm` `.stl` `.zip`", "Dossier **{N:Modèles 3D}**. Un modèle en plusieurs fichiers : choisis-les **tous ensemble**, ou son `.zip`. YopNext le transforme en GLB tout seul."],
  ["Vidéos", "`.mp4` `.webm`", "Dossier **{N:Vidéos}**. Elles se jouent sur Android et dans un jeu web, pas encore sur PC."],
  ["Polices", "`.ttf` `.otf`", "Dossier **{N:Polices}**. Pour changer les lettres d'un texte."],
  ["Scripts", "`.lua`", "Dossier **{N:Scripts}**. Facultatif : les nœuds suffisent."],
  ["Prefabs", "`.prefab`", "Dossier **{N:Prefabs}**. Des objets tout prêts, faits avec YopNext."],
  ["Terrains 3D", "`.map3d`", "Dossier **{N:Maps 3D}**. Des paysages faits avec YopNext."],
  ["Projet entier", "`.zip`", "Un projet YopNext partagé. Il s'ouvre depuis l'écran d'accueil."],
 ]),
 ('tip', "Un fichier peut peser **50 Mo** au plus. Une image plus grande que 2048 pixels est réduite toute seule à 2048."),

 ('h2', "Mon fichier n'est pas dans la liste", 'refuses'),
 ('table', ["Tu as", "Fais plutôt"], [
  ["`.gif` animé", "Seule la première image est lue. Transforme-le en plusieurs PNG numérotés."],
  ["`.svg`, `.psd`", "Enregistre ton dessin en PNG depuis ton logiciel de dessin."],
  ["`.blend`, `.dae`, `.3ds`, `.usdz`", "Ouvre le modèle dans Blender (gratuit, sur ordinateur) et exporte-le en GLB."],
  ["`.m4a`, `.flac`, `.mid`", "Convertis-le en OGG ou en MP3."],
  ["`.mov`, `.avi`", "Convertis la vidéo en MP4."],
  ["`.zip` rempli d'images", "Décompresse-le d'abord, puis importe les images."],
 ]),

 ('h2', "Les unités", 'unites'),
 ('table', ["Quoi", "Unité", "Exemple"], [
  ["Position, distance, taille", "mètres", "2.5 = deux mètres et demi, ou 250 pixels d'image"],
  ["Temps", "secondes", "0.5 = une demi-seconde"],
  ["Vitesse", "mètres par seconde", "4 = la vitesse de départ d'un personnage"],
  ["Hauteur de saut", "mètres", "2.5 = la hauteur de départ"],
  ["Angle", "degrés", "90 = un quart de tour, 360 = un tour complet"],
  ["Vitesse de rotation", "degrés par seconde", "180 = un tour en 2 secondes"],
  ["Opacité, volume", "de 0 à 100 %", "0 = invisible ou muet, 100 = normal"],
  ["Agrandissement", "nombre de fois", "1 = normal, 2 = deux fois plus grand, 0.5 = moitié"],
  ["Zoom de la caméra", "nombre de fois", "1 = normal, 2 = deux fois plus près"],
  ["Gravité", "m/s²", "9.81 = comme sur la Terre, 0 = tout flotte"],
  ["Couleur", "code `#RRGGBB`", "`#FF0000` = rouge, `#FFFFFF` = blanc"],
  ["Joystick, appareil penché", "de -1 à 1", "-1 = à fond à gauche ou en bas, 0 = au repos, 1 = à fond à droite ou en haut"],
 ]),

 ('h2', "Le centre de la scène en 2D", 'centre'),
 ('img', 'essentiel_scene.png', "Le cadre jaune, c'est ce que voit le joueur. Ici : 1600 × 900, donc 16 mètres sur 9"),
 ('ul', [
  "**X = 0 et Y = 0**, c'est le milieu du cadre jaune.",
  "**Vers la droite, X augmente** ; vers la gauche, il devient négatif.",
  "**Vers le haut, Y augmente** ; vers le bas, il devient négatif.",
  "Ces nombres sont dans l'Inspecteur, à la ligne **{N:Position}**.",
 ]),
 ('table', ["{N:Taille de l'écran (toutes les scènes)}", "En mètres", "X va de", "Y va de"], [
  ["1280 × 720", "12.8 × 7.2", "-6.4 à 6.4", "-3.6 à 3.6"],
  ["1600 × 900 (au départ)", "16 × 9", "-8 à 8", "-4.5 à 4.5"],
  ["1920 × 1080", "19.2 × 10.8", "-9.6 à 9.6", "-5.4 à 5.4"],
 ]),
 ('p', "Pour un jeu debout (portrait), échange les deux nombres : 900 × 1600 donne 9 mètres sur 16. Ce choix se fait dans **{N:Projet}** → **{N:Écran du jeu...}**."),
 ('tip', "Pour cacher un objet hors de l'écran, mets X à 20 : c'est dehors avec ces trois tailles."),

 ('h2', "Le centre d'un objet et les angles", 'objet'),
 ('img', 'essentiel_objets.png', "À gauche, le centre d'un objet 2D. À droite, le sens des angles"),
 ('ul', [
  "**En 2D, la position est celle du centre** de l'objet, pas de son coin. Il tourne et grandit autour de ce point.",
  "**0° regarde à droite, 90° vers le haut.** Un angle positif tourne dans le sens inverse des aiguilles d'une montre.",
  "**Pour toucher le bord**, pense à la moitié de l'objet : large de 2 mètres, il touche le bord droit (X = 8) quand son X vaut 7.",
  "**Pour le poser sur un sol**, ajoute la moitié de sa hauteur à celle du dessus du sol.",
 ]),

 ('h2', "Le repère en 3D", '3d'),
 ('img', 'essentiel_3d.png', "X vers la droite, Y vers le haut, Z vers le fond. Le point rouge : la position du cube, en bas"),
 ('ul', [
  "**X** : gauche et droite. **Y** : la hauteur. **Z** : vers le fond (plus) ou vers nous (moins).",
  "**Le sol est à la hauteur 0.**",
  "**Un cube, une boule ou un cylindre de YopNext** a sa position en bas : à la hauteur 0, il est posé sur le sol.",
  "**Un modèle GLB** garde le point d'origine choisi par son auteur, souvent entre les pieds. 1 unité du fichier = 1 mètre.",
  "**Dans l'Inspecteur**, **{N:Position}** montre X et Z. La hauteur se change avec la flèche verte.",
  "**Dans les nœuds** comme **{N:Placer à}** ou **{N:Déplacer de}**, le deuxième nombre est Z en 3D. Pour la hauteur, il y a **{N:Hauteur (3D)}**.",
  "**En 3D, un objet tourne sur lui-même** comme une toupie. Vu de dessus, un angle positif suit les aiguilles d'une montre.",
 ]),

 ('h2', "Quelle taille pour mes images ?", 'taille-images'),
 ('table', ["Pour", "Taille conseillée", "Dans le jeu"], [
  ["Un décor plein écran", "1600 × 900, ou 1920 × 1080", "16 × 9 m, ou 19.2 × 10.8 m"],
  ["Un personnage", "200 à 400 pixels de haut", "2 à 4 m"],
  ["Une pièce, un petit objet", "100 pixels", "1 m"],
 ]),
 ('ul', [
  "**Quand tu poses une image**, YopNext lui donne d'abord 1.5 mètre de long, pour qu'elle tienne à l'écran. Change ensuite **{N:Largeur, hauteur}** dans l'Inspecteur.",
  "**Une image trop petite devient floue** quand on l'agrandit. Dessine plutôt un peu trop grand. Pour du pixel art, allume **{N:Pixels nets}** : [voir l'aide Retouche](guide:retouche).",
  "**Garde des images raisonnables** : beaucoup de très grandes images remplissent la mémoire du téléphone du joueur.",
 ]),

 ('h2', "Qui passe devant ?", 'devant'),
 ('p', "En 2D, le **Z** de l'Inspecteur n'est pas une distance : c'est l'ordre d'affichage. **Le plus grand Z passe devant.** Mets le décor à 0 et le héros à 10, par exemple. En 3D, c'est la vraie place des objets qui compte."),

 ('h2', "Écrire une valeur dans un nœud", 'valeurs'),
 ('ul', [
  "**Un nombre** : `12`, `2.5` ou `-3`. La virgule marche aussi : `2,5`.",
  "**Un calcul** commence par `=` : `=score * 2`.",
  "**Une valeur dans un texte** se met entre accolades : `{score}` affiche le score.",
  "**Oui ou non** dans un calcul s'écrit `yes` ou `no`.",
  "**On compte à partir de 1** : le premier élément d'une liste est le numéro 1.",
  "**Un nombre au hasard** : `=random(1, 6)` donne 1, 2, 3, 4, 5 ou 6.",
  "**Les mots des calculs sont en anglais** dans toutes les langues. Ils sont tous dans **{N:Outils}** → **{N:Formules (aide)...}**.",
 ]),
 ('tip', "Tu n'es pas obligé d'écrire des calculs : touche le petit losange vert ◆ d'une case pour y brancher un nœud vert."),

 ('h2', "Les limites", 'limites'),
 ('table', ["Quoi", "Au plus"], [
  ["Poids d'un fichier importé", "50 Mo"],
  ["Fichiers importés en une fois", "200"],
  ["Objets dans une scène", "3000 (bien moins pour que le jeu reste fluide)"],
  ["Nœuds dans une scène", "3000"],
  ["Triangles d'un modèle 3D", "300 000 (moins de 20 000 conseillés pour un personnage)"],
  ["Animations dans un modèle 3D", "200"],
  ["Vidéos jouées en même temps", "4"],
  ["Musique jouée en même temps", "1 (les sons, eux, peuvent se mélanger)"],
 ]),

 ('h2', "Ce que YopNext fabrique", 'exports'),
 ('table', ["Fichier", "Pour qui"], [
  ["`.apk`", "Un jeu à installer sur Android 8 ou plus récent. Il se fabrique avec YopNext sur Android."],
  ["`.html`", "Un jeu dans un seul fichier, qui s'ouvre dans un navigateur."],
  ["`.exe`", "Un jeu pour Windows 10 ou 11. Il se fabrique avec YopNext sur PC."],
  ["`.zip`", "Ton projet, pour le garder à l'abri ou le donner à quelqu'un qui a YopNext."],
 ]),
 ('p', "Tout se trouve dans le menu **{N:Projet}** : voir [Le menu Projet](guide:projet)."),

 ('h2', "Les touches du clavier dans un jeu", 'clavier'),
 ('p', "Sur un PC, ces touches remplacent les boutons de l'écran :"),
 ('ul', [
  "**Flèches** : gauche, droite et joystick.",
  "**Espace** : le bouton Saut.",
  "**Entrée** : le bouton Action.",
 ]),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**Mon objet a disparu** : tu as peut-être écrit des pixels. X = 500, c'est 500 mètres à droite ! Remets **{N:Position}** à 0 et 0.",
  "**Mon objet descend au lieu de monter** : dans YopNext, monter c'est Y qui augmente.",
  "**Mon objet va beaucoup trop vite** : une vitesse de 200, c'est 200 mètres par seconde. Essaie 4.",
  "**Mon modèle 3D est refusé** : lis le message de YopNext. Souvent, il manque un fichier du modèle, ou le modèle est trop lourd ou compressé.",
  "**Mon modèle 3D est tout blanc ou gris** : ses images manquaient sans doute. Importe-le de nouveau en choisissant aussi ses images, ou son `.zip`.",
  "**Mon image a un fond blanc** : un JPG n'a pas de transparence. Prends un PNG.",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Pour tes premiers nœuds, lis [Les bases avec les nœuds](guide:bases). Pour chaque case de l'Inspecteur, lis [Les réglages d'un objet](guide:objet). Pour les images qui bougent, lis [Créer une animation](guide:animation)."),
]
