"""Guide « Régler les lumières » (YopNext), langue : en. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Setting up lights in 2D and 3D in YopNext"
MENU = "Setting up lights"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "Make it night, place a lamp and change its strength in YopNext, in 2D and 3D, in the editor or with nodes, with pictures."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 276."
PIED = "YopNext · Setting up lights"
BLOCS = [
 ('h2', "In 2D: night and objects that give light", '2d'),
 ('p', "In 2D, everything is lit at the start. First make it night, then choose the objects that give light."),
 ('img', 'lumieres_1.jpg', "The hero lights up 4 metres around, the fire 2.5 metres"),
 ('img', 'lumieres/{langue}/nuit_2d.png', "Night falls, then the hero lights up the area around it"),
 ('ul', [
  "**{N:Obscurité}**: `0` = full daylight, `100` = completely black. Try `85`.",
  "**{N:Lumière}**: choose the object that gives light, then the distance in metres. `2` = small glow, `8` = big light, `0` = off.",
 ]),
 ('tip', "The light follows the object. For several lamps, use one **{N:Lumière}** node per object. To change it during the game, use this node again with another number."),
 ('h2', "In 3D: placing a lamp", 'lampe'),
 ('p', "Tap **{N:+ Ajouter...}** and open the **{N:Lumières}** family:"),
 ('ul', [
  "**{N:Lampe}**: it lights up everything around it.",
  "**{N:Torche}**: the same, with a flame, and its light flickers a little.",
  "**{N:Projecteur}**: it lights in one direction. Turn the object to aim. The **{N:Effet}** menu offers **{N:Vers l'avant}**, **{N:Vers le bas}** or **{N:Spectacle (tache nette, ombres)}**.",
 ]),
 ('p', "Then tap your lamp. In the **{N:Réglages}** window:"),
 ('ul', [
  "**{N:Couleur}**: it sets the colour **and the strength** of the light. A bright colour lights a lot, a dark colour lights a little.",
  "**{N:Largeur, hauteur, profondeur}**: the bigger the object, the farther it lights. Tap **{N:▶  Jouer}** to see the result properly.",
 ]),
 ('img', 'lumieres_2.jpg', "The same lamp with three colours: `#ffffff`, `#808080` and `#303030`"),
 ('h2', "In 3D: making it night", 'nuit-3d'),
 ('p', "In full daylight, you can hardly see a lamp. Open **{N:Réglages de la scène}**, **{N:Ambiance}** tab:"),
 ('ul', [
  "**{N:Force}** (**{N:Soleil}** section): lower it. `0` = no more sun.",
  "**{N:Lumière générale}**: choose a very dark colour, for example a midnight blue.",
 ]),
 ('h2', "In 3D: changing the lamp during the game", 'jeu'),
 ('p', "The **{N:Changer la couleur}** node also changes the light of the lamp. Here, you tap the lamp and it gives less light:"),
 ('img', 'lumieres/{langue}/lampe_couleur.png', "One tap dims the lamp"),
 ('ul', [
  "`#ffffff`: full strength, in white.",
  "`#808080`: weaker.",
  "`#303030`: very weak.",
  "`#000000`: off.",
 ]),
 ('tip', "For a warm light, try `#ffb060`, then `#805830` for the same one but weaker."),
 ('p', "To dim the light in several steps, put a **{N:Attendre}** node between two colours:"),
 ('img', 'lumieres/{langue}/lampe_douce.png', "The lamp dims in two steps"),
 ('p', "The **{N:Cacher}** and **{N:Montrer}** nodes also turn the lamp off and on, but the object disappears along with its light."),
 ('h2', "A lamp that flickers", 'gresille'),
 ('p', "The lamp shines bright, then weak, at random, like a worn-out bulb:"),
 ('img', 'lumieres/{langue}/gresille.png', "Ten times a second, YopNext draws at random: bright or weak"),
 ('ul', [
  "**{N:Répéter toutes les}**: `0.1` second, and `0` times so it never stops. Connect its **{N:chaque}** output.",
  "**{N:Une chance sur 100}**: `70`% of the time, the lamp shines bright (**{N:oui}** output). Otherwise it shines weakly (**{N:non}** output).",
  "For a lamp that is almost broken, use `40`%. For complete cuts, use `#000000` instead of `#303030`.",
 ]),
 ('tip', "For a trembling flame, use the **{N:Torche}** object: it does it by itself, without any node."),
 ('h2', "If it doesn't work", 'souci'),
 ('ul', [
  "**The 3D lamp lights nothing**: the scene is too bright, or the scenery is too far away. Make it night, or make the lamp bigger.",
  "**In 2D, the {N:Lumière} node does nothing**: the **{N:Obscurité}** node is missing, or it is set to `0`.",
  "**The lamp is not strong enough**: white `#ffffff` is the maximum. Place a second lamp next to it.",
  "**{N:Halo lumineux} does not light the scenery**: it is only a glow drawn around the object.",
 ]),
 ('h2', "Going further", 'plus'),
 ('p', "See also [Scene settings](guide:scene) · [The basics with nodes](guide:bases)"),
]
