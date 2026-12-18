# Vidéo « course de voitures » de YopD (note du 17/12/2026)

But (demande de l'utilisateur) : une vidéo qui fait dire « ouf ! c'est un super moteur no code », à partir du circuit
de voitures de course qui a servi à tester Urho3D. Rien n'est encore construit : cette note garde les idées, ce qui
existe déjà dans YopD, ce qui manque, et l'ordre de travail proposé.

## 1. L'idée principale
Le « ouf » ne vient pas seulement de la beauté : il vient de **beau + fluide + fait sans code sur une tablette**.
- La lumière compte plus que le nombre de triangles.
- Une vidéo qui saccade tue l'effet : rester léger.
- La vidéo doit MONTRER l'éditeur (pose de la piste, nœuds, bouton ▶), sinon on croit voir un jeu ordinaire.
- Rester honnête : montrer aussi le jeu sur un téléphone ordinaire (but de YopD : les appareils d'entrée de gamme).

## 2. Ce qui existe déjà (vérifié dans le dépôt `zinzin66/yopd`, branche `yopd`, le 17/12/2026)
- Démo `Source/Samples/57_GrandPrixTest/` : la scène « Grand Prix du village » de Next (Kenney Starter Kit Racing
  + packs Quaternius, CC0), 192 292 triangles, 4 voitures sur un chemin, ombres. MESURÉ (CLAUDE.md de yopd) :
  Urho3D 180 à 251 images/s sur le Galaxy A25, 133 à 243 sur la tablette ; Godot nu 47 à 80 ; Yop2D Next 40 à 46.
  Avec collisions (démo 59) : Urho3D environ 3 fois plus rapide que Godot. C'est notre meilleur argument.
- Dans l'éditeur YopD (`Source/Samples/58_Yop2DMaquette/`) :
  - objet tout prêt « Voiture » (`voiture3d`, conduite au joystick, vitesse 9) ;
  - nœud « Suivre le parcours » (`suivre_parcours`) pour les voitures rivales ;
  - effets 3D qui durent : feu, fumée, étincelles, pluie, neige, poussière, magie ;
  - « Réglages de la scène » : couleur du ciel, brouillard (léger / moyen / épais), soleil (direction, force),
    lumière générale, caméra (derrière / yeux / dessus, objet suivi), qualité 3D (ombres 1024 ou 2048) ;
  - filtres d'écran : 32 filtres du Yop2D actuel + « Lueur » (Bloom d'Urho3D) ; « Bords assombris » ; « Teinte » ;
  - « Vitesse du jeu (ralenti) », « Vibration », « Zoomer l'écran » ;
  - modèles 3D importés en .glb (`LireGlb`, avec animations).

## 3. Ce qui manque pour un rendu « ouf » (à construire dans YopD, par ordre d'importance)
- ★★★ **Matériaux réalistes.** `LireGlb` ne lit que la COULEUR et l'IMAGE de base d'un modèle. Il ignore le relief fin
  (normal map), le métal / la rugosité (reflets de la carrosserie), la lumière propre (phares, feux arrière) et
  l'ombre des recoins (occlusion). Un modèle réaliste a donc l'air PLAT aujourd'hui. Urho3D sait pourtant les dessiner
  (techniques PBR dans `bin/CoreData/Techniques/PBR/`, rendu `PBRDeferred`). C'est LE chantier qui change tout.
- ★★★ **Vrai ciel** (image de ciel tout autour, avec reflets sur les voitures) : Urho3D a `DiffSkybox` ; YopD n'a
  qu'une couleur de ciel.
- ★★ **Image plus propre** : anti-crénelage (bords sans escaliers, `PostProcess/FXAA3.xml`), lumière HDR + Tonemap,
  Bloom HDR (fichiers déjà dans `bin/Data/PostProcess/`, pas encore proposés dans YopD).
- ★★ **Son du moteur qui monte avec la vitesse** (Urho3D : changer la fréquence du son ; rien dans YopD).
- ★★ **Traces de pneus** sur la route (`DecalSet` d'Urho3D ; rien dans YopD).
- ★ **Vraie physique de voiture** (suspensions, dérapages) : démo `19_VehicleDemo` d'Urho3D ; la « Voiture » de YopD
  est un objet poussé au joystick.
- ★ **Caméra de cinéma** pour la vidéo : plans fixes au bord de la piste, caméra basse qui suit, ralenti au virage.

## 4. Modèles 3D : règles et sources
Règles :
- Modèles « faits pour les jeux » : environ 20 000 à 50 000 triangles par voiture, images de 1024 ou 2048 pixels.
  Garder un œil sur le total de la scène (Next plantait à 344 000 triangles sur le Galaxy A25 ; Urho3D tient
  192 000 à plus de 180 images/s : MESURER avant de grossir).
- **Aucune vraie marque** (Ferrari, Porsche…, logos) : voitures inventées seulement.
- Licences (17/12/2026, question de l'utilisateur : « c'est seulement pour une vidéo, peut-on sortir du CC0 ? ») : OUI, la
  vidéo ouvre plus de choix, car on ne redistribue pas les fichiers, on les montre :
  - OK : CC0 ; CC-BY (citer l'auteur, le titre et la licence dans la description YouTube) ; modèle ACHETÉ avec une licence
    « Standard » (Sketchfab Store, CGTrader… : usage commercial permis, lire quand même la licence).
  - À ÉVITER : CC-BY-NC (« pas d'usage commercial » : une vidéo qui fait la promotion de YopD sur une chaîne peut être vue
    comme commerciale), CC-BY-ND (« pas de modification » : convertir en .glb, alléger, changer une couleur = modifier),
    CC-BY-SA (le partage à l'identique pourrait s'appliquer à la vidéo : flou), licence « Editorial » (actualités seulement),
    « usage personnel seulement », modèle sans licence écrite, modèles « extraits » d'un jeu du commerce.
  - Les licences ne protègent PAS contre les marques : une Ferrari CC-BY reste une Ferrari.
  - ATTENTION : ces modèles ne vont JAMAIS dans un dépôt public ni dans les projets en ligne `yopd/` (ce serait les
    redistribuer). Ils restent chez l'utilisateur ; le projet de la vidéo est gardé à part (dépôt privé ou tablette).
  - Rester honnête : le moteur montré est bien celui des utilisateurs (ils peuvent importer leurs propres .glb) ; écrire
    dans la description que les modèles 3D viennent d'artistes (liste et licences).
  - RÈGLE DE L'UTILISATEUR (17/12/2026) : dès qu'un modèle (ou une texture, un son, une musique) n'est PAS en CC0, Claude
    DONNE à l'utilisateur un FICHIER COMPLET, prêt à coller dans la description de la vidéo (pour chaque élément : titre,
    auteur, lien de la page, licence avec son lien, « modifié » si on l'a allégé / converti / recoloré). Tenir la liste
    au fur et à mesure dans la section « Crédits » plus bas, pour que le fichier soit juste le jour de la vidéo.
- Format .glb (seul format accepté par YopD).

Sources repérées :
- **Poly Haven** (polyhaven.com) : décors, rochers, arbres, ciels HDRI réalistes, CC0. Vérifié le 17/12 (522 modèles) :
  PAS de voiture de course, mais des bords de piste : murets de béton (`concrete_road_barrier`, `_02`), grillage
  (`modular_chainlink_fence`), lampadaires (`street_lamp_01`, `_02`), vieux pneu (`old_tyre`), voiture bâchée
  (`covered_car`, décor de stand) ; 228 ciels « lever / coucher de soleil ». Les fichiers se téléchargent depuis
  `dl.polyhaven.org` (pas encore autorisé : à ajouter au moment de télécharger).
- **ambientCG** (ambientcg.com) : textures réalistes (route, herbe, béton, terre), CC0.
- **Sketchfab** (filtre de licence CC0 / CC-BY) : voitures réalistes. Candidat : « Free Concept Car 004 » de
  Unity Fan, annoncé CC0 (à vérifier sur la page).
- **Khronos glTF Sample Assets** (GitHub, accessible depuis une session) : « CarConcept » = la même voiture
  nettoyée et optimisée par Eric Chadwick, très belle, MAIS en CC-BY 4.0 avec des logos Khronos à retirer ;
  « ToyCar » (CC0) = petite voiture jouet, pas une voiture de course. Bon modèle de TEST pour les matériaux réalistes.
- **Kenney** (Starter Kit Racing, Car Kit) et **Quaternius** : déjà utilisés, style « dessin animé », CC0.
- Boutique Godot (`ASSETS_GODOT.md` de Next) : peu de voitures réalistes trouvées le 17/12.
Accès réseau des sessions Claude : api.polyhaven.com, ambientcg.com, sketchfab.com, kenney.nl, quaternius.com AUTORISÉS le 17/12/2026
(environnement « Par défaut ») ; GitHub et la boutique Godot passaient déjà.

## 5. Scénario de la vidéo (60 à 90 secondes, proposition)
1. 0-10 s : la course, filmée comme au cinéma (caméra basse, coucher de soleil, fumée des pneus, son du moteur).
2. Texte à l'écran : « Fait sur une tablette. Sans une ligne de code. »
3. 10-40 s en accéléré : poser la piste, ajouter une voiture, brancher 3 ou 4 nœuds, toucher ▶.
4. 40-60 s, changements en direct : jour -> nuit (phares), pluie, changer de voiture.
5. 60-75 s : le jeu sur un téléphone ordinaire, compteur d'images par seconde visible.
6. Fin : logo, « Gratuit, sans publicité », lien Google Play.
Textes de la vidéo, titre et description YouTube : à écrire dans les 12 langues de Next / YopD quand la vidéo sera prête.

## 6. Ordre de travail proposé
1. Matériaux réalistes dans `LireGlb` (normal map, métal / rugosité, lumière propre, occlusion) + techniques PBR,
   testés avec ToyCar et CarConcept (Khronos).
2. Vrai ciel (image de ciel) + reflets.
3. Anti-crénelage + HDR / Tonemap / Bloom HDR dans « Réglages de la scène ».
4. Son du moteur selon la vitesse, traces de pneus, fumée des pneus au freinage.
5. Pack « course réaliste » allégé (voitures inventées, route, bords de piste, arbres, ciel), CC0, mesuré sur tablette.
6. Projet de la vidéo (circuit + rivales sur « Suivre le parcours »), gardé chez l'utilisateur (PAS dans `yopd/` s'il contient des
   modèles qui ne sont pas en CC0), puis tournage par l'utilisateur. Une version 100 % CC0 pourra devenir un projet en ligne.
7. Vidéo publiée : l'ajouter au site (voir CLAUDE.md, « Nouvelle vidéo YouTube »).

## 7. Méthode de travail (décidée le 17/12/2026 avec l'utilisateur)
On avance PAR PETITES ÉTAPES VISIBLES : on construit le projet de la vidéo DANS l'éditeur de YopD, comme le ferait un
utilisateur, et on ajoute au moteur (réglages, nœuds, outils) ce qui manque AU MOMENT où on en a besoin. Chaque étape se
termine par un essai (APK) que l'utilisateur regarde sur sa tablette. Avantages : on voit des résultats tout de suite, on
découvre les vrais manques, et tout ce qu'on ajoute sert ensuite à tous les utilisateurs.
RÈGLE DE L'UTILISATEUR (17/12/2026) : chaque outil nécessaire se fait DANS DES FENÊTRES DU MÊME STYLE QUE L'EXISTANT
(éléments d'interface tout faits d'Urho3D, `UI/DefaultStyle.xml`, comme les fenêtres « Réglages de la scène », Visionneuse 3D…).
Accès : le 17/12, l'utilisateur a autorisé Claude à écrire dans le dépôt `zinzin66/yopd`.
SEULE EXCEPTION : les matériaux réalistes (section 3, ★★★) viennent EN PREMIER, avant de remplir la scène : sans eux,
une belle voiture paraît plate et on jugerait mal tout le reste.
Étapes visibles proposées :
1. Une seule belle voiture dans la visionneuse 3D, avec reflets et relief (matériaux réalistes).
2. La même voiture sur un bout de route, sous un vrai ciel de coucher de soleil.
3. Le circuit entier (route, murets, grillages, lampadaires, arbres), mesuré en images par seconde.
4. La course : la voiture du joueur + 3 rivales sur « Suivre le parcours ».
5. La vie : fumée des pneus, traces, son du moteur, poussière.
6. La finition « cinéma » : image propre, caméra de cinéma, ralenti ; puis tournage.

## 8. Fenêtre des matières (maquette du 17/12/2026 ; CONSTRUITE le 17/12, voir « Suivi » ; pas encore essayée sur tablette)
Dans la VISIONNEUSE 3D existante (`VisionneuseYop.inl` : Assets › Modèles 3D › un modèle › « Modifier »), même style :
- à gauche, l'APERÇU en grand (glisser = tourner, − / + = s'approcher) + « Lumière de l'aperçu : Jour / Coucher de soleil / Nuit »
  (pour voir les reflets et les phares) ;
- à droite, 2 onglets « Animations » (ce qui existe) et « Matières » (nouveau) : les matières du modèle en boutons (noms lus dans le
  .glb : Carrosserie, Vitres, Pneus…), puis pour la matière choisie : « Modèle tout prêt » (Peinture de voiture, Chrome, Verre,
  Caoutchouc, Plastique, Phare allumé…), Couleur (ou l'image du modèle), curseurs Brillance, Métal, Lumière propre, Transparence,
  cases « Relief fin » (lu dans le modèle) et « Reflets du ciel » ; en bas « ↩ Comme dans le fichier » et « Placer dans la scène ».
- PRINCIPE : un bon .glb arrive DÉJÀ réglé (YopD lit ses matières tout seul) ; la fenêtre sert à retoucher. Les retouches sont gardées
  dans le projet (comme les rôles d'animation : clé par modèle), le fichier .glb n'est jamais modifié.
- L'aperçu change en direct à chaque curseur.
- CE QUI A CHANGÉ EN CONSTRUISANT : les matières sont une LISTE (pas des boutons) avec « ‹ réaliste › » / « ‹ retouchée › » ; une case
  « Vernis » en plus ; les modèles tout prêts sont : Peinture de voiture, Chrome, Métal brossé, Or, Plastique brillant, Plastique mat,
  Caoutchouc, Verre, Néon (lumière) ; les 3 boutons de lumière sont sous l'aperçu ; pas de bouton « Placer dans la scène » ici (il est
  déjà dans la fenêtre des Assets).

## 9. Ce qu'Urho3D a DÉJÀ pour les matières (vérifié le 17/12/2026, question de l'utilisateur : « ne pas recommencer à zéro »)
- Fenêtre « Material » de l'éditeur d'Urho3D (`bin/Data/Scripts/Editor/EditorMaterial.as`, 1 027 lignes + `UI/EditorMaterialWindow.xml`) :
  aperçu en direct (petite scène : boule ou modèle, lumière, caméra), liste des réglages, techniques, enregistrer. MÊME CONSTAT que pour
  l'éditeur de particules (OUTILS_LIBRES.md de yopd) : fait pour l'ordinateur et la souris, mots techniques anglais (« Shader parameters »,
  « Techniques », « MatDiffColor »…), écrit en AngelScript alors que l'interface de YopD est en C++. ON NE LE REPREND PAS tel quel ; on garde
  ses idées (aperçu, liste des réglages, « Revert »). L'aperçu de YopD existe déjà : la visionneuse 3D (`VisionneuseYop.inl`).
- Démo `42_PBRMaterials` : EXACTEMENT nos curseurs (Roughness = notre « Brillance » à l'envers, Metallic = « Métal », lumière ambiante),
  changés en direct avec `SetShaderParameter("Roughness" / "Metallic")`. On reprend sa façon de faire.
- Tout le dessin réaliste est là : techniques `bin/CoreData/Techniques/PBR/` (PBRDiff, PBRNormal, PBRMetallicRough, Emissive, Alpha…),
  shaders `PBR*.glsl`, `IBL.glsl` (reflets du ciel), `BRDF.glsl`, rendu `PBRDeferred.xml`, ciels `Materials/Skybox.xml` + cartes
  d'environnement (`*EnvMap.xml`). Il ne manque que le PONT : `LireGlb` -> ces techniques (normal map, métal / rugosité, émissive, occlusion).
- LIMITE TROUVÉE (IBL.glsl, PBRLitSolid.glsl) : sur téléphone (OpenGL ES), Urho3D prend le reflet du ciel SANS le flouter selon la
  rugosité : une matière mate risque d'avoir des reflets trop nets. À ESSAYER sur tablette ; si c'est laid : YopD vise Android 8+,
  donc OpenGL ES 3 (qui sait flouter, `textureLod`) : petite retouche du shader possible.
- DÉCISION PRISE EN CONSTRUISANT (17/12) : on n'utilise PAS les techniques PBR d'Urho3D (elles demandent le rendu différé / HDR, trop lourd
  et pas prévu pour OpenGL ES 2 ni le jeu web). YopD a son propre dessin réaliste, plus léger, qui marche avec le rendu habituel :
  `MatiereYop.glsl` (détail dans `MATIERES.md` du dépôt yopd). Les reflets sont floutés selon la brillance, même sur téléphone.
- Autres démos utiles plus tard : `08_Decals` (traces de pneus), `19_VehicleDemo` et `46_RaycastVehicle` (vraie voiture), `30_LightAnimation`.

## Crédits (éléments qui ne sont PAS en CC0 ; à recopier dans le fichier de la description)
- (aucun pour l'instant)

## Suivi
- 17/12/2026 : note écrite, inventaire fait. Rien de construit.
- 17/12/2026 (suite) : **ÉTAPE 1 CONSTRUITE** (matières réalistes + onglet « Matières » de la visionneuse 3D) dans le dépôt yopd, branche
  `yopd` ; mémoire technique = `MATIERES.md` de yopd. Vérifié sur ordinateur (robot complet, photos regardées, relief juste sur les modèles
  d'essai de Khronos). PAS ENCORE essayé sur tablette (rendu réel du téléphone, vitesse) : c'est le prochain geste. Modèles d'essai
  (jamais dans un dépôt) : ToyCar (CC0), CarConcept (CC-BY 4.0, Eric Chadwick / DGG : crédit obligatoire si on le montre dans la vidéo,
  logos à retirer), DamagedHelmet. PROCHAINE ÉTAPE = 2 (vrai ciel : il donnera aussi de beaux reflets aux carrosseries).
- 17/12/2026 (nuit) : étape 1 VALIDÉE sur tablette (essais 172 à 175, avec les matières des formes 3D : cube, boule, plaque...).
- 17/12/2026 (nuit, fin) : **ÉTAPE 2 CONSTRUITE (le vrai ciel)** dans yopd (mémoire technique = `CIEL.md` de yopd) : Réglages de la scène →
  Ambiance → 8 vignettes (Couleur unie + 7 ciels photo : Jour nuageux, Grand soleil, Lever du soleil, Coucher de soleil, Crépuscule, Ciel
  couvert, Nuit étoilée ; HDR « puresky » de Poly Haven, CC0 : aucun crédit obligatoire). La lumière suit le ciel choisi, le ciel tourne
  avec la direction du soleil, les reflets du chrome et des peintures viennent de la photo, le nœud « Ambiance 3D » change de photo pendant
  le jeu. Vérifié sur ordinateur (robot, photos). À ESSAYER dans l'essai 176. PROCHAINE ÉTAPE = 3 (anti-crénelage / lumière plus belle).
- 17/12/2026 : étape 2 (le vrai ciel) VALIDÉE sur tablette (essai 176).
- 17/12/2026 (nuit, après l'essai 176) : **ÉTAPE 3 CONSTRUITE (l'étalonnage de l'image)** dans yopd (mémoire technique = `ETALONNAGE.md`
  de yopd) : Réglages de la scène → 5e onglet « Image », réglages AVANCÉS (demande de l'utilisateur) : 8 styles tout prêts (Naturel, Cinéma,
  Course, Coucher doré, Nuit froide, Rêve, Vieux film…), page « Couleurs et netteté » (bords lissés = anti-crénelage, netteté, exposition,
  courbe de cinéma, contraste, saturation, température, teinte), page « Lumières et objectif » (halo des lumières, vignettage, aberration
  chromatique, grain, flou de vitesse pendant le jeu). Pas de vrai HDR (téléphones OpenGL ES 2) : la courbe de cinéma donne l'effet. Vérifié
  sur ordinateur (robot, photos). À ESSAYER dans l'essai 177. PROCHAINE ÉTAPE = 4 (son du moteur, traces de pneus, fumée).
- 17/12/2026 (nuit) : **ÉTAPE 4 COMMENCÉE : LE SON DU MOTEUR** dans yopd (commit 8d8f261, mémoire technique = `MOTEUR_SON.md` de yopd) :
  Inspecteur → partie Comportement → bouton « Son du moteur... » (● quand l'objet en a un). Fenêtre : 7 moteurs (petite voiture, sport,
  course, camion, moto, kart, électrique), volume, vitesse la plus haute, nombre de rapports, distance d'écoute, effet Doppler, « ▶ Écouter »
  et « Accélérer » pour essayer sans lancer le jeu. En jeu, le son suit tout seul la vitesse de l'objet (régime, passages de vitesses, plus
  faible au loin, gauche / droite, Doppler). Sons FABRIQUÉS par nous (CC0, `outils_essai/moteurs/creer_sons_moteur.py` de yopd) : les sons
  du kit Kenney n'étaient pas téléchargeables d'ici. À ESSAYER dans l'essai 178 (et écouter les démos MP3). SUITE DE L'ÉTAPE 4 : poussière /
  fumée des roues quand ça dérape (comme l'exemple « véhicule » d'Urho que l'utilisateur aime), puis traces de pneus.
- 17/12/2026 (nuit, suite) : essai 177 (l'étalonnage) VALIDÉ (« impeccable »). **ÉTAPE 4, SUITE : LA POUSSIÈRE DES ROUES** dans yopd
  (mémoire technique = `ROUES.md` de yopd), pour l'essai 179 (la 178 était déjà fabriquée) : Inspecteur → Comportement → « Poussière des
  roues... » (3D) : Terre, Fumée de pneus, Sable, Neige, Boue ; quantité, sensibilité, taille des nuages, un peu en roulant ; « Faire
  déraper » pour la voir dans l'éditeur. En jeu, elle sort toute seule quand l'objet dérape (démarrage à fond = roues arrière ; gros
  freinage, virage serré = les 4 roues), éclairée par le soleil. Idée reprise de la démo « véhicule » d'Urho. Import de modèles 3D :
  l'utilisateur n'y arrive pas (« format non reconnu ou trop gros ») : YopD n'accepte que les .glb de 50 Mo au plus ; le message le dit
  maintenant. À revoir après l'étape 4, avec le modèle du circuit. SUITE : traces de pneus.
- 17/12/2026 (nuit, toujours) : **TRACES DE PNEUS** dans yopd (même mémoire `ROUES.md`), aussi pour l'essai 179 : le bouton devient
  « Poussière et traces... » ; partie « Traces de pneus » (case, durée 5-120 s, foncées) ; « Faire déraper » dessine aussi 4 bandes derrière
  l'objet. En jeu, une roue qui dérape fort laisse une bande sombre avec le dessin du pneu, sur n'importe quel sol (rayon sous la roue),
  qui pâlit puis disparaît. **ÉTAPE 4 FINIE** (son du moteur, poussière / fumée, traces). PROCHAINE ÉTAPE = 5 (pack « course réaliste »),
  avec l'import de modèles 3D (.glb seulement pour l'instant).
- 17/12 au 18/12/2026 (essais 180 à 186) : **LE CLIP DE LA COURSE** (projet vidéo fabriqué par `outils_essai/video/` de yopd, jamais
  dans un dépôt : envoyé à l'utilisateur avec `CREDITS.txt`) : course avec dépassements, plans de cinéma, roues qui tournent, compte à
  rebours avec voix et musique, compteur de vitesse, mini-carte néon, route en relief, feux stop forts (185, validés). Essai 186 : fumée
  sans à-coups et plus basse après le grand nuage, **reflets du soleil dans l'objectif** (nouveau curseur « Reflets du soleil » de
  l'onglet Image). Suivi détaillé : `REPRISE.md` de yopd.
  Essai 187 : voitures qui ne se rentrent plus dedans, vue « à la place du conducteur », travelling derrière le décor, musique plus forte
  loin des moteurs. Puis (18/12, projet seulement, APK 187) : **faux menu de départ** (JOUER touché au doigt), **bandeau « RALENTI » et
  barre à l'escargot** pendant le ralenti (dessins de l'utilisateur, `menu_course.py` de yopd), moins de fumée, **portique de départ en 3D**
  d'après le dessin de l'utilisateur (logo YopD), **drone du départ** qui passe sous le portique au GO. Essai 188 (+ B15).
- 18/12/2026 : **PROJET FINI** (« le résultat est satisfaisant »). Gardé à l'abri dans le dépôt PRIVÉ yopd : `projets_video/course/`
  (zip du projet, CREDITS.txt, dessins de l'utilisateur ; son `LISEZMOI.md` = comment le refaire, licences de chaque fichier).
  PLUS TARD, quand le moteur sera assez avancé : en faire un **MODÈLE de projet** en remplaçant ce qui n'a pas la bonne licence
  (voitures CC-BY, musique Flow Music, voix CC-BY). Pas fait : conduire soi-même, son du moteur plus réaliste (étape 7).
