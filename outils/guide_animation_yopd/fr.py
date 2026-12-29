"""Guide « Créer une animation » de YopNext, en français.
Mise en forme : **gras**, `code`, [texte](guide:autre_guide), {N:nom français d'un bouton de YopNext} (traduit tout seul)."""
TITRE = "Créer une animation"
MENU = "Animation"
SOUS_TITRE = "Guide · dessin animé, planche à découper, objet qui se déplace"
DESCRIPTION = "Avec l'outil Animation de YopNext, on fait marcher un personnage à partir de plusieurs images ou d'une planche, et on fait bouger n'importe quel objet de la scène en le glissant au doigt. Sans rien écrire, avec un aperçu dans la vraie scène."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 248. L'outil Animation travaille dans les scènes 2D. Les captures sont en français."
PIED = "YopNext · créer une animation"
BLOCS = [
 ('h2', "Deux sortes d'animation", 'deux'),
 ('p', "Pour animer un jeu, on a besoin de deux choses différentes. YopNext les range dans **un seul outil** :"),
 ('ul', [
  "**{N:Avec plusieurs images}** : comme un dessin animé. Des dessins presque pareils se suivent très vite, et on croit voir le personnage marcher. Il marche **sur place**.",
  "**{N:Faire bouger un objet}** : l'objet avance, tourne, grossit ou disparaît. Tu montres où il doit être à certains moments, YopNext fait le reste du chemin.",
 ]),
 ('p', "Et on peut **mélanger les deux** : un pingouin qui marche avec ses pattes pendant qu'il traverse l'écran (voir l'étape 5)."),

 ('h2', "1. Ouvrir l'outil", 'ouvrir'),
 ('ol', [
  "Ouvre un projet 2D, puis touche **{N:Outils}** dans la barre du haut.",
  "Touche **{N:Animation...}** : la fenêtre s'ouvre et montre deux cartes.",
 ]),
 ('img', 'animation_1.jpg', "Les deux cartes de l'outil Animation"),
 ('p', "Le bouton **{N:Modifier une animation...}**, sous les cartes, rouvre une animation que tu as déjà faite."),
 ('tip', "Tu veux plier les bras et les jambes d'un personnage dessiné en morceaux ? C'est un autre outil : **{N:Outils}**, puis **{N:Pantin...}**. Et pour un visage qui parle, lis [Portrait animé](guide:portrait)."),

 ('h2', "2. Une animation avec plusieurs images", 'images'),
 ('p', "Touche la carte **{N:Avec plusieurs images}**, puis suis ces étapes :"),
 ('ol', [
  "Donne un nom à l'animation (« marche », « repos », « saut »…) et un nom au personnage.",
  "Touche **{N:+ Images...}** et choisis tes dessins. Si leurs noms se suivent (marche_1, marche_2…), **{N:Toute la série}** les prend tous d'un coup. **{N:Importer...}** va en chercher sur ton appareil.",
  "Les images s'alignent en bas. Touches-en une pour la choisir, puis **{N:◀ Plus tôt}** ou **{N:Plus tard ▶}** pour la déplacer, **{N:Dupliquer}** ou **{N:Enlever}**.",
  "Règle **{N:Images par seconde}** : un petit nombre est lent, un grand nombre est rapide. Entre 8 et 12, une marche est déjà jolie.",
  "Choisis ce qui se passe **{N:À la fin}** (voir juste après).",
  "Touche **{N:Enregistrer}**, puis **{N:Poser dans la scène}** si tu veux un nouvel objet qui joue cette animation.",
 ]),
 ('img', 'animation_2.jpg', "La marche du pingouin : l'aperçu au milieu, les images dans l'ordre en bas"),
 ('tip', "Certains noms sont magiques : une animation nommée « marche » ou « saut » se joue **toute seule** quand le personnage marche ou saute, sans aucun nœud."),
 ('p', "**{N:À la fin}** propose trois choix :"),
 ('ul', [
  "**{N:En boucle}** : l'animation recommence sans fin (marcher, respirer).",
  "**{N:S'arrêter}** : elle reste sur la dernière image (tomber, ouvrir un coffre).",
  "**{N:Aller-retour}** : elle repart en arrière, puis en avant (une herbe dans le vent).",
 ]),

 ('h2', "3. Découper une planche", 'planche'),
 ('p', "Souvent, sur Internet, tous les dessins d'un personnage sont rangés **dans une seule grande image** : c'est une planche. YopNext la découpe pour toi."),
 ('ol', [
  "Dans l'écran de l'étape 2, touche **{N:Découper une planche...}**, puis choisis l'image.",
  "YopNext cherche tout seul le nombre de **{N:Colonnes}** et de **{N:Lignes}**. Si le quadrillage tombe mal, corrige avec **–** et **+**. **{N:Trouver pour moi}** relance la recherche.",
  "Au début, seule la première ligne est gardée, car il y a souvent une animation par ligne. Touche une autre ligne, ou **{N:Toutes}** pour garder toute la planche.",
  "Touche une case pour la garder ou l'enlever. Les cases vides sont déjà enlevées.",
  "Regarde l'aperçu, puis touche **{N:Créer l'animation}**.",
 ]),
 ('img', 'animation_3.jpg', "Une planche de 6 colonnes et 2 lignes, découpée toute seule. La première ligne est gardée"),
 ('att', "Une planche doit avoir un fond **transparent**. Si son fond est blanc ou coloré, YopNext trouve quand même les cases, mais le fond restera visible autour du personnage."),

 ('h2', "4. Faire bouger un objet", 'bouger'),
 ('p', "Touche dans la scène l'objet à faire bouger, puis **{N:Outils}**, **{N:Animation...}** et la carte **{N:Faire bouger un objet}**. Tu peux aussi le choisir après, dans la liste : à droite, **{N:Objets de la scène}** montre tout ce que tu as déjà posé (images, textes, boutons, particules…) et **{N:Images du projet}** montre tes images."),
 ('img', 'animation_4.jpg', "La liste pour choisir ce qui bouge : chaque objet de la scène a sa photo"),
 ('p', "Tout repose sur les **clés**. Une clé, c'est une photo de l'objet à un moment : où il est, sa taille, son inclinaison. Entre deux clés, YopNext fait avancer l'objet tout seul."),
 ('ol', [
  "En bas, la ligne du temps. La première clé, à 0 seconde, est le départ. Le **trait rouge** montre le moment où tu te trouves.",
  "Glisse le trait rouge jusqu'au moment voulu, par exemple 1 seconde.",
  "**Glisse l'objet** dans l'aperçu : une clé se pose toute seule au trait rouge.",
  "Avance encore le trait rouge et déplace l'objet : voilà une autre clé. Le chemin se dessine dans l'aperçu.",
  "Touche **{N:▶ Lire}** pour regarder.",
  "Écris un nom, touche **{N:Enregistrer}**, puis **{N:Poser dans la scène}** : l'objet fera ce mouvement quand le jeu démarre.",
 ]),
 ('img', 'animation_5.jpg', "Le chemin du pingouin, dans la vraie scène. Les ronds de la ligne du temps sont les clés"),
 ('p', "Pour changer une clé, touche son rond. Tu peux glisser ce rond pour l'avancer ou le retarder, ou te servir des réglages à droite :"),
 ('ul', [
  "**{N:Rotation}** : l'objet s'incline ou fait un tour complet.",
  "**{N:Taille}** : il grossit ou rapetisse. Au départ, il a toujours la même taille que dans la scène.",
  "**{N:Transparence}** : il s'efface ou apparaît peu à peu.",
  "**{N:Départ en douceur}** : il démarre lentement au lieu de partir d'un coup.",
  "**{N:Retourner l'image}** : il regarde de l'autre côté à partir de cette clé. Pratique pour un demi-tour.",
  "**{N:Enlever la clé}** : la clé disparaît. La première, elle, reste toujours.",
 ]),
 ('tip', "Si l'écran est petit, **fais glisser le menu de droite vers le haut** : le bouton **{N:Changer l'objet...}** est tout en bas. Et **{N:Voir la scène} : {N:non}** cache le décor quand il te gêne."),
 ('p', "À gauche, **{N:En boucle}** fait recommencer le mouvement sans fin, **{N:Durée}** règle sa longueur, et **↶** revient en arrière si tu t'es trompé. **↷** refait ce qui a été annulé (à partir de l'essai 259)."),

 ('h2', "5. Marcher en avançant : les blocs d'images", 'blocs'),
 ('p', "Un personnage qui glisse sans bouger les pattes, c'est bizarre. On ajoute donc son animation **dans** le mouvement :"),
 ('ol', [
  "Place le trait rouge là où il commence à marcher.",
  "Touche **{N:+ Images}** et choisis une animation, par exemple « marche ». Un bloc se pose sous la ligne du temps.",
  "Glisse le bloc pour le déplacer. Tire ses bords pour l'allonger : l'animation se répète tant que le bloc dure.",
  "Ajoute d'autres blocs à la suite : marche, saut, marche…",
 ]),
 ('p', "Touche un bloc pour régler sa **{N:Vitesse}**, sa **{N:Durée}**, ou pour **{N:Changer l'animation...}**. Entre deux blocs, le personnage reprend son animation normale."),
 ('tip', "Le projet **Essai animation**, dans la page d'accueil de YopNext, onglet **{N:Exemples}**, montre tout cela : un pingouin marche, saute, se retourne et revient. Ouvre son mouvement « promenade » avec **{N:Modifier une animation...}** pour voir comment il est fait."),

 ('h2', "6. Lancer une animation avec un nœud", 'noeuds'),
 ('p', "Un mouvement posé dans la scène part tout seul au début du jeu. Pour le lancer **à un moment précis**, on utilise des nœuds :"),
 ('ul', [
  "**{N:Jouer l'animation nommée}** : écris le nom de ton animation ou de ton mouvement. Tu peux choisir de la jouer **{N:Une fois}** ou **{N:En boucle}**.",
  "**{N:Jouer le mouvement}** et **{N:Arrêter le mouvement}** : pour les mouvements de l'étape 4.",
 ]),
 ('p', "Exemple : une étoile tourne quand on la touche."),
 ('ol', [
  "Avec l'outil, fais un mouvement « tourne » : l'étoile monte un peu, grossit et fait un tour. Règle **{N:En boucle}** sur « {N:non} », puis touche **{N:Enregistrer}**, sans la poser dans la scène.",
  "Ouvre les nœuds et ajoute l'événement **{N:Au clic sur un objet}**, réglé sur l'étoile.",
  "Relie-le au nœud **{N:Jouer l'animation nommée}**, réglé sur l'étoile, avec le nom « tourne ».",
  "Lance le jeu et touche l'étoile.",
 ]),
 ('att', "Si l'objet a une animation **et** un mouvement du même nom, le nœud joue l'animation. Donne-leur des noms différents."),

 ('h2', "Où sont mes animations ?", 'ou'),
 ('p', "Dans la fenêtre **{N:Assets}**, dossier **{N:Animations}**. Chaque animation y est **une seule ligne**, même si elle a vingt images. Touche-la, puis **{N:Modifier}** : l'outil s'ouvre directement dessus."),

 ('h2', "Quelques conseils", 'conseils'),
 ('ul', [
  "**Peu de clés, c'est plus beau.** Deux ou trois clés donnent souvent un mouvement plus souple que dix.",
  "**Pour une boucle sans saut**, la dernière clé doit ressembler à la première.",
  "**Tes images doivent avoir la même taille**, sinon le personnage tremble. Une planche découpée par YopNext n'a jamais ce problème.",
  "**Pour un ennemi qui fait les cent pas**, tu n'as pas besoin de clés : la façon de bouger **{N:Patrouille}** suffit.",
 ]),
]
