"""Guide « Caméra d'une scène 3D » (YopNext), langue : es. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Ajustar la cámara de una escena 3D en YopNext"
MENU = "Cámara de una escena 3D"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "Elegir la vista de un juego 3D en YopNext: detrás del héroe, por sus ojos, desde arriba o como en el editor, sin ningún nodo."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 254. Las capturas están en francés."
PIED = "YopNext · Cámara de una escena 3D"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "Tú eliges cómo ve el jugador tu juego 3D: detrás del héroe, por sus ojos, desde arriba... **No hace falta ningún nodo**."),

 ('h2', "Abrir la ventana", 'ouvrir'),
 ('img', 'camera3d_1.jpg', "El botón {N:Réglages de la scène...} está a la derecha, debajo del tag del objeto"),
 ('ol', [
  "En la ventana **{N:Réglages}**, a la derecha, toca **{N:Réglages de la scène...}** y luego la pestaña **{N:Caméra}**.",
  "En **{N:Suivre l'objet}**, elige tu héroe o tu coche.",
  "En **{N:Vue}**, elige una de las 4 vistas y luego inicia el juego para verla.",
 ]),

 ('h2', "Las 4 vistas", 'vues'),
 ('ul', [
  "**{N:Comme dans l'éditeur}**: la cámara conserva el ángulo que tienes en el editor y sigue al objeto.",
  "**{N:Derrière lui}**: la cámara se queda a su espalda y gira con él. Práctica para una carrera o una aventura.",
  "**{N:Dans ses yeux}**: se ve lo que él ve. Práctica para explorar o para un juego de disparos.",
  "**{N:De dessus}**: la cámara mira al suelo, justo encima de él. Práctica para un laberinto.",
 ]),
 ('img', 'camera3d_3.jpg', "El menú {N:Vue} y sus 4 opciones"),
 ('tip', "Pruébalas una por una y quédate con la que te guste. La distancia se adapta sola al tamaño del objeto."),

 ('h2', "Ver más ancho o más lejos", 'champ'),
 ('img', 'camera3d_2.jpg', "La pestaña {N:Caméra} de una escena 3D"),
 ('ul', [
  "**{N:Champ de vision}**: un número grande muestra más decorado, uno pequeño hace zoom. Al principio: 50°.",
  "**{N:Distance de vue}**: más allá, el decorado ya no se dibuja. Un número pequeño puede hacer el juego más fluido. Al principio: 300 m.",
 ]),

 ('h2', "Elegir la vista inicial", 'depart'),
 ('p', "Estos botones sirven cuando **{N:Suivre l'objet}** está en **{N:Aucun}**, o con la vista **{N:Comme dans l'éditeur}**. Sin ellos, el juego empieza desde la vista que tienes en el editor al tocar Jugar."),
 ('ul', [
  "**{N:Garder la vue actuelle}**: coloca primero la vista como quieras en la escena. El juego empezará siempre desde ahí.",
  "**{N:Revoir la vue gardée}**: el editor vuelve a esa vista.",
  "**{N:Oublier la vue gardée}**: el juego vuelve a empezar desde la vista del editor.",
 ]),

 ('h2', "Cambiar de vista durante el juego", 'jeu'),
 ('p', "El nodo **{N:Vue de la caméra (3D)}** cambia la vista cuando quieras, por ejemplo al tocar un botón. Tiene las mismas opciones; **{N:Vue normale}** vuelve a poner la cámara como en el editor."),

 ('h2', "Girar la cámara con el dedo", 'doigt'),
 ('p', "A partir de la prueba 278: un pulgar hace andar al héroe y el otro gira la cámara a su alrededor."),
 ('ol', [
  "En la pestaña **{N:Caméra}**, marca **{N:Tourner la caméra au doigt}**.",
  "Inicia el juego: un pulgar en el joystick y el otro se desliza por cualquier otra parte de la pantalla.",
 ]),
 ('img', 'camera3d_4.jpg', "Un pulgar en el joystick y el otro deslizándose: la cámara gira alrededor del caballero"),
 ('ul', [
  "**La cámara siempre sigue al héroe**, y el joystick lo lleva hacia donde ella mira.",
  "**Vistas posibles**: **{N:Comme dans l'éditeur}**, **{N:Derrière lui}** y **{N:Dans ses yeux}**. Con **{N:De dessus}**, el dedo no gira nada.",
  "**Cerca de una pared sólida**, la cámara se acerca o sube por encima del héroe. Un objeto que no es sólido no la detiene.",
  "**Durante el juego**: el nodo **{N:Caméra au doigt}**, con la opción **{N:Autour du héros (3D)}**, la activa cuando quieras; **{N:Non}** la desactiva.",
 ]),

 ('h2', "Una cámara que respira", 'respiration'),
 ('p', "En un juego de terror, la vista puede subir y bajar suavemente, como una respiración. Con la vista **{N:Dans ses yeux}**, la cámara está a la altura de los ojos del héroe: si crece un poquito, la vista sube."),
 ('img', 'camera3d/{langue}/respiration.png', "El héroe crece durante 2 segundos y luego vuelve a su tamaño"),
 ('ul', [
  "**{N:Répéter toutes les}**: `4` segundos, y `0` veces para que no pare nunca. Conecta su salida **{N:chaque}**. La primera respiración empieza a los 4 segundos.",
  "**{N:Grandir en douceur}**: elige a tu héroe. Tamaño `1.05` para subir y luego `1` para bajar. Más discreto: `1.02`. Más fuerte: `1.08`.",
  "Para un héroe sin aliento, pon `2` segundos en **{N:Répéter toutes les}** y `1` segundo en los otros tres nodos. Guarda esta regla: **{N:Répéter toutes les}** dura el doble que los demás.",
 ]),
 ('tip', "Para un momento de miedo, añade el nodo **{N:Tremblement}**: es una sacudida, no un movimiento suave. Todavía ningún nodo inclina la cámara."),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**La vista elegida no cambia nada**: **{N:Suivre l'objet}** se ha quedado en **{N:Aucun}**.",
  "**Nada se mueve en el editor**: es normal, la vista elegida solo se ve al iniciar el juego.",
  "**La vista cambia sola en el juego**: un nodo de cámara actúa después de este ajuste, y gana el nodo.",
  "**El decorado desaparece a lo lejos**: aumenta **{N:Distance de vue}** y mira también la niebla en la pestaña **{N:Ambiance}**.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Para el cielo, el sol y la niebla, lee [Los ajustes de la escena](guide:scene). Para mover a tu héroe, lee [El comportamiento de un objeto](guide:comportement)."),
]
