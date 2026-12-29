"""Guide « Animer un modèle 3D » (YopNext), langue : fr. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Animer un modèle 3D dans YopNext"
MENU = "Animation 3D"
SOUS_TITRE = "Guide · avec captures d'écran"
DESCRIPTION = "Ouvrir un coffre, faire saluer un robot, bouger les bras d'un personnage : l'outil Animation 3D de YopNext anime un modèle 3D au doigt, sans rien installer d'autre."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 267. Les captures sont en français."
PIED = "YopNext · Animation 3D"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "Un modèle 3D arrive souvent immobile. Avec l'outil **{N:Animation 3D}**, tu lui donnes un mouvement, directement dans YopNext. Il y a 3 façons de faire :"),
 ('ul', [
  "**{N:Pièces}** : bouger un morceau du modèle, comme le couvercle d'un coffre, une porte ou une roue.",
  "**{N:Squelette}** : plier les bras, les jambes ou la tête d'un personnage qui a déjà des os.",
  "**{N:Prêter une animation}** : copier le mouvement d'un personnage sur un autre.",
 ]),

 ('h2', "Ouvrir l'outil", 'ouvrir'),
 ('ol', [
  "Touche **{N:Outils}** en haut de l'écran, puis **{N:Animation 3D...}**.",
  "Dans la fenêtre **{N:Choisir un modèle}**, touche l'image du modèle à animer.",
  "Choisis l'onglet **{N:Pièces}** ou **{N:Squelette}**.",
 ]),
 ('img', 'menus/{langue}/outils.png', "{N:Animation 3D...} est dans le menu {N:Outils}"),
 ('img', 'anim3d_2.jpg', "Tous les modèles 3D du projet, avec leur image"),
 ('tip', "La liste est vide ? Importe d'abord un modèle dans les Assets. Les formats acceptés sont dans [L'essentiel à savoir](guide:essentiel)."),

 ('h2', "L'écran de l'outil", 'ecran'),
 ('img', 'anim3d_3.jpg', "À gauche les pièces, au milieu le modèle, à droite les réglages, en bas le temps"),
 ('ul', [
  "**À gauche** : la liste des pièces ou des os. Tu peux aussi toucher la pièce sur le modèle. Une boule jaune montre celle qui est choisie.",
  "**Au milieu** : glisse le doigt pour tourner autour du modèle.",
  "**À droite** : les curseurs de la pièce. La page **{N:Tourner}** la penche ou la fait pivoter, la page **{N:Déplacer, taille}** la déplace, la grossit ou la rapetisse.",
  "**En bas** : les images clés. Une image clé, c'est une pose à un moment précis. YopNext calcule tout seul le mouvement entre deux poses.",
 ]),

 ('h2', "Exemple : un coffre qui s'ouvre", 'coffre'),
 ('ol', [
  "Ouvre le modèle du coffre et touche **{N:Nouvelle}** : tu as 3 images clés, à 0, 0,5 et 1 seconde.",
  "Touche la dernière (1), puis **{N:− Image clé}**. Il en reste 2 : fermé, puis ouvert.",
  "Touche l'image clé 0,5, puis le couvercle dans la liste de gauche.",
  "Glisse le curseur **{N:Pencher en avant / en arrière}** jusqu'à ce que le couvercle soit ouvert.",
  "Décoche **{N:En boucle}** : le coffre s'ouvrira une fois et restera ouvert.",
  "Touche **{N:Lecture}** pour regarder, puis **{N:Enregistrer}**.",
 ]),
 ('img', 'anim3d_5.jpg', "Le couvercle est penché en arrière sur la 2e image clé, et {N:En boucle} est décoché"),
 ('tip', "Pour voir le résultat tout de suite, ouvre le projet en ligne « Essai animation 3D » (page **{N:Exemples}**) : touche le coffre, il s'ouvre. Le robot te salue."),

 ('h2', "Régler le temps", 'temps'),
 ('ul', [
  "Chaque image clé montre son moment, en secondes. **Glisse-la** pour aller plus vite ou plus lentement. La première reste à 0.",
  "Glisse la **dernière** vers la droite pour rallonger l'animation.",
  "**{N:+ Image clé}** ajoute une pose, **{N:− Image clé}** enlève celle qui est choisie.",
  "Le trait jaune montre où en est la lecture.",
  "Une erreur ? Les flèches **↶** et **↷** annulent et refont.",
 ]),

 ('h2', "Bouger un personnage avec son squelette", 'squelette'),
 ('img', 'anim3d_4.jpg', "Dans {N:Squelette}, la liste montre les os du personnage"),
 ('ol', [
  "Dans l'onglet **{N:Squelette}**, choisis une image clé, puis un os, par exemple le haut du bras.",
  "Règle les curseurs à droite. Tout ce qui est attaché à cet os le suit : la main suit le bras.",
  "**{N:Copier la pose de l'autre côté}** fait la même chose avec l'autre bras ou l'autre jambe.",
 ]),

 ('h2', "Prêter une animation", 'preter'),
 ('p', "Prêter, c'est **copier un mouvement d'un personnage sur un autre**. Par exemple, le squelette sait lever les bras de joie et le chevalier ne sait rien faire. Tu prêtes ce mouvement au chevalier : il sait le faire aussi, et le squelette ne perd rien. Essaie avec le projet en ligne « Essai animation 3D » :"),
 ('ol', [
  "Dans **{N:Animation 3D...}**, touche le **chevalier** : c'est lui qui va apprendre.",
  "Touche l'onglet **{N:Prêter une animation}**.",
  "Dans **{N:Autre modèle}**, choisis le **squelette** : c'est lui qui sait déjà.",
  "Dans **{N:Ses animations}**, touche **Cheer** (« crier de joie »).",
  "Touche **{N:Prêter à ce modèle}**, puis **{N:Lecture}** : le chevalier bouge.",
  "Touche **{N:Enregistrer}** et lance le jeu : il bouge aussi dans le jeu.",
 ]),
 ('img', 'anim3d_6.jpg', "À droite : le squelette est choisi, puis son animation « Cheer »"),
 ('img', 'anim3d_7.jpg', "Le chevalier fait maintenant le geste du squelette"),
 ('att', "Les deux personnages doivent avoir les **mêmes noms d'os**. C'est souvent le cas s'ils viennent du même pack. Une animation prêtée peut être renommée, raccourcie, rallongée ou supprimée, mais pas retouchée pose par pose."),

 ('h2', "Dans le jeu", 'jeu'),
 ('p', "Si l'animation s'appelle « repos », « marche », « course » ou « saut », le jeu la joue tout seul au bon moment. Si c'est la seule animation du modèle, elle joue dès le début."),
 ('p', "**Ouvrir le coffre quand on le touche** : **{N:Au démarrage}** → **{N:Vitesse de l'animation}** à 0, et le coffre attend. Puis **{N:Au clic sur un objet}** → **{N:Vitesse de l'animation}** à 1, et il s'ouvre."),
 ('p', "Pour lancer une animation précise parmi plusieurs, utilise le nœud **{N:Jouer l'animation nommée}** et écris son nom."),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**L'onglet {N:Squelette} est vide** : ce modèle n'a pas d'os. L'outil n'en fabrique pas : utilise **{N:Pièces}**.",
  "**Il n'y a qu'une seule pièce** : le modèle est d'un seul bloc, son couvercle ou sa porte ne peut pas bouger à part.",
  "**Le coffre se referme sans arrêt** : décoche **{N:En boucle}**.",
  "**L'animation ne peut pas être prêtée** : les os des deux modèles n'ont pas les mêmes noms.",
  "**C'est serré sur un téléphone** : tourne-le à l'horizontale.",
 ]),

 ('h2', "Aller plus loin", 'plus'),
 ('p', "Pour animer un personnage en 2D, lis [Animation](guide:animation). Pour régler un objet 3D dans la scène, lis [Réglages d'un objet](guide:objet)."),
]
