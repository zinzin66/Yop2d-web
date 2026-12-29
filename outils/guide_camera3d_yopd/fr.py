"""Guide « Caméra d'une scène 3D » (YopNext), langue : fr. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Régler la caméra d'une scène 3D dans YopNext"
MENU = "Caméra d'une scène 3D"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Choisir la vue d'un jeu 3D dans YopNext : derrière le héros, dans ses yeux, de dessus ou comme dans l'éditeur, sans aucun nœud."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 254. Les captures sont en français."
PIED = "YopNext · Caméra d'une scène 3D"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "Tu choisis comment le joueur voit ton jeu 3D : derrière le héros, par ses yeux, de dessus... **Aucun nœud** n'est nécessaire."),

 ('h2', "Ouvrir la fenêtre", 'ouvrir'),
 ('img', 'camera3d_1.jpg', "Le bouton {N:Réglages de la scène...} est à droite, sous le tag de l'objet"),
 ('ol', [
  "Dans la fenêtre **{N:Réglages}**, à droite, touche **{N:Réglages de la scène...}**, puis l'onglet **{N:Caméra}**.",
  "Dans **{N:Suivre l'objet}**, choisis ton héros ou ta voiture.",
  "Dans **{N:Vue}**, choisis une des 4 vues, puis lance le jeu pour la voir.",
 ]),

 ('h2', "Les 4 vues", 'vues'),
 ('ul', [
  "**{N:Comme dans l'éditeur}** : la caméra garde l'angle que tu as dans l'éditeur et suit l'objet.",
  "**{N:Derrière lui}** : la caméra reste dans son dos et tourne avec lui. Pratique pour une course ou une aventure.",
  "**{N:Dans ses yeux}** : on voit ce qu'il voit. Pratique pour explorer ou pour un jeu de tir.",
  "**{N:De dessus}** : la caméra regarde le sol, juste au-dessus de lui. Pratique pour un labyrinthe.",
 ]),
 ('img', 'camera3d_3.jpg', "Le menu {N:Vue} et ses 4 choix"),
 ('tip', "Essaie-les une par une et garde celle qui te plaît. La distance s'adapte toute seule à la taille de l'objet."),

 ('h2', "Voir plus large ou plus loin", 'champ'),
 ('img', 'camera3d_2.jpg', "L'onglet {N:Caméra} d'une scène 3D"),
 ('ul', [
  "**{N:Champ de vision}** : un grand nombre montre plus de décor, un petit fait un zoom. Au départ : 50°.",
  "**{N:Distance de vue}** : au-delà, le décor n'est plus dessiné. Un petit nombre peut rendre le jeu plus fluide. Au départ : 300 m.",
 ]),

 ('h2', "Choisir la vue de départ", 'depart'),
 ('p', "Ces boutons servent quand **{N:Suivre l'objet}** est sur **{N:Aucun}**, ou avec la vue **{N:Comme dans l'éditeur}**. Sans eux, le jeu part de la vue que tu as dans l'éditeur en touchant Jouer."),
 ('ul', [
  "**{N:Garder la vue actuelle}** : place d'abord la vue comme tu veux dans la scène. Le jeu partira toujours de là.",
  "**{N:Revoir la vue gardée}** : l'éditeur revient à cette vue.",
  "**{N:Oublier la vue gardée}** : le jeu repart de la vue de l'éditeur.",
 ]),

 ('h2', "Changer de vue pendant le jeu", 'jeu'),
 ('p', "Le nœud **{N:Vue de la caméra (3D)}** change la vue quand tu veux, par exemple quand on touche un bouton. Il a les mêmes choix ; **{N:Vue normale}** remet la caméra comme dans l'éditeur."),

 ('h2', "Tourner la caméra au doigt", 'doigt'),
 ('p', "À partir de l'essai 278 : un pouce fait marcher le héros, l'autre fait tourner la caméra autour de lui."),
 ('ol', [
  "Dans l'onglet **{N:Caméra}**, coche **{N:Tourner la caméra au doigt}**.",
  "Lance le jeu : un pouce sur le joystick, l'autre glisse n'importe où ailleurs sur l'écran.",
 ]),
 ('img', 'camera3d_4.jpg', "Un pouce sur le joystick, l'autre qui glisse : la caméra tourne autour du chevalier"),
 ('ul', [
  "**La caméra suit toujours le héros**, et le joystick l'emmène là où elle regarde.",
  "**Les vues possibles** : **{N:Comme dans l'éditeur}**, **{N:Derrière lui}** et **{N:Dans ses yeux}**. Avec **{N:De dessus}**, le doigt ne tourne rien.",
  "**Près d'un mur solide**, la caméra s'approche ou monte au-dessus du héros. Un objet qui n'est pas solide ne l'arrête pas.",
  "**Pendant le jeu** : le nœud **{N:Caméra au doigt}**, avec le choix **{N:Autour du héros (3D)}**, l'allume quand tu veux ; **{N:Non}** l'éteint.",
 ]),

 ('h2', "Une caméra qui respire", 'respiration'),
 ('p', "Dans un jeu d'horreur, la vue peut monter et descendre doucement, comme une respiration. Avec la vue **{N:Dans ses yeux}**, la caméra est à la hauteur des yeux du héros : s'il grandit un tout petit peu, la vue monte."),
 ('img', 'camera3d/{langue}/respiration.png', "Le héros grandit pendant 2 secondes, puis reprend sa taille"),
 ('ul', [
  "**{N:Répéter toutes les}** : `4` secondes, et `0` fois pour ne jamais s'arrêter. Relie sa sortie **{N:chaque}**. La première respiration commence au bout de 4 secondes.",
  "**{N:Grandir en douceur}** : choisis ton héros. Taille `1.05` pour monter, puis `1` pour redescendre. Plus discret : `1.02`. Plus fort : `1.08`.",
  "Pour un héros essoufflé, mets `2` secondes dans **{N:Répéter toutes les}** et `1` seconde dans les trois autres nœuds. Garde cette règle : **{N:Répéter toutes les}** dure deux fois plus longtemps que les autres.",
 ]),
 ('tip', "Pour un moment de peur, ajoute le nœud **{N:Tremblement}** : c'est une secousse, pas un mouvement doux. Aucun nœud ne penche encore la caméra."),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**La vue choisie ne change rien** : **{N:Suivre l'objet}** est resté sur **{N:Aucun}**.",
  "**Rien ne bouge dans l'éditeur** : c'est normal, la vue choisie se voit seulement en lançant le jeu.",
  "**La vue change toute seule en jeu** : un nœud de caméra passe après ce réglage, c'est lui qui gagne.",
  "**Le décor disparaît au loin** : augmente **{N:Distance de vue}**, et regarde aussi le brouillard dans l'onglet **{N:Ambiance}**.",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Pour le ciel, le soleil et le brouillard, lis [Les réglages de la scène](guide:scene). Pour faire bouger ton héros, lis [Le comportement d'un objet](guide:comportement)."),
]
