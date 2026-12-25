"""Guide « Boutons et interface » (YopD), en espagnol. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Botones, controles y barras: la interfaz en YopD"
MENU = "Botones e interfaz"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "Colocar y ajustar los elementos de interfaz de YopD: botón con texto, control deslizante, interruptor, barra de progreso, su color y su estilo, con capturas."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopD, a partir de la versión de prueba 254."
PIED = "YopD · Botones e interfaz"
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
 ('p', "A partir de la versión de prueba 260, los demás elementos también tienen su botón **{N:Style...}**, con sus propios ajustes:"),
 ('ul', [
  "**{N:Barre de progression}**: marco, esquinas redondeadas e **{N:Image}**: la barra se convierte en tu imagen, que se descubre poco a poco.",
  "**{N:Interrupteur}** y **{N:Curseur}**: marco, esquinas redondeadas, **{N:Couleur de la piste}** y **{N:Couleur du rond}**.",
  "**{N:Case à cocher}**: marco, esquinas redondeadas y **{N:Couleur du signe}**.",
  "**{N:Étoiles}**: **{N:Étoiles vides}** e **{N:Image}**, para poner tu dibujo en lugar de la estrella.",
  "**{N:Joystick}**: **{N:Couleur de la boule}**, **{N:Image du socle}** e **{N:Image de la boule}**.",
  "**{N:Bouton d'action}**: color del texto, fuente, marco, **{N:Texte (vide = auto)}** e imagen.",
 ]),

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
  "**No hay botón para el estilo**: actualiza YopD (versión de prueba 260 o posterior). No existe en una escena 3D.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Para la posición, el tamaño y la opacidad, lee [Ajustes de un objeto](guide:objet). Para recordar una puntuación o una elección, lee [Variables](guide:variables)."),
]
