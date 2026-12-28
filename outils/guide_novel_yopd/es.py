"""Guide « Le mode Novel » (YopD), espagnol (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "El modo Novel: una historia hecha de viñetas"
MENU = "El modo Novel"
SOUS_TITRE = "Presentación · con capturas"
DESCRIPTION = "En YopD, crea una novela visual como si fuera un cómic: cada viñeta es una escena de verdad, unes las viñetas, eliges cuándo pasar a la siguiente y añades nodos solo si quieres."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopD. Las capturas son de la versión de prueba 206, en francés. Esta página se irá completando poco a poco."
PIED = "YopD · el modo Novel"
BLOCS = [
 ('h2', "Una historia que se construye como un cómic", 'idee'),
 ('p', "En el modo **{N:Novel}**, tu historia es un **mapa**: cada viñeta es una escena, y unas flechas las unen. Ves toda tu historia de un vistazo, con sus caminos y sus finales."),
 ('p', "Cada viñeta es una **escena de verdad** de YopD: fondo, personajes, diálogo… y todo lo que sabe hacer el motor. Una historia completa, con elecciones y varios finales, se hace **sin un solo nodo**. Los nodos están ahí como extra, para dar todavía más vida a una escena."),

 ('h2', "1. Crear un proyecto Novel", 'creer'),
 ('ol', [
  "En la pantalla de inicio de YopD, toca **{N:+ Créer un projet...}**.",
  "Escribe el **{N:Nom du jeu}**.",
  "En **{N:Première scène}**, elige **{N:Novel}**.",
  "Elige la pantalla: **{N:Paysage (couché)}** o **{N:Portrait (debout)}**.",
  "Toca **{N:Créer}**.",
 ]),
 ('img', 'novel_1.jpg', "La ventana {N:Nouveau projet}, con {N:Novel} elegido"),
 ('tip', "YopD te prepara una **{N:Écran titre}** (la escena de {N:Départ}) y el **{N:Menu du joueur}** (partidas guardadas, historial, lectura auto…). Son escenas normales: cámbialas como quieras."),

 ('h2', "2. El mapa de la historia", 'carte'),
 ('p', "El botón **{N:Histoire}**, arriba, abre el mapa. Cada viñeta muestra la foto de su escena."),
 ('img', 'novel_2.jpg', "El mapa: {N:Écran titre}, luego «La rencontre» (El encuentro) y después «Lina et Tom» (Lina y Tom), que lleva a dos escenas"),
 ('ul', [
  "**Toca** una viñeta para elegirla; **tócala otra vez** para abrirla.",
  "**Arrastra** una viñeta para moverla; arrastra el fondo para pasearte por el mapa.",
  "El panel **{N:Scènes}**, a la izquierda: {N:+ Nouvelle}, {N:Ouvrir}, {N:Dupliquer}, {N:Renommer}, {N:Départ} (la escena donde empieza el juego), {N:Dupliquer sans les textes} (la copia conserva el fondo, los personajes y las flechas, pero no las frases) y {N:Supprimer}.",
  "El **{N:Menu du joueur}** está aparte (con el rótulo «HUD»): se muestra por encima de toda la historia, así que no hay que unirlo.",
 ]),

 ('h2', "3. Unir las viñetas", 'relier'),
 ('ol', [
  "Arrastra la flechita **▶** de la derecha de una viñeta hasta otra viñeta: las dos escenas quedan unidas.",
  "Suelta la flecha en un sitio vacío: YopD crea una **escena nueva**, ya unida.",
  "Dos flechas que salen de la misma viñeta forman una **elección**: los hilos se vuelven naranjas.",
 ]),

 ('h2', "4. Dentro de una viñeta: una escena de verdad", 'scene'),
 ('p', "Abre una viñeta: es una escena de YopD, con su fondo y sus personajes. Abajo, una barra reúne todo lo que necesitas para contar la historia:"),
 ('img', 'novel_4.jpg', "La escena «Dans la maison» (En la casa) y la barra de abajo"),
 ('ul', [
  "**{N:Personnages}**: quién está en la escena.",
  "**{N:Dialogue}**: las frases, en una tabla (quién habla, el texto, al tocar o tras unos segundos).",
  "**{N:Suite de la scène|Suite}**: cuándo y a qué escena se pasa (lo verás más abajo).",
  "**{N:Ambiance}**, **{N:Style}**: la atmósfera de la escena y el aspecto de los textos.",
  "**{N:Chrono}**: un tiempo limitado para responder.",
  "**{N:Champ de texte}**: el jugador escribe algo (su nombre, un código…).",
  "**{N:Langues}**: la historia en varios idiomas.",
 ]),

 ('h2', "5. La ventana Siguiente: cuándo pasar a la escena siguiente", 'suite'),
 ('p', "Cada flecha del mapa aparece aquí, con el nombre de la escena a la que lleva. Para cada una, **{N:quand :}** dice qué la activa:"),
 ('img', 'novel_5.jpg', "Las 5 maneras de pasar a la escena siguiente"),
 ('ul', [
  "**{N:fin du dialogue}**: se pasa en cuanto se lee la última frase.",
  "**{N:une réponse}**: aparece un botón con el texto que escribes (aquí, «Je vais vous aider !», ¡Os voy a ayudar!).",
  "**{N:un chrono}**: se pasa al cabo de unos segundos.",
  "**{N:un toucher}**: el jugador toca un objeto de la escena (una puerta, una llave…).",
  "**{N:une variable}**: se pasa si una variable tiene el valor correcto (el código correcto, suficientes corazones…).",
 ]),
 ('p', "Debajo de una respuesta, **{N:donne :}** cambia una variable cuando el jugador la elige: por ejemplo, «amitie» (amistad) {N:ajoute} 1. Así se cuentan los corazones de amistad."),
 ('img', 'novel_3.jpg', "Dos respuestas: la primera da +1 a «amitie»"),
 ('ul', [
  "**{N:Choisir sur l'image}**: coloca los botones de las respuestas donde quieras sobre la imagen.",
  "**{N:Voir la carte}**: vuelve al mapa de la historia.",
  "**{N:+ Lancer mon nœud}**: en vez de ir a una escena, la flecha lanza uno de tus nodos (por ejemplo, una pequeña animación antes de continuar).",
 ]),
 ('tip', "Todo esto funciona **sin nodos**: YopD lee las flechas por sí solo. Una historia entera, con sus elecciones, sus cronómetros y varios finales, se construye con el mapa y la ventana {N:Suite de la scène|Suite}."),

 ('h2', "6. Los nodos, para ir más lejos (si quieres)", 'noeuds'),
 ('p', "Como cada viñeta es una escena de verdad, puedes abrir su página **{N:Nœuds}** y añadir todo lo que sabe hacer YopD. Algunas ideas:"),
 ('ul', [
  "**Un vídeo**: pon un objeto {N:Vidéo} en la escena y luego el nodo {N:Jouer la vidéo} (una intro, un recuerdo, una pantalla de tele…).",
  "**Animaciones**: un personaje que da saltitos, una puerta que se abre, con {N:Jouer une animation}.",
  "**Un minijuego**: una escena puede ser un pequeño juego 2D de verdad. Mira [Un minijuego en tu historia](guide:novel#mini-jeu).",
  "**Los nodos del modo Novel**: {N:Quand le dialogue est fini}, {N:Lancer le dialogue}, {N:Aller à la ligne du dialogue}, {N:Poser un choix}…",
 ]),
 ('p', "Todo lo que se le ocurra a tu imaginación: el mapa cuenta la historia y los nodos le dan vida."),

 ('h2', "7. Un minijuego en tu historia", 'mini-jeu'),
 ('p', "Un minijuego es una escena como las demás: en el mapa, toca **{N:+ Nouvelle}** y construye tu juego dentro. Después elige cómo entra en la historia:"),
 ('ul', [
  "**En lugar de la imagen** (lo más sencillo): une la escena anterior al minijuego con una flecha, como cualquier tarjeta.",
  "**Encima de la imagen**: en la escena de la historia, el nodo {N:Quand le dialogue est fini} y luego {N:Ouvrir le HUD} con la escena del minijuego. El fondo se queda detrás.",
  "**Dentro de la escena**: igual, con {N:Placer une scène} en lugar de {N:Ouvrir le HUD}. Sus objetos se añaden a tu escena, como un prefab (el botón {N:→ Prefab} no existe en un proyecto Novel).",
 ]),
 ('img', 'novel_6.jpg', "El minijuego abierto encima de la imagen de la historia"),
 ('img', 'novel/{langue}/lancer.png', "En la escena de la historia"),
 ('p', "**Para volver a la historia**, decide el minijuego. Cuando el jugador gana, usa {N:Aller à la scène} y elige lo que sigue. Las variables conservan su valor: una puntuación o una elección sigue contando después."),
 ('img', 'novel/{langue}/gagner.png', "En el minijuego: el jugador toca el oso y la historia sigue"),
 ('att', "Solo puede haber un HUD abierto. Si tu minijuego es un HUD, vuelve a abrir el **{N:Menu du joueur}** justo antes de {N:Aller à la scène}, como en la imagen. Si no, el minijuego vuelve a empezar en la escena siguiente."),
 ('att', "Con {N:Ouvrir le HUD} o {N:Placer une scène}, YopD no muestra su joystick. Añade un **{N:Joystick}** y un **{N:Bouton d'action}** en la escena del minijuego."),
 ('att', "La flecha «{N:une variable}» se comprueba una sola vez, al final del diálogo. No sirve para salir de un minijuego: usa {N:Aller à la scène}."),
 ('p', "**¿Y en 3D?** Las tarjetas de un proyecto Novel son en 2D. Para mezclar una historia y un juego en 3D, crea un proyecto 2D o 3D: acepta los dos tipos de escenas. Cuenta tu historia con los nodos {N:Dire} y {N:Poser un choix}, sin el mapa."),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Para ver una historia completa, abre la pestaña **{N:Exemples}** de la pantalla de inicio de YopD y descarga «¿Dónde está Pompon?»: cronómetro, llave escondida, cofre con código, nombre del jugador y 4 finales."),
 ('p', "¿Quieres un nodo hecho por ti? Lee [Crear un nodo con un script](guide:noeud-script)."),
]
