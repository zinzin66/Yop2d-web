# Fiches d'aide à écrire ou à compléter

Liste des changements de Yop2D Next qui demandent une fiche d'aide (ou une phrase dans une fiche existante).
Les changements internes du moteur, invisibles pour l'utilisateur, ne vont pas ici.
Quand c'est fait : cocher la case avec la date, regénérer (construire8.py puis construire9.py, generer_guides.py,
generer_comment_faire.py, generer_llms_full.py, generer_aide_next.py), en 10 langues (+ fa / id pour Next).

## À faire

- [ ] **Recherche de chemin en 3D : ce qui bloque ou non** (essai 320 de Next, PR #79, 04/12/2026).
  Avant : tout objet 3D avec une forme de contact bloquait le chemin des nœuds « Aller vers un objet (chemin) » et
  « Aller à un point (chemin) », même un objet traversable (les cases d'une piste empêchaient les voitures rivales
  de trouver leur route). Maintenant, un objet **traversable** ou **caché** ne bloque plus le chemin.
  Où l'écrire : `outils/fiches_next/questions/questions-ennemis.py`, question « Comment faire un ennemi qui trouve son
  chemin dans un labyrinthe ? » (#ennemi-labyrinthe) : ajouter une phrase « En 3D : les murs et les objets solides
  bloquent le chemin ; un sol, une route ou un objet traversable ne le bloque pas. » + entrée possible dans
  `depannage` (« Mon ennemi 3D ne bouge pas / ne trouve pas son chemin »). Attendre que l'essai 320 soit sorti.
  Essai 322 (04/12/2026) : un objet SOLIDE qui suit lui-même un chemin (ex. une voiture rivale) ne bloque plus le chemin des autres ;
  on peut donc faire des concurrents solides (on ne passe pas à travers). Phrase à ajouter au même endroit.

- [ ] **Packs 3D de la Bibliothèque** (04/12/2026) : aucune fiche ne parle encore des 4 packs 3D à télécharger
  (Village médiéval, Nature stylisée, Objets médiévaux, et le nouveau pack **Course** : piste, voitures, moto, stands).
  Où l'écrire : `questions-3d.py`, question du type « Où trouver des modèles 3D tout faits ? » (Bibliothèque Yop2D Next
  → packs 3D → Télécharger), et une ligne dans `ou-trouver`. Citer l'exemple « Grand Prix du village » qui les utilise.

- [ ] **HUD et scène : « Appeler un événement » passe de l'un à l'autre** (PR #82 de Next, essai 323, 04/12/2026). Un bouton du HUD peut
  appeler un événement de la scène (ex. « Choisis ta voiture » du Grand Prix), et l'inverse, si l'événement n'existe pas de son côté.
  Où l'écrire : fiche du menu pause / HUD (`questions-scenes` ou `questions-blueprint` : « Un bouton du HUD peut-il lancer quelque chose
  dans la scène ? ») + `aide/source/descriptions` du nœud « Appeler un événement » (10 langues).

- [ ] **« Créer un parcours » marche aussi dans une scène 3D** (PR de Next du 04/12/2026, essai à venir). Même fenêtre qu'en 2D, sur la
  scène 3D vue du dessus (étiquette « Scène 3D vue du dessus ») : on pose les points au doigt sur le sol, mêmes outils (Poser, Relier,
  Déplacer, Gommer, ▶ Voir passer, carrefours, attente). Nouveau réglage du point : **« Hauteur au-dessus du sol »** (0 à 30 m ; 0 = sur
  le sol, plus haut pour un oiseau, un drone, un vaisseau). Le nœud **« Suivre un parcours (3D) »** a un nouveau réglage **« Parcours
  dessiné »** (« Aucun : les points d'un tag » = comme avant) ; l'objet roule en courbe douce, attend aux points « Attendre ici », choisit
  aux carrefours (au hasard, chacun son tour, selon une variable), et repart du départ si « En boucle ».
  Où l'écrire : `questions-3d.py` (« Comment faire suivre un chemin à un objet en 3D ? », « Comment faire voler un oiseau en rond ? »),
  fiche « allers-retours » / « poursuite » si elles parlent du 3D, et `aide/source/descriptions` du nœud parcours_3d (10 langues, la
  description de Next a changé : relancer `importer_noeuds_next.py`).

## Limites connues (à dire dans une fiche si quelqu'un le demande)

- Pas de nœud pour **changer le modèle 3D d'un objet pendant le jeu** : on ne peut pas encore faire « choisir sa
  voiture » avant une course (noté dans A_FAIRE.md de Next). Si ce nœud arrive : fiche « Comment choisir son
  personnage / sa voiture ? ».

## Fait

(rien pour l'instant)
