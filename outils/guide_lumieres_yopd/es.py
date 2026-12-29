"""Guide « Régler les lumières » (YopNext), langue : es. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Ajustar las luces en 2D y en 3D en YopNext"
MENU = "Ajustar las luces"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "Hacer de noche, poner una lámpara y cambiar su fuerza en YopNext, en 2D y en 3D, en el editor o con nodos, con imágenes."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 276."
PIED = "YopNext · Ajustar las luces"
BLOCS = [
 ('h2', "En 2D: la noche y los objetos que iluminan", '2d'),
 ('p', "En 2D, al principio todo está iluminado. Primero haz que sea de noche y luego elige los objetos que iluminan."),
 ('img', 'lumieres_1.jpg', "El héroe ilumina a 4 metros, el fuego a 2,5 metros"),
 ('img', 'lumieres/{langue}/nuit_2d.png', "Cae la noche y el héroe ilumina a su alrededor"),
 ('ul', [
  "**{N:Obscurité}**: `0` = pleno día, `100` = todo negro. Prueba con `85`.",
  "**{N:Lumière}**: elige el objeto que ilumina y luego la distancia en metros. `2` = luz pequeña, `8` = luz grande, `0` = apagada.",
 ]),
 ('tip', "La luz sigue al objeto. Para varias lámparas, pon un nodo **{N:Lumière}** por objeto. Para cambiarla durante el juego, usa otra vez este nodo con otro número."),
 ('h2', "En 3D: poner una lámpara", 'lampe'),
 ('p', "Toca **{N:+ Ajouter...}** y abre la familia **{N:Lumières}**:"),
 ('ul', [
  "**{N:Lampe}**: ilumina todo a su alrededor.",
  "**{N:Torche}**: igual, con una llama, y su luz tiembla un poco.",
  "**{N:Projecteur}**: ilumina en una dirección. Gira el objeto para apuntar. El menú **{N:Effet}** ofrece **{N:Vers l'avant}**, **{N:Vers le bas}** o **{N:Spectacle (tache nette, ombres)}**.",
 ]),
 ('p', "Después toca tu lámpara. En la ventana **{N:Réglages}**:"),
 ('ul', [
  "**{N:Couleur}**: da el color **y la fuerza** de la luz. Un color claro ilumina mucho, un color oscuro ilumina poco.",
  "**{N:Largeur, hauteur, profondeur}**: cuanto más grande es el objeto, más lejos ilumina. Toca **{N:▶  Jouer}** para ver bien el resultado.",
 ]),
 ('img', 'lumieres_2.jpg', "La misma lámpara con tres colores: `#ffffff`, `#808080` y `#303030`"),
 ('h2', "En 3D: hacer que sea de noche", 'nuit-3d'),
 ('p', "A pleno día, una lámpara casi no se ve. Abre **{N:Réglages de la scène}**, pestaña **{N:Ambiance}**:"),
 ('ul', [
  "**{N:Force}** (parte **{N:Soleil}**): bájala. `0` = sin sol.",
  "**{N:Lumière générale}**: elige un color muy oscuro, por ejemplo un azul noche.",
 ]),
 ('h2', "En 3D: cambiar la lámpara durante el juego", 'jeu'),
 ('p', "El nodo **{N:Changer la couleur}** también cambia la luz de la lámpara. Aquí, tocas la lámpara e ilumina menos:"),
 ('img', 'lumieres/{langue}/lampe_couleur.png', "Un toque baja la lámpara"),
 ('ul', [
  "`#ffffff`: la fuerza máxima, en blanco.",
  "`#808080`: más débil.",
  "`#303030`: muy débil.",
  "`#000000`: apagada.",
 ]),
 ('tip', "Para una luz cálida, prueba `#ffb060` y luego `#805830` para la misma, más débil."),
 ('p', "Para bajar la luz en varios pasos, pon un nodo **{N:Attendre}** entre dos colores:"),
 ('img', 'lumieres/{langue}/lampe_douce.png', "La lámpara baja en dos pasos"),
 ('p', "Los nodos **{N:Cacher}** y **{N:Montrer}** también apagan y encienden la lámpara, pero el objeto desaparece junto con su luz."),
 ('h2', "Una lámpara que parpadea", 'gresille'),
 ('p', "La lámpara ilumina a veces mucho y a veces poco, al azar, como una bombilla gastada:"),
 ('img', 'lumieres/{langue}/gresille.png', "Diez veces por segundo, YopNext elige al azar: fuerte o débil"),
 ('ul', [
  "**{N:Répéter toutes les}**: `0.1` segundos, y `0` veces para que no pare nunca. Conecta su salida **{N:chaque}**.",
  "**{N:Une chance sur 100}**: el `70` % del tiempo, la lámpara ilumina mucho (salida **{N:oui}**). Si no, ilumina poco (salida **{N:non}**).",
  "Para una lámpara casi averiada, pon `40` %. Para apagones completos, pon `#000000` en lugar de `#303030`.",
 ]),
 ('tip', "Para una llama que tiembla, usa el objeto **{N:Torche}**: lo hace solo, sin nodos."),
 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**La lámpara 3D no ilumina nada**: la escena es demasiado clara o el decorado está demasiado lejos. Haz que sea de noche o agranda la lámpara.",
  "**En 2D, el nodo {N:Lumière} no hace nada**: falta el nodo **{N:Obscurité}** o está en `0`.",
  "**La lámpara no es bastante fuerte**: el blanco `#ffffff` es el máximo. Pon una segunda lámpara al lado.",
  "**{N:Halo lumineux} no ilumina el decorado**: es solo un resplandor dibujado alrededor del objeto.",
 ]),
 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Lee también [Ajustes de la escena](guide:scene) · [Lo básico con los nodos](guide:bases)"),
]
