T = {
 "titre_page": "Preguntas sobre el personaje y los controles | Yop2D Next",
 "description": "Joystick, botón de acción, correr, doble salto, dos jugadores, mando, personaje por piezas, retrato que habla, punto de control, trampolín: respuestas de Yop2D Next.",
 "h1": "Preguntas sobre el personaje y los controles",
 "carte": ["Preguntas sobre el personaje", "Joystick, botones, doble salto, mando, punto de control…"],
 "blocs": [
  ["p", "Tu héroe, sus controles en la pantalla y sus movimientos: aquí tienes las preguntas más frecuentes. Los ajustes del héroe están en **{N:⚙ Comportement de l'objet}** (mira [Preguntas sobre el Comportamiento](guide:questions-comportement))."],
  ["tip", "¿Una palabra que no entiendes? Mira [Las palabras de Yop2D](guide:glossaire)."],
  ["h2", "¿Cómo añado un joystick?", "ajouter-joystick"],
  ["bloc", [["ul", [
    "Botón **{N:Ajouter}** (+) → **{N:Interactifs}** → **{N:Joystick}** y luego **{N:Ajouter}**. Colócalo abajo a la izquierda de la pantalla.",
    "Tu héroe tiene que ser un **{N:Personnage de plateforme}** o un **{N:Personnage vu de dessus}**, con **{N:Commandes}** en **{N:Joystick}**: lo sigue solo, no hace falta ningún nodo.",
    "En 3D, el **{N:Personnage à la 3e personne}** ya tiene su joystick en la pantalla. Para otro objeto 3D: el nodo **{N:Déplacer au joystick (3D)}**.",
    "Para tus propios nodos: **{N:Si joystick}**, o las fórmulas `=joystick.x` y `=joystick.y` (de -1 a 1)."]]]],
  ["h2", "¿Cómo añado un botón de acción (disparar, saltar)?", "bouton-action"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton d'action}**: un botón redondo, como en un mando. Ponle un nombre, por ejemplo **shoot**.",
    "En el **{N:Blueprint}**: **{N:Au clic sur un objet}** (Objeto **shoot**) → lo que quieras: **{N:Tirer un objet}**, **{N:Jouer un son}**…",
    "Para disparar sin parar mientras el dedo se queda encima: **{N:Doigt maintenu sur un objet}** → **{N:Pas plus d'une fois toutes les…}** (0,3 segundos) → **{N:Tirer un objet}**.",
    "Para saltar, no hace falta ningún nodo: [Saltar con un botón](guide:faire-sauter-bouton). Para disparar: [Disparar un proyectil](guide:faire-tirer)."]]]],
  ["h2", "¿Cómo hago que el héroe corra mientras se mantiene un botón?", "courir"],
  ["bloc", [["ol", [
    "Coloca un **{N:Bouton d'action}** y llámalo **run**.",
    "**{N:Doigt maintenu sur un objet}** (run) → **{N:Changer le comportement}** (tu héroe, **{N:Vitesse}**: **{N:Rapide}**).",
    "**{N:Fin de clic}** → **{N:Changer le comportement}** (tu héroe, **{N:Vitesse}**: **{N:Normale}**): cuando el dedo se levanta, vuelve a caminar.",
    "Para velocidades más finas (barro, bonus): **{N:La vitesse suit une variable (en %)}**, en **{N:⚙ Comportement de l'objet}**."]]]],
  ["h2", "¿Cómo hago un doble salto?", "double-saut"],
  ["bloc", [["ol", [
    "El héroe (**hero**): **{N:Personnage de plateforme}**, con un botón **jump** en **{N:Bouton pour sauter}** (mira [Saltar con un botón](guide:faire-sauter-bouton)). Este ajuste hace el primer salto.",
    "Crea una variable **saltos**: **{N:Nombre entier}**, valor inicial 0.",
    "**{N:Au clic sur un objet}** (jump) → **{N:Si au sol}** (hero) → salida Falso → **{N:Si une variable…}** (saltos igual a 0) → salida Verdadero → **{N:Impulsion (saut)}** (hero, -15) → **{N:Modifier une variable}** (saltos = 1).",
    "**{N:À chaque image}** → **{N:Si au sol}** (hero) → salida Verdadero → **{N:Modifier une variable}** (saltos = 0): de vuelta en el suelo, puede saltar dos veces otra vez."]]]],
  ["h2", "¿Cómo juegan dos jugadores en la misma tableta?", "deux-joueurs"],
  ["bloc", [["ul", [
    "Héroe 1: **{N:Commandes}** en **{N:Joystick}**, con un **{N:Joystick}** a la izquierda de la pantalla.",
    "Héroe 2: **{N:Commandes}** en **{N:Boutons}**, con sus botones a la derecha: **{N:Bouton gauche}**, **{N:Bouton droite}**, **{N:Bouton pour sauter}**…",
    "Cada jugador pone los dedos en su lado: funciona con varios dedos a la vez.",
    "Yop2D Next todavía no puede unir un segundo joystick a un segundo héroe: los héroes en **{N:Joystick}** siguen todos al primero."]]]],
  ["h2", "¿Cómo juego con un mando?", "manette"],
  ["bloc", [["ul", [
    "Conecta el mando (cable USB o Bluetooth): no hay nada que ajustar, funciona enseguida, en 2D y en 3D.",
    "La palanca izquierda o la cruceta hacen lo mismo que el joystick de la pantalla: el héroe en **{N:Joystick}** las sigue.",
    "Botón A = saltar, B = acción, X = correr: hacen como un dedo sobre los botones de tu juego cuyo nombre empieza por **jump** (o saut), **action**, **run** (o courir). B también lanza el evento **{N:Au bouton Action}**.",
    "En 3D, la palanca derecha gira la cámara."]]]],
  ["h2", "¿Cómo hago un personaje por piezas que camina?", "personnage-morceaux"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Outils}** → **{N:Atelier personnage}**.",
    "**{N:Nouveau : découper mon image (une seule image)}** (un personaje visto de lado), o **{N:Nouveau : j'ai déjà les morceaux (une image par morceau)}**.",
    "Recorta las piezas con el dedo (cabeza, cuerpo, brazos, piernas) y luego coloca los círculos en las articulaciones: **{N:Poser pour moi}** lo hace por ti.",
    "**{N:3 Animer}**: marca los **{N:Mouvements prêts}** que quieras (caminar, saltar, atacar…).",
    "**{N:4 Dans le jeu}**: **{N:Poser dans la scène}** (se anima en directo), o **{N:Créer les animations}**: animaciones que el **{N:Personnage de plateforme}** reconoce solo."]]]],
  ["h2", "¿Cómo hago un retrato que habla y parpadea?", "portrait"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Outils}** → **{N:Portrait animé}** → **{N:Nouveau portrait (une image d'un personnage vu de face)}**.",
    "**{N:1 Visage}**: dibuja alrededor de la cabeza, los ojos y la boca (o **{N:Trouver pour moi}**). **{N:2 Expressions}**: añade contento, triste… con **{N:Nouvelle expression}**.",
    "**{N:4 Dans le jeu}** → **{N:Poser dans la scène}**: parpadea, inclina la cabeza y respira solo.",
    "Nodos: **{N:Faire parler (portrait)}** (la boca se mueve durante el tiempo elegido), **{N:Changer l'expression (portrait)}**, **{N:Pencher la tête (portrait)}**. Con **{N:Dire une phrase}**, la boca ya se mueve sola."]]]],
  ["h2", "¿Cómo hago que un personaje mire o apunte a algo?", "regarder-viser"],
  ["bloc", [["ul", [
    "Para un personaje del **{N:Atelier personnage}** colocado en la escena (no una simple imagen).",
    "**{N:Regarder vers (personnage)}**: gira la cabeza hacia el dedo o hacia un objeto (**{N:Objet B}**), sin dejar de caminar.",
    "**{N:Viser avec le bras (personnage)}**: apunta con el brazo de delante hacia el dedo o el objeto, para disparar o para señalar. Pon «Activado» en no para parar.",
    "Para una simple imagen, gira todo el objeto: **{N:Orienter vers}** (una torreta que apunta al jugador)."]]]],
  ["h2", "¿Cómo sé si el héroe está en el suelo o se mueve?", "au-sol-en-mouvement"],
  ["bloc", [["ul", [
    "**{N:Si au sol}**: salida Verdadero si el objeto está sobre un suelo (**{N:Sol / mur}**, plataforma), Falso si está en el aire. También funciona en 3D.",
    "**{N:Si en mouvement}**: Verdadero si el objeto se ha movido desde el fotograma anterior.",
    "Ponlos después de **{N:À chaque image}** o después de un toque: saltar solo en el suelo, ruido de pasos solo cuando camina…"]]]],
  ["h2", "¿Cómo hago que el héroe vuelva a la última bandera (punto de control)?", "checkpoint"],
  ["bloc", [["ol", [
    "Tu héroe se llama **heros**. Crea 2 variables **posx** y **posy** (**{N:Nombre à virgule}**).",
    "**{N:Au démarrage}** → **{N:Modifier une variable}** (posx, `=heros.x`) → **{N:Modifier une variable}** (posy, `=heros.y`).",
    "Una bandera con el tag **flag**: **{N:Quand un objet touche un tag}** (heros, flag) → los mismos dos **{N:Modifier une variable}**.",
    "Una **{N:Zone}** abajo del todo del nivel, con el tag **void**: **{N:Quand un objet touche un tag}** (heros, void) → **{N:Déplacer un objet}** (heros, X `=posx`, Y `=posy`).",
    "En 3D, ya está hecho: coloca un **{N:Point de passage}** (**{N:Ajouter}** → **{N:Formes 3D}**) y elige **{N:Vide autour des sols}** en **{N:Réglages de la scène 3D}**. Un héroe que cae vuelve allí solo, y **{N:Quand le héros tombe}** se pone en marcha."]]]],
  ["h2", "¿Cómo hago un trampolín que lanza al héroe muy alto?", "trampoline"],
  ["bloc", [["ul", [
    "Coloca el trampolín, ponle el tag **trampoline** y el comportamiento **{N:Sol / mur}**: el héroe aterriza encima.",
    "**{N:Quand un objet touche un tag}** (hero, trampoline) → **{N:Impulsion (saut)}** (hero, -28).",
    "Un número negativo sube: cuanto más grande, más alto es el salto (un salto **{N:Moyen}** es más o menos -18).",
    "Para rebotar solo cuando cae encima: el ajuste **{N:Côté touché}** del mismo nodo, en abajo."]]]],
  ["tip", "Ya explicado paso a paso: [Saltar con un botón](guide:faire-sauter-bouton), [Cambiar la altura del salto](guide:faire-hauteur-saut), [La animación que sigue el movimiento](guide:faire-animations), [Una cámara que sigue al héroe](guide:faire-camera), [Un juego con vista desde arriba](guide:faire-vue-dessus), [Un objeto que cae](guide:faire-chute)."]
 ]
}
