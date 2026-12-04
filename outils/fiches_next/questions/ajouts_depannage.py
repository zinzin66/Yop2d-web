# Ajouts à la page « Mon jeu ne marche pas » (depannage) pour Yop2D Next : fiches D-4, D-5, D-6, D-8, D-9, D-10, D-11,
# D-12, D-14 à D-22 de PROPOSITION_FICHES.md (partie 19). Voir CONSIGNES.md. Seulement des paires h2 + bloc « ul ».
T = {}
T["fr"] = {
 "blocs": [
  ["h2", "Mon animation ne se joue pas", "animation-ne-se-joue-pas"],
  ["bloc", [["ul", [
    "Dans **{N:Jouer l'animation}**, choisis l'**{N:Animation}**. Sinon, Yop2D écrit en bas de l'écran **{N:« Jouer l'animation » : aucune animation choisie.}** Une animation supprimée ou renommée donne **{N:Animation introuvable :}**",
    "Elle se joue **une seule fois**, puis reste sur sa dernière image : mets **En boucle (oui / non)** sur **oui** (pour une marche, une flamme…).",
    "Deux nœuds qui lancent chacun **une animation différente à chaque image** la font repartir sans cesse à sa première image : lance-la une fois, au moment où le mouvement change. Vérifie aussi **{N:①  Sur quoi ?}** : le nœud doit viser le bon objet.",
    "Un personnage avec un comportement (plateforme, patrouille…) change d'animation tout seul, d'après leur nom (**{N:Animations automatiques}**). Ton animation passe avant tant qu'elle tourne. Voir [L'animation selon le mouvement](guide:faire-animations).",
    "Pour un modèle 3D importé : **{N:Jouer une animation du modèle (3D)}**."]]]],
  ["h2", "Ma musique ne s'arrête pas, recommence ou joue deux fois", "musique-ne-s-arrete-pas"],
  ["bloc", [["ul", [
    "La musique **continue quand tu changes de scène** : c'est voulu. Pour la couper : **{N:Arrêter la musique}**, juste avant de changer de scène ou dans **{N:Au démarrage}** de la scène suivante.",
    "**{N:Jouer la musique}** repart toujours **du début**. Sous **{N:À chaque image}**, elle recommence sans arrêt : mets-la sous **{N:Au démarrage}**.",
    "Si chaque scène lance la même musique (ou après **{N:Recommencer la scène}**), elle repart du début : lance-la une seule fois, dans la première scène.",
    "Deux musiques en même temps ? Une a sans doute été lancée avec **{N:Jouer un son}** : les sons se superposent. Avec **{N:Jouer la musique}**, une seule musique joue : la nouvelle remplace l'ancienne.",
    "Voir [Une musique de fond en boucle](guide:faire-musique)."]]]],
  ["h2", "Je n'entends pas mon son", "son-ne-s-entend-pas"],
  ["bloc", [["ul", [
    "Monte le volume du téléphone avec ses boutons, pendant le jeu (le volume des médias, pas celui de la sonnerie).",
    "Regarde le **Volume** du nœud (**{N:Jouer un son}**, **{N:Jouer la musique}**) : 0 = muet, 100 = plein.",
    "Le message **{N:Aucun fichier son choisi.}** ou **{N:Son introuvable ou illisible :}** apparaît ? Choisis le son à nouveau. Le jeu lit les fichiers .ogg, .mp3 et .wav.",
    "En 3D, le son d'un objet (partie **{N:SON AUTOUR DE LUI}** de l'Inspecteur) ne s'entend que près de lui : augmente **{N:S'entend jusqu'à (mètres)}**.",
    "Pendant **{N:Mettre le jeu en pause}**, la musique attend **{N:Reprendre le jeu}**. Jeu web : voir « Mon jeu web ne fait pas de son », plus bas."]]]],
  ["h2", "Ma variable a une valeur bizarre", "variable-valeur-bizarre"],
  ["bloc", [["ul", [
    "Tu as écrit un **mot** comme valeur (dans **{N:Modifier une variable}**) ? Si ce mot est aussi le nom d'une variable, d'un objet ou un mot connu de Yop2D (comme `jeu`), Yop2D le **calcule** au lieu de garder le mot. Écris le texte entre guillemets : `\"fini\"`.",
    "Une variable **{N:Nombre entier}** arrondit : 2,5 devient 3. Pour garder la virgule, choisis **{N:Nombre à virgule}** (touche la variable dans **{N:VARIABLES DU JEU}**).",
    "Un mot ne rentre pas dans une variable nombre : elle garde 0, et Yop2D le dit en bas de l'écran. Pour un prénom ou un message, choisis **{N:Texte}**.",
    "Une variable du jeu et une variable d'un objet ont le même nom ? Le nœud qui vise l'objet change celle de l'objet. Voir « Variable du jeu ou variable d'un objet ? » dans [Quelle différence entre… ?](guide:differences).",
    "Pour suivre sa valeur pendant le jeu : **{N:Noter dans le journal (pour déboguer)}**, puis **{N:Menu}** → **{N:Journal}**."]]]],
  ["h2", "Mon ennemi tombe dans le vide", "ennemi-tombe-dans-le-vide"],
  ["bloc", [["ul", [
    "Donne-lui le comportement **{N:Patrouille (va-et-vient)}** (bouton **{N:⚙ Comportement de l'objet}**) : il fait demi-tour tout seul au bord de son sol et contre un mur. Ça marche aussi sur une **{N:Zone à plusieurs points}**.",
    "Il repère le bord sur les objets **{N:Sol / mur}** : pose-le sur une plateforme qui a ce comportement.",
    "Pose-le **sur son sol** dès le départ : en l'air, il ne marche pas avant d'avoir atterri.",
    "Un ennemi déplacé par des nœuds (**{N:Avancer en continu}**, **{N:Pousser un objet}**, **{N:Glisser vers}**…) ne regarde pas le vide : il tombe. Les nœuds passent avant le comportement.",
    "Mode d'emploi : [Un ennemi qui fait des allers-retours](guide:faire-patrouille)."]]]],
  ["h2", "Mes objets ne sont pas au même endroit sur un autre téléphone", "autre-telephone"],
  ["bloc", [["ul", [
    "Les écrans n'ont pas tous la même forme. Va dans **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}**.",
    "**{N:Garder la forme}** : tout reste à sa place, avec des bandes noires si l'écran est plus allongé. **{N:Étirer}** : tout l'écran, mais les images peuvent être un peu déformées.",
    "**{N:Remplir}** : tout l'écran, sans rien déformer ; le décor continue sur les côtés. Mets du décor au-delà des pointillés.",
    "Avec **{N:Remplir}**, un bouton ou un score doit rester dans son coin : touche-le, puis dans l'Inspecteur **{N:Coller au bord de l'écran}** et choisis la flèche de son coin (↖, ↗…)."]]]],
  ["h2", "Mon jeu 3D rame (il est lent, il saccade)", "jeu-3d-lent"],
  ["bloc", [["ul", [
    "Touche la jauge **{N:Charge}** de l'éditeur 3D : elle dit ce qui pèse le plus dans la scène. **{N:Tester mon appareil}** la rend plus juste.",
    "**{N:Vue}** → **{N:Réglages de la scène 3D…}** : **{N:NIVEAU DE QUALITÉ}** sur **{N:Bas}**, **{N:OMBRES}** sur **{N:Aucune}**, **{N:DISTANCE D'AFFICHAGE}** sur **{N:Proche}**, **{N:LUMIÈRE}** sur **{N:Simple (rapide)}**. **{N:Limiter à 30 images par seconde}** rend le jeu plus régulier.",
    "Mets moins de **personnages animés** (ce sont les plus lourds) et de lumières. Un modèle importé très détaillé peut peser autant que des dizaines de décors.",
    "Pour tes joueurs : **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Qualité de l'image 3D}** → **{N:Bouton ⚙ du joueur (scènes 3D)}**, ou le nœud **{N:Changer la qualité 3D}** dans ton menu d'options."]]]],
  ["h2", "J'ai le message « Nom inconnu dans une formule »", "nom-inconnu-formule"],
  ["bloc", [["ul", [
    "Le message complet : **{N:Nom inconnu dans une formule (objet ou variable supprimé ou renommé ?) :}** suivi du nom qui pose problème et de la formule. Il s'affiche en bas de l'écran et dans le **{N:Journal}**.",
    "Le nom doit être écrit **exactement** comme la variable ou l'objet, majuscules comprises (`Score` n'est pas `score`). Vérifie qu'il existe encore : **{N:VARIABLES DU JEU}**, liste des objets de la scène.",
    "Un **texte** dans une formule va **entre guillemets** : `=\"Bravo \" + prenom`. Sans guillemets, Bravo est pris pour un nom de variable.",
    "Dans une formule, un nom d'objet s'écrit **sans espace ni accent** : renomme l'objet « Mon héros » en `heros`.",
    "Seuls les objets de la scène ouverte et du HUD sont trouvés : pas ceux d'une autre scène."]]]],
  ["h2", "J'ai le message « Des nœuds tournent en rond sans Attendre »", "noeuds-tournent-en-rond"],
  ["bloc", [["ul", [
    "Le message complet : **{N:Des nœuds tournent en rond sans « Attendre » : la chaîne a été arrêtée.}** Un fil revient vers un nœud d'avant, sans **{N:Attendre}** entre les deux : cette chaîne tournerait sans fin et figerait l'écran. Yop2D l'arrête, le reste du jeu continue.",
    "Ajoute un **{N:Attendre}** dans la boucle, ou mieux : utilise **{N:Répéter}** (voir [Un minuteur](guide:faire-minuteur)). Pour agir tout le temps, **{N:À chaque image}** existe déjà.",
    "Message proche : « Les nœuds faisaient trop de travail d'un coup… ». Trop de tours d'un coup (deux **{N:Pour chaque objet (d'un tag)}** l'un dans l'autre…) : fais moins de tours, ou ajoute un **{N:Attendre}**.",
    "**{N:Trop d'événements qui s'appellent les uns les autres (boucle arrêtée).}** : deux **{N:Quand un événement est appelé}** se lancent l'un l'autre avec **{N:Appeler un événement}**."]]]],
  ["h2", "Mon modèle 3D importé est tout blanc ou invisible", "modele-3d-blanc"],
  ["bloc", [["ul", [
    "Le plus sûr : un fichier **.glb**, qui contient le modèle **et** ses images (textures). **{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Importer un modèle 3D}**.",
    "Un **.obj** ou un **.gltf** a besoin des fichiers rangés à côté de lui (.mtl, images) : importe un **.zip** qui contient le modèle ET ses images.",
    "Message **{N:Fichier 3D illisible}** : le fichier est abîmé ou incomplet. Exporte-le à nouveau en .glb (Blender, Sketchfab…). Un modèle de plus de 40 Mo n'est pas ouvert.",
    "Invisible ? Il est peut-être minuscule ou géant (voir la question suivante). **{N:Vue}** → **{N:Recentrer sur les objets}** ramène la vue sur la scène."]]]],
  ["h2", "Mon modèle 3D est énorme ou minuscule", "modele-3d-taille"],
  ["bloc", [["ul", [
    "Un modèle importé garde la taille choisie par celui qui l'a fabriqué. Touche-le, puis **{N:Taille}** dans la barre du bas, ou les nombres de **{N:Taille}** dans l'Inspecteur.",
    "Pendant le jeu : nœud **{N:Taille (3D)}**.",
    "Yop2D prévient quand un modèle est **très détaillé** (beaucoup de triangles) : il ralentira le jeu. Prends une version plus simple (« low poly »)."]]]],
  ["h2", "Mon personnage 3D avance de dos (ou de côté)", "perso-3d-de-dos"],
  ["bloc", [["ul", [
    "Le modèle a été fabriqué tourné dans un autre sens. Touche-le : dans l'Inspecteur, partie **{N:Devant du modèle}**, essaie **{N:Derrière}**, **{N:Gauche}** ou **{N:Droite}** jusqu'à ce qu'il marche droit devant lui.",
    "Ce réglage existe pour les modèles 3D importés."]]]],
  ["h2", "Mon objet physique traverse le mur", "physique-traverse-le-mur"],
  ["bloc", [["ul", [
    "Le mur doit bloquer : comportement **{N:Sol / mur}**, une **{N:Zone à plusieurs points}**, des tuiles solides, ou un objet **{N:Physique réaliste}** de type **{N:Fixe (sol, mur, support)}**. Un simple décor ne bloque rien.",
    "Objet très rapide (balle, boulet) : dans **{N:⚙ Comportement de l'objet}**, coche **{N:Objet très rapide (ne traverse jamais un mur fin)}**.",
    "**{N:Fantôme (on passe à travers, mais il sent les contacts)}** doit être décoché.",
    "**{N:Déplacer un objet}** et **{N:Glisser vers}** posent l'objet où ils veulent, même dans un mur. Pour le faire avancer en respectant les murs : **{N:Pousser (force physique)}**."]]]],
  ["h2", "Je n'arrive pas à viser une copie", "copies-meme-nom"],
  ["bloc", [["ul", [
    "Une copie prend le nom de son modèle, suivi de « _clone_ » et d'un numéro : chaque copie a un nom différent, mais tu ne le connais pas à l'avance.",
    "Ne vise pas une copie par son nom. Vise-les par leur **tag** (les copies gardent celui du modèle) : **{N:Tags (tous les objets de ce tag)}**.",
    "Juste après **{N:Créer un objet}** ou **{N:Faire apparaître une copie sur un objet}**, le nœud suivant peut viser **{N:L'objet impliqué (l'objet touché)}** : c'est la copie qui vient d'apparaître.",
    "Pour agir sur chaque copie, l'une après l'autre : **{N:Pour chaque objet (d'un tag)}**."]]]],
  ["h2", "Mon jeu (APK) ne s'installe pas", "apk-ne-s-installe-pas"],
  ["bloc", [["ul", [
    "Android demande d'**autoriser l'installation** depuis l'application qui ouvre le fichier (Fichiers, Chrome…) : accepte, c'est normal pour un jeu qui ne vient pas de Google Play. Play Protect peut aussi prévenir : choisis d'installer quand même.",
    "La mise à jour est refusée ? Le jeu déjà installé a été signé avec une autre clé (une autre tablette, ou avant de réinstaller Yop2D Next). Reprends ta clé sauvegardée (**{N:Menu}** → **{N:Créer le jeu}** → **{N:Ma clé de signature}** → **{N:Reprendre ma clé}**), puis refais le jeu. Sans sauvegarde, désinstalle d'abord l'ancien jeu (ses sauvegardes seront perdues).",
    "Pour une mise à jour, le **{N:Numéro de version du jeu}** ne doit jamais être plus petit que celui du jeu installé : monte-le (1.1, 1.2…) à chaque nouvelle version.",
    "Mode d'emploi : [Créer l'APK](guide:faire-apk)."]]]],
  ["h2", "Mon jeu web ne fait pas de son", "jeu-web-sans-son"],
  ["bloc", [["ul", [
    "Les navigateurs **attendent que le joueur touche l'écran** avant de jouer un son. Une musique lancée dès **{N:Au démarrage}** peut rester muette.",
    "Commence par un écran titre avec un bouton « Jouer » : la musique lancée après ce toucher s'entend tout de suite. Voir [Un écran titre](guide:faire-ecran-titre).",
    "Ouvre le jeu avec **Chrome**, vérifie le volume du téléphone, et que l'onglet n'est pas en sourdine."]]]],
  ["h2", "Je ne trouve plus un objet dans la scène", "objet-introuvable"],
  ["bloc", [["ul", [
    "Panneau **{N:RESSOURCES}**, liste des objets de la scène : touche son nom. L'objet est choisi et l'Inspecteur montre ses réglages : change **X** et **Y** pour le ramener dans l'écran du jeu.",
    "Beaucoup d'objets ? Écris une partie du nom dans **{N:Filtrer les objets}** (la case apparaît à partir de 6 objets).",
    "**{N:Vue}** → **{N:Recentrer sur l'écran du jeu}** (en 3D : **{N:Recentrer sur les objets}**) ramène la vue.",
    "L'œil barré à droite de son nom = **{N:Visible en jeu}** décoché : l'objet est pâle dans l'éditeur et caché pendant le jeu.",
    "Il n'est pas dans la liste ? Il est peut-être dans une autre scène (**{N:SCÈNES}**), ou dans la scène du HUD."]]]]
 ]
}
T["en"] = {
 "blocs": [
  ["h2", "My animation doesn't play", "animation-ne-se-joue-pas"],
  ["bloc", [["ul", [
    "In **{N:Jouer l'animation}**, choose the **{N:Animation}**. Otherwise, Yop2D writes at the bottom of the screen: **{N:« Jouer l'animation » : aucune animation choisie.}** A deleted or renamed animation gives **{N:Animation introuvable :}**",
    "It plays **only once**, then stays on its last picture: set **Loop (yes / no)** to **yes** (for walking, a flame…).",
    "Two nodes that each start **a different animation on every frame** keep sending it back to its first picture: start it once, when the movement changes. Also check **{N:①  Sur quoi ?}**: the node must target the right object.",
    "A character with a behaviour (platformer, patrol…) changes animation by itself, based on their names (**{N:Animations automatiques}**). Your animation comes first while it is playing. See [Animation that follows the movement](guide:faire-animations).",
    "For an imported 3D model: **{N:Jouer une animation du modèle (3D)}**."]]]],
  ["h2", "My music won't stop, starts over or plays twice", "musique-ne-s-arrete-pas"],
  ["bloc", [["ul", [
    "The music **keeps playing when you change scene**: that is on purpose. To stop it: **{N:Arrêter la musique}**, just before changing scene or in **{N:Au démarrage}** of the next scene.",
    "**{N:Jouer la musique}** always starts **from the beginning**. Under **{N:À chaque image}**, it starts over all the time: put it under **{N:Au démarrage}**.",
    "If every scene starts the same music (or after **{N:Recommencer la scène}**), it starts over: start it only once, in the first scene.",
    "Two musics at the same time? One was probably started with **{N:Jouer un son}**: sounds play on top of each other. With **{N:Jouer la musique}**, only one music plays: the new one replaces the old one.",
    "See [Looping background music](guide:faire-musique)."]]]],
  ["h2", "I can't hear my sound", "son-ne-s-entend-pas"],
  ["bloc", [["ul", [
    "Turn up the phone volume with its buttons, during the game (the media volume, not the ringtone volume).",
    "Check the node's **Volume** (**{N:Jouer un son}**, **{N:Jouer la musique}**): 0 = silent, 100 = full.",
    "Do you see the message **{N:Aucun fichier son choisi.}** or **{N:Son introuvable ou illisible :}**? Choose the sound again. The game plays .ogg, .mp3 and .wav files.",
    "In 3D, an object's sound (the **{N:SON AUTOUR DE LUI}** part of the Inspector) can only be heard near it: increase **{N:S'entend jusqu'à (mètres)}**.",
    "During **{N:Mettre le jeu en pause}**, the music waits for **{N:Reprendre le jeu}**. Web game: see \"My web game has no sound\", further down."]]]],
  ["h2", "My variable has a strange value", "variable-valeur-bizarre"],
  ["bloc", [["ul", [
    "Did you write a **word** as the value (in **{N:Modifier une variable}**)? If that word is also the name of a variable, of an object, or a word Yop2D knows (like `jeu`), Yop2D **calculates** it instead of keeping the word. Put the text between quotes: `\"fini\"`.",
    "A **{N:Nombre entier}** variable rounds: 2.5 becomes 3. To keep decimals, choose **{N:Nombre à virgule}** (touch the variable in **{N:VARIABLES DU JEU}**).",
    "A word does not fit in a number variable: it keeps 0, and Yop2D says so at the bottom of the screen. For a first name or a message, choose **{N:Texte}**.",
    "A game variable and an object's variable have the same name? The node that targets the object changes the object's one. See \"Game variable or object variable?\" in [What is the difference between…?](guide:differences).",
    "To watch its value during the game: **{N:Noter dans le journal (pour déboguer)}**, then **{N:Menu}** → **{N:Journal}**."]]]],
  ["h2", "My enemy falls into the void", "ennemi-tombe-dans-le-vide"],
  ["bloc", [["ul", [
    "Give it the **{N:Patrouille (va-et-vient)}** behaviour (button **{N:⚙ Comportement de l'objet}**): it turns around by itself at the edge of its ground and against a wall. It also works on a **{N:Zone à plusieurs points}**.",
    "It finds the edge on **{N:Sol / mur}** objects: put it on a platform that has this behaviour.",
    "Put it **on its ground** from the start: in the air, it does not walk until it has landed.",
    "An enemy moved by nodes (**{N:Avancer en continu}**, **{N:Pousser un objet}**, **{N:Glisser vers}**…) does not look at the void: it falls. Nodes come before the behaviour.",
    "How to: [An enemy that walks back and forth](guide:faire-patrouille)."]]]],
  ["h2", "My objects are not in the same place on another phone", "autre-telephone"],
  ["bloc", [["ul", [
    "Screens do not all have the same shape. Go to **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}**.",
    "**{N:Garder la forme}**: everything stays in place, with black bars if the screen is longer. **{N:Étirer}**: the whole screen, but pictures can be a little stretched.",
    "**{N:Remplir}**: the whole screen, without stretching anything; the background goes on at the sides. Put some background beyond the dotted lines.",
    "With **{N:Remplir}**, a button or a score must stay in its corner: touch it, then in the Inspector **{N:Coller au bord de l'écran}** and choose the arrow of its corner (↖, ↗…)."]]]],
  ["h2", "My 3D game is slow (it lags, it stutters)", "jeu-3d-lent"],
  ["bloc", [["ul", [
    "Touch the **{N:Charge}** gauge of the 3D editor: it tells you what weighs the most in the scene. **{N:Tester mon appareil}** makes it more accurate.",
    "**{N:Vue}** → **{N:Réglages de la scène 3D…}**: **{N:NIVEAU DE QUALITÉ}** on **{N:Bas}**, **{N:OMBRES}** on **{N:Aucune}**, **{N:DISTANCE D'AFFICHAGE}** on **{N:Proche}**, **{N:LUMIÈRE}** on **{N:Simple (rapide)}**. **{N:Limiter à 30 images par seconde}** makes the game smoother.",
    "Use fewer **animated characters** (they are the heaviest) and fewer lights. A very detailed imported model can weigh as much as dozens of scenery pieces.",
    "For your players: **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Qualité de l'image 3D}** → **{N:Bouton ⚙ du joueur (scènes 3D)}**, or the **{N:Changer la qualité 3D}** node in your options menu."]]]],
  ["h2", "I get the message \"Unknown name in a formula\"", "nom-inconnu-formule"],
  ["bloc", [["ul", [
    "The full message: **{N:Nom inconnu dans une formule (objet ou variable supprimé ou renommé ?) :}** followed by the name that causes the problem and the formula. It shows at the bottom of the screen and in the **{N:Journal}**.",
    "The name must be written **exactly** like the variable or the object, capital letters included (`Score` is not `score`). Check that it still exists: **{N:VARIABLES DU JEU}**, list of the scene's objects.",
    "A **text** in a formula goes **between quotes**: `=\"Bravo \" + prenom`. Without quotes, Bravo is taken for a variable name.",
    "In a formula, an object name is written **without spaces or accents**: rename the object \"My hero\" to `heros`.",
    "Only the objects of the open scene and of the HUD are found: not those of another scene."]]]],
  ["h2", "I get the message \"Nodes are looping without a Wait\"", "noeuds-tournent-en-rond"],
  ["bloc", [["ul", [
    "The full message: **{N:Des nœuds tournent en rond sans « Attendre » : la chaîne a été arrêtée.}** A wire goes back to an earlier node, with no **{N:Attendre}** in between: this chain would run forever and freeze the screen. Yop2D stops it, the rest of the game goes on.",
    "Add a **{N:Attendre}** in the loop, or better: use **{N:Répéter}** (see [A timer](guide:faire-minuteur)). To act all the time, **{N:À chaque image}** already exists.",
    "A similar message: \"The nodes were doing too much work at once…\". Too many rounds at once (two **{N:Pour chaque objet (d'un tag)}** inside each other…): do fewer rounds, or add a **{N:Attendre}**.",
    "**{N:Trop d'événements qui s'appellent les uns les autres (boucle arrêtée).}**: two **{N:Quand un événement est appelé}** start each other with **{N:Appeler un événement}**."]]]],
  ["h2", "My imported 3D model is all white or invisible", "modele-3d-blanc"],
  ["bloc", [["ul", [
    "The safest: a **.glb** file, which holds the model **and** its pictures (textures). **{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Importer un modèle 3D}**.",
    "An **.obj** or a **.gltf** needs the files stored next to it (.mtl, pictures): import a **.zip** that holds the model AND its pictures.",
    "Message **{N:Fichier 3D illisible}**: the file is damaged or incomplete. Export it again as .glb (Blender, Sketchfab…). A model over 40 MB is not opened.",
    "Invisible? It may be tiny or huge (see the next question). **{N:Vue}** → **{N:Recentrer sur les objets}** brings the view back to the scene."]]]],
  ["h2", "My 3D model is huge or tiny", "modele-3d-taille"],
  ["bloc", [["ul", [
    "An imported model keeps the size chosen by whoever made it. Touch it, then **{N:Taille}** in the bottom bar, or the **{N:Taille}** numbers in the Inspector.",
    "During the game: the **{N:Taille (3D)}** node.",
    "Yop2D warns you when a model is **very detailed** (lots of triangles): it will slow the game down. Take a simpler version (\"low poly\")."]]]],
  ["h2", "My 3D character walks backwards (or sideways)", "perso-3d-de-dos"],
  ["bloc", [["ul", [
    "The model was made facing another way. Touch it: in the Inspector, **{N:Devant du modèle}** part, try **{N:Derrière}**, **{N:Gauche}** or **{N:Droite}** until it walks straight ahead.",
    "This setting exists for imported 3D models."]]]],
  ["h2", "My physics object goes through the wall", "physique-traverse-le-mur"],
  ["bloc", [["ul", [
    "The wall must block: **{N:Sol / mur}** behaviour, a **{N:Zone à plusieurs points}**, solid tiles, or a **{N:Physique réaliste}** object of type **{N:Fixe (sol, mur, support)}**. Plain scenery blocks nothing.",
    "Very fast object (bullet, cannonball): in **{N:⚙ Comportement de l'objet}**, tick **{N:Objet très rapide (ne traverse jamais un mur fin)}**.",
    "**{N:Fantôme (on passe à travers, mais il sent les contacts)}** must be unticked.",
    "**{N:Déplacer un objet}** and **{N:Glisser vers}** put the object wherever they want, even inside a wall. To move it forward while respecting walls: **{N:Pousser (force physique)}**."]]]],
  ["h2", "I can't target a copy", "copies-meme-nom"],
  ["bloc", [["ul", [
    "A copy takes the name of its model, followed by \"_clone_\" and a number: each copy has a different name, but you don't know it in advance.",
    "Do not target a copy by its name. Target them by their **tag** (copies keep the model's tag): **{N:Tags (tous les objets de ce tag)}**.",
    "Right after **{N:Créer un objet}** or **{N:Faire apparaître une copie sur un objet}**, the next node can target **{N:L'objet impliqué (l'objet touché)}**: it is the copy that just appeared.",
    "To act on each copy, one after the other: **{N:Pour chaque objet (d'un tag)}**."]]]],
  ["h2", "My game (APK) won't install", "apk-ne-s-installe-pas"],
  ["bloc", [["ul", [
    "Android asks you to **allow installing** from the app that opens the file (Files, Chrome…): accept, it is normal for a game that does not come from Google Play. Play Protect may warn you too: choose to install anyway.",
    "The update is refused? The game already installed was signed with another key (another tablet, or before reinstalling Yop2D Next). Restore your saved key (**{N:Menu}** → **{N:Créer le jeu}** → **{N:Ma clé de signature}** → **{N:Reprendre ma clé}**), then make the game again. Without a saved key, uninstall the old game first (its saves will be lost).",
    "For an update, the **{N:Numéro de version du jeu}** must never be smaller than the installed game's: raise it (1.1, 1.2…) for each new version.",
    "How to: [Creating the APK](guide:faire-apk)."]]]],
  ["h2", "My web game has no sound", "jeu-web-sans-son"],
  ["bloc", [["ul", [
    "Browsers **wait for the player to touch the screen** before playing any sound. A music started right at **{N:Au démarrage}** may stay silent.",
    "Start with a title screen with a \"Play\" button: a music started after that touch is heard right away. See [A title screen](guide:faire-ecran-titre).",
    "Open the game with **Chrome**, check the phone volume, and that the tab is not muted."]]]],
  ["h2", "I can't find an object in the scene anymore", "objet-introuvable"],
  ["bloc", [["ul", [
    "**{N:RESSOURCES}** panel, list of the scene's objects: touch its name. The object is selected and the Inspector shows its settings: change **X** and **Y** to bring it back into the game screen.",
    "Lots of objects? Type part of the name in **{N:Filtrer les objets}** (the box appears from 6 objects).",
    "**{N:Vue}** → **{N:Recentrer sur l'écran du jeu}** (in 3D: **{N:Recentrer sur les objets}**) brings the view back.",
    "A crossed-out eye to the right of its name = **{N:Visible en jeu}** unticked: the object is pale in the editor and hidden during the game.",
    "It is not in the list? It may be in another scene (**{N:SCÈNES}**), or in the HUD scene."]]]]
 ]
}
