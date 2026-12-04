T = {
 "titre_page": "Preguntas sobre exportar, compartir y ajustes del juego | Yop2D Next",
 "description": "Publicar en Google Play, juegos en vertical, bandas negras, resolución, compartir un proyecto, número de versión, vender tu juego: las respuestas para Yop2D Next.",
 "h1": "Preguntas sobre exportar, compartir y ajustes del juego",
 "carte": ["Exportar, compartir y ajustes del juego", "Google Play, vertical, bandas negras, versión…"],
 "blocs": [
  ["p", "¿Tu juego está listo? Aquí ves cómo ajustarlo, compartirlo y publicarlo. Los nombres en **negrita** son los que ves en la pantalla."],
  ["tip", "¿Una palabra que no entiendes? Mira [Las palabras de Yop2D](guide:glossaire)."],
  ["h2", "¿Cómo publico mi juego en Google Play?", "google-play"],
  ["bloc", [["ol", [
   "En el editor: **{N:Menu}** → **{N:Créer le jeu}** → **{N:Google Play (AAB)}**.",
   "Escribe el nombre del juego, elige su icono, revisa el **{N:Numéro de version du jeu}** y luego **{N:Continuer}**. El archivo AAB va a la carpeta **Descargas**.",
   "Sube este archivo a la Google Play Console (play.google.com/console). Necesitas una cuenta de desarrollador de Google: Google pide un pequeño pago, solo una vez.",
   "El archivo está firmado con **tu clave de firma**: es tu «clave de subida» para Google Play. Cada actualización debe tener la misma: guárdala (pregunta siguiente)."]]]],
  ["tip", "Para probar antes tu juego en tu teléfono, crea mejor el APK: [Crear el APK de tu juego](guide:faire-apk)."],
  ["h2", "¿Cómo conservo mi clave de firma?", "cle-signature"],
  ["p", "Tu clave de firma es el «carné de identidad» de tus juegos: cada actualización de un juego (APK o Google Play) debe tener la misma clave. Es **tu** clave, creada en tu tableta en tu primera exportación: no es la de Yop2D Next."],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Créer le jeu}** → **{N:Ma clé de signature}** → **{N:Sauvegarder ma clé}**. El archivo **ma-cle-yop2d.p12** llega a la carpeta **Descargas**; **{N:Envoyer…}** lo pone a salvo (Google Drive, memoria USB…).",
   "Después de reinstalar Yop2D Next o en una tableta nueva: mismo camino, **{N:Reprendre ma clé}**, y elige ese archivo. Tus juegos se actualizan como antes."]]]],
  ["attention", "No le des nunca este archivo a nadie: con él, alguien podría publicar actualizaciones falsas de tus juegos."],
  ["h2", "¿Cómo hago un juego en vertical (modo retrato)?", "portrait"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Format du jeu}**: elige **{N:Portrait}** y luego **{N:Valider}**.",
   "Los objetos que ya pusiste no se mueven: vuelve a colocarlos dentro de la nueva zona del juego.",
   "El juego creado (APK, Google Play) se abre entonces en vertical."]]]],
  ["h2", "¿Por qué mi juego tiene bandas negras en algunos teléfonos?", "bandes-noires"],
  ["bloc", [["ul", [
   "No todos los teléfonos tienen la misma forma de pantalla. Al principio, el juego guarda su forma: en una pantalla más alargada salen bandas negras a los lados.",
   "Para cambiarlo: **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}**. **{N:Étirer}** llena toda la pantalla pero ensancha un poco las imágenes. **{N:Remplir}** llena toda la pantalla sin estirar nada: el decorado sigue por los lados.",
   "Con **{N:Remplir}**, pon decorado más allá de las líneas de puntos de la escena. Para dejar un botón o un marcador en una esquina de la pantalla: tócalo y, en el Inspector, elige una flecha en **{N:Coller au bord de l'écran}**."]]]],
  ["h2", "¿Cómo cambio el tamaño (resolución) del juego?", "resolution"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Format du jeu}** → **{N:Avancé : dimensions libres}**: **{N:Résolution du jeu (largeur / hauteur)}**.",
   "Al principio, el juego mide 1920 x 1080 en horizontal y 1080 x 1920 en vertical: va bien para casi todos los juegos.",
   "Después, el juego se adapta a la pantalla de cada jugador (mira la pregunta sobre las bandas negras)."]]]],
  ["h2", "¿Cómo comparto mi proyecto con un amigo?", "partager-projet"],
  ["bloc", [["ol", [
   "**{N:Menu}** → **{N:Partager le projet (.zip)}**. Todo tu proyecto (escenas, nodos, imágenes, sonidos) se mete en un solo archivo .zip, en la carpeta **Descargas**.",
   "Toca **{N:Envoyer…}** para enviarlo (mensajería, correo, Drive…). También puedes hacerlo desde **{N:Mes projets}**: el icono de compartir al lado del proyecto.",
   "Tu amigo abre Yop2D Next → **{N:Mes projets}** → **{N:Importer un projet (.zip)}** y elige el archivo."]]]],
  ["tip", "También es una buena forma de guardar una copia de tu proyecto, o de pasarlo a otra tableta."],
  ["h2", "¿Cómo cambio el número de versión de mi juego?", "numero-version"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Créer le jeu}** → elige APK, Google Play o juego web: la casilla **{N:Numéro de version du jeu}** está en la ventana que se abre.",
   "La primera vez: 1.0. Después súbelo con cada versión nueva: 1.1, 1.2…",
   "APK: así Android sabe que es una actualización y la instala encima de la anterior. Google Play no acepta dos envíos con el mismo número."]]]],
  ["h2", "¿Para qué sirve «{N:Garder l'écran allumé pendant le jeu}»?", "ecran-allume"],
  ["bloc", [["ul", [
   "Este ajuste está en la ventana **{N:Créer le jeu}** (APK, Google Play, juego web). Al principio está marcado.",
   "Marcado: la pantalla del jugador no se apaga durante el juego, aunque no la toque (una historia para leer, un cronómetro, un juego que se mira).",
   "Sin marcar: el teléfono se apaga solo como siempre, después de un rato sin tocarlo."]]]],
  ["h2", "¿Puedo vender mi juego? ¿Lleva un logo de Yop2D?", "vendre-logo"],
  ["bloc", [["ul", [
   "Yop2D es gratis y sin anuncios. Los juegos que haces son **tuyos**: puedes regalarlos o venderlos.",
   "En tus juegos **no hay ningún logo ni marca de agua de Yop2D**. Única excepción: si no eliges un **{N:Icône du jeu}**, la aplicación usa el icono de Yop2D; elige el tuyo con **{N:Choisir l'icône du jeu…}**.",
   "Las imágenes, sonidos y músicas de la **{N:Bibliothèque Yop2D Next}** se pueden usar en tus juegos. Los que importas tienen que ser tuyos o de uso libre."]]]],
  ["h2", "¿Para qué sirve «{N:Cadence du jeu (pas par seconde)}»?", "cadence"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Cadence du jeu (pas par seconde)}**: cuántas veces por segundo el juego hace avanzar los objetos.",
   "**60** (el ajuste del principio): el juego va a la misma velocidad en todas las pantallas. **Deja 60.**",
   "**{N:Auto}** sigue a la pantalla: el juego va más rápido en una pantalla rápida (90 o 120 Hz). 30 lo hace más lento; 90 y 120, más rápido."]]]],
  ["h2", "¿Para qué sirve «{N:Prévenir le joueur si son appareil a du mal}»?", "appareil-lent"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Cadence du jeu (pas par seconde)}**: la casilla **{N:Prévenir le joueur si son appareil a du mal}** (marcada al principio). También sirve para los juegos 2D.",
   "En el juego creado, si el juego sigue yendo demasiado lento en el teléfono del jugador (durante 8 segundos), un mensajito amable le aconseja, **solo una vez**, cerrar las otras aplicaciones.",
   "Desmárcala si nunca quieres este mensaje. Cuando pruebas tu juego con **{N:Jouer}**, Yop2D también te avisa, con consejos (menos objetos, imágenes más pequeñas)."]]]],
  ["tip", "Para crear tu juego: [Crear el APK](guide:faire-apk), [Crear un juego web](guide:faire-jeu-web), [Cambiar el icono y el nombre](guide:faire-icone)."]
 ]
}
