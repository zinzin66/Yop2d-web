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

- [ ] **« Mes fichiers » remplace la partie « FICHIERS » du panneau Ressources** (PR #83 de Next, 04/12/2026, À TESTER).
  Bouton « Mes fichiers » au-dessus de « Bibliothèque » = 1er onglet de la Bibliothèque : sortes et dossiers, Importer selon la sorte
  (« Importer une police (.ttf, .otf) »), Choisir plusieurs fichiers (Déplacer vers…, Supprimer), fiche d'une image (Modifier, Dupliquer…),
  « Prendre dans la bibliothèque ». À réécrire quand l'essai sera validé : `questions-interface.py` « À quoi sert la partie FICHIERS ? »
  (#fichiers, 10 langues), `ou-trouver` (où charger une police / une image / un son), glossaire si « Fichiers » y est, aide_next.

## Limites connues (à dire dans une fiche si quelqu'un le demande)

- Pas de nœud pour **changer le modèle 3D d'un objet pendant le jeu** : on ne peut pas encore faire « choisir sa
  voiture » avant une course (noté dans A_FAIRE.md de Next). Si ce nœud arrive : fiche « Comment choisir son
  personnage / sa voiture ? ».

## Fait

(rien pour l'instant)
