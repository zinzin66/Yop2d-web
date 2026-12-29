"""Guide « Prendre, tenir et lancer un objet » (YopNext), langue : es. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Coger, sostener y lanzar un objeto en YopNext"
MENU = "Coger y lanzar un objeto"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "Coger un objeto, sostenerlo en la mano y lanzarlo en arco en YopNext, en 2D, en 3D y en primera persona, con los nodos en imágenes."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 280."
PIED = "YopNext · Coger y lanzar un objeto"
BLOCS = [
 ('p', "El héroe toca una pelota: la coge. El jugador toca un botón: la pelota sale volando. El método es el mismo en 2D y en 3D."),
 ('img', 'prendre_1.jpg', "En 2D: la pelota en la mano, y luego lanzada"),

 ('h2', "Preparar los objetos", 'objets'),
 ('p', "El truco: usamos **tres pelotas**, y el jugador cree que solo hay una."),
 ('ul', [
  "**ball**: la que se recoge. Escribe `ball` en su casilla **{N:Tag}**.",
  "**held ball**: colócala donde el héroe debe sostenerla, justo a su lado.",
  "**ball to throw**: ponla en el suelo, lejos del juego. En **{N:Comportement}**, elige **{N:Tombe (gravité)}**. No le pongas etiqueta.",
 ]),
 ('p', "Crea también una [variable](guide:variables) `holding`, que empieza en `0`. `0` = la mano está vacía, `1` = el héroe tiene la pelota."),
 ('p', "Al empezar el juego, la pelota de la mano se engancha al héroe y se oculta:"),
 ('img', 'prendre/{langue}/debut.png', "La pelota seguirá al héroe a todas partes"),

 ('h2', "Recoger", 'ramasser'),
 ('p', "El héroe toca la pelota: desaparece, y aparece la de su mano."),
 ('img', 'prendre/{langue}/ramasser.png', "**{N:Si variable}**: no coge nada si ya tiene la mano llena"),
 ('p', "En **{N:Détruire}**, elige **{N:L'objet concerné}**: es la pelota que ha tocado. Así puedes poner varias pelotas con la misma etiqueta."),

 ('h2', "Lanzar en 2D", 'lancer-2d'),
 ('img', 'prendre/{langue}/lancer_2d.png', "Una copia de la pelota sale delante del héroe y sube un poco"),
 ('ul', [
  "**{N:Bouton appuyé}**: YopNext añade solo el botón **{N:Action}** en la pantalla. Para cambiarlo, lee [Botones e interfaz](guide:interface#hud).",
  "**{N:Tirer}**: cuanto mayor es la velocidad, más lejos va la pelota.",
  "**{N:Pousser (angle, force)}**: `90` = hacia arriba. Cuanto mayor es la fuerza, más sube la pelota. Para un tiro recto, quita este nodo.",
  "**{N:Attendre}** y luego **{N:Donner un tag}**: después de medio segundo, se puede volver a recoger la pelota.",
 ]),

 ('h2', "Lanzar en 3D", 'lancer-3d'),
 ('p', "Es la misma cadena, con dos nodos diferentes:"),
 ('img', 'prendre/{langue}/lancer_3d.png', "La copia aparece en la mano y luego se lanza"),
 ('ul', [
  "**{N:Faire apparaître}**: la copia sale de la pelota de la mano.",
  "**{N:Régler la vitesse (3D)}**: **{N:Devant}** = la distancia, **{N:Vers le haut}** = el arco. Para un tiro recto, pon `0` o `1` hacia arriba.",
 ]),
 ('att', "En 3D, dale a la pelota de la mano la misma **{N:Rotation (degrés)}** que al héroe. Si no, la pelota sale hacia un lado o hacia atrás."),

 ('h2', "Ver el objeto en primera persona", 'yeux'),
 ('p', "En [Ajustes de la escena, pestaña Cámara](guide:camera-3d#vues), sigue a tu héroe y elige la vista **{N:Dans ses yeux}**."),
 ('img', 'prendre_2.jpg', "En 3D, por los ojos del héroe: la pelota en la mano, y luego lanzada"),
 ('p', "Después ajusta la pelota de la mano. Tendrá ese aspecto durante todo el juego:"),
 ('ul', [
  "**{N:Position}**: colócala delante del héroe, un poco a un lado. Para la altura, arrastra la flecha verde.",
  "**{N:Rotation (degrés)}**: gírala. Para inclinarla, lee [Mover, girar, inclinar](guide:bandeau).",
  "**{N:Taille (%)}** para un modelo, o los tres tamaños para una forma.",
 ]),
 ('tip', "Lanza el juego para verlo y luego corrige. Con un personaje, a menudo hay que poner el objeto bastante lejos delante de él, a unos 3 metros: más cerca, la cámara no lo ve."),
 ('p', "¿Tu objeto debe estar girado de otra forma que el héroe, como una espada? Añade un cubo pequeño, girado como el héroe. Engánchalo y ocúltalo también al empezar el juego. Luego elige ese cubo en **{N:Faire apparaître}**, en lugar de la pelota de la mano."),

 ('h2', "Ocultar el cuerpo del héroe", 'corps'),
 ('p', "Con la vista **{N:Dans ses yeux}**, normalmente no se ve el cuerpo. Si aun así molesta, hazlo transparente:"),
 ('img', 'prendre/{langue}/corps.png', "El héroe es invisible, pero todavía puede recoger cosas"),
 ('p', "Para quitar también su sombra, desmarca **{N:Fait de l'ombre}** en sus ajustes."),
 ('att', "No uses **{N:Cacher}** en el héroe: un objeto oculto ya no toca nada, así que no podría recoger nada."),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**No recoge nada**: mira si la etiqueta está escrita igual en la pelota y en el nodo.",
  "**Vuelve a coger la pelota en cuanto la lanza**: la pelota para lanzar no debe tener etiqueta, y hace falta el nodo **{N:Attendre}**.",
  "**La pelota se queda en el aire**: dale a la pelota para lanzar el comportamiento **{N:Tombe (gravité)}**.",
  "**No se ve la pelota de la mano**: aléjala un poco delante del héroe.",
 ]),
]
