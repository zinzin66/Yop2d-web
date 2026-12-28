"""Guide « Le mode Novel » (YopD), en français : présentation du mode Novel (on l'enrichira plus tard).
Mise en forme : **gras**, `code`, [texte](guide:autre_guide), {N:nom français d'un bouton de YopD} (traduit tout seul),
{N:clé|texte} quand le français montre un autre texte que la clé (le bouton « Suite » de la scène)."""
TITRE = "Le mode Novel : une histoire en cartes"
MENU = "Le mode Novel"
SOUS_TITRE = "Présentation · avec des captures"
DESCRIPTION = "Dans YopD, créer un visual novel comme une bande dessinée : chaque carte est une vraie scène, on relie les cartes, on choisit quand passer à la suivante, et on ajoute des nœuds seulement si on le veut."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopD. Les captures viennent de l'essai 206, en français. Cette page sera complétée petit à petit."
PIED = "YopD · le mode Novel"
BLOCS = [
 ('h2', "Une histoire qui se construit comme une bande dessinée", 'idee'),
 ('p', "Dans le mode **{N:Novel}**, ton histoire est une **carte** : chaque vignette est une scène, des flèches les relient. Tu vois toute ton histoire d'un coup d'œil, ses chemins et ses fins."),
 ('p', "Chaque vignette est une **vraie scène** de YopD : décor, personnages, dialogue… et tout ce que le moteur sait faire. Une histoire complète, avec des choix et plusieurs fins, se fait **sans un seul nœud**. Les nœuds sont là en plus, pour rendre une scène encore plus vivante."),

 ('h2', "1. Créer un projet Novel", 'creer'),
 ('ol', [
  "Sur l'écran d'accueil de YopD, touche **{N:+ Créer un projet...}**.",
  "Écris le **{N:Nom du jeu}**.",
  "Dans **{N:Première scène}**, choisis **{N:Novel}**.",
  "Choisis l'écran : **{N:Paysage (couché)}** ou **{N:Portrait (debout)}**.",
  "Touche **{N:Créer}**.",
 ]),
 ('img', 'novel_1.jpg', "La fenêtre {N:Nouveau projet}, avec {N:Novel} choisi"),
 ('tip', "YopD prépare tout seul un **{N:Écran titre}** (la scène de {N:Départ}) et le **{N:Menu du joueur}** (sauvegardes, historique, lecture auto…). Ce sont des scènes ordinaires : tu peux les changer comme tu veux."),

 ('h2', "2. La carte de l'histoire", 'carte'),
 ('p', "Le bouton **{N:Histoire}**, en haut, ouvre la carte. Chaque vignette montre la photo de sa scène."),
 ('img', 'novel_2.jpg', "La carte : {N:Écran titre}, puis La rencontre, puis Lina et Tom, qui mène à deux scènes"),
 ('ul', [
  "**Toucher** une vignette la choisit ; la **toucher encore** l'ouvre.",
  "**Glisser** une vignette la déplace ; glisser le fond permet de se promener dans la carte.",
  "Le panneau **{N:Scènes}**, à gauche : {N:+ Nouvelle}, {N:Ouvrir}, {N:Dupliquer}, {N:Renommer}, {N:Départ} (la scène où commence le jeu), {N:Dupliquer sans les textes} (la copie garde le décor, les personnages et les flèches, mais pas les phrases) et {N:Supprimer}.",
  "Le **{N:Menu du joueur}** est posé à part (étiquette « HUD ») : il s'affiche par-dessus toute l'histoire, on ne le relie pas.",
 ]),

 ('h2', "3. Relier les cartes", 'relier'),
 ('ol', [
  "Tire la petite flèche **▶** à droite d'une vignette jusqu'à une autre vignette : les deux scènes sont reliées.",
  "Lâche la flèche dans le vide : YopD crée une **nouvelle scène**, déjà reliée.",
  "Deux flèches qui partent de la même vignette font un **choix** : les fils deviennent orange.",
 ]),

 ('h2', "4. Dans une carte : une vraie scène", 'scene'),
 ('p', "Ouvre une vignette : c'est une scène de YopD, avec son décor et ses personnages. En bas, une barre réunit tout ce qu'il faut pour raconter :"),
 ('img', 'novel_4.jpg', "La scène « Dans la maison » et la barre du bas"),
 ('ul', [
  "**{N:Personnages}** : qui est dans la scène.",
  "**{N:Dialogue}** : les phrases, dans un tableau (qui parle, le texte, au toucher ou après quelques secondes).",
  "**{N:Suite de la scène|Suite}** : quand et vers quelle scène on part (voir plus bas).",
  "**{N:Ambiance}**, **{N:Style}** : l'atmosphère de la scène et l'allure des textes.",
  "**{N:Chrono}** : un temps limité pour répondre.",
  "**{N:Champ de texte}** : le joueur écrit (son prénom, un code…).",
  "**{N:Langues}** : l'histoire dans plusieurs langues.",
 ]),

 ('h2', "5. La fenêtre Suite : quand passer à la scène suivante", 'suite'),
 ('p', "Chaque flèche de la carte se retrouve ici, avec le nom de la scène où elle mène. Pour chacune, **{N:quand :}** dit ce qui la déclenche :"),
 ('img', 'novel_5.jpg', "Les 5 façons de passer à la scène suivante"),
 ('ul', [
  "**{N:fin du dialogue}** : on part dès que la dernière phrase est lue.",
  "**{N:une réponse}** : un bouton apparaît, avec le texte que tu écris (ici « Je vais vous aider ! »).",
  "**{N:un chrono}** : on part après quelques secondes.",
  "**{N:un toucher}** : le joueur touche un objet de la scène (une porte, une clé…).",
  "**{N:une variable}** : on part si une variable a la bonne valeur (le bon code, assez de cœurs…).",
 ]),
 ('p', "Sous une réponse, **{N:donne :}** change une variable quand le joueur la choisit : par exemple « amitie » {N:ajoute} 1. C'est comme ça qu'on compte les cœurs d'amitié."),
 ('img', 'novel_3.jpg', "Deux réponses : la première donne +1 à « amitie »"),
 ('ul', [
  "**{N:Choisir sur l'image}** : place les boutons des réponses où tu veux sur l'image.",
  "**{N:Voir la carte}** : revient à la carte de l'histoire.",
  "**{N:+ Lancer mon nœud}** : au lieu d'aller dans une scène, la flèche lance un de tes nœuds (par exemple une petite animation avant de continuer).",
 ]),
 ('tip', "Tout ça marche **sans nœud** : YopD lit les flèches tout seul. Une histoire entière, avec ses choix, ses chronos et plusieurs fins, se construit avec la carte et la fenêtre {N:Suite de la scène|Suite}."),

 ('h2', "6. Les nœuds, pour aller plus loin (si tu veux)", 'noeuds'),
 ('p', "Chaque carte étant une vraie scène, tu peux ouvrir sa page **{N:Nœuds}** et y ajouter tout ce que YopD sait faire. Quelques idées :"),
 ('ul', [
  "**Une vidéo** : pose un objet {N:Vidéo} dans la scène, puis le nœud {N:Jouer la vidéo} (une intro, un souvenir, un écran de télé…).",
  "**Des animations** : un personnage qui sautille, une porte qui s'ouvre, avec {N:Jouer une animation}.",
  "**Un mini-jeu** : une scène peut être un vrai petit jeu 2D. Voir [Un mini-jeu dans ton histoire](guide:novel#mini-jeu).",
  "**Les nœuds du Novel** : {N:Quand le dialogue est fini}, {N:Lancer le dialogue}, {N:Aller à la ligne du dialogue}, {N:Poser un choix}…",
 ]),
 ('p', "Tout ce que ton imagination a envie de faire : la carte raconte l'histoire, les nœuds lui donnent vie."),

 ('h2', "7. Un mini-jeu dans ton histoire", 'mini-jeu'),
 ('p', "Un mini-jeu est une scène comme les autres : sur la carte, touche **{N:+ Nouvelle}** et construis ton jeu dedans. Ensuite, choisis comment il arrive dans l'histoire :"),
 ('ul', [
  "**À la place de l'image** (le plus simple) : relie la scène d'avant au mini-jeu avec une flèche, comme n'importe quelle carte.",
  "**Par-dessus l'image** : dans la scène de l'histoire, le nœud {N:Quand le dialogue est fini}, puis {N:Ouvrir le HUD} avec la scène du mini-jeu. Le décor reste derrière.",
  "**Dans la scène** : pareil, avec {N:Placer une scène} à la place de {N:Ouvrir le HUD}. Ses objets s'ajoutent à ta scène, comme un prefab (le bouton {N:→ Prefab} n'existe pas dans un projet Novel).",
 ]),
 ('img', 'novel_6.jpg', "Le mini-jeu ouvert par-dessus l'image de l'histoire"),
 ('img', 'novel/{langue}/lancer.png', "Dans la scène de l'histoire"),
 ('p', "**Pour revenir à l'histoire**, c'est le mini-jeu qui décide. Quand le joueur a gagné, utilise {N:Aller à la scène} et choisis la suite. Les variables gardent leur valeur : un score ou un choix compte encore après."),
 ('img', 'novel/{langue}/gagner.png', "Dans le mini-jeu : le joueur touche l'ours, et l'histoire continue"),
 ('att', "Un seul HUD peut être ouvert. Si ton mini-jeu est un HUD, rouvre le **{N:Menu du joueur}** juste avant {N:Aller à la scène}, comme sur l'image. Sinon, le mini-jeu recommence dans la scène suivante."),
 ('att', "Avec {N:Ouvrir le HUD} ou {N:Placer une scène}, YopD ne montre pas son joystick. Ajoute un **{N:Joystick}** et un **{N:Bouton d'action}** dans la scène du mini-jeu."),
 ('att', "La flèche « {N:une variable} » est regardée une seule fois, à la fin du dialogue. Elle ne fait pas sortir d'un mini-jeu : prends {N:Aller à la scène}."),
 ('p', "**Et en 3D ?** Les cartes d'un projet Novel sont en 2D. Pour mélanger une histoire et un jeu en 3D, crée un projet 2D ou 3D : il accepte les deux sortes de scènes. Raconte ton histoire avec les nœuds {N:Dire} et {N:Poser un choix}, sans la carte."),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Pour voir une histoire complète, ouvre l'onglet **{N:Exemples}** de l'écran d'accueil de YopD et télécharge « Où est Pompon ? » : chrono, clé cachée, coffre à code, prénom du joueur et 4 fins."),
 ('p', "Tu veux un nœud bien à toi ? Lis [Créer un nœud avec un script](guide:noeud-script)."),
]
