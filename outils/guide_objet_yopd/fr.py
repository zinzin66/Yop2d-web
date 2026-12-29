"""Guide « Les réglages d'un objet » (YopNext), en français. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Les réglages d'un objet dans YopNext"
MENU = "Réglages d'un objet"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "La fenêtre « Réglages » de YopNext, en 2D et en 3D : changer la place, la taille, l'image, la couleur et l'opacité d'un objet, sa matière, et lui donner un bruit de moteur."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 254. Les captures sont en anglais."
PIED = "YopNext · Réglages d'un objet"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "Chaque objet de ta scène a ses propres réglages : son nom, sa place, sa taille, son allure, sa façon de bouger. Tout est dans la fenêtre **{N:Réglages}**, à droite."),

 ('h2', "Ouvrir la fenêtre", 'ouvrir'),
 ('ol', [
  "Touche un objet dans la scène, ou son nom dans la liste **{N:Objets de la scène}** à gauche.",
  "Fais glisser le doigt dans la fenêtre pour voir la suite. Touche un titre jaune pour replier ou ouvrir une partie.",
 ]),
 ('img', 'objet_1.jpg', "En haut, le nom de l'objet. Dessous, les parties {N:Place}, {N:Apparence}, {N:Comportement} et {N:Variables}"),
 ('tip', "Il n'y a rien à valider : chaque changement se voit tout de suite dans la scène."),

 ('h2', "Le nom, l'image et le tag", 'nom'),
 ('ul', [
  "**Le crayon** : changer le nom. Les nœuds qui utilisent l'objet suivent tout seuls.",
  "**Le tableau** : prendre une autre image, ou un autre modèle en 3D. L'objet garde sa place, ses réglages et ses nœuds.",
  "**Le pinceau** (en 2D) : corriger l'image avec l'outil [Retouche](guide:retouche).",
  "**{N:Tag}** : une étiquette pour ranger des objets dans un groupe, par exemple « ennemi ». Un seul nœud peut alors agir sur tout le groupe.",
 ]),
 ('img', 'objet_3.jpg', "Le tableau est allumé : touche une image du bandeau, elle remplace celle de l'objet"),

 ('h2', "{N:Place}", 'place'),
 ('ul', [
  "**{N:Position}** : l'endroit du milieu de l'objet. X va de gauche à droite, Y de bas en haut.",
  "**{N:Largeur, hauteur}** : la taille. Tant que la petite **chaîne** est allumée, l'image n'est pas déformée. Éteins-la pour changer un seul nombre.",
  "**{N:Rotation (degrés)}** : tape un angle, ou fais glisser le curseur. 90 = un quart de tour. En 3D, deux lignes de plus penchent l'objet : lis [Bouger, tourner, pencher](guide:bandeau).",
  "**Z** (en 2D) : qui passe devant. Le plus grand nombre est dessiné devant ; + et − changent d'un cran.",
 ]),
 ('tip', "Plus rapide au doigt : tire l'objet pour le déplacer, les carrés pour la taille, le rond pour le tourner. Les cases servent à être précis."),

 ('h2', "{N:Apparence}", 'apparence'),
 ('img', 'objet_2.jpg', "La partie {N:Apparence} d'une image, en 2D"),
 ('ul', [
  "**{N:Visible}** : décoche pour cacher l'objet au début du jeu. Le nœud **{N:Montrer}** le fera apparaître.",
  "**{N:Fixé à l'écran}** (en 2D) : l'objet reste à sa place même quand la caméra bouge. À cocher pour un score ou un bouton.",
  "**{N:Opacité}** : 100 % = normal, 0 % = on ne le voit plus.",
  "**{N:Miroir}** et **{N:Tête en bas}** (en 2D) : retourner l'image.",
  "**{N:Animation au repos}** : ce que joue l'objet quand il ne fait rien, s'il a plusieurs animations.",
  "**{N:Couleur}** : teinte l'image. En blanc, elle garde ses vraies couleurs.",
 ]),

 ('h2', "Un objet 3D", 'trois-d'),
 ('img', 'objet_4.jpg', "Une forme 3D : elle a une largeur, une hauteur et une profondeur"),
 ('ul', [
  "**{N:Position}** a les cases X et Z. Pour la hauteur, tire la **flèche verte** dans la scène.",
  "Une forme (cube, boule...) a trois tailles. Un modèle a **{N:Taille (%)}** : 200 = deux fois plus grand.",
  "**{N:Fait de l'ombre}** : décoche-le pour les petits objets nombreux, le jeu sera plus fluide.",
 ]),

 ('h2', "{N:Matières} (en 3D)", 'matieres'),
 ('p', "Touche la **boule brillante**, à côté du tableau. À gauche, tu vois l'objet : tourne-le au doigt, et essaie-le de jour ou de nuit."),
 ('img', 'objet_5.jpg', "Les matières d'un cube"),
 ('ul', [
  "**{N:Modèle tout prêt}** : chrome, or, verre, caoutchouc... C'est le plus rapide pour commencer.",
  "**{N:Brillance}** et **{N:Métal}** : de mat à miroir.",
  "**{N:Lumière propre}** : l'objet brille même dans le noir. **{N:Transparence}** : on voit à travers.",
  "**{N:Forme simple}**, pour une forme, ou **{N:Comme dans le fichier}**, pour un modèle : tout remettre comme avant.",
 ]),
 ('tip', "Pour une forme, la matière change cet objet seulement. Pour un modèle, elle change tous les objets faits avec ce modèle."),

 ('h2', "Moteur, poussière et traces de pneus", 'moteur'),
 ('p', "Dans la partie **{N:Comportement}**, touche **{N:Son du moteur...}** puis choisis un moteur : voiture, camion, moto, kart... D'autres réglages apparaissent. **{N:▶ Écouter}** et **{N:Accélérer}** le font entendre tout de suite."),
 ('img', 'objet_6.jpg', "La fenêtre du moteur : le son suit la vitesse de l'objet pendant le jeu"),
 ('p', "En 3D, **{N:Poussière et traces...}** ajoute de la terre, de la fumée ou de la neige sous les roues, et des traces au sol. **{N:Faire déraper}** montre le résultat sans lancer le jeu."),
 ('img', 'objet_7.jpg', "Le choix de la poussière"),
 ('p', "Les autres réglages de cette partie sont dans l'aide [Comportement](guide:comportement)."),

 ('h2', "Annuler une erreur", 'annuler'),
 ('p', "En haut de l'écran, à côté des onglets, il y a deux flèches : **↶** annule ce qui vient d'être fait, **↷** le refait (à partir de l'essai 259). Elles marchent dans les pages **{N:Scène}** et **{N:Nœuds}**, pour les variables et pour les histoires, jusqu'à 60 fois de suite."),
 ('p', "Chaque outil (musique, animation, particules…) a ses propres flèches. Un fichier supprimé (image, son…) ne revient pas."),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**L'objet est invisible** : regarde si **{N:Visible}** est coché, puis si **{N:Opacité}** n'est pas à 0 %.",
  "**L'objet est caché par un autre** : en 2D, donne-lui un **Z** plus grand.",
  "**L'image est déformée** : allume la chaîne avant de changer la taille.",
  "**La couleur n'est pas la bonne** : une image est teintée. Choisis le blanc pour retrouver ses couleurs.",
  "**L'angle ne bouge pas pendant le jeu** : c'est l'angle de départ. Pour faire tourner l'objet, utilise le nœud **{N:Tourner}**.",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Pour donner une vie ou des points à un objet, lis [Les variables](guide:variables). Pour régler toute la scène, lis [Les réglages de la scène](guide:scene)."),
]
