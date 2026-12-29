"""“Create a node with a script” guide (YopNext), in English. Same blocks, same order as fr.py."""
TITRE = "Create a node with a script"
MENU = "Create a node with a script"
SOUS_TITRE = "Guide · step by step, with screenshots"
DESCRIPTION = "In YopNext, turn a small Lua script into a node: write it, check it, find it in the “+” menu and connect it to other nodes."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 199. The screenshots are in French."
PIED = "YopNext · create a node with a script"
BLOCS = [
 ('h2', "What we are going to do", 'but'),
 ('p', "We write a small script that heals the hero, then use it like any other node: the **Soigner** (heal) node, with one box and two outputs. Once it is written, anyone can place it without ever seeing the script."),
 ('tip', "Before you start: create a game variable named `sante` (health), worth 50 at the start ({N:Nœuds} page, {N:Variables} button, then {N:+ Variable}). The script uses it."),

 ('h2', "1. Open the scripts folder", 'ouvrir'),
 ('ol', [
  "Tap {N:Outils}, then {N:Scripts...}.",
 ]),
 ('img', 'menus/{langue}/outils.png', "The {N:Outils} menu open on {N:Scripts...}"),
 ('p', "The {N:Assets} window opens on the {N:Scripts} folder. It stays empty until a script is written."),
 ('img', 'noeud_script_2.jpg', "The {N:Scripts} folder, with the row of buttons at the top"),

 ('h2', "2. Write the script", 'ecrire'),
 ('ol', [
  "Tap **{N:Créer}**, type the name of the script and confirm: it appears in the list. (Before test build 219, it is simply named “Script”.)",
  "Tap **{N:Modifier}**: the writing window opens, with the keyboard.",
  "Erase everything, then type (or paste) the script below.",
  "Tap **{N:Enregistrer}**.",
 ]),
 ('tip', 'In the writing window, the ↶ and ↷ keys undo and redo the last typing, and ↻ rotates the screen so you can write upright (from test build 219).'),
 ('code', 'soigner'),
 ('p', "The first three lines are the **header**. This is what turns the script into a node:"),
 ('ul', [
  "`-- node: Soigner`: the name of the node in the “+” menu.",
  "`-- input: quantite = 10`: a **box** on the card, worth 10 at the start. In the script, it is the variable `quantite` (amount).",
  "`-- outputs: soigne, deja_plein`: two named **outputs** (healed, already full). The script picks which one fires with `return \"soigne\"` or `return \"deja_plein\"`.",
 ]),

 ('h2', "3. Check", 'verifier'),
 ('p', "Tap the script in the list. The bottom line says what YopNext understood: “Node “Soigner” · 1 box(es) · 2 output(s) · “+” menu of the nodes”. If there is a mistake, it says which one and on which line."),
 ('img', 'noeud_script_3.jpg', "The script is recognised as a node: 1 box, 2 outputs"),
 ('tip', "The node name comes from the `-- node:` line, not from the file name. You can still give the file a clear name with {N:Renommer}."),

 ('h2', "4. Find the node", 'trouver'),
 ('ol', [
  "Open the **{N:Nœuds}** page and tap the **+** button.",
  "In {N:Chercher :}, type “soi”. Your node is also in the {N:Jeu et scènes} family.",
 ]),
 ('img', 'noeud_script_4.jpg', "Searching “soi”: two “Soigner” nodes"),
 ('att', "There are **two** “Soigner” nodes! In the list, the **green** one is your script. The **blue** one is a node already built into YopNext (Points and Maximum boxes). Pick the green one. To avoid confusion, give your nodes a name that does not already exist in YopNext."),
 ('p', "On the placed card: the first menu picks the object (in the script it is called `self`), then comes the **quantite** box. On the right, three outputs: **soigne**, **deja_plein** and **{N:ensuite}**."),

 ('img', 'noeud_script_5.jpg', 'Your “Soigner” card: the quantite box and the soigne, deja_plein, {N:ensuite} outputs'),

 ('h2', "5. Connect it to other nodes", 'relier'),
 ('ol', [
  "Place the **{N:Au démarrage}** node and connect it to **Soigner**.",
  "Connect the **soigne** output to a **{N:Afficher}** node that writes: “Healed! Health: {sante}”.",
  "Connect the **deja_plein** output to another **{N:Afficher}** that writes: “Already in great shape”.",
  "Tap **{N:▶  Jouer}**: health goes from 50 to 60, and the message says so.",
 ]),
 ('tip', "Change the **quantite** box on the card (for example 60): health goes up to 100 at most, and the next time it is the **deja_plein** output that fires."),

 ('h2', '6. Boxes with a menu', 'cases'),
 ('tip', 'From test build 219.'),
 ('p', 'A box does not have to be a number you type. What you put after the `=` decides what the card shows:'),
 ('ul', [
  '`-- input: cible = object`: a **menu of the objects** of the scene. The script receives the object itself: `cible.x`, `cible:hide()`… (or `nil` if nothing is chosen).',
  '`-- input: actif = yes` (or `no`): a **Yes / No** menu. The script receives `true` or `false`.',
  '`-- input: mode = lent | vite`: a **list of choices**. The script receives the chosen text.',
  '`-- input: compteur = variable`: the **menu of variables**. The script receives the name of the variable: `get(compteur)`, `set(compteur, 5)`.',
 ]),
 ('code', 'viser'),
 ('tip', 'A green node plugged into the box always wins over the menu.'),

 ('h2', "Rules to remember", 'regles'),
 ('ul', [
  "**4 boxes at most** (four `-- input:` lines; 2 before test build 220). A box accepts a number or a formula; the first two also accept a green node.",
  "**2 outputs at most**, plus “{N:ensuite}”.",
  "Without the `-- outputs:` line, the node has a single output, like an ordinary action.",
  "If the script returns nothing (no `return`), only “{N:ensuite}” fires.",
  "If you change the header later, cards already placed update by themselves (from test build 219; before that, delete the card and place it again).",
  "If the script uses a variable that does not exist (here `sante`), a banner says which line is the problem, and the game keeps running.",
 ]),

 ('h2', "Going further", 'plus'),
 ('p', "A script can also **give a value** without a node header: place the green node **{N:Valeur d'un script}** and pick the script; its value is what the script returns with `return`."),
 ('code', 'vert'),
 ('p', "Every command a script understands is in the guide [Scripts in YopNext](guide:scripts)."),
]
