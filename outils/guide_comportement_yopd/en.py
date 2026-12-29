"""Guide « Comportement » (YopNext), en anglais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "An object's behaviour in YopNext"
MENU = "Behaviour"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "In YopNext, an object's behaviour makes it walk, jump, fall or patrol without a single node. The 8 ways of moving and all their settings, with screenshots."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 254. The screenshots are in English."
PIED = "YopNext · Behaviour"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "The **behaviour** says how an object moves during the game: it blocks, it falls, it runs and jumps, it goes on patrol... You pick from a list, set a few numbers, and it works **without a single node**."),
 ('p', "Nodes then take care of the rest: counting coins, losing a life, opening a door."),

 ('h2', "1. Open the window", 'ouvrir'),
 ('ol', [
  "Tap your object in the scene. The **{N:Réglages}** window opens on the right.",
  "Scroll down to the **{N:Comportement}** part. The menu shows how the object moves: you can already change it here.",
  "Tap **{N:Réglages...}** just below: the large **{N:Comportement}** window opens.",
 ]),
 ('img', 'comportement_1.jpg', "The object “pantin 1” is selected. On the right, the {N:Comportement} part and its {N:Réglages...} button"),

 ('h2', "2. Read the window", 'fenetre'),
 ('ul', [
  "**{N:Façon de bouger}**: the 8 choices. A short sentence below explains the selected one.",
  "**{N:Mouvement}**: speed, jump, distance...",
  "**{N:Physique}**: weight, bounce, gravity...",
  "**{N:Il est aussi...}**: extra boxes to tick, for example **{N:Une échelle}**.",
 ]),
 ('tip', "The window only shows the settings that matter for the current choice. Nothing to confirm: close it with the cross, then tap **{N:▶  Jouer}** to try."),

 ('h2', "Scenery and solid", 'decor'),
 ('p', "**{N:Décor (traversable)}**: the object blocks nothing, you pass in front of it or behind it. The right choice for a background, a cloud, a flower."),
 ('p', "**{N:Solide (ne bouge pas)}**: the object blocks the others and does not move. The right choice for a floor, a wall, a fixed crate."),
 ('img', 'comportement_2.jpg', "The {N:Solide (ne bouge pas)} way and its three boxes to tick"),
 ('ul', [
  "**{N:Capteur (détecte, sans choc)}**: you go through it, but nodes such as **{N:Quand se touchent}** still work. Handy for a coin or a finish line.",
  "**{N:Traversable par dessous}**: the character jumps through the platform and lands on it.",
  "**{N:Une échelle}**: a character with **{N:Grimpe aux échelles}** can climb it. Prefer **{N:Décor (traversable)}** for a ladder: a solid object blocks the way.",
 ]),
 ('tip', "Does the object touch things in the empty space around the drawing? Set its [contact area](guide:zone)."),

 ('h2', "Falls", 'tombe'),
 ('p', "With **{N:Tombe (gravité)}**, the object falls, rolls, bounces and can be pushed: a ball, a crate, a rock."),
 ('img', 'comportement_3.jpg', "The {N:Tombe (gravité)} way: everything is set in the {N:Physique} column"),
 ('ul', [
  "**{N:Poids (densité)}**: the larger the number, the harder the object is to push. It does not fall faster.",
  "**{N:Rebond (0 à 1)}**: 0 = no bounce. For a ball, try `0.8`.",
  "**{N:Frottement (0 = glace)}**: 0 = it slides like on ice.",
  "**{N:Gravité (0 = flotte)}**: 1 = normal, 2 = stronger, 0 = it floats, a negative number = it rises.",
  "**{N:Freinage}** and **{N:Freinage de rotation}**: the larger the number, the sooner the object slows down, or stops spinning.",
  "**{N:Ne tourne pas}**: the object stays upright, it does not tip over.",
  "**{N:Objet très rapide (balle)}**: tick it if an object thrown very hard goes through walls.",
 ]),

 ('h2', "Platformer character", 'plateforme'),
 ('p', "With **{N:Personnage de plateforme}**, your hero walks, jumps and climbs. The player's buttons appear on the screen by themselves during the game."),
 ('img', 'comportement_4.jpg', "The {N:Personnage de plateforme} way and its jump settings"),
 ('ul', [
  "**{N:Commandes}**: **{N:Boutons}** (the < and > keys), **{N:Joystick}**, **{N:Pencher}** (by tilting the device) or **{N:Aucune}** (your nodes take care of it).",
  "**{N:Vitesse (m/s)}**: 4 = it moves 4 metres per second.",
  "**{N:Hauteur de saut (m)}**: the larger the number, the higher it jumps.",
  "**{N:Sauts à la suite}**: 2 = double jump.",
  "**{N:Grimpe aux échelles}**: it climbs the objects on which you ticked **{N:Une échelle}**, with the joystick pushed up or by holding the jump button.",
  "**{N:L'image se retourne}**: the image faces the way it is going. Draw it facing right.",
 ]),
 ('tip', "A short press makes a small jump, a long press makes a big one."),
 ('att', "The floor must be set to **{N:Solide (ne bouge pas)}**. Otherwise the character goes through it and falls."),

 ('h2', "Top-down character", 'dessus'),
 ('p', "With **{N:Personnage vu de dessus}**, the character goes in every direction and does not fall: an adventure game, a maze, a spaceship."),
 ('img', 'comportement_5.jpg', "The {N:Personnage vu de dessus} way: the joystick is already chosen"),
 ('ul', [
  "**{N:Commandes}**: **{N:Joystick}**, **{N:Pencher}** or **{N:Aucune}**.",
  "**{N:Directions}**: you can forbid diagonals with **{N:4 directions}**, or keep only left and right, or up and down.",
 ]),

 ('h2', "Patrol", 'patrouille'),
 ('p', "With **{N:Patrouille}**, the object goes back and forth by itself and turns around at a wall: an enemy, a guard."),
 ('img', 'comportement_6.jpg', "The {N:Patrouille} way and its {N:Poursuit le héros (m)} setting"),
 ('ul', [
  "**{N:Départ vers}**: the side it goes to first. Upwards or downwards, it flies.",
  "**{N:Distance (m)}**: how far it goes, from the place where you put it.",
  "**{N:Pause au bout (s)}**: how long it waits before going back.",
  "**{N:Demi-tour au bord du vide}**: it does not fall off its platform.",
  "**{N:Poursuit le héros (m)}**: if the hero is closer than this distance, the enemy runs after it. 0 = never.",
 ]),
 ('att', "The enemy only chases objects set to **{N:Personnage de plateforme}**, and only if their **{N:Commandes}** are not set to **{N:Aucune}**."),

 ('h2', "Moving platform", 'mobile'),
 ('p', "With **{N:Plateforme mobile}**, the object goes back and forth and carries the character standing on it. For a lift, set **{N:Départ vers}** to **{N:Haut}**."),
 ('img', 'comportement_7.jpg', "The {N:Plateforme mobile} way: speed, direction, distance and pause"),
 ('p', "It does not stop at a wall: it always covers its whole distance. Tick **{N:Traversable par dessous}** if the hero must be able to get on it from below."),

 ('h2', "Dragged by finger", 'glisse'),
 ('p', "With **{N:Glissé au doigt}**, the player grabs the object and moves it with a finger. When released, it falls. For a puzzle, set **{N:Gravité (0 = flotte)}** to 0: it stays where it is dropped."),

 ('h2', "In 3D", '3d'),
 ('p', "The window is the same, with fewer settings. **{N:Personnage de plateforme}** is called **{N:Personnage (joystick, saut)}**, and **{N:Personnage vu de dessus}** does not exist. From test build 282, there is also **{N:Voiture}**: read [Make a car](guide:voiture)."),

 ('h2', "Going into a house in 3D: the solid shape", 'forme'),
 ('p', "From trial 271 on, the **{N:Forme solide}** setting (**{N:Physique}** column) says which shape blocks the other objects. A 3D model you switch from **{N:Décor (traversable)}** to **{N:Solide (ne bouge pas)}** gets **{N:Exacte}** by itself. In an older project, pick it yourself."),
 ('ul', [
  "**{N:Boîte}**: an invisible box around the model. Simple and fast, but you cannot go inside.",
  "**{N:Exacte}**: the real shape of the model, hollows included: you go in through the door, you walk under the arch.",
  "**{N:Simplifiée}**: a wrapping without hollows, lighter: good for a rock.",
 ]),
 ('img', 'comportement_8.jpg', "The door is open: the knight walks through, between the two houses"),
 ('tip', "With **{N:Exacte}**, an animated part blocks where you see it: door closed, you are stopped; door open, you go through. If the door pushes your character as it opens, turn the object by 180°."),
 ('att', "An object set to **{N:Tombe (gravité)}** never has hollows, even with **{N:Exacte}**: a marble does not stay in a falling bowl."),
 ('tip', "Tip: to give the same settings to all identical objects, tap **{N:Appliquer aux pareils}** at the top of the window (test build 276). See [Building with the grid (3D)](guide:grille)."),

 ('h2', "Change it during the game", 'jeu'),
 ('p', "The **{N:Changer le comportement}** node gives an object another way of moving during the game: a solid crate that starts to fall, a guard that stops. Everything goes back to how it was when you stop the game."),

 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**The object falls off the screen**: there is nothing solid below. Set the floor to **{N:Solide (ne bouge pas)}**.",
  "**The object goes through the floor**: check whether **{N:Capteur (détecte, sans choc)}** is ticked, on the object or on the floor, and untick it.",
  "**The character does not move**: check **{N:Commandes}**, it may be set to **{N:Aucune}**, and make sure the speed is not 0.",
  "**The enemy chases no one**: **{N:Poursuit le héros (m)}** is 0, or the hero is not set to **{N:Personnage de plateforme}**.",
  "**The character does not climb the ladder**: two boxes are needed, **{N:Grimpe aux échelles}** on the character and **{N:Une échelle}** on the ladder.",
 ]),

 ('h2', "Going further", 'plus'),
 ('p', "Make your hero's legs move with [the Animation tool](guide:animation), or store your finished enemy in [a prefab](guide:prefab) to place it ten times."),
]
