# Demandes des utilisateurs (Discord, testeurs)

Liste à relire facilement. Le détail technique est dans le `CLAUDE.md` du moteur (dépôt privé `yop2d-moteur`).
Mise à jour : 29/12/2026.

## YopNext (nouveau moteur) : demandes ouvertes
Demandes d'un testeur sur PC (Windows 10 et 11, connaît Construct), 29/12/2026. Très content : planche découpée, sol solide et joueur de plateforme en 1 minute.
Notées d'après les aides du site, sans lire le code : vérifier dans le dépôt privé `yopd` avant de construire.
- [ ] **Vue d'ensemble des animations d'un personnage** : voir au même endroit toutes les animations d'un même héros (marche, saut, repos…). Aujourd'hui : Assets → dossier Animations, une ligne par animation, rangées sous le nom du personnage. Et une vignette fixe par animation dans le bandeau « + Ajouter » → Image → « Animations ». PAS URGENT (décision de l'utilisateur) : l'outil existe, il pourra au pire être amélioré, en pensant au téléphone (peu de place). Noté dans `ANIMATION.md` du dépôt yopd.
- [ ] **Retouche / Pixel art sur PC : clic droit = gomme** (même testeur, 29/12/2026) : dessiner avec le clic gauche, effacer avec le clic droit, sans changer d'outil. Rien n'en parle dans les aides ; vérifier dans le code ce que fait le clic droit dans cet outil. Proposition : la gomme prend la taille du pinceau, et l'outil choisi ne change pas quand on relâche. Petit chantier (avis de Claude). Une fois fait : l'ajouter aux aides « Retouche » et « PC » (13 langues).
- [ ] **Outil tileset (décor 2D case par case)** : choisir une planche de carreaux (herbe, terre, mur…), la découper, puis peindre le décor au doigt ou à la souris (pinceau, rectangle, gomme), avec des carreaux solides. Aujourd'hui : la grille aimantée existe seulement en 3D (aide « Construire avec la grille (3D) »). À lui demander : jeu de plateforme ou vu de dessus ? Gros chantier : faire une maquette avant.

## Encore ouvert
- **Abandon d'Android 7 (décision du 05/11/2026)** : trop lent pour un moteur avec des effets, aucun testeur ne l'a. Côté moteur : `minSdk` 26 dans le même build que PostHog (consignes dans `Doc/STATISTIQUES_POSTHOG.md`, dépôt privé). Les joueurs sur Android 7 gardent leur version actuelle, sans nouvelles mises à jour. **Côté site, À FAIRE LE JOUR DE LA PUBLICATION** (pas avant, car la version Play actuelle accepte encore Android 7) : remplacer « Android 7+ » par « Android 8+ » dans l'accueil (`outils/accueil/<langue>.json`, 9 langues, et `generer_accueil.py`), les FAQ, `llms.txt` (relancer `generer_accueil.py`), la page testeurs, `CLAUDE.md` (« Faits à respecter ») ; et, à la main par l'utilisateur : fiche Google Play et page itch.io. Publier la mise à jour avec un **déploiement progressif** (20 à 50 % des joueurs puis 100 %) et regarder *Android vitals* de la console.
- **Plateaux hexagonaux ou en isométrique** avec un ancrage « pieds » (un objet qui dépasse de sa case) : idée Discord récente.
- **Gyroscope** : contrôler un personnage en inclinant l'appareil : idée Discord récente.
- **AdMob** (publicité dans les jeux exportés) : pas avant l'AAB des jeux. Le site dit « jamais de pub » pour Yop2D lui-même : décider de la formulation avant d'en parler.
- **« Mode Studio »** vu sur Max2D : **à clarifier**. On ne sait pas ce que c'est (rien dans les sources publiques, la documentation de Max2D n'a pas pu être lue). Question à poser à l'utilisateur Discord : « C'est quoi exactement, et que peux-tu y faire que tu ne peux pas faire dans Yop2D ? » (idéalement avec une capture). Ne rien construire avant sa réponse.
- **Jeu de combat (type Street Fighter), à deux personnages** : demandé par plusieurs utilisateurs ; **un sondage Discord est prévu avant de décider**. Faisable aujourd'hui en version simple (boutons à l'écran, zone de coup créée à la main, vie, arrêt sur image). Ce qui manque : 1) une zone de contact **par image d'animation** (une zone qui frappe, rouge, et une zone qui encaisse, bleue ; la zone de contact d'un objet est aujourd'hui fixe et aucun nœud ne peut la modifier) ; 2) un événement « quand une zone qui frappe touche une zone qui encaisse », qui ne part qu'une fois par coup ; 3) un nœud « état du combattant » (garde, étourdi, en l'air, mort) ; 4) des séquences de touches pour les coups spéciaux ; 5) une caméra qui cadre les deux combattants. Trois niveaux proposés : **léger** = un nœud « Frapper » qui crée une zone de coup invisible devant le combattant (petit chantier, sans fenêtre) ; **moyen** = fenêtre « zones de coup par image » dans l'éditeur d'animations, rectangles seulement (chantier moyen, comparable à l'éditeur de mouvement) ; **complet** = contours à plusieurs points, plusieurs zones par image, états, enchaînements. Maquette de la fenêtre : montrée et aimée (aucun code). Personnages possibles : pack en ligne « duelyst » (héros animés : repos, marche, attaque, touché, mort) et les packs 3D rendus en 2D.
- **« Vérifier mon jeu » : repérer une zone sans nœud de contact.** Exemple vu le 05/11/2026 : un débutant a posé deux zones « but » et deux textes de score, mais aucun nœud ne les utilise ; la balle sort de l'écran et le jeu s'arrête, sans aucun message. Règle proposée (conseil, pas erreur) : un objet de type zone (ou dont le nom commence par « Arco », « But », « Goal »…) qu'aucun nœud ne cite = « Cette zone ne sert à rien : relie-la à un événement de contact ». Autre piège du même débutant : « Maintenu sur objet » sur un bouton (le nœud part 60 fois par seconde) → conseil « Pour un bouton, préfère « Au clic sur un objet » ».
- **Aide aux débutants : montrer la logique avec des post-it et des cadres.** Un projet corrigé (pong avec buts, robot et scores) a été préparé avec des cadres et post-it. **Modèle « Pong » (jeu de raquette)** à ajouter côté moteur : base prête dans `tests/pong-modele.zip` (une scène « Game », noms en anglais : Ball, Player, Bot, WallLeft, WallRight, GoalPlayer, GoalBot, ScorePlayer, ScoreBot ; 37 nœuds ; 14 cadres et post-it EN ANGLAIS dans le Blueprint, dont un « Before you press Play : check the objects »). À faire pour en faire un vrai modèle : passer les textes des cadres en 9 langues (repères `{{t:cle}}`), vignette, catégorie « Règles du jeu » ; l'image de la balle est `Kenney/Tuiles/saw.png` (CC0 : joindre la licence) ; non testé sur tablette. Tutoriel « Pong » du site (guide en 9 langues, lié au guide « casse-briques ») à écrire une fois le modèle validé.
- **Notes dans la scène (pas seulement dans le Blueprint)** : idée retenue = une **zone invisible avec du texte**, jaune dans l'éditeur, jamais dessinée en jeu (le moteur saute déjà les zones rectangulaires : VueJeu ~1519). Petit chantier sans toucher aux fichiers protégés : 1) l'éditeur (CanvasEditeur) dessine la zone en jaune avec son texte ; 2) champ « Texte de la note » dans l'Inspecteur d'une zone (fenêtre de texte existante) ; 3) entrée « Note » dans « Ajouter un objet » : zone SANS physique, repérée par un tag « note » ; 4) « Vérifier mon jeu » ignore ces zones ; 5) la mettre derrière les objets et verrouillée (sinon elle gêne la sélection). Exemple d'usage : à côté de la balle, « N'oublie pas de donner le bon comportement à ton objet ». Plus simple en attendant : objets texte posés hors de la zone du jeu (limites : invisibles seulement si la caméra ne défile pas, et le débutant doit défiler pour les voir).

- **Statistiques : remplacer Aptabase (quota gratuit dépassé dès le 5 du mois).** Constat : l'offre gratuite d'Aptabase annonce 20 000 événements par mois (10 $/mois pour 200 000) ; les anciennes versions du moteur, très bavardes, continuent d'envoyer tant qu'elles ne sont pas mises à jour. Les plantages sont déjà vus par Google Play (Android vitals) : les statistiques ne servent qu'à mesurer l'usage (ouvertures, guides terminés, exports).
  **Piste gratuite retenue : PostHog Cloud UE** (1 million d'événements gratuits par mois ; données à Francfort ; sur le cloud UE l'adresse IP n'est pas conservée par défaut pour un nouveau projet, réglage « Discard client IP data »). Pas de SDK : un simple envoi HTTP depuis `Statistiques.java` du moteur.
  **Cahier des charges pour l'autre session (à vérifier dans la documentation de PostHog avant de construire ; le site posthog.com n'est pas accessible depuis la session du site) :**
  1) créer un projet PostHog **région UE** et prendre sa clé publique (clé d'envoi, sans danger dans l'appli) ;
  2) remplacer l'envoi vers Aptabase par un POST JSON vers l'adresse de capture de PostHog (la documentation indique `https://us.i.posthog.com/i/v0/e/` pour les États-Unis : prendre l'adresse équivalente UE) avec `api_key`, `event`, `distinct_id` et `properties` ;
  3) **événements anonymes** : `$process_person_profile` = `false` dans `properties` (jusqu'à 4 fois moins cher qu'un événement identifié) ; `distinct_id` = un identifiant au hasard **tiré à chaque ouverture de l'appli et jamais enregistré** (comme aujourd'hui : rien de personnel, pas de suivi du retour des joueurs) ;
  4) garder les mêmes événements, la même case de désactivation (⚙ Réglages de Yop2D) et les mêmes limites par ouverture (`MAXIMUM_PAR_OUVERTURE`) ; ne jamais envoyer de contenu de projet ;
  5) les versions déjà installées continuent d'envoyer à Aptabase (sans effet) : seules les nouvelles versions utilisent PostHog ;
  6) vérifier dans les réglages du projet PostHog : « Discard client IP data » activé, pas de cookies, pas de rejeu de session.
  **Côté site (À FAIRE seulement quand la version du moteur est publiée, pour ne pas dire une chose fausse avant)** : `confidentialite.html` (fr et en, lignes qui citent Aptabase) : « Les statistiques sont reçues par PostHog, hébergé en Europe (Francfort). Le pays est estimé à partir de la connexion, sans conserver d'adresse IP. » ; `CLAUDE.md` ; vérifier le formulaire « Sécurité des données » de Google Play (rien ne change : toujours anonyme, aucun identifiant d'appareil).
  Autres options regardées : Umami Cloud (100 000 événements gratuits, mais pensé pour le web, accès à l'API à vérifier), Firebase Analytics (gratuit mais SDK de Google et identifiants d'appareil : déconseillé), Aptabase auto-hébergé (demande un serveur).

- **FAIT DANS LE MOTEUR (pas encore publié) : rendre visible qu'on peut changer les animations d'un personnage** (05/11/2026, l'utilisateur a découvert lui-même la fonction ; choix après maquette : crayon devant + ligne en bouton avec flèche à droite + phrase bleue « Touche une ligne… », voir `Doc/ANIMATIONS_LIGNES_TOUCHABLES.md` du dépôt privé) : dans ⚙ Comportement → « Animations jouées toutes seules », chaque ligne (repos, marche, saut… ou haut / bas / gauche / droite en vue de dessus) se TOUCHE pour choisir une autre animation dans une liste à vignettes (`FenetreComportement.ajouterListeAnimations` / `choisirAnimation`, choix gardé dans `ObjetBase.animationsComportement`). Mais rien n'indique que la ligne est touchable : seule une petite note (`comp_anims_aide`) le dit. **Idée de l'utilisateur** : une petite **icône devant le nom de chaque ligne** qui représente le changement (crayon, flèches qui s'échangent, ou chevron ▸ de liste), icône Material Symbols comme les autres du moteur. Pistes : icône sur chaque ligne ; ligne légèrement encadrée comme un bouton ; texte d'aide plus visible (« Touche une ligne pour choisir une autre animation »). Aussi : une phrase (avec capture) dans le guide « comportements » du site, en 9 langues, à la sortie. Règle du moteur : maquette ou description AVANT de construire (idée visuelle).

- **Voix personnalisée d'un personnage (jeux de dialogue)** (07/11/2026, utilisateur Discord, réponse déjà donnée : « prochainement, solution 1 ; solution 2 si plusieurs demandes ») : aujourd'hui la voix d'une fiche Personnage = seulement 5 bips (aucune, doux, aigu, grave, robot ; `Bip.jouer`, `Histoire.bip`) ; un fichier son par phrase est déjà possible avec le réglage « son » de « Dire une phrase » (Plus d'options). **Solution 1 (prévue, petit chantier, 3 fichiers du moteur)** : une pastille « Ma voix (un fichier son) » dans la fiche Personnage (`FenetresHistoire`, `HistoireDonnees.Personnage`), jouée à la place des bips (en répétition sur les lettres ou une fois au début de la phrase) ; le « son » d'une phrase reste prioritaire. Anciens projets inchangés. Idée visuelle : maquette avant de construire ; build de test, pas dans la 1.0.1254. **Solution 2 (seulement si plusieurs demandes)** : doublage complet (un fichier par phrase choisi automatiquement, synchronisé avec le texte). À la sortie : phrase dans le guide « histoire-choix » (9 langues) et l'accueil.

## Testeur espagnol (jeux au tour par tour)
Pas encore fait :
- les hexagones ;
- une hauteur qui bloque le déplacement ;
- la peinture des hauteurs dans l'éditeur de tuiles ;
- les menus d'action et les armées en prefabs ;
- la campagne ;
- le tour simultané.

Déjà fait :
- une logique qui marche dans toutes les scènes (nœuds globaux) ;
- portées libres : portée minimale, cavalier, anneau, croix, saut ;
- nœud « Choisir une cible » ;
- statistiques personnalisées et calcul de dégâts libre ;
- kit tactique : fichier de règles, états (poison…), effets de zone, expérience, IA, brouillard de guerre, couleurs d'équipe ;
- nœuds de sélection d'unité, chemins qui restent dans la zone, joystick qui va jusqu'au bord, groupe « L'objet choisi (unité) » dans le panneau des valeurs ;
- fenêtres coupées par les boutons d'Android : réglé (« Ya se arregló el problema »).

## Autres demandes, déjà réalisées
- **YopD : mode « Pixel art » dans l'outil Retouche** (demande du 26/12/2026) : FAIT, essais 267 à 273, en ligne dans l'aide « Retouche » : dessin neuf 16 / 32 / 64, grille, miroir, pixels nets, panneau « Images » pour animer (image d'avant en transparence), palettes à importer, Outils → « Pixel art... ». Idées notées, rien de décidé : ligne / rectangle / rond, remplacer une couleur, calques.
- **Miroir de l'image du héros** (05/11/2026, utilisateur Discord : le garçon du pack « cartoon » marchait à l'envers) : réglage « Son image regarde : à gauche / à droite » dans ⚙ Comportement (Plateforme et Vue de dessus), ajouté dans le moteur (`Doc/MIROIR_IMAGE_HEROS.md`, dépôt privé), **pas encore publié** (build de test à faire, puis prochaine mise à jour). Les packs ne sont pas modifiés. À la sortie : phrase dans le guide « comportements » (9 langues) et, peut-être, une ligne dans la FAQ. Idée pour plus tard : un indice « regarde à gauche » dans le pack pour régler le champ tout seul.
- Russe : langue des jeux exportés et retour à l'écran titre.
- Personnaliser les boutons « Nouvelle partie ».
- Nœud « Bouton retour pressé ».
- Sauvegarde et chargement de variables.
- Ranger les fichiers en dossiers.
- Grille aimantée, joystick qui sort du cercle, recherche de chemin.
- Icône du jeu exporté.
- Formules fps et delta.
- Vitesse d'apparition des personnages.
- Transparence de la boîte de dialogue.
- Bug d'export à 0 Ko.
- Musique qui ne bouclait pas.
- Changer de scène depuis le Blueprint.
- Langues de l'interface (demande du développeur de Star2D).

## Exemples du site à publier avec la sortie
- Bounce, Flock, Crystal breaker : `moteur_min` provisoire **1235** dans `outils/exemples/source.json` (mettre le build de sortie). Images de Flock : autorisées.


## Session du 06-07/11/2026 : exemple « Lanterne » et pistes (à ne pas perdre)
- **Exemple « Lanterne »** (vieux robot dans une caverne, jeu de démonstration pour des vidéos) : fabriqué avec l'utilisateur (scripts dans `outils/lanterne/` du dépôt privé du moteur). À PUBLIER plus tard comme exemple du site (zip à demander à l'utilisateur, `moteur_min` = build de sortie contenant : physique pilotée, nœud Flou, propriété vitesseMarche, œil des dossiers) ; images générées par l'utilisateur avec une IA (droits à vérifier avant de les mettre en ligne).
- **Idées demandées** : nœud ou réglage pour la vitesse selon une variable (la propriété `vitesseMarche` existe) ; vraies voix de Robi en ANGLAIS ; sons d'ambiance (gouttes, chaînes) et musique sombre ; carte du parcours en prefab ; la loupe et la carte (boutons du HUD) ; prefab « fenêtre d'alerte » (fond + titre + clic) réutilisable.
- **Doc à écrire à la prochaine sortie** : guide « Flou et profondeur » (nœud Flou, plans à vitesses différentes, objets de premier plan), guide « Personnage sur des pentes » (physique pilotée, animations downhill / uphill, astuces pour cacher le contact), guide « HUD et fenêtres » (visées par nom, pause, mouvements), l'œil des dossiers.
- **URGENT : plantages signalés par Google Play (07/11/2026)** : message de Google « trop de plantages, Yop2D sera moins visible ». Traiter dans une conversation à part (Play Console → Android vitals → plantages et ANR : lire les piles d'erreurs, comparer avec les correctifs déjà faits dans la branche `mise-a-jour-1-0` du moteur, publier vite une version corrigée avec déploiement progressif).

## Idées de Claude : ce qui manque à Yop2D (07/11/2026, analyse du code du moteur, branche main)
Question de l'utilisateur : « que manque-t-il à un moteur 2D que je n'aurais pas pensé ? ». Réponse après lecture du moteur. **ATTENTION : la 1re lecture portait sur le `main` du moteur, qui est VIEUX (27/09) ; la branche à jour est `mise-a-jour-1-0`. Les manques ci-dessous ont été revérifiés sur cette branche.** L'animation par squelette existe déjà (« Atelier personnage », voir le guide `atelier-personnage`) ; l'aide des nœuds du site est à jour (236). La 3D (comme Star2D) a été jugée **non prioritaire** : Yop2D reste 2D, avec la vue isométrique pour le relief.

**Déjà fait (ne pas refaire)** : lumières et ombres 2D (Source de lumière, Ombre sous l'objet, Obscurité, Cycle jour et nuit, Halo), succès (seulement pour les histoires), journal de débogage + « Vérifier mon jeu », sauvegardes (variables et état), vibration, pause / ralenti, caméra, physique complète, tour par tour, grilles, brouillard de guerre, IA, recherche de chemin.

**Absent du moteur, par ordre de priorité proposé** :
1. **Export AAB** pour les jeux des utilisateurs (`ExportateurAPK.java` ne fabrique et ne signe que des APK : impossible de publier sur Google Play).
2. **Capteurs du téléphone** (pencher, secouer : aucun usage de l'accéléromètre ni du gyroscope). Petit chantier, très visible : jeux d'équilibre, de course, labyrinthes.
3. **Manette de jeu** (boutons et sticks : seuls le toucher et la souris sont lus dans `VueJeu.java`).
4. **Partage d'un projet en un bouton** (message, lien) + galerie communautaire de jeux et prefabs (chaque jeu partagé fait connaître le moteur).
5. **Export web (HTML5)** : FAIT à partir de la version 1300 (15/11/2026) : bouton de l'APK → « Jeu web (HTML) », un seul fichier .html ; guide « jeu-web » (10 langues). À vérifier : sons sur iPhone.
6. **Débogage en temps réel** : allumer les nœuds en cours d'exécution, valeurs des variables en direct.
7. Plus tard : pubs et achats **au choix** dans les jeux des utilisateurs (Yop2D lui-même reste sans pub), classements en ligne, import Tiled / Aseprite, multijoueur (très demandé mais très difficile).

Prochaine étape proposée : commencer par les capteurs (le plus petit pour l'effet obtenu), puis l'AAB.

## Avis : formats standards conseillés par des développeurs (16/11/2026)
L'utilisateur a discuté avec des développeurs (conseil : « ne pas réinventer la roue, adapter »). Ils citaient Spine, DragonBones, Tiled et Box2D. Avis de Claude, à garder en tête : **les utilisateurs de Yop2D créent sur tablette ou téléphone, ces 4 outils sont faits pour ordinateur**. Adapter = surtout **lire les fichiers que les gens ont déjà**, pas remplacer ce que Yop2D fait bien au doigt.

| Outil | Avis | Pourquoi |
|---|---|---|
| **Tiled** (niveaux en cases, .tmx / .json) | ✅ À faire en premier | Gratuit, open source, format simple (grille de numéros). Des milliers de décors gratuits (itch.io, OpenGameArt) sont livrés avec des niveaux Tiled. S'ajoute à l'éditeur de tuiles de Yop2D, ne le remplace pas. Chantier raisonnable : cases, zones de contact, points d'apparition (Tiled gère aussi l'isométrique). Rejoint « import Tiled / Aseprite » (point 7 ci-dessus), à remonter dans les priorités. |
| **Box2D** (physique d'Angry Birds) | ✅ DÉJÀ FAIT | Vérifié dans le code du moteur le 16/11/2026 : Yop2D utilise DÉJÀ Box2D (JBox2D 2.2.1.1 dans `app/build.gradle`, `PhysiqueReelle.java`) et le jeu web utilise planck.js (Box2D en JavaScript, MIT). Rien à faire. |
| **Spine** (animation par squelette) | ❌ Non | Payant (≈ 70 € à 300 €+), licence qui exige que le créateur ait acheté Spine, ordinateur seulement. L'**Atelier personnage** fait déjà un squelette depuis une seule image, sur tablette (avantage cité face à GDevelop dans llms.txt). |
| **DragonBones** (concurrent gratuit de Spine) | ❌ Non | Presque plus mis à jour depuis des années, ordinateur seulement, doublon de l'Atelier personnage. |

## Réflexion : « refaire un Yop2D » pour PC, Android et le reste (16/11/2026)
Idée de l'utilisateur : refaire Yop2D (« nouveau Yop2D ») en rassemblant des outils existants à licence libre, pour un outil débutant utilisable sur PC, Android et ailleurs, en gardant les **nœuds et connexions** (le cœur de Yop2D, que l'utilisateur aime beaucoup). Il avait pensé à partir de Godot, avec la peur que « le projet ne soit jamais entièrement à lui », et parce que c'est très gros.

**Avis de Claude :**
- **Godot** : licence MIT = on peut le modifier, fermer le code, le renommer, le vendre ; seule obligation : le citer dans les crédits (ex. Pixelorama). Le projet SERAIT à l'utilisateur. Vrai problème : la taille (C++, millions de lignes), tout Yop2D à refaire (nœuds, Atelier personnage, modèles, exemples). Déconseillé.
- **Tout recommencer à zéro** : déconseillé (des mois sans nouveauté pour les utilisateurs ; beaucoup de projets meurent ainsi). Améliorer morceau par morceau, comme une maison qu'on ne démolit pas pour changer la cuisine.
- Piste proposée d'abord : **libGDX** (Apache 2.0, Java, Android + PC + web, contient Box2D, lecture Tiled et Spine).

**Ce que montre le code du moteur (lu le 16/11/2026, branche `claude/engine-html-export-compat-wzk0ms`, la plus récente) :**
- 316 fichiers Java, environ 95 000 lignes ; environ 40 000 lignes = fenêtres et écrans de l'éditeur (Android).
- **Le lecteur de jeux existe DÉJÀ en version web** : `yop2d.js` (copie de VueJeu, MoteurLogique, Evaluateur, physique…) + planck.js. Il lit les mêmes fichiers que l'APK, TOUS les nœuds du catalogue sont pris en charge, les 64 modèles + 32 exemples tournent dans Chromium sans erreur. Donc **les JEUX tournent déjà sur PC, Android, iPhone** (navigateur).
- Box2D est déjà là (voir plus haut). Les projets sont des zip + JSON : un format simple, facile à relire ailleurs.
- **Ce qui reste Android seulement, c'est l'ÉDITEUR** (là où l'on crée le jeu).

**Conclusion révisée :** le « nouveau Yop2D » est déjà à moitié fait (le lecteur de jeux est multiplateforme). Passer à libGDX ou Godot n'apporterait presque rien pour les jeux. La vraie question est : **comment avoir l'éditeur sur PC ?** Pistes, de la plus simple à la plus lourde :
1. Faire tourner l'éditeur Android sur PC tel quel (Google Play Jeux sur PC, émulateurs, ChromeOS) : à tester, aucun code.
2. Un éditeur web progressif : commencer par un **éditeur de nœuds dans le navigateur** qui ouvre un projet zip, réutilise `yop2d.js` pour « Jouer », puis ajouter les autres écrans un par un. Le Yop2D Android continue pendant ce temps.
3. Réécrire tout l'éditeur avec libGDX (Java, Android + PC) : gros chantier, seulement si la piste 2 ne convient pas.
Décision à prendre par l'utilisateur. Rien n'est commencé.

**Essai fait le 16/11/2026 : les jeux de Yop2D tournent sur PC avec le MÊME code.** Au lieu de libGDX, Claude a écrit une petite « couche PC » qui fournit sur ordinateur les outils d'Android que le moteur appelle (dessin, images, texte, toucher, minuteries, fenêtre, réglages enregistrés). Le moteur n'est PAS modifié. Les **32 exemples du site** (Bounce, histoires, Nexus UI, tactique, tower defense, filtres, iso…) se lancent sans erreur dans une fenêtre PC, à environ 60 images par seconde. Code : branche `essai-pc` du dépôt du moteur, dossier `pc/` (mode d'emploi `pc/LISEZMOI.md`). Manque encore : le son, le dessin des fenêtres faites avec les widgets d'Android (boutons, listes, textes de l'interface) donc **l'éditeur**, et un programme à installer (.exe). Prochaine étape proposée : dessiner ces widgets pour ouvrir l'éditeur sur PC.

## Organisation et kits payants (décision de l'utilisateur, 28/11/2026)
- **Yop2D actuel** (Google Play) : corrections de bugs seulement. **Yop2D Next** (dépôt privé `zinzin66/yop2d-next`, 2D + 3D) :
  l'obligatoire d'abord (statistiques PostHog et garde-fous « appareil pas assez puissant » en premier), puis les petits plus.
  Détails : `PLAN.md` et `GARDE_FOUS.md` de Next. Estimation (pas une promesse) : version stable vers mi-février / mars 2027.
- Le jour où Next remplace l'appli sur Google Play : le site passe de « moteur 2D » à « 2D et 3D » (accueil 10 langues, comparatif,
  FAQ, llms.txt, llms-full.txt), configuration conseillée pour la 3D écrite clairement, page confidentialité (nouveaux signaux).
- **Kits payants** pour couvrir les frais (objectif ~100 € par mois) : des JEUX COMPLETS prêts à transformer (pas des coquilles vides :
  les modèles gratuits jouent déjà ce rôle). Contenu : projet zip, jeu fini (niveaux, écran titre, pause, sons, score), noms clairs,
  nœuds rangés, fiche « comment le transformer », images CC0 seulement.
  - Premiers kits proposés : plateforme (10 niveaux, boss), tower defense, visual novel court, donjon en vue isométrique ;
    puis 1 ou 2 kits 3D, mis en vente LE JOUR de la sortie de Next (jamais avant : l'acheteur ne pourrait pas les ouvrir).
  - Vente sur **itch.io** (prix libre, minimum 2-3 €). **Rien de payant ni aucun lien vers la vente dans l'application**
    (règle Google Play : achat dans l'appli = système de paiement de Google obligatoire).
  - Règles : tout ce qui sert à APPRENDRE reste gratuit (guides, modèles, exemples, packs actuels) ; écrire que les projets sont
    fabriqués avec l'aide d'une IA et vérifiés par l'utilisateur ; jamais d'images Breezy, Rachel Chen, Potat0Master.
  - Variante possible : kit payant à sa sortie, gratuit quelques mois plus tard.
  - Next ouvre déjà les 32 exemples actuels : un kit 2D fait maintenant marchera aussi dans Next. Préparer 1 ou 2 kits avant la sortie.
  - À faire aussi sans attendre (rien à coder) : page de dons (Ko-fi ou « soutenir » sur itch.io).

## À faire dans Yop2D Next (plus tard)
Liste des chantiers notés pour Next (le dépôt de Next n'est pas ouvert depuis les sessions du site : à recopier dans son `SUITE.md`).
- **Grille de tuiles isométrique (et hexagonale) dans l'éditeur de tuiles** (noté le 28/11/2026). Dans le moteur actuel, le nœud
  « Forme de la grille » (carrée / hexagones / isométrique, 12/11/2026, `FormeGrille.java`) range bien la grille en losanges ou en
  hexagones pour les chemins, les cases accessibles, le brouillard, les attaques, colonne / ligne touchée. MAIS l'éditeur de tuiles
  peint toujours en CARRÉS : pour un décor iso il faut poser les images une par une (exemples Dungeon walk, Crypt key, Ruins maze).
  À faire dans Next : 1) un éditeur de tuiles qui peint directement en losanges (iso 2:1, comme le pack « ruines » : case 128 x 64)
  et en hexagones ; 2) l'« ancrage aux pieds » (un objet ou un mur plus haut que sa case dépasse vers le haut, ordre d'affichage selon
  la position) ; 3) un MODÈLE « grille isométrique » pour débutants (il n'en existe aucun aujourd'hui) puis un guide sur le site.
  Projet de test du moteur actuel : `tests/grilles_test.zip` (pion, 2 murs, boutons Carrée / Hexagones / Isométrique ; demande une
  version de test du 15/11/2026 ou plus récente, pas la 1.0.1254 de Google Play). Pas encore testé sur tablette.
  Lien avec les kits payants : le kit « donjon en vue isométrique » profiterait directement de cet éditeur.
