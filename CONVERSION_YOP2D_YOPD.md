# Convertir les projets Yop2D en projets YopD : la liste complète (12/12/2026)

Comparaison faite **sur le papier** entre :
- les **237 nœuds** du Yop2D actuel (catalogue du moteur, branche `mise-a-jour-1-0`) et les **32 exemples** du site
  (`exemples/*.zip` : 65 scènes, 1 960 objets, 4 227 nœuds) ;
- les **284 nœuds** de YopD, son menu « + Ajouter » et ses réglages d'objets, lus dans le code de YopD
  (branche `yopd`, essai 152 du 12/12/2026). **YopD avance vite** : ce qui manque aujourd'hui peut être fait demain.

Rien n'a été modifié dans le moteur ni dans YopD. Le détail des 237 nœuds (réglages de chaque côté) est dans
`outils/conversion_yopd/ANNEXE_NOEUDS.md`.

Refaire la mesure : `python3 outils/conversion_yopd/releve.py <clone du moteur Yop2D>`, puis
`python3 outils/conversion_yopd/classer.py` (première mesure) et `python3 outils/conversion_yopd/liste_complete.py <clone de YopD>`
(liste complète et annexe).

## 1. En résumé

| | Sortes de nœuds (sur 237) | Utilisations dans les 32 exemples |
|---|---|---|
| ✅ Même nœud, mêmes réglages | 108 | **51 %** |
| ✅⚠ Même nœud, mais **moins de réglages** dans YopD | 48 | **19 %** |
| 🟠 Nœud proche, à faire autrement | 50 | **29 %** |
| ❌ Manque dans YopD | 31 | **1 %** |

**Les 3 niveaux de travail :**
1. **Les nœuds qui manquent** (31) : peu utilisés, sauf dans les histoires et les jeux de tactique.
2. **Les choix et réglages qui manquent dans les nœuds** : c'est **le plus gros du travail**. Un nœud de YopD garde
   au plus 1 choix, 1 valeur et 2 cases de texte ; beaucoup de nœuds de Yop2D ont 5 à 17 réglages.
3. **Ce qui n'est pas dans les nœuds** : fichiers des histoires, animations, tuiles, objets accrochés…
   Beaucoup d'outils de YopD sont encore **grisés « Bientôt dans YopD »**.

**Les histoires (visual novels) sont les plus touchées** : dans Firefly Night, Hana et le moustique et Hana a une question
urgente, environ 80 % des nœuds existent dans YopD mais avec moins de réglages (émotion, entrée du personnage, effets,
passage du décor…), et leurs fichiers (fiches des personnages, style des dialogues, textes en plusieurs langues) n'ont pas
encore d'outil dans YopD.

> **Correction** : j'avais écrit que YopD avait déjà les outils « Personnages d'histoire », « Style des dialogues »,
> « Animations », « Décor en tuiles »… Ils sont bien dans le menu « + », mais **grisés** : ils ne sont pas encore construits.

## 2. Niveau 1 : les 31 nœuds qui manquent dans YopD

| Thème | Nœuds manquants | Dans les exemples |
|---|---|---|
| **Histoires** | Terminer l'histoire, Écran titre de l'histoire, Amitié (cœurs), Si l'amitié…, Animer un personnage, Scène à rejouer (galerie) | 34 fois (Firefly Night, les 2 Hana, Nuit au village, Story showcase) |
| **Tactique / RPG** | Donner une fiche d'unité, Modifier une statistique, Si la statistique…, Donner un état, Retirer un état, Si l'unité a l'état…, Gagner de l'expérience, Jouer comme un ordinateur (IA), Mettre à jour / Enlever le brouillard de guerre, Couleur d'équipe, Définir la hauteur de cases, Hauteur de la case touchée, Hauteur de la case sous un objet, Terrain de la case touchée, Coût du terrain de la case touchée, Terrain sous un objet, Défense du terrain sous un objet | 14 fois (Tactics demo, Tactics tutorial, Tower defense) |
| **Effets** | Lancer un missile guidé (courbe), Flou de l'objet | 9 fois (Space 1, Missile tutorial) |
| **Divers** | Bloquer / débloquer l'objet, Mélanger la grille, Combiner deux objets, Régler une liaison, Fin de survol | 0 |

## 3. Niveau 2 : les choix et réglages qui manquent dans les nœuds

### Histoires
| Nœud | Dans Yop2D | Dans YopD | Ce qui manque |
|---|---|---|---|
| Dire une phrase (150 fois) | 8 réglages | « Dire » : Qui parle, Le texte | Émotion, place à l'écran, entrée du personnage (fondu, glisse depuis la gauche / la droite, en sautant, d'un coup), effet (tremblement, flash blanc ou rouge, zoom sur lui, clignote, sursaute), son ou voix, suite automatique (après 1 à 15 s) |
| Poser un choix (10) | 17 réglages | Choix 1, Choix 2 | Jusqu'à 4 réponses, la question, qui la pose et son émotion, conditions des réponses, réponse non permise, images des réponses, minuteur |
| Montrer / cacher un personnage (14) | 5 | Place (gauche, centre, droite, cacher) | Émotion, entrée du personnage (5 façons) |
| Changer le décor (19) | 7 | (le décor) | Passage (fondu, d'un coup, rond, étoile, volet, rideau, flash), mouvement lent du décor (zoom avant / arrière, glisser dans 4 sens) avec durée et distance, couche du milieu, premier plan devant les personnages |
| Afficher un dialogue (392) | va chercher la phrase dans `dialogues.txt` (plusieurs langues) | « Dire » / « Afficher » avec le texte écrit dans la carte | Les textes en plusieurs langues (pas trouvé dans YopD) |
| Mode roman, Mode SMS | 3 choix | 3 choix | rien |

### Effets d'écran
- **Filtre d'écran** (35 fois) : YopD a **3 filtres** (Noir et blanc, Lueur, Flou) contre **32**. Il manque **29 filtres** :
  Sépia, Vieux film, Écran CRT, Couleurs vives, Rêve doré, Cauchemar, Blessé (bords rouges), Gelé (givre), Poison,
  Fin du monde, Lampe torche, Vision de nuit, Négatif, Hologramme, Télé brouillée, VHS rétro, Game Boy, Arcade 8 bits,
  Croquis au crayon, Aquarelle, Bande dessinée, Pixelisé, Sous l'eau, Chaleur (mirage), Vertige, Vision thermique,
  Bug (glitch), Œil de poisson, Miroir. (Néon ≈ Lueur, Rêve flou ≈ Flou.)
  Réglages manquants : force, durée d'apparition, durée, garder dans la scène suivante, filtrer aussi le HUD,
  objet éclairé et taille de la lampe torche.
- **Transitions** (« Transition de l'écran » 51 fois, « Changer de scène avec transition » 30 fois) : YopD a le rond et
  le rideau. Il manque **17 formes** : étoile, losange, cœur, rond sur le héros, volet, store, diagonale, horloge, damier,
  pixels, bulles, éclats de verre, télé qui s'éteint, vague, taches d'encre, glissement, zoom tourbillon. Il manque aussi
  la couleur, le centre (sur un objet) et une forme différente pour rouvrir. « Changer de scène avec transition » ne
  devient qu'un fondu (« Aller à la scène en fondu »).
- **Ambiance** (27) : YopD a Pluie, Neige, Nuit, Brouillard, Coucher de soleil. Il manque : orage, pétales de fleurs,
  feuilles d'automne, lucioles, cœurs, bulles ; les lumières souvenir (vieux film), rêve, peur (rouge qui bat), sombre ;
  la force (faible, normale, forte) ; et Yop2D mélange « ce qui tombe » et « la lumière » dans un seul nœud.
- **Flash** (45) : il manque la couleur et l'intensité. **Zoomer l'écran** (9) : il manque « vers » (centre, visage,
  gauche, droite, haut, bas) et la durée. **Tremblement** (56) : il manque l'intensité. **Clignoter** (15) : la durée.
- **Filtre Couleur** d'un objet (sépia, inversion) et **Mélange des couleurs** (éclaircir, assombrir, lumière douce,
  inversion) : YopD a seulement une teinte et « Effet lumineux » (oui / non).

### Particules, lumière, sons
- **Effet de particules** (204) : Yop2D a 13 modèles ; YopD en a 12 répartis entre « Particules » et « Salve de
  particules ». Il manque **Sillage, Hyperespace, Lignes de vitesse, Onde de choc** (Onde de choc : 24 fois). Il manque
  aussi les réglages nombre, couleur, taille et **image personnelle** (71 fois dans les exemples).
- **Traînée derrière l'objet** (10) : seulement le modèle « Traînée » des particules.
- **Source de lumière** (13) : YopD a le rayon. Il manque la couleur, l'éclairage, la lueur colorée, le vacillement
  (bougie, torche, lampe qui grésille), l'allumage et le décalage.
- **Jouer un son** (213) : il manque le volume. **Jouer la musique** (40) : il manque le volume et « en boucle ».

### Caméra, mouvements, physique
- **Fixer la caméra** (8) : il manque « suivre seulement en X ou en Y » et le décalage de l'objet à l'écran.
  **Limites de la caméra** (9) : Yop2D donne 4 nombres, YopD prend un objet (à transformer).
- **Répéter** (27) : Yop2D répète « toutes les N secondes » avec un nom de minuteur ; YopD répète « N fois »
  (« Toutes les » existe en événement : à transformer).
- **Tirer** (11) : il manque la durée de vie du tir et les directions (0°, 90°, 180°, 270°, vers la cible, angle de départ).
- **Changer le comportement** (6) : YopD change la façon de bouger, mais pas la vitesse, le saut, « échelle » et
  « ramassable » dans le même nœud.
- **Régler un objet physique** (13 réglages) : matière (bois, pierre, métal, caoutchouc, ballon, glace, plume), forme
  de contact (boîte, cercle, capsule), fantôme, objet très rapide. Une partie existe dans les **réglages de l'objet**
  de YopD (poids, rebond, frottement, ne tourne pas, rapide, capteur), pas dans un nœud.
- **Relier deux objets** (15 réglages) : YopD a 6 liaisons (corde, barre, ressort, charnière, soudure, roue). Il manque
  la **glissière**, le **frein (vue de dessus)**, et le point d'attache sur chaque objet (9 positions).
- **Pousser (force physique)** : toujours au centre dans YopD (pas de point d'application, donc pas de rotation).
- **Aller vers un objet / à un point / à la case (chemin)** : YopD a « Poursuivre », « S'approcher par les cases »,
  « Aller à la case », sans les réglages de vitesse et d'arrêt.

### Tactique
- **Montrer les cases accessibles** (14 réglages) : YopD prend seulement une distance. Il manque le type de zone
  (déplacement, attaque, saut) et la forme de portée (losange, carré, croix, diagonales, 8 directions, cavalier des
  échecs, positions libres).
- **Attaquer** (13 réglages) : YopD prend seulement les dégâts. Il manque défense du terrain, riposte, perforation,
  bonus selon les tags, bonus de hauteur, garde, munitions, calcul libre.
- **Choisir une cible** : YopD trouve « le plus proche ». Il manque « le moins / le plus de vie » et « la statistique la
  plus basse / haute ».

## 4. Niveau 3 : ce qui n'est pas dans les nœuds

### Les fichiers du projet
| Fichier de Yop2D | Dans les exemples | Dans YopD |
|---|---|---|
| `personnages.json` (fiches des personnages : images, émotions) | 4 histoires | Outil « Personnages d'histoire » : **Bientôt** |
| `style_dialogues.json` (allure de la boîte de dialogue) | 4 histoires | Outil « Style des dialogues » : **Bientôt** |
| `dialogues.txt` (textes du jeu en plusieurs langues) | 28 exemples | Outil « Textes et dialogues » : **Bientôt** ; textes en plusieurs langues : pas trouvé |
| `animations.txt` et animations automatiques selon le mouvement | 239 objets dans 8 exemples | Dossier « Animations » et « Jouer l'animation nommée » existent ; outil « Animations » : **Bientôt** (à vérifier) |
| Mouvements dessinés (`.mouvement.json`) | 19 fichiers | Outil « Créer un mouvement » : **Bientôt** |
| Parcours (`Parcours/`) | 1 | Outil « Créer un parcours » : **Bientôt** (« Suivre le parcours » suit des objets-étapes) |
| Terrains des cases (`terrains.json`) | 2 (tactique) | Pas trouvé |
| Icône du jeu (`icone.png`) | 1 | « Écran de démarrage du jeu » : **Bientôt** ; icône : pas trouvée |
| Images, sons, polices | 1 059 images, 149 sons, 19 polices | Se recopient tels quels (dossiers Images, Sons, Musiques, Polices de YopD) |
| `reglages.json` (taille de l'écran, adaptation, cadence, pixels nets) | 30 | YopD : « paysage » ou « portrait » (le reste : à vérifier) |

### Les objets
| Ce que fait l'objet dans Yop2D | Objets / exemples | Dans YopD |
|---|---|---|
| Formes, images, textes (police, taille, alignement), joystick, boutons, éléments d'interface (bouton, barre de progression, interrupteur, case, curseur, panneau, compteur), scènes posées (prefabs), variables de l'objet, tags | presque tous | ✅ prêts (YopD reprend les mêmes noms) |
| Comportements (plateforme, vu de dessus, patrouille, glissé au doigt…) et réglages physiques | 198 objets physiques | ✅ en grande partie (réglages de l'objet dans YopD) |
| **Objet accroché à un autre** (il suit son « parent » : par exemple un texte dans un panneau) | **306 objets dans 23 exemples** | Pas dans le fichier de YopD ; le nœud « Accrocher à » existe (le convertisseur pourrait l'ajouter au démarrage) |
| **Zone de contact personnalisée** (plus petite que l'image) | 241 objets dans 5 exemples | Zone de contact par image dans YopD, pas par objet (à vérifier) |
| Ordre d'affichage selon la position (vue isométrique) | 227 objets (Dungeon walk) | Pas trouvé |
| Profondeur du décor (parallaxe) | 111 objets dans 6 exemples | Nœud « Défilement du décor » (à mettre au démarrage) |
| Halo lumineux dès le départ | 51 objets dans 3 exemples | Nœud « Halo lumineux » (à mettre au démarrage) |
| Mélange lumineux (additif) | 30 objets dans 4 exemples | « Effet lumineux » |
| Objet Particules | 22 objets dans 6 exemples | ✅ objet prêt (modèles différents) |
| Traînée derrière l'objet | 8 objets dans 4 exemples | ❌ |
| **Décor en tuiles** | 5 calques dans 4 exemples | **Bientôt** |
| **Zone à plusieurs points** | 12 zones dans 2 exemples (Ruins maze) | **Bientôt** |

### Les outils de l'éditeur encore grisés dans YopD (« Bientôt dans YopD »)
Zone à plusieurs points, Boîte de dialogue, Vidéo, Décor en tuiles, Bibliothèque YopD, Niveau Tiled, Animations,
Créer un mouvement, Styles de titres, Créer un parcours, Créer un corps, Écran de démarrage du jeu, Découper une planche,
Atelier personnage, Portrait animé, Animer un décor, Pinceau de décor, Créer un bruitage, Créer une musique,
Retoucher une image, Personnages d'histoire, Style des dialogues, Textes et dialogues, Journal.
(60 entrées sur 86 du menu « + » sont déjà prêtes.)

## 5. Pixels, mètres et formules
Yop2D compte en **pixels** (écran de 1920 × 1080), YopD en **mètres** (environ 12 de haut). Les positions et tailles
se convertissent par un calcul simple. Sur 7 437 réglages des exemples, **281 sont des formules** (`=player.x + 100`,
`=random(1, 6)`, `=hero1.vie + " / " + hero1.vie_max`…). Les mots des formules sont presque les mêmes dans YopD, mais
**un nombre en pixels écrit dans une formule** (ex. le « 100 » ci-dessus) doit aussi être converti, et certains noms
changent (`.largeur`, `.echelleX`…). Le convertisseur devra signaler ces formules.

## 6. Exemple par exemple

✅ même nœud · ✅⚠ même nœud, moins de réglages · 🟠 à faire autrement · ❌ nœuds manquants.

| Exemple | Nœuds | ✅ | ✅⚠ | 🟠 | ❌ manquants |
|---|---|---|---|---|---|
| Bounce | 139 | 50 % | 25 % | 24 % | — |
| Candy match | 38 | 47 % | 21 % | 32 % | — |
| Climb & run | 30 | 57 % | 17 % | 27 % | — |
| Crypt key | 83 | 41 % | 24 % | 35 % | — |
| Crystal breaker | 587 | 74 % | 13 % | 13 % | — |
| Day and night village | 28 | 32 % | 46 % | 21 % | — |
| Dungeon escape | 202 | 50 % | 13 % | 37 % | — |
| Dungeon walk | 49 | 55 % | 18 % | 27 % | — |
| Effects showcase | 142 | 31 % | 11 % | 58 % | — |
| Filters showcase | 342 | 32 % | 1 % | 67 % | — |
| Firefly Night | 68 | 3 % | 79 % | 10 % | Écran titre de l'histoire, Terminer l'histoire ×4 |
| Flock | 91 | 47 % | 29 % | 24 % | — |
| Hana and the mosquito | 25 | 8 % | 84 % | 4 % | Terminer l'histoire |
| Hana Has an Urgent Question | 104 | 3 % | 78 % | 2 % | Écran titre de l'histoire, Amitié (cœurs) ×9, Terminer l'histoire ×5, Si l'amitié… ×3 |
| Living landscape | 87 | 39 % | 7 % | 54 % | — |
| Lost on the moon | 170 | 59 % | 14 % | 27 % | — |
| Maze chase | 72 | 58 % | 11 % | 31 % | — |
| Memory cards | 45 | 64 % | 13 % | 22 % | — |
| Missile tutorial | 24 | 50 % | 17 % | 25 % | Lancer un missile guidé (courbe) ×2 |
| Neon jump | 163 | 63 % | 18 % | 18 % | — |
| Neon shooter | 67 | 61 % | 22 % | 16 % | — |
| Nexus UI | 181 | 38 % | 17 % | 45 % | — |
| Pirate battle | 109 | 44 % | 18 % | 38 % | — |
| Platformer | 157 | 67 % | 8 % | 25 % | — |
| Ruins maze | 37 | 49 % | 22 % | 30 % | — |
| Space 1 | 359 | 53 % | 18 % | 27 % | Lancer un missile guidé (courbe) ×7 |
| Story showcase | 121 | 21 % | 49 % | 25 % | Terminer l'histoire ×7 |
| Tactics demo | 243 | 63 % | 12 % | 23 % | Donner une fiche d'unité ×4 |
| Tactics tutorial | 94 | 59 % | 12 % | 28 % | Donner une fiche d'unité ×2 |
| The night of the village | 166 | 50 % | 24 % | 25 % | Écran titre de l'histoire, Terminer l'histoire |
| Tower defense (cubes) | 184 | 58 % | 20 % | 17 % | Modifier une statistique ×6, Si la statistique… ×2 |
| UI kit | 20 | 25 % | 10 % | 65 % | — |

## 7. Limites de cette liste
- Comparaison **sur le papier** (noms, choix et nombre de réglages), sans convertir ni jouer aucun projet.
- Le nombre de réglages est compté automatiquement : il peut se tromper sur quelques nœuds (un réglage de Yop2D peut
  être rangé ailleurs dans YopD, par exemple dans les réglages de l'objet).
- YopD change tous les jours (essai 152 au moment de la mesure) : relancer les scripts avant de décider.
- Les projets des joueurs peuvent utiliser des nœuds et réglages absents des 32 exemples : l'annexe couvre les 237 nœuds.

## 8. Ordre de travail proposé (à décider selon les urgences)
1. **Histoires** : réglages de « Dire », « Poser un choix », « Montrer un personnage », « Changer le décor » ; outils
   Personnages d'histoire, Style des dialogues, Textes et dialogues (plusieurs langues) ; nœuds de fin, écran titre,
   amitié, galerie. C'est ce qui touche le plus de projets de joueurs (le projet `PROJET_NOVEL_YOPD.md` va dans ce sens).
2. **Effets d'écran** : 29 filtres, 17 transitions, ambiances, réglages de flash / zoom / tremblement, 4 modèles de
   particules, image personnelle des particules, volume des sons.
3. **Objets** : objets accrochés, zones de contact personnalisées, décor en tuiles, zones à plusieurs points, animations.
4. **Tactique** (gros morceau pour 2 ou 3 exemples) : en dernier, ou à laisser de côté.
5. **Le convertisseur** « Importer un projet Yop2D » dans YopD, avec un rapport de ce qui reste à refaire à la main,
   testé sur les 32 exemples.
