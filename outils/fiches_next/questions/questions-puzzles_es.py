T = {
 "titre_page": "Preguntas sobre puzles, cartas y juegos por turnos | Yop2D Next",
 "description": "Alinear 3, memoria, cartas, unir puntos, tirar un dado, juegos por turnos, un jugador ordenador, niebla de guerra, casillas hexagonales: en Yop2D Next.",
 "h1": "Preguntas sobre puzles, cartas y juegos por turnos",
 "carte": ["Puzles, cartas y juegos por turnos", "Alinear 3, memoria, cartas, dados, estrategia…"],
 "blocs": [
  ["p", "Yop2D Next tiene nodos ya hechos para juegos de puzles, juegos de cartas y juegos de estrategia. Los nombres en **negrita** son los que ves en la pantalla."],
  ["tip", "¿Una palabra que no entiendes? Mira [Las palabras de Yop2D](guide:glossaire)."],
  ["h2", "¿Cómo hago un juego de alinear 3 (como Candy Crush)?", "aligner-3"],
  ["bloc", [["ol", [
   "Pon un objeto que será el tablero (un **{N:Carré}**, por ejemplo) y algunos objetos modelo: las piezas (al menos 3, una por color), fuera de la pantalla.",
   "**{N:Au démarrage}** → **{N:Remplir la grille}**: Objeto = el tablero, el número de columnas y de filas, y los nombres de las piezas separados por comas. Al principio nunca hay tres en línea.",
   "**{N:Doigt appuyé}** → **{N:Jouer sur la grille (aligner 3)}** (Objeto = el tablero). El jugador cambia dos piezas vecinas; las piezas alineadas desaparecen y las otras caen.",
   "Una salida se activa por cada pieza alineada (para sumar puntos) y otra cuando termina la jugada (para contar las jugadas). Un botón «Mezclar»: **{N:Mélanger la grille}**."]]]],
  ["tip", "Para ver un juego completo: **{N:Accueil}** → **{N:Exemples de jeux}** → «Candy match»."],
  ["h2", "¿Cómo hago un juego de memoria (encontrar las parejas)?", "memory"],
  ["bloc", [["ul", [
   "Cada carta = una imagen (su cara) con el tag «carte». Pon encima una imagen de su dorso, con el tag «dos», y elige la carta como su **{N:Objet Parent}** (Inspector, parte **{N:Pour les nœuds (tag, parent)}**).",
   "**{N:Au démarrage}** → **{N:Mélanger les places}** sobre «# carte»: las cartas cambian de sitio y sus dorsos las siguen.",
   "**{N:Au clic sur un objet}** sobre «# dos» → **{N:Visibilité}** (el objeto implicado, no): la carta se da la vuelta. Luego unas variables recuerdan la primera carta para compararla con la segunda.",
   "Lo más fácil: abre el ejemplo ya hecho **{N:Accueil}** → **{N:Exemples de jeux}** → «Memory cards» y mira su **{N:Blueprint}**."]]]],
  ["h2", "¿Cómo hago un juego de cartas (póquer, robar cartas, elegir cartas)?", "jeu-cartes"],
  ["bloc", [["ul", [
   "Cada carta = una imagen con el tag de la baraja («paquet»). Dale su **valor** (de 2 a 14, el As es 14) y su **palo** (un número por palo) con **{N:Modifier une statistique}**.",
   "**{N:Piocher des cartes}** llena la mano del jugador hasta el número que quieras y pone las cartas en fila.",
   "**{N:Ranger les cartes}** vuelve a ordenar la mano; las cartas elegidas (tag «choisie») suben un poco.",
   "**{N:Combinaison de cartes (poker)}** mira las cartas elegidas y sale por la salida correcta: pareja, trío, escalera, color, full…",
   "Ejemplo completo: **{N:Exemples de jeux}** → «Ases y comodines»."]]]],
  ["h2", "¿Cómo hago un juego de «unir los puntos»?", "relier-points"],
  ["bloc", [["ol", [
   "Pon un objeto que será la cuadrícula (un **{N:Carré}**) y puntos encima: formas **{N:Rond}** con el tag «point». Dos puntos del **mismo color** forman una pareja.",
   "**{N:Doigt appuyé}** → **{N:Relier les points}**: Objeto = la cuadrícula, el número de columnas y de filas.",
   "El jugador tira de un cable desde un punto hasta su gemelo, casilla a casilla. Una salida se activa por cada pareja unida y otra cuando todo está unido (¡siguiente nivel!)."]]]],
  ["tip", "Ejemplo completo: **{N:Exemples de jeux}** → «Une los puntos»."],
  ["h2", "¿Cómo tiro un dado?", "lancer-de"],
  ["bloc", [["ol", [
   "Crea una variable «dice» (**{N:Nouvelle variable}**).",
   "Un botón «Tirar»: **{N:Au clic sur un objet}** → **{N:Modifier une variable}** «dice» = `=random(1, 6)`: un número del 1 al 6, el 6 incluido.",
   "**{N:Modifier un texte}** = `=dice` para mostrar el resultado.",
   "Para mover un peón ese número de casillas: **{N:Répéter}** (número de veces `=dice`) → cada vez → **{N:Déplacer le pion d'une case}**."]]]],
  ["tip", "Un modelo ya hecho: **{N:Accueil}** → **{N:Comment faire ?}** → «Si / Si no: tirar un dado»."],
  ["h2", "¿Cómo hago un juego por turnos (estrategia)?", "tour-par-tour"],
  ["bloc", [["ol", [
   "Pon un **{N:Décor en tuiles}** (el mapa) y tus unidades: tag «joueur» para las tuyas, «ennemi» para las otras.",
   "**{N:Au démarrage}** → **{N:Donner une fiche d'unité}** para cada unidad (vida, ataque, movimiento…) y luego **{N:Passer au tour suivant}** (equipos «joueur,ennemi»).",
   "Al tocar una unidad: **{N:Si c'est le tour de…}** «joueur» → **{N:Sélectionner l'objet}** → **{N:Montrer les cases accessibles}**.",
   "Al tocar el mapa: **{N:Si la case est accessible}** → **{N:Aller à la case (chemin)}**. Luego **{N:Attaquer}**, **{N:Marquer comme ayant joué}** y **{N:Passer au tour suivant}**.",
   "Al principio de cada turno, el **{N:Quand un événement est appelé}** «tour_joueur» o «tour_ennemi» se activa solo: ahí es donde haces jugar a cada equipo."]]]],
  ["tip", "Todos estos nodos están en la categoría **{N:Tour par tour (stratégie)}**. Ejemplo paso a paso: **{N:Exemples de jeux}** → «Tactics tutorial»."],
  ["h2", "¿Cómo hago que el ordenador juegue en un juego por turnos?", "ordinateur-joue"],
  ["bloc", [["ul", [
   "En el **{N:Quand un événement est appelé}** «tour_ennemi»: **{N:Jouer comme un ordinateur (IA)}** sobre la unidad enemiga, con los tags de los enemigos a los que apuntar («joueur»).",
   "La unidad elige sola la mejor casilla y va allí. Elige su estilo: agresivo, prudente o defensivo.",
   "Cuando ha llegado, el objetivo elegido pasa a ser el objeto implicado: conecta **{N:Attaquer}** (la unidad ataca al objeto implicado) y luego **{N:Passer au tour suivant}**.",
   "La unidad necesita una ficha (**{N:Donner une fiche d'unité}**): el ordenador usa su movimiento y su alcance."]]]],
  ["h2", "¿Cómo hago una niebla de guerra?", "brouillard"],
  ["bloc", [["ul", [
   "**{N:Mettre à jour le brouillard de guerre}**: las casillas que tu equipo no ve se vuelven oscuras y los enemigos escondidos desaparecen.",
   "Escribe el tag de tu equipo («joueur») y el tag de los enemigos que hay que esconder («ennemi»). Cada unidad ve 3 casillas a su alrededor (puedes cambiarlo).",
   "Vuelve a usar este nodo al principio de cada turno y después de cada movimiento.",
   "**{N:Enlever le brouillard de guerre}** muestra todo el mapa (al final de la partida, por ejemplo)."]]]],
  ["h2", "¿Cómo doy estadísticas a las unidades (ataque, defensa, munición)?", "statistiques"],
  ["bloc", [["ul", [
   "**{N:Donner une fiche d'unité}** (debajo de **{N:Au démarrage}**): vida, ataque, defensa, movimiento y alcance. Puedes leerlas en cualquier sitio, por ejemplo `=archer.attaque`.",
   "Una estadística tuya (munición, maná, armadura…): **{N:Modifier une statistique}** le suma, le resta o le da un valor. Se crea sola.",
   "Para comprobarla: **{N:Si la statistique…}** (por ejemplo «munición mayor que 0» antes de disparar).",
   "**{N:Attaquer}** usa estas fichas solo: daño = el ataque del atacante menos la defensa del objetivo."]]]],
  ["h2", "¿Cómo hago casillas hexagonales o isométricas (rombos)?", "hexagones"],
  ["bloc", [["ul", [
   "Con un **{N:Décor en tuiles}**: tócalo y luego, en el Inspector, **{N:Configurer les tuiles}** → **{N:Forme des cases}**: **{N:Carrées}**, **{N:Hexagones (plat en haut)}**, **{N:Hexagones (pointe en haut)}** o **{N:Losanges (vue iso)}**.",
   "Sin decorado de casillas: **{N:Au démarrage}** → **{N:Forme de la grille (hexagones, isométrique)}**, y pon tú mismo las imágenes de tus casillas.",
   "Después, todos los nodos de cuadrícula siguen la forma elegida: **{N:Montrer les cases accessibles}**, **{N:Aller à la case (chemin)}**, **{N:Déplacer le pion d'une case}**, **{N:Placer sur une case (colonne, ligne)}**…"]]]],
  ["tip", "¿No encuentras un nodo? En el **{N:Blueprint}**, mira las categorías **{N:Puzzles et cartes}** y **{N:Tour par tour (stratégie)}**, o lee [Mi juego no funciona](guide:depannage)."]
 ]
}
