# Guides pas à pas de Yop2D Next

Carte « Apprendre » de Yop2D Next : `guides_next.json` (liste), `<id>-<version>.zip` (projet de départ du guide, fabriqué par `outils/creer_guide_premier_jeu.gd` de Next), `<id>.png` (vignette 480 x 270). Changer le zip = augmenter `version` et le nom du fichier. `essai_min` = numéro d'essai de Next qui sait jouer ce guide.

## Les étapes des guides (depuis le 01/12/2026)
Chaque guide de `guides_next.json` contient ses **étapes** (`etapes`, `fin`) : ce qu'il faut encadrer, le texte en 10 langues et
quand passer à l'étape suivante. Elles sont écrites par `outils/guides_next.py` de Yop2D Next (`python3 outils/guides_next.py <clone du site>`).
Ajouter ou modifier un guide = changer ce fichier : **aucune mise à jour de Yop2D n'est nécessaire**.
