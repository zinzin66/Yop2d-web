"""Guide « Créer une musique » (YopNext), en espagnol (mêmes blocs que fr.py)."""
TITRE = "Crear una música para tu juego"
MENU = "Música"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "En YopNext, la herramienta Música crea la música de tu juego sin saber nada de solfeo: colocas bloques ya hechos, eliges entre 34 instrumentos o dejas que YopNext invente una música."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 243. Las capturas están en francés."
PIED = "YopNext · la herramienta Música"
BLOCS = [
 ('h2', "Lo que vamos a hacer", 'but'),
 ('p', "La herramienta **Música** crea la música de tu juego, **sin saber nada de solfeo**. Una música está hecha de **bloques** ya preparados (una melodía, acordes, un bajo, un ritmo) colocados uno al lado del otro, como ladrillos. Cada fila la toca un **instrumento**."),
 ('tip', "¿Tienes prisa? Toca **{N:Inventer...}**, elige un ambiente y luego **{N:Créer le son}**: tu música está lista en tres toques."),

 ('h2', "1. Abrir la herramienta", 'ouvrir'),
 ('p', "En un proyecto abierto, toca **{N:Outils}** y luego **{N:Musique...}**."),
 ('img', 'menus/{langue}/outils.png', "El menú {N:Outils}: {N:Musique...} está en el grupo {N:Effets et sons}"),
 ('p', "También puedes pasar por los **{N:Assets}**: carpeta **{N:Musiques}**, botón **{N:Créer}**. Para retocar una música que ya hiciste, elígela en esa carpeta y toca **{N:Modifier}**."),

 ('h2', "2. La pantalla de la herramienta", 'ecran'),
 ('img', 'musique_2.jpg', "Una música: a la izquierda los instrumentos, a la derecha sus bloques, compás tras compás"),
 ('ul', [
  "**A la izquierda**, los **{N:Instruments}**: una fila por instrumento. **{N:Muet}** lo hace callar, **{N:Seul}** hace callar a todos los demás, el **deslizador verde** ajusta su volumen.",
  "**A la derecha**, la cuadrícula: las columnas numeradas son los **compases** (el tiempo que pasa). Un rectángulo de color es un **bloque**.",
  "**Arriba**: el **nombre** de la música, **{N:▶ Écouter}**, la **{N:Vitesse}**, el número de compases (botones **–** y **+**) y **{N:Boucle}** (la música vuelve a empezar, sin corte).",
  "**↶** y **↷** deshacen o rehacen, tantas veces como haga falta (a partir de la versión de prueba 259).",
 ]),
 ('tip', "Con **dos dedos** sobre la cuadrícula, te mueves y amplías. Un dedo que se desliza por la columna de instrumentos la hace desplazarse."),

 ('h2', "3. Dejar que YopNext invente", 'inventer'),
 ('ol', [
  "Toca **{N:Inventer...}**.",
  "Elige un ambiente: **{N:Joyeux}**, **{N:Calme}**, **{N:Mystère}**, **{N:Donjon}**, **{N:Pirate}**…",
  "La música suena enseguida. Toca **otra vez el mismo ambiente** para tener otra idea.",
  "Cuando te guste, toca **{N:Garder celle-ci}**.",
 ]),
 ('img', 'musique_3.jpg', "{N:Inventer une musique}: un ambiente, y YopNext elige los bloques y los instrumentos"),
 ('p', "No se pierde nada: **↶** te devuelve tu música de antes."),

 ('h2', "4. Colocar un bloque", 'bloc'),
 ('ol', [
  "Toca una **casilla vacía** de la cuadrícula, en la fila de un instrumento.",
  "Elige la familia: **{N:Mélodies}**, **{N:Accords}** o **{N:Lignes de basse}** (para una batería: **{N:Rythmes}**).",
  "El botoncito **▶** te deja escuchar un bloque. Toca su nombre para colocarlo.",
 ]),
 ('img', 'musique_4.jpg', "{N:Poser un bloc}: ▶ para escuchar, el nombre para colocar; los ambientes filtran la lista"),
 ('p', "Toca un bloque ya colocado para ajustarlo: **{N:Modifier les notes}**, **{N:Répéter à la suite}**, o quitarlo. Para **moverlo**, arrástralo."),
 ('img', 'musique_9.jpg', "Un bloque elegido (marco blanco): sus ajustes aparecen abajo"),
 ('tip', "Una música agradable suele tener cuatro filas: una melodía, acordes, un bajo y un ritmo, en el **mismo ambiente**."),

 ('h2', "5. Cambiar de instrumento", 'instrument'),
 ('ol', [
  "Toca el **nombre de un instrumento**, a la izquierda.",
  "Toca **▶** para escucharlo y luego su nombre para elegirlo.",
 ]),
 ('img', 'musique_5.jpg', "{N:Changer d'instrument}: 34 instrumentos ordenados por familias"),
 ('p', "Siete instrumentos están **siempre ahí** ({N:Synthé}, {N:Nappe}, {N:Basse synthé}, {N:Boîte à rythmes}…). Los **27 instrumentos de verdad** (piano, guitarras, violín, flautas, batería…) están en un pequeño módulo: toca **{N:Télécharger}** una sola vez, con Internet."),
 ('p', "Para tener una fila más: **{N:+ Instrument}**, abajo del todo de la columna. Para quitar una: toca su nombre y luego **{N:Enlever cette piste}**."),

 ('h2', "6. Dibujar tus propias notas", 'notes'),
 ('p', "En la ventana {N:Poser un bloc}, toca **{N:Dessiner mes notes}** (o **{N:Modifier les notes}** en un bloque ya colocado)."),
 ('img', 'musique_6.jpg', "Las notas de un bloque: cuanto más arriba está una barra, más aguda es la nota; cuanto más larga, más dura"),
 ('ul', [
  "**Toca** una casilla para poner una nota. **Desliza hacia la derecha** para alargarla. **Tócala otra vez** para quitarla.",
  "**{N:Faciles}** deja solo las notas que siempre suenan bien juntas: ideal para empezar. **{N:Blanches}** muestra las teclas blancas del piano, **{N:Toutes (musique)|Toutes}** lo muestra todo.",
  "**{N:Une idée ?}** escribe una pequeña melodía por ti.",
  "**{N:Défiler}**: el dedo mueve la cuadrícula en vez de dibujar. Tócalo otra vez para volver a dibujar.",
  "**{N:Vider}** borra todas las notas del bloque.",
 ]),
 ('att', "Un bloque colocado varias veces en la música cambia **en todas partes** cuando modificas sus notas. YopNext te propone entonces **{N:Seulement celui-ci}**."),

 ('h2', "7. Crear el sonido y oírlo en el juego", 'son'),
 ('ol', [
  "Toca **{N:Créer le son}**: se abre una ventana con el nombre, la duración y el tamaño de la música.",
  "Cambia el **nombre** si quieres y toca **{N:Valider}**. YopNext escribe entonces el archivo: unos segundos.",
  "Toca **{N:Musique de cette scène}**: la escena abierta tocará esta música.",
 ]),
 ('img', 'musique_10.jpg', "La ventana {N:Créer le son}: el nombre, luego {N:Valider} o {N:Annuler}"),
 ('img', 'musique_7.jpg', "La música está lista: se guarda en los {N:Assets}, carpeta {N:Musiques}"),
 ('p', "Con los nodos, es **{N:Jouer une musique}**: por ejemplo **{N:Au démarrage}** → **{N:Jouer une musique}**."),
 ('tip', "El juego exportado solo se lleva el sonido: no necesita ni los instrumentos ni la herramienta."),

 ('h2', "8. Una música nueva, o volver a abrir una", 'nouvelle'),
 ('img', 'musique_8.jpg', "Una música recién estrenada, después de {N:Nouvelle (musique)|Nouvelle}"),
 ('ul', [
  "**{N:Nouvelle (musique)|Nouvelle}** empieza de nuevo con una música vacía. La anterior vuelve con ↶.",
  "**{N:Ouvrir...}** muestra las músicas de tu proyecto y diez músicas **ya hechas**, para escuchar y luego transformar.",
 ]),
 ('p', "Las músicas hechas con Yop2D o Yop2D Next (archivos `.musique.json`) también se abren con **{N:Ouvrir...}**."),
]
