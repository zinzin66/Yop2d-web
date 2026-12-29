"""Page « Les bases avec les nœuds » (YopNext), langue : fr. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "Les bases avec les nœuds"
MENU = "Les bases avec les nœuds"
SOUS_TITRE = "Des mini fiches : une image, quelques nœuds, les réglages. C'est tout."
DESCRIPTION = "Mini fiches pour débuter dans YopNext : déplacer un objet, sauter, score, vies, changer de scène, jouer un son… Une image des nœuds reliés et leurs réglages."
DEPUIS = "Les noms **btn1**, **player**, **piece**… sont des exemples : prends les noms de tes objets."
PIED = "YopNext · Les bases avec les nœuds"
BLOCS = [

 ('h2', "Déplacer un objet avec un bouton", 'deplacer-bouton'),
 ('p', "À chaque appui sur **btn1**, **player** avance d'un mètre vers la droite."),
 ('img', 'bases/{langue}/deplacer_bouton.png', "{N:Au clic sur un objet} → {N:Déplacer de}"),
 ('ul', [
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Déplacer de}** : choisis **player**, **{N:X en plus}** = 1, **{N:Y en plus}** = 0.",
 ]),
 ('tip', "Vers la gauche : X = -1. Vers le haut : X = 0 et Y = 1. Les distances sont en mètres : avec 10, l'objet sortirait vite de l'écran."),

 ('h2', "Avancer tant qu'on appuie", 'tenir'),
 ('p', "**player** avance tant que le doigt reste sur **btn1**, et s'arrête quand on le lève."),
 ('img', 'bases/{langue}/tenir.png', "{N:Au clic sur un objet} → {N:Avancer} · {N:Fin de clic sur un objet} → {N:Arrêter}"),
 ('ul', [
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Avancer}** : choisis **player**, 3 m/s.",
  "**{N:Fin de clic sur un objet}** : choisis **btn1**.",
  "**{N:Arrêter}** : choisis **player**.",
 ]),
 ('tip', "Ce sont deux petites suites séparées. Pour aller vers la gauche, mets -3."),

 ('h2', "Sauter avec un bouton", 'sauter'),
 ('p', "À chaque appui sur **btn1**, **player** saute."),
 ('img', 'bases/{langue}/sauter.png', "{N:Au clic sur un objet} → {N:Sauter}"),
 ('ul', [
  "**Avant** : le comportement de **player** est **{N:Tombe (gravité)}**, celui du sol est **{N:Solide (ne bouge pas)}**.",
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Sauter}** : choisis **player**, 2 m.",
 ]),
 ('tip', "Avec le [comportement](guide:comportement) **{N:Personnage de plateforme}**, le bouton de saut est déjà là : aucun nœud à poser."),

 ('h2', "Afficher le score", 'afficher-score'),
 ('p', "Chaque appui sur **btn1** ajoute 1 point, et le texte à l'écran se met à jour tout seul."),
 ('img', 'bases/{langue}/afficher_score.png', "{N:Au clic sur un objet} → {N:Ajouter à variable}"),
 ('ul', [
  "**Avant** : crée une variable **score**, un nombre entier qui part de 0 ([comment faire](guide:variables)).",
  "**{N:Texte}** : pose un objet **{N:Texte}** et écris dedans `Score : {score}`. Pendant le jeu, `{score}` devient le nombre. Aucun nœud pour ça !",
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Ajouter à variable}** : choisis **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Cela marche avec toutes tes variables, par exemple `Vies : {vies}`."),

 ('h2', "Ramasser une pièce", 'ramasser'),
 ('p', "Quand **player** touche une pièce, elle disparaît et le score augmente de 1. Ces 3 nœuds servent pour toutes les pièces."),
 ('img', 'bases/{langue}/ramasser.png', "{N:Quand touche un tag} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**Avant** : dans les réglages de chaque pièce, écris **piece** dans la case **{N:Tag}**. Un tag est une étiquette commune à plusieurs objets.",
  "**{N:Quand touche un tag}** : choisis **player**, **{N:Tag}** = **piece**.",
  "**{N:Détruire}** : choisis **{N:L'objet concerné}**. C'est la pièce qui vient d'être touchée.",
  "**{N:Ajouter à variable}** : choisis **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Pour ajouter un bruit, relie **{N:Jouer un son}** à la suite."),

 ('h2', "Perdre une vie", 'perdre-vie'),
 ('p', "Quand **player** touche un ennemi, il perd une vie."),
 ('img', 'bases/{langue}/perdre_vie.png', "{N:Quand touche un tag} → {N:Ajouter à variable}"),
 ('ul', [
  "**Avant** : crée une variable **vies** qui part de 3, et écris **ennemi** dans la case **{N:Tag}** de chaque ennemi.",
  "**{N:Quand touche un tag}** : choisis **player**, **{N:Tag}** = **ennemi**.",
  "**{N:Ajouter à variable}** : choisis **vies**, **{N:Combien en plus}** = -1.",
 ]),
 ('tip', "Pour gagner une vie, c'est pareil avec 1 au lieu de -1."),

 ('h2', "Recommencer quand il n'y a plus de vies", 'recommencer'),
 ('p', "Dès que **vies** arrive à 0, le jeu recommence au début, avec toutes les vies."),
 ('img', 'bases/{langue}/recommencer.png', "{N:Variable changée} → {N:Si variable} → {N:Recommencer le jeu}"),
 ('ul', [
  "**{N:Variable changée}** : choisis **vies**.",
  "**{N:Si variable}** : choisis **vies**, **{N:est au plus}**, 0.",
 ]),
 ('tip', "Relie bien le dernier nœud à la sortie **{N:oui}**. Cette fiche va avec « Perdre une vie »."),

 ('h2', "Faire quelque chose quand le score vaut 10", 'score-10'),
 ('p', "Dès que **score** arrive à 10, un message s'affiche."),
 ('img', 'bases/{langue}/score_10.png', "{N:Variable changée} → {N:Si variable} → {N:Petit message}"),
 ('ul', [
  "**{N:Variable changée}** : choisis **score**.",
  "**{N:Si variable}** : choisis **score**, **{N:est égale à}**, 10.",
  "**{N:Petit message}** : **{N:Le texte}** = **Gagné !**",
 ]),
 ('tip', "Si le score peut passer de 9 à 12, choisis **{N:est au moins}** au lieu de **{N:est égale à}**. Relie bien le dernier nœud à la sortie **{N:oui}**."),

 ('h2', "Changer de scène", 'changer-scene'),
 ('p', "Un appui sur **btn1** ouvre une autre scène."),
 ('img', 'bases/{langue}/changer_scene.png', "{N:Au clic sur un objet} → {N:Aller à la scène}"),
 ('ul', [
  "**Avant** : crée la deuxième scène.",
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Aller à la scène}** : choisis **Niveau 2**.",
 ]),
 ('tip', "Pour un passage plus doux, prends le nœud **{N:Aller à la scène en fondu}**."),
 ('tip', "Dans l'éditeur, pour aller vite d'une scène à l'autre : touche le nom de la scène, en haut, puis touche **deux fois** la scène voulue. Elle s'ouvre et la fenêtre se ferme."),

 ('h2', "Cacher et montrer un objet", 'cacher-montrer'),
 ('p', "**btn1** cache **player**, **btn2** le fait revenir."),
 ('img', 'bases/{langue}/cacher_montrer.png', "{N:Au clic sur un objet} → {N:Cacher} · {N:Au clic sur un objet} → {N:Montrer}"),
 ('ul', [
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Cacher}** : choisis **player**.",
  "**{N:Au clic sur un objet}** : choisis **btn2**.",
  "**{N:Montrer}** : choisis **player**.",
 ]),
 ('tip', "Avec **{N:Détruire}**, l'objet disparaît pour de bon. Avec **{N:Cacher}**, il peut revenir."),

 ('h2', "Jouer un son", 'jouer-son'),
 ('p', "À chaque appui sur **btn1**, on entend un son."),
 ('img', 'bases/{langue}/jouer_son.png', "{N:Au clic sur un objet} → {N:Jouer un son}"),
 ('ul', [
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Jouer un son}** : choisis **{N:Pièce}**.",
 ]),
 ('tip', "Les sons que tu as ajoutés à ton projet sont dans la même liste."),

 ('h2', "Attendre, puis agir", 'attendre'),
 ('p', "2 secondes après l'appui sur **btn1**, **player** disparaît."),
 ('img', 'bases/{langue}/attendre.png', "{N:Au clic sur un objet} → {N:Attendre} → {N:Cacher}"),
 ('ul', [
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Attendre}** : 2 s.",
  "**{N:Cacher}** : choisis **player**.",
 ]),
 ('tip', "Pendant l'attente, le reste du jeu continue."),

 ('h2', "Tirer une balle", 'tirer'),
 ('p', "À chaque appui sur **btn1**, **player** tire une balle devant lui."),
 ('img', 'bases/{langue}/tirer.png', "{N:Au clic sur un objet} → {N:Tirer}"),
 ('ul', [
  "**Avant** : pose un objet **balle** hors de l'écran. C'est le modèle : chaque tir en fait une copie.",
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Tirer}** : choisis **player**, **balle**, 8 m/s.",
 ]),
 ('tip', "Dans **{N:Tirer}**, on choisit d'abord celui qui tire, puis la balle. La balle disparaît toute seule quand elle sort de l'écran."),

 ('h2', "Détruire un ennemi avec une balle", 'toucher-ennemi'),
 ('p', "Quand une balle touche un ennemi, l'ennemi disparaît."),
 ('img', 'bases/{langue}/toucher_ennemi.png', "{N:Quand touche un tag} → {N:Détruire}"),
 ('ul', [
  "**Avant** : écris **ennemi** dans la case **{N:Tag}** de chaque ennemi.",
  "**{N:Quand touche un tag}** : choisis **balle**, **{N:Tous ses pareils}**, **{N:Tag}** = **ennemi**.",
  "**{N:Détruire}** : choisis **{N:L'objet concerné}**. C'est l'ennemi qui vient d'être touché.",
 ]),
 ('tip', "Cette fiche va avec « Tirer une balle ». Pour gagner des points, relie **{N:Ajouter à variable}** à la suite."),

 ('h2', "Un ennemi qui poursuit le joueur", 'poursuivre'),
 ('p', "Dès le début du jeu, l'ennemi va vers **player** et le suit partout."),
 ('img', 'bases/{langue}/poursuivre.png', "{N:Au démarrage} → {N:Poursuivre}"),
 ('ul', [
  "**{N:Poursuivre}** : choisis **ennemi**, **player**, 2 m/s.",
 ]),
 ('tip', "On choisit d'abord celui qui poursuit, puis celui qu'il poursuit. Pour laisser une chance au joueur, garde l'ennemi plus lent que lui."),

 ('h2', "Faire apparaître des ennemis", 'apparaitre'),
 ('p', "Toutes les 2 secondes, un nouvel ennemi tombe du haut de l'écran, jamais au même endroit."),
 ('img', 'bases/{langue}/apparaitre.png', "{N:Toutes les} → {N:Créer une copie à} · {N:Nombre au hasard}"),
 ('ul', [
  "**Avant** : pose un objet **ennemi** hors de l'écran, avec le [comportement](guide:comportement) **{N:Tombe (gravité)}**. C'est le modèle.",
  "**{N:Toutes les}** : 2 s.",
  "**{N:Créer une copie à}** : choisis **ennemi**, **{N:Y}** = 5.",
  "**{N:Nombre au hasard}** : **{N:De}** = -6, **{N:À}** = 6. Relie son losange vert à la case **{N:X}**.",
 ]),
 ('tip', "Le nœud vert donne un nombre différent à chaque fois. Pour que les ennemis arrivent toujours au même endroit, enlève-le et écris un nombre dans **{N:X}**."),

 ('h2', "Toucher un objet pour le faire disparaître", 'toucher-detruire'),
 ('p', "On touche le ballon : il disparaît et on gagne 1 point."),
 ('img', 'bases/{langue}/toucher_detruire.png', "{N:Au clic sur un objet} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**{N:Au clic sur un objet}** : choisis **ballon**.",
  "**{N:Détruire}** : choisis **ballon**.",
  "**{N:Ajouter à variable}** : choisis **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Un objet se touche comme un bouton : pas besoin de poser un bouton dessus."),

 ('h2', "Une clé qui ouvre une porte", 'cle-porte'),
 ('p', "Quand **player** touche la clé, la clé et la porte disparaissent. Le passage est libre !"),
 ('img', 'bases/{langue}/cle_porte.png', "{N:Quand se touchent} → {N:Détruire} → {N:Détruire}"),
 ('ul', [
  "**Avant** : le comportement de la porte est **{N:Solide (ne bouge pas)}** : elle bloque le passage.",
  "**{N:Quand se touchent}** : choisis **player**, **cle**.",
  "**{N:Détruire}** : choisis **cle**.",
  "**{N:Détruire}** : choisis **porte**.",
 ]),
 ('tip', "Pour un bruit de porte, relie **{N:Jouer un son}** à la suite."),

 ('h2', "Savoir quand on entre dans une zone", 'zone'),
 ('p', "Une zone est un rectangle **invisible pendant le jeu**. Elle sert à lancer quelque chose quand **player** y entre, et autre chose quand il en sort : un message, une porte, un piège, l'arrivée…"),
 ('img', 'bases/{langue}/zone_scene.png', "Dans l'éditeur, la zone se voit : c'est le rectangle vert choisi."),
 ('img', 'bases/{langue}/zone.png', "{N:Quand se touchent} → {N:Petit message} · {N:Ne se touchent plus} → {N:Petit message}"),
 ('ul', [
  "**Avant** : touche **{N:+ Ajouter...}** → **{N:Zone}**. Pose-la où tu veux, puis tire ses poignées pour l'agrandir.",
  "**{N:Quand se touchent}** : choisis **player**, **{N:Zone}**.",
  "**{N:Petit message}** : **{N:Le texte}** = **Bonjour !**",
  "**{N:Ne se touchent plus}** : choisis **player**, **{N:Zone}**.",
  "**{N:Petit message}** : **{N:Le texte}** = **À bientôt !**",
 ]),
 ('img', 'bases/{langue}/zone_jeu.png', "Pendant le jeu, elle est invisible, mais **player** est bien dedans : le message apparaît. Le pointillé, ajouté ici, montre où elle est."),
 ('tip', "À la place du message, relie ce que tu veux : **{N:Détruire}**, **{N:Jouer un son}**, **{N:Aller à la scène}**…"),
 ('tip', "La zone ne bloque pas **player** : il la traverse. Pour en faire un mur invisible, choisis le [comportement](guide:comportement) **{N:Solide (ne bouge pas)}**. Et laisse la zone bien droite : si tu la tournes, elle réagit encore comme si elle était droite."),

 ('h2', "Revenir au départ quand on tombe", 'tomber'),
 ('p', "Si **player** tombe dans un trou, il revient à l'endroit où il était au début."),
 ('img', 'bases/{langue}/tomber.png', "{N:Tombe dans le vide} → {N:Remettre au départ}"),
 ('ul', [
  "**{N:Tombe dans le vide}** : choisis **player**.",
  "**{N:Remettre au départ}** : choisis **player**.",
 ]),
 ('tip', "Pour perdre aussi une vie, relie **{N:Ajouter à variable}** à la suite, avec **vies** et -1."),

 ('h2', "La caméra suit le joueur", 'camera-suit'),
 ('p', "La vue se déplace avec **player** : ton niveau peut être bien plus grand que l'écran."),
 ('img', 'bases/{langue}/camera_suit.png', "{N:Au démarrage} → {N:La caméra suit}"),
 ('ul', [
  "**{N:La caméra suit}** : choisis **player**.",
 ]),
 ('tip', "Pose un décor dans la scène. Sur un fond vide, on ne voit pas que la caméra bouge."),

 ('h2', "Un compte à rebours", 'temps'),
 ('p', "Le temps descend de 1 chaque seconde et s'arrête à 0."),
 ('img', 'bases/{langue}/temps.png', "{N:Toutes les} → {N:Si variable} → {N:Ajouter à variable}"),
 ('ul', [
  "**Avant** : crée une variable **temps** qui part de 30, et pose un objet **{N:Texte}** où tu écris `Temps : {temps}`.",
  "**{N:Toutes les}** : 1 s.",
  "**{N:Si variable}** : choisis **temps**, **{N:est plus grande que}**, 0.",
  "**{N:Ajouter à variable}** : choisis **temps**, **{N:Combien en plus}** = -1.",
 ]),
 ('tip', "Pour agir quand le temps est fini, prends la fiche [Faire quelque chose quand le score vaut 10](#score-10), avec **temps** et 0. Relie bien le dernier nœud à la sortie **{N:oui}**."),

 ('h2', "Un nombre au hasard", 'hasard'),
 ('p', "Chaque appui sur **btn1** tire un nombre de 1 à 6, comme un dé."),
 ('img', 'bases/{langue}/hasard.png', "{N:Au clic sur un objet} → {N:Tirer au hasard}"),
 ('ul', [
  "**Avant** : crée une variable **nombre**, et pose un objet **{N:Texte}** où tu écris `{nombre}`.",
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Tirer au hasard}** : choisis **nombre**, **{N:De}** = 1, **{N:À}** = 6.",
 ]),
 ('tip', "Pour une chance sur deux, tire un nombre de 1 à 2."),

 ('h2', "Mettre une musique", 'musique'),
 ('p', "La musique commence avec le jeu et tourne en boucle."),
 ('img', 'bases/{langue}/musique.png', "{N:Au démarrage} → {N:Jouer une musique}"),
 ('ul', [
  "**Avant** : ajoute une musique dans les **{N:Assets}** de ton projet, ou crée-la avec l'[outil Musique](guide:musique).",
  "**{N:Jouer une musique}** : choisis **jeu**.",
 ]),
 ('tip', "La musique continue quand on change de scène. Pour la couper : **{N:Arrêter la musique}**."),

 ('h2', "Garder le score quand on ferme le jeu", 'garder-partie'),
 ('p', "Le score est gardé à chaque changement, et il revient quand on relance le jeu."),
 ('img', 'bases/{langue}/garder_partie.png', "{N:Variable changée} → {N:Garder la partie} · {N:Au démarrage} → {N:Reprendre la partie}"),
 ('ul', [
  "**{N:Variable changée}** : choisis **score**.",
 ]),
 ('tip', "Toutes les variables du jeu sont gardées, pas seulement le score. Pour repartir de zéro : **{N:Effacer la partie gardée}**."),

 ('h2', "Mettre le jeu en pause", 'pause'),
 ('p', "**btn1** arrête tout, **btn2** fait repartir le jeu."),
 ('img', 'bases/{langue}/pause.png', "{N:Au clic sur un objet} → {N:Pause du jeu} · {N:Au clic sur un objet} → {N:Pause du jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Pause du jeu}** : choisis **{N:Mettre en pause}**.",
  "**{N:Au clic sur un objet}** : choisis **btn2**.",
  "**{N:Pause du jeu}** : choisis **{N:Reprendre}**.",
 ]),
 ('tip', "Les boutons marchent encore pendant la pause : c'est ce qui permet de reprendre."),

 ('h2', "Faire parler un personnage", 'dialogue'),
 ('p', "Quand **player** touche **ami**, une phrase s'affiche en bas de l'écran."),
 ('img', 'bases/{langue}/dialogue.png', "{N:Quand se touchent} → {N:Dire}"),
 ('ul', [
  "**{N:Quand se touchent}** : choisis **player**, **ami**.",
  "**{N:Dire}** : **{N:Qui parle}** = **ami**, **{N:Le texte}** = **Bonjour !**",
 ]),
 ('tip', "On touche la phrase pour la fermer. Le jeu continue derrière : pour l'arrêter, prends aussi la fiche [Mettre le jeu en pause](#pause)."),

 ('h2', "Changer l'image d'un objet", 'changer-image'),
 ('p', "Un appui sur **btn1** donne une autre image à **player**."),
 ('img', 'bases/{langue}/changer_image.png', "{N:Au clic sur un objet} → {N:Changer l'image}"),
 ('ul', [
  "**Avant** : **player** est une image, et une deuxième image, **content**, est dans les **{N:Assets}** de ton projet.",
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Changer l'image}** : choisis **player**, **{N:Nom de l'image}** = **content**.",
 ]),
 ('tip', "Écris le nom de l'image exactement comme dans les **{N:Assets}**."),

 ('h2', "Grossir un objet", 'grandir'),
 ('p', "Un appui sur **btn1** rend **player** deux fois plus grand, en une demi-seconde."),
 ('img', 'bases/{langue}/grandir.png', "{N:Au clic sur un objet} → {N:Grandir en douceur}"),
 ('ul', [
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Grandir en douceur}** : choisis **player**, **{N:Taille}** = 2, **{N:Secondes}** = 0.5.",
 ]),
 ('tip', "Pour revenir à la taille normale : 1. Pour rapetisser : 0.5."),

 ('h2', "Un objet qui suit le doigt", 'suivre-doigt'),
 ('p', "Tant que le doigt est posé sur l'écran, **player** va vers lui."),
 ('img', 'bases/{langue}/suivre_doigt.png', "{N:Au démarrage} → {N:Suivre le doigt}"),
 ('ul', [
  "**{N:Suivre le doigt}** : choisis **player**, 10 m/s.",
 ]),
 ('tip', "Quand on lève le doigt, il s'arrête. Pour qu'il ne suive plus du tout, mets 0 m/s."),

 ('h2', "Une plateforme qui va et vient", 'aller-retour'),
 ('p', "Dès le début du jeu, la plateforme avance de 3 m, revient, et recommence."),
 ('img', 'bases/{langue}/aller_retour.png', "{N:Au démarrage} → {N:Aller-retour}"),
 ('ul', [
  "**{N:Aller-retour}** : choisis **plateforme**, 3 m.",
 ]),
 ('tip', "Cela marche aussi pour un ennemi qui fait sa ronde. Pour porter le joueur, prends plutôt le [comportement](guide:comportement) **{N:Plateforme mobile}** : aucun nœud à poser."),

 ('h2', "Garder le meilleur score", 'record'),
 ('p', "Quand le score dépasse le record, le record prend sa valeur."),
 ('img', 'bases/{langue}/record.png', "{N:Variable changée} → {N:Si variable} → {N:Modifier variable} · {N:Valeur de variable}"),
 ('ul', [
  "**Avant** : crée deux variables, **score** et **record**, qui partent de 0.",
  "**{N:Variable changée}** : choisis **score**.",
  "**{N:Si variable}** : choisis **record**, **{N:est plus petite que}**.",
  "**{N:Modifier variable}** : choisis **record**.",
  "**{N:Valeur de variable}** : choisis **score**. Relie son losange vert aux deux cases, comme sur l'image.",
 ]),
 ('tip', "Pour retrouver le record la prochaine fois, prends aussi la fiche [Garder le score quand on ferme le jeu](#garder-partie) avec deux changements : choisis **record** au lieu de **score**, et relie **{N:Modifier variable}** (**score**, 0) après **{N:Reprendre la partie}**, pour que le score reparte de 0."),

 ('h2', "Faire tourner un objet", 'tourner'),
 ('p', "Dès le début du jeu, la roue tourne sans s'arrêter."),
 ('img', 'bases/{langue}/tourner.png', "{N:Au démarrage} → {N:Tourner}"),
 ('ul', [
  "**{N:Tourner}** : choisis **roue**, 90 °/s.",
 ]),
 ('tip', "90 °/s, c'est un tour en 4 secondes. Avec -90, elle tourne dans l'autre sens."),

 ('h2', "Faire trembler l'écran", 'trembler'),
 ('p', "Quand **player** touche un ennemi, l'écran tremble et on entend un coup."),
 ('img', 'bases/{langue}/trembler.png', "{N:Quand touche un tag} → {N:Tremblement} → {N:Jouer un son}"),
 ('ul', [
  "**Avant** : écris **ennemi** dans la case **{N:Tag}** de chaque ennemi.",
  "**{N:Quand touche un tag}** : choisis **player**, **{N:Tag}** = **ennemi**.",
  "**{N:Tremblement}** : 0.4 s.",
  "**{N:Jouer un son}** : choisis **{N:Coup}**.",
 ]),
 ('tip', "Garde un tremblement court : moins d'une demi-seconde suffit."),

 ('h2', "Des étoiles quand on ramasse", 'etoiles'),
 ('p', "La pièce disparaît dans une petite pluie d'étoiles."),
 ('img', 'bases/{langue}/etoiles.png', "{N:Quand touche un tag} → {N:Salve de particules} → {N:Détruire}"),
 ('ul', [
  "**Avant** : écris **piece** dans la case **{N:Tag}** de chaque pièce.",
  "**{N:Quand touche un tag}** : choisis **player**, **{N:Tag}** = **piece**.",
  "**{N:Salve de particules}** : choisis **{N:L'objet concerné}**, **{N:Étoiles}**.",
  "**{N:Détruire}** : choisis **{N:L'objet concerné}**. C'est la pièce qui vient d'être touchée.",
 ]),
 ('tip', "Mets **{N:Détruire}** en dernier. Pour les points, relie **{N:Ajouter à variable}** à la suite."),

 ('h2', "Aller à un endroit précis", 'glisser'),
 ('p', "Un appui sur **btn1** fait glisser **player** jusqu'à un point, en 1 seconde."),
 ('img', 'bases/{langue}/glisser.png', "{N:Au clic sur un objet} → {N:Glisser vers un point}"),
 ('ul', [
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Glisser vers un point}** : choisis **player**, 1 s, **{N:X}** = 4, **{N:Y}** = 1.",
 ]),
 ('tip', "Le point X = 0, Y = 0 est le milieu de la scène. Pour y aller d'un seul coup, prends **{N:Placer à}**."),

 ('h2', "Sauter en touchant l'écran", 'toucher-ecran'),
 ('p', "On touche l'écran n'importe où : **player** saute."),
 ('img', 'bases/{langue}/toucher_ecran.png', "{N:Au toucher de l'écran} → {N:Sauter}"),
 ('ul', [
  "**Avant** : le comportement de **player** est **{N:Tombe (gravité)}**, celui du sol est **{N:Solide (ne bouge pas)}**.",
  "**{N:Sauter}** : choisis **player**, 2 m.",
 ]),
 ('tip', "Pratique sur un téléphone : pas besoin de bouton."),

 ('h2', "Bouger avec un joystick", 'joystick'),
 ('p', "Le joueur pousse le joystick, **player** va dans ce sens."),
 ('img', 'bases/{langue}/joystick.png', "{N:Au démarrage} → {N:Bouger au joystick}"),
 ('ul', [
  "**{N:Bouger au joystick}** : choisis **player**, 4 m/s.",
 ]),
 ('tip', "Le joystick apparaît tout seul à l'écran pendant le jeu. Pour aller plus vite, augmente les m/s."),

 ('h2', "Rester dans l'écran", 'rester-ecran'),
 ('p', "**player** est arrêté par les bords de l'écran."),
 ('img', 'bases/{langue}/rester_ecran.png', "{N:Au démarrage} → {N:Garder dans l'écran}"),
 ('ul', [
  "**{N:Garder dans l'écran}** : choisis **player**, **{N:Oui}**.",
 ]),
 ('tip', "Pour qu'il ressorte de l'autre côté, prends **{N:Traverser l'écran}** à la place."),

 ('h2', "Poser un objet au bon endroit", 'poser'),
 ('p', "On glisse **pomme** au doigt. Si on la lâche sur **panier**, c'est gagné."),
 ('img', 'bases/{langue}/poser.png', "{N:Quand on lâche un objet} → {N:Si se touchent} → {N:Petit message}"),
 ('ul', [
  "**Avant** : le comportement de **pomme** est **{N:Glissé au doigt}**, avec **{N:Gravité (0 = flotte)}** = 0 et **{N:Freinage}** = 10 : elle reste où on la lâche.",
  "**{N:Quand on lâche un objet}** : choisis **pomme**.",
  "**{N:Si se touchent}** : choisis **pomme**, **panier**.",
  "**{N:Petit message}** : **{N:Le texte}** = **Gagné !**",
 ]),
 ('tip', "Avec la sortie **{N:non}**, tu peux remettre l'objet à sa place : relie **{N:Remettre au départ}**."),

 ('h2', "Changer un texte", 'changer-texte'),
 ('p', "Un appui sur **btn1** change ce qui est écrit à l'écran."),
 ('img', 'bases/{langue}/changer_texte.png', "{N:Au clic sur un objet} → {N:Modifier le texte}"),
 ('ul', [
  "**Avant** : ajoute un objet **{N:Texte}** et appelle-le **texte**.",
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Modifier le texte}** : choisis **texte**, **{N:Le texte}** = **Bonjour !**",
 ]),
 ('tip', "Pour montrer une variable, écris son nom entre accolades, par exemple `{score}`."),

 ('h2', "Clignoter quand on est touché", 'clignoter'),
 ('p', "Quand **player** touche un ennemi, il clignote pendant 1 seconde."),
 ('img', 'bases/{langue}/clignoter.png', "{N:Quand touche un tag} → {N:Clignoter}"),
 ('ul', [
  "**Avant** : écris **ennemi** dans la case **{N:Tag}** de chaque ennemi.",
  "**{N:Quand touche un tag}** : choisis **player**, **{N:Tag}** = **ennemi**.",
  "**{N:Clignoter}** : choisis **player**, 1 s.",
 ]),
 ('tip', "Pour perdre aussi une vie, prends la fiche [Perdre une vie](#perdre-vie) et relie **{N:Clignoter}** à la suite."),

 ('h2', "Un ennemi qui résiste à 3 coups", 'plusieurs-coups'),
 ('p', "Chaque appui sur l'ennemi lui enlève une vie. Au 3e, il disparaît."),
 ('img', 'bases/{langue}/plusieurs_coups.png', "{N:Au démarrage} → {N:Donner de la vie} · {N:Au clic sur un objet} → {N:Enlever de la vie} · {N:Quand n'a plus de vie} → {N:Détruire}"),
 ('ul', [
  "**{N:Donner de la vie}** : choisis **ennemi**, **{N:Points de vie}** = 3.",
  "**{N:Au clic sur un objet}** : choisis **ennemi**.",
  "**{N:Enlever de la vie}** : choisis **ennemi**, **{N:Combien}** = 1.",
  "**{N:Quand n'a plus de vie}** : choisis **ennemi**.",
  "**{N:Détruire}** : choisis **ennemi**.",
 ]),
 ('tip', "Avec une balle : commence par **{N:Quand touche un tag}**, comme dans la fiche [Détruire un ennemi avec une balle](#toucher-ennemi), et choisis **{N:L'objet concerné}** dans **{N:Enlever de la vie}**."),

 ('h2', "Une barre de vie", 'barre-vie'),
 ('p', "Une petite barre au-dessus de **player** montre les vies qui restent."),
 ('img', 'bases/{langue}/barre_vie.png', "{N:Au démarrage} → {N:Barre au-dessus} · {N:Variable changée} · {N:Valeur de variable}"),
 ('ul', [
  "**Avant** : crée une variable **vies**, un nombre entier qui part de 3.",
  "**{N:Barre au-dessus}** : choisis **player**, **{N:Maximum}** = 3.",
  "**{N:Variable changée}** : choisis **vies**.",
  "**{N:Valeur de variable}** : choisis **vies**. Relie son losange vert à la case **{N:Valeur}**.",
 ]),
 ('tip', "Les deux événements vont au même nœud : la barre est là dès le début, puis elle change à chaque vie perdue. Pour perdre une vie : [Perdre une vie](#perdre-vie)."),

 ('h2', "Ne pas tirer trop vite", 'tir-delai'),
 ('p', "Même si on appuie très vite sur **btn1**, une balle part au plus toutes les 0,5 seconde."),
 ('img', 'bases/{langue}/tir_delai.png', "{N:Au clic sur un objet} → {N:Pas plus souvent que} → {N:Tirer}"),
 ('ul', [
  "**Avant** : prépare la balle comme dans la fiche [Tirer une balle](#tirer).",
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Pas plus souvent que}** : 0.5 s.",
  "**{N:Tirer}** : choisis **player**, **balle**, 8 m/s.",
 ]),
 ('tip', "Relie bien **{N:Tirer}** à la sortie **{N:oui}**. Marche aussi pour un saut ou un coup d'épée."),

 ('h2', "Recommencer quand le temps est fini", 'temps-fini'),
 ('p', "Après 30 secondes, la scène recommence."),
 ('img', 'bases/{langue}/temps_fini.png', "{N:Au démarrage} → {N:Compte à rebours} · {N:Fin du compte à rebours} → {N:Recommencer la scène}"),
 ('ul', [
  "**{N:Compte à rebours}** : **{N:Nom}** = **chrono**, **{N:Secondes}** = 30.",
  "**{N:Fin du compte à rebours}** : **{N:Nom}** = **chrono**.",
 ]),
 ('tip', "Écris le même nom dans les deux nœuds. Pour montrer les secondes à l'écran, prends plutôt la fiche [Un compte à rebours](#temps)."),

 ('h2', "Changer de scène en douceur", 'fondu'),
 ('p', "Un appui sur **btn1** : l'écran devient noir, puis la nouvelle scène apparaît."),
 ('img', 'bases/{langue}/fondu.png', "{N:Au clic sur un objet} → {N:Aller à la scène en fondu}"),
 ('ul', [
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Aller à la scène en fondu}** : choisis **Niveau 2**, 0.5 s.",
 ]),
 ('tip', "Pour un passage plus lent, mets 1 s."),

 ('h2', "Couper et remettre le son", 'couper-son'),
 ('p', "**btn1** coupe tous les sons, **btn2** les remet."),
 ('img', 'bases/{langue}/couper_son.png', "{N:Au clic sur un objet} → {N:Volume général} · {N:Au clic sur un objet} → {N:Volume général}"),
 ('ul', [
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
  "**{N:Volume général}** : choisis **{N:Tout}**, 0 %.",
  "**{N:Au clic sur un objet}** : choisis **btn2**.",
  "**{N:Volume général}** : choisis **{N:Tout}**, 100 %.",
 ]),
 ('tip', "Pour couper seulement la musique, choisis **{N:Musique}** au lieu de **{N:Tout}**."),

 ('h2', "Un bouton pour quitter", 'quitter'),
 ('p', "Un appui sur **btn1** ferme le jeu."),
 ('img', 'bases/{langue}/quitter.png', "{N:Au clic sur un objet} → {N:Quitter le jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}** : choisis **btn1**.",
 ]),
 ('tip', "Dans YopNext, le jeu s'arrête et tu reviens à ton projet."),
]
