"""Guide « Le menu Projet » (YopNext), en espagnol. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "El menú Proyecto de YopNext: pantalla, compartir y publicar"
MENU = "Menú Proyecto"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "En YopNext, el menú Proyecto ajusta la pantalla del juego, guarda el proyecto en un archivo zip y crea tu juego como APK de Android o página web."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 254. Las capturas están en inglés."
PIED = "YopNext · Menú Proyecto"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "Todo lo que afecta al juego entero está en el menú **{N:Projet}**, arriba a la izquierda."),
 ('img', 'menus/{langue}/projet.png', "El menú {N:Projet}, con el nombre del proyecto arriba"),

 ('h2', "La pantalla del juego", 'ecran'),
 ('p', "La ventana **{N:Écran du jeu...}** sirve para elegir lo que ve el jugador."),
 ('img', 'projet_2.jpg', "El marco amarillo, en la escena, muestra lo que ve el jugador"),
 ('ul', [
  "**{N:Forme de l'écran}**: horizontal o vertical. Es la misma elección para todas las escenas.",
  "**{N:Taille de l'écran (toutes les scènes)}**: el tamaño del marco amarillo, en píxeles. Una imagen de ese tamaño lo llena por completo.",
  "**{N:Adapter à l'écran du joueur}**: cuando la pantalla del jugador tiene otra forma. **{N:Garder la forme}** pone bandas negras, **{N:Étirer}** deforma un poco las imágenes, **{N:Remplir}** muestra el decorado alrededor del marco.",
  "**{N:Vitesse de « Déplacer de »}**: elige **{N:La même partout}** para que los objetos vayan a la misma velocidad en todos los dispositivos.",
 ]),
 ('tip', "Elige la forma al principio. Si la cambias más tarde, tendrás que recolocar los objetos."),

 ('h2', "Compartir el proyecto", 'partager'),
 ('p', "La ventana **{N:Partager le projet (zip)...}** sirve para guardar una copia, o para dar tu proyecto a alguien que tenga YopNext."),
 ('img', 'projet_3.jpg', "Exportar o importar un proyecto"),
 ('ul', [
  "**{N:Exporter le projet (zip)}**: todo el proyecto en un solo archivo, con sus imágenes y sonidos. Elige dónde guardarlo.",
  "**{N:Importer un projet (zip)...}**: el proyecto recibido se añade a los tuyos. El que está abierto no cambia.",
 ]),
 ('tip', "Haz una copia de vez en cuando y guárdala fuera de tu tableta."),
 ('tip', "**Guardar tus proyectos en internet**: al exportar, elige **Google Drive** o **Dropbox** en la ventana que pregunta dónde guardar el archivo (la aplicación debe estar instalada). Si tu tableta se estropea, tu proyecto sigue ahí."),

 ('h2', "Publicar el juego", 'publier'),
 ('p', "La ventana **{N:Publier le jeu (APK, page web)...}** crea el juego terminado: el jugador no necesita YopNext."),
 ('img', 'projet_4.jpg', "El nombre del juego y un botón para cada tipo de juego"),
 ('ul', [
  "**{N:Nom du jeu}**: el nombre escrito bajo el icono.",
  "**{N:Identifiant Android (vide = automatique)}**: déjalo vacío, YopNext se encarga. Si lo rellenas, escribe palabras sin acentos ni espacios, separadas por puntos: `minombre.mijuego`.",
  "**{N:Exporter le jeu en APK (Android)}**: un archivo para instalar en un teléfono o una tableta Android.",
  "**{N:Exporter le jeu web (un fichier HTML)}**: una página que se abre en un navegador, en un ordenador o un teléfono.",
  "**{N:Exporter le jeu pour Windows (.exe)}**: un juego para Windows, solo en la versión PC de YopNext. Lee [YopNext en PC](guide:pc).",
 ]),
 ('tip', "Para actualizar un juego ya instalado, conserva el mismo nombre y el mismo identificador, y expórtalo con la misma instalación de YopNext."),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**Bandas negras alrededor del juego**: la pantalla no tiene la forma del marco. Prueba **{N:Remplir}**.",
  "**Android no deja instalar el APK**: permite la instalación de aplicaciones desconocidas cuando lo pida.",
  "**No hay música en el juego web**: toca la pantalla una vez, el navegador espera ese gesto.",
  "**El identificador es rechazado**: necesita al menos dos palabras separadas por un punto.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Para cambiar de proyecto, lee [La pantalla de inicio](guide:accueil). Para ajustar una sola escena, lee [Ajustes de la escena](guide:scene)."),
]
