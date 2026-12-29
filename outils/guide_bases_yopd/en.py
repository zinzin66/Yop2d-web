"""Page « Les bases avec les nœuds » (YopNext), langue : en. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "The basics with nodes"
MENU = "The basics with nodes"
SOUS_TITRE = "Mini cards: one picture, a few nodes, the settings. That's all."
DESCRIPTION = "Mini cards for beginners in YopNext: move an object, jump, score, lives, change scene, play a sound… A picture of the connected nodes and their settings."
DEPUIS = "The names **btn1**, **player**, **coin**… are examples: use the names of your own objects."
PIED = "YopNext · The basics with nodes"
BLOCS = [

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
 ('tip', "In the editor, to jump quickly from one scene to another: tap the scene name at the top, then tap the scene you want **twice**. It opens and the window closes."),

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

 ('h2', "Know when someone enters a zone", 'zone'),
 ('p', "A zone is a rectangle that is **invisible during the game**. It starts something when **player** goes in, and something else when it comes out: a message, a door, a trap, the finish line…"),
 ('img', 'bases/{langue}/zone_scene.png', "In the editor you can see the zone: it is the selected green rectangle."),
 ('img', 'bases/{langue}/zone.png', "{N:Quand se touchent} → {N:Petit message} · {N:Ne se touchent plus} → {N:Petit message}"),
 ('ul', [
  "**First**: tap **{N:+ Ajouter...}** → **{N:Zone}**. Put it where you want, then pull its handles to make it bigger.",
  "**{N:Quand se touchent}**: choose **player**, **{N:Zone}**.",
  "**{N:Petit message}**: **{N:Le texte}** = **Hello!**",
  "**{N:Ne se touchent plus}**: choose **player**, **{N:Zone}**.",
  "**{N:Petit message}**: **{N:Le texte}** = **Bye!**",
 ]),
 ('img', 'bases/{langue}/zone_jeu.png', "During the game it is invisible, but **player** really is inside: the message appears. The dashed line, added here, shows where it is."),
 ('tip', "Instead of the message, connect whatever you like: **{N:Détruire}**, **{N:Jouer un son}**, **{N:Aller à la scène}**…"),
 ('tip', "The zone does not block **player**: it goes right through. To make an invisible wall, choose the **{N:Solide (ne bouge pas)}** [behavior](guide:comportement). And keep the zone straight: if you rotate it, it still reacts as if it were straight."),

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

 ('h2', "Pause the game", 'pause'),
 ('p', "**btn1** stops everything, **btn2** starts the game again."),
 ('img', 'bases/{langue}/pause.png', "{N:Au clic sur un objet} → {N:Pause du jeu} · {N:Au clic sur un objet} → {N:Pause du jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: choose **btn1**.",
  "**{N:Pause du jeu}**: choose **{N:Mettre en pause}**.",
  "**{N:Au clic sur un objet}**: choose **btn2**.",
  "**{N:Pause du jeu}**: choose **{N:Reprendre}**.",
 ]),
 ('tip', "Buttons still work during the pause: that's how you can resume."),

 ('h2', "Make a character talk", 'dialogue'),
 ('p', "When **player** touches **friend**, a sentence appears at the bottom of the screen."),
 ('img', 'bases/{langue}/dialogue.png', "{N:Quand se touchent} → {N:Dire}"),
 ('ul', [
  "**{N:Quand se touchent}**: choose **player**, **friend**.",
  "**{N:Dire}**: **{N:Qui parle}** = **friend**, **{N:Le texte}** = **Hello!**",
 ]),
 ('tip', "Tap the sentence to close it. The game goes on behind it: to stop it, also use the card [Pause the game](#pause)."),

 ('h2', "Change an object's image", 'changer-image'),
 ('p', "A tap on **btn1** gives **player** another image."),
 ('img', 'bases/{langue}/changer_image.png', "{N:Au clic sur un objet} → {N:Changer l'image}"),
 ('ul', [
  "**First**: **player** is an image, and a second image, **happy**, is in your project's **{N:Assets}**.",
  "**{N:Au clic sur un objet}**: choose **btn1**.",
  "**{N:Changer l'image}**: choose **player**, **{N:Nom de l'image}** = **happy**.",
 ]),
 ('tip', "Write the image name exactly as it appears in the **{N:Assets}**."),

 ('h2', "Make an object bigger", 'grandir'),
 ('p', "A tap on **btn1** makes **player** twice as big, in half a second."),
 ('img', 'bases/{langue}/grandir.png', "{N:Au clic sur un objet} → {N:Grandir en douceur}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: choose **btn1**.",
  "**{N:Grandir en douceur}**: choose **player**, **{N:Taille}** = 2, **{N:Secondes}** = 0.5.",
 ]),
 ('tip', "To go back to normal size: 1. To shrink it: 0.5."),

 ('h2', "An object that follows the finger", 'suivre-doigt'),
 ('p', "As long as a finger is on the screen, **player** moves toward it."),
 ('img', 'bases/{langue}/suivre_doigt.png', "{N:Au démarrage} → {N:Suivre le doigt}"),
 ('ul', [
  "**{N:Suivre le doigt}**: choose **player**, 10 m/s.",
 ]),
 ('tip', "It stops when you lift your finger. To make it stop following for good, set 0 m/s."),

 ('h2', "A platform that goes back and forth", 'aller-retour'),
 ('p', "As soon as the game starts, the platform moves 3 m, comes back, and starts again."),
 ('img', 'bases/{langue}/aller_retour.png', "{N:Au démarrage} → {N:Aller-retour}"),
 ('ul', [
  "**{N:Aller-retour}**: choose **platform**, 3 m.",
 ]),
 ('tip', "This also works for an enemy on patrol. To carry the player, use the **{N:Plateforme mobile}** [behavior](guide:comportement) instead: no node needed."),

 ('h2', "Keep the best score", 'record'),
 ('p', "When the score beats the record, the record takes its value."),
 ('img', 'bases/{langue}/record.png', "{N:Variable changée} → {N:Si variable} → {N:Modifier variable} · {N:Valeur de variable}"),
 ('ul', [
  "**First**: create two variables, **score** and **record**, that start at 0.",
  "**{N:Variable changée}**: choose **score**.",
  "**{N:Si variable}**: choose **record**, **{N:est plus petite que}**.",
  "**{N:Modifier variable}**: choose **record**.",
  "**{N:Valeur de variable}**: choose **score**. Connect its green diamond to both boxes, as in the picture.",
 ]),
 ('tip', "To find the record again next time, also use the card [Keep the score when the game is closed](#garder-partie) with two changes: choose **record** instead of **score**, and connect **{N:Modifier variable}** (**score**, 0) after **{N:Reprendre la partie}**, so that the score starts again from 0."),

 ('h2', "Make an object spin", 'tourner'),
 ('p', "As soon as the game starts, the wheel spins without stopping."),
 ('img', 'bases/{langue}/tourner.png', "{N:Au démarrage} → {N:Tourner}"),
 ('ul', [
  "**{N:Tourner}**: choose **wheel**, 90 °/s.",
 ]),
 ('tip', "90 °/s is one turn in 4 seconds. With -90, it spins the other way."),

 ('h2', "Shake the screen", 'trembler'),
 ('p', "When **player** touches an enemy, the screen shakes and you hear a hit."),
 ('img', 'bases/{langue}/trembler.png', "{N:Quand touche un tag} → {N:Tremblement} → {N:Jouer un son}"),
 ('ul', [
  "**First**: write **enemy** in the **{N:Tag}** box of each enemy.",
  "**{N:Quand touche un tag}**: choose **player**, **{N:Tag}** = **enemy**.",
  "**{N:Tremblement}**: 0.4 s.",
  "**{N:Jouer un son}**: choose **{N:Coup}**.",
 ]),
 ('tip', "Keep the shake short: less than half a second is enough."),

 ('h2', "Stars when you collect something", 'etoiles'),
 ('p', "The coin disappears in a little burst of stars."),
 ('img', 'bases/{langue}/etoiles.png', "{N:Quand touche un tag} → {N:Salve de particules} → {N:Détruire}"),
 ('ul', [
  "**First**: write **coin** in the **{N:Tag}** box of each coin.",
  "**{N:Quand touche un tag}**: choose **player**, **{N:Tag}** = **coin**.",
  "**{N:Salve de particules}**: choose **{N:L'objet concerné}**, **{N:Étoiles}**.",
  "**{N:Détruire}**: choose **{N:L'objet concerné}**. It's the coin that was just touched.",
 ]),
 ('tip', "Put **{N:Détruire}** last. For points, connect **{N:Ajouter à variable}** at the end."),

 ('h2', "Go to a precise spot", 'glisser'),
 ('p', "A tap on **btn1** makes **player** glide to a point in 1 second."),
 ('img', 'bases/{langue}/glisser.png', "{N:Au clic sur un objet} → {N:Glisser vers un point}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: choose **btn1**.",
  "**{N:Glisser vers un point}**: choose **player**, 1 s, **{N:X}** = 4, **{N:Y}** = 1.",
 ]),
 ('tip', "The point X = 0, Y = 0 is the middle of the scene. To get there instantly, use **{N:Placer à}**."),

 ('h2', "Jump by tapping the screen", 'toucher-ecran'),
 ('p', "Tap anywhere on the screen: **player** jumps."),
 ('img', 'bases/{langue}/toucher_ecran.png', "{N:Au toucher de l'écran} → {N:Sauter}"),
 ('ul', [
  "**First**: **player**'s behavior is **{N:Tombe (gravité)}**, the ground's is **{N:Solide (ne bouge pas)}**.",
  "**{N:Sauter}**: choose **player**, 2 m.",
 ]),
 ('tip', "Handy on a phone: no button needed."),

 ('h2', "Move with a joystick", 'joystick'),
 ('p', "The player pushes the joystick, and **player** goes that way."),
 ('img', 'bases/{langue}/joystick.png', "{N:Au démarrage} → {N:Bouger au joystick}"),
 ('ul', [
  "**{N:Bouger au joystick}**: choose **player**, 4 m/s.",
 ]),
 ('tip', "The joystick appears on screen by itself during the game. To go faster, raise the m/s."),

 ('h2', "Stay on the screen", 'rester-ecran'),
 ('p', "**player** is stopped by the edges of the screen."),
 ('img', 'bases/{langue}/rester_ecran.png', "{N:Au démarrage} → {N:Garder dans l'écran}"),
 ('ul', [
  "**{N:Garder dans l'écran}**: choose **player**, **{N:Oui}**.",
 ]),
 ('tip', "To make it come back from the other side, use **{N:Traverser l'écran}** instead."),

 ('h2', "Drop an object in the right place", 'poser'),
 ('p', "Drag **apple** with a finger. Drop it on **basket** and you win."),
 ('img', 'bases/{langue}/poser.png', "{N:Quand on lâche un objet} → {N:Si se touchent} → {N:Petit message}"),
 ('ul', [
  "**First**: the behavior of **apple** is **{N:Glissé au doigt}**, with **{N:Gravité (0 = flotte)}** = 0 and **{N:Freinage}** = 10: it stays where you drop it.",
  "**{N:Quand on lâche un objet}**: choose **apple**.",
  "**{N:Si se touchent}**: choose **apple**, **basket**.",
  "**{N:Petit message}**: **{N:Le texte}** = **You win!**",
 ]),
 ('tip', "With the **{N:non}** output, you can send the object back: connect **{N:Remettre au départ}**."),

 ('h2', "Change a text", 'changer-texte'),
 ('p', "A tap on **btn1** changes what is written on the screen."),
 ('img', 'bases/{langue}/changer_texte.png', "{N:Au clic sur un objet} → {N:Modifier le texte}"),
 ('ul', [
  "**First**: add a **{N:Texte}** object and name it **text**.",
  "**{N:Au clic sur un objet}**: choose **btn1**.",
  "**{N:Modifier le texte}**: choose **text**, **{N:Le texte}** = **Hello!**",
 ]),
 ('tip', "To show a variable, write its name in curly brackets, for example `{score}`."),

 ('h2', "Blink when hit", 'clignoter'),
 ('p', "When **player** touches an enemy, it blinks for 1 second."),
 ('img', 'bases/{langue}/clignoter.png', "{N:Quand touche un tag} → {N:Clignoter}"),
 ('ul', [
  "**First**: write **enemy** in the **{N:Tag}** box of each enemy.",
  "**{N:Quand touche un tag}**: choose **player**, **{N:Tag}** = **enemy**.",
  "**{N:Clignoter}**: choose **player**, 1 s.",
 ]),
 ('tip', "To lose a life too, use the card [Lose a life](#perdre-vie) and connect **{N:Clignoter}** at the end."),

 ('h2', "An enemy that takes 3 hits", 'plusieurs-coups'),
 ('p', "Each tap on the enemy takes one life away. On the 3rd, it disappears."),
 ('img', 'bases/{langue}/plusieurs_coups.png', "{N:Au démarrage} → {N:Donner de la vie} · {N:Au clic sur un objet} → {N:Enlever de la vie} · {N:Quand n'a plus de vie} → {N:Détruire}"),
 ('ul', [
  "**{N:Donner de la vie}**: choose **enemy**, **{N:Points de vie}** = 3.",
  "**{N:Au clic sur un objet}**: choose **enemy**.",
  "**{N:Enlever de la vie}**: choose **enemy**, **{N:Combien}** = 1.",
  "**{N:Quand n'a plus de vie}**: choose **enemy**.",
  "**{N:Détruire}**: choose **enemy**.",
 ]),
 ('tip', "With a bullet: start with **{N:Quand touche un tag}**, as in the card [Destroy an enemy with a bullet](#toucher-ennemi), and choose **{N:L'objet concerné}** in **{N:Enlever de la vie}**."),

 ('h2', "A health bar", 'barre-vie'),
 ('p', "A small bar above **player** shows the lives left."),
 ('img', 'bases/{langue}/barre_vie.png', "{N:Au démarrage} → {N:Barre au-dessus} · {N:Variable changée} · {N:Valeur de variable}"),
 ('ul', [
  "**First**: create a variable **lives**, a whole number starting at 3.",
  "**{N:Barre au-dessus}**: choose **player**, **{N:Maximum}** = 3.",
  "**{N:Variable changée}**: choose **lives**.",
  "**{N:Valeur de variable}**: choose **lives**. Connect its green diamond to the **{N:Valeur}** box.",
 ]),
 ('tip', "Both events go to the same node: the bar is there from the start, then changes with each life lost. To lose a life: [Lose a life](#perdre-vie)."),

 ('h2', "Don't shoot too fast", 'tir-delai'),
 ('p', "Even if you tap **btn1** very fast, one bullet at most leaves every 0.5 seconds."),
 ('img', 'bases/{langue}/tir_delai.png', "{N:Au clic sur un objet} → {N:Pas plus souvent que} → {N:Tirer}"),
 ('ul', [
  "**First**: prepare the bullet as in the card [Shoot a bullet](#tirer).",
  "**{N:Au clic sur un objet}**: choose **btn1**.",
  "**{N:Pas plus souvent que}**: 0.5 s.",
  "**{N:Tirer}**: choose **player**, **bullet**, 8 m/s.",
 ]),
 ('tip', "Make sure **{N:Tirer}** is connected to the **{N:oui}** output. It also works for a jump or a sword hit."),

 ('h2', "Restart when time runs out", 'temps-fini'),
 ('p', "After 30 seconds, the scene starts again."),
 ('img', 'bases/{langue}/temps_fini.png', "{N:Au démarrage} → {N:Compte à rebours} · {N:Fin du compte à rebours} → {N:Recommencer la scène}"),
 ('ul', [
  "**{N:Compte à rebours}**: **{N:Nom}** = **timer**, **{N:Secondes}** = 30.",
  "**{N:Fin du compte à rebours}**: **{N:Nom}** = **timer**.",
 ]),
 ('tip', "Write the same name in both nodes. To show the seconds on screen, use the card [A countdown](#temps) instead."),

 ('h2', "Change scene smoothly", 'fondu'),
 ('p', "A tap on **btn1**: the screen turns black, then the new scene appears."),
 ('img', 'bases/{langue}/fondu.png', "{N:Au clic sur un objet} → {N:Aller à la scène en fondu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: choose **btn1**.",
  "**{N:Aller à la scène en fondu}**: choose **Level 2**, 0.5 s.",
 ]),
 ('tip', "For a slower change, set 1 s."),

 ('h2', "Turn the sound off and on", 'couper-son'),
 ('p', "**btn1** turns all sounds off, **btn2** turns them back on."),
 ('img', 'bases/{langue}/couper_son.png', "{N:Au clic sur un objet} → {N:Volume général} · {N:Au clic sur un objet} → {N:Volume général}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: choose **btn1**.",
  "**{N:Volume général}**: choose **{N:Tout}**, 0 %.",
  "**{N:Au clic sur un objet}**: choose **btn2**.",
  "**{N:Volume général}**: choose **{N:Tout}**, 100 %.",
 ]),
 ('tip', "To turn off only the music, choose **{N:Musique}** instead of **{N:Tout}**."),

 ('h2', "A quit button", 'quitter'),
 ('p', "A tap on **btn1** closes the game."),
 ('img', 'bases/{langue}/quitter.png', "{N:Au clic sur un objet} → {N:Quitter le jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: choose **btn1**.",
 ]),
 ('tip', "In YopNext, the game stops and you go back to your project."),
]
