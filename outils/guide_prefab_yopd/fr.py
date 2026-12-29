"""Guide « Prefab » (YopNext), en français. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Créer un prefab dans YopNext"
MENU = "Prefab"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Dans YopNext, un prefab est une scène transformée en un seul objet : un personnage avec son nom, un ennemi, un bouton... On le fabrique une fois, puis on le pose partout, avec ses nœuds."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 254. Les captures sont en français."
PIED = "YopNext · les prefabs"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "Un **prefab**, c'est une petite scène que tu poses dans une autre **comme un seul objet**. Tu fabriques ton ennemi, ton bouton ou ton personnage **une seule fois**, puis tu le poses autant de fois que tu veux. Ses images, ses textes, ses nœuds et ses variables viennent avec lui."),
 ('p', "L'exemple de ce guide : un personnage avec son nom au-dessus de la tête. Quand le personnage bouge, le nom le suit."),

 ('h2', "1. Préparer la scène du prefab", 'preparer'),
 ('ol', [
  "Touche le nom de la scène, en haut de l'écran : la fenêtre **{N:Scènes}** s'ouvre. Touche **{N:+ Scène 2D}**.",
  "Touche **{N:Renommer...}** et donne un nom clair, par exemple « player » : ce sera le nom du prefab.",
  "Dans cette scène, pose d'abord le **personnage**, puis le **texte** au-dessus de sa tête. Ajoute des nœuds si tu en as besoin.",
  "Rouvre la fenêtre **{N:Scènes}**, choisis ta scène et touche **{N:→ Prefab}**. C'est fait.",
 ]),
 ('img', 'prefab_1.jpg', "La scène « player » et la fenêtre {N:Scènes} : le bouton {N:→ Prefab} est à droite"),
 ('att', "Pose le personnage **en premier**. C'est le premier objet de la scène qui conduit : pendant le jeu, tous les autres le suivent."),

 ('h2', "2. Poser le prefab dans ton jeu", 'poser'),
 ('ol', [
  "Ouvre la scène de ton jeu et touche **{N:+ Ajouter...}**.",
  "Dans la famille **{N:Prefabs}**, choisis **{N:Prefab (une scène posée ici)}**, puis touche **{N:Ajouter}**.",
  "Un bandeau s'ouvre en bas avec tous tes prefabs. Touche le tien : il arrive au milieu de la vue, devant ce qui est déjà là.",
 ]),
 ('img', 'prefab_2.jpg', "La famille {N:Prefabs} de la fenêtre d'ajout"),
 ('img', 'prefab_3.jpg', "Le bandeau des prefabs, en bas. Dans la liste, « player » tient sur une seule ligne"),

 ('h2', "3. Un seul bloc", 'bloc'),
 ('p', "Le prefab posé se comporte comme **un seul objet**. Un cadre orange l'entoure. Si tu le glisses, le tournes ou l'agrandis, tout ce qu'il contient suit."),
 ('img', 'prefab_4.jpg', "Le bloc « player » déplié : son image et son texte sont rangés dessous"),
 ('ul', [
  "**Le petit « + »** au bout de sa ligne montre les objets qu'il contient, « − » les range. Touche l'un d'eux pour le régler ou le déplacer **tout seul**.",
  "**{N:Dupliquer}** pose le prefab une deuxième fois, juste à côté, avec ses nœuds.",
  "**{N:Supprimer}** enlève le bloc entier.",
  "**{N:Défaire}** casse le bloc : ses objets redeviennent des objets ordinaires.",
 ]),

 ('h2', "4. Pendant le jeu", 'jeu'),
 ('p', "Le bouton **{N:En jeu : ensemble}** est déjà réglé : quand le personnage avance, son nom avance avec lui, **sans aucun nœud**."),
 ('img', 'prefab_5.jpg', "Le jeu lancé : le nom reste au-dessus du personnage"),
 ('p', "Tu veux que chaque objet bouge de son côté ? Touche ce bouton : il devient **{N:En jeu : libres}**."),
 ('att', "Les objets suivent les **déplacements** du premier. S'il tourne ou change de taille pendant le jeu, les autres ne le font pas."),

 ('h2', "5. Modifier un prefab", 'modifier'),
 ('p', "Ouvre sa scène, change ce que tu veux, et c'est tout : la prochaine fois que tu poses le prefab, il est à jour."),
 ('att', "Les exemplaires **déjà posés** ne changent pas. Supprime-les et repose le prefab pour avoir la nouvelle version."),

 ('h2', "Quelques idées", 'idees'),
 ('ul', [
  "**Un personnage et sa vie** : dans le texte, écris `{vie}` pour afficher la variable « vie ». Le nombre reste au-dessus de sa tête.",
  "**Un ennemi** : son image et les nœuds qui le font marcher. Pose-le dix fois dans ton niveau.",
  "**Un bouton de menu** : le fond, le texte et le nœud qui change de scène, prêts pour tous tes écrans.",
 ]),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**Les objets bougent séparément** : ce prefab a été posé avant l'essai 254. Supprime ses objets et pose-le de nouveau.",
  "**Le prefab est gris dans le bandeau** : un prefab 2D se pose dans une scène 2D, un prefab 3D dans une scène 3D.",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Donne vie à ton personnage avec [l'outil Animation](guide:animation), ou soigne son nom avec [la fenêtre Texte](guide:texte)."),
]
