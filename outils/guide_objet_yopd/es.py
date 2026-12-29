"""Guide « Les réglages d'un objet » (YopNext), en espagnol. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Los ajustes de un objeto en YopNext"
MENU = "Ajustes de un objeto"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "La ventana «Ajustes» de YopNext, en 2D y en 3D: cambiar la posición, el tamaño, la imagen, el color y la opacidad de un objeto, su material, y darle un sonido de motor."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 254. Las capturas están en inglés."
PIED = "YopNext · Ajustes de un objeto"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "Cada objeto de tu escena tiene sus propios ajustes: su nombre, su posición, su tamaño, su aspecto, su forma de moverse. Todo está en la ventana **{N:Réglages}**, a la derecha."),

 ('h2', "Abrir la ventana", 'ouvrir'),
 ('ol', [
  "Toca un objeto en la escena, o su nombre en la lista **{N:Objets de la scène}** de la izquierda.",
  "Desliza el dedo en la ventana para ver el resto. Toca un título amarillo para plegar o abrir una parte.",
 ]),
 ('img', 'objet_1.jpg', "Arriba, el nombre del objeto. Debajo, las partes {N:Place}, {N:Apparence}, {N:Comportement} y {N:Variables}"),
 ('tip', "No hay nada que confirmar: cada cambio se ve enseguida en la escena."),

 ('h2', "El nombre, la imagen y la etiqueta", 'nom'),
 ('ul', [
  "**El lápiz**: cambiar el nombre. Los nodos que usan el objeto lo siguen solos.",
  "**El cuadro**: elegir otra imagen, u otro modelo en 3D. El objeto conserva su posición, sus ajustes y sus nodos.",
  "**El pincel** (en 2D): corregir la imagen con la herramienta [Retoque](guide:retouche).",
  "**{N:Tag}**: una etiqueta para poner objetos en un grupo, por ejemplo «enemigo». Así un solo nodo puede actuar sobre todo el grupo.",
 ]),
 ('img', 'objet_3.jpg', "El cuadro está encendido: toca una imagen de la banda y sustituye a la del objeto"),

 ('h2', "{N:Place}", 'place'),
 ('ul', [
  "**{N:Position}**: el lugar del centro del objeto. X va de izquierda a derecha, Y de abajo arriba.",
  "**{N:Largeur, hauteur}**: el tamaño. Mientras la pequeña **cadena** está encendida, la imagen no se deforma. Apágala para cambiar un solo número.",
  "**{N:Rotation (degrés)}**: escribe un ángulo, o desliza el control. 90 = un cuarto de vuelta. En 3D, dos líneas más inclinan el objeto: lee [Mover, girar, inclinar](guide:bandeau).",
  "**Z** (en 2D): quién pasa por delante. El número más grande se dibuja delante; + y − lo cambian un paso.",
 ]),
 ('tip', "Más rápido con el dedo: arrastra el objeto para moverlo, los cuadrados para el tamaño, el círculo para girarlo. Las casillas sirven para ser preciso."),

 ('h2', "{N:Apparence}", 'apparence'),
 ('img', 'objet_2.jpg', "La parte {N:Apparence} de una imagen, en 2D"),
 ('ul', [
  "**{N:Visible}**: desmárcalo para ocultar el objeto al empezar el juego. El nodo **{N:Montrer}** lo hará aparecer.",
  "**{N:Fixé à l'écran}** (en 2D): el objeto se queda en su sitio aunque la cámara se mueva. Márcalo para una puntuación o un botón.",
  "**{N:Opacité}**: 100 % = normal, 0 % = ya no se ve.",
  "**{N:Miroir}** y **{N:Tête en bas}** (en 2D): dar la vuelta a la imagen.",
  "**{N:Animation au repos}**: lo que reproduce el objeto cuando no hace nada, si tiene varias animaciones.",
  "**{N:Couleur}**: tiñe la imagen. En blanco, conserva sus colores reales.",
 ]),

 ('h2', "Un objeto 3D", 'trois-d'),
 ('img', 'objet_4.jpg', "Una forma 3D: tiene un ancho, un alto y una profundidad"),
 ('ul', [
  "**{N:Position}** tiene las casillas X y Z. Para la altura, arrastra la **flecha verde** en la escena.",
  "Una forma (cubo, bola...) tiene tres medidas. Un modelo tiene **{N:Taille (%)}**: 200 = el doble de grande.",
  "**{N:Fait de l'ombre}**: desmárcalo en los objetos pequeños si hay muchos, el juego irá más fluido.",
 ]),

 ('h2', "{N:Matières} (en 3D)", 'matieres'),
 ('p', "Toca la **bola brillante**, al lado del cuadro. A la izquierda ves el objeto: gíralo con el dedo y pruébalo de día o de noche."),
 ('img', 'objet_5.jpg', "Los materiales de un cubo"),
 ('ul', [
  "**{N:Modèle tout prêt}**: cromo, oro, vidrio, goma... Es lo más rápido para empezar.",
  "**{N:Brillance}** y **{N:Métal}**: de mate a espejo.",
  "**{N:Lumière propre}**: el objeto brilla incluso en la oscuridad. **{N:Transparence}**: se ve a través.",
  "**{N:Forme simple}**, para una forma, o **{N:Comme dans le fichier}**, para un modelo: dejar todo como antes.",
 ]),
 ('tip', "En una forma, el material cambia solo este objeto. En un modelo, cambia todos los objetos hechos con ese modelo."),

 ('h2', "Motor, polvo y marcas de neumáticos", 'moteur'),
 ('p', "En la parte **{N:Comportement}**, toca **{N:Son du moteur...}** y elige un motor: coche, camión, moto, kart... Aparecen más ajustes. **{N:▶ Écouter}** y **{N:Accélérer}** te lo dejan oír enseguida."),
 ('img', 'objet_6.jpg', "La ventana del motor: el sonido sigue la velocidad del objeto durante el juego"),
 ('p', "En 3D, **{N:Poussière et traces...}** añade tierra, humo o nieve bajo las ruedas, y marcas en el suelo. **{N:Faire déraper}** muestra el resultado sin iniciar el juego."),
 ('img', 'objet_7.jpg', "La elección del polvo"),
 ('p', "Los demás ajustes de esta parte están en la guía [Comportamiento](guide:comportement)."),

 ('h2', "Deshacer un error", 'annuler'),
 ('p', "En la parte superior de la pantalla, junto a las pestañas, hay dos flechas: **↶** deshace lo que se acaba de hacer, **↷** lo rehace (a partir de la versión de prueba 259). Funcionan en las páginas **{N:Scène}** y **{N:Nœuds}**, con las variables y con las historias, hasta 60 veces seguidas."),
 ('p', "Cada herramienta (música, animación, partículas…) tiene sus propias flechas. Un archivo eliminado (imagen, sonido…) no vuelve."),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**El objeto no se ve**: mira si **{N:Visible}** está marcado, y luego si **{N:Opacité}** no está en 0 %.",
  "**Otro objeto lo tapa**: en 2D, dale un **Z** más grande.",
  "**La imagen está deformada**: enciende la cadena antes de cambiar el tamaño.",
  "**El color no es el correcto**: una imagen se tiñe. Elige el blanco para recuperar sus colores.",
  "**El ángulo no cambia durante el juego**: es el ángulo inicial. Para que el objeto gire, usa el nodo **{N:Tourner}**.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Para dar vida o puntos a un objeto, lee [Las variables](guide:variables). Para ajustar toda la escena, lee [Los ajustes de la escena](guide:scene)."),
]
