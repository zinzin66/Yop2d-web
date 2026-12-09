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

- [x] **D1** ★★★ Aide des nœuds : l'événement de Next « Au bouton Action » est montré sous l'ancien nom « Au Clic Action (Aventure) », avec l'ancienne description (objet BtnAction). À corriger dans `outils/generer_aide_noeuds.py` (ligne 44 environ). — **Corrigé le 04/12/2026.**
- [x] **D2** ★★★ Aide des nœuds : mauvais noms de sorties. « Aucune carte » au lieu de « Aucun ennemi » / « Aucune cible » (Jouer comme un ordinateur (IA), Choisir une cible) ; « Rien à annuler » au lieu de « Pas de niveau » (Gagner de l'expérience). Cause : `generer_aide_noeuds.py` confond des sorties qui ont la même clé. — **Corrigé le 04/12/2026.**
- [x] **D3** ★★ Aide de « Quitter le jeu » : « dans l'éditeur, il ne ferme rien » est faux dans Next (il arrête le jeu comme ■ ; en jeu web, le jeu recommence). — **Corrigé le 04/12/2026.**
- [x] **D4** ★★ Aide de « Stopper les mouvements » : en dit moins que Next. — **Corrigé le 04/12/2026.**
- [x] **D5** ★ Aide de « À chaque nouvelle scène » : parle d'une « Logique globale » qui n'existe pas dans Next. — **Corrigé le 04/12/2026.**

## B. Textes d'aide des nœuds (à corriger dans Next ET dans `aide/source/descriptions/` du site)

- [x] **D6** ★★★ Aide anglaise (et peut-être d'autres langues) : formule `=nom.text`, alors que Next ne connaît que `texte` : la formule échoue. — **Vérifié le 04/12/2026 : pas un défaut (l'aide est juste).**
- [x] **D7** ★★ « Mode SMS » et « Débloquer un succès » : l'aide dit que « Style des dialogues » les règle, c'est faux (voir D40). — **Corrigé le 04/12/2026.**
- [x] **D8** ★★ « Dire une phrase » : l'aide parle d'un bouton « 🌐 9 langues » introuvable dans Next. — **Corrigé le 04/12/2026.**
- [x] **D9** ★★ « Ombre sous l'objet » : l'aide parle d'une case de l'Inspecteur qui n'existe pas dans Next. — **Corrigé le 04/12/2026.**
- [x] **D10** ★★ « Jouer le mouvement (étapes) » : l'aide dit « Assets → Mouvement » (ancien Yop2D) ; dans Next : Objet → Outils → Créer un mouvement. — **Corrigé le 04/12/2026.**
- [x] **D11** ★★ « Poser un corps » : « (créé dans Assets → Corps) » ; « Suivre le parcours » : « outil Parcours des Assets » (ancien Yop2D) ; dans Next : Objet → Outils. — **Corrigé le 04/12/2026.**
- [x] **D12** ★★ « Enlever des points de vie » : la description parle des « Points de vie » de l'Inspecteur, qui n'existent pas en 2D (le nœud est donc inutile en 2D). — **Corrigé le 04/12/2026.**
- [x] **D13** ★ Même nœud, deux noms : « Cooldown » (aide du site) / « Pas plus d'une fois toutes les… » (catalogue). — **Corrigé le 04/12/2026.**
- [x] **D14** ★ Nœud caméra : « Douceur de la caméra » (catalogue, fa / id) mais « Élasticité de la caméra » à l'écran. — **Corrigé le 04/12/2026.**

## C. Next : textes et aides dans l'éditeur

- [x] **D15** ★★★ Menu « Accueil de l'essai » (bouton « Menu » de la scène) : le mot « essai » doit disparaître à la sortie. — *Corrigé le 04/12/2026 : menu « Accueil », « Version N° » sur l'accueil de Next, fenêtre À propos et messages sans « essai ».*
- [x] **D16** ★★ Sortie « Coup terminé » (Répéter, Compte à rebours) mal traduite : « Move finished », « Zug beendet », « Jugada terminada », « انتهت الحركة ». — **Corrigé le 04/12/2026.**
- [x] **D17** ★★ Messages qui parlent encore de « Appeler une fonction », « aucune fonction choisie », « Fonction introuvable », alors que le nœud s'appelle « Lancer un de mes nœuds ». — **Corrigé le 04/12/2026 : messages au nom « Lancer un de mes nœuds » / « Mes nœuds ».**
- [x] **D18** ★★ `textes/en.json` : « Pièce » traduit « Coin » : le bouton « ＋ Pièce » de « Créer un corps » affiche « ＋ Coin » (il faudrait « Part »). — **Corrigé le 04/12/2026.**
- [x] **D19** ★★ Aide de l'ennemi qui poursuit (Inspecteur) : « Mets-lui un tag (ennemi) » alors que le Squelette ennemi l'a déjà ; cite « Si un objet touche un tag » au lieu de « Si objet touche Tag ». — **Corrigé le 04/12/2026.**
- [x] **D20** ★★ Aides « règle sa Rotation Y » : la ligne s'appelle « Rotation (degrés) », avec 3 nombres. — **Corrigé le 04/12/2026.**
- [x] **D21** ★★ Aides « Objets -> Formes -> Point de passage » : confusion avec le bouton « Objet ». — **Corrigé le 04/12/2026.**
- [x] **D22** ★ `editeur_logique.gd` (ligne 314 environ) : « Annuler » écrit en dur, pas traduit. — **Vérifié le 04/12/2026 : ce fichier ne sert plus ; le vrai défaut (« Annuler » traduit « Cancel » dans la barre au lieu de « Undo ») est corrigé.**
- [x] **D23** ★ Noms anglais ou techniques dans les nœuds : « Cooldown », « Générer un clone (Spawner) », « Collision A/B », « Événement Local ». — *Corrigé le 04/12/2026 : « Quand un objet en touche un autre », « Faire apparaître une copie sur un objet », « Quand un événement est appelé » ; aides et fiches à jour.*
- [x] **D24** ★ Majuscules irrégulières : « Modifier Variable », « Au Clic sur Objet », « Détruire Objet » à côté de « Modifier une propriété », « Détruire par Tag ». — *Corrigé le 04/12/2026 : « Au démarrage », « Au clic sur un objet », « Modifier une variable », « Détruire un objet », « Changer l'image »… (27 noms) ; aides et fiches à jour.*
- [x] **D25** ★ Noms trop proches : « Nombre aléatoire » / « Nombre au hasard », « Lier deux objets » / « Relier deux objets », « Arrêter l'objet » / « Stopper les mouvements » / « Arrêter le mouvement ». Dans certaines langues, ils sont même identiques : « Nombre aléatoire » / « Nombre au hasard » (en, de, pt, ru, zh, ja, ar), « Lier » / « Relier » (en, it, ar), « Arrêter le mouvement » / « Stopper les mouvements » (ru). — **En partie le 04/12/2026 : plus aucun nœud au nom identique dans une même langue (Nombre au hasard, Relier deux objets, Arrêter le mouvement, Arrêter le chemin, Modifier une statistique). Les noms français restent à décider (voir D23).**
- [x] **D26** ★ Faute d'accent : le décor en tuiles s'appelle « Decor » (sans accent) dans le nom donné à l'objet (`nom_sorte` de projet.gd). — **Corrigé le 04/12/2026.**
- [x] **D27** ★ Titre de la liste des objets : « OBJETS DE « nom » » au lieu de « OBJETS DE LA SCÈNE ». — **Vérifié le 04/12/2026 : gardé exprès (le nom de la scène ouverte est utile) ; les fiches disent « OBJETS DE « nom de la scène » ».**
- [x] **D28** ★ Message d'import : « les .fbx ne sont pas lus par cette version » alors que les .fbx sont acceptés ailleurs. — **Vérifié le 04/12/2026 : ce message ne s'affiche que si l'appli n'a pas le lecteur .fbx (message de secours) ; les .fbx sont bien lus.**
- [x] **D29** ★ Commentaire en tête de histoire.gd périmé (« Pas encore : SMS, succès, galerie »). — **Corrigé le 04/12/2026.**
- [x] **D30** ★ Fichier de l'Atelier personnage : décrit « Poser dans la scène », « Regarder vers » / « Viser » comme prévus plus tard alors qu'ils existent. — **Corrigé le 04/12/2026.**
- [x] **D31** ★ Texte « Le dessin suit la pente » : resté dans les textes, ni dans la fenêtre ni utilisé. — **Laissé : fichier de textes fabriqué depuis l'ancien Yop2D (sans effet visible).**

## D. Next : bugs (le jeu ne fait pas ce qu'il devrait)

- [x] **D32** ★★★ Élément d'interface grisé (« Activer / désactiver un élément », case « Désactivé (grisé, ne réagit pas) ») : lance quand même « Au Clic sur Objet » (jeu.gd, lignes 1134-1150 environ). — **Corrigé le 04/12/2026.**
- [x] **D33** ★★★ « Recommencer la scène » / « Changer de scène » ne lèvent pas la pause ; « Vitesse du jeu » n'est pas remise au changement de scène. — **Corrigé le 04/12/2026.**
- [x] **D34** ★★★ Deux systèmes de vie séparés : « Zone de coup » / « Infliger des dégâts » (variable « vie ») ne déclenchent jamais « Quand un objet n'a plus de vie » (Inspecteur 3D « Vie »). — **Corrigé le 04/12/2026.**
- [x] **D35** ★★★ Case « Ramassable » de ⚙ Comportement : ne fait rien en jeu. — **Corrigé le 04/12/2026 : case retirée (elle ne faisait rien, même dans l'ancien Yop2D).**
- [x] **D36** ★★ Supprimer une scène : « Annuler » ne la fait pas revenir, et la confirmation ne dit pas que c'est définitif. — **Corrigé le 04/12/2026 : la confirmation dit « C'est définitif : « Annuler » ne la fera pas revenir. »**
- [x] **D37** ★★ Option « Vibration quand on le touche » des éléments d'interface : ignore « Autoriser les vibrations du jeu ». — **Corrigé le 04/12/2026.**
- [x] **D38** ★★ Bug possible : la caméra qui suit le héros (avancer_camera, jeu.gd) centre avec 960 / 540 écrits en dur : jeu en portrait mal centré ? (pas testé) — **Corrigé le 04/12/2026.**
- [x] **D39** ★★ Patrouille ignore sans doute les décors en tuiles et les zones à plusieurs points comme sol (comportements.gd) (pas testé). — **Corrigé le 04/12/2026 : on se pose sur les zones à plusieurs points, la Patrouille fait demi-tour à leur bord (testé).**
- [x] **D40** ★★ « Style des dialogues » ne règle pas le mode SMS, le bandeau de succès ni l'écran titre (réglages lus par histoire.gd mais inaccessibles). — **Corrigé le 04/12/2026.**
- [x] **D41** ★★ « Débloquer un succès » : le bandeau s'affiche à chaque passage ; pas de partie succès dans « Fins et galerie » ; réglages « Description » et « Indice tant qu'il est caché » jamais utilisés. — **Corrigé le 04/12/2026.**
- [x] **D42** ★★ Lignes de langue [xx] d'une phrase : seulement 10 langues ([fa], [id] ignorés). — **Corrigé le 04/12/2026.**
- [x] **D43** ★★ « Modifier Couleur » ne teinte pas les images, et écrit la couleur sans transparence (peut annuler la transparence de l'objet). — **Corrigé le 04/12/2026 : les images sont teintées, la transparence de l'objet est gardée (testé).**
- [x] **D44** ★★ Objets cachés avec un tag : comptent quand même pour les contacts et « Choisir une cible ». — **Corrigé le 04/12/2026 pour « Choisir une cible » (un objet caché n'est jamais visé, testé). Contacts : gardés exprès (un objet caché sert de déclencheur invisible) ; dit dans l'aide.**
- [x] **D45** ★★ « Pousser selon un angle » transforme l'objet en objet physique avec gravité. — **Corrigé le 04/12/2026 : l'objet part vraiment dans la direction et ne se met pas à tomber (avant, il tombait seulement) ; testé.**
- [x] **D46** ★★ Clé de signature des jeux exportés gardée par appareil : après réinstallation de Yop2D, un ancien jeu ne se met plus à jour par-dessus (il faut désinstaller, sauvegardes perdues). — **Corrigé le 04/12/2026 : chaque utilisateur a SA clé dans un fichier ; ☰ Menu → Créer le jeu → « Ma clé de signature » : « Sauvegarder ma clé » (Téléchargements) et « Reprendre ma clé ». Fiches « Questions sur l'export » (nouvelle question) et dépannage mises à jour. À essayer sur tablette.**
- [x] **D47** ★★ Mot « jeu » ou nom d'une autre variable écrit comme valeur dans « Modifier Variable » : résultat bizarre (déjà dans A_FAIRE.md de Next). — **Corrigé le 04/12/2026 : sans « = », « jeu » ou le nom d'un objet reste un texte (testé).**
- [x] **D48** ★★ Copies au même nom quand plusieurs sont créées dans la même boucle (déjà dans A_FAIRE.md de Next). — **Corrigé le 04/12/2026 : un compteur donne un nom différent à chaque copie (testé).**
- [x] **D49** ★ « Grille aimantée » s'éteint à chaque réouverture de l'éditeur. — **Corrigé le 04/12/2026 : le choix est gardé.**
- [x] **D50** ★ « Effet Miroir / Inverser » retourne à chaque passage au lieu de choisir un côté. — **Corrigé le 04/12/2026 : réglage « Sens » (Inverser, Retourné, À l'endroit) ; testé.**
- [x] **D51** ★ « Garder une variable entre deux valeurs » n'agit qu'au passage du nœud (le nom laisse croire à une limite permanente). — *Corrigé le 04/12/2026 : la description (12 langues) le dit clairement et conseille de placer le nœud après chaque changement.*
- [x] **D52** ★ « Animer un décor » : case « Bouge dès le départ du jeu » décochée par défaut. — **Corrigé le 04/12/2026 : cochée par défaut.**
- [x] **D53** ★ Noms d'objets avec espaces ou accents : pas reconnus dans les formules. — *Corrigé le 04/12/2026 dans Next : « =Mon héros.x » et « =Étoile.x » marchent (un texte entre guillemets n'est pas touché).*

## E. Next : choses qui manquent ou difficiles à trouver

- [x] **D54** ★★★ Beaucoup d'objets 3D absents de la fenêtre Objet et de sa recherche (seulement dans RESSOURCES → onglet Objets) : Terrain, Rampe, Escalier, Eau, Point de passage, Caisse qui tombe, Ballon qui rebondit, Plateforme qui bouge, Ascenseur, Lampe, Torche, Projecteur, particules 3D, Voiture. — **Corrigé le 04/12/2026.**
- [x] **D55** ★★★ Le bouton d'ajout s'appelle « Objet », mais il ouvre aussi « Fichiers » et « Outils » (Créer une musique, Tableaux de données…) : un débutant qui cherche la musique ne pense pas à toucher « Objet ». — *Corrigé le 04/12/2026 : le bouton s'appelle « Ajouter » (12 langues) ; fiches d'aide à jour.*
- [ ] **D56** ★★ « Nouveau jeu » : pas de choix 2D / 3D (la Scène 1 est en 2D ; pour la 3D, il faut créer une scène 3D, la mettre en scène de départ, supprimer la Scène 1). — **REFUSÉ par l'utilisateur le 04/12/2026 (on garde ainsi).**
- [x] **D57** ★★ Hauteur de saut à deux endroits : en 2D dans « ⚙ Comportement de l'objet », en 3D dans l'Inspecteur (« Force du saut »). — FAIT le 04/12/2026 : Inspecteur 2D : ligne « Hauteur de saut » (même nom en 3D).
- [x] **D58** ★★ Aucun réglage pour relier un joystick à un héros précis (tous les héros « Joystick » suivent le premier). — **FAIT le 04/12/2026, comme dans le Yop2D actuel : Inspecteur du joystick → « Objet piloté » ; chaque héros suit son joystick, un héros sans joystick suit le premier joystick libre ; question « jeu à 2 joueurs avec 2 joysticks » (10 langues) ; testé.**
- [x] **D59** ★★ L'Inspecteur ne permet pas de donner une variable à un objet (valeur d'une carte, « paire » du memory…) ; le choix « Variable » ne liste que les variables du jeu. — **FAIT le 04/12/2026, comme dans le Yop2D actuel : Inspecteur → « Pour les nœuds (tag, parent) » → « VARIABLES DE L'OBJET » → « Ajouter une variable » (nom, 4 types, valeur de départ ; toucher une variable = modifier / supprimer) ; testé.**
- [x] **D60** ★★ Aucun moyen de créer des variables propres à une scène (« VALEURS DE CET EXEMPLAIRE » ne sert qu'aux projets importés de l'ancien Yop2D). — **FAIT le 04/12/2026, comme dans le Yop2D actuel : « Nouvelle variable » → « Du jeu » / « De cette scène » ; listées sous « De cette scène » dans le panneau de gauche et dans le choix « Variable » des nœuds ; fiches « prefab-valeurs » et « Variable du jeu, de la scène ou d'un objet ? » mises à jour ; testé.**
- [x] **D61** ★★ Colonnes des tableaux absentes du choix « Variable » de « Ajouter à Variable » (déjà dans A_FAIRE.md de Next). — **Corrigé le 04/12/2026 : groupe « Variables des objets (colonnes des tableaux…) » dans la liste (testé).**
- [x] **D62** ★★ On ne peut pas désactiver un nœud pour essayer sans lui (il faut le débrancher ou le supprimer). — FAIT le 04/12/2026 : bouton « Pause » de la fenêtre du nœud : le jeu saute ce nœud.
- [x] **D63** ★★ Couper un fil : glisser son bout dans le vide ouvre quand même « Et ensuite ? » ; pas de bouton « couper ». — **Corrigé le 04/12/2026 : tirer le fil hors de son entrée et le lâcher dans le vide le coupe (« Fil coupé ») ; testé.**
- [x] **D64** ★★ « VALEURS À INSÉRER » absente sur écran étroit (téléphone en portrait), sans rien à la place. — FAIT le 04/12/2026 : bouton « ＋ Valeurs » dans l'en-tête de la fenêtre.
- [ ] **D65** ★★ « Coller » n'apparaît qu'après une copie, « Copier » seulement dans la barre du mode Choisir : difficiles à trouver. — ANNULÉ le 04/12/2026 à la demande de l'utilisateur : « Copier » fait tout de suite la copie avec le bon nom, comme avant ; pas de bouton « Coller » à côté (Coller reste dans le mode « Choisir », pour une autre scène).
- [x] **D66** ★★ Aucun moyen de couper tous les sons d'un coup (volume général seulement dans les réglages du joueur des histoires). — **Corrigé le 04/12/2026 : nouveau nœud « Volume général » (0 = muet) ; testé.**
- [x] **D67** ★★ « Changer le comportement » ne peut pas changer les Commandes, ni passer à « Ascenseur » / « Physique réaliste ». — **Corrigé le 04/12/2026 : + Ascenseur, Physique réaliste et Commandes (joystick, boutons, aucune) ; testé.**
- [x] **D68** ★★ « Régler le monde physique » n'agit que sur « Physique réaliste » ; le héros de plateforme n'a aucun réglage de gravité. — **Corrigé le 04/12/2026 : la gravité vers le bas vaut aussi pour les héros et objets qui tombent (testé).**
- [x] **D69** ★★ La liste « # tag » ne montre que les tags déjà portés par un objet (impossible de choisir « # dessin » avant d'avoir un objet tagué « dessin »). — **Corrigé le 04/12/2026 : ligne « ＋ Écrire un tag… » (testé).**
- [x] **D70** ★★ Caméra 3D sans héros : les réglages « CAMÉRA DU HÉROS » ne font rien sans héros ; une ligne grise sous ces choix aiderait. — **Déjà fait dans Next le 03/12/2026 (message ambre « Cette scène n'a pas encore de héros… »).**
- [x] **D71** ★★ « Appliquer des données (unité, arme) » lit donnees.txt, que Next ne permet pas d'écrire. — **Corrigé le 04/12/2026 : le nœud lit aussi une ligne d'un tableau de données (testé).**
- [x] **D72** ★★ Inventaire : « Si dans l'inventaire » ne sait pas tester un objet détruit ou d'une autre scène ; un objet n'est ajouté qu'une fois (pas de quantité). — **En partie le 04/12/2026 : « Si dans l'inventaire » / « Retirer » marchent pour un objet détruit ou d'une autre scène (testé). Quantités : l'aide conseille une variable nombre.**
- [x] **D73** ★★ « Lier deux objets » : pas de détachement en jeu ; l'enfant ne suit pas la rotation. — **Corrigé le 04/12/2026 : l'objet lié tourne avec B, réglage « Détacher » (testé).**
- [x] **D74** ★ « Incliner » (piloter en penchant le téléphone) existe dans le code du jeu mais n'est pas proposé dans la fenêtre ⚙ (la case « Bille » existe, dans « Physique réaliste »). Oubli ou retiré exprès ? — **FAIT le 04/12/2026 : Commandes « Incliner » dans ⚙ (personnage de plateforme ou vu de dessus ; pencher ne fait pas sauter : un bouton de saut) ; fiche « pencher le téléphone » mise à jour ; testé.**
- [x] **D75** ★ « Traversable par dessous », « Emporte ce qui est posé dessus » : seulement avec « Sol / mur » ; « Peut grimper aux échelles » disparaît avec Commandes « Aucune ». — **FAIT le 04/12/2026 : « Traversable par dessous » aussi pour un ascenseur (« Emporte » : un ascenseur emporte déjà) ; « Peut grimper aux échelles » proposé avec Commandes « Aucune » (non au départ) : les nœuds font monter le héros, il reste accroché ; fiches mises à jour ; testé.**
- [x] **D76** ★ « Afficher un dialogue » n'écrit pas lettre par lettre (seul « Dire une phrase » le fait). — *Corrigé le 04/12/2026 : nouveau réglage « Lettre par lettre » (oui / non) dans Next.*
- [x] **D77** ★ Décors aquarelle tout prêts : dans le choix d'image de la fiche personnage, pas dans la liste de « Changer le décor ». — *Corrigé le 04/12/2026 : la liste d'images de tous les nœuds (dont « Changer le décor ») a la ligne « + Décors tout prêts, Bibliothèque, importer… », même dans un projet sans image.*
- [x] **D78** ★ « Déplacer vers… » : seulement images, sons, polices (pas animations, mouvements…). — FAIT le 04/12/2026 : « Déplacer vers… » range aussi animations, mouvements, parcours et corps dans des dossiers (étiquettes de assets_ludexa/rangement.json).
- [x] **D79** ★ Menu : même icône pour « Vérifier mon jeu » et « Journal ». — **Corrigé le 04/12/2026 : icône à part pour « Journal ».**
- [x] **D80** ★ « Créer un objet » / « Créer une copie de l'objet » : presque pareils (seule la ligne du modèle change). — FAIT le 04/12/2026 : « Créer une copie de l'objet » n'est plus proposé (même chose que « Créer un objet » ; les anciens projets le gardent) ; fiches et aide mises à jour.
- [x] **D81** ★ « Arrondir les angles… » : seulement pour les zones à plusieurs points. — FAIT le 04/12/2026 : « Arrondir les angles… » aussi pour une zone simple (elle devient une zone à plusieurs points, sans changer ce qu'elle fait).
- [x] **D82** ★ Son qui baisse avec la distance : seulement en 3D. Objet Vidéo absent des scènes 3D. — FAIT le 04/12/2026 : son autour d'un objet aussi en 2D (Inspecteur → Avancé, « S'entend jusqu'à (pixels) ») et « Écran vidéo » dans Ajouter → Effets d'une scène 3D.
- [x] **D83** ★ « Pinceau de décor » rangé dans Décors alors que c'est un outil (fenêtre). — FAIT le 04/12/2026 : « Pinceau de décor » rangé dans Outils.
- [x] **D84** ★ « Prévenir le joueur si son appareil a du mal » rangé dans « Qualité de l'image 3D » alors qu'il sert aussi en 2D. — FAIT le 04/12/2026 : « Prévenir le joueur si son appareil a du mal » dans « Cadence du jeu » (2D et 3D).
- [x] **D85** ★ Aucune épée ni arme dans la Bibliothèque 3D (exemple de « Accrocher à une main (3D) »). — FAIT le 04/12/2026 : Bibliothèque 3D : onglet « Armes » (épée, grande épée, 4 boucliers, KayKit CC0).
- [ ] **D86** ★★★ « Zoomer l'écran » : l'aide disait seulement « Grossit tout l'écran » ; rien n'indiquait qu'un Zoom plus petit que 100 fait voir plus large (dézoomer). Un utilisateur Discord (09/12/2026) a cherché deux heures comment éloigner la caméra qui suit sa voiture. — **Site FAIT le 09/12/2026** (description du nœud en 10 langues, question « Comment zoomer ou voir plus large pendant le jeu ? »). **RESTE dans Next** : la même phrase dans `donnees/yop2d/descriptions/<langue>.json` (12 langues), puis cocher.
- [ ] **D87** ★★ « Zoomer l'écran » : un Zoom négatif ou 0 (« -50 ») est remplacé par 100 sans rien dire (`_n_zoom_ecran` de moteur_jeu.gd), et tout nombre sous 30 reste à 30 : le débutant croit que le nœud ne marche pas. À faire dans Next : une ligne d'aide sous le réglage (« 100 = normal, 50 = deux fois plus large, minimum 30 ») ou un avertissement de « Vérifier mon jeu ».
