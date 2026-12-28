"""Guide « Créer un nœud avec un script » (YopD), espagnol (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Crear un nodo con un script"
MENU = "Crear un nodo con un script"
SOUS_TITRE = "Guía · paso a paso, con capturas"
DESCRIPTION = "En YopD, convierte un pequeño script Lua en un nodo: escríbelo, compruébalo, encuéntralo en el menú «+» y únelo a los demás nodos."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopD, a partir de la versión de prueba 199. Las capturas están en francés. En ellas, el nodo se llama «Soigner» (Heal hero)."
PIED = "YopD · crear un nodo con un script"
BLOCS = [
 ('h2', "Lo que vamos a hacer", 'but'),
 ('p', "Escribimos un pequeño script que cura al héroe y luego lo usamos como cualquier otro nodo: el nodo **Heal hero** (curar), con un campo y dos salidas. Una vez escrito, cualquiera puede ponerlo sin ver nunca el script."),
 ('tip', "Antes de empezar: crea una variable del juego llamada `health` (salud), que valga 50 al principio (página {N:Nœuds}, botón {N:Variables} y luego {N:+ Variable}). El script la utiliza."),

 ('h2', "1. Abrir la carpeta de los scripts", 'ouvrir'),
 ('ol', [
  "Toca {N:Outils} y luego {N:Scripts...}.",
 ]),
 ('img', 'menus/{langue}/outils.png', "El menú {N:Outils} abierto en {N:Scripts...}"),
 ('p', "La ventana {N:Assets} se abre en la carpeta {N:Scripts}. Estará vacía mientras no haya ningún script escrito."),
 ('img', 'noeud_script_2.jpg', "La carpeta {N:Scripts}, con la fila de botones arriba"),

 ('h2', "2. Escribir el script", 'ecrire'),
 ('ol', [
  "Toca **{N:Créer}**, escribe el nombre del script y confirma: aparece en la lista. (Antes de la versión de prueba 219, se llama simplemente «Script»).",
  "Toca **{N:Modifier}**: se abre la ventana de escritura, con el teclado.",
  "Bórralo todo y escribe (o pega) el script de abajo.",
  "Toca **{N:Enregistrer}**.",
 ]),
 ('tip', "En la ventana de escritura, las teclas ↶ y ↷ deshacen y rehacen lo último que escribiste, y ↻ gira la pantalla para escribir en vertical (a partir de la versión de prueba 219)."),
 ('code', 'soigner'),
 ('p', "Las tres primeras líneas forman el **encabezado**. Es lo que convierte el script en un nodo:"),
 ('ul', [
  "`-- node: Heal hero`: el nombre del nodo en el menú «+».",
  "`-- input: amount = 10`: un **campo** en la tarjeta, que vale 10 al principio. En el script es la variable `amount` (cantidad).",
  "`-- outputs: healed, already_full`: dos **salidas** con nombre (curado, ya lleno). El script elige por cuál se sigue con `return \"healed\"` o `return \"already_full\"`.",
 ]),
 ('tip', "Los nombres los eliges tú, en cualquier idioma: solo las órdenes (`return`, `wait`, `show`…) se quedan como están. Usa el mismo nombre en todas partes; lo más fácil es sin espacios ni acentos."),

 ('h2', "3. Comprobar", 'verifier'),
 ('p', "Toca el script en la lista. La línea de abajo dice lo que ha entendido YopD: «Nodo «Heal hero» · 1 campo(s) · 2 salida(s) · menú «+» de los nodos». Si hay un error, dice cuál es y en qué línea está."),
 ('img', 'noeud_script_3.jpg', "YopD reconoce el script como un nodo: 1 campo, 2 salidas"),
 ('tip', "El nombre del nodo sale de la línea `-- node:`, no del nombre del archivo. Aun así, puedes darle un nombre claro al archivo con {N:Renommer}."),

 ('h2', "4. Encontrar el nodo", 'trouver'),
 ('ol', [
  "Abre la página **{N:Nœuds}** y toca el botón **+**.",
  "En {N:Chercher :}, escribe «heal». Tu nodo también está en la familia {N:Jeu et scènes}.",
 ]),
 ('img', 'noeud_script_4.jpg', "La búsqueda en YopD en francés («soi»): tu nodo es el verde"),
 ('att', "En la lista, el nodo **verde** es tu script. En la captura en francés, el **azul** se llama igual: es un nodo que ya viene con YopD. Para no confundirte, ponles a tus nodos un nombre que no exista ya en YopD."),
 ('p', "En la tarjeta ya puesta: el primer menú elige el objeto (en el script se llama `self`) y después viene el campo **amount**. A la derecha, tres salidas: **healed**, **already_full** y **{N:ensuite}**."),

 ('img', 'noeud_script/{langue}/carte.png', "Tu tarjeta «Heal hero»: el campo amount y las salidas healed, already_full, {N:ensuite}"),

 ('h2', "5. Unirlo a otros nodos", 'relier'),
 ('ol', [
  "Pon el nodo **{N:Au démarrage}** y únelo a **Heal hero**.",
  "Une la salida **healed** a un nodo **{N:Afficher}** que escriba: «¡Curado! Salud: {health}».",
  "Une la salida **already_full** a otro nodo **{N:Afficher}** que escriba: «Ya estás en plena forma».",
  "Toca **{N:▶  Jouer}**: la salud pasa de 50 a 60, y el mensaje lo dice.",
 ]),
 ('tip', "Cambia el campo **amount** de la tarjeta (por ejemplo, 60): la salud sube hasta 100 como máximo, y la vez siguiente se sigue por la salida **already_full**."),

 ('h2', "6. Campos con menú", 'cases'),
 ('tip', "A partir de la versión de prueba 219."),
 ('p', "Un campo no tiene por qué ser un número que se escribe. Lo que pones después del `=` decide lo que muestra la tarjeta:"),
 ('ul', [
  "`-- input: target = object`: un **menú con los objetos** de la escena. El script recibe el propio objeto: `target.x`, `target.visible = false`… (o `nil` si no se elige nada).",
  "`-- input: active = yes` (o `no`): un menú **Sí / No**. El script recibe `true` o `false`.",
  "`-- input: mode = slow | fast`: una **lista de opciones**. El script recibe el texto elegido.",
  "`-- input: counter = variable`: el **menú de las variables**. El script recibe el nombre de la variable: `get(counter)`, `set(counter, 5)`.",
 ]),
 ('code', 'viser'),
 ('tip', "Un nodo verde conectado al campo siempre tiene prioridad sobre el menú."),

 ('h2', "Las reglas que hay que recordar", 'regles'),
 ('ul', [
  "**4 campos como máximo** (cuatro líneas `-- input:`; 2 antes de la versión de prueba 220). Un campo acepta un número o una fórmula; los dos primeros aceptan también un nodo verde.",
  "**2 salidas como máximo**, además de «{N:ensuite}».",
  "Sin la línea `-- outputs:`, el nodo tiene una sola salida, como una acción normal.",
  "Si el script no devuelve nada (sin `return`), solo se sigue por «{N:ensuite}».",
  "Si cambias el encabezado más tarde, las tarjetas ya puestas se actualizan solas (a partir de la versión de prueba 219; antes hay que eliminar la tarjeta y volver a ponerla).",
  "Si el script usa una variable que no existe (aquí, `health`), un aviso dice qué línea da problemas y el juego continúa.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Un script también puede **dar un valor** sin encabezado de nodo: pon el nodo verde **{N:Valeur d'un script}** y elige el script; su valor es lo que el script devuelve con `return`."),
 ('code', 'vert'),
 ('p', "Todas las órdenes que entiende un script están en la guía [Los scripts en YopD](guide:scripts)."),
]
