"""Page « Les bases avec les nœuds » (YopD), en français : des mini fiches de 1 à 3 nœuds. Mise en forme : voir outils/generer_yopd.py.
Chaque recette est essayée et photographiée dans YopD par le robot. RÈGLE : une fiche = un but, 3 nœuds au plus, une image, les réglages."""
TITRE = "Les bases avec les nœuds"
MENU = "Les bases avec les nœuds"
SOUS_TITRE = "Des mini fiches : une image, 1 à 3 nœuds, les réglages. C'est tout."
DESCRIPTION = "Mini fiches pour débuter dans YopD : déplacer un objet avec un bouton, afficher un score, ramasser une pièce. Une image des nœuds reliés et leurs réglages."
DEPUIS = "Les noms **btn1**, **player** et **piece** sont des exemples : prends les noms de tes objets."
PIED = "YopD · Les bases avec les nœuds"
BLOCS = [
 ('ul', [
  "[Déplacer un objet avec un bouton](#deplacer-bouton)",
  "[Afficher le score](#afficher-score)",
  "[Ramasser une pièce](#ramasser)",
 ]),

 ('h2', "Déplacer un objet avec un bouton", 'deplacer-bouton'),
 ('p', "À chaque appui sur **btn1**, **player** avance d'un mètre vers la droite."),
 ('img', 'bases_deplacer_bouton.png', "2 nœuds : {N:Au clic sur un objet}, puis {N:Déplacer de}"),
 ('ul', [
  "**{N:Au clic sur un objet}** : choisis **btn1** et laisse **{N:Cet objet seulement}**.",
  "**{N:Déplacer de}** : choisis **player**, puis **{N:X en plus}** = 1 et **{N:Y en plus}** = 0.",
 ]),
 ('tip', "Vers la gauche : X = -1. Vers le haut : X = 0 et Y = 1. Les distances sont en mètres : avec 10, l'objet sortirait vite de l'écran."),

 ('h2', "Afficher le score", 'afficher-score'),
 ('p', "Chaque appui sur **btn1** ajoute 1 point, et le texte à l'écran se met à jour tout seul."),
 ('img', 'bases_afficher_score.png', "2 nœuds pour compter. Pour afficher : aucun nœud"),
 ('ul', [
  "**Avant** : crée une variable **score**, un nombre entier qui part de 0 ([comment faire](guide:variables)).",
  "**Le texte** : pose un objet **{N:Texte}** et écris dedans `Score : {score}`. Le jeu remplace `{score}` par le nombre.",
  "**{N:Au clic sur un objet}** : choisis **btn1** et laisse **{N:Cet objet seulement}**.",
  "**{N:Ajouter à variable}** : choisis **score**, puis **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Cela marche avec toutes tes variables : `Vies : {vies}`, `Pièces : {pieces}`…"),

 ('h2', "Ramasser une pièce", 'ramasser'),
 ('p', "Quand **player** touche une pièce, elle disparaît et le score augmente de 1."),
 ('img', 'bases_ramasser.png', "3 nœuds, et ils servent pour toutes les pièces"),
 ('ul', [
  "**Avant** : dans les réglages de chaque pièce, écris **piece** dans la case **{N:Tag}**. Un tag est une étiquette commune à plusieurs objets.",
  "**{N:Quand touche un tag}** : choisis **player**, laisse **{N:Cet objet seulement}**, puis écris **piece** dans **{N:Tag}**.",
  "**{N:Détruire}** : choisis **{N:L'objet concerné}**. C'est la pièce qui vient d'être touchée.",
  "**{N:Ajouter à variable}** : choisis **score**, puis **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Pour ajouter un bruit, relie **{N:Jouer un son}** à la suite."),
]
