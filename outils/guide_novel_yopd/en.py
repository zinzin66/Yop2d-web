"""Guide « Le mode Novel » (YopD), in English (same blocks as fr.py)."""
TITRE = "Novel mode: a story made of cards"
MENU = "Novel mode"
SOUS_TITRE = "Overview · with screenshots"
DESCRIPTION = "In YopD, build a visual novel like a comic strip: every card is a real scene, you link the cards, choose when to move on to the next one, and add nodes only if you want to."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopD. The screenshots come from test build 206, in French. This page will grow little by little."
PIED = "YopD · Novel mode"
BLOCS = [
 ('h2', "A story you build like a comic strip", 'idee'),
 ('p', "In **{N:Novel}** mode, your story is a **map**: every card is a scene, and arrows link them. You see your whole story at a glance, with its paths and its endings."),
 ('p', "Every card is a **real YopD scene**: background, characters, dialogue… and everything the engine can do. A complete story, with choices and several endings, is made **without a single node**. Nodes are there as an extra, to make a scene even more alive."),

 ('h2', "1. Create a Novel project", 'creer'),
 ('ol', [
  "On YopD's home screen, tap **{N:+ Créer un projet...}**.",
  "Type the **{N:Nom du jeu}**.",
  "Under **{N:Première scène}**, choose **{N:Novel}**.",
  "Choose the screen: **{N:Paysage (couché)}** or **{N:Portrait (debout)}**.",
  "Tap **{N:Créer}**.",
 ]),
 ('img', 'novel_1.jpg', "The {N:Nouveau projet} window, with {N:Novel} chosen"),
 ('tip', "YopD makes a **{N:Écran titre}** for you (the {N:Départ} scene) and the **{N:Menu du joueur}** (saves, history, auto reading…). They are ordinary scenes: change them as you like."),

 ('h2', "2. The story map", 'carte'),
 ('p', "The **{N:Histoire}** button at the top opens the map. Every card shows a picture of its scene."),
 ('img', 'novel_2.jpg', "The map: {N:Écran titre}, then “La rencontre”, then “Lina et Tom”, which leads to two scenes"),
 ('ul', [
  "**Tap** a card to select it; **tap it again** to open it.",
  "**Drag** a card to move it; drag the background to move around the map.",
  "The **{N:Scènes}** panel on the left: {N:+ Nouvelle}, {N:Ouvrir}, {N:Dupliquer}, {N:Renommer}, {N:Départ} (the scene where the game starts), {N:Dupliquer sans les textes} (the copy keeps the background, the characters and the arrows, but not the lines) and {N:Supprimer}.",
  "The **{N:Menu du joueur}** sits apart (“HUD” label): it shows on top of the whole story, you don't link it.",
 ]),

 ('h2', "3. Link the cards", 'relier'),
 ('ol', [
  "Pull the small **▶** arrow on the right of a card onto another card: the two scenes are linked.",
  "Drop the arrow on an empty spot: YopD creates a **new scene**, already linked.",
  "Two arrows leaving the same card make a **choice**: the wires turn orange.",
 ]),

 ('h2', "4. Inside a card: a real scene", 'scene'),
 ('p', "Open a card: it is a YopD scene, with its background and its characters. A bar at the bottom gathers everything you need to tell the story:"),
 ('img', 'novel_4.jpg', "The scene “Dans la maison” (In the house) and the bottom bar"),
 ('ul', [
  "**{N:Personnages}**: who is in the scene.",
  "**{N:Dialogue}**: the lines, in a table (who speaks, the text, on tap or after a few seconds).",
  "**{N:Suite de la scène|Suite}**: when and to which scene the story goes on (see below).",
  "**{N:Ambiance}**, **{N:Style}**: the atmosphere of the scene and the look of the texts.",
  "**{N:Chrono}**: a time limit to answer.",
  "**{N:Champ de texte}**: the player types something (their name, a code…).",
  "**{N:Langues}**: the story in several languages.",
 ]),

 ('h2', "5. The Next window: when to move on to the next scene", 'suite'),
 ('p', "Every arrow of the map appears here, with the name of the scene it leads to. For each one, **{N:quand :}** says what sets it off:"),
 ('img', 'novel_5.jpg', "The 5 ways to move on to the next scene"),
 ('ul', [
  "**{N:fin du dialogue}**: the story goes on as soon as the last line is read.",
  "**{N:une réponse}**: a button appears, with the text you type (here “Je vais vous aider !”, I'll help you!).",
  "**{N:un chrono}**: the story goes on after a few seconds.",
  "**{N:un toucher}**: the player taps an object in the scene (a door, a key…).",
  "**{N:une variable}**: the story goes on if a variable has the right value (the right code, enough hearts…).",
 ]),
 ('p', "Under an answer, **{N:donne :}** changes a variable when the player picks it: for example “amitie” {N:ajoute} 1. That is how you count friendship hearts."),
 ('img', 'novel_3.jpg', "Two answers: the first one gives +1 to “amitie”"),
 ('ul', [
  "**{N:Choisir sur l'image}**: place the answer buttons wherever you want on the picture.",
  "**{N:Voir la carte}**: back to the story map.",
  "**{N:+ Lancer mon nœud}**: instead of going to a scene, the arrow runs one of your nodes (for example a short animation before going on).",
 ]),
 ('tip', "All this works **without nodes**: YopD reads the arrows by itself. A whole story, with its choices, its timers and several endings, is built with the map and the {N:Suite de la scène|Suite} window."),

 ('h2', "6. Nodes, to go further (if you want)", 'noeuds'),
 ('p', "Since every card is a real scene, you can open its **{N:Nœuds}** page and add anything YopD can do. A few ideas:"),
 ('ul', [
  "**A video**: put a {N:Vidéo} object in the scene, then the {N:Jouer la vidéo} node (an intro, a memory, a TV screen…).",
  "**Animations**: a character who hops, a door that opens, with {N:Jouer une animation}.",
  "**A mini-game**: a scene can be a real little 2D game. See [A mini-game in your story](guide:novel#mini-jeu).",
  "**The Novel nodes**: {N:Quand le dialogue est fini}, {N:Lancer le dialogue}, {N:Aller à la ligne du dialogue}, {N:Poser un choix}…",
 ]),
 ('p', "Whatever your imagination wants: the map tells the story, the nodes bring it to life."),

 ('h2', "7. A mini-game in your story", 'mini-jeu'),
 ('p', "A mini-game is a scene like any other: on the map, tap **{N:+ Nouvelle}** and build your game in it. Then choose how it enters the story:"),
 ('ul', [
  "**Instead of the picture** (the simplest): link the scene before it to the mini-game with an arrow, like any other card.",
  "**On top of the picture**: in the story scene, the {N:Quand le dialogue est fini} node, then {N:Ouvrir le HUD} with the mini-game scene. The background stays behind it.",
  "**Inside the scene**: the same, with {N:Placer une scène} instead of {N:Ouvrir le HUD}. Its objects are added to your scene, like a prefab (the {N:→ Prefab} button does not exist in a Novel project).",
 ]),
 ('img', 'novel_6.jpg', "The mini-game open on top of the story picture"),
 ('img', 'novel/{langue}/lancer.png', "In the story scene"),
 ('p', "**To return to the story**, the mini-game decides. When the player wins, use {N:Aller à la scène} and choose what comes next. Variables keep their value: a score or a choice still counts afterwards."),
 ('img', 'novel/{langue}/gagner.png', "In the mini-game: the player touches the bear, and the story goes on"),
 ('att', "Only one HUD can be open. If your mini-game is a HUD, open the **{N:Menu du joueur}** again just before {N:Aller à la scène}, as in the picture. Otherwise the mini-game starts again in the next scene."),
 ('att', "With {N:Ouvrir le HUD} or {N:Placer une scène}, YopD does not show its own joystick. Add a **{N:Joystick}** and a **{N:Bouton d'action}** to the mini-game scene."),
 ('att', "The “{N:une variable}” arrow is checked only once, at the end of the dialogue. It does not get you out of a mini-game: use {N:Aller à la scène}."),
 ('p', "**What about 3D?** The cards of a Novel project are in 2D. To mix a story and a 3D game, create a 2D or 3D project: it accepts both kinds of scenes. Tell your story with the {N:Dire} and {N:Poser un choix} nodes, without the map."),

 ('h2', "To go further", 'plus'),
 ('p', "To see a complete story, open the **{N:Exemples}** tab of YopD's home screen and download “Where is Pompon?”: timer, hidden key, code chest, the player's name and 4 endings."),
 ('p', "Want a node of your own? Read [Create a node with a script](guide:noeud-script)."),
]
