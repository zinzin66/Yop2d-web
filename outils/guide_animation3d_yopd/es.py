"""Guide « Animer un modèle 3D » (YopNext), langue : es. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Animar un modelo 3D en YopNext"
MENU = "Animación 3D"
SOUS_TITRE = "Guía · con capturas de pantalla"
DESCRIPTION = "Abrir un cofre, hacer saludar a un robot, mover los brazos de un personaje: la herramienta Animación 3D de YopNext anima un modelo 3D con el dedo, sin instalar nada más."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 267. Las capturas están en francés."
PIED = "YopNext · Animación 3D"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "Un modelo 3D suele llegar inmóvil. Con la herramienta **{N:Animation 3D}** le das movimiento directamente en YopNext. Hay 3 formas de hacerlo:"),
 ('ul', [
  "**{N:Pièces}**: mover una parte del modelo, como la tapa de un cofre, una puerta o una rueda.",
  "**{N:Squelette}**: doblar los brazos, las piernas o la cabeza de un personaje que ya tiene huesos.",
  "**{N:Prêter une animation}**: copiar el movimiento de un personaje a otro.",
 ]),

 ('h2', "Abrir la herramienta", 'ouvrir'),
 ('ol', [
  "Toca **{N:Outils}** en la parte superior de la pantalla y luego **{N:Animation 3D...}**.",
  "En la ventana **{N:Choisir un modèle}**, toca la imagen del modelo que quieres animar.",
  "Elige la pestaña **{N:Pièces}** o **{N:Squelette}**.",
 ]),
 ('img', 'menus/{langue}/outils.png', "{N:Animation 3D...} está en el menú {N:Outils}"),
 ('img', 'anim3d_2.jpg', "Todos los modelos 3D del proyecto, con su imagen"),
 ('tip', "¿La lista está vacía? Importa primero un modelo en los Assets. Los formatos aceptados están en [Lo esencial](guide:essentiel)."),

 ('h2', "La pantalla de la herramienta", 'ecran'),
 ('img', 'anim3d_3.jpg', "A la izquierda las piezas, en el centro el modelo, a la derecha los ajustes, abajo el tiempo"),
 ('ul', [
  "**A la izquierda**: la lista de piezas o de huesos. También puedes tocar la pieza en el modelo. Una bola amarilla muestra la elegida.",
  "**En el centro**: desliza el dedo para girar alrededor del modelo.",
  "**A la derecha**: los controles de la pieza. La página **{N:Tourner}** la inclina o la gira; la página **{N:Déplacer, taille}** la mueve, la agranda o la encoge.",
  "**Abajo**: los fotogramas clave. Un fotograma clave es una pose en un momento preciso. YopNext calcula solo el movimiento entre dos poses.",
 ]),

 ('h2', "Ejemplo: un cofre que se abre", 'coffre'),
 ('ol', [
  "Abre el modelo del cofre y toca **{N:Nouvelle}**: tienes 3 fotogramas clave, en 0, 0,5 y 1 segundo.",
  "Toca el último (1) y luego **{N:− Image clé}**. Quedan 2: cerrado y abierto.",
  "Toca el fotograma clave 0,5 y luego la tapa en la lista de la izquierda.",
  "Desliza el control **{N:Pencher en avant / en arrière}** hasta que la tapa esté abierta.",
  "Desmarca **{N:En boucle}**: el cofre se abrirá una vez y se quedará abierto.",
  "Toca **{N:Lecture}** para verlo y luego **{N:Enregistrer}**.",
 ]),
 ('img', 'anim3d_5.jpg', "La tapa está inclinada hacia atrás en el 2.º fotograma clave y {N:En boucle} está desmarcado"),
 ('tip', "Para ver el resultado enseguida, abre el proyecto en línea «Prueba de animación 3D» (página **{N:Exemples}**): toca el cofre y se abre. El robot te saluda."),

 ('h2', "Ajustar el tiempo", 'temps'),
 ('ul', [
  "Cada fotograma clave muestra su momento, en segundos. **Deslízalo** para ir más rápido o más lento. El primero se queda en 0.",
  "Desliza el **último** hacia la derecha para alargar la animación.",
  "**{N:+ Image clé}** añade una pose, **{N:− Image clé}** quita la elegida.",
  "La línea amarilla muestra por dónde va la reproducción.",
  "¿Un error? Las flechas **↶** y **↷** deshacen y rehacen.",
 ]),

 ('h2', "Mover un personaje con su esqueleto", 'squelette'),
 ('img', 'anim3d_4.jpg', "En {N:Squelette}, la lista muestra los huesos del personaje"),
 ('ol', [
  "En la pestaña **{N:Squelette}**, elige un fotograma clave y luego un hueso, por ejemplo la parte alta del brazo.",
  "Ajusta los controles de la derecha. Todo lo que está unido a ese hueso lo sigue: la mano sigue al brazo.",
  "**{N:Copier la pose de l'autre côté}** hace lo mismo con el otro brazo o la otra pierna.",
 ]),

 ('h2', "Prestar una animación", 'preter'),
 ('p', "Prestar es **copiar un movimiento de un personaje a otro**. Por ejemplo, el esqueleto sabe levantar los brazos de alegría y el caballero no sabe hacer nada. Le prestas ese movimiento al caballero: ahora también sabe hacerlo, y el esqueleto no pierde nada. Pruébalo con el proyecto en línea «Prueba de animación 3D»:"),
 ('ol', [
  "En **{N:Animation 3D...}**, toca el **caballero**: es él quien va a aprender.",
  "Toca la pestaña **{N:Prêter une animation}**.",
  "En **{N:Autre modèle}**, elige el **esqueleto**: es él quien ya sabe.",
  "En **{N:Ses animations}**, toca **Cheer** («gritar de alegría»).",
  "Toca **{N:Prêter à ce modèle}** y luego **{N:Lecture}**: el caballero se mueve.",
  "Toca **{N:Enregistrer}** e inicia el juego: también se mueve en el juego.",
 ]),
 ('img', 'anim3d_6.jpg', "A la derecha: el esqueleto está elegido y luego su animación «Cheer»"),
 ('img', 'anim3d_7.jpg', "El caballero hace ahora el gesto del esqueleto"),
 ('att', "Los dos personajes deben tener los **mismos nombres de huesos**. Suele ser así cuando vienen del mismo pack. Una animación prestada se puede renombrar, acortar, alargar o borrar, pero no retocar pose por pose."),

 ('h2', "En el juego", 'jeu'),
 ('p', "Si la animación se llama «idle», «walk», «run» o «jump», el juego la reproduce solo en el momento adecuado. Si es la única animación del modelo, se reproduce desde el principio."),
 ('p', "**Abrir el cofre al tocarlo**: **{N:Au démarrage}** → **{N:Vitesse de l'animation}** a 0, y el cofre espera. Luego **{N:Au clic sur un objet}** → **{N:Vitesse de l'animation}** a 1, y se abre."),
 ('p', "Para lanzar una animación concreta entre varias, usa el nodo **{N:Jouer l'animation nommée}** y escribe su nombre."),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**La pestaña {N:Squelette} está vacía**: este modelo no tiene huesos. La herramienta no los crea: usa **{N:Pièces}**.",
  "**Solo hay una pieza**: el modelo es de un solo bloque; su tapa o su puerta no puede moverse aparte.",
  "**El cofre se cierra sin parar**: desmarca **{N:En boucle}**.",
  "**La animación no se puede prestar**: los huesos de los dos modelos no tienen los mismos nombres.",
  "**Queda apretado en un teléfono**: ponlo en horizontal.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Para animar un personaje en 2D, lee [Animación](guide:animation). Para ajustar un objeto 3D en la escena, lee [Ajustes de un objeto](guide:objet)."),
]
