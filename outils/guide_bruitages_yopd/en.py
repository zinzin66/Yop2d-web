TITRE = "Make a sound effect for your game"
MENU = "Sound effects"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "In YopNext, the Sound effects tool makes the sounds of your game: laser, jump, coin, explosion… Tap a sound, hear it, change it and put it in your game. 29 ready-made sounds and 435 real recorded sounds."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 284."
PIED = "YopNext · the Sound effects tool"
BLOCS = [
 ('h2', "A sound in three steps", 'rapide'),
 ('ol', [
  "Tap **{N:Outils}**, then **{N:Bruitages...}**.",
  "In the list on the left, tap a sound, for example **{N:Laser}**: you hear it right away.",
  "Do you like it? Tap **{N:Créer le son}**, then **{N:Valider}**. It is in your project.",
 ]),
 ('img', 'menus/{langue}/outils.png', "The {N:Outils} menu: {N:Bruitages...} is in the {N:Effets et sons} group"),

 ('h2', "Choose a sound", 'choisir'),
 ('img', 'bruitages/{langue}/1.png', "On the left, the list of sounds. On the right, the drawing of the sound and its settings"),
 ('ul', [
  "Tap the name of a group to open or close it: **{N:Tirs et coups}**, **{N:Personnage}**, **{N:Gagner et perdre}**, **{N:Boutons et menus}**, **{N:Décor (bruitage)|Décor}**.",
  "**{N:Au hasard}** invents a sound. Tap the same button again: you get another one.",
  "**{N:Varier un peu}** keeps your sound but changes it slightly.",
  "**{N:▶ Écouter}** plays it again. You can also tap its drawing.",
  "**↶** and **↷** undo or redo: you lose nothing by trying.",
 ]),
 ('tip', "On a phone held upright, the list and the settings are not shown together: switch between them with **{N:Choisir}** and **{N:Régler}**."),

 ('h2', "Change the sound", 'regler'),
 ('p', "Drag a slider, then let go: you hear the result."),
 ('ul', [
  "**{N:Quel son ?}**: what the sound is made of. For example **{N:Console (son)|Console}** for an old video game, **{N:Souffle}** for wind or an explosion, **{N:Métal (son)|Métal}** for a bell.",
  "**{N:Hauteur (bruitage)|Hauteur}**: low or high.",
  "**{N:Glissement (bruitage)|Glissement}**: the sound goes up (a jump) or down (a laser).",
  "**{N:Durée (bruitage)|Durée}**: short or long.",
  "**{N:Souffle mélangé}**: adds noise, for a dirtier sound.",
  "**{N:Vibrato (la note tremble)}**: the note trembles.",
 ]),

 ('h2', "Where do you hear it?", 'lieu'),
 ('p', "Below the sliders, **{N:Où l'entend-on ?}** puts the sound somewhere, with a single tap: **{N:Petite pièce}**, **{N:Grotte}**, **{N:Au loin}**, **{N:Radio}**, **{N:Sous l'eau}**, **{N:Derrière un mur}**, **{N:Console rétro}** or **{N:Robot}**. **{N:Sans effet}** removes everything."),

 ('h2', "Real recorded sounds", 'vrais'),
 ('p', "At the very bottom of the list, tap **{N:Télécharger}**: you get 435 real sounds (impacts, footsteps, voices…). You need the Internet only once."),
 ('img', 'bruitages/{langue}/3.png', "The {N:Vrais sons enregistrés}, and the {N:Où l'entend-on ?} buttons"),
 ('ul', [
  "**{N:Hauteur (demi-tons)}**: lower or higher.",
  "**{N:Vitesse (bruitage)|Vitesse}**: slower or faster.",
  "**{N:Couper le début}** and **{N:Couper la fin}**: keep only the good part.",
 ]),
 ('tip', "The **{N:Chercher}** box finds a sound by its name. The real sounds have English names: try `wood`, `metal` or `glass`."),

 ('h2', "All the settings", 'tout'),
 ('p', "You don't need them to make good sounds. To go further, tap **{N:Tous les réglages}**, then the name of a section to open it."),
 ('img', 'bruitages/{langue}/2.png', "{N:Tous les réglages}: the word {N:réglé} shows the sections you have changed"),
 ('ul', [
  "**{N:Le son de départ}**: for example **{N:Saut de note (demi-tons)}**, the little higher “ding” of a coin.",
  "**{N:Le volume au fil du son}**: it starts suddenly or gently, it fades quickly or slowly.",
  "**{N:Un 2e son mélangé}**: two sounds at once, for a richer noise.",
  "**{N:Filtre (son)|Filtre}**: more muffled, thinner, or like on the phone.",
  "**{N:Effets (son)|Effets}**: the room, the echo, the distortion, the retro sound.",
  "**{N:Répéter (son)|Répéter}**: the sound plays several times, like footsteps.",
  "**{N:Pour finir}**: the volume, and **{N:Jouer à l'envers}**.",
 ]),

 ('h2', "Hear it in the game", 'jeu'),
 ('p', "Your sound is in the **{N:Assets}**, folder **{N:Sons}**. To play it, use the **{N:Jouer un son}** node and choose your sound in its list."),
 ('img', 'bases/{langue}/jouer_son.png', "Each tap on the button plays the sound"),
 ('p', "New to nodes? Read [Play a sound](guide:bases#jouer-son)."),

 ('h2', "Change a sound you already made", 'modifier'),
 ('ol', [
  "Tap **{N:Outils}**, then **{N:Assets...}**, and open the **{N:Sons}** folder.",
  "Choose your sound, then tap **{N:Modifier}**. All its settings are back.",
  "Change it, then tap **{N:Créer le son}** and **{N:Valider}**.",
 ]),
 ('p', "Same name: the new sound replaces the old one, everywhere in your game. Another name: you keep both."),
 ('tip', "Your sounds are also in the tool, in the **{N:Mes bruitages}** group."),

 ('h2', "If it doesn't work", 'souci'),
 ('ul', [
  "**{N:Modifier} refuses my sound**: it was not made with this tool. Only sounds created here can be changed.",
  "**The tool says the sound effects module is missing**: your sound is based on a real recorded sound. Tap **{N:Télécharger}** in the list. In the game, the sound works even without the module.",
  "**I want a longer sound**: a sound effect lasts 12 seconds at most. For music, read [Music](guide:musique).",
 ]),
]
