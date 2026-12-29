"""Guide « Choisir la langue de YopNext » (YopNext), espagnol (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Elegir el idioma de YopNext"
MENU = "Elegir el idioma"
SOUS_TITRE = "Guía · 13 idiomas, con capturas"
DESCRIPTION = "YopNext habla 13 idiomas: francés, inglés, español, alemán, italiano, portugués, ruso, indonesio, turco, árabe, persa, chino y japonés. Aquí verás cómo elegir tu idioma la primera vez que lo abres y cómo cambiarlo después."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 228 (13 idiomas; 9 desde la versión de prueba 216)."
PIED = "YopNext · elegir el idioma"
BLOCS = [
 ('h2', "Los 13 idiomas de YopNext", 'langues'),
 ('p', "Todo YopNext (los botones, los menús, los nodos, los mensajes) existe en **13 idiomas**:"),
 ('ul', [
  "**Français** (francés)",
  "**English** (inglés)",
  "**Español**",
  "**Deutsch** (alemán)",
  "**Italiano** (italiano)",
  "**Português** (portugués)",
  "**Русский** (ruso)",
  "**Bahasa Indonesia** (indonesio)",
  "**Türkçe** (turco)",
  "**العربية** (árabe)",
  "**فارسی** (persa)",
  "**中文** (chino)",
  "**日本語** (japonés)",
 ]),
 ('tip', "El árabe y el persa se escriben de derecha a izquierda: los textos se alinean a la derecha, pero los botones siguen en el mismo sitio que en los demás idiomas."),

 ('h2', "1. La primera vez que lo abres", 'premier'),
 ('p', "La primera vez de todas, YopNext abre la ventana **Language / Langue**. Cada idioma aparece escrito **en su propia lengua**: así reconoces el tuyo sin saber francés."),
 ('ol', [
  "Toca tu idioma.",
  "Eso es todo: la ventana se cierra y YopNext se muestra en ese idioma.",
 ]),
 ('img', 'langue_2.jpg', "La ventana Language / Langue: el idioma en azul es el que se está usando"),

 ('h2', "2. Cambiar de idioma más tarde", 'changer'),
 ('p', "Puedes cambiar de idioma cuando quieras, desde la página de inicio de YopNext (la que muestra **{N:Mes projets}**):"),
 ('ol', [
  "Toca la **rueda dentada ⚙**, arriba a la derecha: se abre la ventana **{N:Réglages}**.",
  "En la línea **{N:Langue}**, toca el botón que lleva el nombre del idioma actual (por ejemplo, «Español ›»).",
  "Toca el nuevo idioma: YopNext cambia al momento, sin reiniciar.",
 ]),
 ('img', 'reglages/{langue}.png', "La ventana {N:Réglages}: la línea {N:Langue} está arriba del todo"),
 ('p', "Con un proyecto abierto, también puedes llegar por el menú **{N:Outils}**: toca la línea que empieza por «Idioma del editor»."),
 ('tip', "¿Has elegido un idioma que no sabes leer? Busca la rueda dentada ⚙ arriba a la derecha de la página de inicio y toca el **primer botón** de la ventanita: vuelve a salir la lista de idiomas."),

 ('h2', "Lo que cambia el idioma (y lo que no)", 'effet'),
 ('ul', [
  "**Cambia**: todos los textos de YopNext, incluidos los nombres de los nodos.",
  "**No cambia** tus proyectos: los nombres de tus objetos y escenas y los textos de tu juego se quedan como los escribiste.",
  "Un proyecto hecho en un idioma se abre sin problema en otro: no se pierde nada.",
 ]),
 ('att', "Las traducciones son recientes y todavía no las han revisado hablantes nativos. ¿Una frase rara o una palabra cortada? Cuéntanoslo en el Discord de Yop2D (botón **Discord** de {N:Réglages}) y lo corregiremos."),

 ('h2', "En la misma ventana", 'reglages'),
 ('ul', [
  "**{N:Taille}**: **{N:Petite}**, **{N:Normale}**, **{N:Grande}** o **{N:Très grande}**, para ajustar el tamaño de los textos y los botones de YopNext. **{N:Petite}** deja más espacio para tu juego: está pensado para PC.",
  "**{N:Statistiques anonymes}**: desmárcalo si no quieres enviarlas.",
  "**{N:Guides}**: abre las páginas de ayuda de YopNext (existen en los 13 idiomas).",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "¿Te apetece contar una historia? Lee [El modo Novel](guide:novel): una historia también se puede escribir en varios idiomas."),
]
