"""“Create a node with a script” guide (YopD), in English. Same blocks, same order as fr.py."""
TITRE = "Create a node with a script"
MENU = "Create a node with a script"
SOUS_TITRE = "Guide · step by step, with screenshots"
DESCRIPTION = "In YopD, turn a small Lua script into a node: write it, check it, find it in the “+” menu and connect it to other nodes."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopD, from test build 199. The screenshots are in French. In them, the node is called “Soigner” (Heal hero)."
PIED = "YopD · create a node with a script"
BLOCS = [
 ('h2', "What we are going to do", 'but'),
 ('p', "We write a small script that heals the hero, then use it like any other node: the **Heal hero** node, with one box and two outputs. Once it is written, anyone can place it without ever seeing the script."),
 ('tip', "Before you start: create a game variable named `health`, worth 50 at the start ({N:Nœuds} page, {N:Variables} button, then {N:+ Variable}). The script uses it."),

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
  "`-- node: Heal hero`: the name of the node in the “+” menu.",
  "`-- input: amount = 10`: a **box** on the card, worth 10 at the start. In the script, it is the variable `amount`.",
  "`-- outputs: healed, already_full`: two named **outputs**. The script picks which one fires with `return \"healed\"` or `return \"already_full\"`.",
 ]),
 ('tip', "The names are up to you, in any language: only the commands (`return`, `wait`, `show`…) must stay as they are. Write the same name everywhere. The easiest names have no spaces and no accents."),

 ('h2', "3. Check", 'verifier'),
 ('p', "Tap the script in the list. The bottom line says what YopD understood: “Node “Heal hero” · 1 box(es) · 2 output(s) · “+” menu of the nodes”. If there is a mistake, it says which one and on which line."),
 ('img', 'noeud_script_3.jpg', "The script is recognised as a node: 1 box, 2 outputs"),
 ('tip', "The node name comes from the `-- node:` line, not from the file name. You can still give the file a clear name with {N:Renommer}."),

 ('h2', "4. Find the node", 'trouver'),
 ('ol', [
  "Open the **{N:Nœuds}** page and tap the **+** button.",
  "In {N:Chercher :}, type “heal”. Your node is also in the {N:Jeu et scènes} family.",
 ]),
 ('img', 'noeud_script_4.jpg', "The search in the French YopD (“soi”): your node is the green one"),
 ('att', "In the list, the **green** node is your script. In the French screenshot, the **blue** one has the same name: it is a node already built into YopD. To avoid confusion, give your nodes a name that does not already exist in YopD."),
 ('p', "On the placed card: the first menu picks the object (in the script it is called `self`), then comes the **amount** box. On the right, three outputs: **healed**, **already_full** and **{N:ensuite}**."),

 ('img', 'noeud_script/{langue}/carte.png', "Your “Heal hero” card: the amount box and the healed, already_full, {N:ensuite} outputs"),

 ('h2', "5. Connect it to other nodes", 'relier'),
 ('ol', [
  "Place the **{N:Au démarrage}** node and connect it to **Heal hero**.",
  "Connect the **healed** output to a **{N:Afficher}** node that writes: “Healed! Health: {health}”.",
  "Connect the **already_full** output to another **{N:Afficher}** that writes: “Already in great shape”.",
  "Tap **{N:▶  Jouer}**: health goes from 50 to 60, and the message says so.",
 ]),
 ('tip', "Change the **amount** box on the card (for example 60): health goes up to 100 at most, and the next time it is the **already_full** output that fires."),

 ('h2', '6. Boxes with a menu', 'cases'),
 ('tip', 'From test build 219.'),
 ('p', 'A box does not have to be a number you type. What you put after the `=` decides what the card shows:'),
 ('ul', [
  '`-- input: target = object`: a **menu of the objects** of the scene. The script receives the object itself: `target.x`, `target.visible = false`… (or `nil` if nothing is chosen).',
  '`-- input: active = yes` (or `no`): a **Yes / No** menu. The script receives `true` or `false`.',
  '`-- input: mode = slow | fast`: a **list of choices**. The script receives the chosen text.',
  '`-- input: counter = variable`: the **menu of variables**. The script receives the name of the variable: `get(counter)`, `set(counter, 5)`.',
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
  "If the script uses a variable that does not exist (here `health`), a banner says which line is the problem, and the game keeps running.",
 ]),

 ('h2', "Going further", 'plus'),
 ('p', "A script can also **give a value** without a node header: place the green node **{N:Valeur d'un script}** and pick the script; its value is what the script returns with `return`."),
 ('code', 'vert'),
 ('p', "Every command a script understands is in the guide [Scripts in YopD](guide:scripts)."),
]
