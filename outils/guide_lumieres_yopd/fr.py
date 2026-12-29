"""Guide « Régler les lumières » (YopNext), langue : fr. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Régler les lumières en 2D et en 3D dans YopNext"
MENU = "Régler les lumières"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Faire la nuit, poser une lampe et changer sa force dans YopNext, en 2D et en 3D, dans l'éditeur ou avec les nœuds, avec des images."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 276."
PIED = "YopNext · Régler les lumières"
BLOCS = [
 ('h2', "En 2D : la nuit et les objets qui éclairent", '2d'),
 ('p', "En 2D, tout est éclairé au départ. Fais d'abord la nuit, puis choisis les objets qui éclairent."),
 ('img', 'lumieres_1.jpg', "Le héros éclaire à 4 mètres, le feu à 2,5 mètres"),
 ('img', 'lumieres/{langue}/nuit_2d.png', "La nuit tombe, puis le héros éclaire autour de lui"),
 ('ul', [
  "**{N:Obscurité}** : `0` = plein jour, `100` = tout noir. Essaie `85`.",
  "**{N:Lumière}** : choisis l'objet qui éclaire, puis la distance en mètres. `2` = petite lueur, `8` = grande lumière, `0` = éteinte.",
 ]),
 ('tip', "La lumière suit l'objet. Pour plusieurs lampes, mets un nœud **{N:Lumière}** par objet. Pour la changer pendant le jeu, utilise encore ce nœud avec un autre nombre."),
 ('h2', "En 3D : poser une lampe", 'lampe'),
 ('p', "Touche **{N:+ Ajouter...}** et ouvre la famille **{N:Lumières}** :"),
 ('ul', [
  "**{N:Lampe}** : elle éclaire tout autour d'elle.",
  "**{N:Torche}** : pareil, avec une flamme, et sa lumière tremble un peu.",
  "**{N:Projecteur}** : il éclaire dans une direction. Tourne l'objet pour viser. Le menu **{N:Effet}** propose **{N:Vers l'avant}**, **{N:Vers le bas}** ou **{N:Spectacle (tache nette, ombres)}**.",
 ]),
 ('p', "Touche ensuite ta lampe. Dans la fenêtre **{N:Réglages}** :"),
 ('ul', [
  "**{N:Couleur}** : elle donne la couleur **et la force** de la lumière. Une couleur claire éclaire fort, une couleur sombre éclaire peu.",
  "**{N:Largeur, hauteur, profondeur}** : plus l'objet est grand, plus il éclaire loin. Touche **{N:▶  Jouer}** pour bien voir le résultat.",
 ]),
 ('img', 'lumieres_2.jpg', "La même lampe, avec trois couleurs : `#ffffff`, `#808080` et `#303030`"),
 ('h2', "En 3D : faire la nuit", 'nuit-3d'),
 ('p', "En plein jour, une lampe se voit à peine. Ouvre **{N:Réglages de la scène}**, onglet **{N:Ambiance}** :"),
 ('ul', [
  "**{N:Force}** (partie **{N:Soleil}**) : baisse-la. `0` = plus de soleil.",
  "**{N:Lumière générale}** : choisis une couleur très sombre, par exemple un bleu nuit.",
 ]),
 ('h2', "En 3D : changer la lampe pendant le jeu", 'jeu'),
 ('p', "Le nœud **{N:Changer la couleur}** change aussi la lumière de la lampe. Ici, on touche la lampe et elle éclaire moins :"),
 ('img', 'lumieres/{langue}/lampe_couleur.png', "Un toucher baisse la lampe"),
 ('ul', [
  "`#ffffff` : la force maximum, en blanc.",
  "`#808080` : plus faible.",
  "`#303030` : très faible.",
  "`#000000` : éteinte.",
 ]),
 ('tip', "Pour une lumière chaude, essaie `#ffb060`, puis `#805830` pour la même en plus faible."),
 ('p', "Pour baisser la lumière en plusieurs fois, mets un nœud **{N:Attendre}** entre deux couleurs :"),
 ('img', 'lumieres/{langue}/lampe_douce.png', "La lampe baisse en deux fois"),
 ('p', "Les nœuds **{N:Cacher}** et **{N:Montrer}** éteignent et rallument aussi la lampe, mais l'objet disparaît avec sa lumière."),
 ('h2', "Une lampe qui grésille", 'gresille'),
 ('p', "La lampe éclaire tantôt fort, tantôt faiblement, au hasard, comme une ampoule fatiguée :"),
 ('img', 'lumieres/{langue}/gresille.png', "Dix fois par seconde, YopNext tire au hasard : fort ou faible"),
 ('ul', [
  "**{N:Répéter toutes les}** : `0.1` seconde, et `0` fois pour ne jamais s'arrêter. Relie sa sortie **{N:chaque}**.",
  "**{N:Une chance sur 100}** : `70` % du temps, la lampe éclaire fort (sortie **{N:oui}**). Sinon, elle éclaire peu (sortie **{N:non}**).",
  "Pour une lampe presque en panne, mets `40` %. Pour des coupures complètes, mets `#000000` à la place de `#303030`.",
 ]),
 ('tip', "Pour une flamme qui tremble, prends l'objet **{N:Torche}** : il le fait tout seul, sans nœud."),
 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**La lampe 3D n'éclaire rien** : la scène est trop claire, ou le décor est trop loin. Fais la nuit, ou agrandis la lampe.",
  "**En 2D, le nœud {N:Lumière} ne fait rien** : il manque le nœud **{N:Obscurité}**, ou il est à `0`.",
  "**La lampe n'est pas assez forte** : le blanc `#ffffff` est le maximum. Pose une deuxième lampe à côté.",
  "**{N:Halo lumineux} n'éclaire pas le décor** : c'est seulement une lueur dessinée autour de l'objet.",
 ]),
 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Lis aussi [Réglages de la scène](guide:scene) · [Les bases avec les nœuds](guide:bases)"),
]
