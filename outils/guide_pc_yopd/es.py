"""Guide « YopD sur PC » (YopD), langue : es. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "YopD en PC (Windows): instalar y exportar en .exe"
MENU = "YopD en PC"
SOUS_TITRE = "Guía · versión Windows"
DESCRIPTION = "YopD también existe para PC con Windows 10 y 11: instala la versión PC, pasa un proyecto de la tableta al PC y exporta tu juego en .exe."
DEPUIS = "ℹ️ Para YopD en Windows, a partir de la versión de prueba 6 para Windows."
PIED = "YopD · YopD en PC"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "Es el mismo YopD que en Android, con ratón y pantalla grande. Puedes empezar un juego en la tableta y seguir en el PC. La versión PC también crea juegos para Windows, en un solo archivo **.exe**."),
 ('tip', "La versión PC mejora con cada versión de prueba. Recuerda guardar una copia de tus proyectos."),

 ('h2', "Instalar YopD", 'installer'),
 ('ol', [
  "Comprueba tu PC: hace falta Windows 10 u 11, de 64 bits.",
  "Descarga el archivo zip de la versión Windows en [Discord](https://discord.gg/nHqCcqHZNQ).",
  "Haz clic derecho en el zip y elige «Extraer todo». No abras YopD desde dentro del zip.",
  "Abre la carpeta `YopD` y haz doble clic en `YopD.exe`.",
 ]),
 ('tip', "Deja `YopD.pak` junto a `YopD.exe`: YopD lo necesita para arrancar."),

 ('h2', "El ratón y el teclado", 'souris'),
 ('ul', [
  "**La rueda**: hacer zoom, en la escena y en la página de los nodos.",
  "**El botón derecho o el central, mantenido**: mover la vista de la escena.",
  "**La tecla F11**: entrar en pantalla completa o salir de ella.",
  "**La tecla Esc**: detiene el juego que estás probando. Si no hay ningún juego en marcha, cierra YopD. Guarda antes tu proyecto.",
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
 ('tip', "Un proyecto guardado con la versión de prueba 7 para Windows puede perder en Android (versiones 254 y 255) 5 imágenes incluidas en YopD: el duende, la caja, la pelota, la moneda y la estrella. Tus propias imágenes no se ven afectadas."),

 ('h2', "Publicar el juego desde el PC", 'publier'),
 ('p', "Abre **{N:Projet}** → **{N:Publier le jeu (APK, page web)...}**."),
 ('ul', [
  "**{N:Exporter le jeu pour Windows (.exe)}**: un juego para PC con Windows. Este botón solo existe en la versión PC.",
  "**{N:Exporter le jeu web (un fichier HTML)}**: una página que se abre en un navegador.",
  "**{N:Exporter le jeu en APK (Android)}**: todavía no es posible en PC. Pasa tu proyecto a un dispositivo Android y exporta allí el APK.",
 ]),

 ('h2', "El juego en .exe", 'exe'),
 ('ul', [
  "**Un solo archivo**, de unos 30-40 MB. Dalo tal cual: el jugador no necesita YopD.",
  "**Pantalla completa**: el juego empieza a pantalla completa. F11 cambia de modo. Esc sale de la pantalla completa y después cierra el juego.",
  "**El icono**: añade a tu proyecto una imagen llamada `icon`. Si no, el juego usa el icono de YopD.",
  "**El aviso de Windows**: el jugador puede ver «Windows protegió su PC», porque el archivo no está firmado. Avísale.",
  "**Una versión nueva**: conserva el mismo nombre del juego y el jugador recuperará sus partidas.",
 ]),

 ('h2', "Todavía no es posible en PC", 'limites'),
 ('ul', [
  "**Crear un APK**: hace falta un dispositivo Android.",
  "**Reproducir vídeos**: por ahora solo funcionan en Android y en el juego web.",
  "**Escribir un script dentro de YopD**: se abre en el Bloc de notas de Windows.",
 ]),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**«Windows protegió su PC»**: la versión de prueba no está firmada. Si tu archivo viene de verdad de nuestro Discord, elige «Más información» y después «Ejecutar de todas formas».",
  "**YopD no arranca**: comprueba que el zip está extraído y que `YopD.pak` está junto a `YopD.exe`.",
  "**Va lento o hay un fallo**: envíanos el archivo `DIAGNOSTIC.txt`, que está junto a `YopD.exe`, en [Discord](https://discord.gg/nHqCcqHZNQ). No contiene nada personal.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Para la pantalla del juego y las otras exportaciones, lee [Menú Proyecto](guide:projet). Para gestionar tus proyectos, lee [La pantalla de inicio](guide:accueil)."),
]
