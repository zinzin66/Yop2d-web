T = {
 "titre_page": "Preguntas sobre los objetos y el Inspector | Yop2D Next",
 "description": "Visible en el juego, bloqueado, tag, objeto padre, delante / detrás, tamaño, aparición, copias, prefabs, zonas, destruir: los ajustes de los objetos de Yop2D Next.",
 "h1": "Preguntas sobre los objetos y el Inspector",
 "carte": ["Preguntas sobre los objetos", "Tag, padre, copias, prefabs, zonas, color…"],
 "blocs": [
  ["p", "¿Has puesto un objeto y te preguntas para qué sirven sus ajustes? Aquí tienes las preguntas más frecuentes, con una respuesta corta. Los ajustes de un objeto están en el **Inspector**: toca el objeto y luego abre el panel **{N:INSPECTEUR}** (flecha arriba a la derecha). Los nombres en **negrita** son los que ves en la pantalla."],
  ["tip", "¿Una palabra que no entiendes? Mira [Las palabras de Yop2D](guide:glossaire). ¿Buscas un botón? Mira [¿Dónde está…?](guide:ou-trouver)."],

  ["h2", "¿Para qué sirve «{N:Déplaçable avec le doigt (en jeu)}»?", "deplacable-doigt"],
  ["bloc", [["ul", [
    "Si está activado, el **jugador** puede coger el objeto y arrastrarlo con el dedo **durante el juego** (una pieza de puzle, una carta, un imán…).",
    "Es lo mismo que el comportamiento **{N:Glissé avec le doigt}** en **{N:⚙ Comportement de l'objet}**. El objeto se para contra las paredes.",
    "Para reaccionar cuando el jugador lo coge o lo suelta: eventos **{N:Début du glissement}** y **{N:Fin du glissement}**. Mira [Arrastrar un objeto con el dedo](guide:faire-glisser)."]]]],

  ["h2", "¿Para qué sirve «{N:Verrouillé (ne bouge pas au doigt)}»?", "verrouille"],
  ["bloc", [["ul", [
    "Es el **candado**, a la derecha del objeto en la lista de objetos del panel **{N:RESSOURCES}**, y arriba del Inspector.",
    "Si está cerrado, el objeto ya no se mueve **en el editor**: no puedes moverlo ni cambiar su tamaño con el dedo sin querer. Útil para un fondo o un decorado grande.",
    "Tiene un marco naranja cuando lo eliges. **En el juego no cambia nada**. Vuelve a tocar el candado para desbloquearlo."]]]],

  ["h2", "¿Para qué sirve «{N:Visible en jeu}»?", "visible-en-jeu"],
  ["bloc", [["ul", [
    "Si está desactivado, el objeto está ahí, pero **escondido** cuando empieza el juego. En el editor solo se ve más pálido. También es el **ojo** a la derecha del objeto en la lista de objetos.",
    "Para mostrarlo durante el juego: nodo **{N:Visibilité}** (Visible = sí). Para animarlo a la vez, mira más abajo «hacer aparecer un objeto suavemente».",
    "Un modelo escondido se usa a menudo para hacer **copias**: las copias sí se ven. Mira [Esconder y mostrar un objeto](guide:faire-cacher-montrer)."]]]],

  ["h2", "¿Qué es un tag (familia de objetos)?", "tag"],
  ["bloc", [["ul", [
    "Una **palabra** que das a varios objetos para usarlos **todos a la vez**: «enemy», «coin», «wall». Se pone en el Inspector, parte **{N:Pour les nœuds (tag, parent)}**, línea **{N:Tag (famille d'objets)}**.",
    "En los nodos, elige «# enemy» en lugar de un objeto: **{N:Quand un objet touche un tag}**, **{N:Détruire par tag}**, **{N:Pour chaque objet (d'un tag)}**…",
    "Un objeto puede tener varios tags, separados por comas: «enemy, flying». Las **copias** guardan el tag de su modelo.",
    "Durante el juego, **{N:Donner un tag (famille d'objets)}** le da uno nuevo. Mira [Entender «¿Sobre qué?»](guide:faire-sur-quoi)."]]]],

  ["h2", "¿Para qué sirve «{N:Objet Parent}»?", "objet-parent"],
  ["bloc", [["ul", [
    "El objeto se convierte en **hijo** de otro: cuando el padre se mueve, el hijo lo **sigue**, en el editor y en el juego. Ejemplos: un nombre o una barra de vida encima de un personaje, una espada en su mano.",
    "Inspector, parte **{N:Pour les nœuds (tag, parent)}**, línea **{N:Objet Parent}**: elige el padre (**{N:Aucun}** para soltarlo).",
    "Más rápido: en la lista de objetos, **mantén pulsado** el objeto y luego arrástralo sobre su padre.",
    "Cuando el padre se destruye, sus hijos desaparecen con él. El hijo sigue la **posición** del padre (no su giro)."]]]],

  ["h2", "¿Cómo pongo un objeto delante de otro?", "devant-derriere"],
  ["bloc", [["ul", [
    "Inspector, parte **{N:Position et taille}**, línea **{N:Devant / derrière (Z)}**: **{N:Devant}** lo pone delante de todos los demás, **{N:Derrière}** detrás de todos los demás.",
    "El número del medio es su sitio: **cuanto más grande, más delante está el objeto**.",
    "Durante el juego: nodo **{N:Mettre devant / derrière}** (más grande = delante).",
    "Los objetos de la **{N:Interface (HUD)}** (botones, puntos) siempre se quedan delante de la escena."]]]],

  ["h2", "¿Cómo pego un botón al borde de la pantalla?", "coller-bord"],
  ["bloc", [["ol", [
    "Ve a **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}** y elige **{N:Remplir}** (el juego usa toda la pantalla, sin bandas negras).",
    "Toca el botón y luego, en el Inspector, abre **{N:Avancé (contour, écran)}** → **{N:Coller au bord de l'écran}**.",
    "Toca la flecha del borde o de la esquina que quieras (↖ ↑ ↗ ← → ↙ ↓ ↘). «·» = no se mueve.",
    "En un teléfono más alargado que tu juego, el botón se queda pegado a ese borde. Sus hijos lo siguen."]]]],

  ["h2", "¿Cómo cambio la imagen de un objeto?", "changer-image"],
  ["bloc", [["ul", [
    "En el editor: toca el objeto imagen y luego, en el Inspector, parte **{N:Réglages de l'objet}**: **{N:Changer l'image…}**. **{N:Retoucher l'image…}** abre la herramienta para retocar (goma, fondo transparente…).",
    "Durante el juego: nodo **{N:Changer l'image}** (por ejemplo una puerta cerrada que pasa a estar abierta).",
    "Para una imagen que se mueve (andar, saltar): las animaciones. Mira [Animar según el movimiento](guide:faire-animations)."]]]],

  ["h2", "¿Cómo cambio el tamaño sin estirar?", "taille-proportions"],
  ["bloc", [["ul", [
    "Inspector, parte **{N:Position et taille}**: toca la pequeña **cadena** al final de la línea **{N:Taille}** (**{N:Garder les proportions}**). Sale el mensaje **{N:Proportions gardées}**.",
    "Cambia la anchura: la altura la sigue sola y la imagen no se aplasta.",
    "Varios objetos elegidos con **{N:Choisir}**: la línea **{N:Taille %}** los agranda todos juntos (200 = el doble de grande).",
    "Durante el juego: nodo **{N:Agrandir / rétrécir}**, con el **mismo** número para el tamaño horizontal y el tamaño vertical."]]]],

  ["h2", "¿Cómo hago aparecer un objeto suavemente?", "apparition-douce"],
  ["bloc", [["ul", [
    "Inspector → **{N:Avancé (contour, écran)}** → **{N:Apparition / disparition animée}**: **{N:Fondu}**, **{N:Glisse depuis le haut}** (o abajo, izquierda, derecha), **{N:Grandit}**, **{N:Grandit avec un rebond}**. Ajusta también la **{N:Durée (secondes)}**.",
    "La animación se reproduce cuando un nodo **muestra o esconde** el objeto (**{N:Visibilité}**, por ejemplo). Con **{N:Aussi au début de la scène}**, también se reproduce al principio.",
    "Otra forma: el nodo **{N:Fondu}** cambia la transparencia suavemente (0 = invisible, 1 = normal).",
    "Este ajuste existe para los objetos **2D**."]]]],

  ["h2", "¿Cómo doy puntos de vida a un objeto?", "points-de-vie"],
  ["bloc", [["ul", [
    "**En 3D**: Inspector, parte **{N:Vie}** → **{N:Points de vie (0 = aucun)}**. **{N:Au-dessus de lui (pendant le jeu)}** puede mostrar su **{N:Barre de vie}**, **{N:Son nom}** o **{N:Son nom et sa barre de vie}**. El nodo **{N:Enlever des points de vie}** los baja; al llegar a cero, arranca **{N:Quand un objet n'a plus de vie}** y el objeto desaparece.",
    "**En 2D**: esta línea no está en el Inspector. Al principio, usa **{N:Donner de la vie à l'objet}**, luego **{N:Infliger des dégâts}** en cada golpe (salidas «todavía vivo» y «sin vida») y **{N:Soigner}** para una poción. **{N:Enlever des points de vie}** también funciona con esta vida. Solo hay una vida: cuando llega a cero, **{N:Quand un objet n'a plus de vie}** también se pone en marcha (también con **{N:Infliger des dégâts}** o **{N:Zone de coup (combat)}**).",
    "Para la vida del **héroe** con una barra en la pantalla: [Hacer una barra de vida](guide:faire-barre-vie) o [3 vidas](guide:faire-vies)."]]]],

  ["h2", "¿Cómo doy un sonido a un objeto (cascada, fuego)?", "son-objet"],
  ["bloc", [["ul", [
    "**En 3D**: Inspector, parte **{N:SON AUTOUR DE LUI}** → **{N:Son en boucle}**: elige un sonido del proyecto. Ajusta **{N:S'entend jusqu'à (mètres)}** y **{N:Volume (%)}**.",
    "Durante el juego, el sonido suena en bucle donde está el objeto: más fuerte cuando te acercas. Para un sonido que suena una sola vez en el mismo sitio: **{N:Jouer un son à cet endroit (3D)}**.",
    "**En 2D**, este ajuste no existe: usa los nodos **{N:Jouer un son}** y **{N:Jouer la musique}**. Mira [Música en bucle](guide:faire-musique)."]]]],

  ["h2", "¿Cómo hago que un objeto brille?", "briller"],
  ["bloc", [["ul", [
    "**En 2D**: nodo **{N:Halo lumineux}** (color y tamaño del brillo), por ejemplo sobre un bonus. Para una luz de verdad que ilumina a su alrededor (antorcha, farol): **{N:Source de lumière (torche, lanterne…)}**.",
    "**En 3D**, para una forma (cubo, bola…): Inspector, parte **{N:Matière}** → **{N:Brille (éclaire autour de lui)}**: brilla con su color (cristal, bola mágica).",
    "El nodo **{N:Mélange des couleurs (effet lumineux)}** puesto en «Additive» también da un efecto de luz a una llama. Mira [La noche y una lámpara](guide:faire-nuit-lampe)."]]]],

  ["h2", "¿Para qué sirve una «{N:Zone}»?", "zone"],
  ["bloc", [["ul", [
    "Un rectángulo **invisible en el juego** que sirve para **detectar un contacto**: una línea de meta, una trampa, una puerta de salida. Botón **{N:Ajouter}** → **{N:Formes de base}** → **{N:Zone}**.",
    "Cuando un objeto entra: evento **{N:Quand un objet en touche un autre}** (A = el héroe, B = la zona). Cuando sale: **{N:Sortie de zone}**.",
    "Da un tag a varias zonas («trap») para vigilarlas todas con **{N:Quand un objet touche un tag}**.",
    "No bloquea a nadie. Para una pared con la forma que quieras, mira la pregunta siguiente."]]]],

  ["h2", "¿Para qué sirve «{N:Zone à plusieurs points}»?", "zone-plusieurs-points"],
  ["bloc", [["ul", [
    "Una **pared** o un **cercado** con la forma que quieras (una colina, una cueva, la orilla de un lago). **{N:Ajouter}** → **{N:Formes de base}** → **{N:Zone à plusieurs points}**.",
    "Arrastra los círculos para cambiar la forma; toca el circulito entre dos puntos para añadir uno. Desactiva **{N:Déplacer}** en la barra de arriba para ver los círculos.",
    "El botón de modo cambia entre **{N:Mode : interdit d'entrer (mur)}** y **{N:Mode : interdit de sortir (enclos)}**. El héroe y los enemigos respetan el límite. También se puede aterrizar y caminar encima, como en un suelo (una colina); la **{N:Patrouille (va-et-vient)}** da media vuelta en su borde en vez de caerse.",
    "Es invisible en el juego. Para que sea un suelo que se vea: **{N:Terrain : invisible en jeu  (touche pour le remplir)}**."]]]],

  ["h2", "¿Qué es un prefab?", "prefab"],
  ["bloc", [["ul", [
    "Una **escena puesta como un solo objeto** en otra escena: un enemigo, un botón, una casa… hecho **una vez**, puesto **en todas partes**.",
    "**{N:Ajouter}** → **{N:Prefabs}** → **{N:Prefab (une scène posée ici)}**: elige la escena que quieres poner, o **{N:Nouvelle scène vide pour ce prefab}**.",
    "**{N:Modifier sa scène}** (Inspector) abre su escena: **{N:Ce que tu changes dans sa scène change tous ses exemplaires.}** Sus nodos funcionan en cada copia.",
    "Durante el juego: **{N:Placer une copie d'une scène}** pone una nueva, **{N:Détruire les copies d'une scène}** las quita."]]]],

  ["h2", "¿Cómo doy valores distintos a cada copia de un prefab?", "prefab-valeurs"],
  ["bloc", [["ul", [
    "En el Inspector de un prefab, la parte **{N:VALEURS DE CET EXEMPLAIRE}** te deja cambiar el valor de inicio de las variables **de su propia escena**.",
    "Pero Yop2D Next todavía no puede **crear** estas variables de escena: esta parte solo sale en un proyecto importado del antiguo Yop2D que las tenía.",
    "Mientras tanto: para una copia muy distinta (más rápida, de otro color), copia su escena con **{N:Dupliquer la scène}**, cambia la copia y pon este nuevo prefab."]]]],

  ["h2", "¿Cómo creo copias de un objeto durante el juego?", "creer-copies"],
  ["bloc", [["ul", [
    "Pon un objeto **modelo** (a menudo escondido: **{N:Visible en jeu}** desactivado) y luego elige uno de estos 4 nodos:",
    "**{N:Créer un objet}**: copia el objeto de la línea **{N:Objet}** y lo pone en la posición X, Y. Útil para copiar **{N:L'objet impliqué (l'objet touché)}**.",
    "**{N:Créer une copie de l'objet}**: lo mismo, pero el modelo se elige en **{N:Objet B}**. Ejemplo: una piedra que cae en un sitio al azar, X = `random(0, 800)`.",
    "**{N:Faire apparaître une copie sur un objet}**: sin X, Y. La copia de **{N:Objet B}** (el modelo) aparece en el **centro** del objeto A (un cañón, una puerta), girada como él.",
    "**{N:Placer une copie d'une scène}**: copia toda una **escena** (un prefab) con sus objetos y sus nodos, en X, Y. Quítalas con **{N:Détruire les copies d'une scène}**."]],
   ["ul", [
    "Con los 3 primeros, la copia pasa a ser **{N:L'objet impliqué (l'objet touché)}**: el nodo siguiente puede ajustarla (velocidad, animación…). Se ve y está delante de los demás.",
    "La copia tiene **otro nombre** distinto del modelo, pero guarda su **tag**: para que reaccione (contacto, toque), usa el tag («# enemy»), no el nombre.",
    "Para lanzar un proyectil, también está **{N:Tirer un objet}**: mira [Disparar](guide:faire-tirer). Para enemigos que no paran de llegar: [Hacer aparecer enemigos](guide:faire-apparitions)."]]]],

  ["h2", "¿Cómo destruyo un objeto (o todos los enemigos)?", "detruire"],
  ["bloc", [["ul", [
    "Un objeto: **{N:Détruire un objet}**. Después de un contacto, elige **{N:L'objet impliqué (l'objet touché)}** para destruir la moneda o el enemigo que se ha tocado.",
    "Todos los objetos de una familia: **{N:Détruire par tag}** (por ejemplo el tag «enemy» para una bomba).",
    "Más tarde: **{N:Détruire l'objet après un délai (secondes)}** (una explosión que desaparece después de 0,5 segundos).",
    "Sus hijos (**{N:Objet Parent}**) desaparecen con él. Las copias de un prefab: **{N:Détruire les copies d'une scène}**."]]]],

  ["h2", "¿Cómo redondeo las esquinas?", "arrondir-angles"],
  ["bloc", [["ul", [
    "Un **elemento de interfaz** (botón, panel, lista…): Inspector → **{N:Réglages et style…}** → **{N:Forme}**: **{N:Coins arrondis}** y luego **{N:Arrondi des coins}**. También están **{N:Pilule}** y **{N:Rond}**.",
    "Una **{N:Zone à plusieurs points}** (colina, rampa): Inspector → **{N:Arrondir les angles…}**: **{N:Un peu (petite courbe)}**, **{N:Moyen}** o **{N:Beaucoup (grande courbe, rampe)}**.",
    "Una **imagen** normal no se puede redondear en Yop2D Next: prepárala ya redondeada (con las esquinas transparentes) antes de importarla."]]]],

  ["h2", "¿Cómo cambio el color de un objeto en el juego?", "changer-couleur"],
  ["bloc", [["ul", [
    "Una **forma** (cuadrado, círculo), un **texto** o un botón: nodo **{N:Modifier la couleur}**. Escribe un nombre (red, green, blue, yellow, black, white…) o un código como `#FF8800`.",
    "Una **imagen**: **{N:Modifier la couleur}** la tiñe del color elegido (blanco = sus colores de verdad). Usa **{N:Filtre de couleur}** (blanco y negro, sepia, invertir; «Ninguno» para volver atrás), o **{N:Couleur d'équipe (remplace le rose du dessin)}** para colorear una parte del dibujo.",
    "Para hacerlo transparente: **{N:Fondu}** o **{N:Transparence}**."]]]],

  ["h2", "¿Cómo hago que un objeto parpadee (cuando lo golpean)?", "clignoter"],
  ["bloc", [["ul", [
    "Nodo **{N:Clignoter}**: elige el objeto, la velocidad y la duración **en milisegundos** (1000 = 1 segundo; 0 = sin fin). Otro **{N:Clignoter}** puesto en parar lo detiene.",
    "Parpadear **no** lo hace invencible por sí solo. Para eso: una variable «invincible» que pasa a 1 cuando lo golpean, **{N:Attendre}** 1 segundo y luego vuelve a 0.",
    "Antes de quitar una vida, **{N:Si une variable…}** comprueba que «invincible» vale 0. Mira [3 vidas](guide:faire-vies)."]]]],

  ["h2", "¿Cómo doy la vuelta a una imagen (mirar a la izquierda)?", "retourner-image"],
  ["bloc", [["ul", [
    "Un **personaje** que se mueve con **{N:⚙ Comportement de l'objet}** (**{N:Personnage de plateforme}**, **{N:Patrouille (va-et-vient)}**, **{N:Personnage vu de dessus}**) se da la vuelta **solo**. Solo tienes que decir hacia dónde mira tu dibujo: **{N:Son image regarde}** **{N:à gauche}** o **{N:à droite}**.",
    "Si no: nodo **{N:Effet miroir (retourner)}** (Horizontal = izquierda / derecha, Vertical = arriba / abajo). Ajuste **{N:Sens}**: «Invertir (cambia cada vez)» da la vuelta a la imagen cada vez (dos veces = como al principio); «Volteado» la pone siempre al revés; «Al derecho (normal)» la deja como al principio.",
    "Para elegir un lado exacto, **{N:Modifier une propriété}**: el tamaño horizontal a -1 (dado la vuelta) o a 1 (normal)."]]]],

  ["h2", "¿Cómo hago que un objeto gire sin parar?", "tourner-continu"],
  ["bloc", [["ul", [
    "Nodo **{N:Faire tourner l'objet en continu}**, por ejemplo en **{N:Au démarrage}**: velocidad en grados por segundo (360 = una vuelta por segundo, negativo = hacia el otro lado, 0 = parar). Una sierra, una rueda, una hélice.",
    "**En 3D**, para una moneda o un bonus: Inspector → **{N:Tourne sur lui-même (degrés par seconde)}** (decorado u objeto que se atraviesa). Para girar un ángulo exacto: **{N:Tourner (3D)}**.",
    "El giro se para cuando el juego está en pausa."]]]],

  ["h2", "¿Cómo engancho un objeto a otro durante el juego?", "accrocher"],
  ["bloc", [["ul", [
    "Para que un objeto **siga** a otro: **{N:Lier deux objets}** (A = el que sigue, B = al que sigue). Es el **{N:Objet Parent}** del Inspector, pero durante el juego. A sigue a B cuando se mueve **y cuando gira**. Para soltarlo: el mismo nodo, ajuste **Acción** = «Separar: A ya no sigue a nadie».",
    "Con **física** (péndulo, puente, cuerda, coche): **{N:Relier deux objets}** en 2D (los dos objetos tienen el comportamiento de física), **{N:Attacher deux objets (3D)}** en 3D; **{N:Couper une liaison}** o **{N:Détacher (3D)}** para soltar.",
    "**En 3D**, una espada o una antorcha en la mano de un personaje animado: **{N:Accrocher à une main (3D)}**."]]]],

  ["tip", "¿No lo encuentras? Mira las [fichas «¿Cómo se hace?»](comment-faire.html) y [Mi juego no funciona](guide:depannage)."]]}
