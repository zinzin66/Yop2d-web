# Projet : mode « Novel » de YopD (histoires à choix, façon visual novel)

Idée discutée le 11/12/2026 avec l'utilisateur. **COMMENCÉ le 12/12/2026** dans YopD (moteur sur Urho3D, dépôt privé `zinzin66/yopd`,
branche `yopd`). **MORCEAU 1 (le lecteur d'histoire) FAIT le 12/12/2026** : dans l'essai 153, essayé sur tablette par l'utilisateur
(« ça marche bien » ; une phrase qui dépassait de la bulle : corrigé). **MORCEAU 2 (l'image en grand) FAIT le 12/12/2026**, sans APK :
dans l'essai 154, essayé sur tablette par l'utilisateur (« ça s'est bien passé, on dirait que tout va bien » ; une remarque : deux
boutons pour jouer, corrigé). **MORCEAU 4 (la carte de l'histoire) FAIT le 12/12/2026** : essais 155 et 156, validé sur tablette
(« on dirait que tout va bien » ; deux remarques corrigées : relier comme avec les nœuds, pouvoir enlever un fil).
**MORCEAU 3 (la suite d'images d'un moment) FAIT le 12/12/2026** : essai 157, validé sur tablette (« on dirait que tout fonctionne ;
comme je n'ai pas l'habitude de ce genre de jeu cela semble compliqué, mais c'est normal »), avec « Enlever le fil » de la carte.
**MORCEAU 5 (les finitions) COMMENCÉ le 12/12/2026**, sans APK : le mode « Écrire » (une ligne par image), à essayer dans l'essai 158.
L'état du code, les limites et le robot : `NOVEL.md` du dépôt `zinzin66/yopd`. Ici : le projet et les décisions.

**NOUVELLE DIRECTION LE 13/12/2026 (maquette de l'utilisateur, elle remplace le plan en 5 étapes plus bas) : « UNE VIGNETTE = UNE SCÈNE ».**
Un projet Novel = un projet 2D normal + un bouton **Histoire** (barre du haut, seulement dans les projets Novel) qui ouvre la **carte des
scènes** : une vignette par scène (sa photo), des flèches entre les scènes (deux flèches qui partent d'une scène = un choix en Y), un
panneau Nouvelle / Ouvrir / Dupliquer / Renommer / Départ / Supprimer ; toucher une vignette ouvre la scène dans l'éditeur normal.
Dans la scène : une barre **Dialogue** (un tableau par scène : Qui parle / Texte / Durée en secondes ou « au toucher » ; à la fin le
texte reste ou s'efface), **Suite** (les flèches et ce qui les déclenche : fin du dialogue, une réponse, un chrono, un toucher),
**Ambiance** (musique, bruitage, effets), **Style** (fond, police, couleur, vitesse d'écriture). Plus tard, quelques **nœuds Novel**
(« Quand le dialogue est fini », « Poser un choix », « Lancer le dialogue », « Aller à la ligne… ») que les flèches fabriquent toutes
seules. Méthode décidée : **l'interface d'abord**, photos envoyées à l'utilisateur avant tout APK, puis on ajoute au fur et à mesure.
**FAIT le 13/12, sans APK : la coquille de l'interface** (carte, flèches au doigt, barre et 4 fenêtres ; Ambiance et Style = maquettes ;
disposition validée par l'utilisateur). **FAIT ensuite, sans APK : le dialogue se joue** : « ▶ Jouer » depuis la carte part de la
scène de départ ; les lignes du tableau passent une à une (durée, ou « au toucher ») ; un personnage qui a sa Bulle dans la scène
parle dedans, le Narrateur (ou un personnage sans Bulle) parle dans une bande de texte en bas de l'écran ; à la fin le texte reste
ou s'efface et la flèche « fin du dialogue » mène à la scène suivante. **FAIT ensuite, sans APK : les flèches et les nœuds
Novel** : une flèche part aussi sur « une réponse » (un bouton, son texte écrit dans la fenêtre Suite), « un chrono » (des secondes
après le dialogue) ou « un toucher » (un objet de la scène) ; 3 nœuds proposés seulement dans un projet Novel : « Quand le dialogue
est fini », « Lancer le dialogue », « Aller à la ligne du dialogue ». Les flèches marchent sans nœuds. **FAIT ensuite, sans
APK : Ambiance et Style pour de vrai** (des menus, pas des nœuds : choix de l'utilisateur). Ambiance d'une scène : musique (« la
même » = celle de la scène d'avant continue sans recommencer, silence, ou une musique importée), bruitage, pluie / neige / nuit /
brouillard / coucher de soleil, effet d'écran. Style de toute l'histoire : fond, couleur du texte et du nom, taille, police,
vitesse d'écriture (la phrase s'écrit lettre par lettre, dans la bande et dans les Bulles ; un toucher l'écrit d'un coup), avec
un aperçu. **FAIT ensuite (13/12, sans APK) : l'ancien onglet « Histoire » est retiré** (demande de l'utilisateur) : le bouton
« Histoire » n'existe plus que dans un projet Novel, Outils → « Histoire (Novel)... » a disparu ; un ancien projet à moments s'ouvre
sur sa scène, son histoire reste dans le fichier et se joue encore, mais ne se modifie plus (le projet en ligne `essai_novel` est
dans ce cas : à remplacer un jour par un exemple nouvelle façon). Le code de l'ancien éditeur dort encore : grand ménage une fois
décidé quels outils du joueur (essais 158-160) on reprend pour la nouvelle façon.
**FAIT ensuite (13/12, sans APK) : bugs A23 et A24 corrigés** (ordre de l'utilisateur : « les bugs, puis les outils, puis l'exemple ») : un texte en Fondu lent apparaît enfin ; Projet → « Écran du jeu... » → « Adapter à l'écran du joueur » (Garder la forme = bandes noires, réglage de départ / Étirer / Remplir = l'ancienne façon), en 2D ; en jouant dans l'éditeur le jeu se place sous la barre du haut ; la bande de dialogue et les réponses du Novel restent dans le cadre. Prochaines étapes : choisir les outils du joueur à reprendre, puis refaire l'exemple `essai_novel`.
**FAIT ensuite (13/12, sans APK) : les pointes fines des flèches en 2D (A19) et le MENU DU JOUEUR nouvelle façon** : dans le jeu d'un projet Novel, « Menu » (le jeu se met en pause : volume de la musique et des sons, Historique, Sauvegarder / Charger dans 6 emplacements) et « Auto » (les phrases passent toutes seules). Une sauvegarde garde la scène, la phrase en cours et les variables du jeu. La partie est aussi gardée toute seule à chaque scène (pour un futur « Continuer » sur l'écran titre). Reste à choisir : ◀, ▶▶, écran titre, succès, cœurs.

Maquette à toucher (rien n'est relié au moteur) : https://claude.ai/artifact/Wb4V6xUgf8dak3P6HwpkaU
(4 écrans : Nouveau projet, Carte de l'histoire, Suite d'images, Une image en grand).

## ⚠ ON S'ARRÊTE POUR RÉFLÉCHIR (13/12/2026) : L'IMAGE EN GRAND DOIT ÊTRE UNE VRAIE SCÈNE 2D

**Ce que l'utilisateur a dit** : « La bulle actuelle, c'est réducteur. Il faudra pouvoir la régler : couleur du fond, opacité, y placer
une image, la placer à un endroit précis. Exemple : un Novel style BD, le texte dans une bulle au-dessus ou à côté du personnage ;
avec deux personnages, pareil. Depuis le début nous avions discuté d'une nouvelle façon d'aborder le projet et tu repars dans quelque
chose de très fermé. Avant de finir quelque chose qui ne va pas correspondre à l'attente, il faut prendre le temps de réfléchir. »
Règle liée (même jour) : **un moteur ouvert, pas un moule** : une base simple pour les débutants, puis tout réglable, comme
l'éditeur de scène 2D ; jamais une petite liste fixe quand YopD a déjà mieux.

### Où on s'est éloigné du plan
Le plan validé disait (plus bas, « 3. Une image en grand ») : **« l'éditeur de scène, le même que pour la 2D mais allégé »**.
Ce qui a été construit (morceaux 1 et 2) : un **dessin à part**, propre au Novel, avec SON décor, SES personnages et UNE bulle
fixe en bas. Résultat : rien de la liberté de l'éditeur 2D n'y arrive (placer n'importe quoi n'importe où, fenêtre de couleur,
style, opacité, images, animations, éléments d'interface, polices, ordre devant / derrière…). Chaque option doit être refaite à la
main pour le Novel, et le Novel aura toujours un retard sur YopD. C'est la cause de toutes les limites de l'inventaire du 13/12.

### La piste : le Novel ne dessine plus rien lui-même, il fait jouer une vraie scène 2D
- **Ce qui reste propre au Novel** (et qui marche, validé sur tablette) : la carte des moments, la suite d'images (pellicule), le mode
  « Écrire », les choix, « Si... », les variables, le lecteur pour le joueur (partie gardée, ◀, menu, sauvegardes, Auto, ▶▶, Cacher,
  historique, succès, export).
- **Ce qui change** : ce qu'on VOIT dans une image n'est plus « un décor + des personnages + une bulle » mais **des objets d'une vraie
  scène 2D de YopD** : images, personnages, bulles, textes, boutons, effets, n'importe quel objet de YopD. Une image de la pellicule
  = « ce qui change » sur ces objets (une position, une image / un visage, un texte, une opacité, visible ou non…), comme une
  image clé. La 1re image d'un moment dit tout ; les suivantes seulement ce qui change (la même règle qu'aujourd'hui).
- **L'image en grand = l'éditeur 2D**, avec une barre d'outils réduite pour le Novel (Décor, Personnages, Bulle, Son, Choix,
  Effets) et « Plus… » pour tout le reste (tous les objets, l'Inspecteur complet, la fenêtre Style, la fenêtre de couleur, les nœuds).
- **LA BULLE devient un objet de YopD** (utile aussi aux jeux 2D) : un fond (couleur + opacité, ou une IMAGE à soi), un texte (police,
  couleur, taille : la fenêtre « Style » qui existe déjà), une pointe optionnelle vers un personnage, posée **où on veut** ou
  **accrochée à un personnage** (au-dessus, à côté) : elle le suit. **Plusieurs bulles dans une image** (style BD). Pour les
  débutants : une bulle « en bas de l'écran » toute prête, comme aujourd'hui.
- **Effets** : une image peut lancer des **actions prises dans la même liste que le Blueprint** (Tremblement, Teinte de l'écran avec
  n'importe quelle couleur, Filtre, Particules, Glisser vers, Jouer une animation…), avec leurs réglages (durée, force). Un effet
  ajouté un jour à YopD arrive tout seul dans le Novel.
- Ouvert ensuite naturellement : boutons de choix = vrais boutons stylés, placés où on veut ; **objets à toucher** (une porte mène
  à un moment) ; écran titre = une vraie scène ; **mini-jeu** au milieu de l'histoire ; couches devant / derrière = l'ordre des objets.

### IDÉE DE L'UTILISATEUR (13/12, après la maquette des bulles) : CHAQUE IMAGE = UNE VRAIE SCÈNE, OUVERTE DANS L'ÉDITEUR DE SCÈNE
« Chaque vignette est une scène : pourquoi ne pas utiliser l'éditeur de scène ? On n'aurait pas à tout reconstruire, juste un ou deux
menus propres à ce mode. » -> RETENU (c'est plus simple que « une image = ce qui change »). Vérifié dans le code : une scène est une entrée
de `scenes_` (projet.json), `ChangerScene` / `ChargerScene` la remplacent vite ; rien n'empêche d'en avoir beaucoup.
- « + Image » dans la pellicule = une COPIE de la scène de l'image d'avant (on ne change que ce qui bouge).
- Ouvrir une image = ouvrir sa scène dans l'éditeur 2D habituel, avec une barre Novel en plus : « ◀ Image 4 / 6 ▶ », « + Image »,
  « Pellicule », « Carte », « Jouer d'ici », et pour la dernière image : « Ensuite » (moment / choix / Si... / fin).
- À ajouter à YopD (utile aussi aux jeux 2D) : l'objet « Bulle » (maquette écran 5) ; un « Personnage » avec ses visages si l'objet
  animé ne suffit pas.
- Ces scènes ne s'affichent pas dans la liste normale des scènes (la pellicule et la carte sont leur liste).
- Le lecteur du joueur fait jouer ces scènes l'une après l'autre (texte lettre par lettre dans la bulle de qui parle, attendre le
  toucher, menu, sauvegardes, historique… déjà faits). Les nœuds d'une scène marchent : mini-jeu, objets à toucher = gratuits.
- Le mode « Écrire » modifie le texte de la bulle de qui parle de chaque scène.
Points à trancher : (1) un objet qui porte le même nom dans 2 images qui se suivent glisse doucement vers sa nouvelle place (au lieu
de sauter) ? (2) changer un objet « dans cette image et les suivantes » (ex. la tenue de Hana) : un bouton pour ça ?
(3) les histoires déjà faites sont converties automatiquement en scènes.
RÉPONSES DE L'UTILISATEUR (13/12) : (1) un RÉGLAGE avec plusieurs choix (sauter / glisser / fondu…) plutôt qu'un seul comportement ;
(2) la nouvelle image est une copie : le personnage reste identique, PAS de bouton « changer dans les suivantes » (on règle la nouvelle
scène si besoin) ; (3) PAS de conversion : « Essai Novel » (seul exemple) sera supprimé s'il ne marche plus, on en refera un.

### PLAN DE CONSTRUCTION « CHAQUE IMAGE = UNE SCÈNE » (13/12/2026, à valider)
Vu dans le code : l'élément d'interface « Panneau » (ui_panneau) a déjà un texte, une couleur, l'opacité, la fenêtre « Style » (couleur
et épaisseur du cadre, arrondi, police, couleur du texte). La Bulle part de lui.
1. **L'objet « Bulle »** (ui_bulle, dans « + » de l'éditeur 2D, catégorie interface ; utile aussi aux jeux) = le Panneau + : la pointe
   (vers quel objet ; triangle / petits ronds / aucune), « Accrochée à » (un objet ; au-dessus / à côté / libre : elle le suit pendant
   le jeu), la forme (arrondie, rectangle, nuage, cri, aucune), une image de fond (images du projet). Modèles tout prêts (bulle du
   bas, BD, pensée, cri, cartouche) + « Enregistrer comme modèle ». Nœuds : « Changer le texte » marche déjà ; à voir : « Pointe vers ».
   **FAIT le 13/12 (nuit), dans le code de YopD, sans APK** : formes Arrondie / Nuage / Cri / Aucune (texte seul), pointe Triangle /
   Petits ronds / Aucune, « Pointe vers », « Accrochée » (Non (libre) / Au-dessus / À droite / À gauche ; la déplacer au doigt la rend libre),
   texte qui va à la ligne et rapetisse pour tenir, modèles BD / Pensée / Cri / Cartouche / Sombre (dans la fenêtre « Style... »).
   PAS ENCORE : image de fond, « Enregistrer comme modèle ».
2. **Images = scènes** : chaque image d'un moment pointe vers une scène du projet (cachée de la liste normale des scènes). « + Image » =
   copie de la scène d'avant. Toucher une image ouvre sa scène dans l'éditeur 2D + **barre Novel** (◀ Image n / N ▶, + Image, Suite
   d'images, Carte, Jouer d'ici, Ensuite). Vignettes de la pellicule et de la carte = petite photo de la scène.
   **FAIT le 13/12 (nuit), dans le code de YopD, sans APK** : « Modifier » ouvre l'image dans l'éditeur de scène ; une image d'avant
   reçoit sa scène fabriquée d'après elle (décor, personnages, Bulle) ; barre Novel en bas (◀ Images, ◀ Image n / N ▶, +, Réglages...) ;
   « + » = copie de la scène ; la phrase de l'image = le texte de sa Bulle ; vignettes = photo de la scène ; scènes cachées des listes.
   PAS ENCORE : le jeu ne joue pas encore les scènes (étape 3).
3. **Le lecteur** fait jouer les scènes l'une après l'autre : la bulle de qui parle s'écrit lettre par lettre, on attend le toucher ;
   réglage « Passage d'une image à l'autre » avec plusieurs choix (sauter, glisser, fondu… pour les objets du même nom).
   Menu, sauvegardes, historique, Auto, Cacher, Si..., choix : repris.
4. **Le mode « Écrire »** change le texte de la bulle de qui parle de chaque scène. « Nouveau projet → Novel » crée la 1re scène toute
   prête (décor + un personnage + une bulle du bas).
5. **On enlève** l'ancien dessin des images (décor / personnages / bulle propres au Novel) et l'éditeur d'image à part. Pas de
   conversion : « Essai Novel » est supprimé s'il ne marche plus (décision de l'utilisateur), on en refera un.
Chaque étape = des essais robot + photos, puis un essai sur tablette quand l'utilisateur le demande.

### Ce qu'on garde, ce qu'on refait
- GARDÉ : carte, pellicule, « Écrire », choix / « Si... » / variables, tout le lecteur du joueur, le robot.
- REFAIT : la façon de décrire une image dans le fichier, le dessin pendant le jeu, l'image en grand. Les histoires déjà faites
  (« Essai Novel ») sont converties toutes seules (décor -> une image de décor ; personnages -> des objets ; phrase -> la bulle du bas).

### Questions à trancher AVANT de construire (rien n'est décidé)
1. Une **scène par moment**, ou **une seule scène pour toute l'histoire** dont chaque image change des objets ?
2. Ce qu'une image peut changer « à la main » (position, image, texte, visible, opacité, couleur, taille, ordre, miroir…) et ce qui
   passe par une action (« Glisser vers », « Grandir en douceur »…).
3. Le texte qui s'écrit lettre par lettre : dans n'importe quelle bulle, ou seulement dans les bulles « qui parlent » ?
4. Faire d'abord une **maquette à toucher** (comme celle du 11/12) de l'image en grand façon BD, avant d'écrire le code.

### Ordre proposé (à valider)
1. Maquette à toucher de l'image en grand « scène 2D + bulles BD » ; l'utilisateur la valide ou la corrige.
   FAITE le 13/12 : écran « 5. Bulles façon BD » de la maquette https://claude.ai/artifact/Wb4V6xUgf8dak3P6HwpkaU
   (bulles déplaçables, accrochées ou libres, modèles, fond / opacité / image / bord, police, pointe, apparition, « Jouer d'ici »). EN ATTENTE de l'avis de l'utilisateur.
2. L'objet « Bulle » dans YopD (2D aussi) : fond, image, opacité, style du texte, pointe, accrochée à un personnage.
3. Le format « une image = ce qui change sur les objets » + le lecteur qui fait jouer la vraie scène + conversion des histoires.
4. L'image en grand = l'éditeur 2D allégé (« Plus… » = tout YopD).
5. Les actions par image (effets ouverts), puis boutons / objets à toucher, écran titre en scène, mini-jeu.
L'essai 161 (jeu web réparé, « Cacher », « Si... ») peut sortir AVANT, sans attendre : rien de tout ça ne le change.

## Pourquoi

- Dans Yop2D, on a ajouté beaucoup de fonctions visual novel très vite (Dire une phrase, Poser un choix, Changer le décor,
  Amitié, écran titre, galerie…). Résultat : **le menu était devenu très chargé**.
- Ren'Py est puissant mais il faut écrire un script : ce n'est pas visuel.
- Pour le joueur, un visual novel est **une suite d'images avec du texte**. L'outil de création doit ressembler à ça :
  on fabrique l'histoire comme une **bande dessinée**, pas avec des listes de menus.

## Ce qui existe ailleurs (sources d'inspiration)

- **Ren'Py** : on écrit un texte façon pièce de théâtre. Très puissant, pas visuel.
- **TyranoBuilder**, **Visual Novel Maker** : une liste de commandes qu'on empile. Plus simple, mais toujours une liste.
- **Twine** : l'histoire est une **carte** de cases reliées par des flèches (un choix = des flèches). Très apprécié.
- **Applis de storyboard / bande dessinée** : une suite de **vignettes**, comme une pellicule de film.

## Ce qu'on a décidé (idée validée par l'utilisateur : « J'aime beaucoup »)

### Au démarrage
Le menu de création de projet propose **3 choix : 2D, 3D, Novel**.

### 3 niveaux, un écran par niveau
1. **La carte de l'histoire** (vue façon nœuds, comme Twine)
   - Une carte = un **moment** de l'histoire (« Rencontre au parc », « Dispute à l'école »), PAS une seule image :
     sinon une histoire de 10 minutes (~150 phrases) ferait 150 cartes illisibles. Une histoire entière = 10 à 30 cartes.
   - Les flèches ne partent que d'un **choix** (flèches orange, une par bouton) ou vers une **fin**.
   - Condition (ex. « il faut 3 cœurs d'amitié ») = petit cadenas posé sur la flèche.
   - Boutons de la carte choisie : Ouvrir, **Copier pour faire la suite**, Ajouter un choix, Renommer.
   - Cartes spéciales : Écran titre (Départ), FIN.
2. **La suite d'images d'un moment** (la « pellicule »)
   - Une vignette = ce que le joueur verra : décor + personnages + bulle de texte. Une image par phrase.
   - Un **« + » entre deux vignettes copie celle de gauche** : on ne change ensuite que ce qui bouge.
   - Une petite étiquette sous la vignette dit ce qui change : « Décor : parc », « Léo arrive », « Musique : douce », « Expression ».
   - La dernière vignette peut être un **choix** (2 ou 3 boutons).
   - Bouton **▶ Jouer d'ici** sur n'importe quelle image.
   - Mode **« Écrire »** (pour ceux qui préfèrent taper) : une ligne par image, façon pièce de théâtre (« Hana : Bonjour ! ») ;
     les deux vues montrent toujours la même histoire.
3. **Une image en grand** = l'éditeur de scène, **le même que pour la 2D mais allégé** en mode Novel
   - Seulement 5 outils : **Décor, Personnages, Texte, Son, Choix**.
   - On fait glisser un personnage au doigt ; on le touche → 4 visages au-dessus de lui (Content, Surpris, Gêné, Triste) :
     on choisit l'expression en image, jamais dans une liste de noms de fichiers.
   - On écrit la phrase directement dans la bulle.
   - Pas de physique, pas de comportements, pas de Blueprint à l'écran. Réglages rares dans **« Plus… »**
     (effets d'écran, voix, attendre, et en dernier « Blueprint de ce moment (avancé) »).

### Navigation
- Idée : **zoomer avec deux doigts** pour passer d'un niveau à l'autre (carte → pellicule → image), pincer pour ressortir.
  Dans la maquette, remplacé par des boutons (« Ouvrir », « ◀ Carte », « ◀ Images ») : garder aussi les boutons.

### Leçon de Yop2D (pour ne pas surcharger)
- Un écran = un niveau.
- Les options n'apparaissent que sur ce qu'on a touché ; le reste dans « Plus… ».
- Les nœuds peuvent exister derrière, mais un débutant ne doit jamais en avoir besoin.

### Bonus à prévoir dès le départ (pas tout de suite)
- Une carte « mini-jeu 2D » au milieu de l'histoire (énigme, combat…) : on part dans une vraie scène 2D puis on revient.

### AVIS D'UTILISATEURS (12/12/2026) : à peser au moment de construire, PAS des engagements
Précision de l'utilisateur : il récupère les avis d'auteurs de visual novels pour partir dans la bonne direction ; « après nous ferons
ou pas ». Les 9 demandes ci-dessous sont donc des AVIS À PESER, pas une liste de choses promises. À RETENIR DANS TOUS LES CAS : laisser
la place dans le format d'histoire pour pouvoir les ajouter plus tard sans tout refaire (couches décor / personnages / bulle / dessus,
zones qu'on peut toucher, écran titre = vraie scène, réglages de caméra et d'effets par image).
Bon signe : deux personnes, sans se concerter, demandent les mêmes choses (menu personnalisé, objets cliquables, effets par-dessus ou
dessous).

### Demandes d'un utilisateur russophone (Discord, 12/12/2026)
Il trouve l'interface « très simple, et c'est très bien », mais 4 choses comptent pour lui. Réponse donnée (par l'utilisateur, texte
préparé par Claude) : « le mode Novel n'est qu'un projet ; oui pour les 4, on en tiendra compte ». Pistes si on les fait :
1. **Effets de fond** (feu, eau, poussière, vent…) dans une image : réutiliser les particules 2D de YopD (Feu, Fumée, Étincelles, Magie,
   Pluie, Neige, Bulles, Traînée ; salves Explosion, Confettis, Poussière, Étoiles). Eau, vent, poussière qui vole : avec l'éditeur de
   particules prévu (`OUTILS_LIBRES.md` de YopD, point 1). Dans l'éditeur : un 6e outil « Effets » ou une entrée de « Plus… ».
2. **Objets cliquables dans l'image** (toucher une porte, un objet → avancer, ouvrir un secret, aller vers un autre moment) : YopD a déjà
   « Au clic sur un objet » et les éléments d'interface (boutons, boutons avec texte, interrupteurs, cases, curseurs). Dans le format :
   une zone ou un objet touchable dans une image, qui fait comme un bouton de choix (flèche vers un moment sur la carte).
3. **Menu principal personnalisé** : l'écran titre = une vraie scène qu'on décore (fond, boutons, musique, effets), pas un écran figé ;
   Blueprint accessible pour aller plus loin.
4. **Éléments par-dessus l'écran et la fenêtre de dialogue** (images, boutons, effets) : comme le HUD de YopD (« Fixé à l'écran »).
   Prévoir dans le format un « dessus » de l'image (ou du moment entier) placé AU-DESSUS de la bulle de dialogue.

### Liste d'un 2e utilisateur russophone (Discord, 12/12/2026) : ce qui s'ajoute aux 4 demandes ci-dessus
Réponse donnée : « c'est noté » pour les 4 points suivants (le reste de sa liste rejoint les demandes ci-dessus) :
5. **Fenêtre de dialogue remplacée par sa propre image** + **texte réglable** : vitesse d'apparition des lettres, couleur, police (et
   « tout le reste » : taille, contour…). Base existante dans YopD : fenêtre « Style » des éléments d'interface (couleur du texte, police,
   cadre, épaisseur, arrondi) et polices importées (dossier Polices des Assets).
6. **Effets AU-DESSUS ou EN DESSOUS** de la fenêtre de dialogue ET des personnages (couches : décor < effets < personnages < effets <
   bulle < dessus) + **ses propres animations dans la scène** : base existante = animations faites d'images (dossier Animations,
   marche_1.png, marche_2.png…) et particules.
7. **Système de sauvegarde tout fait** (sauvegarde automatique + plusieurs emplacements), pour ne pas le construire soi-même. ATTENTION :
   dans YopD, « sauvegarder / charger » est encore dans le « reste à faire » du lot B (CLAUDE.md de YopD) : à faire avant ou avec le Novel.
8. **Liste des succès à montrer** (dans le menu principal ou ailleurs). Base existante dans YopD : nœuds « Débloquer un succès »,
   « Si succès débloqué », « Montrer les succès » (liste dans le panneau de « Dire »), succès gardés dans `<projet>.succes`. Manque :
   un vrai écran / élément « liste des succès » qu'on place où on veut.
9. **Caméra dans l'image** (ajouté par le même utilisateur, 12/12/2026) : tremblement, zoom avant / arrière, déplacement de la caméra
   (aller vers un personnage, balayer le décor), réglés IMAGE PAR IMAGE (ex. tremblement au moment d'un choc, zoom lent sur un visage).
   Base existante dans YopD : nœuds Caméra fixe, Placer la caméra, Zoom, Tremblement, Flash, Fondu de l'écran, Teinte de l'écran,
   Douceur de la caméra (CLAUDE.md de YopD, section « Caméra »). Dans l'éditeur Novel : avec les « Effets d'écran » de « Plus… » ou
   un outil à part ; petite étiquette sur la vignette (« Zoom », « Tremblement »).

### Retour d'un utilisateur russophone sur l'essai 159 (Discord, 12/12/2026)
« L'interface ne sera pas compliquée, elle me plaît ; elle est très claire, un débutant s'y retrouvera facilement, tout est intuitif. »
Deux demandes (rien n'est promis, à décider par l'utilisateur) :
10. **Effets visuels** : il ne les a trouvés nulle part (c'est vrai : il n'y en a pas encore). C'est la 3e demande des effets (avis 1, 6
    et 9 ci-dessus). Piste en 3 pas : d'abord « Effets... » dans « Plus… » d'une image (tremblement, flash, fondu au noir, teinte, zoom :
    tout existe déjà dans les nœuds de YopD) ; puis les effets de fond (pluie, neige, feu…) ; puis les couches dessous / dessus.
11. **Des nœuds pour chaque carte** de la carte de l'histoire, réglables à part. Prévu dans la maquette (« Blueprint de ce moment
    (avancé) »). Piste : pendant une histoire, les nœuds de la scène tournent déjà ; l'histoire « appellerait » un événement au début de
    chaque moment, et un bouton « Nœuds » sur le panneau d'une carte ouvrirait le Blueprint sur l'événement de ce moment. Des nœuds par
    carte, sans un deuxième Blueprint. (Les effets des nœuds — tremblement, flash… — marcheraient alors aussi.)
Conseil : 10 d'abord (pour tous), puis 11 (pour aller plus loin). Ni l'un ni l'autre n'est urgent : rien ne casse.
**FAITS le 12/12/2026 : 10 (effets, ambiances, couches) et 11 (bouton « Nœuds » d'un moment) ; dans l'essai 160 (fabriqué le 13/12/2026).**

## Plan de construction (gros chantier, découpé en morceaux utilisables)

1. **Le lecteur d'histoire** (invisible, le cœur) : jouer décor, personnages, bulle, avancer au toucher, boutons de choix.
   Testable avec une petite histoire écrite à la main. **FAIT le 12/12/2026** (`NovelYop.inl` de YopD) : décor en fondu, personnages
   qui entrent / sortent / changent de visage, bulle (lettres une à une), choix avec cadenas, variables, musique, écran « Fin ».
   Histoire d'essai « Essai Novel » (`yopd/essai_novel-1.zip`, onglet « En ligne » de YopD à partir de l'essai qui contient le lecteur).
2. **L'image en grand** (écran 4) : le plus long (tout le travail au doigt). **FAIT le 12/12/2026** (`NovelEditeurYop.inl` de YopD),
   voir « Ce qui a changé en construisant le morceau 2 » ci-dessous.
3. **La suite d'images** (écran 3) : à ce stade, on peut faire une histoire complète **sans choix**. **FAIT le 12/12/2026, APRÈS
   le morceau 4** (`NovelBandeYop.inl` de YopD), voir « Ce qui a changé en construisant le morceau 3 » ci-dessous.
4. **La carte de l'histoire** (écran 2) : choix, plusieurs fins = un vrai visual novel. **FAIT le 12/12/2026, AVANT le morceau 3**
   (demande de l'utilisateur : « commence par la carte » ; `NovelCarteYop.inl` de YopD), voir « Ce qui a changé en construisant
   le morceau 4 » ci-dessous. Essayé sur tablette dans les essais 155 et 156 : validé.
5. **Finitions** déjà connues dans Yop2D : cœurs d'amitié + cadenas, mode « Écrire », écran titre personnalisable, sauvegardes, galerie, voix,
   + à peser : les 9 avis d'utilisateurs ci-dessus (effets de fond, objets cliquables, menu principal décoré, éléments par-dessus le dialogue, fenêtre de
   dialogue en image + texte réglable, effets au-dessus / en dessous des personnages, sauvegardes toutes faites, liste des succès, caméra image par image).
6. **Le choix Novel au démarrage** (écran 1) : le plus petit morceau, à la fin.

Méthode habituelle : un morceau → test par l'utilisateur sur sa tablette → le suivant.
L'utilisateur attend surtout **la carte** (les vignettes reliées par des flèches, pour suivre l'histoire et la créer) : quand on
annonce la suite, toujours rappeler où elle est dans le plan. Ordre décidé le 12/12/2026 : la carte (4) d'abord, puis la suite
d'images (3), les finitions (5), le choix Novel au démarrage (6).

### Ce qui a changé en construisant le morceau 2 (12/12/2026) : essayé dans l'essai 154
L'écran est celui de la maquette (5 outils Décor, Personnages, Texte, Son, Choix ; aperçu de l'image ; « ▶ Jouer d'ici » ; « Plus… »).
Ce qui diffère de la maquette, et pourquoi :
- **L'entrée (provisoire)** : un 3e onglet **« Histoire »** dans la barre du haut de YopD, à côté de « Scène » et « Nœuds ». Un projet
  qui a une histoire s'ouvre dessus. Pour commencer une histoire dans un projet 2D : Outils → « Histoire (Novel)… ». Le choix
  « Novel » de l'écran de démarrage reste le morceau 6.
- **Les visages se choisissent dans le panneau du bas** (on touche le personnage : ses visages apparaissent en tuiles), pas en roue
  autour de lui : sur un petit écran la roue cachait l'image. Toujours en image, jamais une liste de noms de fichiers.
- **La phrase s'écrit dans une barre de saisie en haut de l'écran** (on touche la bulle, ou le grand bouton de l'outil Texte) : écrite
  dans la bulle elle-même, elle aurait été cachée par le clavier de la tablette.
- **Navigation provisoire** entre les images : un menu des moments et ◀ « Image 2 / 4 » ▶ avec un « + » (nouvelle image après celle-ci,
  qui garde décor, personnages et musique). La bande de vignettes (morceau 3) et la carte (morceau 4) les remplaceront.
- **L'outil Choix règle ce qui vient après le moment** : « Fin » (avec son nom), « Un moment » (lequel), ou « Un choix » (4 boutons au
  plus, chacun vers un moment). Le **cadenas** d'un bouton se réglera sur la carte (morceau 4) ; celui d'une histoire existante est gardé.
- **Un seul bouton pour jouer** (retour de l'essai 154 : « deux boutons play, sur téléphone l'espace est compté ») : celui de la barre
  du haut. Sur l'onglet « Histoire » il s'appelle « ▶ Jouer d'ici » et commence à l'image ouverte ; « Jouer du début » est dans « Plus… ».
- **« Plus… »** contient pour l'instant : Jouer du début, Nouveau moment, Renommer le moment, L'histoire commence ici, Supprimer l'image, Supprimer
  le moment, Supprimer l'histoire (2 touchers). Effets, voix, « attendre » et « Blueprint de ce moment » : pas encore.
- **« ↩ Annuler »** (30 pas) : ajouté, la maquette ne l'avait pas.
- **Fiche d'un personnage** (bouton « Fiche ») : nom, couleur du nom (8 couleurs), ses visages (ajouter, renommer, enlever).

### Ce qui a changé en construisant le morceau 4 (12/12/2026) : la carte, à essayer dans l'essai 155
L'onglet « Histoire » s'ouvre maintenant sur **la carte** : une vignette par moment (son décor et ses personnages en petit, son nom,
« Images : 3 »), reliées par des flèches. L'image en grand (morceau 2) s'ouvre depuis la carte et on y revient par « ◀ Carte ».
Ce qui a été décidé en la construisant :
- **Les gestes** : toucher une carte = la choisir (son panneau s'ouvre en bas) ; la toucher encore, ou « Ouvrir » = entrer dans le moment ;
  glisser une carte = la déplacer ; glisser le fond = promener la vue ; « − » / « + » = 4 tailles ; « Tout voir ».
- **Les cartes se posent sur des cases** (une grille invisible) : deux cartes ne se chevauchent jamais, et une carte lâchée sur une case
  prise échange sa place avec celle qui y était. Dans le format, `x` et `y` d'un moment sont donc des **numéros de case** (plus des pixels). « Ranger » remet tout
  en ordre : le départ à gauche, puis une colonne par pas dans l'histoire.
- **Les flèches** : blanche pour « ensuite, ce moment » ; **orange, une par bouton de choix**, avec le texte du bouton écrit dessus et un
  **petit cadenas** si le bouton a une condition. Une flèche qui revient en arrière contourne les cartes. Le moment du départ a un « ▶ »
  devant son nom ; une carte sans suite affiche « → ? » ; une fin affiche « Fin ».
- **Relier, comme avec les nœuds** (retour de l'essai 155 : « les connecteurs ne sont pas très beaux », l'utilisateur s'attendait à
  relier « par l'extérieur comme avec des nœuds ») : chaque carte a les mêmes petites flèches que les cartes de nœuds, une **entrée**
  à gauche et une **sortie** à droite par suite (une par bouton de choix). On **tire un fil** d'une sortie : lâché sur une carte, les
  deux moments sont reliés ; lâché dans le vide, un moment neuf est créé à cet endroit, déjà relié. Depuis la sortie d'une fin,
  l'histoire continue. On peut aussi toucher la sortie puis la carte d'arrivée, ou passer par le panneau (« → moment »).
  (La 1re version, sans fil à tirer, avait été jugée « trop difficile sur un téléphone » : c'était une erreur, les utilisateurs
  connaissent déjà ce geste par les nœuds.)
- **Le panneau de la carte choisie** : Ouvrir, son nom (toucher = renommer), **« + Suite »** (nouveau moment à droite, qui reprend la
  dernière image, déjà relié si le moment ne menait encore nulle part ; avec un choix, il prend le premier bouton libre :
  c'est le « Copier pour faire la suite » et le « Ajouter un choix » de la maquette), « Départ » (l'histoire commence ici), Supprimer,
  puis ce qui vient après : Fin / Un moment / Un choix, avec les boutons du choix (4 au plus).
- **Le cadenas se règle en clair**, sans rien taper de compliqué : sur chaque bouton de choix, **« Il faut »** (une variable, un signe parmi
  ≥ ≤ > < = ≠, une valeur : « amitié ≥ 3 ») et **« Donne »** (ce que le bouton change : « amitié + 1 » ou « clé = 1 »). On touche une variable
  du jeu ou « + Variable » pour en créer une. Une seule condition et une seule variable changée par bouton réglables ici (une histoire
  qui en a plusieurs les garde).
- **Enlever un fil** (retour de l'essai 156 : « il n'existe rien pour supprimer une connexion ? Annuler supprime aussi la carte ») :
  on touche la sortie d'où part le fil, puis **« Enlever le fil »** dans le bandeau du haut (ou on touche deux fois la sortie, comme
  sur les nœuds). Le moment devient une fin ; pour un bouton de choix, le bouton ne mène plus nulle part.
- **« + Moment »** dans la barre : un moment neuf sur une case libre de la vue. **« ↩ Annuler »** marche aussi pour la carte.
- **« ▶ Jouer d'ici »** joue le moment choisi sur la carte (sans moment choisi : du début).
- **Pas encore** : les cartes spéciales « Écran titre » (morceau 5), zoomer avec deux doigts (les boutons suffisent pour l'instant).

### Ce qui a changé en construisant le morceau 3 (12/12/2026) : la suite d'images, validée dans l'essai 157
Entre la carte et l'image en grand, il y a maintenant **l'écran de la suite d'images** d'un moment (la « pellicule » de la maquette).
Le chemin : carte → « Ouvrir » → suite d'images → « Modifier » → image en grand ; on revient par « ◀ Images » puis « ◀ Carte ».
Ce qui a été décidé en le construisant :
- **En haut, la rangée de vignettes** : toutes les images du moment côte à côte, en petit ; elle défile au doigt. Chaque vignette
  montre le décor, les personnages, **le début de la phrase** (de la couleur de celui qui parle) et son numéro.
- **Sous chaque vignette, ce qui change** par rapport à l'image d'avant, en un ou deux mots : « Décor », « + Pen » (elle arrive),
  « − Pen » (elle sort), « Visage », « Place », « Musique », « Son ». Rien d'écrit = seule la phrase change.
- **Un « + » après chaque vignette** : une image de plus à cet endroit, qui reprend tout de celle de gauche (décor, personnages,
  musique) ; il ne reste qu'à écrire sa phrase. C'est le « copier pour faire la suivante » de la maquette : un seul bouton pour ça.
- **Au bout de la rangée, la tuile « Ensuite : »** : les boutons du choix, « Fin » ou « → tel moment ». La toucher ouvre la dernière
  image avec l'outil « Choix ».
- **Dessous, l'image choisie en grand** (avec sa bulle entière) et ses boutons : **Modifier**, **◀ Avant / Après ▶** (changer sa
  place dans le moment, d'un cran), **Supprimer**. Quand une image change de place, chaque image continue de montrer exactement la
  même chose : seul l'ordre change.
- **Les gestes, comme sur la carte** : toucher une vignette = la choisir ; la toucher encore (ou toucher la grande image) = l'ouvrir.
- **« ▶ Jouer d'ici »** commence à l'image choisie. **« ↩ Annuler »** marche aussi sur cet écran.
- Dans l'image en grand, rien n'est retiré : on peut toujours passer d'une image à l'autre avec ◀ ▶ et en ajouter une avec « + »
  pour écrire à la suite.
- **Pas encore** : glisser une vignette pour la déplacer de plusieurs crans ; déplacer une image d'un moment à un autre.
  (Le mode « Écrire » de la maquette est fait au morceau 5 : section suivante.)

### Morceau 5, première finition (12/12/2026) : le mode « Écrire », validé dans l'essai 158

Pourquoi lui d'abord : après l'essai 157, l'utilisateur trouve que faire un visual novel « semble compliqué » (il n'a pas
l'habitude du genre). Écrire son histoire ligne par ligne est la façon la plus simple de commencer ; le dessin vient après.

- **En haut de la suite d'images, deux boutons : « Images » et « Écrire »**. Ce sont deux façons de voir LE MÊME moment : rien
  n'est rangé à part, une ligne EST une image.
- **« Écrire » : une ligne par image**, comme une pièce de théâtre : la petite image avec son numéro, qui parle (de sa couleur),
  la phrase.
- **Toucher une phrase** : le clavier s'ouvre et on écrit. **La touche Entrée passe à la ligne suivante** ; après la dernière ligne,
  elle en ajoute une neuve (une image qui reprend tout de la précédente) : on écrit l'histoire d'une traite. « OK » ferme le clavier.
- **« + Ligne »** au bout de la liste fait la même chose avec un bouton. **Une ligne neuve restée vide s'en va toute seule.**
- **« Pen : Bonjour ! »** : si la phrase commence par le nom d'un personnage suivi de deux points, la ligne va chez lui et le nom
  sort de la phrase (vrai aussi quand on écrit dans la bulle de l'image en grand). Une petite astuce le rappelle sous la liste.
- **« Qui parle ? »** en haut (Personne, les personnages, « Autre... ») change celui qui parle sur la ligne choisie ; « Supprimer »
  enlève la ligne (donc l'image).
- Le décor, les personnages, les visages et les sons se règlent toujours en mode « Images » (puis « Modifier ») : « Écrire » ne
  touche qu'aux phrases et à celui qui parle.
- **Validé dans l'essai 158** (« 158 ok tu peux continuer dans l'ordre qui te semble le mieux »).

### Morceau 5, deuxième finition (12/12/2026) : pour le joueur, à essayer dans l'essai 159

Ce que le joueur d'une histoire attend toujours, et qui manquait : ne pas perdre sa place, pouvoir relire, lire à sa vitesse.

- **La partie est gardée toute seule**, à chaque image (l'endroit où on en est et les variables du jeu). Rien à faire pour l'auteur,
  aucun nœud à poser.
- **Au lancement suivant, un écran de départ** : le nom du jeu, **« Continuer »** (on reprend à la même image, avec les mêmes
  variables) et **« Nouvelle partie »** (le bouton demande d'abord « Effacer la partie ? » : il faut le toucher deux fois).
  Pas de partie gardée = pas d'écran de départ, l'histoire commence tout de suite.
- **À la fin de l'histoire, la partie gardée est effacée** : la fois suivante, l'histoire recommence. « Recommencer » repart du
  début sans rien demander.
- **Bouton « ◀ » en haut à gauche : revenir à l'image d'avant**, autant de fois qu'on veut (200 images), même à travers un choix :
  on se retrouve avant le choix, et ce que le bouton avait donné (un cœur, une clé) est repris.
- **Bouton « Aa » : la vitesse du texte** (Lente, Normale, Rapide, Immédiate). Le choix reste pour toutes les parties.
- **« Jouer d'ici »** (dans YopD) ne touche pas à la partie gardée : c'est un essai de l'auteur, pas une vraie partie.
- **Un défaut des jeux exportés corrigé au passage** (il concernait tout YopD, pas seulement les histoires) : un jeu exporté
  perdait tout ce qu'il gardait dès qu'on le fermait (le nœud « Garder la partie », les succès). Il range maintenant tout au même
  endroit d'un lancement à l'autre.
- **Limites dites franchement** : une seule partie (pas d'emplacements de sauvegarde) ; après « Continuer », « ◀ » ne remonte pas
  plus haut que l'image où on a repris ; dans un jeu web, la partie ne survit pas à la fermeture de la page ; l'écran de départ est
  encore sobre (fond sombre et nom du jeu).
- **Reste du morceau 5** : voir la section suivante (écran titre, succès et cœurs d'amitié sont faits).

## Morceau 5, suite des finitions (12/12/2026) : écran titre, succès, cœurs d'amitié — à essayer dans l'essai 159

Retour de l'utilisateur (12/12) : fabriquer un essai pour chaque petit ajout est trop long. **On regroupe** : ces trois finitions
sont construites sans essai (vérifiées par le robot et sur photos seulement), et seront essayées ensemble dans l'essai 159.

**Décision (12/12) : la bulle reste telle quelle pour l'instant** (pas de réglage par la fenêtre « Style » pour le moment).

### L'écran titre
- Sur la carte : **« Plus... » → « Écran titre »**. Un panneau s'ouvre en bas : **Non / Oui**, **une image** (parmi celles du projet)
  et **une musique**. Choisir une image ou une musique met tout seul sur « Oui ».
- Dans le jeu : l'image en fond, la musique, **le nom du projet**, et le bouton **« Commencer »** (ou « Continuer » et
  « Nouvelle partie » s'il y a une partie gardée). « Recommencer » à la fin de l'histoire n'y repasse pas.
- Réglé sur « Non » (le réglage de départ) : rien ne change, l'histoire commence tout de suite.
- **Limites** : c'est un écran simple (pas « une vraie scène qu'on décore » : ni place ni style des boutons au choix, pas de logo) ;
  on ne le voit qu'en jouant ; le nom affiché est celui du projet.

### Les succès
- Ce sont les mêmes succès que ceux du nœud « Débloquer un succès » : ils sont gardés d'une partie à l'autre.
- **Poser un succès sur une image** : sur la bande d'images (ou l'image en grand), choisir l'image, **« Plus... » → « Succès... »**,
  taper son nom. Sous la vignette : « ★ nom ». Un nom vide enlève le succès.
- **Pour le joueur** : en arrivant sur l'image, un bandeau « Succès débloqué : nom » passe **en haut de l'écran** (avant, il était
  écrit en bas, caché sous la bulle). Un bouton **« Succès 1 / 3 »** apparaît sur l'écran de départ, dans le panneau « Aa » et sur
  l'écran « Fin » (seulement si l'histoire a au moins un succès) : il ouvre **la liste**, où les succès pas encore gagnés sont
  écrits « ??? ».
- **Limites** : un succès se pose sur une image (pas directement sur un bouton de choix ni sur une fin) ; juste un nom, pas
  d'image ni de description ; dans YopD, un succès gagné en essayant reste gagné aux essais suivants.

### Les cœurs d'amitié
- **L'idée : les cœurs d'un personnage sont une variable du jeu.** Tout ce qui existe déjà sert donc tel quel : sur un bouton de
  choix, **« Donne »** (cœurs + 1) et **« Il faut »** (le cadenas : cœurs ≥ 3).
- **Donner des cœurs à un personnage** : image en grand → Personnages → toucher le personnage → « Fiche » → bouton **« ♡ Cœurs »**.
  La variable est créée toute seule (« coeurs_Lucy ») et le bouton montre son nom, pour la retrouver dans « Donne » et « Il faut ».
- **Pour le joueur** : quand ce personnage parle, **« ♥ 3 »** à côté de son nom ; quand ses cœurs changent, un bandeau en haut :
  **« ♥ Lucy +1 »**. Revenir en arrière (« ◀ ») reprend le cœur, sans bandeau.
- **Limites** : on voit un chiffre, pas une rangée de cœurs, et seulement quand le personnage parle (pas d'écran qui montre les
  cœurs de tout le monde) ; renommer le personnage ne renomme pas sa variable.

### Ce qui reste
- Galerie (à peser : qu'est-ce qu'on y range ?), voix. Puis le morceau 6 : le choix « Novel » au démarrage de YopD.
- DÉCISION (12/12, soir) : « on passe directement au choix « Novel » au démarrage » = pas de galerie (ni voix) pour l'instant.

## Morceau 6, menu du joueur, effets d'écran et nœuds par carte (12/12/2026) — dans l'essai 160 (fabriqué le 13/12/2026, à essayer)

### Morceau 6 : « Novel » dans « Nouveau projet »
- Page d'accueil → « + Créer un projet... » : la ligne « Première scène » propose **2D**, **3D**, **Novel** (avec la phrase
  « Une histoire à choix, en images »). « Créer » avec « Novel » ouvre directement la **carte d'une histoire toute neuve**
  (un moment « Début », une image vide). Outils → « Histoire (Novel)... » reste pour un jeu 2D qui existe déjà.

### Le menu du joueur (comme dans Ren'Py)
L'utilisateur a demandé ce qui manquait face à Ren'Py, par urgence, puis : « commence par les sauvegardes, l'historique, l'avance
auto et le volume ».
- En haut à gauche pendant la lecture : **« Menu »** (l'ancien « Aa »), **« ◀ »**, **« Auto »** (les phrases avancent toutes
  seules, plus longtemps pour une longue phrase ; attend devant un choix), **« ▶▶ »** (passe vite les images déjà lues ; s'arrête à
  un choix, à une image jamais lue, à la fin, ou au premier toucher).
- Le panneau « Menu » : vitesse du texte ; **volume de la musique et des sons** (− / + par 10 %, gardé pour les parties
  suivantes) ; **« Historique »** (relire les phrases passées, en faisant défiler) ; **« Sauvegarder »** et **« Charger »**
  (6 emplacements, chacun avec le nom du moment, la date et la phrase ; un emplacement plein demande « Remplacer ? ») ; Succès.
- L'écran de départ propose **« Charger »** quand il y a des sauvegardes.
- Limites : pas de petite image dans un emplacement ; l'historique repart de zéro quand on reprend une partie ; « Auto » n'a pas de
  réglage de vitesse.
- Reste, face à Ren'Py (liste par urgence) : essayer un vrai jeu exporté en APK ; ~~effets et transitions~~ (1er pas fait, voir
  plus bas) ; traduire les phrases ; texte en couleur / gras ; le joueur tape son prénom ; ~~cacher la bulle~~ (fait le 13/12,
  voir plus bas) ; galerie des fins.

### Les effets d'écran d'une image (demande 10 du testeur russophone, 1er pas)
L'utilisateur : « Continue avec les effets et transitions ».
- L'image en grand a un **6e outil « Effets »** (sous « Choix ») avec 3 rangées :
  **Apparition** (cette image seulement, quand elle arrive) : Fondu, Fondu blanc, Rond, Rideau, Flash, Tremblement ;
  **Couleur** (dure jusqu'à une image qui la change) : Nuit, Soir, Souvenir, Danger ;
  **Zoom** (dure aussi) : Proche, Très proche ; la vue monte un peu vers les visages.
- L'aperçu montre la couleur, et un cadre blanc pour ce qui restera à l'écran avec un zoom. La bande d'images écrit « Flash »,
  « Couleur », « Zoom » sous la vignette. L'apparition se voit en jouant (« ▶ Jouer d'ici ») ; elle ne se rejoue pas avec « ◀ »
  ni pendant « ▶▶ ».
- **Ambiance** (ajoutée ensuite : « Continue avec les effets de fond ») : 4e rangée du même outil : **Pluie, Neige, Feu, Fumée,
  Magie** (lucioles). Elle dure d'image en image comme la couleur, et continue sans recommencer quand l'image suivante la garde.
  L'aperçu en montre un dessin immobile ; les vraies particules bougent en jouant.
- **Couches** (« Continue avec les couches derrière les personnages ») : quand une ambiance est choisie, 2 boutons de plus au bout
  de la rangée : **Par-dessus** (comme avant) ou **Au fond** : l'ambiance passe entre le décor et les personnages (la pluie
  tombe derrière Lucy). Ça dure comme l'ambiance ; changer seulement la couche ne fait pas recommencer la pluie.
- Limites : la couleur (Nuit, Soir…) reste toujours par-dessus tout ; une seule ambiance à la fois ;
  on ne règle ni la durée ni la force ; l'écran part du noir sans fermer d'abord l'image d'avant ; le zoom ne vise pas un
  personnage choisi.

### Des nœuds pour chaque carte de l'histoire

- Demandé par le testeur russophone de l'essai 159 (« des nœuds pour chaque bloc, réglables à part ») : « Continue avec les nœuds
  pour chaque carte ».
- Sur la carte de l'histoire, un moment choisi a un bouton **Nœuds** (en bleu quand il a déjà des nœuds). Il ouvre l'onglet
  « Nœuds » sur une carte **« Quand on appelle « nom du moment » »**, créée si besoin. On y branche ce qu'on veut : Tremblement,
  Ajouter à une variable, Jouer un son… Ces nœuds partent chaque fois que l'histoire entre dans ce moment.
- Renommer le moment renomme aussi sa carte. Pas de 2e Blueprint : c'est celui de la scène, qui tourne déjà pendant l'histoire.
- Limites : les nœuds sont dans la scène ouverte quand on touche « Nœuds » ; deux moments du même nom partagent leurs nœuds ;
  supprimer un moment laisse sa carte dans le Blueprint ; les nœuds partent juste après l'arrivée de la 1re image.

## Le bouton « Cacher » (13/12/2026, après l'essai 160) — pour l'essai 161

- L'utilisateur : « Continue avec le bouton pour cacher la bulle » (dans la liste face à Ren'Py).
- Pendant l'histoire, en haut, après « ▶▶ » : un bouton **Cacher**. Il enlève la bulle, les choix et les boutons : on voit
  l'image entière. Un toucher n'importe où fait tout revenir **sans faire avancer l'histoire** ; le toucher suivant avance.
- Avec « Auto » : rien n'avance tant que c'est caché.
- Limites : les bandeaux « Succès » et « cœurs » restent visibles ; pas encore essayé au doigt.

## La suite automatique « Si... » (13/12/2026, après l'essai 160) — pour l'essai 161

- L'utilisateur : « Oui, commence par la suite automatique » (la base des histoires à plusieurs fins).
- Dans « Ensuite : », un 4e choix **Si...** à côté de Fin / Un moment / Un choix. À la fin du moment, l'histoire choisit
  **toute seule** où elle va, selon une variable du jeu. Exemple : **« Si ♥ Lucy ≥ 3 → Belle fin »**, **« Sinon → Fin triste »**.
  Le joueur ne voit aucun bouton.
- On peut avoir jusqu'à 4 cas : le premier qui est vrai gagne ; « Sinon » est le dernier. « + Si » ajoute un cas avant « Sinon ».
- Chaque cas peut aussi donner quelque chose (« Donne »), comme un bouton de choix. Sur la carte, chaque cas a sa sortie et son fil.
- Limites : une seule condition par cas ; pas encore essayé au doigt.

## Avant de commencer (FAIT le 12/12/2026 : dépôt lu, plan écrit, format validé ; YopD a 4 langues)

- Lire le dépôt privé `zinzin66/yopd` (à ajouter à la session) pour voir ce qui peut servir (affichage d'images, de texte,
  boutons, sauvegarde…) et écrire un plan précis, morceau par morceau, avec une idée du temps.
- Outil repéré par l'utilisateur : **inkcpp** (https://jbenda.github.io/inkcpp/html/pages.html , code : https://github.com/JBenda/inkcpp).
  Voir la section « inkcpp » plus bas.
- À vérifier : combien de langues pour les textes de YopD (Yop2D Next en a 12). Tout ce qui est fabriqué pour YopD
  peut aller dans `yopd/` de ce dépôt public (décision de l'utilisateur du 09/12/2026).

## inkcpp (outil repéré par l'utilisateur, 11/12/2026)

Lu sur la page GitHub du projet (le site jbenda.github.io ne s'ouvrait pas depuis la session) :
- C'est un **lecteur d'histoires « ink »** écrit en C++ (comme Urho3D, donc il peut s'intégrer à YopD).
  **ink** = langage d'écriture d'histoires à choix créé par le studio inkle (utilisé dans 80 Days, Heaven's Vault).
- Licence : **MIT** (libre, on peut l'utiliser dans un logiciel fermé et gratuit ; il faut garder sa mention de licence
  dans l'appli, par exemple dans « À propos »). Ce n'est pas du CC0. À relire dans LICENSE.txt avant de l'utiliser.
- Il sait : les choix, les variables partagées, « toutes les fonctions d'ink 1.1 », des photos de l'état de l'histoire
  (« snapshots ») qui peuvent servir de sauvegarde.
- **Limite importante** : il ne lit pas directement le texte ink écrit à la main. Il faut d'abord le transformer avec
  l'outil d'inkle (inklecate, programme pour ordinateur), puis avec le petit convertisseur d'inkcpp. Pas possible
  tel quel sur une tablette Android. Android n'est pas cité dans sa page (Windows, Mac, Linux).

Ce qu'on peut en faire (idées, à décider ensuite) :
1. **S'en servir comme modèle** pour notre propre lecteur (morceau 1 du plan) : sa façon de ranger une histoire
   (morceaux, choix, conditions, variables) correspond à nos « moments » et « images ».
2. **L'utiliser vraiment comme lecteur** : notre éditeur visuel fabriquerait directement le fichier que lit inkcpp
   (sans passer par inklecate). Plus de travail au départ, mais on profite d'un lecteur déjà solide et testé.
3. **Importer des histoires ink** écrites sur ordinateur (Inky) : bonus pour les auteurs qui connaissent déjà ink.
Recommandation provisoire : commencer par 1 (notre format simple, pensé pour l'éditeur en images) et garder 3 pour plus tard.

## DÉCISION DU 11/12/2026 : NOTRE PROPRE FORMAT D'HISTOIRE (pas inkcpp)

Décision de l'utilisateur : on crée **notre propre format**, comme dans Yop2D. inkcpp n'est **pas** utilisé dans YopD ;
ink sert seulement de **source d'idées** (façon de faire les conditions, les variables, les sauvegardes).

Pourquoi :
- Le gros du travail (l'éditeur en images : carte, pellicule, image en grand) est le même dans les deux cas.
- ink ne connaît que du texte et des choix : décors, personnages (place, visage) et musique seraient à cacher dans des
  étiquettes, donc une bonne partie du lecteur serait à écrire quand même.
- Avec inkcpp il faudrait en plus un convertisseur (l'outil d'inkle ne marche pas sur tablette), le faire marcher sur
  Android (non cité par le projet), suivre ses mises à jour et citer sa licence.
- Notre format = exactement ce que montre l'éditeur, sans traduction ; on l'a déjà fait dans Yop2D (Dire une phrase,
  Poser un choix, Amitié, sauvegardes).

### LE FORMAT VALIDÉ (12/12/2026, accord de l'utilisateur ; version 1, écrit dans la clé `"histoire"` du `projet.json` de YopD)

```
histoire = { version, depart (numéro d'un moment),
  personnages [ { id, nom, couleur, taille, visages [ { nom, image } ] } ],
  moments [ { id, nom, x, y (place sur la carte), images [ image ], suite } ] }
image = { id, decor, persos [ { qui, place, visage, taille, miroir, sort } ], parle (un personnage) ou nom (texte libre),
          texte, musique, son, variables [ { nom, action « mettre » / « ajouter », valeur } ], succes }
suite = { sorte « moment », vers } | { sorte « fin », nom }
      | { sorte « choix », boutons [ { texte, vers, cadenas { variable, signe, valeur }, variables [ ... ] } ] }
```
- Une histoire = des **moments** ; un moment = une suite d'**images** (une par phrase) puis une **suite** : un autre moment, un choix
  (4 boutons au plus) ou une fin.
- **La 1re image d'un moment est complète** (décor, personnages, musique : ce qui n'y est pas écrit s'en va) ; les suivantes ne disent
  que **ce qui change**. C'est ce que fait le « + » qui copie l'image de gauche, et cela permet d'entrer dans n'importe quel moment
  (carte, sauvegarde) sans rejouer ce qui précède. Sauvegarde future = moment + numéro d'image + variables.
- Un **cadenas** compare une variable du jeu (« coeurs >= 3 ») ; un bouton ou une image peut changer des variables (cœurs, objets trouvés).
- Places et tailles en % du cadre du jeu : la même histoire sur tous les écrans. Un texte peut exister en plusieurs langues.
- **Place gardée pour les 9 avis** (rien n'est promis, mais le fichier a déjà les cases, que le lecteur ignore pour l'instant) :
  `titre` (menu principal décoré), `bulle` (fenêtre de dialogue en image, texte réglable), `effets` d'une image (en dessous / au-dessus
  des personnages : 6 couches décor < effets dessous < personnages < effets dessus < bulle < par-dessus), `zones` (objets cliquables),
  `dessus` (éléments par-dessus le dialogue), `camera` (image par image), `voix`, suite « scene » (aller dans une vraie scène de jeu) ;
  `succes` d'une image débloque déjà un succès de YopD. Sauvegardes toutes faites et liste des succès : morceau 5.
- YopD a **4 langues** pour ses textes (français, anglais, portugais, russe) : les textes du Novel sont écrits dans les 4.

Plus tard, seulement si des auteurs le demandent : un bouton « importer une histoire ink » (écrite sur ordinateur avec Inky).

- 13/12/2026, CONSIGNE DE L'UTILISATEUR : « Il faut utiliser les interfaces UI du moteur, ne pas perdre de temps à les dessiner ». Le menu du joueur de NovelMenuJeuYop.inl (boutons dessinés à la main) est À REFAIRE avec les objets d'interface du moteur (scène HUD « Menu du joueur » : ui_bouton, ui_panneau, ui_curseur, ui_defilement + nœuds). Garder : fichier projet.parties, 6 emplacements, sauvegarde auto, RepriseMj, volume. Proposition faite, « oui » reçu : FAIT (dépôt yopd).
- 13/12/2026 (suite) : LE MENU DU JOUEUR EST REFAIT EN VRAIE SCÈNE « Menu du joueur » (HUD) ajoutée à tout projet Novel, faite avec les objets d'interface du moteur (boutons, panneaux, curseurs, listes) et des nœuds ordinaires : l'auteur du jeu peut la modifier comme n'importe quelle scène. Contenu : boutons Menu et Auto, volume Musique et Sons (curseurs), Historique, Sauvegarder / Charger (6 emplacements), Fermer. 3 nœuds nouveaux : « Lecture auto », « Liste de l'histoire », « Partie dans un emplacement » ; « Volume général » peut viser Tout, la Musique ou les Sons. 4 corrections du moteur au passage (doigt déjà posé sous un élément qui apparaît, textes des boutons du HUD cachés, hauteur des lignes des listes dans le HUD, liste sans ligne choisie). Sur la carte de l'histoire, le menu est rangé à part (étiquette « HUD », sans flèche, jamais « Départ »). Sans APK, photos envoyées, pas encore validé. Détails : NOVEL.md du dépôt yopd.
- 13/12/2026 (soir) : ◀ (phrase d'avant, même dans la scène d'avant), ▶▶ (passer vite ce qui est déjà lu, s'arrête sur une phrase nouvelle) et une scène « Écran titre » (nom du jeu, Continuer, Nouvelle partie, Charger, Quitter), devenue la scène de départ des projets Novel, tout avec les objets d'interface du moteur. ESSAI 161 FABRIQUÉ et envoyé (à essayer). Prochain essai : 162.
- 13/12/2026 (soir) : RETOURS DE L'UTILISATEUR SUR L'ESSAI 161 (notés, à corriger dans un autre chat : A25 de `URGENCES.md` du dépôt yopd,
  captures dans `Doc/retours/`) : boutons de la carte de l'histoire hors charte et gênants (→ panneau déplaçable), carte pas sur tout
  l'écran et sans zoom à deux doigts, flèches qui ne suivent pas une vignette déplacée, boutons qui font défiler des choix (→ listes
  déroulantes, vérifier toutes les petites fenêtres), bouton « Narrateur » (personnages) à ajouter dans la barre du bas.
- 13/12/2026 (soir) : RETOURS DE L'ESSAI 161 CORRIGÉS, sans APK (A25 de `URGENCES.md` du dépôt yopd) : la carte prend tout l'écran,
  zoom à deux doigts, les 6 boutons sont dans une fenêtre « Scènes » flottante et repliable (boutons de la charte), les flèches suivent
  la vignette qu'on glisse ; LISTES DÉROULANTES dans les fenêtres Dialogue, Suite, Ambiance et Style ; bouton **« Personnages »** à gauche de
  « Dialogue » : le narrateur (nom ou « sans nom », couleur du nom) et les personnages de toute l'histoire (nom, couleur, image, « Placer »).
- 13/12/2026 (nuit) : menu du joueur PLUS DISCRET (A26) : un seul bouton « ••• » en haut à gauche, qui montre ou cache Menu, ◀, Auto, ▶▶.
  Sur la carte : toucher la flèche ▶ d'une vignette = « Enlever un fil » (avec confirmation).
- 14/12/2026 (A27, signalé par un testeur russophone) : sur l'écran titre, « Charger » laissait voir les textes des boutons par-dessus la
  liste des parties : corrigé pour tout YopD (le texte d'un bouton se range selon l'ordre des objets) ; « Scène 1 » traduit à la création.
- 16/12/2026 (A28, même testeur) : l'image choisie pour un personnage n'était pas gardée, « Placer » restait gris : corrigé ; le bouton
  « Suite » de la barre du bas était traduit comme la main de poker (« Стрит ») : maintenant « Дальше » / « Next ».
- 18/12/2026 : **bouton « Cacher »** dans la barre ouverte par « ••• » (nouveau nœud Novel « Cacher le dialogue ») : la bande de texte,
  les réponses, les Bulles et tous les boutons du menu disparaissent, on voit l'image en entier ; rien n'avance ; un toucher fait tout
  revenir sans faire passer la phrase. Un projet « debout » : la barre passe sur deux rangées. Fenêtre « Personnages » en russe : le X
  rouge n'est plus caché par la barre de défilement. Sans APK : pour l'ESSAI 189 (dernier essai fabriqué : 188).
  Limite : un projet Novel créé avant n'a pas le bouton (le menu du joueur est ajouté une seule fois, à la création du projet).
- POINTS EN ATTENTE (18/12, rien n'est choisi) : des fins différentes sans nœud (flèche « selon une variable » et « Donne » sur une
  réponse, photos de la fenêtre « Suite » d'abord), succès et galerie, un exemple en ligne nouvelle façon qui remplace `essai_novel`,
  essayer un vrai jeu Novel exporté (APK) sur un téléphone, puis le grand ménage du code de l'ancien éditeur.
