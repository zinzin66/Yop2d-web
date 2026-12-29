"""Guide « Zone de contact » (YopNext), langue fr. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Régler la zone de contact d'un objet"
MENU = "Zone de contact"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Dans YopNext, l'outil Zone de contact dit où une image touche vraiment les autres : rectangle, rond, contour automatique ou points à la main. Fini les contacts dans le vide autour du dessin."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 286."
PIED = "YopNext · Zone de contact"
BLOCS = [

 ('h2', "À quoi ça sert", 'but'),
 ('p', "Une image est toujours un rectangle, mais ton dessin, lui, ne le remplit pas. La **zone de contact** est la partie qui touche vraiment : une balle s'arrête sur le dessin, plus sur le vide autour. Plus besoin de cacher un rond invisible derrière ton personnage."),

 ('h2', "1. Ouvrir l'outil", 'ouvrir'),
 ('p', "Il y a trois chemins, ils mènent au même écran (en 2D seulement) :"),
 ('ul', [
  "Depuis un objet : touche-le, puis l'icône avec des points aux coins, en haut de la fenêtre **{N:Réglages}**. Le bouton **{N:Zone de contact...}** est aussi dans la partie **{N:Comportement}**.",
  "Depuis le menu : **{N:Outils}**, puis **{N:Zone de contact...}**.",
  "Depuis tes images : **{N:Outils}**, **{N:Assets...}**, touche une image, puis **{N:Zone}**.",
 ]),
 ('img', 'zone_1.jpg', "L'icône en haut à droite, et le bouton {N:Zone de contact...} dans la partie {N:Comportement}"),

 ('h2', "2. Choisir une forme", 'forme'),
 ('ul', [
  "**{N:Rectangle}** : tire les ronds blancs. **{N:Serrer sur le dessin}** le met tout de suite à la bonne taille.",
  "**{N:Rond}** : le meilleur choix pour une balle ou un personnage rond.",
  "**{N:Automatique}** : YopNext suit le contour du dessin, sans la partie transparente. **{N:Simple}**, **{N:Moyen}** ou **{N:Précis}** règle la finesse.",
  "**{N:À la main}** : tu poses les points toi-même.",
 ]),
 ('img', 'zone_2.jpg', "{N:Automatique} a suivi le dessin en L : le creux ne compte plus"),
 ('tip', "Rien à enregistrer : tout est gardé tout de suite. Une erreur ? Touche **↶**."),

 ('h2', "3. Placer les points à la main", 'points'),
 ('p', "Commence par **{N:Automatique}**, puis touche **{N:Retoucher les points}** : tu n'as plus qu'à corriger."),
 ('ul', [
  "Glisse un point pour le déplacer.",
  "Touche un petit **+** entre deux points pour en ajouter un.",
  "Choisis un point, puis touche **{N:Enlever le point}**.",
  "Avec deux doigts, tu zoomes pour être plus précis.",
 ]),
 ('img', 'zone_3.jpg', "Le point orange est celui qu'on déplace"),

 ('h2', "4. Toutes les images, ou un seul objet ?", 'qui'),
 ('p', "La zone est rangée avec l'image : tous les objets qui la montrent en profitent, c'est **{N:Cette image partout}**. Si tu ouvres l'outil depuis un objet, tu peux choisir **{N:Cet objet seulement}** : les autres ne changent pas."),

 ('h2', "5. Essayer sans lancer le jeu", 'essayer'),
 ('p', "Touche **{N:Essayer}**, puis glisse la balle orange contre ton dessin : YopNext te dit si ça touche. **{N:Faire tomber des balles}** montre comment elles roulent dessus."),
 ('img', 'zone_4.jpg', "La balle orange est sur la zone : ça touche"),

 ('h2', "Bon à savoir", 'savoir'),
 ('ul', [
  "**Personnage de plateforme** : préfère un rond ou un rectangle. Avec un contour précis, il peut s'accrocher aux petits angles.",
  "**Personnage animé** : une seule zone sert pour toutes ses images.",
  "**Nouvelle image** : la première fois que tu la poses, YopNext met un rectangle serré autour du dessin. Les images déjà utilisées dans ton projet ne changent pas.",
  "**Le doigt** : **{N:Au clic sur un objet}** réagit toujours sur toute l'image.",
 ]),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**On passe à travers** : l'objet est sur **{N:Décor (traversable)}**. Choisis **{N:Solide (ne bouge pas)}** dans la partie **{N:Comportement}**.",
  "**Rien ne se passe au contact** : la zone ne fait que donner la forme. C'est le nœud **{N:Quand se touchent}** qui déclenche quelque chose.",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Choisis comment ton objet bouge avec [le comportement](guide:comportement), ou enlève le fond de ton image avec [Retouche](guide:retouche)."),
]
