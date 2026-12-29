# Projets en ligne de YopNext

Petits projets d'essai, un par nouveauté de YopNext (le nouveau moteur), lus par le bouton « En ligne »
de la page d'accueil de YopNext (`https://zinzin66.github.io/Yop2d-web/yopd/projets.json`).

- `projets.json` : la liste. Pour chaque projet : `id`, `fichier` (le zip, dans ce dossier),
  `nom`, `theme`, `description` (un texte par langue, dans les 13 langues de YopNext : `fr`, `en`, `pt`, `ru`, `es`, `de`, `it`, `id`, `tr`, `ar`, `fa`, `zh`, `ja` ; une langue absente voit l'anglais, sinon le français),
  `essai_min` (numéro d'essai de YopNext qui sait l'ouvrir ; plus ancien = « Mettez YopNext à jour »).
- `vignette` (facultatif, depuis le 21/12/2026) : `<id>-<version>.png`, une photo du jeu, dans ce dossier (depuis l'essai 215 : `<id>-<version>-hd.png`, 640 x 360). YopNext (à partir de
  l'essai 212) la télécharge une fois et la garde ; un projet modifié = une nouvelle vignette avec le nouveau numéro de version.
  Fabriquée par le robot de YopNext (photo du jeu à 3 s, sans la barre du haut) : voir « Vignettes » ci-dessous.
- `categorie` (facultatif, depuis l'essai 215) : `jeux`, `puzzle`, `3d`, `histoire` ou `demo` (les filtres de la page « Exemples » de YopNext).
- `<id>-<version>.zip` : le projet (le même zip que « Exporter » de YopNext : `projet.json` + images).
  Projet modifié = nouveau numéro de version dans le nom du fichier (le site garde les anciens fichiers en mémoire ~10 min).

  Depuis le 22/12/2026, le zip contient aussi `textes.json` : les textes du jeu en 12 langues (YopNext, à partir de l'essai 229, ouvre l'exemple dans
  la langue de l'utilisateur ; avant, il montre le français). Fabriqué par `outils_essai/exemples/traduire_exemples.py` du dépôt yopd.

Ajouter un projet : déposer le zip ici, ajouter son entrée dans `projets.json`, puis lancer `python3 outils/generer_recherche_yopd.py`
(la page « Je veux faire… » `yopd/recherche.html` lit les nœuds de chaque zip pour savoir ce que l'exemple montre).

## Vignettes

Dans le dépôt de YopNext : `YOPD_MOTS="photos photo1=3 gestes=0 fenetre=1920x1200" python3 outils_essai/controle/robot.py <programme> <sortie> --enligne <dossier des zips>
--seulement en_ligne_`, puis, pour chaque `<sortie>/cas/en_ligne_<id>-<version>/jeu1.png` : garder le rectangle (0, 100, 1920, 1180)
(le jeu en 16/9 sous la barre de l'éditeur) et le réduire à 640 x 360 (`<id>-<version>-hd.png`).

## Modules

`modules.json` et `module_<id>.png` : la liste de l'onglet « Modules » de YopNext (à partir de l'essai 240). Ne pas les modifier à la main :
`python3 outils/generer_modules_yopd.py` les fabrique à partir des packs du site (`packs/`).
