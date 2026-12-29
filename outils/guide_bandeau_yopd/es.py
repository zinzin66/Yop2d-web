"""Guide « Bouger, tourner, pencher (3D) » (YopNext), langue : es. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Mover, girar e inclinar un objeto 3D en YopNext"
MENU = "Mover, girar, inclinar (3D)"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "La pequeña barra de los objetos 3D de YopNext: mover, girar, inclinar, agrandar, poner en el suelo. Para hacer un tobogán, un tejado o un barril tumbado."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 280. Las capturas están en francés."
PIED = "YopNext · Mover, girar, inclinar (3D)"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "En una escena 3D, aparece una pequeña barra en cuanto tocas un objeto. Sirve para moverlo, girarlo, inclinarlo y cambiar su tamaño: un tobogán, un tejado, un barril tumbado."),
 ('img', 'bandeau_1.jpg', "La barra, arriba: aquí está elegido el tobogán"),

 ('h2', "Los botones de la barra", 'boutons'),
 ('ul', [
  "**{N:Bouger}**: una flecha mueve el objeto en una sola dirección. El anillo amarillo lo gira.",
  "**{N:Tourner}**: el anillo **amarillo** gira el objeto, el **rojo** lo inclina hacia delante o hacia atrás, el **azul** a la izquierda o a la derecha.",
  "**{N:Taille}**: un cubo de color estira el objeto en una sola dirección. El cubo blanco lo agranda todo.",
  "**{N:Au sol (bandeau)|Au sol}**: pone el objeto en el suelo, aunque esté inclinado.",
  "**{N:Droit (bandeau)|Droit}**: el objeto deja de estar inclinado.",
  "**X**: cierra la barra y ya no hay ningún objeto elegido. Práctico cuando no queda espacio vacío que tocar.",
 ]),
 ('img', 'bandeau_3.jpg', "Con {N:Taille}: tres cubos de color y el cubo blanco en el centro"),
 ('tip', "¿La barra te molesta? Arrástrala por su asa, las 3 rayitas de la izquierda. YopNext recuerda su sitio."),

 ('h2', "Hacer un tobogán", 'pencher'),
 ('ol', [
  "Con **{N:+ Ajouter...}**, añade un **{N:Cube}**. Con **{N:Taille}**, estíralo para hacer una tabla.",
  "Toca **{N:Tourner}** y tira del anillo rojo. El ángulo se muestra y se ajusta cada 15°.",
  "Toca **{N:Bouger}** y sube la tabla con la flecha verde.",
  "En **{N:Réglages}**, parte **{N:Comportement}**, elige **{N:Solide (ne bouge pas)}**.",
  "Añade una **{N:Boule}** encima, en **{N:Tombe (gravité)}**. Inicia el juego: rueda hasta abajo.",
 ]),
 ('img', 'bandeau_2.jpg', "La tabla está inclinada 30° con el anillo rojo"),

 ('h2', "Un ángulo exacto", 'angle'),
 ('p', "En **{N:Réglages}**, parte **{N:Place}**, hay tres líneas: **{N:Rotation (degrés)}**, **{N:Pencher en avant / en arrière}** y **{N:Pencher à gauche / à droite}**. Escribe un número o desliza el cursor."),
 ('img', 'bandeau_4.jpg', "Un tejado: un lado inclinado 35, el otro -35"),

 ('h2', "Inclinar durante el juego", 'jeu'),
 ('p', "El nodo **{N:Pencher un objet (3D)}** inclina un objeto mientras el juego funciona: un puente levadizo, una trampilla, un balancín. Hace falta YopNext a partir de la prueba 281."),
 ('ul', [
  "**{N:En avant}**, **{N:En arrière}**, **{N:À gauche}**, **{N:À droite}**: el sentido. **{N:Tout droit}** vuelve a poner el objeto recto.",
  "**{N:Angle (°)}**: el mismo número que en **{N:Réglages}**. **{N:Secondes}**: la duración del movimiento; 0 = de golpe.",
  "**{N:Ce qui ne bouge pas}**: **{N:Milieu (bascule)}** para una tabla, **{N:Bas (pont-levis)}** para un puente, **{N:Haut (trappe)}** para una trampilla.",
 ]),
 ('img', 'bandeau_5.jpg', "El caballero pisa la losa amarilla: el puente baja"),
 ('tip', "Lo que está encima sigue el movimiento. Para volver a cerrar, añade un segundo nodo con {N:Tout droit}."),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**No veo la barra**: solo existe en una escena 3D, con un objeto elegido. Si **{N:Pinceau}** u otra herramienta de la cuadrícula está activa, guárdala.",
  "**Los botones están en gris**: el objeto tiene un candado, o **{N:Déplacer}** está apagado arriba en la pantalla.",
  "**No hay anillo rojo ni azul**: un objeto **{N:Personnage (joystick, saut)}** o **{N:Patrouille}** siempre está de pie.",
  "**La bola atraviesa la tabla**: la tabla no está en **{N:Solide (ne bouge pas)}**.",
  "**El nodo no inclina el objeto**: un {N:Personnage (joystick, saut)} o una {N:Patrouille} siempre está de pie, también en el juego.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "En **{N:Exemples}**, abre el proyecto en línea «Prueba de inclinación»: un tobogán, una tabla para inclinar y un tejado por terminar. Y «Prueba del puente levadizo»: un puente, una trampilla y un balancín que se mueven durante el juego. Lee también [Construir con la cuadrícula](guide:grille) y [Comportamiento](guide:comportement)."),
]
