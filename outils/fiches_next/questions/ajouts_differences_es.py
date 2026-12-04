# Ajouts à la page « Quelle différence entre… ? » (differences) : español (misma forma que T["en"] en ajouts_differences.py ; los {N:...} se quedan igual).
T = {
 "blocs": [
  ["h2", "¿{N:Au démarrage}, {N:À chaque image} o {N:À chaque nouvelle scène}?", "demarrage-chaque-image"],
  ["bloc", [["ul", [
    "**{N:Au démarrage}**: **una vez**, cuando empieza la escena (y otra vez después de **{N:Recommencer la scène}**). Por ejemplo: puntuación a 0, música, colocar a los enemigos.",
    "**{N:À chaque image}**: **sin parar**, unas 60 veces por segundo. Por ejemplo: un texto que sigue al dedo, comprobar si `vies <= 0`. Nunca pongas ahí un sonido, una música ni la creación de objetos.",
    "**{N:À chaque nouvelle scène}**: cada vez que se abre una escena, también en el **HUD**, que se queda abierto de una escena a otra. Por ejemplo: en el HUD, poner el cronómetro a cero en cada nivel. En una escena normal, basta con **{N:Au démarrage}**.",
    "Para hacer algo de vez en cuando (cada 2 segundos): **{N:Répéter}**."]]]],
  ["h2", "¿{N:Condition}, {N:Si une variable…} o {N:Si / Sinon}?", "condition-si-variable-si-sinon"],
  ["bloc", [["ul", [
    "**{N:Si une variable…}**: el más sencillo. Eliges la variable, la comparación en una lista (es al menos, es como mucho, es igual a…) y el número: no hay nada que escribir. Por ejemplo: si `vies` es como mucho 0 → **Verdadero** → perdido. Solo compara números.",
    "**{N:Condition}**: **escribes** tú la comparación, con todo lo que permite una fórmula: `score >= 10`, `player.x > 500`, `prenom = \"Léa\"`. Salidas **Verdadero**, **Falso** y **Después** (luego, en los dos casos).",
    "**{N:Si / Sinon}**: **dos** condiciones seguidas: **Si** la 1.ª es verdadera; si no, **Si no, si** la 2.ª es verdadera; si no, **Si no**. Por ejemplo: medalla de oro, plata o bronce según la puntuación.",
    "Una salida por cada número (1, 2, 3…), hasta 6 casos: **{N:Selon la valeur}**."]]]],
  ["h2", "¿{N:Déplacer un objet}, {N:Glisser vers}, {N:Pousser un objet}, {N:Pousser selon un angle} o {N:Pousser (force physique)}?", "deplacer-glisser-pousser"],
  ["bloc", [["ul", [
    "**{N:Déplacer un objet}**: **teletransporta** el objeto de golpe a X, Y. Por ejemplo: volver a poner al jugador en la salida.",
    "**{N:Glisser vers}**: lo lleva **con suavidad** a X, Y, durante el tiempo elegido; los nodos siguientes no esperan. Por ejemplo: un menú que entra deslizándose en la pantalla. Estos dos atraviesan las paredes.",
    "**{N:Pousser un objet}**: lo mueve **un pasito** (X e Y se suman a su posición); un personaje se para contra las paredes. Repítelo (**{N:Doigt maintenu sur un objet}**, **{N:À chaque image}**) para avanzar. Por ejemplo: una flecha en pantalla que mueve al héroe.",
    "**{N:Pousser selon un angle}**: lo **lanza** en una dirección (0 = derecha, 90 = abajo, 180 = izquierda, 270 = arriba): se desliza, frena y luego se para; una pared también lo para. Un objeto que no caía no empieza a caer. Por ejemplo: un muelle que lanza al jugador en diagonal.",
    "**{N:Pousser (force physique)}**: solo para un objeto **{N:Physique réaliste}**: una fuerza de verdad. «Un golpe» = un empujón al instante (una patada); «Empuje continuo» = para repetir en cada fotograma (cohete, viento)."]]]],
  ["h2", "¿{N:Arrêter l'objet}, {N:Stopper les mouvements} o {N:Arrêter le mouvement}?", "arreter-stopper"],
  ["bloc", [["ul", [
    "**{N:Arrêter l'objet}**: corta de golpe su velocidad y sus empujones, y también **{N:Avancer en continu}**, **{N:Poursuivre un objet}** y **{N:Fuir un objet}**. Por ejemplo: un enemigo congelado por un hechizo de hielo.",
    "**{N:Stopper les mouvements}**: todo eso, **más** **{N:Aller vers un objet (chemin)}**, **{N:Faire tourner l'objet en continu}** y **{N:Jouer le mouvement (étapes)}**. El más completo. Por ejemplo: congelarlo todo cuando se pierde la partida.",
    "**{N:Arrêter le mouvement}**: para **solo** **{N:Jouer le mouvement (étapes)}** (un movimiento hecho con **{N:Créer un mouvement}**). Por ejemplo: parar un puente que se mueve cuando se toca un botón.",
    "Ninguno de los tres para **{N:Suivre le parcours}** (usa **{N:Arrêter le parcours}**) ni **{N:Glisser vers}**. El comportamiento (joystick, **{N:Patrouille (va-et-vient)}**…) sigue: para cambiarlo, **{N:Changer le comportement}**."]]]],
  ["h2", "¿{N:Nombre aléatoire} (nodo), {N:Nombre au hasard} (cable verde) o random()?", "nombre-aleatoire-hasard"],
  ["bloc", [["ul", [
    "**{N:Nombre aléatoire}** (categoría **{N:Variables & Inventaire}**): un nodo que pone un número al azar **en una variable**. Por ejemplo: tirar un dado, `random(1, 6)` en la variable `de`.",
    "`random(1, 6)`: para escribir **en cualquier fórmula**, con el signo =: `=random(1, 6)`. Por ejemplo: la X de una moneda, `=random(0, 800)`.",
    "**{N:Nombre au hasard}** (categoría **{N:Valeurs (fils verts)}**): un nodo verde (un valor) que se conecta a un ajuste con **{N:Brancher une valeur}**, sin escribir nada. Saca un número nuevo cada vez.",
    "Los tres dan **números enteros**, con los dos límites incluidos: `random(1, 6)` da 1, 2, 3, 4, 5 o 6."]]]],
  ["h2", "¿{N:Transparence}, {N:Fondu} o {N:Fondu de l'écran}?", "transparence-fondu"],
  ["bloc", [["ul", [
    "**{N:Transparence}**: cambia la transparencia de un objeto **de golpe** (0 = invisible, 1 = normal). Por ejemplo: un fantasma a 0.5.",
    "**{N:Fondu}**: lo mismo **con suavidad**, durante el tiempo elegido; los nodos siguientes no esperan. Por ejemplo: un título que desaparece en 1 segundo.",
    "**{N:Fondu de l'écran}**: **toda la pantalla** se funde hacia un color, o vuelve; sigue de una escena a otra. Por ejemplo: un fundido a negro entre dos niveles.",
    "Un objeto hecho invisible con **{N:Transparence}** o **{N:Fondu}** **sigue recibiendo los toques**: para ocultarlo de verdad, **{N:Visibilité}**.",
    "Con una forma (círculo, estrella…): **{N:Transition de l'écran (rond, étoile…)}** o **{N:Changer de scène avec transition}**."]]]],
  ["h2", "¿{N:Objet Parent}, {N:Lier deux objets}, {N:Relier deux objets} (física) o {N:Attacher deux objets (3D)}?", "parent-lier-relier-attacher"],
  ["bloc", [["ul", [
    "**{N:Objet Parent}** (Inspector, parte **{N:Pour les nœuds (tag, parent)}**): el objeto se vuelve **hijo** de otro y lo sigue a todas partes, en el editor y en el juego; se oculta con él. También: mantén pulsado su nombre en la lista de objetos y arrástralo sobre el padre. Por ejemplo: un sombrero sobre un personaje.",
    "**{N:Lier deux objets}** (categoría **{N:Objets (créer, détruire, tirer)}**): lo mismo, **durante el juego**: el objeto A se vuelve hijo de B (lo sigue y gira con él). Por ejemplo: el héroe recoge una espada, que luego lo sigue. Ajuste **Acción** «Separar: A ya no sigue a nadie» para soltarlo.",
    "**{N:Relier deux objets}** (categoría **{N:Physique}**): una unión **física** de verdad, en 2D (bisagra, barra, muelle, cuerda, rueda…), entre objetos **{N:Physique réaliste}**: se balancean, tiran, rebotan. Por ejemplo: un péndulo, un puente de tablas. **{N:Couper une liaison}** la deshace.",
    "**{N:Attacher deux objets (3D)}**: lo mismo en **3D** (bisagra, rótula, muelle, soldado), con objetos físicos 3D; **{N:Détacher (3D)}** los separa. Por ejemplo: una puerta que se balancea. Para sujetar un objeto en la mano: **{N:Accrocher à une main (3D)}**."]]]],
  ["h2", "¿{N:Mettre le jeu en pause}, {N:Vitesse du jeu (ralenti)} o {N:Arrêt sur image (impact)}?", "pause-ralenti-arret"],
  ["bloc", [["ul", [
    "**{N:Mettre le jeu en pause}**: la escena se para (movimientos, temporizadores, música) hasta **{N:Reprendre le jeu}** (o un cambio de escena). Los botones de pausa van en un HUD. Por ejemplo: un menú de pausa, mira [Un menú de pausa](guide:faire-pause).",
    "**{N:Vitesse du jeu (ralenti)}**: todo el juego va más lento o más rápido (1 = normal, 0.5 = cámara lenta, 2 = el doble de rápido) y **se queda así** hasta que vuelvas a poner 1, o hasta un cambio de escena. Por ejemplo: cámara lenta cuando el héroe salta por encima del jefe.",
    "**{N:Arrêt sur image (impact)}**: congela (casi) todo el juego un **momento muy corto**, y luego el juego sigue **solo**. Por ejemplo: 0.06 segundos cuando explota un enemigo, para que el golpe tenga más fuerza."]]]],
  ["h2", "¿Variable del juego, de la escena o del objeto?", "variable-jeu-objet"],
  ["bloc", [["ul", [
    "**Variable del juego** (**{N:VARIABLES DU JEU}**, o **{N:Nouvelle variable…}** en los ajustes de un nodo): **un solo valor** para todo el juego, que se guarda de una escena a otra. Por ejemplo: `score`, `vies`.",
    "**Variable de la escena** (**{N:Nouvelle variable}** → **{N:De cette scène}**): solo existe en esta escena y **vuelve a su valor inicial cada vez que se abre la escena**. Por ejemplo: el número de enemigos que vencer en este nivel.",
    "**Variable del objeto**: **cada objeto tiene la suya**, y cada copia también. Por ejemplo: la `vie` (vida) de cada enemigo. Se crea con un nodo: **{N:Donner de la vie à l'objet}** (`vie`), **{N:Modifier une statistique}** (el nombre que quieras) o **{N:Donner les valeurs d'une ligne (tableau)}**.",
    "Para crearla sin nodo: toca el objeto y luego, en el Inspector, **{N:Pour les nœuds (tag, parent)}** → **{N:VARIABLES DE L'OBJET}** → **{N:Ajouter une variable}** (nombre, tipo, valor inicial).",
    "Para leerla en una fórmula: el nombre del objeto, un punto y luego la variable: `=ennemi.vie`, o `=implique.vie` para el objeto implicado (el objeto tocado).",
    "Para cambiarla: **{N:Modifier une statistique}**; para comprobarla: **{N:Si la statistique…}**. Mira también [Crear y usar una variable](guide:faire-variable).",
    "**{N:Ajouter à une variable}** y **{N:Modifier une variable}** también la cambian: en la lista **{N:Variable}**, elígela en el grupo **{N:Variables des objets (colonnes des tableaux…)}** y apunta al objeto en **{N:①  Sur quoi ?}**."]]]],
  ["h2", "¿{N:Sauvegarder l'état} o {N:Sauvegarder les variables dans un fichier}?", "sauvegarder-etat-fichier"],
  ["bloc", [["ul", [
    "**{N:Sauvegarder l'état}**: un **punto de control** durante el juego. Guarda en memoria los objetos de la escena y las variables del juego; **{N:Restaurer l'état}** lo deja todo como estaba en ese momento. Solo un punto de control a la vez, y todo se pierde al cerrar el juego. Por ejemplo: una bandera en mitad del nivel.",
    "**{N:Sauvegarder les variables dans un fichier}**: escribe las variables **en el teléfono**: siguen ahí cuando el jugador vuelve a abrir el juego. **{N:Charger les variables depuis un fichier}** las recupera. La posición de los objetos no se guarda. Por ejemplo: el récord, el nivel alcanzado.",
    "Cómo hacerlo: [Guardar la puntuación](guide:faire-sauvegarde)."]]]],
  ["h2", "¿{N:Tombe et rebondit} o {N:Physique réaliste}?", "tombe-physique-realiste"],
  ["bloc", [["ul", [
    "**{N:Tombe et rebondit}** (en **{N:⚙ Comportement de l'objet}**): sencillo y ligero. El objeto cae recto hacia abajo, rebota más o menos (**{N:Rebond}**, **{N:Gravité}**) y se para sobre los objetos **{N:Sol / mur}**. No gira ni rueda. Por ejemplo: una fruta que cae, una moneda que rebota.",
    "**{N:Physique réaliste}**: como en la vida real. El objeto rueda, gira, se apila, empuja a los demás. Ajustes: **{N:Type d'objet}**, **{N:Matière}** (madera, hielo, goma…), **{N:Poids}**, **{N:Rebond}**… Por ejemplo: una pila de cajas que se derrumba.",
    "Solo los objetos **{N:Physique réaliste}** funcionan con **{N:Relier deux objets}**, **{N:Pousser (force physique)}**, **{N:Explosion (souffle physique)}** y **{N:Au choc (physique)}**."]]]]
 ]
}
