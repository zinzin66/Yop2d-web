"""YopD scripts guide, English. Same blocks, same order as fr.py."""
TITRE = "Scripts in YopD"
SOUS_TITRE = "Guide · going further than nodes"
DESCRIPTION = "Writing small scripts in YopD: create a script, run it from a node, variables, objects, joystick, camera, and turning a script into a node."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopD, from test build 202. Scripts are optional: all of YopD can be used without writing a single line."
TABLE = ("What you write", "What it does")
PIED = "YopD · scripts guide"
BLOCS = [
 ('h2', "What is a script?", 'quoi'),
 ('p', "A script is a short text that gives orders to YopD, line after line. It does the same job as nodes, but in a few lines instead of many cards. Orders are written **in English**, as they are, in every language."),
 ('p', "Scripts and nodes work **together**: a node runs a script, the script reads and changes the same variables as the nodes, and a script can even become a node that anyone can place without seeing the text."),
 ('tip', "No need to learn everything: in YopD, {N:Outils} → {N:Aide} → {N:Scripts (aide)...} shows the list of all orders, with a short explanation for each."),

 ('h2', "1. Create your first script", 'creer'),
 ('ol', [
  "Tap {N:Outils} → {N:Scripts...}: the {N:Assets} window opens on the **{N:Scripts}** folder.",
  "Tap **{N:Créer}**: an example script appears in the list.",
  "Tap **{N:Modifier}**: the writing window opens, with the keyboard. Above the keyboard, a row gives the useful signs ( ) \" = + − …",
  "Erase the example and write the line below, then tap **{N:Enregistrer}**.",
 ]),
 ('code', 'premier'),
 ('p', "When you tap a script in the list, YopD reads it again: it answers that the script is well written, or it shows the mistake and its line number."),
 ('h2', "Writing upright, on a phone", 'debout'),
 ('p', "The writing window has 3 keys at the top: **↶** undoes the last typing, **↷** redoes it, and **↻** turns the screen so you can write **upright** (from test build 219). Upright, the screen is taller: you see more lines and the keyboard gets in the way less, which is much more comfortable on a phone. When you close the window, the screen lies back down on its own."),
 ('video', 'uVZj8gs9XNE', "The video: the ↻ key to write a script upright"),
 ('img', 'scripts_ecrire_couche.jpg', "The writing window lying down, with ↶ ↷ ↻ at the top (screenshot in French)"),
 ('img', 'scripts_ecrire_debout.jpg', "The same script after ↻: the screen is upright"),
 ('tip', "**{N:Fermer}** never loses your work by mistake: if the text has changed, YopD asks “{N:Fermer sans enregistrer ?}” before closing."),

 ('h2', "2. Run it from a node", 'lancer'),
 ('ol', [
  "Open the **{N:Nœuds}** page.",
  "Place the **{N:Au démarrage}** node, then the **{N:Lancer un script}** node ({N:Jeu et scènes} family), and link them.",
  "On the card, the **first menu** picks an object and the **second** picks the script.",
  "Start the game: the “Hello!” banner appears.",
 ]),
 ('tip', "The object picked in the first menu is called **`self`** in the script. It is “the object the script works on”."),

 ('h2', "3. Variables", 'variables'),
 ('p', "A game or scene variable is written **by its name**, as in nodes. If the script changes it, texts like “Score: {score}” and nodes see it right away. The word `local` creates a variable that only exists in the script."),
 ('code', 'variables'),
 ('p', "If the name has a space or an accent, use `get(\"my name\")` and `set(\"my name\", 5)`."),

 ('h2', "4. Objects", 'objets'),
 ('p', "`self` is the node's object. `object(\"Door\")` finds an object by its name, and `objects(\"enemy\")` gives all objects carrying that tag. After a dot, you read or change what you want: position, angle, size, visible, text…"),
 ('code', 'objets'),
 ('p', "Positions and sizes are in **metres**, as in nodes (100 image pixels = 1 metre)."),

 ('h2', "5. A short script, or a script that lasts", 'dure'),
 ('p', "An ordinary script does its job **in one go**, then it is over. To do something **every frame** (spin, move forward, watch), write a function called `update`. YopD calls it again and again; `dt` is the time since the previous frame."),
 ('code', 'update'),
 ('p', "A lasting script stops with the **{N:Arrêter un script}** node, with the `stop()` order written in the script, when its object is destroyed, or when the scene changes."),

 ('h2', "6. Waiting", 'attendre'),
 ('p', "`wait(1)` puts the script to sleep for 1 second. The game itself goes on. Then the script resumes at the next line: handy for a countdown or a little staging."),
 ('code', 'wait'),
 ('att', "`wait` does not work inside `update`, nor in a green node: YopD says so in a banner."),

 ('h2', "7. Joystick, finger and buttons", 'manette'),
 ('p', "A script reads the joystick with `joystick_x` and `joystick_y` (from −1 to 1), the finger with `touch_x`, `touch_y` and `touching`, the tilted device with `tilt_x` and `tilt_y`. `button(\"jump\")` tells whether a game button is held: `\"left\"`, `\"right\"`, `\"jump\"` or `\"action\"`."),
 ('code', 'manette'),
 ('tip', "The joystick and the buttons show up on screen by themselves as soon as a script uses them."),

 ('p', "From test build 219, a script also knows **which object is under the finger**: `self.touched` says whether the finger is on the object, `touched_object` gives the touched object (or `nil` if there is none) and `object_at(x, y)` gives the object found at a place. The same words work in formulas, and there are the nodes **{N:Si le doigt est sur l'objet}** and **{N:Objet sous le doigt}**. From test build 220, a script running on an object can also have an `on_tap()` function: it runs once, at the moment the finger lands on that object."),
 ('code', 'doigt'),

 ('h2', "8. Camera, jumping, pushing", 'camera'),
 ('p', "`camera(self)` makes the camera follow the object, `camera(0, 0)` places it somewhere, `camera()` leaves it fixed. `zoom` and `shake` set the zoom and shake the screen. `self:jump(2)` makes the object jump and `self:push(90, 5)` pushes it (angle, force): they do exactly what the nodes of the same name do."),
 ('code', 'camera'),

 ('h2', "9. A script becomes a node", 'noeud'),
 ('p', "If a script starts with a **header**, it appears by itself in the “+” menu of nodes, in turquoise. A beginner can then place it like any other node, without ever seeing the text."),
 ('code', 'noeud'),
 ('ul', [
  "`-- node: Heal hero`: the name of the node.",
  "`-- input: amount = 10`: a **field** on the card, with its starting value. In the script, it is a variable of that name. Four fields at most (two before test build 220).",
  "`-- outputs: healed, already_full`: two named **outputs**. The script chooses with `return \"healed\"`. Two outputs at most, besides “{N:ensuite}”.",
 ]),
 ('tip', "The names are up to you, in any language: only the commands (`return`, `wait`, `show`…) must stay as they are. Write the same name everywhere. The easiest names have no spaces and no accents."),
 ('p', "A script can also **give a value** to a green node. Place the green node **{N:Valeur d'un script}**, pick the script: its value is what the script returns with `return`."),
 ('code', 'vert'),
 ('att', "The green node **reads the script again from the top** each time its value is asked for, in one go: `update` is not called there and `local` variables start again from zero. It does not see the variables of a script started by {N:Lancer un script} either: each run has its own. To give nodes a value worked out in `update`, store it in a game or scene variable (created in the {N:Variables} window): nodes read it directly."),
 ('code', 'partager'),

 ('h2', "10. When it does not work", 'erreurs'),
 ('ul', [
  "A typing mistake never breaks the game: a banner says **which script**, **which line** and why, then the game goes on.",
  "A script that runs forever is stopped by YopD itself.",
  "`print(n)` writes a value in the log of the {N:Variables} window, during the game: handy to understand what is going on.",
  "A script cannot touch files or the phone: it only commands the game.",
 ]),

 ('h2', "11. A complete example", 'exemple'),
 ('p', "On YopD's home page, **{N:Exemples}** tab, open **Flower rain (scripts)**: a whole little game made of 3 nodes and 2 scripts explained line by line. Open the {N:Scripts} folder of the {N:Assets} to read them, then change a number to see what it does."),

 ('h2', "All the orders", 'ordres'),
 ('ordres',),
]
ORDRES = {
 'bases': "The basics", 'jeu': "The game", 'objets': "Objects", 'camera': "The camera",
 'o_note': "A note for yourself: YopD does not read it", 'o_local': "A variable of the script only", 'o_var': "A game or scene variable",
 'o_get': "The same, by its name (spaces, accents)", 'o_if': "If… else", 'o_for': "Repeat 10 times", 'o_tap': 'When the object is tapped (build 220)', 'o_update': "Every frame",
 'o_wait': "Wait 1.5 seconds, then go on", 'o_stop': "Stop this script", 'o_random': "A random number from 1 to 6",
 'o_time': "Seconds of play", 'o_calc': "A YopD formula", 'o_joy': "The joystick, from −1 to 1", 'o_touch': "Where the finger is; is it down?", 'o_touched_object': "The object under the finger; the object at this place (test build 219)",
 'o_tilt': "The tilted device", 'o_button': "Is this game button held?",
 'o_message': "A banner for 2 seconds", 'o_show': "A big text; erase it", 'o_print': "Write in the log",
 'o_sound': "Play a sound (its name, or 1 to 4)", 'o_music': "Play a music; stop it", 'o_scene': "Go to a scene",
 'o_call': "Fire the “{N:Quand on appelle}” event", 'o_run': "Run one of “My nodes”",
 'o_self': "The object picked in the node", 'o_other': "The other object, after a contact", 'o_object': "An object by its name",
 'o_objects': "All objects of a tag; all objects", 'o_create': "A copy of the object", 'o_pos': "Its position",
 'o_taille': "Its width, its height", 'o_size': "Its scale (1 = normal), its angle", 'o_opacity': "Its opacity (0 to 100); visible or not",
 'o_text': "Its text, its tag, its name", 'o_life': "Its life; a variable of the object", 'o_speed': "Its speed",
 'o_touches': "Do these two objects touch?", 'o_touched': "Is the finger on it? (test build 219)", 'o_push': "Push (angle, force); jump", 'o_destroy': "Destroy it; does it still exist?",
 'o_camera': "The camera follows the object; is placed; stays fixed", 'o_camxy': "Where the camera is", 'o_zoom': "Zoom; shake (seconds)",
}
