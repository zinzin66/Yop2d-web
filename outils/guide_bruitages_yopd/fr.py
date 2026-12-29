TITRE = "Créer un bruitage pour son jeu"
MENU = "Bruitages"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Dans YopNext, l'outil Bruitages fabrique les sons de ton jeu : laser, saut, pièce, explosion… On touche un son, on l'entend, on le change et on le met dans le jeu. 29 sons tout prêts et 435 vrais sons enregistrés."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 284."
PIED = "YopNext · l'outil Bruitages"
BLOCS = [
 ('h2', "Un son en trois gestes", 'rapide'),
 ('ol', [
  "Touche **{N:Outils}**, puis **{N:Bruitages...}**.",
  "Dans la liste de gauche, touche un son, par exemple **{N:Laser}** : tu l'entends tout de suite.",
  "Il te plaît ? Touche **{N:Créer le son}**, puis **{N:Valider}**. Il est dans ton projet.",
 ]),
 ('img', 'menus/{langue}/outils.png', "Le menu {N:Outils} : {N:Bruitages...} est dans le groupe {N:Effets et sons}"),

 ('h2', "Choisir un son", 'choisir'),
 ('img', 'bruitages/{langue}/1.png', "À gauche, la liste des sons. À droite, le dessin du son et ses réglages"),
 ('ul', [
  "Touche le nom d'un groupe pour l'ouvrir ou le fermer : **{N:Tirs et coups}**, **{N:Personnage}**, **{N:Gagner et perdre}**, **{N:Boutons et menus}**, **{N:Décor (bruitage)|Décor}**.",
  "**{N:Au hasard}** invente un son. Touche encore le même bouton : tu en as un autre.",
  "**{N:Varier un peu}** garde ton son, mais le change légèrement.",
  "**{N:▶ Écouter}** le rejoue. Tu peux aussi toucher son dessin.",
  "**↶** et **↷** reviennent en arrière ou refont : tu ne perds rien en essayant.",
 ]),
 ('tip', "Sur un téléphone tenu debout, la liste et les réglages ne sont pas ensemble : passe de l'un à l'autre avec **{N:Choisir}** et **{N:Régler}**."),

 ('h2', "Changer le son", 'regler'),
 ('p', "Glisse un curseur, puis lâche-le : tu entends le résultat."),
 ('ul', [
  "**{N:Quel son ?}** : la matière du son. Par exemple **{N:Console (son)|Console}** pour un vieux jeu vidéo, **{N:Souffle}** pour du vent ou une explosion, **{N:Métal (son)|Métal}** pour une cloche.",
  "**{N:Hauteur (bruitage)|Hauteur}** : grave ou aigu.",
  "**{N:Glissement (bruitage)|Glissement}** : le son monte (un saut) ou descend (un laser).",
  "**{N:Durée (bruitage)|Durée}** : court ou long.",
  "**{N:Souffle mélangé}** : ajoute du bruit, pour un son plus sale.",
  "**{N:Vibrato (la note tremble)}** : la note tremble.",
 ]),

 ('h2', "Où l'entend-on ?", 'lieu'),
 ('p', "Sous les curseurs, **{N:Où l'entend-on ?}** place le son quelque part, en un seul toucher : **{N:Petite pièce}**, **{N:Grotte}**, **{N:Au loin}**, **{N:Radio}**, **{N:Sous l'eau}**, **{N:Derrière un mur}**, **{N:Console rétro}** ou **{N:Robot}**. **{N:Sans effet}** enlève tout."),

 ('h2', "Les vrais sons enregistrés", 'vrais'),
 ('p', "Tout en bas de la liste, touche **{N:Télécharger}** : 435 vrais sons arrivent (impacts, pas, voix…). Il faut Internet une seule fois."),
 ('img', 'bruitages/{langue}/3.png', "Les {N:Vrais sons enregistrés}, et les boutons de {N:Où l'entend-on ?}"),
 ('ul', [
  "**{N:Hauteur (demi-tons)}** : plus grave ou plus aigu.",
  "**{N:Vitesse (bruitage)|Vitesse}** : plus lent ou plus rapide.",
  "**{N:Couper le début}** et **{N:Couper la fin}** : ne garde que le bon morceau.",
 ]),
 ('tip', "La case **{N:Chercher}** trouve un son par son nom. Les vrais sons ont des noms anglais : essaie `wood` (bois), `metal` ou `glass` (verre)."),

 ('h2', "Tous les réglages", 'tout'),
 ('p', "Pas besoin d'y toucher pour faire de bons sons. Si tu veux aller plus loin, touche **{N:Tous les réglages}**, puis le nom d'une partie pour l'ouvrir."),
 ('img', 'bruitages/{langue}/2.png', "{N:Tous les réglages} : le mot {N:réglé} montre les parties que tu as changées"),
 ('ul', [
  "**{N:Le son de départ}** : par exemple **{N:Saut de note (demi-tons)}**, le petit « ding » plus haut d'une pièce.",
  "**{N:Le volume au fil du son}** : il arrive d'un coup ou doucement, il s'éteint vite ou lentement.",
  "**{N:Un 2e son mélangé}** : deux sons en même temps, pour un bruit plus riche.",
  "**{N:Filtre (son)|Filtre}** : plus sourd, plus fin, ou comme au téléphone.",
  "**{N:Effets (son)|Effets}** : la salle, l'écho, la distorsion, le son rétro.",
  "**{N:Répéter (son)|Répéter}** : le son se joue plusieurs fois, comme des pas.",
  "**{N:Pour finir}** : le volume, et **{N:Jouer à l'envers}**.",
 ]),

 ('h2', "L'entendre dans le jeu", 'jeu'),
 ('p', "Ton son est dans les **{N:Assets}**, dossier **{N:Sons}**. Pour le jouer, utilise le nœud **{N:Jouer un son}** et choisis ton son dans sa liste."),
 ('img', 'bases/{langue}/jouer_son.png', "À chaque appui sur le bouton, on entend le son"),
 ('p', "Tu débutes avec les nœuds ? Lis [Jouer un son](guide:bases#jouer-son)."),

 ('h2', "Retoucher un son déjà fait", 'modifier'),
 ('ol', [
  "Touche **{N:Outils}**, puis **{N:Assets...}**, et ouvre le dossier **{N:Sons}**.",
  "Choisis ton son, puis touche **{N:Modifier}**. Tous ses réglages sont revenus.",
  "Change-le, puis touche **{N:Créer le son}** et **{N:Valider}**.",
 ]),
 ('p', "Même nom : le nouveau son remplace l'ancien, partout dans ton jeu. Autre nom : tu gardes les deux."),
 ('tip', "Tes sons sont aussi dans l'outil, groupe **{N:Mes bruitages}**."),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**{N:Modifier} refuse mon son** : il n'a pas été fait avec cet outil. Seuls les sons créés ici se retouchent.",
  "**L'outil dit qu'il manque le module** : ton son part d'un vrai son enregistré. Touche **{N:Télécharger}** dans la liste. Dans le jeu, le son marche même sans le module.",
  "**Je veux un son plus long** : un bruitage dure 12 secondes au plus. Pour une musique, lis [Musique](guide:musique).",
 ]),
]
