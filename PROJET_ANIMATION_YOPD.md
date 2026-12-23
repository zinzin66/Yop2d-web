# Projet : l'outil « Animation » de YopD (plan de construction)

**ÉTAT AU 23/12/2026 : MORCEAU 1 CONSTRUIT** (plusieurs images + planche à découper ; écran de la planche validé par l'utilisateur). Code sur la
branche `zinzin/gallant-dirac-0xp0vh` du dépôt yopd (`AnimationImagesYop.inl`, préfixe Ag ; mémoire : `ANIMATION.md` de yopd), passé au robot, pas
encore essayé sur tablette (dans l'essai 236, envoyé le 23/12). Menu Outils : action 30 (26 = Particules). MORCEAU 2 (faire bouger un objet, par clés) CONSTRUIT le
23/12/2026, dans l'essai 241 ; retour : pouvoir retourner l'image (droite / gauche) : fait, par clé. MORCEAU 3 (blocs d'images) CONSTRUIT le
23/12/2026, essai 244 (envoyé). Morceau 4 : nœud « Jouer l'animation nommée » et projet « Essai animation » FAITS pour l'essai 245 ; retours de la 244 corrigés dans l'essai 248 (la vraie scène dans l'aperçu), VALIDÉ par l'utilisateur ; guide « Créer une animation » écrit en 13 langues. TOUT LE PLAN EST FAIT.

Écrit le 23/12/2026. **RIEN N'EST ENCORE CONSTRUIT.** Maquette validée par l'utilisateur (« ça me convient ») :
https://claude.ai/artifact/VzgRykft9u2uYA277wXUWv ; l'écran 3 « Découper une planche » a été ajouté ensuite, à sa demande :
à confirmer par lui. Moteur : dépôt privé `zinzin66/yopd`, dossier `Source/Samples/58_Yop2DMaquette/`.

## Ce que verra l'utilisateur
1. **Nouvelle animation** : deux cartes, « Avec plusieurs images » et « Faire bouger un objet » ; une phrase renvoie au Pantin pour
   un personnage à articuler.
2. **Avec plusieurs images** : images dans l'ordre (Plus tôt, Plus tard, Dupliquer, Enlever, Annuler), vitesse en images par seconde,
   à la fin : Recommencer / S'arrêter / Aller-retour. Jamais de clé ici.
3. **Découper une planche** : colonnes, lignes, « Trouver pour moi », choix d'une ligne ou de cases, cases vides enlevées, aperçu qui bouge.
4. **Faire bouger un objet** : ligne du temps ; clés rondes numérotées (comme le Pantin) ; placer le trait rouge puis glisser l'objet
   pose une clé ; dessous, des blocs d'images qu'on glisse et qu'on allonge.

## Décisions
- **Une clé retient tout** : position, rotation, taille, transparence (validé). Pas une ligne par réglage.
- **Un bloc = une animation en images**, répétée toute seule tant que le bloc dure. Jamais une clé par image.
- « Animation » = cet outil ; « Pantin » garde son nom (`PANTIN.md`, « LES NOMS »).
- 2D seulement pour commencer.

## Ce qui existe déjà (vérifié dans le code de l'essai 235) : NE PAS LE REFAIRE
| Existe | Où | Ce qui manque |
|---|---|---|
| Animations en images : `Animations/<dossier>/marche_1.png`… | `AnimsDeCle`, `AnimerImages`, `ForcerAnimation` | vitesse par animation (10 images/s partout), ordre au choix, planche |
| **Lecteur de mouvements à étapes** : position, rotation, taille, transparence, 5 allures, boucle, relatif | `MouvementYop.inl` | **son éditeur** (écrit « PAS FAIT ») et les blocs d'images |
| Nœuds « Jouer le mouvement », « Arrêter le mouvement », « Jouer l'animation nommée » | `Yop2DMaquette.cpp` | un choix de noms au lieu de les taper |
| Clés rondes, « Annuler », zoom à deux doigts, barre d'outils | `PantinYop.inl` | à reprendre comme modèle |

Donc : l'écran 4 est **l'éditeur du format `Mouvements/<nom>.mouvement.json`**, pas un nouveau système. Les mouvements importés du
Yop2D actuel deviendront modifiables, sous réserve du repère en pixels (voir Pièges).

## Les données
**Animations en images : dans le projet** (comme `animations_3d`), rien à renommer sur le disque :
```
"animations_images": {"perso:Animations/pingouin/": {"marche": {"ips": 12, "fin": "boucle", "images": ["marche_1.png", "marche_2.png"]}}}
```
- `fin` : `boucle`, `stop`, `aller_retour`. `images` : l'ordre, avec répétitions possibles (Dupliquer ne copie pas le fichier).
- Pas d'entrée = comme aujourd'hui (10 images par seconde, en boucle, ordre des numéros). Les anciens projets ne changent pas.
- Le choix « Une fois / En boucle » d'un nœud passe avant `fin`.
- Toutes les animations d'un personnage vont dans UN dossier : c'est ce qui lui permet de passer de « marche » à « saut ».

**Mouvement : 2 champs ajoutés au format existant** (un fichier sans eux se lit comme avant) :
```
"images": [{"dossier": "perso:Animations/pingouin/", "anim": "saut", "debut": 1.4, "duree": 1.0, "ips": 10}],
"retour": "saut"
```
- L'outil montre des **instants** ; le fichier garde des **durées** jusqu'à l'étape suivante : convertir à l'ouverture et à l'enregistrement.
- La 1re clé reste à 0 s. Si la dernière clé est avant la fin, ajouter une étape identique pour tenir jusqu'au bout.
- `"retour": "saut"` : en boucle, on repart d'un coup au début (comme la maquette). Sans lui, le lecteur actuel revient doucement de la
  dernière étape à la première.
- L'outil écrit `"relatif": true` : le mouvement part de l'endroit où est l'objet. Transparence montrée = 1 - `alpha`.
- « Départ en douceur » : oui = `doux`, non = `lineaire`. Une autre allure lue dans un fichier est gardée telle quelle.

**Objet** : un réglage `mouvement` (nom du fichier, vide = aucun) joué tout seul au départ du jeu. C'est ce que fait « Poser dans la
scène » : un débutant voit son animation sans aucun nœud.

## Construction, morceau par morceau
Fichier neuf `AnimationClesYop.inl` (choisir un préfixe libre : `Am` est pris par `AnimationYop.inl`, `Mv` par `MouvementYop.inl`,
`Mr` par le Pantin) ; dans `Yop2DMaquette.cpp`, seulement de petits crochets. Chaque morceau est essayé avant le suivant.

### Morceau 1 : animation avec plusieurs images + planche
- Écrans 1, 2 et 3. La carte « Faire bouger un objet » reste grisée jusqu'au morceau 2.
- Lire / écrire `animations_images` ; vitesse, ordre et fin dans `AnimerImages`, `ForcerAnimation`, `AnimationAm` (les 3 endroits où « 10
  images par seconde » est écrit).
- « + Images... » : cocher plusieurs images, rangées par numéro. Vignettes en grille, PAS de liste déroulante.
- Planche : « Trouver pour moi » cherche les colonnes et lignes entièrement transparentes ; s'il ne trouve pas, il propose et le dit.
  Les cases gardées sont écrites `<nom>_1.png`… toutes à la MÊME taille (ne pas rogner chaque case : le personnage tremblerait).
- Entrées : Outils → « Animation... », Assets → Animations → « Créer », 1re vignette de l'onglet Animations du bandeau
  (`TuileCreerAnimBa` ouvre encore le Pantin : à rediriger).
- **Fini quand** : une planche devient une animation posée dans la scène et jouée à la bonne vitesse, dans l'éditeur, en jeu et dans un jeu exporté.

### Morceau 2 : la ligne du temps et les clés
- Écran 4 sans les blocs : clés, trait rouge, glisser l'objet, chemin en pointillés, Rotation / Taille / Transparence, durée, boucle,
  Annuler, Lire, Enregistrer, ouvrir un mouvement existant.
- L'aperçu de l'outil utilise LE MÊME calcul que le jeu (sortir le calcul de `AppliquerMv` dans une fonction commune).
- Réglage `mouvement` de l'objet ; noms proposés dans le nœud « Jouer le mouvement ».
- **Fini quand** : un objet bouge pareil dans l'outil et en jeu, sans nœud, et avec le nœud.

### Morceau 3 : les blocs d'images dans la ligne du temps
- « + Images », glisser, allonger, vitesse du bloc, enlever ; deux blocs ne se chevauchent jamais.
- Pendant un bloc, son animation passe avant les automatiques (marche, saut) ; hors d'un bloc, tout redevient automatique.
- **Fini quand** : l'exemple du pingouin (marche, saut, marche en grossissant) se refait dans YopD.

### Morceau 4 : finitions
- « Jouer l'animation nommée » lance aussi un mouvement quand aucune animation en images ne porte ce nom.
- Projet d'essai « Essai animation » (textes en 13 langues, vignette, page Exemples du site), puis guide sur le site avec captures.
- Plus tard, si demandé : les 5 allures dans l'outil, sons sur la ligne du temps, 3D.

## Pièges déjà repérés
1. **Jeu exporté** : `AvecImagesAnimations` cherche les dossiers d'images seulement dans le texte du projet. Un bloc cité dans un fichier
   `Mouvements/` n'emporterait pas ses images : lire aussi ces fichiers.
2. **Relancer un mouvement en route** : `JouerMv` prend la taille et la transparence DU MOMENT comme départ : l'objet grossirait un peu
   plus à chaque relance. Garder les valeurs du 1er lancement.
3. **`Mouvements/` n'est pas dans `DOSSIERS_ASSETS`** (dossier non montré) : les montrer avec les animations, pas forcément par un 14e dossier.
4. **Repères** : mètres avec Y vers le haut dans YopD ; pixels depuis le coin haut gauche, et rotation inverse, dans un projet importé du Yop2D.
5. **Physique** : un objet qui suit un mouvement a sa vitesse remise à zéro ; le dire si l'objet est un Personnage de plateforme.
6. **Éléments d'interface (HUD)** : pas vérifié si « Jouer le mouvement » les atteint ; à regarder au morceau 2.
7. **Mémoire** : garder les limites actuelles (30 animations par dossier, 120 images par animation, 500 étapes) ; toute image par `ImagePerso`.
8. **Petits écrans** : la maquette est au format tablette (1400 x 875) ; vérifier aussi 1400 x 646, téléphone couché.
9. **Textes** courts, dans les 13 langues, ajoutés À LA FIN des fichiers de langue ; arabe et persan : la ligne du temps reste de gauche à droite.

## Robot (`outils_essai/controle/robot.py`)
Un cas par morceau, avec de vrais doigts simulés : planche de 12 x 2 avec 2 cases vides ; ordre et répétition ; aller-retour ; clé posée en
glissant ; clé déplacée dans le temps ; Annuler ; enregistré puis relu à l'identique ; bloc allongé ; relance 10 fois sans changement de
taille ; jeu exporté avec toutes ses images ; **ancien projet sans réglage : rien ne change**. Garder verts `animations_images`,
`animation_yop2d`, `animation_grimpe`, `mouvement_yop2d`, `bande_animations`, `pantin`.

## Coordination avec les autres chats (23/12/2026)
- Chat « Jeux poisson » : a répondu. Aucun conflit ; ses changements sont poussés.
- Chat « Particules » / « Color » : prévenu, pas encore de réponse. Il prévoit un outil « Particules » dans le même menu Outils :
  s'entendre sur les numéros d'action du menu et fusionner souvent.
- **Point de départ** : la branche de l'essai 235 (`zinzin/confident-thompson-47udaa`), quand l'utilisateur l'aura validé et fusionné dans `yopd`.
- **Numéro d'essai** : 236 semble libre ; revérifier toutes les branches et demander à l'utilisateur juste avant (le 233 a été pris trois fois).
