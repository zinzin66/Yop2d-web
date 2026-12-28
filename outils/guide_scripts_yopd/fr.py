"""Guide des scripts de YopD, en français. Mise en forme : **gras**, `code`, {N:nom français d'un bouton de YopD} (traduit tout seul)."""
TITRE = "Les scripts dans YopD"
SOUS_TITRE = "Guide · pour aller plus loin que les nœuds"
DESCRIPTION = "Écrire de petits scripts dans YopD : créer un script, le lancer avec un nœud, variables, objets, joystick, caméra, et transformer un script en nœud."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopD, à partir de l'essai 202. Les scripts sont facultatifs : tout YopD s'utilise sans écrire une seule ligne."
TABLE = ("Ce qu'on écrit", "Ce que ça fait")
PIED = "YopD · guide des scripts"
BLOCS = [
 ('h2', "C'est quoi, un script ?", 'quoi'),
 ('p', "Un script est un petit texte qui donne des ordres à YopD, ligne après ligne. Il fait le même travail que des nœuds, mais en quelques lignes au lieu de beaucoup de cartes. Les ordres s'écrivent **en anglais**, tels quels, dans toutes les langues."),
 ('p', "Les scripts et les nœuds travaillent **ensemble** : un nœud lance un script, le script lit et change les mêmes variables que les nœuds, et un script peut même devenir un nœud que tout le monde pose sans voir le texte."),
 ('tip', "Pas besoin de tout apprendre : dans YopD, {N:Outils} → {N:Aide} → {N:Scripts (aide)...} montre la liste de tous les ordres, avec une explication courte pour chacun."),

 ('h2', "1. Créer son premier script", 'creer'),
 ('ol', [
  "Touche {N:Outils} → {N:Scripts...} : la fenêtre {N:Assets} s'ouvre sur le dossier **{N:Scripts}**.",
  "Touche **{N:Créer}** : un script d'exemple apparaît dans la liste.",
  "Touche **{N:Modifier}** : la fenêtre d'écriture s'ouvre, avec le clavier. Au-dessus du clavier, une rangée donne les signes utiles ( ) \" = + − …",
  "Efface l'exemple et écris la ligne ci-dessous, puis touche **{N:Enregistrer}**.",
 ]),
 ('code', 'premier'),
 ('p', "Quand tu touches un script dans la liste, YopD le relit : il répond « Script bien écrit », ou il montre la faute et le numéro de sa ligne."),
 ('h2', "Écrire debout, sur un téléphone", 'debout'),
 ('p', "La fenêtre d'écriture a 3 touches en haut : **↶** annule la dernière frappe, **↷** la refait, et **↻** tourne l'écran pour écrire **debout** (à partir de l'essai 219). Debout, l'écran est plus haut : on voit plus de lignes et le clavier gêne moins, c'est bien plus confortable sur un téléphone. En fermant la fenêtre, l'écran se recouche tout seul."),
 ('video', 'uVZj8gs9XNE', "La vidéo : la touche ↻ pour écrire un script debout"),
 ('img', 'scripts_ecrire_couche.jpg', "La fenêtre d'écriture couchée, avec ↶ ↷ ↻ en haut"),
 ('img', 'scripts_ecrire_debout.jpg', "Le même script après ↻ : l'écran est debout"),
 ('tip', "**{N:Fermer}** ne perd rien par erreur : si le texte a changé, YopD demande « {N:Fermer sans enregistrer ?} » avant de fermer."),

 ('h2', "2. Le lancer avec un nœud", 'lancer'),
 ('ol', [
  "Ouvre la page **{N:Nœuds}**.",
  "Pose le nœud **{N:Au démarrage}**, puis le nœud **{N:Lancer un script}** (famille {N:Jeu et scènes}), et relie-les.",
  "Sur la carte, le **premier menu** choisit un objet et le **deuxième** choisit le script.",
  "Lance le jeu : le bandeau « Bonjour ! » apparaît.",
 ]),
 ('tip', "L'objet choisi dans le premier menu s'appelle **`self`** dans le script. C'est « l'objet sur lequel le script travaille »."),

 ('h2', "3. Les variables", 'variables'),
 ('p', "Une variable du jeu ou de la scène s'écrit **par son nom**, comme dans les nœuds. Si le script la change, les textes « Score : {score} » et les nœuds le voient tout de suite. Le mot `local` crée une variable qui n'existe que dans le script."),
 ('code', 'variables'),
 ('p', "Si le nom contient un espace ou un accent, passe par `get(\"mon nom\")` et `set(\"mon nom\", 5)`."),

 ('h2', "4. Les objets", 'objets'),
 ('p', "`self` est l'objet du nœud. `object(\"Porte\")` trouve un objet par son nom, et `objects(\"ennemi\")` donne tous les objets qui portent ce tag. Après un point, on lit ou on change ce qu'on veut : place, angle, taille, visible, texte…"),
 ('code', 'objets'),
 ('p', "Les places et les tailles sont en **mètres**, comme dans les nœuds (100 pixels d'image = 1 mètre)."),

 ('h2', "5. Un script court, ou un script qui dure", 'dure'),
 ('p', "Un script ordinaire fait son travail **d'un coup**, puis c'est fini. Pour faire quelque chose **à chaque image** (faire tourner, faire avancer, surveiller), on écrit une fonction qui s'appelle `update`. YopD l'appelle sans arrêt ; `dt` est le temps passé depuis l'image d'avant."),
 ('code', 'update'),
 ('p', "Un script qui dure s'arrête avec le nœud **{N:Arrêter un script}**, avec l'ordre `stop()` écrit dans le script, quand son objet est détruit, ou quand on change de scène."),

 ('h2', "6. Attendre", 'attendre'),
 ('p', "`wait(1)` endort le script pendant 1 seconde. Le jeu, lui, continue. Ensuite le script reprend à la ligne suivante : pratique pour un compte à rebours ou une petite mise en scène."),
 ('code', 'wait'),
 ('att', "`wait` ne marche pas à l'intérieur de `update`, ni dans un nœud vert : YopD le dit dans un bandeau."),

 ('h2', "7. Le joystick, le doigt et les boutons", 'manette'),
 ('p', "Un script lit le joystick avec `joystick_x` et `joystick_y` (de −1 à 1), le doigt avec `touch_x`, `touch_y` et `touching`, l'appareil penché avec `tilt_x` et `tilt_y`. `button(\"jump\")` dit si un bouton du jeu est tenu : `\"left\"`, `\"right\"`, `\"jump\"` ou `\"action\"`."),
 ('code', 'manette'),
 ('tip', "Le joystick et les boutons apparaissent tout seuls à l'écran dès qu'un script s'en sert."),

 ('p', "À partir de l'essai 219, un script sait aussi **quel objet est sous le doigt** : `self.touched` dit si le doigt est sur l'objet, `touched_object` donne l'objet touché (ou `nil` s'il n'y en a pas) et `object_at(x, y)` donne l'objet qui se trouve à un endroit. Les mêmes mots marchent dans les formules, et il existe les nœuds **{N:Si le doigt est sur l'objet}** et **{N:Objet sous le doigt}**. À partir de l'essai 220, un script posé sur un objet peut aussi avoir une fonction `on_tap()` : elle part une fois, au moment où le doigt se pose sur cet objet."),
 ('code', 'doigt'),

 ('h2', "8. La caméra, sauter, pousser", 'camera'),
 ('p', "`camera(self)` fait suivre l'objet par la caméra, `camera(0, 0)` la place à un endroit, `camera()` la laisse fixe. `zoom` et `shake` règlent le zoom et font trembler l'écran. `self:jump(2)` fait sauter l'objet et `self:push(90, 5)` le pousse (angle, force) : ils font exactement comme les nœuds du même nom."),
 ('code', 'camera'),

 ('h2', "9. Un script devient un nœud", 'noeud'),
 ('p', "Si un script commence par un **en-tête**, il apparaît tout seul dans le menu « + » des nœuds, en turquoise. Un débutant peut alors le poser comme n'importe quel nœud, sans jamais voir le texte."),
 ('code', 'noeud'),
 ('ul', [
  "`-- node: Soigner` : le nom du nœud.",
  "`-- input: quantite = 10` : une **case** sur la carte, avec sa valeur de départ. Dans le script, c'est une variable de ce nom. Quatre cases au plus (deux avant l'essai 220).",
  "`-- outputs: soigne, deja_plein` : deux **sorties** nommées. Le script choisit avec `return \"soigne\"`. Deux sorties au plus, en plus de « {N:ensuite} ».",
 ]),
 ('tip', "Les noms sont libres, dans la langue que tu veux : seuls les ordres (`return`, `wait`, `show`…) restent tels quels. Écris le même nom partout ; le plus simple est sans espace ni accent."),
 ('p', "Un script peut aussi **rendre une valeur** à un nœud vert. Pose le nœud vert **{N:Valeur d'un script}**, choisis le script : sa valeur est ce que le script rend avec `return`."),
 ('code', 'vert'),
 ('att', "Le nœud vert **relit le script depuis le début** chaque fois qu'on lui demande sa valeur, d'un seul coup : `update` n'y est pas appelée et les variables `local` repartent de zéro. Il ne voit pas non plus les variables d'un script lancé par {N:Lancer un script} : chaque lancement a les siennes. Pour donner aux nœuds une valeur calculée dans `update`, range-la dans une variable du jeu ou de la scène (créée dans la fenêtre {N:Variables}) : les nœuds la lisent directement."),
 ('code', 'partager'),

 ('h2', "10. Quand ça ne marche pas", 'erreurs'),
 ('ul', [
  "Une faute d'écriture ne casse jamais le jeu : un bandeau dit **quel script**, **quelle ligne** et pourquoi, puis le jeu continue.",
  "Un script qui tourne sans fin est arrêté tout seul par YopD.",
  "`print(n)` écrit une valeur dans le journal de la fenêtre {N:Variables}, pendant le jeu : pratique pour comprendre ce qui se passe.",
  "Un script ne peut pas toucher aux fichiers ni au téléphone : il ne commande que le jeu.",
 ]),

 ('h2', "11. Un exemple complet", 'exemple'),
 ('p', "Sur la page d'accueil de YopD, onglet **{N:Exemples}**, ouvre **Pluie de fleurs (scripts)** : un petit jeu entier fait de 3 nœuds et de 2 scripts expliqués ligne par ligne. Ouvre le dossier {N:Scripts} des {N:Assets} pour les lire, puis change un nombre pour voir ce que ça fait."),

 ('h2', "Tous les ordres", 'ordres'),
 ('ordres',),
]
ORDRES = {
 'bases': "Les bases", 'jeu': "Le jeu", 'objets': "Les objets", 'camera': "La caméra",
 'o_note': "Une note pour soi : YopD ne la lit pas", 'o_local': "Une variable du script seulement", 'o_var': "Une variable du jeu ou de la scène",
 'o_get': "Pareil, par son nom (espaces, accents)", 'o_if': "Si… sinon", 'o_for': "Répéter 10 fois", 'o_tap': "Quand on touche l'objet (essai 220)", 'o_update': "À chaque image",
 'o_wait': "Attendre 1,5 seconde, puis la suite", 'o_stop': "Arrêter ce script", 'o_random': "Un nombre au hasard de 1 à 6",
 'o_time': "Les secondes de jeu", 'o_calc': "Une formule de YopD", 'o_joy': "Le joystick, de −1 à 1", 'o_touch': "La place du doigt ; est-il posé ?", 'o_touched_object': "L'objet sous le doigt ; l'objet à cet endroit (essai 219)",
 'o_tilt': "L'appareil penché", 'o_button': "Ce bouton du jeu est-il tenu ?",
 'o_message': "Un bandeau pendant 2 secondes", 'o_show': "Un grand texte ; l'effacer", 'o_print': "Écrire dans le journal",
 'o_sound': "Jouer un son (son nom, ou 1 à 4)", 'o_music': "Jouer une musique ; l'arrêter", 'o_scene': "Aller à une scène",
 'o_call': "Lancer l'événement « {N:Quand on appelle} »", 'o_run': "Lancer un de « Mes nœuds »",
 'o_self': "L'objet choisi dans le nœud", 'o_other': "L'autre objet, après un contact", 'o_object': "Un objet par son nom",
 'o_objects': "Tous les objets d'un tag ; tous les objets", 'o_create': "Une copie de l'objet", 'o_pos': "Sa place",
 'o_taille': "Sa largeur, sa hauteur", 'o_size': "Son agrandissement (1 = normal), son angle", 'o_opacity': "Son opacité (0 à 100) ; visible ou non",
 'o_text': "Son texte, son tag, son nom", 'o_life': "Sa vie ; une variable de l'objet", 'o_speed': "Sa vitesse",
 'o_touches': "Ces deux objets se touchent-ils ?", 'o_touched': "Le doigt est-il sur lui ? (essai 219)", 'o_push': "Pousser (angle, force) ; sauter", 'o_destroy': "Le détruire ; existe-t-il encore ?",
 'o_camera': "La caméra suit l'objet ; se place ; reste fixe", 'o_camxy': "Où est la caméra", 'o_zoom': "Zoom ; tremblement (secondes)",
}
