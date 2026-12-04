T = {
 "titre_page": "Preguntas sobre escenas, el HUD y los menús del juego | Yop2D Next",
 "description": "HUD, botones Jugar otra vez y Salir, botón atrás, menú de niveles, listas, pestañas, estrellas, indicadores, cámara lenta, vibración: las respuestas paso a paso.",
 "h1": "Preguntas sobre escenas, el HUD y los menús del juego",
 "carte": ["Escenas, HUD y menús", "HUD, Jugar otra vez, Salir, listas, pestañas, estrellas…"],
 "blocs": [
  ["p", "Las pantallas de tu juego (menús, niveles, el final) y los elementos de interfaz: HUD, botones Jugar otra vez y Salir, listas, pestañas, estrellas, indicadores… Los nombres en **negrita** son los que ves en Yop2D Next."],
  ["tip", "¿Una palabra que no entiendes? Mira [Las palabras de Yop2D](guide:glossaire)."],

  ["h2", "¿Qué es un HUD?", "c-est-quoi-hud"],
  ["bloc", [["ul", [
   "Un **HUD** es una **escena puesta encima del juego**, como un cristal de ventana: puntos, vidas, botón de pausa, joystick… Tiene su propio **{N:Blueprint}**.",
   "No se mueve con la cámara, sigue abierto cuando cambias de escena y sigue funcionando mientras el juego está en pausa. También funciona encima de una escena 3D.",
   "Para hacer uno: **{N:Nouvelle scène}** → **{N:Scène 2D}**, llámala **HUD**. En el Blueprint de la escena del juego: **{N:Au démarrage}** → **{N:Ouvrir un HUD}** (Escena **HUD**). **{N:Fermer le HUD}** lo cierra.",
   "Un HUD a la vez: si abres otro, se cierra el primero. Ejemplo completo: [Un menú de pausa](guide:faire-pause)."]]]],

  ["h2", "¿Cómo hago un botón «Jugar otra vez»?", "bouton-rejouer"],
  ["bloc", [["ul", [
   "Añade un botón (**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton avec texte}**) llamado **rejugar**. Blueprint: **{N:Au clic sur un objet}** (Objeto **rejugar**) → **{N:Modifier une variable}** (Variable **score**, Valor **0**) → **{N:Recommencer la scène}**.",
   "**{N:Recommencer la scène}** vuelve a poner los objetos en su sitio, pero **no las variables del juego** (puntos, vidas…): ponlas tú a cero antes, como arriba.",
   "En un menú de pausa, no hace falta **{N:Reprendre le jeu}** antes: **{N:Recommencer la scène}** y **{N:Changer de scène}** quitan la pausa solos y vuelven a poner la velocidad del juego normal.",
   "Para volver a jugar desde el primer nivel: **{N:Changer de scène}** (Escena **Nivel1**) en lugar de **{N:Recommencer la scène}**."]]]],

  ["h2", "¿Cómo hago un botón «Salir»?", "bouton-quitter"],
  ["bloc", [["ul", [
   "**{N:Au clic sur un objet}** (Objeto **salir**) → **{N:Quitter le jeu}**. El juego creado (APK, Google Play) se cierra.",
   "Cuando lo pruebas con **{N:Jouer}**, solo para el juego, como el botón **■**: Yop2D sigue abierto.",
   "En un **juego web**, una página no se puede cerrar sola: el juego vuelve a empezar desde el principio. Ahí no hace falta un botón Salir."]]]],

  ["h2", "¿Cómo reacciono al botón atrás del teléfono?", "bouton-retour-telephone"],
  ["bloc", [["ul", [
   "Si no haces nada: el botón atrás **para el juego** (el juego creado se cierra).",
   "Para elegir qué pasa: el evento **{N:Bouton retour pressé}**, en el Blueprint de la escena o del HUD. Ejemplo: **{N:Bouton retour pressé}** → **{N:Mettre le jeu en pause}** y luego muestra tu menú de pausa ([Un menú de pausa](guide:faire-pause)).",
   "En cuanto existe este evento, el botón atrás **ya no cierra** el juego: añade un botón **{N:Quitter le jeu}** a tu menú.",
   "Si hay abierta una ventana de la historia (historial, partidas guardadas…), se cierra primero. En un juego web, la tecla **Esc** del teclado hace lo mismo."]]]],

  ["h2", "¿Cómo hago un menú de niveles (con niveles que desbloquear)?", "menu-niveaux"],
  ["bloc", [["ol", [
   "Una escena por nivel: **Nivel1**, **Nivel2**, **Nivel3**. Crea una variable del juego **nivel_max** que vale **1** al principio ([Crear una variable](guide:faire-variable)).",
   "En la escena del menú: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Liste qui défile}**, llamada **menu**. **{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**: Nivel1, Nivel2, Nivel3 (los nombres exactos de las escenas).",
   "Blueprint del menú: **{N:Au démarrage}** → **{N:Charger les variables depuis un fichier}**.",
   "**{N:Quand un élément d'interface change}** (Objeto **menu**) → **{N:Si une variable…}** (Variable **nivel_max**, Comparación **es mayor que**, Valor `=menu.progression`) → Verdadero: **{N:Aller à la scène (par son nom)}** (Nombre de la escena `=menu.texte`). Falso: **{N:Afficher une fenêtre d'alerte}** («¡Todavía no está desbloqueado!»).",
   "Al final del nivel 1: **{N:Si une variable…}** (**nivel_max** es menor que **2**) → Verdadero: **{N:Modifier une variable}** (**nivel_max**, **2**) → **{N:Sauvegarder les variables dans un fichier}**. Lo mismo con **3** al final del nivel 2."]]]],
  ["tip", "`=menu.progression` es el número de la línea tocada (0 para la primera), `=menu.texte` su texto. Mira también [Guardar los puntos al cerrar el juego](guide:faire-sauvegarde)."],

  ["h2", "¿Cómo hago las estrellas de fin de nivel (★★★)?", "etoiles-fin-niveau"],
  ["bloc", [["ol", [
   "En la escena del final: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Étoiles}**, llamado **estrellas**.",
   "**{N:Réglages et style…}**: **{N:Nombre d'étoiles}** **3**, **{N:Étoiles allumées au départ}** **0**, y desmarca **{N:Le joueur peut toucher les étoiles (pour noter)}**.",
   "Blueprint: **{N:Au démarrage}** → **{N:Définir la progression}** (Objeto **estrellas**, Nuevo progreso `=score / 10`).",
   "Aquí, 10 puntos = 1 estrella, 30 puntos = 3 estrellas (nunca más que el número de estrellas). Cambia el 10 para tu juego."]]]],

  ["h2", "¿Cómo hago una lista desplegable (dificultad, idioma)?", "liste-deroulante"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Liste de choix}**. En el juego, el jugador la toca: la lista se abre en grande y elige una opción.",
   "**{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**: Fácil, Normal, Difícil. **{N:Choix au départ (0 = le 1er, -1 = aucun)}**: la que se ve al principio.",
   "Lo más sencillo: **{N:Variable qui reçoit la valeur (facultatif)}** → **{N:Nouvelle variable…}** (p. ej. **mode**). Recibe el texto elegido. Para reaccionar: **{N:Selon la valeur}** (Valor a comprobar `=mode`, Caso 1 **Fácil**, Caso 2 **Normal**, Caso 3 **Difícil**).",
   "Para el idioma del juego: opciones **fr**, **en**, **es**… y la variable **langue**: las frases escritas en varios idiomas siguen esta elección ([Escribir un texto en varios idiomas](guide:faire-langues)).",
   "Para cambiar la lista durante el juego: **{N:Changer les choix d'une liste}** (opciones separadas por comas)."]]]],

  ["h2", "¿Cómo hago pestañas (Opciones / Sonido / Controles)?", "onglets"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Onglets}**. **{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**: Opciones, Sonido, Controles.",
   "Pon un **{N:Panneau}** por pestaña (misma categoría), llamados **p_opciones**, **p_sonido**, **p_controles**.",
   "Mete tus botones y textos en su panel: en la lista de objetos del panel de la izquierda, mantén pulsado el objeto y luego arrástralo sobre el panel (se convierte en su hijo).",
   "En las **{N:Réglages et style…}** de las pestañas → **{N:Le panneau de chaque onglet (un nom d'objet par ligne, dans le même ordre)}**: p_opciones, p_sonido, p_controles.",
   "En el juego, al tocar una pestaña se ve su panel y se esconden los demás. No hace falta añadir ningún nodo."]]]],

  ["h2", "¿Cómo hago una casilla para marcar o una opción única?", "case-a-cocher-choix-unique"],
  ["bloc", [["ul", [
   "**{N:Case à cocher}**: sí / no (p. ej. «Música»). **{N:Choix unique}**: varias opciones, solo una encendida (Fácil / Normal / Difícil). Las dos están en **{N:Ajouter}** → **{N:Éléments d'interface}**.",
   "En **{N:Réglages et style…}**: **{N:Variable qui reçoit la valeur (facultatif)}**. La casilla pone **1** (marcada) o **0**; la opción única pone el texto de la opción (escrito en **{N:Les choix (un par ligne)}**).",
   "Para reaccionar: **{N:Si une variable…}** (casilla: igual a **1**), **{N:Selon la valeur}** (opción única), o el evento **{N:Quand un élément d'interface change}**.",
   "La variable cambia cuando el jugador toca el elemento: dale el mismo valor de inicio que el elemento. Lo mismo con un interruptor: [Un interruptor ON / OFF](guide:faire-interrupteur)."]]]],

  ["h2", "¿Cómo hago un indicador redondo (tiempo de recarga)?", "jauge-ronde"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Jauge ronde}**, llamado **recarga**. **{N:Réglages et style…}**: **{N:Valeur mini}** **0**, **{N:Valeur maxi}** **100**.",
   "Blueprint: **{N:À chaque image}** → **{N:Ajouter à une variable}** (Variable **charge**, Valor a sumar **1**) → **{N:Définir la progression}** (Objeto **recarga**, Nuevo progreso `=charge`).",
   "Al disparar: **{N:Au clic sur un objet}** (tu botón) → **{N:Si une variable…}** (**charge** vale al menos **100**) → Verdadero: dispara y luego **{N:Modifier une variable}** (**charge**, **0**).",
   "El indicador nunca pasa de su valor máximo. Para una recarga más rápida, suma **2** en vez de **1**."]]]],

  ["h2", "¿Cómo pongo un botón en gris (todavía no disponible)?", "griser-bouton"],
  ["bloc", [["ul", [
   "El nodo **{N:Activer / désactiver un élément}**: Objeto **comprar**, El elemento pasa a **{N:Désactiver (grisé)}**. **{N:Activer}** hace que se pueda usar otra vez, **{N:L'inverse de maintenant}** lo cambia.",
   "Ejemplo: **{N:Quand une variable change}** (**monedas**) → **{N:Si une variable…}** (**monedas** es menor que **10**) → Verdadero: desactivar; Falso: activar.",
   "En gris desde el principio: **{N:Réglages et style…}** → **{N:Désactivé (grisé, ne réagit pas)}**. Un **{N:Bouton avec texte}** también puede tener una **{N:Image quand il est désactivé}**.",
   "En gris, ya no reacciona nada: ni sonido, ni vibración, y **{N:Au clic sur un objet}** (como los otros eventos de toque) no arranca."]]]],

  ["h2", "¿Cómo muestro una ventana de mensaje (alerta)? ¿Y para Sí / No?", "fenetre-alerte"],
  ["bloc", [["ul", [
   "El nodo **{N:Afficher une fenêtre d'alerte}**: un título, un mensaje y **un solo botón** (OK al principio, puedes cambiar su texto).",
   "El juego se pausa mientras se ve la ventana (es un ajuste del nodo). El resto de la cadena arranca cuando el jugador toca el botón.",
   "Para **Sí / No**: **{N:Poser un choix}** (dos respuestas, un camino para cada una), mira [Hacer una pregunta con 2 respuestas](guide:faire-question). O tu propia ventana con dos **{N:Bouton avec texte}** en un HUD, como [el menú de pausa](guide:faire-pause)."]]]],

  ["h2", "¿Cómo hago vibrar el teléfono?", "vibrer"],
  ["bloc", [["ul", [
   "El nodo **{N:Vibration}**: la duración en milisegundos (**100** = un toquecito, **1000** = 1 segundo). Ejemplo: **{N:Quand un objet touche un tag}** (**heroe**, **enemigo**) → **{N:Vibration}** (**200**).",
   "Para un elemento de interfaz: **{N:Réglages et style…}** → **{N:Vibration quand on le touche}**.",
   "En **{N:Menu}** → **{N:Créer le jeu}**, la casilla **{N:Autoriser les vibrations du jeu}** tiene que seguir marcada (lo está al principio). Un teléfono sin vibrador no hace nada."]]]],

  ["h2", "¿Cómo hago que el tiempo vaya más lento (cámara lenta)?", "ralenti"],
  ["bloc", [["ul", [
   "El nodo **{N:Vitesse du jeu (ralenti)}**: **0.5** = el doble de lento, **1** = normal, **2** = el doble de rápido.",
   "Ejemplo: **{N:Vitesse du jeu (ralenti)}** (**0.3**) → **{N:Attendre}** (**1**) → **{N:Vitesse du jeu (ralenti)}** (**1**).",
   "Vuelve a poner **1** después: la velocidad se queda hasta que la cambies. **{N:Changer de scène}** y **{N:Recommencer la scène}** también la vuelven a poner a **1**.",
   "Para un golpe muy corto (un puñetazo, una explosión): **{N:Arrêt sur image (impact)}**, por ejemplo **0.06** segundos. El juego recupera su velocidad solo."]]]],

  ["h2", "¿Cómo cambio la pantalla de inicio del juego?", "ecran-demarrage"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Écran de démarrage du jeu}**. O **{N:Menu}** → **{N:Créer le jeu}** → la parte **{N:Écran de démarrage du jeu}** → **{N:Créer ou modifier…}**.",
   "Tú eliges: **{N:Image}** (fondo, logo), **{N:Titre et texte}**, **{N:Entrée, sortie et filtre}**, **{N:Son et durée}** (música), **{N:Fait avec Yop2D Next (au choix)}**. Todo se guarda solo.",
   "Se ve cuando arranca el **juego creado** (APK, Google Play, juego web), antes de la primera escena, pero no con **{N:Jouer}**: para verla, el botón **▶ {N:Voir}**. **{N:Ne pas en avoir}** la quita.",
   "No es la pantalla de título con un botón Jugar: para esa, mira [Una pantalla de título](guide:faire-ecran-titre)."]]]],

  ["tip", "Para pasar de una pantalla a otra: [Cambiar de escena](guide:faire-changer-scene), [Una transición entre dos escenas](guide:faire-transition), [Pasar al nivel siguiente](guide:faire-niveau-suivant), [Una pantalla de ajustes](guide:faire-reglages), [Un deslizador y su valor](guide:faire-curseur)."]
 ]
}
