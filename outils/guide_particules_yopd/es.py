"""Guide "Create your own particle effects" for YopNext, in Spanish."""
TITRE = "Crea tus propios efectos de partículas"
MENU = "Efectos de partículas"
SOUS_TITRE = "Guía · fuego, nieve, chispas, magia… en 2D y en 3D"
DESCRIPTION = "Con la herramienta Partículas de YopNext haces tus propios efectos sin escribir nada: partes de un modelo (fuego, humo, nieve, explosión…), lo ajustas con barras deslizantes mientras ves el resultado en directo y luego lo colocas en la escena o lo lanzas con un nodo. En 2D y en 3D."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 247 (la herramienta existe desde la versión de prueba 235, la 3D desde la versión de prueba 243). Las capturas están en francés."
PIED = "YopNext · crea tus propios efectos de partículas"
BLOCS = [
 ('h2', "¿Qué son las partículas?", 'quoi'),
 ('p', "Un efecto de partículas es **una imagen pequeña repetida decenas de veces**, que se mueve, crece, cambia de color y luego desaparece. Con una imagen de llama que sube, tienes un fuego. Con un copo que cae, nieve. Con una estrella que sale volando en todas las direcciones, un estallido de magia."),
 ('p', "En YopNext haces tus efectos en una herramienta aparte, **sin escribir nada**: mueves barras deslizantes y ves el resultado al instante."),

 ('h2', "1. Abrir la herramienta", 'ouvrir'),
 ('ol', [
  "Abre un proyecto y toca **{N:Outils}** en la barra de arriba.",
  "Toca **{N:Particules...}**: se abre la ventana **{N:Particules}**.",
 ]),
 ('img', 'particules_1.jpg', "La ventana {N:Particules}: los modelos a la izquierda, la vista previa en el centro, los ajustes a la derecha"),
 ('ul', [
  "**A la izquierda**, los **{N:Modèles}** y, debajo, **{N:Mes effets}** (los que ya has guardado).",
  "**En el centro**, la **{N:Aperçu en direct}**: tu efecto vive delante de ti.",
  "**A la derecha**, los ajustes, en dos páginas: **{N:Mouvement}** y **{N:Apparence}**.",
 ]),
 ('tip', "En un teléfono en vertical, las mismas partes están una debajo de otra: la vista previa arriba, los modelos y los ajustes debajo."),

 ('h2', "2. Partir de un modelo", 'modeles'),
 ('p', "Hay **12 modelos**. Cada botón muestra su efecto **en miniatura y en movimiento**: ves lo que eliges antes de tocar."),
 ('ul', [
  "Efectos **que duran**: {N:Feu}, {N:Fumée}, {N:Étincelles}, {N:Magie}, {N:Neige}, {N:Bulles}, {N:Pluie}, {N:Cœurs}.",
  "Efectos **de una sola ráfaga**: {N:Explosion}, {N:Confettis}, {N:Poussière}, {N:Étoiles}.",
 ]),
 ('p', "Toca un modelo: la vista previa lo muestra enseguida. Puedes dejarlo tal cual o cambiarlo por completo."),

 ('h2', "3. Ajustar el movimiento", 'mouvement'),
 ('p', "En la página **{N:Mouvement}**, cada línea tiene una barra deslizante y dos botones, **–** y **+**, para ajustar con precisión:"),
 ('ul', [
  "**{N:Quantité}**: pocas o muchas partículas.",
  "**{N:Vitesse}**: salen despacio o muy rápido.",
  "**{N:Direction}**: hacia arriba, hacia abajo, a la izquierda, a la derecha…",
  "**{N:Étalement}**: un chorro estrecho, un abanico o todas las direcciones (360°).",
  "**{N:Durée de vie}**: cuánto tiempo se ve una partícula.",
  "**{N:Poids}**: las partículas caen (como las chispas) o suben (como el humo).",
  "**{N:Zone de départ}**: nacen todas en el mismo punto o en una zona ancha (para una lluvia en toda la pantalla, por ejemplo).",
 ]),
 ('tip', "Debajo de la vista previa: **{N:Sans arrêt}** muestra un efecto que dura, **{N:Une salve}** muestra una sola ráfaga, **{N:Rejouer}** lo vuelve a lanzar y **{N:Fond}** cambia el fondo para ver bien un efecto claro o uno oscuro."),

 ('h2', "4. Ajustar el aspecto", 'apparence'),
 ('img', 'particules_2.jpg', "La página {N:Apparence}: la imagen, los tamaños, la opacidad, los colores"),
 ('ul', [
  "**{N:Choisir une image...}**: la imagen que se repite (mira el paso siguiente).",
  "**{N:Taille au départ}** y **{N:Taille à la fin}**: una llama nace grande y termina pequeña; el humo hace lo contrario.",
  "**{N:Opacité}**: partículas que se ven bien o casi transparentes.",
  "**{N:Couleur au départ}** y **{N:Couleur à la fin}**: cada partícula pasa de uno a otro durante su vida (amarillo y luego rojo para un fuego).",
  "**{N:Lumineux}**: las partículas se suman y brillan, ideal para el fuego y la magia. Desactívalo para el humo o el polvo.",
  "**{N:Tourne}**: cada partícula gira sobre sí misma.",
  "**{N:Couleurs au hasard}**: cada partícula toma un color distinto, como el confeti.",
 ]),

 ('h2', "5. Elegir la imagen de las partículas", 'image'),
 ('p', "Toca **{N:Choisir une image...}**. Un menú, arriba del todo, dice de dónde vienen las imágenes que se muestran:"),
 ('ul', [
  "**{N:Images fournies avec YopNext (libres de droits)}**: unas formas sencillas y 34 imágenes que ya están en YopNext.",
  "**Un tema de un módulo instalado**: por ejemplo el módulo **Partículas** (50 imágenes: hojas, copos, gotas, estrellas, destellos de luz, corazones, notas…), ordenadas en cuatro temas.",
  "**{N:Plus d'images (Modules)...}**: te lleva a la pestaña **{N:Modules}** de la página de inicio para instalar más. Guarda antes tu efecto.",
 ]),
 ('img', 'particules_3.jpg', "Elegir la imagen: aquí, el tema «Luz» del módulo Partículas"),
 ('p', "Abajo del todo, **{N:Mes images}** ofrece las imágenes de tu proyecto, e **{N:Importer...}** va a buscar una en tu dispositivo."),
 ('tip', "Las imágenes blancas son las más prácticas: toman exactamente el color que eliges. Una imagen que ya tiene color conserva sus colores, mezclados con los del efecto."),
 ('p', "La imagen elegida se **copia dentro de tu efecto**: después puedes borrar el módulo o la imagen del proyecto, y el efecto sigue funcionando."),

 ('h2', "6. Guardar y colocar en la escena", 'enregistrer'),
 ('ol', [
  "Escribe un nombre en la casilla de arriba a la izquierda (por ejemplo «Hoguera»).",
  "Toca **{N:Enregistrer}**: el efecto aparece en **{N:Mes effets}**.",
  "Toca **{N:Poser dans la scène}**: se añade a la escena un objeto **{N:Particules}** que lleva tu efecto. Muévelo adonde quieras.",
 ]),
 ('p', "**{N:Nouveau}** vuelve a empezar con un efecto nuevo; **{N:Supprimer}** quita de la lista el efecto elegido (hay que tocar dos veces, para evitar accidentes)."),
 ('p', "Más tarde, para cambiar un efecto que ya está colocado: toca el objeto en la escena y, en el Inspector, la línea **{N:Effet}** te deja elegir otro y **{N:Régler cet effet...}** vuelve a abrir la herramienta con él. Después de **{N:Enregistrer}**, el objeto de la escena toma los nuevos ajustes."),

 ('h2', "7. Lanzar un efecto con los nodos", 'noeuds'),
 ('p', "Un objeto colocado en la escena muestra su efecto todo el tiempo. Para un efecto que ocurre **en un momento preciso**, usa dos nodos. Tus efectos aparecen en su lista, junto a los de YopNext."),
 ('ul', [
  "**{N:Particules}**: enciende un efecto que dura sobre un objeto (una antorcha que se prende, el motor de un cohete).",
  "**{N:Salve de particules}**: lanza una sola ráfaga en el lugar del objeto (una explosión, estrellas al recoger una moneda).",
 ]),
 ('p', "Ejemplo: estrellas cuando el héroe recoge una moneda."),
 ('ol', [
  "En la herramienta, elige el modelo {N:Étoiles}, ajústalo, ponle un nombre y toca **{N:Enregistrer}**.",
  "Abre los nodos de la moneda.",
  "Después del evento que se activa cuando el héroe toca la moneda, añade el nodo **{N:Salve de particules}**.",
  "En los ajustes del nodo, elige tu efecto en la lista.",
 ]),
 ('tip', "Un efecto de una sola ráfaga ({N:Explosion}, {N:Confettis}, {N:Poussière}, {N:Étoiles}) va con **{N:Salve de particules}**. Un efecto que dura ({N:Feu}, {N:Neige}, {N:Pluie}…) va con el objeto o con el nodo **{N:Particules}**."),

 ('h2', "8. ¿Y en 3D?", 'trois-d'),
 ('p', "Es **la misma herramienta**. Cuando tu escena está en 3D, la vista previa está en 3D: desliza el dedo sobre ella para **girar alrededor del efecto**."),
 ('img', 'particules_4.jpg', "La misma herramienta en una escena 3D: giras alrededor del efecto con el dedo"),
 ('p', "En la página **{N:Mouvement}** se añaden dos ajustes:"),
 ('ul', [
  "**{N:Avant / arrière}**: las partículas salen también hacia delante o hacia atrás, ya no solo hacia los lados y hacia arriba.",
  "La forma de la zona de salida: **{N:Zone de départ : un disque au sol}** (para lluvia o nieve que cae sobre un terreno) o **{N:Zone de départ : une boule}** (para una explosión).",
 ]),
 ('p', "Un efecto guardado funciona **en los dos mundos**: puedes colocarlo tanto en una escena 2D como en una escena 3D."),

 ('h2', "Algunos consejos", 'conseils'),
 ('ul', [
  "**Que sea ligero.** En un teléfono pequeño, demasiadas partículas a la vez frenan el juego. Baja primero la **{N:Quantité}** y luego la **{N:Durée de vie}**: muchas veces no se nota la diferencia.",
  "**Un buen fuego**: {N:Lumineux} activado, amarillo al principio, rojo al final, grande al principio, pequeño al final.",
  "**Un buen humo**: {N:Lumineux} desactivado, gris, pequeño al principio, grande al final, poca opacidad.",
  "**Lluvia y nieve**: una {N:Zone de départ} grande, una dirección hacia abajo, y coloca el efecto por encima de la pantalla.",
  "**↶** y **↷** deshacen o rehacen, tantas veces como haga falta (a partir de la versión de prueba 259).",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Tus efectos también pueden adornar una historia: lee [El modo Novel](guide:novel). Y para dar vida a un personaje, [Retrato animado](guide:portrait)."),
]
