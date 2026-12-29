"""Fiche « L'essentiel à savoir » (YopNext), en espagnol. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "Lo esencial de YopNext: archivos, unidades y posiciones"
MENU = "Lo esencial"
SOUS_TITRE = "Ficha para tener siempre a mano"
DESCRIPTION = "Los archivos que YopNext sabe leer (imágenes, sonidos, músicas, 3D, vídeos, fuentes), las unidades (metros, segundos, grados), el centro de la escena y de los objetos, los límites."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 264."
PIED = "YopNext · Lo esencial"
BLOCS = [
 ('h2', "En 10 líneas", 'resume'),
 ('ul', [
  "**Las distancias se miden en metros**, no en píxeles. 100 píxeles de una imagen = 1 metro.",
  "**El punto 0 ; 0 está en el centro de la pantalla del juego**, no en una esquina.",
  "**X va hacia la derecha, Y va hacia arriba.** En 3D, Z va hacia el fondo.",
  "**La posición de un objeto 2D es su centro.** En 3D suele ser la parte de abajo del objeto, apoyada en el suelo.",
  "**El tiempo se mide en segundos**, las velocidades en metros por segundo, los ángulos en grados.",
  "**Imágenes**: PNG, JPG o WebP.",
  "**Sonidos y músicas**: OGG, WAV o MP3.",
  "**Modelos 3D**: GLB, GLTF, FBX, OBJ, VRM o STL, o un `.zip` de modelos.",
  "**Vídeos**: MP4 o WebM. **Fuentes**: TTF u OTF.",
  "**Un cálculo empieza por** `=`: `=score + 1`.",
 ]),

 ('h2', "Los archivos que YopNext sabe leer", 'fichiers'),
 ('p', "Se añaden con **{N:Outils}** → **{N:Assets...}**: elige la carpeta correcta a la izquierda y toca **{N:Importer...}**. Puedes elegir varios a la vez."),
 ('table', ["Para qué", "Archivos aceptados", "Conviene saber"], [
  ["Imágenes", "`.png` `.jpg` `.webp` `.bmp`", "Carpeta **{N:Images}**. Para un personaje, usa un PNG: conserva el fondo transparente."],
  ["Animaciones 2D", "Los mismos que las imágenes", "Carpeta **{N:Animations}**. Varias imágenes numeradas, o una hoja de sprites que recorta la herramienta Animación."],
  ["Sonidos", "`.ogg` `.wav` `.mp3`", "Carpeta **{N:Sons}**. Para los ruidos cortos: salto, moneda, explosión."],
  ["Músicas", "`.ogg` `.wav` `.mp3`", "Carpeta **{N:Musiques}**. Una música se repite sola."],
  ["Modelos 3D", "`.glb` `.gltf` `.fbx` `.obj` `.vrm` `.stl` `.zip`", "Carpeta **{N:Modèles 3D}**. Un modelo de varios archivos: elígelos **todos juntos**, o su `.zip`. YopNext lo convierte en GLB él solo."],
  ["Vídeos", "`.mp4` `.webm`", "Carpeta **{N:Vidéos}**. Se reproducen en Android y en un juego web, todavía no en PC."],
  ["Fuentes", "`.ttf` `.otf`", "Carpeta **{N:Polices}**. Para cambiar las letras de un texto."],
  ["Scripts", "`.lua`", "Carpeta **{N:Scripts}**. Opcional: los nodos bastan."],
  ["Prefabs", "`.prefab`", "Carpeta **{N:Prefabs}**. Objetos listos para usar, hechos con YopNext."],
  ["Terrenos 3D", "`.map3d`", "Carpeta **{N:Maps 3D}**. Paisajes hechos con YopNext."],
  ["Un proyecto entero", "`.zip`", "Un proyecto de YopNext compartido. Se abre desde la pantalla de inicio."],
 ]),
 ('tip', "Un archivo puede pesar **50 MB** como máximo. Una imagen de más de 2048 píxeles se reduce sola a 2048."),

 ('h2', "Mi archivo no está en la lista", 'refuses'),
 ('table', ["Tienes", "Haz esto"], [
  ["Un `.gif` animado", "Solo se lee la primera imagen. Conviértelo en varios PNG numerados."],
  ["`.svg`, `.psd`", "Guarda tu dibujo como PNG desde tu programa de dibujo."],
  ["`.blend`, `.dae`, `.3ds`, `.usdz`", "Abre el modelo en Blender (gratis, en ordenador) y expórtalo como GLB."],
  ["`.m4a`, `.flac`, `.mid`", "Conviértelo a OGG o a MP3."],
  ["`.mov`, `.avi`", "Convierte el vídeo a MP4."],
  ["Un `.zip` lleno de imágenes", "Primero descomprímelo y luego importa las imágenes."],
 ]),

 ('h2', "Las unidades", 'unites'),
 ('table', ["Qué", "Unidad", "Ejemplo"], [
  ["Posición, distancia, tamaño", "metros", "2.5 = dos metros y medio, o 250 píxeles de imagen"],
  ["Tiempo", "segundos", "0.5 = medio segundo"],
  ["Velocidad", "metros por segundo", "4 = la velocidad inicial de un personaje"],
  ["Altura de salto", "metros", "2.5 = la altura inicial"],
  ["Ángulo", "grados", "90 = un cuarto de vuelta, 360 = una vuelta completa"],
  ["Velocidad de giro", "grados por segundo", "180 = una vuelta en 2 segundos"],
  ["Opacidad, volumen", "de 0 a 100 %", "0 = invisible o en silencio, 100 = normal"],
  ["Escala", "número de veces", "1 = normal, 2 = el doble de grande, 0.5 = la mitad"],
  ["Zoom de la cámara", "número de veces", "1 = normal, 2 = el doble de cerca"],
  ["Gravedad", "m/s²", "9.81 = como en la Tierra, 0 = todo flota"],
  ["Color", "código `#RRGGBB`", "`#FF0000` = rojo, `#FFFFFF` = blanco"],
  ["Joystick, aparato inclinado", "de -1 a 1", "-1 = todo a la izquierda o abajo, 0 = en reposo, 1 = todo a la derecha o arriba"],
 ]),

 ('h2', "El centro de la escena en 2D", 'centre'),
 ('img', 'essentiel_scene.png', "El marco amarillo es lo que ve el jugador. Aquí: 1600 × 900, es decir, 16 metros por 9"),
 ('ul', [
  "**X = 0 e Y = 0** es el centro del marco amarillo.",
  "**Hacia la derecha, X aumenta**; hacia la izquierda, se vuelve negativo.",
  "**Hacia arriba, Y aumenta**; hacia abajo, se vuelve negativo.",
  "Estos números están en el Inspector, en la línea **{N:Position}**.",
 ]),
 ('table', ["{N:Taille de l'écran (toutes les scènes)}", "En metros", "X va de", "Y va de"], [
  ["1280 × 720", "12.8 × 7.2", "-6.4 a 6.4", "-3.6 a 3.6"],
  ["1600 × 900 (al empezar)", "16 × 9", "-8 a 8", "-4.5 a 4.5"],
  ["1920 × 1080", "19.2 × 10.8", "-9.6 a 9.6", "-5.4 a 5.4"],
 ]),
 ('p', "Para un juego en vertical (retrato), intercambia los dos números: 900 × 1600 da 9 metros por 16. Esto se elige en **{N:Projet}** → **{N:Écran du jeu...}**."),
 ('tip', "Para esconder un objeto fuera de la pantalla, pon X en 20: queda fuera con los tres tamaños."),

 ('h2', "El centro de un objeto y los ángulos", 'objet'),
 ('img', 'essentiel_objets.png', "A la izquierda, el centro de un objeto 2D. A la derecha, el sentido de los ángulos"),
 ('ul', [
  "**En 2D, la posición es la del centro** del objeto, no la de su esquina. Gira y crece alrededor de ese punto.",
  "**0° mira a la derecha, 90° mira hacia arriba.** Un ángulo positivo gira en sentido contrario a las agujas del reloj.",
  "**Para tocar el borde**, piensa en la mitad del objeto: si mide 2 metros de ancho, toca el borde derecho (X = 8) cuando su X vale 7.",
  "**Para apoyarlo en un suelo**, suma la mitad de su altura a la altura de la parte de arriba del suelo.",
 ]),

 ('h2', "Las posiciones en 3D", '3d'),
 ('img', 'essentiel_3d.png', "X hacia la derecha, Y hacia arriba, Z hacia el fondo. El punto rojo: la posición del cubo, abajo"),
 ('ul', [
  "**X**: izquierda y derecha. **Y**: la altura. **Z**: hacia el fondo (más) o hacia nosotros (menos).",
  "**El suelo está a la altura 0.**",
  "**Un cubo, una bola o un cilindro de YopNext** tiene su posición abajo: a la altura 0, está apoyado en el suelo.",
  "**Un modelo GLB** conserva el punto de origen que eligió su autor, a menudo entre los pies. 1 unidad del archivo = 1 metro.",
  "**En el Inspector**, **{N:Position}** muestra X y Z. La altura se cambia con la flecha verde.",
  "**En los nodos** como **{N:Placer à}** o **{N:Déplacer de}**, el segundo número es Z en 3D. Para la altura está **{N:Hauteur (3D)}**.",
  "**En 3D, un objeto gira sobre sí mismo** como una peonza. Visto desde arriba, un ángulo positivo sigue las agujas del reloj.",
 ]),

 ('h2', "¿Qué tamaño para mis imágenes?", 'taille-images'),
 ('table', ["Para", "Tamaño aconsejado", "En el juego"], [
  ["Un fondo a pantalla completa", "1600 × 900, o 1920 × 1080", "16 × 9 m, o 19.2 × 10.8 m"],
  ["Un personaje", "de 200 a 400 píxeles de alto", "de 2 a 4 m"],
  ["Una moneda, un objeto pequeño", "100 píxeles", "1 m"],
 ]),
 ('ul', [
  "**Cuando colocas una imagen**, YopNext le da primero 1.5 metros de largo, para que quepa en la pantalla. Después cambia **{N:Largeur, hauteur}** en el Inspector.",
  "**Una imagen demasiado pequeña se ve borrosa** al agrandarla. Es mejor dibujar un poco más grande. Para pixel art, activa **{N:Pixels nets}**: [ver la guía Retoque](guide:retouche).",
  "**Usa imágenes de tamaño razonable**: muchas imágenes muy grandes llenan la memoria del teléfono del jugador.",
 ]),

 ('h2', "¿Quién pasa por delante?", 'devant'),
 ('p', "En 2D, la **Z** del Inspector no es una distancia: es el orden de dibujo. **La Z más grande pasa por delante.** Por ejemplo, pon el fondo en 0 y el héroe en 10. En 3D, lo que cuenta es el lugar real de los objetos."),

 ('h2', "Escribir un valor en un nodo", 'valeurs'),
 ('ul', [
  "**Un número**: `12`, `2.5` o `-3`. La coma también funciona: `2,5`.",
  "**Un cálculo** empieza por `=`: `=score * 2`.",
  "**Un valor dentro de un texto** se pone entre llaves: `{score}` muestra la puntuación.",
  "**Sí o no** en un cálculo se escribe `yes` o `no`.",
  "**Se cuenta a partir de 1**: el primer elemento de una lista es el número 1.",
  "**Un número al azar**: `=random(1, 6)` da 1, 2, 3, 4, 5 o 6.",
  "**Las palabras de los cálculos están en inglés** en todos los idiomas. Están todas en **{N:Outils}** → **{N:Formules (aide)...}**.",
 ]),
 ('tip', "No estás obligado a escribir cálculos: toca el pequeño rombo verde ◆ de una casilla para conectarle un nodo verde."),

 ('h2', "Los límites", 'limites'),
 ('table', ["Qué", "Como máximo"], [
  ["Peso de un archivo importado", "50 MB"],
  ["Archivos importados de una vez", "200"],
  ["Objetos en una escena", "3000 (muchos menos para que el juego siga fluido)"],
  ["Nodos en una escena", "3000"],
  ["Triángulos de un modelo 3D", "300 000 (se aconsejan menos de 20 000 para un personaje)"],
  ["Animaciones en un modelo 3D", "200"],
  ["Vídeos reproducidos a la vez", "4"],
  ["Músicas reproducidas a la vez", "1 (los sonidos sí se pueden mezclar)"],
 ]),

 ('h2', "Lo que crea YopNext", 'exports'),
 ('table', ["Archivo", "Para quién"], [
  ["`.apk`", "Un juego para instalar en Android 8 o posterior. Se crea con YopNext en Android."],
  ["`.html`", "Un juego en un solo archivo, que se abre en un navegador."],
  ["`.exe`", "Un juego para Windows 10 u 11. Se crea con YopNext en PC."],
  ["`.zip`", "Tu proyecto, para guardarlo a salvo o dárselo a alguien que tenga YopNext."],
 ]),
 ('p', "Todo está en el menú **{N:Projet}**: lee [Menú Proyecto](guide:projet)."),

 ('h2', "Las teclas del teclado en un juego", 'clavier'),
 ('p', "En un PC, estas teclas sustituyen a los botones de la pantalla:"),
 ('ul', [
  "**Flechas**: izquierda, derecha y joystick.",
  "**Espacio**: el botón Salto.",
  "**Intro**: el botón Acción.",
 ]),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**Mi objeto ha desaparecido**: quizá escribiste píxeles. ¡X = 500 son 500 metros a la derecha! Vuelve a poner **{N:Position}** en 0 y 0.",
  "**Mi objeto baja en vez de subir**: en YopNext, subir es aumentar Y.",
  "**Mi objeto va demasiado rápido**: una velocidad de 200 son 200 metros por segundo. Prueba con 4.",
  "**Mi modelo 3D es rechazado**: lee el mensaje de YopNext. A menudo falta un archivo del modelo, o el modelo pesa demasiado o está comprimido.",
  "**Mi modelo 3D sale todo blanco o gris**: seguramente faltaban sus imágenes. Impórtalo de nuevo eligiendo también sus imágenes, o su `.zip`.",
  "**Mi imagen tiene un fondo blanco**: un JPG no tiene transparencia. Usa un PNG.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Para tus primeros nodos, lee [Lo básico con los nodos](guide:bases). Para cada casilla del Inspector, lee [Los ajustes de un objeto](guide:objet). Para las imágenes que se mueven, lee [Crear una animación](guide:animation)."),
]
