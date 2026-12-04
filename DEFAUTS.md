# Défauts à corriger (Yop2D Next et site)

Liste unique de tous les défauts trouvés en écrivant les fiches d'aide (décembre 2026).
Rien n'est encore corrigé.

**Comment s'en servir :**
- Chaque défaut a un numéro (D1, D2…). Pour en faire corriger : « corrige D12 », « corrige D1 à D10 », « corrige tous les défauts du site »…
- Un défaut corrigé : la case `[ ]` devient `[x]`, avec la date.
- Le code de Next est dans le dépôt `yop2d-next` ; le site, c'est ce dépôt-ci.
- Après une correction dans Next, penser à la fiche d'aide qui en parle (elle décrit le défaut tel qu'il est aujourd'hui).

**Priorité** : ★★★ = gêne ou trompe le joueur, ★★ = gêne le débutant, ★ = petit détail.

---

## A. Site seulement (corrigeable tout de suite, sans toucher à Next)

- [ ] **D1** ★★★ Aide des nœuds : l'événement de Next « Au bouton Action » est montré sous l'ancien nom « Au Clic Action (Aventure) », avec l'ancienne description (objet BtnAction). À corriger dans `outils/generer_aide_noeuds.py` (ligne 44 environ).
- [ ] **D2** ★★★ Aide des nœuds : mauvais noms de sorties. « Aucune carte » au lieu de « Aucun ennemi » / « Aucune cible » (Jouer comme un ordinateur (IA), Choisir une cible) ; « Rien à annuler » au lieu de « Pas de niveau » (Gagner de l'expérience). Cause : `generer_aide_noeuds.py` confond des sorties qui ont la même clé.
- [ ] **D3** ★★ Aide de « Quitter le jeu » : « dans l'éditeur, il ne ferme rien » est faux dans Next (il arrête le jeu comme ■ ; en jeu web, le jeu recommence).
- [ ] **D4** ★★ Aide de « Stopper les mouvements » : en dit moins que Next.
- [ ] **D5** ★ Aide de « À chaque nouvelle scène » : parle d'une « Logique globale » qui n'existe pas dans Next.

## B. Textes d'aide des nœuds (à corriger dans Next ET dans `aide/source/descriptions/` du site)

- [ ] **D6** ★★★ Aide anglaise (et peut-être d'autres langues) : formule `=nom.text`, alors que Next ne connaît que `texte` : la formule échoue.
- [ ] **D7** ★★ « Mode SMS » et « Débloquer un succès » : l'aide dit que « Style des dialogues » les règle, c'est faux (voir D40).
- [ ] **D8** ★★ « Dire une phrase » : l'aide parle d'un bouton « 🌐 9 langues » introuvable dans Next.
- [ ] **D9** ★★ « Ombre sous l'objet » : l'aide parle d'une case de l'Inspecteur qui n'existe pas dans Next.
- [ ] **D10** ★★ « Jouer le mouvement (étapes) » : l'aide dit « Assets → Mouvement » (ancien Yop2D) ; dans Next : Objet → Outils → Créer un mouvement.
- [ ] **D11** ★★ « Poser un corps » : « (créé dans Assets → Corps) » ; « Suivre le parcours » : « outil Parcours des Assets » (ancien Yop2D) ; dans Next : Objet → Outils.
- [ ] **D12** ★★ « Enlever des points de vie » : la description parle des « Points de vie » de l'Inspecteur, qui n'existent pas en 2D (le nœud est donc inutile en 2D).
- [ ] **D13** ★ Même nœud, deux noms : « Cooldown » (aide du site) / « Pas plus d'une fois toutes les… » (catalogue).
- [ ] **D14** ★ Nœud caméra : « Douceur de la caméra » (catalogue, fa / id) mais « Élasticité de la caméra » à l'écran.

## C. Next : textes et aides dans l'éditeur

- [ ] **D15** ★★★ Menu « Accueil de l'essai » (bouton « Menu » de la scène) : le mot « essai » doit disparaître à la sortie.
- [ ] **D16** ★★ Sortie « Coup terminé » (Répéter, Compte à rebours) mal traduite : « Move finished », « Zug beendet », « Jugada terminada », « انتهت الحركة ».
- [ ] **D17** ★★ Messages qui parlent encore de « Appeler une fonction », « aucune fonction choisie », « Fonction introuvable », alors que le nœud s'appelle « Lancer un de mes nœuds ».
- [ ] **D18** ★★ `textes/en.json` : « Pièce » traduit « Coin » : le bouton « ＋ Pièce » de « Créer un corps » affiche « ＋ Coin » (il faudrait « Part »).
- [ ] **D19** ★★ Aide de l'ennemi qui poursuit (Inspecteur) : « Mets-lui un tag (ennemi) » alors que le Squelette ennemi l'a déjà ; cite « Si un objet touche un tag » au lieu de « Si objet touche Tag ».
- [ ] **D20** ★★ Aides « règle sa Rotation Y » : la ligne s'appelle « Rotation (degrés) », avec 3 nombres.
- [ ] **D21** ★★ Aides « Objets -> Formes -> Point de passage » : confusion avec le bouton « Objet ».
- [ ] **D22** ★ `editeur_logique.gd` (ligne 314 environ) : « Annuler » écrit en dur, pas traduit.
- [ ] **D23** ★ Noms anglais ou techniques dans les nœuds : « Cooldown », « Générer un clone (Spawner) », « Collision A/B », « Événement Local ».
- [ ] **D24** ★ Majuscules irrégulières : « Modifier Variable », « Au Clic sur Objet », « Détruire Objet » à côté de « Modifier une propriété », « Détruire par Tag ».
- [ ] **D25** ★ Noms trop proches : « Nombre aléatoire » / « Nombre au hasard », « Lier deux objets » / « Relier deux objets », « Arrêter l'objet » / « Stopper les mouvements » / « Arrêter le mouvement ». Dans certaines langues, ils sont même identiques : « Nombre aléatoire » / « Nombre au hasard » (en, de, pt, ru, zh, ja, ar), « Lier » / « Relier » (en, it, ar), « Arrêter le mouvement » / « Stopper les mouvements » (ru).
- [ ] **D26** ★ Faute d'accent : le décor en tuiles s'appelle « Decor » (sans accent) dans le nom donné à l'objet (`nom_sorte` de projet.gd).
- [ ] **D27** ★ Titre de la liste des objets : « OBJETS DE « nom » » au lieu de « OBJETS DE LA SCÈNE ».
- [ ] **D28** ★ Message d'import : « les .fbx ne sont pas lus par cette version » alors que les .fbx sont acceptés ailleurs.
- [ ] **D29** ★ Commentaire en tête de histoire.gd périmé (« Pas encore : SMS, succès, galerie »).
- [ ] **D30** ★ Fichier de l'Atelier personnage : décrit « Poser dans la scène », « Regarder vers » / « Viser » comme prévus plus tard alors qu'ils existent.
- [ ] **D31** ★ Texte « Le dessin suit la pente » : resté dans les textes, ni dans la fenêtre ni utilisé.

## D. Next : bugs (le jeu ne fait pas ce qu'il devrait)

- [ ] **D32** ★★★ Élément d'interface grisé (« Activer / désactiver un élément », case « Désactivé (grisé, ne réagit pas) ») : lance quand même « Au Clic sur Objet » (jeu.gd, lignes 1134-1150 environ).
- [ ] **D33** ★★★ « Recommencer la scène » / « Changer de scène » ne lèvent pas la pause ; « Vitesse du jeu » n'est pas remise au changement de scène.
- [ ] **D34** ★★★ Deux systèmes de vie séparés : « Zone de coup » / « Infliger des dégâts » (variable « vie ») ne déclenchent jamais « Quand un objet n'a plus de vie » (Inspecteur 3D « Vie »).
- [ ] **D35** ★★★ Case « Ramassable » de ⚙ Comportement : ne fait rien en jeu.
- [ ] **D36** ★★ Supprimer une scène : « Annuler » ne la fait pas revenir, et la confirmation ne dit pas que c'est définitif.
- [ ] **D37** ★★ Option « Vibration quand on le touche » des éléments d'interface : ignore « Autoriser les vibrations du jeu ».
- [ ] **D38** ★★ Bug possible : la caméra qui suit le héros (avancer_camera, jeu.gd) centre avec 960 / 540 écrits en dur : jeu en portrait mal centré ? (pas testé)
- [ ] **D39** ★★ Patrouille ignore sans doute les décors en tuiles et les zones à plusieurs points comme sol (comportements.gd) (pas testé).
- [ ] **D40** ★★ « Style des dialogues » ne règle pas le mode SMS, le bandeau de succès ni l'écran titre (réglages lus par histoire.gd mais inaccessibles).
- [ ] **D41** ★★ « Débloquer un succès » : le bandeau s'affiche à chaque passage ; pas de partie succès dans « Fins et galerie » ; réglages « Description » et « Indice tant qu'il est caché » jamais utilisés.
- [ ] **D42** ★★ Lignes de langue [xx] d'une phrase : seulement 10 langues ([fa], [id] ignorés).
- [ ] **D43** ★★ « Modifier Couleur » ne teinte pas les images, et écrit la couleur sans transparence (peut annuler la transparence de l'objet).
- [ ] **D44** ★★ Objets cachés avec un tag : comptent quand même pour les contacts et « Choisir une cible ».
- [ ] **D45** ★★ « Pousser selon un angle » transforme l'objet en objet physique avec gravité.
- [ ] **D46** ★★ Clé de signature des jeux exportés gardée par appareil : après réinstallation de Yop2D, un ancien jeu ne se met plus à jour par-dessus (il faut désinstaller, sauvegardes perdues).
- [ ] **D47** ★★ Mot « jeu » ou nom d'une autre variable écrit comme valeur dans « Modifier Variable » : résultat bizarre (déjà dans A_FAIRE.md de Next).
- [ ] **D48** ★★ Copies au même nom quand plusieurs sont créées dans la même boucle (déjà dans A_FAIRE.md de Next).
- [ ] **D49** ★ « Grille aimantée » s'éteint à chaque réouverture de l'éditeur.
- [ ] **D50** ★ « Effet Miroir / Inverser » retourne à chaque passage au lieu de choisir un côté.
- [ ] **D51** ★ « Garder une variable entre deux valeurs » n'agit qu'au passage du nœud (le nom laisse croire à une limite permanente).
- [ ] **D52** ★ « Animer un décor » : case « Bouge dès le départ du jeu » décochée par défaut.
- [ ] **D53** ★ Noms d'objets avec espaces ou accents : pas reconnus dans les formules.

## E. Next : choses qui manquent ou difficiles à trouver

- [ ] **D54** ★★★ Beaucoup d'objets 3D absents de la fenêtre Objet et de sa recherche (seulement dans RESSOURCES → onglet Objets) : Terrain, Rampe, Escalier, Eau, Point de passage, Caisse qui tombe, Ballon qui rebondit, Plateforme qui bouge, Ascenseur, Lampe, Torche, Projecteur, particules 3D, Voiture.
- [ ] **D55** ★★★ Le bouton d'ajout s'appelle « Objet », mais il ouvre aussi « Fichiers » et « Outils » (Créer une musique, Tableaux de données…) : un débutant qui cherche la musique ne pense pas à toucher « Objet ».
- [ ] **D56** ★★ « Nouveau jeu » : pas de choix 2D / 3D (la Scène 1 est en 2D ; pour la 3D, il faut créer une scène 3D, la mettre en scène de départ, supprimer la Scène 1).
- [ ] **D57** ★★ Hauteur de saut à deux endroits : en 2D dans « ⚙ Comportement de l'objet », en 3D dans l'Inspecteur (« Force du saut »).
- [ ] **D58** ★★ Aucun réglage pour relier un joystick à un héros précis (tous les héros « Joystick » suivent le premier).
- [ ] **D59** ★★ L'Inspecteur ne permet pas de donner une variable à un objet (valeur d'une carte, « paire » du memory…) ; le choix « Variable » ne liste que les variables du jeu.
- [ ] **D60** ★★ Aucun moyen de créer des variables propres à une scène (« VALEURS DE CET EXEMPLAIRE » ne sert qu'aux projets importés de l'ancien Yop2D).
- [ ] **D61** ★★ Colonnes des tableaux absentes du choix « Variable » de « Ajouter à Variable » (déjà dans A_FAIRE.md de Next).
- [ ] **D62** ★★ On ne peut pas désactiver un nœud pour essayer sans lui (il faut le débrancher ou le supprimer).
- [ ] **D63** ★★ Couper un fil : glisser son bout dans le vide ouvre quand même « Et ensuite ? » ; pas de bouton « couper ».
- [ ] **D64** ★★ « VALEURS À INSÉRER » absente sur écran étroit (téléphone en portrait), sans rien à la place.
- [ ] **D65** ★★ « Coller » n'apparaît qu'après une copie, « Copier » seulement dans la barre du mode Choisir : difficiles à trouver.
- [ ] **D66** ★★ Aucun moyen de couper tous les sons d'un coup (volume général seulement dans les réglages du joueur des histoires).
- [ ] **D67** ★★ « Changer le comportement » ne peut pas changer les Commandes, ni passer à « Ascenseur » / « Physique réaliste ».
- [ ] **D68** ★★ « Régler le monde physique » n'agit que sur « Physique réaliste » ; le héros de plateforme n'a aucun réglage de gravité.
- [ ] **D69** ★★ La liste « # tag » ne montre que les tags déjà portés par un objet (impossible de choisir « # dessin » avant d'avoir un objet tagué « dessin »).
- [ ] **D70** ★★ Caméra 3D sans héros : les réglages « CAMÉRA DU HÉROS » ne font rien sans héros ; une ligne grise sous ces choix aiderait.
- [ ] **D71** ★★ « Appliquer des données (unité, arme) » lit donnees.txt, que Next ne permet pas d'écrire.
- [ ] **D72** ★★ Inventaire : « Si dans l'inventaire » ne sait pas tester un objet détruit ou d'une autre scène ; un objet n'est ajouté qu'une fois (pas de quantité).
- [ ] **D73** ★★ « Lier deux objets » : pas de détachement en jeu ; l'enfant ne suit pas la rotation.
- [ ] **D74** ★ « Incliner » (piloter en penchant le téléphone) existe dans le code du jeu mais n'est pas proposé dans la fenêtre ⚙ (la case « Bille » existe, dans « Physique réaliste »). Oubli ou retiré exprès ?
- [ ] **D75** ★ « Traversable par dessous », « Emporte ce qui est posé dessus » : seulement avec « Sol / mur » ; « Peut grimper aux échelles » disparaît avec Commandes « Aucune ».
- [ ] **D76** ★ « Afficher un dialogue » n'écrit pas lettre par lettre (seul « Dire une phrase » le fait).
- [ ] **D77** ★ Décors aquarelle tout prêts : dans le choix d'image de la fiche personnage, pas dans la liste de « Changer le décor ».
- [ ] **D78** ★ « Déplacer vers… » : seulement images, sons, polices (pas animations, mouvements…).
- [ ] **D79** ★ Menu : même icône pour « Vérifier mon jeu » et « Journal ».
- [ ] **D80** ★ « Créer un objet » / « Créer une copie de l'objet » : presque pareils (seule la ligne du modèle change).
- [ ] **D81** ★ « Arrondir les angles… » : seulement pour les zones à plusieurs points.
- [ ] **D82** ★ Son qui baisse avec la distance : seulement en 3D. Objet Vidéo absent des scènes 3D.
- [ ] **D83** ★ « Pinceau de décor » rangé dans Décors alors que c'est un outil (fenêtre).
- [ ] **D84** ★ « Prévenir le joueur si son appareil a du mal » rangé dans « Qualité de l'image 3D » alors qu'il sert aussi en 2D.
- [ ] **D85** ★ Aucune épée ni arme dans la Bibliothèque 3D (exemple de « Accrocher à une main (3D) »).
