"""Guide des scripts (YopD), espagnol (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Los scripts en YopD"
SOUS_TITRE = "Guía · para llegar más lejos que con los nodos"
DESCRIPTION = "Escribir pequeños scripts en YopD: crear un script, lanzarlo desde un nodo, variables, objetos, joystick, cámara, y convertir un script en un nodo."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopD, a partir de la versión de prueba 202. Los scripts son opcionales: todo YopD se puede usar sin escribir ni una línea."
TABLE = ("Lo que escribes", "Lo que hace")
PIED = "YopD · guía de los scripts"
BLOCS = [
 ('h2', "¿Qué es un script?", 'quoi'),
 ('p', "Un script es un texto corto que da órdenes a YopD, línea tras línea. Hace el mismo trabajo que los nodos, pero en unas pocas líneas en vez de muchas tarjetas. Las órdenes se escriben **en inglés**, tal cual, en todos los idiomas."),
 ('p', "Los scripts y los nodos trabajan **juntos**: un nodo lanza un script, el script lee y cambia las mismas variables que los nodos, y un script puede incluso convertirse en un nodo que cualquiera puede poner sin ver el texto."),
 ('tip', "No hace falta aprenderlo todo: en YopD, {N:Outils} → {N:Aide} → {N:Scripts (aide)...} muestra la lista de todas las órdenes, con una explicación corta de cada una."),

 ('h2', "1. Crear tu primer script", 'creer'),
 ('ol', [
  "Toca {N:Outils} → {N:Scripts...}: la ventana {N:Assets} se abre en la carpeta **{N:Scripts}**.",
  "Toca **{N:Créer}**: aparece un script de ejemplo en la lista.",
  "Toca **{N:Modifier}**: se abre la ventana de escritura, con el teclado. Encima del teclado, una fila ofrece los signos útiles ( ) \" = + − …",
  "Borra el ejemplo, escribe la línea de abajo y toca **{N:Enregistrer}**.",
 ]),
 ('code', 'premier'),
 ('p', "Cuando tocas un script en la lista, YopD lo vuelve a leer: responde «Script bien escrito», o te muestra el error y el número de su línea."),
 ('h2', "Escribir en vertical, en un móvil", 'debout'),
 ('p', "La ventana de escritura tiene 3 teclas arriba: **↶** deshace lo último que escribiste, **↷** lo rehace, y **↻** gira la pantalla para escribir **en vertical** (a partir de la versión de prueba 219). En vertical, la pantalla es más alta: ves más líneas y el teclado estorba menos, así que es mucho más cómodo en un móvil. Al cerrar la ventana, la pantalla vuelve sola a la posición horizontal."),
 ('video', 'uVZj8gs9XNE', "El vídeo: la tecla ↻ para escribir un script en vertical"),
 ('img', 'scripts_ecrire_couche.jpg', "La ventana de escritura en horizontal, con ↶ ↷ ↻ arriba (captura en francés)"),
 ('img', 'scripts_ecrire_debout.jpg', "El mismo script después de ↻: la pantalla está en vertical"),
 ('tip', "Con **{N:Fermer}** nunca pierdes nada por error: si el texto ha cambiado, YopD pregunta «{N:Fermer sans enregistrer ?}» antes de cerrar."),

 ('h2', "2. Lanzarlo desde un nodo", 'lancer'),
 ('ol', [
  "Abre la página **{N:Nœuds}**.",
  "Pon el nodo **{N:Au démarrage}**, luego el nodo **{N:Lancer un script}** (familia {N:Jeu et scènes}), y únelos.",
  "En la tarjeta, el **primer menú** elige un objeto y el **segundo** elige el script.",
  "Inicia el juego: aparece el aviso «Hello!» (¡Hola!).",
 ]),
 ('tip', "El objeto elegido en el primer menú se llama **`self`** en el script. Es «el objeto con el que trabaja el script»."),

 ('h2', "3. Las variables", 'variables'),
 ('p', "Una variable del juego o de la escena se escribe **por su nombre**, como en los nodos. Si el script la cambia, los textos como «Puntos: {score}» y los nodos lo ven enseguida. La palabra `local` crea una variable que solo existe en el script."),
 ('code', 'variables'),
 ('p', "Si el nombre tiene un espacio o una tilde, usa `get(\"my name\")` y `set(\"my name\", 5)`."),

 ('h2', "4. Los objetos", 'objets'),
 ('p', "`self` es el objeto del nodo. `object(\"Door\")` encuentra un objeto por su nombre, y `objects(\"enemy\")` da todos los objetos que llevan esa etiqueta. Después de un punto, lees o cambias lo que quieras: posición, ángulo, tamaño, visible, texto…"),
 ('code', 'objets'),
 ('p', "Las posiciones y los tamaños están en **metros**, como en los nodos (100 píxeles de imagen = 1 metro)."),

 ('h2', "5. Un script corto, o un script que dura", 'dure'),
 ('p', "Un script normal hace su trabajo **de una vez** y se acaba. Para hacer algo **en cada fotograma** (girar, avanzar, vigilar), se escribe una función llamada `update`. YopD la llama sin parar; `dt` es el tiempo que ha pasado desde el fotograma anterior."),
 ('code', 'update'),
 ('p', "Un script que dura se detiene con el nodo **{N:Arrêter un script}**, con la orden `stop()` escrita en el script, cuando se destruye su objeto o cuando se cambia de escena."),

 ('h2', "6. Esperar", 'attendre'),
 ('p', "`wait(1)` duerme el script durante 1 segundo. El juego, en cambio, continúa. Después el script sigue en la línea siguiente: es útil para una cuenta atrás o una pequeña puesta en escena."),
 ('code', 'wait'),
 ('att', "`wait` no funciona dentro de `update`, ni en un nodo verde: YopD te lo dice con un aviso."),

 ('h2', "7. El joystick, el dedo y los botones", 'manette'),
 ('p', "Un script lee el joystick con `joystick_x` y `joystick_y` (de −1 a 1), el dedo con `touch_x`, `touch_y` y `touching`, y el aparato inclinado con `tilt_x` y `tilt_y`. `button(\"jump\")` dice si se mantiene pulsado un botón del juego: `\"left\"`, `\"right\"`, `\"jump\"` o `\"action\"`."),
 ('code', 'manette'),
 ('tip', "El joystick y los botones aparecen solos en la pantalla en cuanto un script los usa."),

 ('p', "A partir de la versión de prueba 219, un script también sabe **qué objeto está bajo el dedo**: `self.touched` dice si el dedo está en el objeto, `touched_object` da el objeto tocado (o `nil` si no hay ninguno) y `object_at(x, y)` da el objeto que se encuentra en un sitio. Las mismas palabras funcionan en las fórmulas, y existen los nodos **{N:Si le doigt est sur l'objet}** y **{N:Objet sous le doigt}**. A partir de la versión de prueba 220, un script lanzado sobre un objeto también puede tener una función `on_tap()`: se ejecuta una vez, en el momento en que el dedo se posa en ese objeto."),
 ('code', 'doigt'),

 ('h2', "8. La cámara, saltar, empujar", 'camera'),
 ('p', "`camera(self)` hace que la cámara siga al objeto, `camera(0, 0)` la coloca en un sitio y `camera()` la deja fija. `zoom` y `shake` ajustan el zoom y hacen temblar la pantalla. `self:jump(2)` hace saltar al objeto y `self:push(90, 5)` lo empuja (ángulo, fuerza): hacen exactamente lo mismo que los nodos del mismo nombre."),
 ('code', 'camera'),

 ('h2', "9. Un script se convierte en un nodo", 'noeud'),
 ('p', "Si un script empieza por un **encabezado**, aparece solo en el menú «+» de los nodos, en turquesa. Así un principiante puede ponerlo como cualquier otro nodo, sin ver nunca el texto."),
 ('code', 'noeud'),
 ('ul', [
  "`-- node: Heal hero`: el nombre del nodo.",
  "`-- input: amount = 10`: un **campo** en la tarjeta, con su valor inicial. En el script es una variable con ese nombre. Cuatro campos como máximo (dos antes de la versión de prueba 220).",
  "`-- outputs: healed, already_full`: dos **salidas** con nombre. El script elige con `return \"healed\"`. Dos salidas como máximo, además de «{N:ensuite}».",
 ]),
 ('tip', "Los nombres los eliges tú, en cualquier idioma: solo las órdenes (`return`, `wait`, `show`…) se quedan como están. Usa el mismo nombre en todas partes; lo más fácil es sin espacios ni acentos."),
 ('p', "Un script también puede **dar un valor** a un nodo verde. Pon el nodo verde **{N:Valeur d'un script}** y elige el script: su valor es lo que el script devuelve con `return`."),
 ('code', 'vert'),
 ('att', "El nodo verde **vuelve a leer el script desde el principio** cada vez que se le pide su valor, de una sola vez: ahí no se llama a `update` y las variables `local` vuelven a empezar de cero. Tampoco ve las variables de un script lanzado con {N:Lancer un script}: cada lanzamiento tiene las suyas. Para dar a los nodos un valor calculado en `update`, guárdalo en una variable del juego o de la escena (creada en la ventana {N:Variables}): los nodos la leen directamente."),
 ('code', 'partager'),

 ('h2', "10. Cuando no funciona", 'erreurs'),
 ('ul', [
  "Un error al escribir nunca rompe el juego: un aviso dice **qué script**, **qué línea** y por qué, y el juego continúa.",
  "Si un script no termina nunca, YopD lo detiene por sí solo.",
  "`print(n)` escribe un valor en el registro de la ventana {N:Variables}, durante el juego: es útil para entender lo que pasa.",
  "Un script no puede tocar los archivos ni el teléfono: solo manda en el juego.",
 ]),

 ('h2', "11. Un ejemplo completo", 'exemple'),
 ('p', "En la página de inicio de YopD, pestaña **{N:Exemples}**, abre **Lluvia de flores (scripts)**: un pequeño juego entero hecho con 3 nodos y 2 scripts explicados línea por línea. Abre la carpeta {N:Scripts} de los {N:Assets} para leerlos y luego cambia un número para ver qué pasa."),

 ('h2', "Todas las órdenes", 'ordres'),
 ('ordres',),
]
ORDRES = {
 'bases': "Lo básico", 'jeu': "El juego", 'objets': "Los objetos", 'camera': "La cámara",
 'o_note': "Una nota para ti: YopD no la lee", 'o_local': "Una variable solo del script", 'o_var': "Una variable del juego o de la escena",
 'o_get': "Lo mismo, por su nombre (espacios, tildes)", 'o_if': "Si… si no", 'o_for': "Repetir 10 veces", 'o_tap': "Al tocar el objeto (versión de prueba 220)", 'o_update': "En cada fotograma",
 'o_wait': "Esperar 1,5 segundos y seguir", 'o_stop': "Detener este script", 'o_random': "Un número al azar del 1 al 6",
 'o_time': "Los segundos de juego", 'o_calc': "Una fórmula de YopD", 'o_joy': "El joystick, de −1 a 1", 'o_touch': "Dónde está el dedo; ¿está tocando?", 'o_touched_object': "El objeto bajo el dedo; el objeto en ese sitio (versión de prueba 219)",
 'o_tilt': "El aparato inclinado", 'o_button': "¿Está pulsado este botón del juego?",
 'o_message': "Un aviso durante 2 segundos", 'o_show': "Un texto grande; borrarlo", 'o_print': "Escribir en el registro",
 'o_sound': "Reproducir un sonido (su nombre, o del 1 al 4)", 'o_music': "Reproducir una música; pararla", 'o_scene': "Ir a una escena",
 'o_call': "Lanzar el evento «{N:Quand on appelle}»", 'o_run': "Lanzar uno de «Mis nodos»",
 'o_self': "El objeto elegido en el nodo", 'o_other': "El otro objeto, tras un contacto", 'o_object': "Un objeto por su nombre",
 'o_objects': "Todos los objetos con una etiqueta; todos los objetos", 'o_create': "Una copia del objeto", 'o_pos': "Su posición",
 'o_taille': "Su ancho, su alto", 'o_size': "Su escala (1 = normal), su ángulo", 'o_opacity': "Su opacidad (de 0 a 100); visible o no",
 'o_text': "Su texto, su etiqueta, su nombre", 'o_life': "Su vida; una variable del objeto", 'o_speed': "Su velocidad",
 'o_touches': "¿Se tocan estos dos objetos?", 'o_touched': "¿Está el dedo encima? (versión de prueba 219)", 'o_push': "Empujar (ángulo, fuerza); saltar", 'o_destroy': "Destruirlo; ¿existe todavía?",
 'o_camera': "La cámara sigue al objeto; se coloca; se queda fija", 'o_camxy': "Dónde está la cámara", 'o_zoom': "Zoom; temblor (segundos)",
}
