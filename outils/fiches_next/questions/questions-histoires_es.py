T = {
 "titre_page": "Preguntas sobre historias y diálogos | Yop2D Next",
 "description": "Personajes, frases, elecciones, decorados, varios finales, estilo de los diálogos, SMS, idiomas, amistad y logros: historias con elecciones en Yop2D Next.",
 "h1": "Preguntas sobre historias y diálogos",
 "carte": ["Historias y diálogos", "Personajes, elecciones, finales, SMS, amistad…"],
 "blocs": [
  ["p", "¿Quieres contar una historia en la que el jugador toma decisiones (una «novela visual»)? Aquí tienes las respuestas a las preguntas más frecuentes. Los nombres en **negrita** son los que ves en la pantalla."],
  ["tip", "¿Una palabra que no entiendes? Mira [Las palabras de Yop2D](guide:glossaire)."],
  ["h2", "¿Cómo creo los personajes de una historia?", "creer-personnages"],
  ["bloc", [["ol", [
    "Botón **{N:Ajouter}** → **{N:Outils}** → **{N:Personnages d'histoire}**, luego **{N:Nouveau personnage}**.",
    "Elige a **Hana**, ya lista con sus emociones, o toca **{N:Créer le mien}**: escribe el nombre, elige el color, la voz (pitidos pequeños) y el tamaño.",
    "Toca **{N:Ajouter une émotion}**: una imagen por emoción (contenta, triste, enfadada…). La primera se usa cuando no se elige ninguna emoción.",
    "Truco: una imagen «contenta_cligne» (ojos cerrados) y una imagen «contenta_parle» (boca abierta) hacen que el personaje parpadee y hable."]]]],
  ["h2", "¿Cómo hago que un personaje diga una frase?", "dire-phrase"],
  ["bloc", [["ul", [
    "Nodo **{N:Dire une phrase}**: elige **Quién habla** (un personaje, o **{N:Narrateur (personne ne parle)}**), la **Emoción**, y luego escribe **La frase**.",
    "La frase se escribe letra a letra en el cuadro de diálogo; el jugador toca la pantalla para seguir (salida **Después**). Ajuste **Lo siguiente llega**: lo siguiente también puede llegar solo después de unos segundos.",
    "Escribe `{score}` en la frase para mostrar el valor de la variable «score». Paso a paso: [Hacer hablar a un personaje](guide:faire-parler)."]]]],
  ["h2", "¿Cómo le doy una elección al jugador?", "poser-choix"],
  ["bloc", [["ul", [
    "Nodo **{N:Poser un choix}**: una pregunta (si quieres) y de 2 a 4 respuestas en botones grandes.",
    "Cada respuesta tiene su propia salida (**Respuesta 1**, **Respuesta 2**…): conecta una parte distinta de la historia a cada una, y la historia se divide como un árbol.",
    "Una respuesta puede pedir una condición (si no, sale en gris o escondida), y un temporizador puede limitar el tiempo para responder. Paso a paso: [Hacer una pregunta con 2 respuestas](guide:faire-question)."]]]],
  ["h2", "¿Cómo cambio el decorado de la historia?", "changer-decor"],
  ["bloc", [["ul", [
    "Nodo **{N:Changer le décor}**: la imagen elegida llena toda la pantalla, detrás de los personajes. Imagen vacía = ya no hay decorado.",
    "Ajuste **Transición**: fundido, de golpe, en círculo, en estrella, en cortina… Ajuste **Movimiento lento del decorado**: un zoom o un deslizamiento muy lento, como en el cine.",
    "La imagen tiene que estar en tu proyecto: botón **{N:Ajouter}** → **{N:Fichiers}** → **{N:Importer des images}** o **{N:Bibliothèque Yop2D Next}**."]]]],
  ["h2", "¿Cómo hago varios finales?", "plusieurs-fins"],
  ["bloc", [["ol", [
    "**{N:Au démarrage}** → **{N:Écran titre de l'histoire}** (el título y una imagen). Tu primera frase se conecta a su salida **{N:Nouvelle partie}**.",
    "Al final de cada rama de la historia, pon **{N:Terminer l'histoire}** y dale un nombre a ese final («El final feliz», «El final triste»…).",
    "Al terminar, el juego vuelve solo a la pantalla de título. El botón **{N:Fins et galerie}** muestra los finales ya encontrados (por ejemplo 1 / 3); los demás siguen escondidos.",
    "Extra: la historia se guarda sola; el botón **{N:Continuer}** retoma la partida donde la dejó el jugador."]]]],
  ["h2", "¿Cómo cambio el aspecto de los cuadros de diálogo?", "style-dialogues"],
  ["bloc", [["ul", [
    "Botón **{N:Ajouter}** → **{N:Outils}** → **{N:Style des dialogues}**. También puedes abrirlo desde la lista **Quién habla** de un nodo: **{N:Style des dialogues…}**.",
    "Elige un estilo ya hecho: **{N:Romance}**, **{N:Moderne}**, **{N:Hologramme}**, **{N:Manga}**, **{N:Horreur}**, **{N:Médiéval}** o **{N:Pixel}**.",
    "Ajusta también la **{N:Place de la boîte}** (**{N:En bas}**, **{N:En haut}**, a un lado o **{N:Grand récit}**), la velocidad de las letras, los pitidos de la voz… y luego toca **{N:Valider}**.",
    "Más abajo en la misma ventana: **{N:Mode SMS (téléphone)}** (tamaño, colores de las burbujas), **{N:Bandeau « Succès débloqué ! »}** (lugar, duración, color) y **{N:Écran titre de l'histoire}** (tamaño y color del título)."]]]],
  ["h2", "¿Cómo hago una conversación como de SMS?", "conversation-sms"],
  ["bloc", [["ul", [
    "Nodo **{N:Mode SMS (conversation sur téléphone)}**: elige «Activar los SMS (conversación)» y la persona que te escribe (su nombre y su foto salen arriba del teléfono).",
    "Después, cada **{N:Dire une phrase}** se convierte en una burbuja de SMS, y las respuestas de **{N:Poser un choix}** se eligen abajo del teléfono. El **{N:Narrateur (personne ne parle)}** escribe un pequeño texto en el centro («Anoche, 22:14»).",
    "Para volver al cuadro de diálogo de siempre: el mismo nodo con «Volver al cuadro de diálogo».",
    "El aspecto del teléfono (tamaño del texto, colores de las burbujas) se ajusta en **{N:Style des dialogues}**, parte **{N:Mode SMS (téléphone)}**."]]]],
  ["h2", "¿Cómo escribo mi historia en varios idiomas?", "histoire-langues"],
  ["bloc", [["ul", [
    "**Lo más fácil**: en **La frase**, añade una línea por idioma, con su código entre corchetes (`[en] Hello!`). Mira [Escribir un texto en varios idiomas](guide:faire-langues).",
    "**Para una historia larga**: botón **{N:Ajouter}** → **{N:Outils}** → **{N:Textes et dialogues}**. Toca **{N:Nouvelle phrase}**, dale un nombre y escríbela en cada idioma (botón **{N:Langues}** para añadir más).",
    "Luego, en **{N:Dire une phrase}** o **{N:Poser un choix}**, toca **{N:Prendre dans les textes du jeu}** y elige la frase: **{N:La phrase suivra la langue du joueur}**."]]]],
  ["h2", "¿Cómo cuento la amistad con un personaje?", "amitie"],
  ["bloc", [["ul", [
    "Nodo **{N:Amitié (cœurs)}** después de una respuesta amable: elige el personaje y el número de corazones que se añaden (−1 para quitar uno). Un «+1 ❤» sale volando y los corazones se ven arriba a la izquierda.",
    "Más tarde, nodo **{N:Si l'amitié…}**: por ejemplo «Hana al menos 4 corazones». Salida **Verdadero** hacia el final feliz, salida **Falso** hacia otro.",
    "Los corazones se guardan con la partida guardada. Para esconderlos: desmarca **{N:Cœurs d'amitié en haut à gauche}** en **{N:Style des dialogues}**."]]]],
  ["h2", "¿Cómo desbloqueo un logro?", "succes"],
  ["bloc", [["ul", [
    "Nodo **{N:Débloquer un succès}**: escribe el nombre del logro, una descripción y una pista (si quieres), y elige una imagen (vacía = una estrella). Un cartel **{N:Succès débloqué !}** se desliza arriba de la pantalla.",
    "En el juego publicado, el cartel sale **una sola vez** por logro. Cuando lo pruebas con **{N:Jouer}**, sale cada vez, para que lo veas.",
    "La lista de todos los logros está en **{N:Fins et galerie}** (pantalla de título), parte **{N:Succès}** (por ejemplo 1 / 4): un logro conseguido muestra su descripción, uno que aún no se ha conseguido muestra «? ? ?» y su pista."]]]],
  ["tip", "Todos estos nodos están en el **Blueprint**, categoría **{N:Histoire et dialogues}**. Para probar una historia ya hecha, abre la guía «Mi primera historia» en Yop2D Next."]
 ]
}
