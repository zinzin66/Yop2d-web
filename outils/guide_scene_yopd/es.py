"""Guide « Réglages de la scène » (YopNext), en espagnol. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Los ajustes de la escena en YopNext"
MENU = "Ajustes de la escena"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "La ventana de ajustes de la escena de YopNext: imágenes por segundo, cámara que sigue al héroe, fondo, cielo, gravedad, música y estilo de la imagen, sin ningún nodo."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 254. Las capturas están en inglés."
PIED = "YopNext · Ajustes de la escena"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "Esta ventana ajusta lo que afecta a **toda la escena** y no a un solo objeto: la cámara, el fondo, la gravedad, la música, los colores de la imagen."),

 ('h2', "Abrir la ventana", 'ouvrir'),
 ('ol', [
  "En la ventana **{N:Réglages}**, a la derecha, toca **{N:Réglages de la scène...}**, arriba. El botón está ahí aunque no haya ningún objeto elegido.",
  "Toca una de las 5 pestañas: **{N:Affichage}**, **{N:Caméra}**, **{N:Ambiance}**, **{N:Physique, son}** o **{N:Image}**.",
 ]),
 ('img', 'scene_1.jpg', "El botón {N:Réglages de la scène...} está justo debajo del nombre y la etiqueta del objeto"),
 ('tip', "Es el estado **al empezar** la escena. Un nodo puede cambiarlo después durante el juego, y manda el nodo."),

 ('h2', "{N:Affichage}", 'affichage'),
 ('p', "Atención: esta pestaña vale para **todo el juego**; las demás, solo para la escena abierta."),
 ('img', 'scene_2.jpg', "La pestaña {N:Affichage}"),
 ('ul', [
  "**{N:Images par seconde}**: **{N:Maximum}** para la mayor fluidez, 60 o 30 para gastar menos batería.",
  "**{N:Montrer les images par seconde}**: un pequeño contador durante el juego, útil para ver si va lento.",
  "**{N:Le joueur peut changer la qualité}**: aparece un engranaje durante el juego y el jugador elige por sí mismo.",
  "**{N:Qualité 3D}** (en 3D): con **{N:Automatique}**, la calidad baja sola si al aparato le cuesta.",
 ]),

 ('h2', "{N:Caméra}", 'camera'),
 ('p', "Para que la cámara siga a tu héroe, elígelo en **{N:Suivre l'objet}**. Eso es todo."),
 ('img', 'scene_3.jpg', "La pestaña {N:Caméra} de una escena 2D"),
 ('img', 'scene_6.jpg', "La pestaña {N:Caméra} de una escena 3D"),
 ('ul', [
  "**{N:Vue}** (en 3D): **{N:Comme dans l'éditeur}**, **{N:Derrière lui}**, **{N:Dans ses yeux}** o **{N:De dessus}**. Primero hay que elegir un objeto que seguir.",
  "**{N:Champ de vision}** (en 3D): un número grande muestra más decorado; uno pequeño acerca la imagen.",
  "**{N:Distance de vue}** (en 3D): más allá, el decorado ya no se dibuja.",
  "**{N:Garder la vue actuelle}** (en 3D): el juego empezará siempre con la vista que tienes ahora en el editor.",
 ]),
 ('p', "Para saberlo todo sobre las 4 vistas, lee [Cámara de una escena 3D](guide:camera-3d)."),

 ('h2', "{N:Ambiance}", 'ambiance'),
 ('p', "**En 2D** hay un solo ajuste: **{N:Fond pendant le jeu}**. Toca **{N:Changer}** para elegir un color que no sea el negro. Lo verás al iniciar el juego."),
 ('p', "**En 3D**, elige primero un cielo entre las miniaturas: la luz y la niebla se ajustan solas con él. Después puedes retocar:"),
 ('img', 'scene_7.jpg', "La pestaña {N:Ambiance} de una escena 3D"),
 ('ul', [
  "**{N:Ciel}**: el color del cielo, si elegiste **{N:Couleur unie}**.",
  "**{N:Lumière générale}**: la luz en las zonas de sombra.",
  "**{N:Brouillard}**: desde **{N:Aucun}** hasta espesa.",
  "**{N:Soleil}**: su altura, su dirección y su fuerza. Cerca del horizonte, da sombras largas.",
 ]),

 ('h2', "{N:Physique, son}", 'physique'),
 ('p', "Aquí ajustas cómo caen los objetos y qué se oye."),
 ('img', 'scene_4.jpg', "La pestaña {N:Physique, son}"),
 ('ul', [
  "**{N:Gravité}**: cuanto mayor es el número, más rápido cae todo. 0 = todo flota.",
  "**{N:Musique}**: una música de tus Assets, **{N:Silence}**, o **{N:Rien ne change}** para conservar la de la escena anterior.",
  "**{N:Volume}**: el volumen de la música.",
 ]),

 ('h2', "{N:Image}", 'image'),
 ('p', "Esta pestaña cambia los colores de toda la imagen, como en el cine. Empieza por **{N:Style tout prêt}**, por ejemplo **{N:Cinéma}** o **{N:Rêve}**, y luego retoca los controles si quieres."),
 ('img', 'scene_5.jpg', "La pestaña {N:Image} y su primera página, {N:Couleurs et netteté}"),
 ('ul', [
  "**{N:Bords lissés}**: los bordes de los objetos se ven menos escalonados.",
  "**{N:Exposition}**: la imagen es más clara o más oscura.",
  "**{N:Saturation}**: 100 = normal, 0 = blanco y negro.",
  "**{N:Température}**: a la izquierda, colores fríos; a la derecha, colores cálidos.",
  "**{N:Lumières et objectif}**: la segunda página, con el halo de las luces, las esquinas oscuras, el grano y el desenfoque de velocidad (visible solo durante el juego).",
 ]),
 ('tip', "Para quitarlo todo de una vez, elige el estilo **{N:Aucun effet}**."),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**La cámara no sigue al héroe**: **{N:Suivre l'objet}** sigue en **{N:Aucun}**, o un nodo cambia la cámara.",
  "**El fondo sigue negro durante el juego**: en 2D, cambia **{N:Fond pendant le jeu}** en la pestaña **{N:Ambiance}**.",
  "**No se oye la música**: mira **{N:Musique}** y **{N:Volume}**, y luego el sonido del aparato.",
  "**El juego va lento**: elige el estilo **{N:Aucun effet}** y, en 3D, pon **{N:Qualité 3D}** en **{N:Basse}**.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Para ajustar un solo objeto, lee [El comportamiento de un objeto](guide:comportement). Para componer tu música, lee [Crear una música](guide:musique)."),
]
