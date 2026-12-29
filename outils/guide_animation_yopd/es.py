"""Guide "Create an animation" for YopNext, in Spanish (same blocks as en.py). Translated by Claude, NOT PROOFREAD."""
TITRE = "Crear una animación"
MENU = "Animación"
SOUS_TITRE = "Guía · dibujos animados, hojas de sprites, objetos que se mueven"
DESCRIPTION = "Con la herramienta Animación de YopNext haces andar a un personaje a partir de varias imágenes o de una hoja de sprites, y mueves cualquier objeto de la escena arrastrándolo con el dedo. Sin escribir nada, con una vista previa en la escena real."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 248. La herramienta Animación funciona en las escenas 2D. Las capturas están en francés."
PIED = "YopNext · crear una animación"
BLOCS = [
 ('h2', "Dos tipos de animación", 'deux'),
 ('p', "Para dar vida a un juego hacen falta dos cosas diferentes. YopNext las reúne en **una sola herramienta**:"),
 ('ul', [
  "**{N:Avec plusieurs images}**: como en los dibujos animados. Unos dibujos casi iguales se suceden muy rápido y parece que el personaje anda. Anda **sin moverse del sitio**.",
  "**{N:Faire bouger un objet}**: el objeto avanza, gira, crece o desaparece. Tú muestras dónde debe estar en ciertos momentos y YopNext hace el resto del camino.",
 ]),
 ('p', "Y puedes **mezclar las dos**: un pingüino que mueve las patas mientras cruza la pantalla (mira el paso 5)."),

 ('h2', "1. Abrir la herramienta", 'ouvrir'),
 ('ol', [
  "Abre un proyecto 2D y toca **{N:Outils}** en la barra de arriba.",
  "Toca **{N:Animation...}**: se abre la ventana y muestra dos tarjetas.",
 ]),
 ('img', 'animation_1.jpg', "Las dos tarjetas de la herramienta Animación"),
 ('p', "El botón **{N:Modifier une animation...}**, debajo de las tarjetas, vuelve a abrir una animación que ya has hecho."),
 ('tip', "¿Quieres doblar los brazos y las piernas de un personaje dibujado en trozos? Eso es otra herramienta: **{N:Outils}** y luego **{N:Pantin...}**. Y para una cara que habla, lee [Retrato animado](guide:portrait)."),

 ('h2', "2. Una animación con varias imágenes", 'images'),
 ('p', "Toca la tarjeta **{N:Avec plusieurs images}** y sigue estos pasos:"),
 ('ol', [
  "Ponle un nombre a la animación (“walk”, “idle”, “jump”…) y un nombre al personaje.",
  "Toca **{N:+ Images...}** y elige tus dibujos. Si sus nombres van seguidos (walk_1, walk_2…), **{N:Toute la série}** los coge todos de una vez. **{N:Importer...}** los busca en tu dispositivo.",
  "Las imágenes se colocan en fila abajo. Toca una para elegirla y luego **{N:◀ Plus tôt}** o **{N:Plus tard ▶}** para moverla, **{N:Dupliquer}** o **{N:Enlever}**.",
  "Ajusta **{N:Images par seconde}**: un número pequeño es lento, un número grande es rápido. Entre 8 y 12, los pasos ya quedan bien.",
  "Elige qué pasa **{N:À la fin}** (lo ves justo después).",
  "Toca **{N:Enregistrer}** y luego **{N:Poser dans la scène}** si quieres un objeto nuevo que reproduzca esta animación.",
 ]),
 ('img', 'animation_2.jpg', "El pingüino andando: la vista previa en el centro, las imágenes en orden abajo"),
 ('tip', "Algunos nombres son mágicos: una animación llamada “walk” o “jump” se reproduce **sola** cuando el personaje anda o salta, sin ningún nodo."),
 ('p', "**{N:À la fin}** ofrece tres opciones:"),
 ('ul', [
  "**{N:En boucle}**: la animación vuelve a empezar sin fin (andar, respirar).",
  "**{N:S'arrêter}**: se queda en la última imagen (caerse, abrir un cofre).",
  "**{N:Aller-retour}**: va hacia atrás y luego otra vez hacia delante (la hierba con el viento).",
 ]),

 ('h2', "3. Cortar una hoja de sprites", 'planche'),
 ('p', "En Internet, todos los dibujos de un personaje suelen estar guardados **en una sola imagen grande**: es una hoja de sprites. YopNext la corta por ti."),
 ('ol', [
  "En la pantalla del paso 2, toca **{N:Découper une planche...}** y elige la imagen.",
  "YopNext busca solo el número de **{N:Colonnes}** y de **{N:Lignes}**. Si la cuadrícula no encaja, corrígela con **–** y **+**. **{N:Trouver pour moi}** repite la búsqueda.",
  "Al principio solo se guarda la primera fila, porque suele haber una animación por fila. Toca otra fila, o **{N:Toutes}** para quedarte con toda la hoja.",
  "Toca una casilla para guardarla o quitarla. Las casillas vacías ya están quitadas.",
  "Mira la vista previa y toca **{N:Créer l'animation}**.",
 ]),
 ('img', 'animation_3.jpg', "Una hoja de 6 columnas y 2 filas, cortada automáticamente. Se guarda la primera fila"),
 ('att', "Una hoja debe tener el fondo **transparente**. Si el fondo es blanco o de color, YopNext encuentra las casillas igualmente, pero el fondo se seguirá viendo alrededor del personaje."),

 ('h2', "4. Mover un objeto", 'bouger'),
 ('p', "En la escena, toca el objeto que quieres mover y luego **{N:Outils}**, **{N:Animation...}** y la tarjeta **{N:Faire bouger un objet}**. También puedes elegirlo después, en la lista: a la derecha, **{N:Objets de la scène}** muestra todo lo que ya has colocado (imágenes, textos, botones, partículas…) y **{N:Images du projet}** muestra tus imágenes."),
 ('img', 'animation_4.jpg', "La lista para elegir lo que se mueve: cada objeto de la escena tiene su foto"),
 ('p', "Todo se basa en las **claves**. Una clave es una foto del objeto en un momento: dónde está, su tamaño, su inclinación. Entre dos claves, YopNext mueve el objeto solo."),
 ('ol', [
  "Abajo está la línea de tiempo. La primera clave, en el segundo 0, es la salida. La **línea roja** muestra el momento en el que estás.",
  "Arrastra la línea roja hasta el momento que quieras, por ejemplo 1 segundo.",
  "**Arrastra el objeto** en la vista previa: se pone una clave sola en la línea roja.",
  "Avanza más la línea roja y vuelve a mover el objeto: ya tienes otra clave. El camino se dibuja en la vista previa.",
  "Toca **{N:▶ Lire}** para verlo.",
  "Escribe un nombre, toca **{N:Enregistrer}** y luego **{N:Poser dans la scène}**: el objeto hará este movimiento cuando empiece el juego.",
 ]),
 ('img', 'animation_5.jpg', "El camino del pingüino, en la escena real. Los círculos de la línea de tiempo son las claves"),
 ('p', "Para cambiar una clave, toca su círculo. Puedes arrastrarlo para adelantarla o retrasarla, o usar los ajustes de la derecha:"),
 ('ul', [
  "**{N:Rotation}**: el objeto se inclina o da una vuelta completa.",
  "**{N:Taille}**: crece o se encoge. Al principio, siempre tiene el mismo tamaño que en la escena.",
  "**{N:Transparence}**: se borra o aparece poco a poco.",
  "**{N:Départ en douceur}**: arranca despacio en vez de salir de golpe.",
  "**{N:Retourner l'image}**: mira hacia el otro lado a partir de esta clave. Práctico para dar media vuelta.",
  "**{N:Enlever la clé}**: la clave desaparece. La primera se queda siempre.",
 ]),
 ('tip', "Si la pantalla es pequeña, **desliza el menú de la derecha hacia arriba**: el botón **{N:Changer l'objet...}** está abajo del todo. Y **{N:Voir la scène} : {N:non}** oculta el decorado cuando te molesta."),
 ('p', "A la izquierda, **{N:En boucle}** repite el movimiento sin fin, **{N:Durée}** ajusta cuánto dura y **↶** vuelve atrás si te has equivocado. **↷** rehace lo que se deshizo (a partir de la versión de prueba 259)."),

 ('h2', "5. Andar mientras avanza: los bloques de imágenes", 'blocs'),
 ('p', "Un personaje que se desliza sin mover las patas queda raro. Por eso añades su animación **dentro** del movimiento:"),
 ('ol', [
  "Pon la línea roja donde empieza a andar.",
  "Toca **{N:+ Images}** y elige una animación, por ejemplo “walk”. Se coloca un bloque debajo de la línea de tiempo.",
  "Arrastra el bloque para moverlo. Tira de sus bordes para alargarlo: la animación se repite mientras dura el bloque.",
  "Añade otros bloques a continuación: andar, saltar, andar…",
 ]),
 ('p', "Toca un bloque para ajustar su **{N:Vitesse}**, su **{N:Durée}** o para usar **{N:Changer l'animation...}**. Entre dos bloques, el personaje vuelve a su animación normal."),
 ('tip', "El proyecto **Prueba de animación**, en la página de inicio de YopNext, pestaña **{N:Exemples}**, muestra todo esto: un pingüino anda, salta, se da la vuelta y regresa. Abre su movimiento “promenade” con **{N:Modifier une animation...}** para ver cómo está hecho."),

 ('h2', "6. Lanzar una animación con un nodo", 'noeuds'),
 ('p', "Un movimiento puesto en la escena arranca solo al principio del juego. Para lanzarlo **en un momento preciso**, usa nodos:"),
 ('ul', [
  "**{N:Jouer l'animation nommée}**: escribe el nombre de tu animación o de tu movimiento. Puedes elegir que se reproduzca **{N:Une fois}** o **{N:En boucle}**.",
  "**{N:Jouer le mouvement}** y **{N:Arrêter le mouvement}**: para los movimientos del paso 4.",
 ]),
 ('p', "Ejemplo: una estrella gira cuando la tocas."),
 ('ol', [
  "Con la herramienta, haz un movimiento llamado “spin”: la estrella sube un poco, crece y da una vuelta. Pon **{N:En boucle}** en “{N:non}” y toca **{N:Enregistrer}**, sin ponerlo en la escena.",
  "Abre los nodos y añade el evento **{N:Au clic sur un objet}**, ajustado a la estrella.",
  "Conéctalo al nodo **{N:Jouer l'animation nommée}**, ajustado a la estrella, con el nombre “spin”.",
  "Inicia el juego y toca la estrella.",
 ]),
 ('att', "Si el objeto tiene una animación **y** un movimiento con el mismo nombre, el nodo reproduce la animación. Ponles nombres diferentes."),

 ('h2', "¿Dónde están mis animaciones?", 'ou'),
 ('p', "En la ventana **{N:Assets}**, carpeta **{N:Animations}**. Cada animación ocupa ahí **una sola línea**, aunque tenga veinte imágenes. Tócala y luego toca **{N:Modifier}**: la herramienta se abre directamente en ella."),

 ('h2', "Algunos consejos", 'conseils'),
 ('ul', [
  "**Con pocas claves queda más bonito.** Dos o tres claves suelen dar un movimiento más suave que diez.",
  "**Para un bucle sin saltos**, la última clave debe parecerse a la primera.",
  "**Todas tus imágenes deben tener el mismo tamaño**; si no, el personaje tiembla. Una hoja cortada por YopNext nunca tiene este problema.",
  "**Para un enemigo que va y viene**, no necesitas claves: basta con la forma de moverse **{N:Patrouille}**.",
 ]),
]
