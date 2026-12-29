"""Guide « YopNext sur PC » (YopNext), langue : es. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "YopNext en PC (Windows): instalar y exportar en .exe"
MENU = "YopNext en PC"
SOUS_TITRE = "Guía · versión Windows"
DESCRIPTION = "YopNext también existe para PC con Windows 10 y 11: instala la versión PC, pasa un proyecto de la tableta al PC y exporta tu juego en .exe."
DEPUIS = "ℹ️ Para YopNext en Windows, a partir de la versión de prueba 11 para Windows."
PIED = "YopNext · YopNext en PC"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "Es el mismo YopNext que en Android, con ratón y pantalla grande. Puedes empezar un juego en la tableta y seguir en el PC. La versión PC también crea juegos para Windows, en un solo archivo **.exe**."),
 ('tip', "La versión PC mejora con cada versión de prueba. Recuerda guardar una copia de tus proyectos."),

 ('h2', "Instalar YopNext", 'installer'),
 ('ol', [
  "Comprueba tu PC: hace falta Windows 10 u 11, de 64 bits.",
  "Descarga la versión Windows (un archivo zip) en [la página de YopNext](accueil:essai).",
  "Haz clic derecho en el zip y elige «Extraer todo». No abras YopNext desde dentro del zip.",
  "Abre la carpeta `YopNext` y haz doble clic en `YopNext.exe`.",
 ]),
 ('tip', "Deja `YopNext.pak` junto a `YopNext.exe`: YopNext lo necesita para arrancar."),

 ('h2', "El ratón y el teclado", 'souris'),
 ('ul', [
  "**La rueda**: hacer zoom, en la escena y en la página de los nodos.",
  "**El botón derecho o el central, mantenido**: mover la vista de la escena.",
  "**La tecla F11**: entrar en pantalla completa o salir de ella.",
  "**La tecla Esc**: detiene el juego que estás probando. En el editor, cierra lo que está abierto, una cosa cada vez: un menú, luego una ventana.",
  "**Ctrl + Z y Ctrl + Y**: deshacer y rehacer.",
  "**Importar una imagen o un sonido**: se abre la ventana habitual de Windows para elegir el archivo.",
 ]),

 ('h2', "De la tableta al PC", 'passer'),
 ('p', "Un proyecto pasa de un dispositivo a otro en un archivo zip."),
 ('ol', [
  "En la tableta: **{N:Projet}** → **{N:Partager le projet (zip)...}** → **{N:Exporter le projet (zip)}**.",
  "Copia el archivo zip en el PC (cable USB, memoria USB, correo…).",
  "En el PC: en la pantalla de inicio, elige **{N:Importer (zip)...}**.",
 ]),
 ('tip', "Del PC a la tableta es igual. El proyecto importado es una copia: trabaja en un solo dispositivo a la vez."),
 ('tip', "**Sin cable, por internet**: al exportar, elige **Google Drive** o **Dropbox** en la ventana que pregunta dónde guardar el archivo (la aplicación debe estar instalada). En el PC, descarga el zip desde su sitio web y luego impórtalo."),

 ('h2', "Publicar el juego desde el PC", 'publier'),
 ('p', "Abre **{N:Projet}** → **{N:Publier le jeu (.exe, page web)...}**. En el PC puedes crear un juego para Windows (.exe) o un juego web:"),
 ('ul', [
  "✅ **{N:Exporter le jeu pour Windows (.exe)}**: un juego para PC con Windows. YopNext en Android no tiene este botón.",
  "✅ **{N:Exporter le jeu web (un fichier HTML)}**: una página que se abre en un navegador.",
  "❌ **{N:Exporter le jeu en APK (Android)}**: todavía no es posible en PC. Pasa tu proyecto a un dispositivo Android y exporta allí el APK.",
 ]),

 ('h2', "El juego en .exe", 'exe'),
 ('ul', [
  "**Un solo archivo**, de unos 30-40 MB. Dalo tal cual: el jugador no necesita YopNext.",
  "**Pantalla completa**: el juego empieza a pantalla completa. F11 cambia de modo. Esc sale de la pantalla completa y después cierra el juego.",
  "**El icono**: añade a tu proyecto una imagen llamada `icon`. Si no, el juego usa el icono de YopNext.",
  "**El aviso de Windows**: el jugador puede ver «Windows protegió su PC», porque el archivo no está firmado. Avísale.",
  "**Una versión nueva**: conserva el mismo nombre del juego y el jugador recuperará sus partidas.",
 ]),

 ('h2', "Todavía no es posible en PC", 'limites'),
 ('ul', [
  "**Crear un APK**: hace falta un dispositivo Android.",
  "**Reproducir vídeos**: por ahora solo funcionan en Android y en el juego web.",
  "**Escribir un script dentro de YopNext**: se abre en el Bloc de notas de Windows.",
 ]),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**«Windows protegió su PC»**: la versión de prueba no está firmada. Si tu archivo viene de verdad de nuestro sitio o de nuestro Discord, elige «Más información» y después «Ejecutar de todas formas».",
  "**YopNext no arranca**: comprueba que el zip está extraído y que `YopNext.pak` está junto a `YopNext.exe`.",
  "**Va lento o hay un fallo**: envíanos el archivo `DIAGNOSTIC.txt`, que está junto a `YopNext.exe`, en [Discord](https://discord.gg/nHqCcqHZNQ). No contiene nada personal.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Para la pantalla del juego y las otras exportaciones, lee [Menú Proyecto](guide:projet). Para gestionar tus proyectos, lee [La pantalla de inicio](guide:accueil)."),
]
