"""Guide « Créer un nœud avec un script » (YopD), en français.
Mise en forme : **gras**, `code`, [texte](guide:autre_guide), {N:nom français d'un bouton de YopD} (traduit tout seul)."""
TITRE = "Créer un nœud avec un script"
MENU = "Créer un nœud avec un script"
SOUS_TITRE = "Guide · pas à pas, avec des captures"
DESCRIPTION = "Dans YopD, transformer un petit script Lua en nœud : l'écrire, le vérifier, le trouver dans le menu « + » et le relier aux autres nœuds."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopD, à partir de l'essai 199. Les captures sont en français."
PIED = "YopD · créer un nœud avec un script"
BLOCS = [
 ('h2', "Ce qu'on va faire", 'but'),
 ('p', "On écrit un petit script qui soigne le héros, puis on s'en sert comme d'un nœud ordinaire : le nœud **Soigner**, avec une case et deux sorties. Une fois écrit, n'importe qui peut le poser sans jamais voir le script."),
 ('tip', "Avant de commencer : crée une variable du jeu nommée `sante`, qui vaut 50 au départ (page {N:Nœuds}, bouton {N:Variables}, puis {N:+ Variable}). Le script s'en sert."),

 ('h2', "1. Ouvrir le dossier des scripts", 'ouvrir'),
 ('ol', [
  "Touche {N:Outils}, puis {N:Scripts...}.",
 ]),
 ('img', 'menus/{langue}/outils.png', "Le menu {N:Outils} ouvert sur {N:Scripts...}"),
 ('p', "La fenêtre {N:Assets} s'ouvre sur le dossier {N:Scripts}. Il est vide tant qu'aucun script n'est écrit."),
 ('img', 'noeud_script_2.jpg', "Le dossier {N:Scripts}, avec la ligne de boutons en haut"),

 ('h2', "2. Écrire le script", 'ecrire'),
 ('ol', [
  "Touche **{N:Créer}**, écris le nom du script puis valide : il apparaît dans la liste. (Avant l'essai 219, il se nomme « Script » tout seul.)",
  "Touche **{N:Modifier}** : la fenêtre d'écriture s'ouvre, avec le clavier.",
  "Efface tout, puis écris (ou colle) le script ci-dessous.",
  "Touche **{N:Enregistrer}**.",
 ]),
 ('tip', "Dans la fenêtre d'écriture, les touches ↶ et ↷ annulent et refont la dernière frappe, et ↻ tourne l'écran pour écrire debout (à partir de l'essai 219)."),
 ('code', 'soigner'),
 ('p', "Les trois premières lignes forment l'**en-tête**. C'est lui qui transforme le script en nœud :"),
 ('ul', [
  "`-- node: Soigner` : le nom du nœud dans le menu « + ».",
  "`-- input: quantite = 10` : une **case** sur la carte, avec 10 au départ. Dans le script, c'est la variable `quantite`.",
  "`-- outputs: soigne, deja_plein` : deux **sorties** nommées. Le script choisit laquelle part avec `return \"soigne\"` ou `return \"deja_plein\"`.",
 ]),
 ('tip', "Les noms sont libres, dans la langue que tu veux : seuls les ordres (`return`, `wait`, `show`…) restent tels quels. Écris le même nom partout ; le plus simple est sans espace ni accent."),

 ('h2', "3. Vérifier", 'verifier'),
 ('p', "Touche le script dans la liste. La ligne du bas dit ce que YopD a compris : « Nœud « Soigner » · 1 case(s) · 2 sortie(s) · menu « + » des nœuds ». S'il y a une faute, elle dit laquelle et sur quelle ligne."),
 ('img', 'noeud_script_3.jpg', "Le script est reconnu comme un nœud : 1 case, 2 sorties"),
 ('tip', "Le nom du nœud vient de la ligne `-- node:`, pas du nom du fichier. Tu peux quand même donner un nom clair au fichier avec {N:Renommer}."),

 ('h2', "4. Trouver le nœud", 'trouver'),
 ('ol', [
  "Ouvre la page **{N:Nœuds}** et touche le bouton **+**.",
  "Dans {N:Chercher :}, écris « soi ». Ton nœud est aussi rangé dans la famille {N:Jeu et scènes}.",
 ]),
 ('img', 'noeud_script_4.jpg', "La recherche « soi » : deux nœuds « Soigner »"),
 ('att', "Il y a **deux** « Soigner » ! Dans la liste, le **vert** est ton script. Le **bleu** est un nœud qui existe déjà dans YopD (cases Points et Maximum). Choisis le vert. Pour éviter la confusion, donne à tes nœuds un nom qui n'existe pas encore dans YopD."),
 ('p', "Sur la carte posée : le premier menu choisit l'objet (dans le script, il s'appelle `self`), puis vient la case **quantite**. À droite, trois sorties : **soigne**, **deja_plein** et **{N:ensuite}**."),

 ('img', 'noeud_script/{langue}/carte.png', 'Ta carte « Soigner » : la case quantite et les sorties soigne, deja_plein, {N:ensuite}'),

 ('h2', "5. Le relier aux autres nœuds", 'relier'),
 ('ol', [
  "Pose le nœud **{N:Au démarrage}** et relie-le à **Soigner**.",
  "Relie la sortie **soigne** à un nœud **{N:Afficher}** qui écrit : « Soigné ! Santé : {sante} ».",
  "Relie la sortie **deja_plein** à un autre **{N:Afficher}** qui écrit : « Déjà en pleine forme ».",
  "Touche **{N:▶  Jouer}** : la santé passe de 50 à 60, et le message le dit.",
 ]),
 ('tip', "Change la case **quantite** de la carte (par exemple 60) : la santé monte à 100 au plus, et la fois suivante c'est la sortie **deja_plein** qui part."),

 ('h2', '6. Des cases à menu', 'cases'),
 ('tip', "À partir de l'essai 219."),
 ('p', "Une case n'est pas forcément un nombre à écrire. Ce que tu mets après le `=` décide de ce que la carte montre :"),
 ('ul', [
  "`-- input: cible = object` : un **menu des objets** de la scène. Le script reçoit l'objet lui-même : `cible.x`, `cible.visible = false`… (ou `nil` si rien n'est choisi).",
  '`-- input: actif = yes` (ou `no`) : un menu **Oui / Non**. Le script reçoit `true` ou `false`.',
  '`-- input: mode = lent | vite` : une **liste de choix**. Le script reçoit le texte choisi.',
  '`-- input: compteur = variable` : le **menu des variables**. Le script reçoit le nom de la variable : `get(compteur)`, `set(compteur, 5)`.',
 ]),
 ('code', 'viser'),
 ('tip', 'Un nœud vert branché sur la case passe toujours avant le menu.'),

 ('h2', "Les règles à retenir", 'regles'),
 ('ul', [
  "**4 cases au plus** (quatre lignes `-- input:` ; 2 avant l'essai 220). Une case accepte un nombre ou une formule ; les deux premières acceptent aussi un nœud vert.",
  "**2 sorties au plus**, en plus de « {N:ensuite} ».",
  "Sans la ligne `-- outputs:`, le nœud n'a qu'une sortie, comme une action ordinaire.",
  "Si le script ne rend rien (pas de `return`), seule « {N:ensuite} » part.",
  "Si tu changes l'en-tête après coup, les cartes déjà posées se mettent à jour toutes seules (à partir de l'essai 219 ; avant, il faut supprimer la carte et la poser de nouveau).",
  "Si le script utilise une variable qui n'existe pas (ici `sante`), un bandeau dit quelle ligne pose problème, et le jeu continue.",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Un script peut aussi **donner une valeur** sans en-tête de nœud : pose le nœud vert **{N:Valeur d'un script}** et choisis le script ; sa valeur est ce que le script rend avec `return`."),
 ('code', 'vert'),
 ('p', "Tous les ordres qu'un script comprend sont dans le guide [Les scripts dans YopD](guide:scripts)."),
]
