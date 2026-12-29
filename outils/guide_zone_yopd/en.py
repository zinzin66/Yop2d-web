"""Guide « Zone de contact » (YopNext), langue en. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Set the contact area of an object"
MENU = "Contact area"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "In YopNext, the Contact area tool says where an image really touches the others: rectangle, circle, automatic outline or points placed by hand. No more contacts in the empty space around the drawing."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 286."
PIED = "YopNext · Contact area"
BLOCS = [

 ('h2', "What it is for", 'but'),
 ('p', "An image is always a rectangle, but your drawing does not fill it. The **contact area** is the part that really touches: a ball stops on the drawing, not on the empty space around it. No need to hide an invisible circle behind your character any more."),

 ('h2', "1. Open the tool", 'ouvrir'),
 ('p', "There are three ways, and they lead to the same screen (2D only):"),
 ('ul', [
  "From an object: tap it, then tap the icon with dots at its corners, at the top of the **{N:Réglages}** window. The **{N:Zone de contact...}** button is also in the **{N:Comportement}** section.",
  "From the menu: **{N:Outils}**, then **{N:Zone de contact...}**.",
  "From your images: **{N:Outils}**, **{N:Assets...}**, tap an image, then **{N:Zone}**.",
 ]),
 ('img', 'zone_1.jpg', "The icon at the top right, and the {N:Zone de contact...} button in the {N:Comportement} section"),

 ('h2', "2. Choose a shape", 'forme'),
 ('ul', [
  "**{N:Rectangle}**: drag the white dots. **{N:Serrer sur le dessin}** gives it the right size at once.",
  "**{N:Rond}**: the best choice for a ball or a round character.",
  "**{N:Automatique}**: YopNext follows the outline of the drawing, without the transparent part. **{N:Simple}**, **{N:Moyen}** or **{N:Précis}** sets how fine it is.",
  "**{N:À la main}**: you place the points yourself.",
 ]),
 ('img', 'zone_2.jpg', "{N:Automatique} followed the L-shaped drawing: the hollow no longer counts"),
 ('tip', "Nothing to save: everything is kept right away. A mistake? Tap **↶**."),

 ('h2', "3. Place the points by hand", 'points'),
 ('p', "Start with **{N:Automatique}**, then tap **{N:Retoucher les points}**: you only have to correct it."),
 ('ul', [
  "Drag a point to move it.",
  "Tap a small **+** between two points to add one.",
  "Select a point, then tap **{N:Enlever le point}**.",
  "Use two fingers to zoom in and be more precise.",
 ]),
 ('img', 'zone_3.jpg', "The orange point is the one being moved"),

 ('h2', "4. Every image, or only one object?", 'qui'),
 ('p', "The area is stored with the image: every object showing it uses it. That is **{N:Cette image partout}**. If you open the tool from an object, you can choose **{N:Cet objet seulement}**: the others do not change."),

 ('h2', "5. Try it without starting the game", 'essayer'),
 ('p', "Tap **{N:Essayer}**, then drag the orange ball against your drawing: YopNext tells you whether it touches. **{N:Faire tomber des balles}** shows how balls roll on it."),
 ('img', 'zone_4.jpg', "The orange ball is on the area: it touches"),

 ('h2', "Good to know", 'savoir'),
 ('ul', [
  "**Platformer character**: prefer a circle or a rectangle. With a precise outline, it can catch on small corners.",
  "**Animated character**: one area is used for all its frames.",
  "**New image**: the first time you place it, YopNext puts a tight rectangle around the drawing. Images already used in your project do not change.",
  "**The finger**: **{N:Au clic sur un objet}** always reacts on the whole image.",
 ]),

 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**Things pass through it**: the object is set to **{N:Décor (traversable)}**. Choose **{N:Solide (ne bouge pas)}** in the **{N:Comportement}** section.",
  "**Nothing happens on contact**: the area only gives the shape. The **{N:Quand se touchent}** node is what makes something happen.",
 ]),

 ('h2', "Going further", 'plus'),
 ('p', "Choose how your object moves with [behaviour](guide:comportement), or remove the background of your image with [Retouch](guide:retouche)."),
]
