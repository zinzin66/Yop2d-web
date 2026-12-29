"""Guide « Boutons et interface » (YopNext), en espagnol. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Botones, controles y barras: la interfaz en YopNext"
MENU = "Botones e interfaz"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "Colocar y ajustar los elementos de interfaz de YopNext: botón con texto, control deslizante, interruptor, barra de progreso, su color y su estilo, con capturas."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 254."
PIED = "YopNext · Botones e interfaz"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "Los elementos de interfaz son lo que el jugador toca o lee en la pantalla: un botón, un control deslizante, una barra de vida, un contador."),

 ('h2', "Colocar un elemento", 'poser'),
 ('ol', [
  "En una escena 2D, toca **{N:+ Ajouter}**.",
  "Elige un elemento, por ejemplo **{N:Bouton avec texte}**, **{N:Curseur}**, **{N:Interrupteur}**, **{N:Case à cocher}** o **{N:Barre de progression}**.",
  "Arrástralo a su sitio y ajústalo en la ventana **{N:Réglages}**, a la derecha.",
 ]),
 ('tip', "Si la cámara se mueve en tu juego, marca **{N:Fixé à l'écran}**: el elemento se queda en su sitio en la pantalla."),

 ('h2', "Ajustar un botón", 'bouton'),
 ('img', 'interface_1.jpg', "Los ajustes de un botón, en la parte {N:Apparence}"),
 ('ul', [
  "**{N:Le texte}**: lo que lleva escrito. El botón **{N:Modifier le texte...}** abre la ventana grande, explicada en [Texto](guide:texte).",
  "**{N:Bouton ON / OFF}**: en Sí, el botón se queda pulsado, como un interruptor.",
  "**{N:Couleur}**: el color del botón.",
 ]),

 ('h2', "Cambiar el estilo", 'style'),
 ('p', "Debajo del color, el botón **{N:Style...}** abre una ventana pequeña."),
 ('img', 'interface_2.jpg', "La ventana de estilo de un botón"),
 ('ul', [
  "**{N:Couleur du texte}**: **{N:Auto}** elige solo letras claras u oscuras.",
  "**{N:Police}**: el tipo de letra del texto.",
  "**{N:Couleur du cadre}**: una línea alrededor del botón. Con un grosor de 0, no hay línea.",
  "**Las esquinas redondeadas**: de cuadradas a totalmente redondas.",
  "**{N:Image}**: una imagen en el botón, al lado del texto, encima o sola.",
 ]),
 ('p', "**{N:Style de départ}** lo deja todo como al principio."),
 ('tip', "El joystick y el botón de acción también tienen **{N:Style...}** (a partir de la versión de prueba 260): colores, imagen de la base y de la bola, texto e imagen del botón."),

 ('h2', "Cambiar el joystick y los botones del jugador", 'hud'),
 ('p', "YopNext muestra solo un joystick y un botón de salto. Para poner los tuyos, haz un **HUD**: una escena que se pone encima del juego."),
 ('img', 'interface_5.jpg', "Un joystick y dos botones con nuestros colores, encima de un juego en 3D"),
 ('ol', [
  "Crea una **escena 2D** (aunque tu juego sea en 3D) y llámala `HUD`.",
  "Añade un **{N:Joystick}** y uno o varios **{N:Bouton d'action}**. Colócalos donde quieras.",
  "Para cada botón, elige su función en **{N:Ce bouton fait}**: **{N:Saut}**, **{N:Action}**...",
  "Toca **{N:Style...}** para cambiar los colores, las imágenes y el texto.",
  "En la escena del juego, añade estos dos nodos:",
 ]),
 ('img', 'prendre/{langue}/hud.png', "El HUD se abre con el juego"),
 ('p', "El joystick y el botón de YopNext desaparecen: los tuyos los sustituyen. El nodo **{N:Bouton appuyé}**, puesto en **{N:Action}**, lanza lo que quieras. Ejemplo: [Coger y lanzar un objeto](guide:prendre)."),
 ('tip', "Pon también en este HUD la puntuación o la barra de vida: se quedarán en la pantalla."),

 ('h2', "Un control deslizante o una barra", 'curseur'),
 ('p', "**{N:Départ, min, max}**: el valor al empezar el juego, el más pequeño y el más grande."),
 ('img', 'interface_3.jpg', "Un control que empieza en 25, entre 0 y 100"),

 ('h2', "Elegir un color", 'couleur'),
 ('p', "Toma un color ya preparado, desliza el dedo por el cuadrado grande o escribe su código. El cuentagotas toma un color de la escena."),
 ('img', 'interface_4.jpg', "La elección del color, abierta desde {N:Couleur}"),

 ('h2', "Conectarlos con nodos", 'noeuds'),
 ('ul', [
  "**{N:Au clic sur un objet}**: el jugador toca un botón.",
  "**{N:Quand un élément d'interface change}**: el jugador ha cambiado un interruptor, una casilla o un control deslizante.",
  "**{N:Valeur d'un objet}**, ajustado en **{N:Progression}**: leer el valor de un control deslizante o de una barra.",
  "**{N:Modifier la progression}**: llenar o vaciar una barra.",
 ]),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**El botón no hace nada**: necesita un nodo **{N:Au clic sur un objet}**.",
  "**El botón está tapado**: dale un **Z** más grande.",
  "**No hay botón para el estilo**: la escena es 3D.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Para la posición, el tamaño y la opacidad, lee [Ajustes de un objeto](guide:objet). Para recordar una puntuación o una elección, lee [Variables](guide:variables)."),
]
