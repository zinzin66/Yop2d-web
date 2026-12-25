"""Page « Les bases avec les nœuds » (YopD), langue : fr. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "Les bases avec les nœuds"
MENU = "Les bases avec les nœuds"
SOUS_TITRE = "Des mini fiches : une image, quelques nœuds, les réglages. C'est tout."
DESCRIPTION = "Mini fiches pour débuter dans YopD : déplacer un objet, sauter, score, vies, changer de scène, jouer un son… Une image des nœuds reliés et leurs réglages."
DEPUIS = "Les noms **btn1**, **player**, **piece**… sont des exemples : prends les noms de tes objets."
PIED = "YopD · Les bases avec les nœuds"
BLOCS = [
 ('ul', [
  "[Déplacer un objet avec un bouton](#deplacer-bouton)",
  "[Avancer tant qu'on appuie](#tenir)",
  "[Sauter avec un bouton](#sauter)",
  "[Afficher le score](#afficher-score)",
  "[Ramasser une pièce](#ramasser)",
  "[Perdre une vie](#perdre-vie)",
  "[Recommencer quand il n'y a plus de vies](#recommencer)",
  "[Faire quelque chose quand le score vaut 10](#score-10)",
  "[Changer de scène](#changer-scene)",
  "[Cacher et montrer un objet](#cacher-montrer)",
  "[Jouer un son](#jouer-son)",
  "[Attendre, puis agir](#attendre)",
 ]),

 ('h2', "Déplacer un objet avec un bouton", 'deplacer-bouton'),
 ('p', "À chaque appui sur **btn1**, **player** avance d'un mètre vers la droite."),
 ('img', 'bases/{langue}/deplacer_bouton.png', "{N:Au clic sur un objet} → {N:Déplacer de}"),
 ('ul', [
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Déplacer de}** : choisis **player**, **{N:X en plus}** = 1, **{N:Y en plus}** = 0.",
 ]),
 ('tip', "Vers la gauche : X = -1. Vers le haut : X = 0 et Y = 1. Les distances sont en mètres : avec 10, l'objet sortirait vite de l'écran."),

 ('h2', "Avancer tant qu'on appuie", 'tenir'),
 ('p', "**player** avance tant que le doigt reste sur **btn1**, et s'arrête quand on le lève."),
 ('img', 'bases/{langue}/tenir.png', "{N:Au clic sur un objet} → {N:Avancer} · {N:Fin de clic sur un objet} → {N:Arrêter}"),
 ('ul', [
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Avancer}** : choisis **player**, 3 m/s.",
  "**{N:Fin de clic sur un objet}** : choisis **btn1**.",
  "**{N:Arrêter}** : choisis **player**.",
 ]),
 ('tip', "Ce sont deux petites suites séparées. Pour aller vers la gauche, mets -3."),

 ('h2', "Sauter avec un bouton", 'sauter'),
 ('p', "À chaque appui sur **btn1**, **player** saute."),
 ('img', 'bases/{langue}/sauter.png', "{N:Au clic sur un objet} → {N:Sauter}"),
 ('ul', [
  "**Avant** : le comportement de **player** est **{N:Tombe (gravité)}**, celui du sol est **{N:Solide (ne bouge pas)}**.",
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Sauter}** : choisis **player**, 2 m.",
 ]),
 ('tip', "Avec le [comportement](guide:comportement) **{N:Personnage de plateforme}**, le bouton de saut est déjà là : aucun nœud à poser."),

 ('h2', "Afficher le score", 'afficher-score'),
 ('p', "Chaque appui sur **btn1** ajoute 1 point, et le texte à l'écran se met à jour tout seul."),
 ('img', 'bases/{langue}/afficher_score.png', "{N:Au clic sur un objet} → {N:Ajouter à variable}"),
 ('ul', [
  "**Avant** : crée une variable **score**, un nombre entier qui part de 0 ([comment faire](guide:variables)).",
  "**{N:Texte}** : pose un objet **{N:Texte}** et écris dedans `Score : {score}`. Pendant le jeu, `{score}` devient le nombre. Aucun nœud pour ça !",
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Ajouter à variable}** : choisis **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Cela marche avec toutes tes variables, par exemple `Vies : {vies}`."),

 ('h2', "Ramasser une pièce", 'ramasser'),
 ('p', "Quand **player** touche une pièce, elle disparaît et le score augmente de 1. Ces 3 nœuds servent pour toutes les pièces."),
 ('img', 'bases/{langue}/ramasser.png', "{N:Quand touche un tag} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**Avant** : dans les réglages de chaque pièce, écris **piece** dans la case **{N:Tag}**. Un tag est une étiquette commune à plusieurs objets.",
  "**{N:Quand touche un tag}** : choisis **player**, **{N:Tag}** = **piece**.",
  "**{N:Détruire}** : choisis **{N:L'objet concerné}**. C'est la pièce qui vient d'être touchée.",
  "**{N:Ajouter à variable}** : choisis **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Pour ajouter un bruit, relie **{N:Jouer un son}** à la suite."),

 ('h2', "Perdre une vie", 'perdre-vie'),
 ('p', "Quand **player** touche un ennemi, il perd une vie."),
 ('img', 'bases/{langue}/perdre_vie.png', "{N:Quand touche un tag} → {N:Ajouter à variable}"),
 ('ul', [
  "**Avant** : crée une variable **vies** qui part de 3, et écris **ennemi** dans la case **{N:Tag}** de chaque ennemi.",
  "**{N:Quand touche un tag}** : choisis **player**, **{N:Tag}** = **ennemi**.",
  "**{N:Ajouter à variable}** : choisis **vies**, **{N:Combien en plus}** = -1.",
 ]),
 ('tip', "Pour gagner une vie, c'est pareil avec 1 au lieu de -1."),

 ('h2', "Recommencer quand il n'y a plus de vies", 'recommencer'),
 ('p', "Dès que **vies** arrive à 0, le jeu recommence au début, avec toutes les vies."),
 ('img', 'bases/{langue}/recommencer.png', "{N:Variable changée} → {N:Si variable} → {N:Recommencer le jeu}"),
 ('ul', [
  "**{N:Variable changée}** : choisis **vies**.",
  "**{N:Si variable}** : choisis **vies**, **{N:est au plus}**, 0.",
 ]),
 ('tip', "Relie bien le dernier nœud à la sortie **{N:oui}**. Cette fiche va avec « Perdre une vie »."),

 ('h2', "Faire quelque chose quand le score vaut 10", 'score-10'),
 ('p', "Dès que **score** arrive à 10, un message s'affiche."),
 ('img', 'bases/{langue}/score_10.png', "{N:Variable changée} → {N:Si variable} → {N:Petit message}"),
 ('ul', [
  "**{N:Variable changée}** : choisis **score**.",
  "**{N:Si variable}** : choisis **score**, **{N:est égale à}**, 10.",
  "**{N:Petit message}** : **{N:Le texte}** = **Gagné !**",
 ]),
 ('tip', "Si le score peut passer de 9 à 12, choisis **{N:est au moins}** au lieu de **{N:est égale à}**. Relie bien le dernier nœud à la sortie **{N:oui}**."),

 ('h2', "Changer de scène", 'changer-scene'),
 ('p', "Un appui sur **btn1** ouvre une autre scène."),
 ('img', 'bases/{langue}/changer_scene.png', "{N:Au clic sur un objet} → {N:Aller à la scène}"),
 ('ul', [
  "**Avant** : crée la deuxième scène.",
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Aller à la scène}** : choisis **Niveau 2**.",
 ]),
 ('tip', "Pour un passage plus doux, prends le nœud **{N:Aller à la scène en fondu}**."),

 ('h2', "Cacher et montrer un objet", 'cacher-montrer'),
 ('p', "**btn1** cache **player**, **btn2** le fait revenir."),
 ('img', 'bases/{langue}/cacher_montrer.png', "{N:Au clic sur un objet} → {N:Cacher} · {N:Au clic sur un objet} → {N:Montrer}"),
 ('ul', [
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Cacher}** : choisis **player**.",
  "**{N:Au clic sur un objet}** : choisis **btn2**.",
  "**{N:Montrer}** : choisis **player**.",
 ]),
 ('tip', "Avec **{N:Détruire}**, l'objet disparaît pour de bon. Avec **{N:Cacher}**, il peut revenir."),

 ('h2', "Jouer un son", 'jouer-son'),
 ('p', "À chaque appui sur **btn1**, on entend un son."),
 ('img', 'bases/{langue}/jouer_son.png', "{N:Au clic sur un objet} → {N:Jouer un son}"),
 ('ul', [
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Jouer un son}** : choisis **{N:Pièce}**.",
 ]),
 ('tip', "Les sons que tu as ajoutés à ton projet sont dans la même liste."),

 ('h2', "Attendre, puis agir", 'attendre'),
 ('p', "2 secondes après l'appui sur **btn1**, **player** disparaît."),
 ('img', 'bases/{langue}/attendre.png', "{N:Au clic sur un objet} → {N:Attendre} → {N:Cacher}"),
 ('ul', [
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Attendre}** : 2 s.",
  "**{N:Cacher}** : choisis **player**.",
 ]),
 ('tip', "Pendant l'attente, le reste du jeu continue."),
]
