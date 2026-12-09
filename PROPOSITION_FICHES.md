# Proposition de nouvelles fiches d'aide pour Yop2D Next

Écrite le 04/12/2026 : **275 fiches proposées** (dont 10 questions déjà posées sur Discord). **Tout est écrit (04/12/2026, voir partie 0)**. Au départ : l'utilisateur choisit les fiches, ensuite on les fabrique
(10 langues + fa / id pour Next, bandeau « Pour Yop2D Next », recette dans `llms-full.txt`).

Pourquoi : les débutants demandent à une IA au lieu de lire. Une fiche courte par question = la bonne réponse trouvée
par le moteur de recherche ET par l'IA.

Les noms entre « » sont ceux de Yop2D Next (lus dans ses fichiers de textes et dans le catalogue des nœuds).
« Ajouter → Outils → … » veut dire : bouton « Objet » (icône +) de la barre du haut de la scène, puis la catégorie.

**Légende**
- Niveau : **D** = débutant, **M** = moyen, **A** = avancé.
- Sorte : **Où** = où se trouve un bouton ; **Sert** = à quoi sert un réglage ; **Faire** = comment faire ; **Panne** = pourquoi ça ne marche pas.
- Prio : **1** = à écrire en premier (sert à beaucoup de monde), **2** = ensuite, **3** = plus tard.

---

## 0. Suivi (ce qui est écrit)

**Lot 1, écrit le 04/12/2026** (10 langues, bandeau « Pour Yop2D Next », recettes et questions dans `llms-full.txt`) :

| Page | Fiches de cette liste qu'elle couvre |
|---|---|
| `ou-trouver` « Où trouver… ? Les boutons de Yop2D » (13 questions) | I-1, I-2, I-3, I-4, I-5, I-6, I-9, I-10, I-12, I-13, I-19, I-20, I-21, I-28, B-21, C-1, DC-3 |
| `differences` « Quelle différence entre… ? » (4 comparaisons) | Q-1, Q-7, Q-8, Q-10 |
| `depannage` (5 problèmes ajoutés + 1 ligne) | D-1, D-2, D-3, D-13, DC-2 (+ « Jouer lance la scène ouverte ») |
| `faire-plusieurs-objets` | DC-1 |
| `faire-variable` | V-1, V-3 |
| `faire-sur-quoi` « À quoi sert « Sur quoi ? » » | B-4, B-5 |
| `faire-choisir-comportement` | C-2 |

**Lots 2 et 3 (tout le reste), écrits le 04/12/2026** (10 langues, bandeau Next) : une page de questions par thème
(`questions-<thème>`, un titre par question avec un lien direct `page.html#identifiant` ; chaque question est aussi cherchable
une par une dans la page « Comment faire ? »). Fabricant : `outils/fiches_next/construire9.py` ; textes : `outils/fiches_next/questions/`
(`<page>.py` = fr + en, `<page>_<langue>.py` = traductions) ; consignes : `questions/CONSIGNES.md` ; vérificateur : `verif_questions.py`.

| Page | Fiches couvertes |
|---|---|
| `questions-interface` (14) | I-7, I-8, I-11, I-14, I-15, I-16, I-17, I-18, I-22, I-23, I-24, I-25, I-26, I-27 |
| `questions-blueprint` (15) | B-2, B-3, B-6, B-7, B-9, B-10, B-11, B-12, B-14, B-15, B-16, B-18, B-19, B-20, DC-5 |
| `questions-objets` (25) | O-1 à O-25 |
| `questions-comportement` (12) | C-3 à C-11, C-13 à C-15 (C-7 réécrite : case « Bille » de Physique réaliste, ou nœuds de l'inclinaison) — **C-12 laissée** : « Le dessin suit la pente » n'existe pas dans la fenêtre |
| `questions-personnage` (12) | P-1 à P-12 |
| `questions-ennemis` (11) | E-1 à E-10, DC-6 |
| `questions-physique` (9) | K-2 à K-10 |
| `questions-variables` (15) | V-4 à V-18 |
| `questions-scenes` (15) | S-1 à S-15 |
| `questions-sons` (7) | A-1 à A-6, DC-10 |
| `questions-images` (14) | G-1 à G-13, DC-9 |
| `questions-effets` (11) | F-1 à F-11 |
| `questions-3d` (21) | T-1 à T-20, DC-4 |
| `questions-histoires` (10) | H-1 à H-10 |
| `questions-puzzles` (10) | Z-1 à Z-8, DC-7, DC-8 |
| `questions-export` (10) | X-1 à X-10 |
| `depannage` (+17) | D-4, D-5, D-6, D-8 à D-12, D-14 à D-22 |
| `differences` (+11) | Q-2 à Q-6, Q-9, B-13, B-17, V-2, V-19, K-1 |

**Toute la liste est écrite** (sauf C-12, et B-8 retirée). Beaucoup de pistes de cette liste étaient fausses : les réponses
publiées suivent le code de Next (ex. « Nouveau jeu » ne demande pas 2D / 3D ; « Points de vie » et « SON AUTOUR DE LUI » seulement en 3D ;
« Afficher un dialogue » n'écrit pas lettre par lettre). Ne pas recopier les pistes ci-dessous sans relire la page publiée.

Déjà couvert avant : D-7 (« Le texte affiche « score » », dans `depannage`), B-1 (glossaire + guide « Comprendre les nœuds » de Next).
Méthode pour les lots suivants : `outils/fiches_next/construire8.py` (noms de Next lus automatiquement dans les 10 langues ;
un nom inconnu arrête le script). Questions courtes « Où… ? », « Pourquoi… ? », « Quelle différence… ? » = une entrée de plus
dans les pages `ou-trouver`, `depannage`, `differences` ; « Comment faire ? » = une fiche.

---

## 1. Ce qui existe déjà (inventaire)

| Sorte d'aide | Combien | Détail |
|---|---|---|
| Fiches « Comment faire ? » (Next) | **42** | curseur, score, changer de scène, interrupteur, menu pause, barre de vie, minuteur, caméra qui suit, animation selon le mouvement, sauter avec un bouton, patrouille, poursuite, tirer, bruitage au contact, musique en boucle, garder le score, gagner, perdre, 3 vies, niveau suivant, apparitions, flèches, rester dans l'écran, vue de dessus, clé et porte, glisser au doigt, plateforme mobile, chute, cacher / montrer, faire parler, question à 2 réponses, langues, écran titre, transition, réglages, explosion, tremblement, nuit et lampe, APK, jeu web, icône, hauteur de saut, liste de produits (tableau) |
| Pages d'aide (Next) | 2 | « Les mots de Yop2D » (glossaire, 23 mots) ; « Mon jeu ne marche pas » (10 pannes : rien ne se passe, contact, « score » au lieu du nombre, variable pas remise à zéro, boutons en pause, chute à travers le sol, joystick, copies invisibles, mauvaise scène de départ, jeu qui ralentit) |
| Guides pas à pas dans Next | 9 | Découvrir l'éditeur, Ton premier jeu, Mon héros animé, 4 missions (pièces, ennemi, victoire, téléphone), Ma première histoire, Comprendre les nœuds |
| Guides du site (surtout le Yop2D actuel) | 30 | plateforme, déplacer, sauter, comportements, pièces, vie, particules, histoire à choix, musique, prefabs, capteurs, deux joueurs, jeu web, Pong, casse-briques, tower defense, tactique, lumières, atelier personnage, aide IA, 7 guides « interface »… |
| `llms-full.txt` | 42 recettes | une recette anglaise par fiche + liste des nœuds dans toutes les langues |
| Aide des nœuds | 267 nœuds | une description par nœud (rôle + exemple) |

**Ce qui manque surtout** : rien sur « où est tel bouton » dans Next, presque rien sur la **3D**, les **outils** (Tableaux,
Musique, Bruitage, Corps, Parcours, Planche, Portrait, Pinceau, Retouche…), les **éléments d'interface** (liste, onglets,
défilement, inventaire…), la **physique**, le **tour par tour**, et les **différences entre nœuds aux noms proches**
(question très fréquente posée aux IA).

---

## 2. En premier : questions déjà posées sur Discord

| N° | Question | Réponse en une phrase | Niv. | Sorte | Prio |
|---|---|---|---|---|---|
| DC-1 | Comment déplacer plusieurs objets d'un coup ? | Bouton « Choisir » de la barre du haut : cadre au doigt ou toucher les objets, puis glisser l'un d'eux déplace tout le groupe (en bas : Copier, Coller, Dupliquer, Supprimer, Terminé). | D | Faire | 1 |
| DC-2 | Pourquoi les réglages de la caméra 3D ne changent rien ? | La « CAMÉRA DU HÉROS » des « Réglages de la scène 3D » ne s'applique que s'il y a un héros dans la scène (ex. « Chevalier animé ») ; sans héros, c'est la vue choisie avec « Utiliser cette vue pour le jeu ». | M | Panne | 1 |
| DC-3 | Où sont les nœuds pour sauvegarder la partie ? | Dans la catégorie « Variables & Inventaire » : « Sauvegarder les variables dans un fichier », « Charger les variables depuis un fichier », « Si une sauvegarde existe », « Supprimer une sauvegarde ». | D | Où | 1 |
| DC-4 | Comment animer un personnage 3D que j'ai importé ? | « Importer un modèle 3D » (.glb conseillé), choisir ses animations dans l'Inspecteur, puis nœud « Jouer une animation du modèle (3D) ». | M | Faire | 1 |
| DC-5 | Pourquoi certains nœuds sont dans « Nœuds 3D seulement » ? | Ils ne marchent que dans une scène 3D ; la section est repliée en bas dans une scène 2D et ouverte en haut dans une scène 3D. | D | Sert | 1 |
| DC-6 | Comment faire un jeu de combat (coups de poing, zones de frappe) ? | Nœud « Zone de coup (combat) » sur l'attaquant + « Enlever des points de vie » ; « Quand un objet n'a plus de vie » pour le K.O. | A | Faire | 2 |
| DC-7 | Comment faire un jeu au tour par tour (stratégie) ? | Catégorie « Tour par tour (stratégie) » : « Sélectionner l'objet », « Montrer les cases accessibles », « Aller à la case (chemin) », « Passer au tour suivant ». | A | Faire | 2 |
| DC-8 | Comment faire des cases hexagonales ou isométriques ? | Nœud « Forme de la grille (hexagones, isométrique) » ou « Configurer les tuiles » du « Décor en tuiles ». | A | Faire | 2 |
| DC-9 | Comment transformer une planche d'images en animation ? | Ajouter → Outils → « Découper une planche » : la grande image est coupée en cases et devient des animations. | M | Faire | 1 |
| DC-10 | Comment mettre une vidéo dans mon jeu ? | Ajouter → Décors → « Vidéo », puis nœuds « Jouer la vidéo » et « Quand la vidéo est finie ». | D | Faire | 2 |

---

## 3. Interface : où est… ? à quoi sert… ?

| N° | Question | Réponse en une phrase | Niv. | Sorte | Prio |
|---|---|---|---|---|---|
| I-1 | Où est le bouton pour jouer à mon jeu ? | « Jouer », en haut de l'éditeur de scène, à côté de « Blueprint » et « Menu » ; le carré ■ arrête. | D | Où | 1 |
| I-2 | Où changer la langue de Yop2D ? | Bouton « langue » en haut de l'accueil (12 langues). | D | Où | 1 |
| I-3 | Où est le Blueprint (les nœuds) ? | Bouton « Blueprint » de la barre du haut de la scène. | D | Où | 1 |
| I-4 | Comment ajouter un objet dans la scène ? | Bouton « Objet » (icône +) de la barre du haut : catégories à gauche (Formes de base, Textes, Interactifs, Interface (HUD), Éléments d'interface, Effets, Décors, Prefabs, Fichiers, Outils), « Récents » et « Favoris » (★). | D | Faire | 1 |
| I-5 | Où trouver les outils (musique, bruitage, tableaux…) ? | Ajouter → catégorie « Outils ». | D | Où | 1 |
| I-6 | Où est le menu (réglages, créer le jeu, partager) ? | Bouton « Menu » : Réglages du jeu, Vérifier mon jeu, Journal, Demander à une IA, Créer le jeu, Partager le projet (.zip), Mes projets. | D | Où | 1 |
| I-7 | À quoi sert le bouton « Vue » ? | Grille aimantée, Recentrer sur l'écran du jeu / sur les objets, Utiliser cette vue pour le jeu, Zoom + / −, et en 3D « Réglages de la scène 3D… ». | D | Sert | 1 |
| I-8 | Comment annuler une erreur ? | Boutons « Annuler » et « Refaire » (scène et Blueprint). | D | Faire | 1 |
| I-9 | Mon projet est-il enregistré ? | Oui, tout seul à chaque changement ; le bouton « Enregistrer » le fait aussi à la demande ; on retrouve le projet dans « Mes projets ». | D | Sert | 1 |
| I-10 | Où retrouver mes projets ? | Accueil → « Mes projets » (ou « Continuer » pour le dernier). | D | Où | 1 |
| I-11 | Comment créer un nouveau jeu (2D ou 3D) ? | Accueil → « Nouveau jeu », puis choisir « Scène 2D » ou « Scène 3D ». | D | Faire | 1 |
| I-12 | Où sont les exemples de jeux ? | Accueil → « Exemples de jeux » : des jeux complets à ouvrir et à modifier (téléchargés depuis le site). | D | Où | 1 |
| I-13 | Où sont les guides pas à pas ? | Accueil → « Apprendre ». | D | Où | 1 |
| I-14 | À quoi sert l'Inspecteur ? | Le panneau « INSPECTEUR » montre les réglages de l'objet touché (position, taille, image, tag…). | D | Sert | 1 |
| I-15 | À quoi sert la liste « OBJETS DE LA SCÈNE » ? | Voir, choisir, renommer et ranger tous les objets de la scène, même ceux cachés derrière les autres. | D | Sert | 2 |
| I-16 | Comment ajouter, renommer ou supprimer une scène ? | Partie « SCÈNES » : « Nouvelle scène », « Renommer la scène », « Dupliquer la scène », « Supprimer la scène ». | D | Faire | 1 |
| I-17 | Comment choisir la scène où commence le jeu ? | Partie « SCÈNES » → « Scène de départ du jeu ». | D | Faire | 1 |
| I-18 | À quoi sert la partie « FICHIERS » ? | Ranger les images, sons et polices du projet en dossiers, importer, « Déplacer vers… », « Poser dans la scène ». | M | Sert | 2 |
| I-19 | Où sont les images et sons tout prêts ? | « Bibliothèque » (accueil, ou Ajouter → Fichiers → « Bibliothèque Yop2D »). | D | Où | 1 |
| I-20 | Comment importer mes propres images ? | Ajouter → Fichiers → « Importer des images ». | D | Faire | 1 |
| I-21 | Comment importer mes sons et musiques ? | Ajouter → Fichiers → « Sons et musiques ». | D | Faire | 1 |
| I-22 | À quoi sert « Grille aimantée » ? | Les objets se posent sur une grille régulière (taille dans « Réglages du jeu » → « Taille de la grille »). | D | Sert | 2 |
| I-23 | À quoi sert « Vérifier mon jeu » ? | Il cherche les erreurs fréquentes (zone qui ne sert à rien, nœud mal réglé…) et les explique. | D | Sert | 1 |
| I-24 | À quoi sert le « Journal » ? | Il montre les messages du jeu et les problèmes des nœuds, avec l'heure : pour comprendre ce qui ne marche pas. | M | Sert | 1 |
| I-25 | À quoi sert « Demander à une IA » ? | Il prépare un résumé du projet à coller dans une IA pour obtenir de l'aide. | D | Sert | 2 |
| I-26 | Comment poser un post-it dans ma scène ? | Ajouter → Éléments d'interface → « Note » : visible seulement dans l'éditeur. | D | Faire | 3 |
| I-27 | Comment zoomer et me déplacer dans la scène ? | Deux doigts pour zoomer et glisser ; « Vue » → Recentrer. | D | Faire | 1 |
| I-28 | Où trouver de l'aide sur un nœud ? | Dans le Blueprint, « Aide » ou « Tous les nœuds expliqués ». | D | Où | 1 |

## 4. Le Blueprint (les nœuds)

| N° | Question | Réponse en une phrase | Niv. | Sorte | Prio |
|---|---|---|---|---|---|
| B-1 | C'est quoi un nœud, un événement, un fil ? | Un événement (« Au Démarrage », « Au Clic sur Objet »…) lance les nœuds reliés par des fils, l'un après l'autre. | D | Sert | 1 |
| B-2 | Comment ajouter un nœud ? | Bouton d'ajout du Blueprint, puis « Rechercher un nœud… », « RÉCENTS » ou « PAR CATÉGORIE ». | D | Faire | 1 |
| B-3 | Comment relier deux nœuds ? | Glisser du rond de sortie d'un nœud vers l'entrée du suivant ; « Débrancher » pour couper. | D | Faire | 1 |
| B-4 | À quoi sert « ① Sur quoi ? » dans le réglage d'un nœud ? | On choisit l'objet visé : un objet, « Tags (tous les objets de ce tag) », « L'objet impliqué (l'objet touché) »… | D | Sert | 1 |
| B-5 | C'est quoi « l'objet impliqué » ? | L'objet touché ou cliqué par l'événement (la pièce ramassée, l'ennemi touché). | M | Sert | 1 |
| B-6 | Comment ranger un Blueprint en désordre ? | Bouton « Ranger » (« Annuler » pour revenir comme avant). | D | Faire | 2 |
| B-7 | Comment copier des nœuds d'une scène à l'autre ? | « Choisir » les nœuds, « Copier », changer de scène avec « Scène : ▾ », « Coller ». | M | Faire | 2 |
| B-8 | ~~Comment désactiver un nœud sans l'effacer ?~~ | **Retirée** : vérifié le 04/12, Next ne sait pas désactiver un nœud (« Désactiver (grisé) » sert aux éléments d'interface). Voir « Défauts vus ». | — | — | — |
| B-9 | À quoi sert un post-it dans le Blueprint ? | Écrire une note pour soi à côté des nœuds. | D | Sert | 3 |
| B-10 | Comment créer mon propre nœud ? | « Créer mon nœud… » : des nœuds rangés sous un nom, rangés dans « MES NŒUDS », lancés par « Lancer un de mes nœuds ». | A | Faire | 2 |
| B-11 | C'est quoi les fils verts (valeurs) ? | « Brancher une valeur » : un nombre calculé (« Valeur d'un objet », « Calcul », « Distance entre 2 objets »…) remplace un réglage. | A | Sert | 2 |
| B-12 | Comment écrire une formule (=score + 1) ? | Commencer par « = » ; « VALEURS À INSÉRER » propose les noms ; random(1, 4) donne 1, 2, 3 ou 4. | M | Faire | 1 |
| B-13 | Quelle différence entre « Condition », « Si une variable… » et « Si / Sinon » ? | Fiche comparative avec un exemple pour chacun. | M | Sert | 1 |
| B-14 | À quoi sert « Séquence » ? | Lancer plusieurs suites de nœuds dans l'ordre depuis un seul événement. | M | Sert | 2 |
| B-15 | À quoi sert « Selon la valeur » ? | Choisir une sortie selon une valeur (1, 2, 3…) au lieu d'empiler des « Si ». | M | Sert | 2 |
| B-16 | À quoi sert « Cooldown » ? | Empêcher une action de se répéter trop vite (tir, saut). | M | Sert | 1 |
| B-17 | Quelle différence entre « Au Démarrage », « À chaque image » et « À chaque nouvelle scène » ? | Une fois au début / tout le temps / à chaque scène ouverte. | D | Sert | 1 |
| B-18 | Comment faire une action toutes les 2 secondes ? | « Répéter » (ou « Attendre » dans une boucle) ; « Arrêter un minuteur » pour l'arrêter. | D | Faire | 1 |
| B-19 | Comment envoyer un message d'un objet à un autre ? | « Appeler un événement » + « Événement Local ». | A | Faire | 2 |
| B-20 | Comment faire « pour chaque ennemi… » ? | « Pour chaque objet (d'un tag) ». | A | Faire | 2 |
| B-21 | Comment trouver un nœud quand je ne connais pas son nom ? | « Rechercher un nœud… » avec un mot simple (sauter, son, vie). | D | Faire | 1 |

## 5. Objets et Inspecteur

| N° | Question | Réponse en une phrase | Niv. | Sorte | Prio |
|---|---|---|---|---|---|
| O-1 | À quoi sert « Déplaçable avec le doigt (en jeu) » ? | Le joueur peut faire glisser l'objet pendant le jeu. | D | Sert | 1 |
| O-2 | À quoi sert « Verrouillé (ne bouge pas au doigt) » ? | L'objet ne bouge plus par erreur dans l'éditeur (un décor, un fond). | D | Sert | 1 |
| O-3 | À quoi sert « Visible en jeu » ? | Décoché : l'objet est là mais caché au départ (on le montre avec « Visibilité »). | D | Sert | 1 |
| O-4 | C'est quoi un tag (famille d'objets) ? | « Tag (famille d'objets) » : un même mot (ennemi, piece) pour viser tous ces objets d'un coup. | D | Sert | 1 |
| O-5 | À quoi sert « Objet Parent » ? | L'enfant suit son parent (une arme dans la main, un nom au-dessus d'un personnage). | M | Sert | 2 |
| O-6 | Comment mettre un objet devant un autre ? | « Mettre devant » / « Mettre derrière » ou « Devant / derrière (Z) ». | D | Faire | 1 |
| O-7 | Comment coller un bouton au bord de l'écran ? | « Coller au bord de l'écran » (il reste en place quel que soit le téléphone). | D | Faire | 1 |
| O-8 | Comment changer l'image d'un objet ? | Inspecteur → « Changer l'image… » ; en jeu : nœud « Changer Image ». | D | Faire | 1 |
| O-9 | Comment changer la taille sans déformer ? | « Garder les proportions », puis « Taille % ». | D | Faire | 2 |
| O-10 | Comment faire apparaître un objet en douceur ? | « Apparition / disparition animée » (Fondu, Grandit, Glisse depuis…). | D | Faire | 2 |
| O-11 | Comment donner des points de vie à un objet ? | Inspecteur « Points de vie (0 = aucun) » ; « Son nom et sa barre de vie » l'affiche au-dessus de lui. | D | Faire | 1 |
| O-12 | Comment donner un son à un objet (cascade, feu) ? | « SON AUTOUR DE LUI » : « Son en boucle », « S'entend jusqu'à (mètres) ». | M | Faire | 2 |
| O-13 | Comment faire briller un objet ? | « Brille (éclaire autour de lui) » ou nœud « Halo lumineux ». | D | Faire | 2 |
| O-14 | À quoi sert une « Zone » ? | Un rectangle invisible en jeu qui détecte un contact (« Collision A/B », « Sortie de zone »). | D | Sert | 1 |
| O-15 | À quoi sert « Zone à plusieurs points » ? | Un mur ou un enclos de forme libre (« Mode : interdit d'entrer (mur) » ou « interdit de sortir (enclos) »). | M | Sert | 2 |
| O-16 | C'est quoi un prefab ? | « Prefab (une scène posée ici) » : un ennemi ou un bouton fait une fois, posé partout ; « Modifier sa scène » change tous les exemplaires. | M | Sert | 1 |
| O-17 | Comment donner des valeurs différentes à chaque exemplaire d'un prefab ? | « VALEURS DE CET EXEMPLAIRE » dans l'Inspecteur. | A | Faire | 2 |
| O-18 | Comment créer des copies d'un objet pendant le jeu ? | Fiche comparative : « Créer une copie de l'objet », « Générer un clone (Spawner) », « Créer un objet », « Placer une copie d'une scène ». | M | Sert | 1 |
| O-19 | Comment détruire un objet (ou tous les ennemis) ? | « Détruire Objet », « Détruire par Tag », « Détruire l'objet après un délai (secondes) ». | D | Faire | 1 |
| O-20 | Comment arrondir les angles d'une image ? | Inspecteur → « Arrondir les angles… ». | D | Faire | 3 |
| O-21 | Comment changer la couleur d'un objet en jeu ? | « Modifier Couleur » ou « Filtre Couleur ». | D | Faire | 2 |
| O-22 | Comment faire clignoter un objet (invincible) ? | Nœud « Clignoter ». | D | Faire | 1 |
| O-23 | Comment retourner une image (regarder à gauche) ? | « Effet Miroir / Inverser ». | D | Faire | 1 |
| O-24 | Comment faire tourner un objet sans arrêt ? | « Faire tourner l'objet en continu » (ou « Tourne sur lui-même » en 3D). | D | Faire | 2 |
| O-25 | Comment accrocher un objet à un autre en jeu ? | « Lier deux objets » (2D) / « Attacher deux objets (3D) ». | M | Faire | 2 |

## 6. Le Comportement de l'objet (⚙)

| N° | Question | Réponse en une phrase | Niv. | Sorte | Prio |
|---|---|---|---|---|---|
| C-1 | Où régler la vitesse de mon personnage ? | Inspecteur → « ⚙ Comportement de l'objet » → « Vitesse » (Lente / Normale / Rapide ou « Valeur exacte »). | D | Où | 1 |
| C-2 | Quelle différence entre Décor, Sol / mur, Tombe et rebondit… ? | Tour des 8 choix de « ① COMMENT IL BOUGE ? » avec un exemple pour chacun. | D | Sert | 1 |
| C-3 | Comment faire une échelle ? | ⚙ → « Une échelle » sur l'échelle + « Peut grimper aux échelles » sur le héros. | D | Faire | 1 |
| C-4 | Comment faire une plateforme qu'on traverse par dessous ? | ⚙ → « Traversable par dessous ». | D | Faire | 1 |
| C-5 | Comment faire un ascenseur ? | ⚙ → « Ascenseur (va et vient) » : « Il part vers », « Distance », « Pause à chaque bout », « Quand on monte dessus ». | D | Faire | 2 |
| C-6 | Comment rendre un objet ramassable ? | ⚙ → « Ramassable ». | D | Faire | 1 |
| C-7 | Comment jouer en penchant le téléphone ? | **À revoir** : vérifié le 04/12, la fenêtre ⚙ de Next ne propose que Joystick / Boutons / Aucune (pas « Incliner » ni « Bille ») ; passer par les nœuds de l'inclinaison. | M | Faire | 3 |
| C-8 | Comment déplacer le héros avec des boutons au lieu du joystick ? | ⚙ → « Commandes » → « Boutons » (Bouton gauche / droite / haut / bas, « Bouton pour sauter »). | D | Faire | 1 |
| C-9 | À quoi sert « Zone de contact » (« Où il se cogne ») ? | « Sur mesure » : un rectangle plus petit que l'image pour que le héros ne se cogne pas avec ses cheveux. | M | Sert | 1 |
| C-10 | Comment choisir les animations jouées toutes seules ? | ⚙ → « ANIMATIONS JOUÉES TOUTES SEULES » : repos, marche, saut, grimpe, accroupi. | M | Faire | 1 |
| C-11 | À quoi sert « La vitesse suit une variable (en %) » ? | La vitesse change selon une variable (bonus de vitesse, boue qui ralentit). | A | Sert | 2 |
| C-12 | À quoi sert « Le dessin suit la pente » ? | L'image du personnage penche sur les pentes. | M | Sert | 3 |
| C-13 | À quoi sert « Emporte ce qui est posé dessus » ? | Une plateforme qui bouge emporte le héros avec elle. | M | Sert | 2 |
| C-14 | Comment changer le comportement pendant le jeu ? | Nœud « Changer le comportement » (vitesse, saut, commandes). | M | Faire | 2 |
| C-15 | À quoi servent les directions (4, 8, vue iso, gauche / droite) ? | Le nombre de directions du « Personnage vu de dessus ». | M | Sert | 2 |

## 7. Personnage et commandes

| N° | Question | Réponse en une phrase | Niv. | Sorte | Prio |
|---|---|---|---|---|---|
| P-1 | Comment ajouter un joystick ? | Ajouter → Interactifs → « Joystick » ; le héros « Personnage de plateforme » ou « vu de dessus » le suit tout seul. | D | Faire | 1 |
| P-2 | Comment ajouter un bouton d'action (saut, tir) ? | Ajouter → Interactifs → « Bouton d'action » + « Au Clic sur Objet ». | D | Faire | 1 |
| P-3 | Comment faire courir le héros (bouton maintenu) ? | « Maintenu sur Objet » + « Changer le comportement » (vitesse). | M | Faire | 2 |
| P-4 | Comment faire un double saut ? | Variable « sauts » + « Impulsion (saut) » + « Si au sol » pour remettre à 0. | A | Faire | 2 |
| P-5 | Comment faire jouer à deux sur la même tablette ? | Deux joysticks, chacun relié à son héros. | M | Faire | 2 |
| P-6 | Comment jouer avec une manette ? | Une manette branchée pilote le héros comme le joystick. | M | Faire | 3 |
| P-7 | Comment faire un personnage en morceaux qui marche ? | Ajouter → Outils → « Atelier personnage » : tête, corps, bras, jambes et mouvements prêts. | M | Faire | 2 |
| P-8 | Comment faire un portrait qui parle et cligne des yeux ? | Ajouter → Outils → « Portrait animé » + nœuds « Faire parler (portrait) », « Changer l'expression (portrait) ». | M | Faire | 2 |
| P-9 | Comment faire regarder ou viser un personnage ? | « Regarder vers (personnage) », « Viser avec le bras (personnage) ». | A | Faire | 3 |
| P-10 | Comment savoir si le héros est au sol ou en mouvement ? | « Si au sol », « Si en mouvement ». | M | Faire | 2 |
| P-11 | Comment faire réapparaître le héros au dernier point (checkpoint) ? | « Mémoriser la position » / variables x, y + « Quand le héros tombe ». | M | Faire | 1 |
| P-12 | Comment faire un saut avec une impulsion (trampoline) ? | « Impulsion (saut) » sur contact avec le trampoline. | M | Faire | 2 |

## 8. Ennemis et combat

| N° | Question | Réponse en une phrase | Niv. | Sorte | Prio |
|---|---|---|---|---|---|
| E-1 | Comment faire perdre une vie quand un ennemi touche le héros ? | « Si objet touche Tag » (ennemi) → « Ajouter à Variable » vies −1 → « Clignoter ». | D | Faire | 1 |
| E-2 | Comment tuer un ennemi en lui sautant dessus ? | Contact + comparer la hauteur (y) du héros et de l'ennemi, puis « Détruire Objet » + « Impulsion (saut) ». | M | Faire | 1 |
| E-3 | Comment faire tirer un ennemi tout seul ? | « Répéter » + « Tirer un objet » (direction « Vers un objet »). | M | Faire | 1 |
| E-4 | Comment faire un ennemi qui fuit ? | « Fuir un objet ». | D | Faire | 2 |
| E-5 | Comment faire un ennemi qui trouve son chemin dans un labyrinthe ? | « Aller vers un objet (chemin) ». | M | Faire | 2 |
| E-6 | Comment faire suivre un chemin à un ennemi ? | Ajouter → Outils → « Créer un parcours » + « Suivre le parcours ». | M | Faire | 2 |
| E-7 | Comment faire un missile qui suit sa cible ? | « Lancer un missile guidé (courbe) ». | M | Faire | 2 |
| E-8 | Comment faire un boss avec une barre de vie ? | « Points de vie » + « Barre de progression » + « Enlever des points de vie » + « Quand un objet n'a plus de vie ». | M | Faire | 1 |
| E-9 | Comment tirer vers le doigt ? | « Tirer un objet », direction « Vers le doigt (là où on touche l'écran) ». | M | Faire | 2 |
| E-10 | Comment faire un tower defense ? | Parcours + « Générer un clone (Spawner) » + tours qui tirent « Vers un objet ». | A | Faire | 3 |

## 9. Variables, textes et données

| N° | Question | Réponse en une phrase | Niv. | Sorte | Prio |
|---|---|---|---|---|---|
| V-1 | C'est quoi une variable et comment en créer une ? | Une boîte qui garde un nombre ou un texte ; « Nouvelle variable… » dans le réglage d'un nœud ou « VARIABLES DU JEU ». | D | Faire | 1 |
| V-2 | Quelle différence entre variable du jeu et variable d'un objet ? | Une pour tout le jeu (score) / une par objet (vie de chaque ennemi). | M | Sert | 1 |
| V-3 | Comment afficher un nombre dans un texte ? | « Modifier Texte » avec « =score » (le = est obligatoire). | D | Faire | 1 |
| V-4 | Comment empêcher une variable de dépasser une limite ? | « Garder une variable entre deux valeurs ». | M | Faire | 2 |
| V-5 | Comment tirer un nombre au hasard ? | « Nombre aléatoire » (ou random(1, 6) dans une formule) ; différence avec « Nombre au hasard » (fil vert). | D | Faire | 1 |
| V-6 | Comment faire un inventaire ? | « Ajouter à l'inventaire », « Si dans l'inventaire », élément « Grille d'inventaire » pour l'afficher. | M | Faire | 1 |
| V-7 | Comment combiner deux objets de l'inventaire ? | « Combiner deux objets ». | M | Faire | 3 |
| V-8 | Comment faire réagir le jeu quand une variable change ? | « Quand Variable Change ». | M | Faire | 2 |
| V-9 | Comment faire une boutique (acheter avec des pièces) ? | Condition sur « pieces », « Ajouter à Variable » −prix, « Ajouter à l'inventaire ». | M | Faire | 1 |
| V-10 | Comment utiliser un tableau de données dans une formule ? | tableau("Monstres", "Orc", "Vie") ; « Donner les valeurs d'une ligne (tableau) ». | A | Faire | 2 |
| V-11 | Comment écrire les dialogues de mon jeu ? | Ajouter → Outils → « Textes et dialogues » (groupes, langues, aperçu). | M | Faire | 2 |
| V-12 | Comment demander son prénom au joueur ? | Élément « Champ de texte » + « Quand le joueur a fini d'écrire », ou « Demander un texte au joueur (prénom…) ». | D | Faire | 2 |
| V-13 | Comment changer la police d'un texte ? | Inspecteur « Police » ou nœud « Changer la police du texte » ; importer une police dans FICHIERS. | D | Faire | 2 |
| V-14 | Comment faire un joli titre ? | Ajouter → Textes → « Titre stylisé » ; « Styles de titres » pour les modifier. | D | Faire | 2 |
| V-15 | Comment afficher un petit message en bas de l'écran ? | « Petit message en bas de l'écran ». | D | Faire | 2 |
| V-16 | Comment faire un texte qui s'écrit lettre par lettre ? | « Afficher un dialogue » ou « Dire une phrase ». | D | Faire | 2 |
| V-17 | Comment faire un meilleur score (record) ? | Si score > record → Modifier Variable record → « Sauvegarder les variables dans un fichier ». | M | Faire | 1 |
| V-18 | Comment effacer la sauvegarde (Nouvelle partie) ? | « Supprimer une sauvegarde » + « Si une sauvegarde existe » pour le bouton Continuer. | M | Faire | 2 |
| V-19 | Quelle différence entre « Sauvegarder l'état » et « Sauvegarder les variables dans un fichier » ? | Le premier garde la scène pendant la partie, le second garde les variables même après avoir fermé le jeu. | M | Sert | 1 |

## 10. Scènes, HUD et menus du jeu

| N° | Question | Réponse en une phrase | Niv. | Sorte | Prio |
|---|---|---|---|---|---|
| S-1 | C'est quoi un HUD ? | Une scène posée par-dessus le jeu (score, vies, boutons) : « Ouvrir un HUD », « Fermer le HUD ». | D | Sert | 1 |
| S-2 | Comment faire un bouton « Rejouer » ? | « Au Clic sur Objet » → remettre les variables → « Recommencer la scène ». | D | Faire | 1 |
| S-3 | Comment faire un bouton « Quitter » ? | « Quitter le jeu ». | D | Faire | 2 |
| S-4 | Comment réagir au bouton retour du téléphone ? | « Bouton retour pressé ». | M | Faire | 1 |
| S-5 | Comment faire un menu des niveaux (niveaux débloqués) ? | « Liste qui défile » + variable « niveau_max » sauvegardée + « Aller à la scène (par son nom) ». | M | Faire | 1 |
| S-6 | Comment faire des étoiles de fin de niveau ? | Élément « Étoiles » réglé selon le score. | D | Faire | 2 |
| S-7 | Comment faire une liste déroulante (difficulté, langue) ? | Élément « Liste de choix » + « Quand un élément d'interface change » ; « Changer les choix d'une liste ». | M | Faire | 2 |
| S-8 | Comment faire des onglets (Options / Son / Commandes) ? | Élément « Onglets ». | M | Faire | 3 |
| S-9 | Comment faire une case à cocher ou un choix unique ? | Éléments « Case à cocher » et « Choix unique » + « Quand un élément d'interface change ». | D | Faire | 2 |
| S-10 | Comment faire une jauge ronde (recharge) ? | Élément « Jauge ronde » + « Définir la Progression ». | M | Faire | 3 |
| S-11 | Comment griser un bouton (pas encore disponible) ? | « Activer / désactiver un élément ». | M | Faire | 2 |
| S-12 | Comment faire une fenêtre d'alerte (Oui / Non) ? | « Afficher une fenêtre d'alerte ». | D | Faire | 2 |
| S-13 | Comment faire vibrer le téléphone ? | « Vibration » (« Autoriser les vibrations du jeu » à l'export). | D | Faire | 2 |
| S-14 | Comment ralentir le temps (ralenti) ? | « Vitesse du jeu (ralenti) » ; « Arrêt sur image (impact) » pour un choc. | M | Faire | 2 |
| S-15 | Comment changer l'écran de démarrage du jeu ? | Ajouter → Outils → « Écran de démarrage du jeu » (image, titre, musique). | D | Faire | 1 |

## 11. Sons, musique et vidéo

| N° | Question | Réponse en une phrase | Niv. | Sorte | Prio |
|---|---|---|---|---|---|
| A-1 | Comment créer ma propre musique ? | Ajouter → Outils → « Créer une musique » : blocs tout prêts ou notes, la musique tourne en boucle. | D | Faire | 1 |
| A-2 | Comment créer un bruitage (laser, saut) ? | Ajouter → Outils → « Créer un bruitage ». | D | Faire | 1 |
| A-3 | Comment arrêter ou changer la musique ? | « Arrêter la musique », puis « Jouer la musique ». | D | Faire | 1 |
| A-4 | Comment mettre un bouton « Son coupé » ? | Interrupteur + variable « son » + « Arrêter la musique » / « Jouer la musique ». | M | Faire | 2 |
| A-5 | Comment utiliser les musiques toutes faites ? | Les 10 musiques à télécharger dans « Créer une musique ». | D | Faire | 2 |
| A-6 | Comment faire un son qui s'entend plus fort de près ? | 2D : « SON AUTOUR DE LUI » ; 3D : « Jouer un son à cet endroit (3D) ». | M | Faire | 3 |

## 12. Images, animations et outils de dessin

| N° | Question | Réponse en une phrase | Niv. | Sorte | Prio |
|---|---|---|---|---|---|
| G-1 | Comment créer une animation (marche, saut) ? | Ajouter → Outils → « Animations » : « + », puis « + Ajouter des images (plusieurs d'un coup) ». | D | Faire | 1 |
| G-2 | Comment nommer les animations pour qu'elles se jouent toutes seules ? | Les noms repos, marche, saut… sont reconnus par « (automatique, par le nom) ». | M | Sert | 1 |
| G-3 | Comment jouer une animation avec un nœud ? | « Jouer l'animation », « Arrêter l'animation », « Vitesse de l'animation ». | D | Faire | 1 |
| G-4 | Comment effacer le fond d'une image ? | Ajouter → Outils → « Retoucher une image » (effacer le fond, rogner, gomme). | D | Faire | 1 |
| G-5 | Comment peindre de l'herbe et des fleurs au doigt ? | Ajouter → Décors → « Pinceau de décor ». | D | Faire | 2 |
| G-6 | Comment faire bouger un arbre dans le vent ? | Ajouter → Outils → « Animer un décor » (vent, drapeau, flamme…). | M | Faire | 2 |
| G-7 | Comment faire un décor en tuiles ? | Ajouter → Décors → « Décor en tuiles » + « Configurer les tuiles » (tuiles solides). | M | Faire | 1 |
| G-8 | Comment importer un niveau fait avec Tiled ? | Ajouter → Fichiers → « Niveau Tiled » (zip avec le .tmx ou .tmj). | A | Faire | 3 |
| G-9 | Comment faire bouger un objet en étapes (mouvement) ? | Ajouter → Outils → « Créer un mouvement » + « Jouer le mouvement (étapes) ». | M | Faire | 2 |
| G-10 | Comment faire un fond qui défile (parallaxe) ? | « Défilement du décor (profondeur) ». | M | Faire | 1 |
| G-11 | Comment mettre une ombre sous un objet ? | « Ombre sous l'objet ». | D | Faire | 3 |
| G-12 | Comment rendre une image floue (arrière-plan) ? | « Flou de l'objet ». | M | Faire | 3 |
| G-13 | Pourquoi mon pixel art est flou ? | « Réglages du jeu » → « Pixel art : pixels nets ». | D | Panne | 1 |

## 13. Effets, lumières et caméra

| N° | Question | Réponse en une phrase | Niv. | Sorte | Prio |
|---|---|---|---|---|---|
| F-1 | Comment ajouter de la fumée, des étincelles, de la pluie ? | Ajouter → Effets → « Particules » ou nœud « Effet de particules ». | D | Faire | 1 |
| F-2 | Comment faire pleuvoir ou neiger sur tout l'écran ? | « Ambiance (pluie, neige, nuit…) ». | D | Faire | 1 |
| F-3 | Comment faire un flash blanc quand on est touché ? | « Flash de l'écran ». | D | Faire | 2 |
| F-4 | Comment mettre un filtre (rétro, noir et blanc) ? | « Filtre d'écran » / « Arrêter le filtre ». | D | Faire | 2 |
| F-5 | Comment faire un cycle jour / nuit ? | « Cycle jour et nuit ». | M | Faire | 2 |
| F-6 | Comment faire une traînée derrière un objet ? | « Traînée derrière l'objet ». | D | Faire | 3 |
| F-7 | Comment empêcher la caméra de sortir du niveau ? | « Limites de la caméra ». | M | Faire | 1 |
| F-8 | Comment zoomer ou voir plus large pendant le jeu ? | « Zoomer l'écran ». | D | Faire | 2 |
| F-9 | Comment faire défiler la caméra au doigt (carte) ? | « Faire défiler la caméra au doigt ». | M | Faire | 2 |
| F-10 | À quoi sert « Élasticité de la caméra » ? | La caméra suit le héros en douceur au lieu d'être collée à lui. | M | Sert | 3 |
| F-11 | Comment faire une décharge électrique ? | « Électrocution ». | D | Faire | 3 |

## 14. Physique (objets qui tombent, roulent, se cassent)

| N° | Question | Réponse en une phrase | Niv. | Sorte | Prio |
|---|---|---|---|---|---|
| K-1 | Quelle différence entre « Tombe et rebondit » et « Physique réaliste » ? | Simple et léger / vrai poids, rotation, chocs, liaisons. | M | Sert | 1 |
| K-2 | Comment faire une corde ou une chaîne ? | « Relier deux objets » (« Montrer la corde », « Le doigt peut la couper »). | M | Faire | 2 |
| K-3 | Comment faire une porte qui pivote ou un pont-levis ? | « Relier deux objets » : « Charnière verticale (porte) », « Charnière couchée (pont-levis, balançoire) ». | A | Faire | 3 |
| K-4 | Comment faire une voiture ou un pantin ? | Ajouter → Outils → « Créer un corps » + « Poser un corps (pantin, voiture…) ». | A | Faire | 2 |
| K-5 | Comment lancer un objet en cloche (Angry Birds) ? | « Lancer (angle et vitesse) » + « Saisir avec le doigt (physique) ». | M | Faire | 1 |
| K-6 | Comment faire une explosion qui pousse les caisses ? | « Explosion (souffle physique) ». | M | Faire | 2 |
| K-7 | Comment dessiner au doigt un trait qui devient un objet ? | « Dessiner au doigt » + « Quand un dessin est terminé ». | A | Faire | 2 |
| K-8 | Comment régler la gravité de tout le niveau (Lune) ? | « Régler le monde physique ». | M | Faire | 2 |
| K-9 | À quoi servent Matière, Poids, Rebond, Glisse ? | Réglages de « Physique réaliste » : glace qui glisse, caoutchouc qui rebondit, plume légère. | M | Sert | 2 |
| K-10 | À quoi sert « Objet très rapide (ne traverse jamais un mur fin) » ? | Une balle rapide ne passe plus à travers un mur. | A | Sert | 2 |

## 15. 3D

| N° | Question | Réponse en une phrase | Niv. | Sorte | Prio |
|---|---|---|---|---|---|
| T-1 | Comment faire mon premier jeu 3D ? | « Scène 3D », « Sol (plaque) », « Chevalier animé », « Pièce à ramasser », ▶ « Jouer ». | D | Faire | 1 |
| T-2 | Comment déplacer un objet en 3D dans l'éditeur ? | Barre du bas : Glisser, Hauteur, Tourner, Taille, Au sol. | D | Faire | 1 |
| T-3 | Comment construire un décor bloc par bloc ? | Ajouter → Formes 3D → « Décor en blocs » (herbe, pierre, rampes, marches, étages). | D | Faire | 1 |
| T-4 | Comment faire un terrain avec des collines ? | « Terrain » : « Hauteur des collines », « Taille des collines », « Couleur du terrain… ». | M | Faire | 2 |
| T-5 | Comment importer un modèle 3D (.glb, .fbx, .obj) ? | Ajouter → Modèles 3D → « Importer un modèle 3D » (.glb conseillé, ou .zip avec textures). | M | Faire | 1 |
| T-6 | Comment choisir la caméra (3e personne, à la 1re personne, vue de dessus) ? | « Réglages de la scène 3D… » → « CAMÉRA DU HÉROS » : Derrière le héros, Par ses yeux, Vue de dessus. | D | Faire | 1 |
| T-7 | Comment changer le ciel, l'heure du jour et le brouillard ? | « Réglages de la scène 3D… » : CIEL, MOMENT DE LA JOURNÉE (Matin, Midi, Soir, Nuit), BROUILLARD. | D | Faire | 1 |
| T-8 | Comment ajouter les boutons Sauter / Courir / Action en 3D ? | « Réglages de la scène 3D… » → « COMMANDES DU HÉROS ». | D | Faire | 1 |
| T-9 | Comment ajouter une mini-carte ? | « Réglages de la scène 3D… » → « MINI-CARTE ». | D | Faire | 2 |
| T-10 | Comment faire un ennemi 3D qui patrouille et attaque ? | « Squelette ennemi » : « Longueur de sa ronde », « Il voit le héros à », « Il attaque à ». | D | Faire | 1 |
| T-11 | Comment mettre une lampe, une torche ou un projecteur ? | Inspecteur « LUMIÈRE » : Lampe, Torche, Projecteur ; nœud « Régler une lumière (3D) ». | M | Faire | 2 |
| T-12 | Comment changer la matière (bois, métal, eau) ? | Inspecteur « MATIÈRE » ou « Matière d'un objet (3D) ». | M | Faire | 2 |
| T-13 | Comment faire une caméra de cinéma (cinématique) ? | « Caméra cinéma (3D) ». | A | Faire | 3 |
| T-14 | Comment savoir ce qu'il y a devant un objet ? | « Rayon : qu'y a-t-il devant ? (3D) », « Si l'objet en voit un autre (3D) ». | A | Faire | 3 |
| T-15 | Comment mettre une épée dans la main du personnage ? | « Accrocher à une main (3D) ». | M | Faire | 2 |
| T-16 | Comment ramasser des objets en 3D ? | « Pièce à ramasser » (tag « piece ») + « Si objet touche Tag ». | D | Faire | 1 |
| T-17 | Comment rendre mon jeu 3D plus fluide sur un vieux téléphone ? | « QUALITÉ » / « NIVEAU DE QUALITÉ », « DISTANCE D'AFFICHAGE », « Limiter à 30 images par seconde », « Qualité de l'image 3D ». | M | Faire | 1 |
| T-18 | Comment mettre un HUD (score, vie) sur un jeu 3D ? | Une scène 2D ouverte avec « Ouvrir un HUD » par-dessus la 3D. | M | Faire | 1 |
| T-19 | Comment faire un jeu de voiture en 3D ? | « Déplacer au joystick (3D) » + « Caméra qui suit un objet (3D) » (voir l'exemple « Slalom en voiture »). | M | Faire | 2 |
| T-20 | Comment empêcher le héros de tomber dans le vide ? | « Sol invisible partout » ou « Quand le héros tombe ». | D | Faire | 2 |

## 16. Histoires et dialogues (visual novel)

| N° | Question | Réponse en une phrase | Niv. | Sorte | Prio |
|---|---|---|---|---|---|
| H-1 | Comment créer les personnages d'une histoire ? | Ajouter → Outils → « Personnages d'histoire » (fiches : nom, images, émotions). | D | Faire | 1 |
| H-2 | Comment faire dire une phrase à un personnage ? | « Dire une phrase » (personnage, émotion, texte). | D | Faire | 1 |
| H-3 | Comment proposer un choix au joueur ? | « Poser un choix ». | D | Faire | 1 |
| H-4 | Comment changer le décor de l'histoire ? | « Changer le décor ». | D | Faire | 2 |
| H-5 | Comment faire plusieurs fins ? | « Terminer l'histoire » + « Écran titre de l'histoire » (Fins et galerie). | M | Faire | 2 |
| H-6 | Comment changer l'allure des bulles de dialogue ? | Ajouter → Outils → « Style des dialogues ». | D | Faire | 2 |
| H-7 | Comment faire une conversation façon SMS ? | « Mode SMS (conversation sur téléphone) ». | M | Faire | 3 |
| H-8 | Comment écrire mon histoire en plusieurs langues ? | « Textes et dialogues » + « Prendre dans les textes du jeu ». | M | Faire | 2 |
| H-9 | Comment compter l'amitié avec un personnage ? | « Amitié (cœurs) » + « Si l'amitié… ». | M | Faire | 2 |
| H-10 | Comment débloquer un succès ? | « Débloquer un succès ». | M | Faire | 3 |

## 17. Puzzles, cartes et tour par tour

| N° | Question | Réponse en une phrase | Niv. | Sorte | Prio |
|---|---|---|---|---|---|
| Z-1 | Comment faire un jeu « aligner 3 » ? | « Remplir la grille » + « Jouer sur la grille (aligner 3) ». | M | Faire | 2 |
| Z-2 | Comment faire un jeu de memory ? | « Mélanger les places » + « Au Clic sur Objet » (# tag). | M | Faire | 2 |
| Z-3 | Comment faire un jeu de cartes ? | « Piocher des cartes », « Ranger les cartes », « Combinaison de cartes (poker) ». | A | Faire | 3 |
| Z-4 | Comment faire « relie les points » ? | « Relier les points ». | M | Faire | 3 |
| Z-5 | Comment faire lancer un dé ? | Valeur « Le hasard (1 à 6) » / random(1, 6) + « Déplacer le pion d'une case ». | M | Faire | 2 |
| Z-6 | Comment faire jouer l'ordinateur en tour par tour ? | « Jouer comme un ordinateur (IA) ». | A | Faire | 3 |
| Z-7 | Comment faire un brouillard de guerre ? | « Mettre à jour le brouillard de guerre ». | A | Faire | 3 |
| Z-8 | Comment donner des statistiques aux unités (attaque, défense) ? | « Donner une fiche d'unité », « Modifier une statistique », « Appliquer des données (unité, arme) ». | A | Faire | 3 |

## 18. Export, partage et réglages du jeu

| N° | Question | Réponse en une phrase | Niv. | Sorte | Prio |
|---|---|---|---|---|---|
| X-1 | Comment publier mon jeu sur Google Play ? | « Menu » → « Créer le jeu » → « Google Play (AAB) » (+ compte développeur Google). | M | Faire | 1 |
| X-2 | Comment faire un jeu en mode portrait ? | « Réglages du jeu » → « Format du jeu » → « Portrait ». | D | Faire | 1 |
| X-3 | Pourquoi mon jeu a des bandes noires sur certains téléphones ? | « Adapter à l'écran du joueur » (Garder la forme / Remplir / Étirer) + « Coller au bord de l'écran ». | M | Panne | 1 |
| X-4 | Comment changer la résolution du jeu ? | « Réglages du jeu » → « Résolution du jeu (largeur / hauteur) ». | M | Faire | 2 |
| X-5 | Comment partager mon projet avec un ami ? | « Menu » → « Partager le projet (.zip) » ; l'ami l'importe dans Yop2D. | D | Faire | 1 |
| X-6 | Comment changer le numéro de version de mon jeu ? | « Créer le jeu » → « Numéro de version du jeu » (obligatoire pour une mise à jour sur Google Play). | M | Faire | 2 |
| X-7 | À quoi sert « Garder l'écran allumé pendant le jeu » ? | L'écran ne s'éteint pas pendant une partie sans toucher. | D | Sert | 3 |
| X-8 | Puis-je vendre mon jeu ? Y a-t-il un logo Yop2D ? | Oui, le jeu est à toi ; aucun logo ni filigrane. | D | Sert | 1 |
| X-9 | À quoi sert « Cadence du jeu » ? | Nombre de calculs par seconde ; laisser « Auto » sauf besoin. | A | Sert | 3 |
| X-10 | À quoi sert « Prévenir le joueur si son appareil a du mal » ? | Un message propose une image plus simple si le jeu rame. | M | Sert | 3 |

## 19. Pourquoi ça ne marche pas ? (dépannage, en plus des 10 existants)

| N° | Question | Réponse en une phrase | Niv. | Sorte | Prio |
|---|---|---|---|---|---|
| D-1 | Mon objet ne réagit pas au clic | Un objet devant lui (texte, zone, panneau) prend le toucher, ou l'objet est invisible ; vérifier « Sur quoi ? » du nœud. | D | Panne | 1 |
| D-2 | Mon personnage ne saute pas | Pas de « Bouton pour sauter » avec « Incliner », pas de sol « Sol / mur » sous lui, ou « Hauteur de saut » trop petite. | D | Panne | 1 |
| D-3 | Mon personnage reste coincé dans les murs ou les coins | Zone de contact trop grande : « ④ ZONE DE CONTACT » → « Sur mesure ». | M | Panne | 1 |
| D-4 | Mon animation ne se joue pas | Nom de l'animation pas reconnu, ou « Jouer l'animation » relancé à chaque image (elle repart au début). | M | Panne | 1 |
| D-5 | Ma musique ne s'arrête pas / joue deux fois | « Jouer la musique » placé dans « À chaque image » ou à chaque scène. | D | Panne | 1 |
| D-6 | Mon son ne s'entend pas | Volume, son coupé du téléphone, ou son trop loin (« S'entend jusqu'à »). | D | Panne | 2 |
| D-7 | Mon texte affiche « =score » ou rien | Formule mal écrite (pas de « = », nom de variable différent, majuscules). | D | Panne | 1 |
| D-8 | Ma variable vaut un nombre bizarre | Valeur « jeu » ou nom d'une autre variable écrit sans guillemets (voir « Défauts vus »). | M | Panne | 2 |
| D-9 | Mon ennemi tombe dans le vide | Comportement « Patrouille » : il fait demi-tour au bord de son sol seulement s'il est sur un « Sol / mur ». | D | Panne | 2 |
| D-10 | Mes objets ne sont pas au même endroit sur un autre téléphone | Format et « Adapter à l'écran du joueur » ; « Coller au bord de l'écran » pour le HUD. | M | Panne | 1 |
| D-11 | Mon jeu 3D rame | Trop d'objets, ombres, distance : voir T-17. | M | Panne | 1 |
| D-12 | Le message « Nom inconnu dans une formule » | Un objet ou une variable écrit dans une formule n'existe pas (supprimé, renommé, faute de frappe). | M | Panne | 1 |
| D-13 | Mon nœud est grisé / ne fait rien | Désactivé, pas relié à un événement, ou « Sur quoi ? » vise un objet absent ; regarder le « Journal ». | D | Panne | 1 |
| D-14 | Le jeu s'arrête : « boucle sans Attendre » | Une boucle qui se relance sans « Attendre » est arrêtée pour ne pas geler le jeu. | A | Panne | 2 |
| D-15 | Mon modèle 3D importé est tout blanc ou invisible | Textures manquantes : importer un .zip avec le modèle et ses images, ou un .glb. | M | Panne | 2 |
| D-16 | Mon modèle 3D est énorme ou minuscule | Régler « Taille » ; les modèles trop détaillés sont signalés. | D | Panne | 2 |
| D-17 | Mon personnage 3D avance de dos | Inspecteur « Devant du modèle ». | M | Panne | 2 |
| D-18 | L'objet physique traverse le mur | Mur pas en « Sol / mur » / pas solide, ou objet trop rapide : « Objet très rapide ». | M | Panne | 2 |
| D-19 | Mes copies ont toutes le même nom | Les copies faites dans la même boucle peuvent avoir le même nom : les viser par leur tag (voir « Défauts vus »). | A | Panne | 3 |
| D-20 | L'APK ne s'installe pas | Autoriser l'installation d'applis inconnues ; « Numéro de version » plus grand pour une mise à jour. | D | Panne | 1 |
| D-21 | Le jeu web ne fait pas de son | Les navigateurs attendent un premier toucher : « Plein écran au premier toucher ». | M | Panne | 2 |
| D-22 | Je ne trouve plus un objet dans la scène | Liste « OBJETS DE LA SCÈNE », « Filtrer les objets », « Vue » → « Recentrer sur les objets ». | D | Panne | 1 |

---

## 20. Fiches « quelle différence ? » (très demandées aux IA)

Les noms proches embrouillent les débutants **et** les IA. Une fiche courte par paire, avec un exemple pour chacun.

| N° | Les nœuds à comparer | Niv. | Prio |
|---|---|---|---|
| Q-1 | « Changer de scène » / « Aller à la scène (par son nom) » / « Scène suivante » / « Changer de scène avec transition » | D | 1 |
| Q-2 | « Déplacer Objet » / « Glisser vers » / « Pousser objet » / « Pousser selon un angle » / « Pousser (force physique) » | M | 1 |
| Q-3 | « Arrêter l'objet » / « Stopper les mouvements » / « Arrêter le mouvement » | M | 2 |
| Q-4 | « Nombre aléatoire » / « Nombre au hasard » / random() | D | 2 |
| Q-5 | « Fondu » / « Transparence » / « Fondu de l'écran » | D | 2 |
| Q-6 | « Lier deux objets » / « Relier deux objets » / « Attacher deux objets (3D) » / « Objet Parent » | M | 2 |
| Q-7 | « Collision A/B » / « Si objet touche Tag » / « Sortie de zone » | D | 1 |
| Q-8 | « Au Clic sur Objet » / « Fin de Clic sur Objet » / « Maintenu sur Objet » / « Doigt appuyé » | D | 1 |
| Q-9 | « Mettre le jeu en pause » / « Vitesse du jeu (ralenti) » / « Arrêt sur image (impact) » | M | 2 |
| Q-10 | « Afficher un dialogue » / « Dire une phrase » / « Petit message en bas de l'écran » / « Afficher une fenêtre d'alerte » | D | 1 |

---

## 21. Ordre conseillé (ce qui sert au plus de monde d'abord)

**Lot 1 (20 fiches, les plus demandées)** : DC-1, DC-2, DC-3, I-1, I-2, I-4, I-6, D-1, D-2, D-3, D-7, D-13, V-1, V-3, C-1, C-2, B-1, B-4, Q-1, Q-7.

**Lot 2 (25 fiches)** : DC-4, DC-5, DC-9, I-3, I-11, I-16, I-17, I-23, I-24, O-4, O-14, O-16, O-18, C-9, P-1, E-1, E-8, S-1, S-2, G-1, G-13, T-1, T-6, X-2, X-3.

**Lot 3** : le reste des Prio 1, puis les Prio 2, puis les Prio 3.

Conseil : écrire les fiches « Où est… ? » et « Pourquoi ça ne marche pas ? » par **paquets de 10** sur une même page
chacune (comme le glossaire et le dépannage) : moins de pages, mais chaque question reste un titre que les IA retrouvent.
Les fiches « Comment faire ? » restent une page chacune.

---

## 22. Défauts vus dans Next (notés, PAS corrigés)

> **Liste à jour, numérotée et classée : `DEFAUTS.md`** (racine du dépôt). C'est elle qu'on coche quand un défaut est corrigé.

1. **Menu « Accueil de l'essai »** (bouton « Menu » de la scène) : le mot « essai » devra disparaître à la sortie.
2. **Hauteur de saut à deux endroits** : en 2D dans « ⚙ Comportement de l'objet », en 3D dans l'Inspecteur (« Force du saut ») ; une fiche l'explique, mais le débutant ne le devine pas.
3. **Noms anglais ou techniques** dans les nœuds : « Cooldown », « Générer un clone (Spawner) », « Collision A/B », « Événement Local ». Le Yop2D actuel avait remplacé « Cooldown » par un nom clair.
4. **Noms trop proches** (voir partie 20) : « Nombre aléatoire » / « Nombre au hasard », « Lier deux objets » / « Relier deux objets », « Arrêter l'objet » / « Stopper les mouvements » / « Arrêter le mouvement ».
5. **Majuscules irrégulières** : « Modifier Variable », « Au Clic sur Objet », « Détruire Objet » à côté de « Modifier une propriété », « Détruire par Tag ».
6. **Mot « jeu » ou nom d'une autre variable** écrit comme valeur dans « Modifier Variable » : donne un résultat bizarre (déjà noté dans A_FAIRE.md).
7. **Copies au même nom** quand plusieurs sont créées dans la même boucle (déjà noté dans A_FAIRE.md).
8. **Colonnes des tableaux absentes** du choix « Variable » de « Ajouter à Variable » (déjà noté dans A_FAIRE.md).
9. **Caméra 3D sans héros** : les réglages « CAMÉRA DU HÉROS » ne font rien sans héros ; le message existe dans « Réglages de la scène 3D », mais une ligne grise sous ces choix aiderait.
10. **Le bouton d'ajout s'appelle « Objet »**, mais il ouvre aussi « Fichiers » et « Outils » (Créer une musique, Tableaux de données…) : un débutant qui cherche la musique ne pense pas à toucher « Objet ».
11. **Faute d'accent** : le décor en tuiles s'appelle « Decor » (sans accent) dans le nom donné à l'objet (`nom_sorte` de projet.gd), alors que la fenêtre d'ajout dit « Décor en tuiles ».
12. **On ne peut pas désactiver un nœud** pour essayer sans lui (il faut le débrancher ou le supprimer). Une option « Désactiver » dans le menu d'un nœud aiderait à chercher une panne.
13. **Texte « Incliner »** présent dans `textes_comportement.gd`, mais absent de la fenêtre ⚙ Comportement de Next (choix : Joystick / Boutons / Aucune) : oubli lors du passage à Next, ou retiré exprès ? (La case « Bille : roule quand on penche le téléphone » existe, elle, dans « Physique réaliste ».)

**Vus en écrivant les lots 2 et 3 (04/12/2026, notés, PAS corrigés ; « SITE » = défaut du site, pas de Next) :**

### interface
- Supprimer une scène : « Annuler » ne la fait pas revenir, et la confirmation ne dit pas que c'est définitif.
- « Grille aimantée » s'éteint à chaque réouverture de l'éditeur.
- « Nouveau jeu » : pas de choix 2D / 3D (Scène 1 en 2D ; pour la 3D : SCÈNES → Scène 3D puis Scène de départ, supprimer la Scène 1).
- Menu : même icône pour « Vérifier mon jeu » et « Journal ».
- editeur_logique.gd (~l. 314) : « Annuler » écrit en dur, non traduit (cancel_button_text).
- « Déplacer vers… » : seulement images, sons, polices (pas animations, mouvements…).
- Titre de la liste des objets = « OBJETS DE « nom » » (pas « OBJETS DE LA SCÈNE »).
### blueprint
- Sortie « Coup terminé » (Répéter, Compte à rebours) mal traduite : « Move finished », « Zug beendet », « Jugada terminada », « انتهت الحركة ».
- Messages qui parlent encore de « Appeler une fonction » / « aucune fonction choisie » / « Fonction introuvable » alors que le nœud s'appelle « Lancer un de mes nœuds ».
- Couper un fil : glisser son bout dans le vide ouvre quand même « Et ensuite ? » ; pas de bouton « couper ».
- « VALEURS À INSÉRER » absente sur écran étroit (téléphone en portrait), sans rien à la place.
- « Coller » n'apparaît qu'après une copie, « Copier » seulement dans la barre du mode Choisir : difficiles à trouver.
### variables
- Case « Ramassable » de ⚙ : ne fait rien en jeu (estRamassable lu nulle part dans scripts/logique).
- Inventaire : « Si dans l'inventaire » ne sait pas tester un objet détruit ou d'une autre scène ; un objet n'est ajouté qu'une fois (pas de quantité).
- « Afficher un dialogue » n'écrit pas lettre par lettre (seul « Dire une phrase »).
- « Garder une variable entre deux valeurs » n'agit qu'au passage du nœud (le nom laisse croire à une limite permanente).
### effets / histoires
- « Style des dialogues » ne règle pas SMS, bandeau de succès, écran titre (réglages lus par histoire.gd mais inaccessibles) ; l'aide de « Mode SMS » et « Débloquer un succès » dit le contraire.
- « Débloquer un succès » : bandeau à chaque passage ; pas de partie succès dans « Fins et galerie » ; réglages « Description » et « Indice tant qu'il est caché » jamais utilisés.
- Lignes de langue [xx] d'une phrase (dans_la_langue, histoire.gd) : seulement 10 langues ([fa], [id] ignorés).
- Commentaire en tête de histoire.gd périmé (« Pas encore : SMS, succès, galerie »).
- Aide de « Dire une phrase » : bouton « 🌐 9 langues » introuvable dans Next.
- Nœud caméra : « Douceur de la caméra » (catalogue, fa/id) / « Élasticité de la caméra » (affiché).
- Bug possible : avancer_camera (jeu.gd) centre le héros avec 960/540 écrits en dur : jeu en portrait mal centré ?
- Décors aquarelle tout prêts : dans le choix d'image de la fiche personnage, pas dans la liste de « Changer le décor ».
### objets
- « Enlever des points de vie » inutile en 2D : pas de « Points de vie » dans l'Inspecteur 2D (la description du nœud dit le contraire).
- « Modifier Couleur » ne teinte pas les images, et écrit la couleur sans transparence (peut annuler la transparence de l'objet).
- Aucun moyen de créer des variables propres à une scène : « VALEURS DE CET EXEMPLAIRE » ne sert qu'aux projets importés de l'ancien Yop2D.
- « Créer un objet » / « Créer une copie de l'objet » : presque pareils (seule la ligne du modèle change).
- « Lier deux objets » : pas de détachement en jeu ; l'enfant ne suit pas la rotation.
- « Effet Miroir / Inverser » retourne à chaque passage au lieu de choisir un côté.
- « Arrondir les angles… » : seulement pour les zones à plusieurs points.
### puzzles / export
- L'Inspecteur ne permet pas de donner une variable à un objet (valeur d'une carte, « paire » du memory…).
- « Appliquer des données (unité, arme) » lit donnees.txt que Next ne permet pas d'écrire.
- « Prévenir le joueur si son appareil a du mal » rangé dans « Qualité de l'image 3D » alors qu'il sert aussi en 2D.
- SITE (pas Next) : l'aide des nœuds affiche de mauvais noms de sorties (« Aucune carte » pour Jouer comme un ordinateur (IA) / Choisir une cible au lieu de « Aucun ennemi » / « Aucune cible » ; « Rien à annuler » pour Gagner de l'expérience au lieu de « Pas de niveau ») : generer_aide_noeuds.py confond des sorties de même clé.
### scènes
- Élément grisé (« Activer / désactiver un élément », case « Désactivé (grisé, ne réagit pas) ») lance quand même « Au Clic sur Objet » (jeu.gd ~1134-1150 : au_clic sans tester estDesactive).
- Option « Vibration quand on le touche » des éléments d'interface ignore « Autoriser les vibrations du jeu » (widgets_ui.gd toucher()).
- Aide anglaise : `=nom.text` alors que Next ne connaît que `texte` (proprietes.gd) : formule qui échoue (autres langues aussi ?).
- « Recommencer la scène » / « Changer de scène » ne lèvent pas la pause (charger_scene ne remet pas en_pause) ; « Vitesse du jeu » non remise au changement de scène.
- Aide du site de « Quitter le jeu » : « dans l'éditeur, il ne ferme rien » faux dans Next (arrête comme ■ ; jeu web : recommence).
### sons / images
- Aide du nœud « Ombre sous l'objet » : parle d'une case de l'Inspecteur qui n'existe pas dans Next.
- Aide de « Jouer le mouvement (étapes) » : « Assets → Mouvement » (ancien Yop2D) ; dans Next : Objet → Outils → Créer un mouvement.
- « Animer un décor » : case « Bouge dès le départ du jeu » décochée par défaut.
- Aucun moyen de couper tous les sons d'un coup (volume général seulement dans les réglages du joueur des histoires).
- Son qui baisse avec la distance : seulement en 3D. Objet Vidéo absent des scènes 3D.
- « Pinceau de décor » rangé dans Décors alors que c'est un outil (fenêtre).
### 3D
- SITE : l'aide des nœuds montre l'événement NoeudEventBoutonAction de Next sous « Au Clic Action (Aventure) » (ancienne description, objet BtnAction) ; Next affiche « Au bouton Action » (generer_aide_noeuds.py l. 44).
- Beaucoup d'objets 3D absents de la fenêtre Objet et de sa recherche (seulement RESSOURCES → onglet Objets) : Terrain, Rampe, Escalier, Eau, Point de passage, Caisse qui tombe, Ballon qui rebondit, Plateforme qui bouge, Ascenseur, Lampe, Torche, Projecteur, particules 3D, Voiture.
- Aides « Objets -> Formes -> Point de passage » : confusion avec le bouton « Objet ».
- Aide de l'ennemi qui poursuit (Inspecteur) : « Mets-lui un tag (ennemi) » alors que le Squelette ennemi l'a déjà ; cite « Si un objet touche un tag » au lieu de « Si objet touche Tag ».
- Aucune épée / arme dans la Bibliothèque 3D (exemple de « Accrocher à une main (3D) »).
- Aides « règle sa Rotation Y » : la ligne s'appelle « Rotation (degrés) » avec 3 nombres.
### ennemis / physique
- Deux systèmes de vie séparés : « Zone de coup » / « Infliger des dégâts » (variable « vie » de « Donner de la vie à l'objet ») ne déclenchent jamais « Quand un objet n'a plus de vie » (Inspecteur 3D « Vie »).
- « Poser un corps » : « (créé dans Assets → Corps) » ; aide de « Suivre le parcours » : « outil Parcours des Assets » (ancien Yop2D) ; dans Next : Objet → Outils.
- textes/en.json : « Pièce » traduit « Coin » → le bouton « ＋ Pièce » de « Créer un corps » affiche « ＋ Coin ».
- La liste « # tag » ne montre que les tags déjà portés par un objet (ex. « # dessin » impossible avant d'avoir un objet tagué « dessin »).
- Objets cachés avec un tag : comptent pour les contacts et « Choisir une cible ».
- Même nœud, deux noms : « Cooldown » (aide du site) / « Pas plus d'une fois toutes les… » (catalogue).
- « Régler le monde physique » n'agit que sur « Physique réaliste » ; le héros de plateforme n'a aucun réglage de gravité.
### comportement / personnage
- Aucun réglage pour relier un joystick à un héros précis (tous les héros « Joystick » suivent le premier ; seuls les projets importés de l'ancien Yop2D le peuvent).
- « Incliner » existe dans le code du jeu mais n'est pas proposé dans la fenêtre ⚙ (la case « Bille » existe, dans « Physique réaliste »).
- « Le dessin suit la pente » : texte resté, ni dans la fenêtre ni utilisé.
- « Changer le comportement » ne peut pas changer les Commandes, ni passer à « Ascenseur » / « Physique réaliste ».
- « Traversable par dessous », « Emporte ce qui est posé dessus » : seulement avec « Sol / mur » ; « Peut grimper aux échelles » disparaît avec Commandes « Aucune ».
- Fichier de l'Atelier personnage : décrit « Poser dans la scène », « Regarder vers » / « Viser » comme prévus plus tard alors qu'ils existent.
### dépannage / différences
- Noms identiques selon la langue : « Nombre aléatoire » / « Nombre au hasard » (en, de, pt, ru, zh, ja, ar) ; « Lier deux objets » / « Relier deux objets » (en, it, ar) ; « Arrêter le mouvement » / « Stopper les mouvements » (ru).
- Patrouille ignore sans doute les décors en tuiles et les zones à plusieurs points comme sol (au_sol, _sol_devant de comportements.gd) : pas testé.
- Pas de variable d'objet créable dans l'éditeur (le choix « Variable » ne liste que les variables du jeu).
- Clé de signature des jeux exportés gardée par appareil : après réinstallation de Yop2D, un ancien jeu ne se met plus à jour par-dessus (désinstaller, sauvegardes perdues).
- « Pousser selon un angle » transforme l'objet en objet physique avec gravité.
- Noms d'objets avec espaces / accents : non reconnus dans les formules.
- Message d'import : « les .fbx ne sont pas lus par cette version » alors que .fbx est pris ailleurs.
- SITE : aide de « Stopper les mouvements » (en dit moins que Next) ; « À chaque nouvelle scène » cite une « Logique globale » absente de Next.
