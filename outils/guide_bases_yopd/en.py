"""Page « Les bases avec les nœuds » (YopD), langue : en. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "The basics with nodes"
MENU = "The basics with nodes"
SOUS_TITRE = "Mini cards: one picture, a few nodes, the settings. That's all."
DESCRIPTION = "Mini cards for beginners in YopD: move an object, jump, score, lives, change scene, play a sound… A picture of the connected nodes and their settings."
DEPUIS = "The names **btn1**, **player**, **coin**… are examples: use the names of your own objects."
PIED = "YopD · The basics with nodes"
BLOCS = [
 ('ul', [
  "[Move an object with a button](#deplacer-bouton)",
  "[Move while the button is held](#tenir)",
  "[Jump with a button](#sauter)",
  "[Show the score](#afficher-score)",
  "[Collect a coin](#ramasser)",
  "[Lose a life](#perdre-vie)",
  "[Restart when there are no lives left](#recommencer)",
  "[Do something when the score is 10](#score-10)",
  "[Change scene](#changer-scene)",
  "[Hide and show an object](#cacher-montrer)",
  "[Play a sound](#jouer-son)",
  "[Wait, then act](#attendre)",
  "[Shoot a bullet](#tirer)",
  "[Destroy an enemy with a bullet](#toucher-ennemi)",
  "[An enemy that chases the player](#poursuivre)",
  "[Make enemies appear](#apparaitre)",
  "[Tap an object to make it disappear](#toucher-detruire)",
  "[A key that opens a door](#cle-porte)",
  "[Go back to the start after a fall](#tomber)",
  "[The camera follows the player](#camera-suit)",
  "[A countdown](#temps)",
  "[A random number](#hasard)",
  "[Add music](#musique)",
  "[Keep the score when the game is closed](#garder-partie)",
 ]),

 ('h2', "Move an object with a button", 'deplacer-bouton'),
 ('p', "Each tap on **btn1** moves **player** one metre to the right."),
 ('img', 'bases/{langue}/deplacer_bouton.png', "{N:Au clic sur un objet} → {N:Déplacer de}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: choose **btn1**.",
  "**{N:Déplacer de}**: choose **player**, **{N:X en plus}** = 1, **{N:Y en plus}** = 0.",
 ]),
 ('tip', "To the left: X = -1. Up: X = 0 and Y = 1. Distances are in metres: with 10, the object would soon leave the screen."),

 ('h2', "Move while the button is held", 'tenir'),
 ('p', "**player** moves as long as the finger stays on **btn1**, and stops when it is lifted."),
 ('img', 'bases/{langue}/tenir.png', "{N:Au clic sur un objet} → {N:Avancer} · {N:Fin de clic sur un objet} → {N:Arrêter}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: choose **btn1**.",
  "**{N:Avancer}**: choose **player**, 3 m/s.",
  "**{N:Fin de clic sur un objet}**: choose **btn1**.",
  "**{N:Arrêter}**: choose **player**.",
 ]),
 ('tip', "These are two small separate chains. To go left, use -3."),

 ('h2', "Jump with a button", 'sauter'),
 ('p', "Each tap on **btn1** makes **player** jump."),
 ('img', 'bases/{langue}/sauter.png', "{N:Au clic sur un objet} → {N:Sauter}"),
 ('ul', [
  "**First**: the behavior of **player** is **{N:Tombe (gravité)}**, and the ground is **{N:Solide (ne bouge pas)}**.",
  "**{N:Au clic sur un objet}**: choose **btn1**.",
  "**{N:Sauter}**: choose **player**, 2 m.",
 ]),
 ('tip', "With the **{N:Personnage de plateforme}** [behavior](guide:comportement), the jump button is already there: no node needed."),

 ('h2', "Show the score", 'afficher-score'),
 ('p', "Each tap on **btn1** adds 1 point, and the text on screen updates by itself."),
 ('img', 'bases/{langue}/afficher_score.png', "{N:Au clic sur un objet} → {N:Ajouter à variable}"),
 ('ul', [
  "**First**: create a variable **score**, a whole number starting at 0 ([how to](guide:variables)).",
  "**{N:Texte}**: add a **{N:Texte}** object and write `Score: {score}` in it. During the game, `{score}` becomes the number. No node for that!",
  "**{N:Au clic sur un objet}**: choose **btn1**.",
  "**{N:Ajouter à variable}**: choose **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "This works with all your variables, for example `Lives: {lives}`."),

 ('h2', "Collect a coin", 'ramasser'),
 ('p', "When **player** touches a coin, it disappears and the score goes up by 1. These 3 nodes work for all the coins."),
 ('img', 'bases/{langue}/ramasser.png', "{N:Quand touche un tag} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**First**: in the settings of each coin, write **coin** in the **{N:Tag}** box. A tag is a label shared by several objects.",
  "**{N:Quand touche un tag}**: choose **player**, **{N:Tag}** = **coin**.",
  "**{N:Détruire}**: choose **{N:L'objet concerné}**. That is the coin that was just touched.",
  "**{N:Ajouter à variable}**: choose **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "To add a sound, connect **{N:Jouer un son}** at the end."),

 ('h2', "Lose a life", 'perdre-vie'),
 ('p', "When **player** touches an enemy, it loses a life."),
 ('img', 'bases/{langue}/perdre_vie.png', "{N:Quand touche un tag} → {N:Ajouter à variable}"),
 ('ul', [
  "**First**: create a variable **lives** starting at 3, and write **enemy** in the **{N:Tag}** box of each enemy.",
  "**{N:Quand touche un tag}**: choose **player**, **{N:Tag}** = **enemy**.",
  "**{N:Ajouter à variable}**: choose **lives**, **{N:Combien en plus}** = -1.",
 ]),
 ('tip', "To gain a life, do the same with 1 instead of -1."),

 ('h2', "Restart when there are no lives left", 'recommencer'),
 ('p', "As soon as **lives** reaches 0, the game starts again from the beginning, with all the lives."),
 ('img', 'bases/{langue}/recommencer.png', "{N:Variable changée} → {N:Si variable} → {N:Recommencer le jeu}"),
 ('ul', [
  "**{N:Variable changée}**: choose **lives**.",
  "**{N:Si variable}**: choose **lives**, **{N:est au plus}**, 0.",
 ]),
 ('tip', "Make sure the last node is connected to the **{N:oui}** output. This card goes with “Lose a life”."),

 ('h2', "Do something when the score is 10", 'score-10'),
 ('p', "As soon as **score** reaches 10, a message appears."),
 ('img', 'bases/{langue}/score_10.png', "{N:Variable changée} → {N:Si variable} → {N:Petit message}"),
 ('ul', [
  "**{N:Variable changée}**: choose **score**.",
  "**{N:Si variable}**: choose **score**, **{N:est égale à}**, 10.",
  "**{N:Petit message}**: **{N:Le texte}** = **You win!**",
 ]),
 ('tip', "If the score can jump from 9 to 12, choose **{N:est au moins}** instead of **{N:est égale à}**. Make sure the last node is connected to the **{N:oui}** output."),

 ('h2', "Change scene", 'changer-scene'),
 ('p', "A tap on **btn1** opens another scene."),
 ('img', 'bases/{langue}/changer_scene.png', "{N:Au clic sur un objet} → {N:Aller à la scène}"),
 ('ul', [
  "**First**: create the second scene.",
  "**{N:Au clic sur un objet}**: choose **btn1**.",
  "**{N:Aller à la scène}**: choose **Level 2**.",
 ]),
 ('tip', "For a smoother change, use the **{N:Aller à la scène en fondu}** node."),

 ('h2', "Hide and show an object", 'cacher-montrer'),
 ('p', "**btn1** hides **player**, **btn2** brings it back."),
 ('img', 'bases/{langue}/cacher_montrer.png', "{N:Au clic sur un objet} → {N:Cacher} · {N:Au clic sur un objet} → {N:Montrer}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: choose **btn1**.",
  "**{N:Cacher}**: choose **player**.",
  "**{N:Au clic sur un objet}**: choose **btn2**.",
  "**{N:Montrer}**: choose **player**.",
 ]),
 ('tip', "With **{N:Détruire}**, the object is gone for good. With **{N:Cacher}**, it can come back."),

 ('h2', "Play a sound", 'jouer-son'),
 ('p', "Each tap on **btn1** plays a sound."),
 ('img', 'bases/{langue}/jouer_son.png', "{N:Au clic sur un objet} → {N:Jouer un son}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: choose **btn1**.",
  "**{N:Jouer un son}**: choose **{N:Pièce}**.",
 ]),
 ('tip', "The sounds you added to your project are in the same list."),

 ('h2', "Wait, then act", 'attendre'),
 ('p', "2 seconds after the tap on **btn1**, **player** disappears."),
 ('img', 'bases/{langue}/attendre.png', "{N:Au clic sur un objet} → {N:Attendre} → {N:Cacher}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: choose **btn1**.",
  "**{N:Attendre}**: 2 s.",
  "**{N:Cacher}**: choose **player**.",
 ]),
 ('tip', "While waiting, the rest of the game goes on."),

 ('h2', "Shoot a bullet", 'tirer'),
 ('p', "Each tap on **btn1** makes **player** shoot a bullet straight ahead."),
 ('img', 'bases/{langue}/tirer.png', "{N:Au clic sur un objet} → {N:Tirer}"),
 ('ul', [
  "**First**: place a **bullet** object off screen. It's the model: each shot makes a copy of it.",
  "**{N:Au clic sur un objet}**: choose **btn1**.",
  "**{N:Tirer}**: choose **player**, **bullet**, 8 m/s.",
 ]),
 ('tip', "In **{N:Tirer}**, first choose who shoots, then the bullet. The bullet disappears by itself when it leaves the screen."),

 ('h2', "Destroy an enemy with a bullet", 'toucher-ennemi'),
 ('p', "When a bullet touches an enemy, the enemy disappears."),
 ('img', 'bases/{langue}/toucher_ennemi.png', "{N:Quand touche un tag} → {N:Détruire}"),
 ('ul', [
  "**First**: write **enemy** in the **{N:Tag}** box of each enemy.",
  "**{N:Quand touche un tag}**: choose **bullet**, **{N:Tous ses pareils}**, **{N:Tag}** = **enemy**.",
  "**{N:Détruire}**: choose **{N:L'objet concerné}**. It's the enemy that was just hit.",
 ]),
 ('tip', "This card goes with “Shoot a bullet”. To earn points, connect **{N:Ajouter à variable}** at the end."),

 ('h2', "An enemy that chases the player", 'poursuivre'),
 ('p', "As soon as the game starts, the enemy moves toward **player** and follows it everywhere."),
 ('img', 'bases/{langue}/poursuivre.png', "{N:Au démarrage} → {N:Poursuivre}"),
 ('ul', [
  "**{N:Poursuivre}**: choose **enemy**, **player**, 2 m/s.",
 ]),
 ('tip', "First choose who chases, then who is chased. To give the player a chance, keep the enemy slower."),

 ('h2', "Make enemies appear", 'apparaitre'),
 ('p', "Every 2 seconds, a new enemy falls from the top of the screen, never in the same place."),
 ('img', 'bases/{langue}/apparaitre.png', "{N:Toutes les} → {N:Créer une copie à} · {N:Nombre au hasard}"),
 ('ul', [
  "**First**: place an **enemy** object off screen, with the **{N:Tombe (gravité)}** [behavior](guide:comportement). It's the model.",
  "**{N:Toutes les}**: 2 s.",
  "**{N:Créer une copie à}**: choose **enemy**, **{N:Y}** = 5.",
  "**{N:Nombre au hasard}**: **{N:De}** = -6, **{N:À}** = 6. Connect its green diamond to the **{N:X}** box.",
 ]),
 ('tip', "The green node gives a different number each time. To make enemies always arrive in the same place, remove it and write a number in **{N:X}**."),

 ('h2', "Tap an object to make it disappear", 'toucher-detruire'),
 ('p', "Tap the balloon: it disappears and you earn 1 point."),
 ('img', 'bases/{langue}/toucher_detruire.png', "{N:Au clic sur un objet} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: choose **balloon**.",
  "**{N:Détruire}**: choose **balloon**.",
  "**{N:Ajouter à variable}**: choose **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "An object can be tapped just like a button: no need to put a button on top."),

 ('h2', "A key that opens a door", 'cle-porte'),
 ('p', "When **player** touches the key, the key and the door disappear. The way is clear!"),
 ('img', 'bases/{langue}/cle_porte.png', "{N:Quand se touchent} → {N:Détruire} → {N:Détruire}"),
 ('ul', [
  "**First**: the door's behavior is **{N:Solide (ne bouge pas)}**: it blocks the way.",
  "**{N:Quand se touchent}**: choose **player**, **key**.",
  "**{N:Détruire}**: choose **key**.",
  "**{N:Détruire}**: choose **door**.",
 ]),
 ('tip', "For a door sound, connect **{N:Jouer un son}** at the end."),

 ('h2', "Go back to the start after a fall", 'tomber'),
 ('p', "If **player** falls into a hole, it returns to where it was at the beginning."),
 ('img', 'bases/{langue}/tomber.png', "{N:Tombe dans le vide} → {N:Remettre au départ}"),
 ('ul', [
  "**{N:Tombe dans le vide}**: choose **player**.",
  "**{N:Remettre au départ}**: choose **player**.",
 ]),
 ('tip', "To lose a life too, connect **{N:Ajouter à variable}** at the end, with **lives** and -1."),

 ('h2', "The camera follows the player", 'camera-suit'),
 ('p', "The view moves with **player**: your level can be much bigger than the screen."),
 ('img', 'bases/{langue}/camera_suit.png', "{N:Au démarrage} → {N:La caméra suit}"),
 ('ul', [
  "**{N:La caméra suit}**: choose **player**.",
 ]),
 ('tip', "Put some scenery in the scene. On an empty background, you can't see the camera move."),

 ('h2', "A countdown", 'temps'),
 ('p', "The time goes down by 1 every second and stops at 0."),
 ('img', 'bases/{langue}/temps.png', "{N:Toutes les} → {N:Si variable} → {N:Ajouter à variable}"),
 ('ul', [
  "**First**: create a **time** variable that starts at 30, and place a **{N:Texte}** object where you write `Time: {time}`.",
  "**{N:Toutes les}**: 1 s.",
  "**{N:Si variable}**: choose **time**, **{N:est plus grande que}**, 0.",
  "**{N:Ajouter à variable}**: choose **time**, **{N:Combien en plus}** = -1.",
 ]),
 ('tip', "To do something when time is up, use the card [Do something when the score is 10](#score-10), with **time** and 0. Make sure the last node is connected to the **{N:oui}** output."),

 ('h2', "A random number", 'hasard'),
 ('p', "Each tap on **btn1** draws a number from 1 to 6, like a die."),
 ('img', 'bases/{langue}/hasard.png', "{N:Au clic sur un objet} → {N:Tirer au hasard}"),
 ('ul', [
  "**First**: create a **number** variable, and place a **{N:Texte}** object where you write `{number}`.",
  "**{N:Au clic sur un objet}**: choose **btn1**.",
  "**{N:Tirer au hasard}**: choose **number**, **{N:De}** = 1, **{N:À}** = 6.",
 ]),
 ('tip', "For a one-in-two chance, draw a number from 1 to 2."),

 ('h2', "Add music", 'musique'),
 ('p', "The music starts with the game and loops."),
 ('img', 'bases/{langue}/musique.png', "{N:Au démarrage} → {N:Jouer une musique}"),
 ('ul', [
  "**First**: add a music file to your project's **{N:Assets}**, or create one with the [Music tool](guide:musique).",
  "**{N:Jouer une musique}**: choose **game**.",
 ]),
 ('tip', "The music keeps playing when you change scenes. To stop it: **{N:Arrêter la musique}**."),

 ('h2', "Keep the score when the game is closed", 'garder-partie'),
 ('p', "The score is saved every time it changes, and it comes back when you restart the game."),
 ('img', 'bases/{langue}/garder_partie.png', "{N:Variable changée} → {N:Garder la partie} · {N:Au démarrage} → {N:Reprendre la partie}"),
 ('ul', [
  "**{N:Variable changée}**: choose **score**.",
 ]),
 ('tip', "All the game's variables are saved, not only the score. To start from zero: **{N:Effacer la partie gardée}**."),
]
