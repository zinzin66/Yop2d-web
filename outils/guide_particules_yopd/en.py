"""Guide "Create your own particle effects" for YopNext, in English."""
TITRE = "Create your own particle effects"
MENU = "Particle effects"
SOUS_TITRE = "Guide · fire, snow, sparks, magic… in 2D and in 3D"
DESCRIPTION = "With YopNext's Particles tool you make your own effects without writing anything: start from a template (fire, smoke, snow, explosion…), adjust it with sliders while watching the result live, then place it in the scene or launch it with a node. In 2D and in 3D."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 247 (the tool exists since test build 235, 3D since test build 243). The screenshots are in French."
PIED = "YopNext · create your own particle effects"
BLOCS = [
 ('h2', "What are particles?", 'quoi'),
 ('p', "A particle effect is **one small image repeated dozens of times**, which moves, grows, changes color and then disappears. With a flame image that rises, you get a fire. With a snowflake that falls, snow. With a star flying in every direction, a burst of magic."),
 ('p', "In YopNext you make your effects in a separate tool, **without writing anything**: you move sliders and see the result right away."),

 ('h2', "1. Open the tool", 'ouvrir'),
 ('ol', [
  "Open a project, then tap **{N:Outils}** in the top bar.",
  "Tap **{N:Particules...}**: the **{N:Particules}** window opens.",
 ]),
 ('img', 'particules_1.jpg', "The {N:Particules} window: templates on the left, the preview in the middle, the settings on the right"),
 ('ul', [
  "**On the left**, the **{N:Modèles}** and, below, **{N:Mes effets}** (the ones you have already saved).",
  "**In the middle**, the **{N:Aperçu en direct}**: your effect is alive in front of you.",
  "**On the right**, the settings, on two pages: **{N:Mouvement}** and **{N:Apparence}**.",
 ]),
 ('tip', "On a phone held upright, the same parts are stacked one under the other: the preview at the top, the templates and the settings below."),

 ('h2', "2. Start from a template", 'modeles'),
 ('p', "There are **12 templates**. Each button shows its effect **in miniature, moving**: you see what you are choosing before you tap."),
 ('ul', [
  "Effects **that last**: {N:Feu}, {N:Fumée}, {N:Étincelles}, {N:Magie}, {N:Neige}, {N:Bulles}, {N:Pluie}, {N:Cœurs}.",
  "Effects **in a single burst**: {N:Explosion}, {N:Confettis}, {N:Poussière}, {N:Étoiles}.",
 ]),
 ('p', "Tap a template: the preview shows it at once. You can keep it as it is or change it completely."),

 ('h2', "3. Adjust the movement", 'mouvement'),
 ('p', "On the **{N:Mouvement}** page, each line has a slider and two buttons, **–** and **+**, for fine adjustment:"),
 ('ul', [
  "**{N:Quantité}**: few or many particles.",
  "**{N:Vitesse}**: they leave gently or very fast.",
  "**{N:Direction}**: up, down, left, right…",
  "**{N:Étalement}**: a tight jet, a fan, or every direction (360°).",
  "**{N:Durée de vie}**: how long a particle stays visible.",
  "**{N:Poids}**: the particles fall back (like sparks) or rise (like smoke).",
  "**{N:Zone de départ}**: they are all born at the same point, or across a wide area (for rain over the whole screen, for example).",
 ]),
 ('tip', "Under the preview: **{N:Sans arrêt}** shows an effect that lasts, **{N:Une salve}** shows a single burst, **{N:Rejouer}** plays it again, and **{N:Fond}** changes the background so you can see a light or a dark effect clearly."),

 ('h2', "4. Adjust the look", 'apparence'),
 ('img', 'particules_2.jpg', "The {N:Apparence} page: the image, the sizes, the opacity, the colors"),
 ('ul', [
  "**{N:Choisir une image...}**: the image that is repeated (see the next step).",
  "**{N:Taille au départ}** and **{N:Taille à la fin}**: a flame is born big and ends small; smoke does the opposite.",
  "**{N:Opacité}**: clearly visible particles, or almost see-through ones.",
  "**{N:Couleur au départ}** and **{N:Couleur à la fin}**: each particle goes from one to the other during its life (yellow then red for a fire).",
  "**{N:Lumineux}**: the particles add up and shine, perfect for fire and magic. Turn it off for smoke or dust.",
  "**{N:Tourne}**: each particle spins on itself.",
  "**{N:Couleurs au hasard}**: each particle takes a different color, like confetti.",
 ]),

 ('h2', "5. Choose the particle image", 'image'),
 ('p', "Tap **{N:Choisir une image...}**. A menu at the very top says where the images shown come from:"),
 ('ul', [
  "**{N:Images fournies avec YopNext (libres de droits)}**: a few simple shapes and 34 images already inside YopNext.",
  "**A theme of an installed module**: for example the **Particles** module (50 images: leaves, snowflakes, drops, stars, sparkles of light, hearts, notes…), sorted into four themes.",
  "**{N:Plus d'images (Modules)...}**: takes you to the **{N:Modules}** tab of the home page to install more. Save your effect first.",
 ]),
 ('img', 'particules_3.jpg', "Choosing the image: here, the “Light” theme of the Particles module"),
 ('p', "At the very bottom, **{N:Mes images}** offers the images of your project, and **{N:Importer...}** fetches one from your device."),
 ('tip', "White images are the handiest: they take exactly the color you choose. An image that is already colored keeps its colors, mixed with those of the effect."),
 ('p', "The chosen image is **copied into your effect**: you can then delete the module or the project image, and the effect keeps working."),

 ('h2', "6. Save and place in the scene", 'enregistrer'),
 ('ol', [
  "Type a name in the box at the top left (for example “Campfire”).",
  "Tap **{N:Enregistrer}**: the effect appears in **{N:Mes effets}**.",
  "Tap **{N:Poser dans la scène}**: a **{N:Particules}** object carrying your effect is added to the scene. Move it wherever you like.",
 ]),
 ('p', "**{N:Nouveau}** starts again from a fresh effect; **{N:Supprimer}** removes the chosen effect from the list (you have to tap twice, to avoid accidents)."),
 ('p', "Later, to change an effect that is already placed: tap the object in the scene then, in the Inspector, the **{N:Effet}** line lets you pick another one and **{N:Régler cet effet...}** reopens the tool on it. After **{N:Enregistrer}**, the object in the scene takes the new settings."),

 ('h2', "7. Launch an effect with nodes", 'noeuds'),
 ('p', "An object placed in the scene plays its effect all the time. For an effect that happens **at a precise moment**, use two nodes. Your effects are offered in their list, next to YopNext's own."),
 ('ul', [
  "**{N:Particules}**: turns on a lasting effect on an object (a torch catching fire, a rocket engine).",
  "**{N:Salve de particules}**: launches a single burst where the object is (an explosion, stars when a coin is picked up).",
 ]),
 ('p', "Example: stars when the hero picks up a coin."),
 ('ol', [
  "In the tool, choose the {N:Étoiles} template, adjust it, give it a name and tap **{N:Enregistrer}**.",
  "Open the nodes of the coin.",
  "After the event that fires when the hero touches the coin, add the **{N:Salve de particules}** node.",
  "In the node's settings, choose your effect in the list.",
 ]),
 ('tip', "A single-burst effect ({N:Explosion}, {N:Confettis}, {N:Poussière}, {N:Étoiles}) goes with **{N:Salve de particules}**. A lasting effect ({N:Feu}, {N:Neige}, {N:Pluie}…) goes with the object or the **{N:Particules}** node."),

 ('h2', "8. What about 3D?", 'trois-d'),
 ('p', "It is **the same tool**. When your scene is in 3D, the preview is in 3D: drag your finger on it to **turn around the effect**."),
 ('img', 'particules_4.jpg', "The same tool in a 3D scene: you turn around the effect with your finger"),
 ('p', "Two settings are added on the **{N:Mouvement}** page:"),
 ('ul', [
  "**{N:Avant / arrière}**: the particles also leave toward the front or the back, no longer only sideways and upward.",
  "The shape of the start area: **{N:Zone de départ : un disque au sol}** (for rain or snow falling on a terrain) or **{N:Zone de départ : une boule}** (for an explosion).",
 ]),
 ('p', "A saved effect works **in both worlds**: you can place it in a 2D scene as well as in a 3D scene."),

 ('h2', "A few tips", 'conseils'),
 ('ul', [
  "**Keep it light.** On a small phone, too many particles at once slow the game down. Lower the **{N:Quantité}** first, then the **{N:Durée de vie}**: often you cannot see the difference.",
  "**A good fire**: {N:Lumineux} on, yellow at the start, red at the end, big at the start, small at the end.",
  "**Good smoke**: {N:Lumineux} off, gray, small at the start, big at the end, low opacity.",
  "**Rain and snow**: a large {N:Zone de départ}, a downward direction, and place the effect above the screen.",
  "**↶** and **↷** undo or redo, as many times as you need (from test build 259).",
 ]),

 ('h2', "Going further", 'plus'),
 ('p', "Your effects can also dress up a story: read [Novel mode](guide:novel). And to bring a character to life, [Animated portrait](guide:portrait)."),
]
