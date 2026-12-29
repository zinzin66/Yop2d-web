"""Guide « Prendre, tenir et lancer un objet » (YopNext), langue : fr. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Prendre, tenir et lancer un objet dans YopNext"
MENU = "Prendre et lancer un objet"
SOUS_TITRE = "Guide · avec des images"
DESCRIPTION = "Ramasser un objet, le tenir dans la main et le lancer en cloche dans YopNext, en 2D, en 3D et en vue à la première personne, avec les nœuds en images."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 280."
PIED = "YopNext · Prendre et lancer un objet"
BLOCS = [
 ('p', "Le héros touche une balle : il la prend. Le joueur touche un bouton : la balle part. La méthode est la même en 2D et en 3D."),
 ('img', 'prendre_1.jpg', "En 2D : la balle en main, puis lancée"),

 ('h2', "Préparer les objets", 'objets'),
 ('p', "L'astuce : on utilise **trois balles**, et le joueur croit n'en voir qu'une."),
 ('ul', [
  "**balle** : celle qu'on ramasse. Écris `balle` dans sa case **{N:Tag}**.",
  "**balle en main** : place-la là où le héros doit la tenir, juste à côté de lui.",
  "**balle à lancer** : pose-la sur le sol, loin du jeu. Dans **{N:Comportement}**, choisis **{N:Tombe (gravité)}**. Ne lui donne pas de tag.",
 ]),
 ('p', "Crée aussi une [variable](guide:variables) `en_main`, qui commence à `0`. `0` = la main est vide, `1` = le héros tient la balle."),
 ('p', "Au début du jeu, la balle en main s'accroche au héros et se cache :"),
 ('img', 'prendre/{langue}/debut.png', "La balle suivra le héros partout"),

 ('h2', "Ramasser", 'ramasser'),
 ('p', "Le héros touche la balle : elle disparaît, et celle de sa main apparaît."),
 ('img', 'prendre/{langue}/ramasser.png', "**{N:Si variable}** : il ne prend rien si sa main est déjà pleine"),
 ('p', "Dans **{N:Détruire}**, choisis **{N:L'objet concerné}** : c'est la balle touchée. Tu peux donc poser plusieurs balles avec le même tag."),

 ('h2', "Lancer en 2D", 'lancer-2d'),
 ('img', 'prendre/{langue}/lancer_2d.png', "Une copie de la balle part devant le héros, et monte un peu"),
 ('ul', [
  "**{N:Bouton appuyé}** : YopNext ajoute tout seul le bouton **{N:Action}** à l'écran. Pour le changer, lis [Boutons et interface](guide:interface#hud).",
  "**{N:Tirer}** : plus la vitesse est grande, plus la balle va loin.",
  "**{N:Pousser (angle, force)}** : `90` = vers le haut. Plus la force est grande, plus la balle monte. Pour un tir tendu, enlève ce nœud.",
  "**{N:Attendre}** puis **{N:Donner un tag}** : après une demi-seconde, on peut ramasser la balle à nouveau.",
 ]),

 ('h2', "Lancer en 3D", 'lancer-3d'),
 ('p', "C'est la même suite, avec deux nœuds différents :"),
 ('img', 'prendre/{langue}/lancer_3d.png', "La copie apparaît dans la main, puis elle est lancée"),
 ('ul', [
  "**{N:Faire apparaître}** : la copie part de la balle en main.",
  "**{N:Régler la vitesse (3D)}** : **{N:Devant}** = la distance, **{N:Vers le haut}** = la cloche. Pour un tir tendu, mets `0` ou `1` vers le haut.",
 ]),
 ('att', "En 3D, donne à la balle en main la même **{N:Rotation (degrés)}** que le héros. Sinon, la balle part sur le côté ou en arrière."),

 ('h2', "Voir l'objet à la première personne", 'yeux'),
 ('p', "Dans [Réglages de la scène, onglet Caméra](guide:camera-3d#vues), suis ton héros et choisis la vue **{N:Dans ses yeux}**."),
 ('img', 'prendre_2.jpg', "En 3D, par les yeux du héros : la balle en main, puis lancée"),
 ('p', "Règle ensuite la balle en main. Elle gardera cette allure pendant tout le jeu :"),
 ('ul', [
  "**{N:Position}** : place-la devant le héros, un peu sur le côté. Pour la hauteur, tire la flèche verte.",
  "**{N:Rotation (degrés)}** : tourne-la. Pour la pencher, lis [Bouger, tourner, pencher](guide:bandeau).",
  "**{N:Taille (%)}** pour un modèle, ou les trois tailles pour une forme.",
 ]),
 ('tip', "Lance le jeu pour voir, puis corrige. Avec un personnage, il faut souvent placer l'objet assez loin devant lui, environ 3 mètres : plus près, la caméra ne le voit pas."),
 ('p', "Ton objet doit être tourné autrement que le héros, comme une épée ? Ajoute un petit cube, tourné comme le héros. Accroche-le et cache-le au début du jeu, lui aussi. Puis choisis ce cube dans **{N:Faire apparaître}**, à la place de la balle en main."),

 ('h2', "Cacher le corps du héros", 'corps'),
 ('p', "Avec la vue **{N:Dans ses yeux}**, on ne voit normalement pas le corps. S'il gêne quand même, rends-le transparent :"),
 ('img', 'prendre/{langue}/corps.png', "Le héros est invisible, mais il peut encore ramasser"),
 ('p', "Pour enlever aussi son ombre, décoche **{N:Fait de l'ombre}** dans ses réglages."),
 ('att', "N'utilise pas **{N:Cacher}** sur le héros : un objet caché ne touche plus rien, il ne pourrait plus ramasser."),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**Il ne ramasse rien** : regarde si le tag est écrit pareil sur la balle et dans le nœud.",
  "**Il reprend la balle dès qu'il la lance** : la balle à lancer ne doit pas avoir de tag, et il faut le nœud **{N:Attendre}**.",
  "**La balle reste en l'air** : donne le comportement **{N:Tombe (gravité)}** à la balle à lancer.",
  "**On ne voit pas la balle en main** : éloigne-la un peu devant le héros.",
 ]),
]
