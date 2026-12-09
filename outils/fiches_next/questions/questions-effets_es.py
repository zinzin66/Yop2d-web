T = {
 "titre_page": "Preguntas sobre efectos, luces y cámara | Yop2D Next",
 "description": "Humo, lluvia, destello, filtro retro, día y noche, estelas, zoom, una cámara que no sale del nivel o se mueve con el dedo: los efectos en Yop2D Next.",
 "h1": "Preguntas sobre efectos, luces y cámara",
 "carte": ["Efectos, luces y cámara", "Humo, lluvia, destello, filtros, zoom, cámara…"],
 "blocs": [
  ["p", "Humo, lluvia, rayos, filtros, la luz del día y la cámara: así se hace cada efecto en Yop2D Next. Los nombres en **negrita** son los que ves en la pantalla."],
  ["tip", "¿Una palabra que no entiendes? Mira [Las palabras de Yop2D](guide:glossaire)."],
  ["h2", "¿Cómo añado humo, chispas o fuego?", "particules-fumee"],
  ["bloc", [["ul", [
    "**Un efecto que dura** (una chimenea que echa humo, una hoguera): botón **{N:Ajouter}** → **{N:Effets}** → **{N:Particules}**. En el Inspector, toca la línea **{N:Effet}** y elige **{N:Fumée}**, **{N:Étincelles}**, **{N:Feu}**… El objeto las suelta sin parar durante el juego.",
    "Para encenderlo o apagarlo durante el juego: nodo **{N:Allumer / éteindre les particules}**. Para soltar muchas de golpe: **{N:Salve de particules}**.",
    "**Un efecto de un momento** sobre cualquier objeto (una explosión, chispas al tocar): nodo **{N:Effet de particules}**, con el modelo que quieras. Mira [Hacer una explosión](guide:faire-explosion)."]]]],
  ["h2", "¿Cómo hago que llueva o nieve en toda la pantalla?", "pluie-neige"],
  ["bloc", [["ul", [
    "Nodo **{N:Ambiance (pluie, neige, nuit…)}**, por ejemplo después de **{N:Au démarrage}**. Ajuste **Lo que cae o vuela**: lluvia, tormenta (con rayos), nieve, pétalos, hojas, luciérnagas, burbujas, bruma…",
    "El mismo nodo también puede cambiar la **Luz** (noche, atardecer, sueño…) y poner los sonidos que van con ella (lluvia, viento, truenos).",
    "El ambiente se queda hasta el siguiente nodo **{N:Ambiance (pluie, neige, nuit…)}**. Para quitarlo: elige «ninguna (parar)»."]]]],
  ["h2", "¿Cómo hago un destello cuando golpean al héroe?", "flash-touche"],
  ["bloc", [["ul", [
    "Nodo **{N:Flash de l'écran}**: toda la pantalla se pone de un color (blanco, rojo…) y luego se apaga sola. Ajusta el color y la duración en segundos (0.3 = un destello rápido).",
    "Ejemplo: **{N:Quand un objet touche un tag}** (el héroe toca a un enemigo) → **{N:Flash de l'écran}** en rojo.",
    "Para más efecto todavía: **{N:Clignoter}** sobre el héroe, o **{N:Tremblement de la caméra}** (mira [Hacer temblar la pantalla](guide:faire-trembler))."]]]],
  ["h2", "¿Cómo pongo un filtro (retro, blanco y negro…) en el juego?", "filtre-ecran"],
  ["bloc", [["ul", [
    "Nodo **{N:Filtre d'écran}**: 32 «estilos» para todo el juego, por ejemplo blanco y negro, sepia, película antigua, VHS retro, Game Boy, bajo el agua, pesadilla, linterna…",
    "**Duración** 0 = el filtro se queda hasta que lo pares. También puedes mantenerlo en la escena siguiente.",
    "Para quitarlo con suavidad: nodo **{N:Arrêter le filtre}**."]]]],
  ["h2", "¿Cómo hago un ciclo de día y noche?", "jour-nuit"],
  ["bloc", [["ul", [
    "Nodo **{N:Cycle jour et nuit}** después de **{N:Au démarrage}**: el juego pasa solo del día a la tarde, a la noche, al amanecer y otra vez al día.",
    "Tú eliges cuánto dura un día entero en segundos (de 60 a 120 va bien), el momento del principio y si el ciclo se repite sin fin. Duración 0 = parar el ciclo.",
    "Añade lámparas con **{N:Source de lumière (torche, lanterne…)}**; pon **Encendido** en «Solo cuando oscurece»: se encienden solas por la noche. Mira también [Hacer la noche con una lámpara](guide:faire-nuit-lampe)."]]]],
  ["h2", "¿Cómo hago una estela detrás de un objeto?", "trainee"],
  ["bloc", [["ul", [
    "Nodo **{N:Traînée derrière l'objet}** sobre el objeto: deja partículas detrás cuando se mueve (modelo **{N:Traînée}**, **{N:Feu}**, **{N:Étincelles}**…), con el color y el tamaño que quieras.",
    "Ponlo en el modelo de un disparo: cada disparo tendrá su estela.",
    "Para quitarla: el mismo nodo con el modelo «Ninguno»."]]]],
  ["h2", "¿Cómo impido que la cámara salga del nivel?", "limites-camera"],
  ["bloc", [["ul", [
    "Nodo **{N:Limites de la caméra}**, justo después de **{N:Fixer la caméra}**: la cámara sigue al héroe pero nunca enseña el vacío que hay más allá de los bordes.",
    "Escribe los bordes de tu nivel en píxeles: **X mínimo** 0 (el borde izquierdo), **X máximo** = el ancho del nivel (una pantalla horizontal mide 1920 píxeles de ancho: un nivel de 3 pantallas = 5760), y luego **Y mínimo** e **Y máximo** igual.",
    "Todo a 0 = ya no hay límites. Mira [Una cámara que sigue al héroe](guide:faire-camera)."]]]],
  ["h2", "¿Cómo acerco o alejo la vista durante el juego?", "zoomer"],
  ["bloc", [["ul", [
    "Nodo **{N:Zoomer l'écran}**: **Zoom** 150 = una vez y media más grande, 100 = vuelta a lo normal. El zoom es suave, durante el tiempo que elijas.",
    "**Ver más escena (alejar)**: escribe un **Zoom** menor que 100. 50 = se ve el doble de escena; el mínimo es 30. No escribas un número negativo (-50): no hace nada. También funciona cuando la cámara sigue al héroe con **{N:Fixer la caméra}**.",
    "Ajuste **Hacia**: el centro, la cara, la izquierda, la derecha, arriba o abajo.",
    "Los botones y textos del HUD no se hacen más grandes."]]]],
  ["h2", "¿Cómo muevo la cámara con el dedo, como en un mapa?", "camera-doigt"],
  ["bloc", [["ul", [
    "Primero **{N:Limites de la caméra}** (el tamaño de tu mapa), luego **{N:Faire défiler la caméra au doigt}**: al deslizar un dedo sobre la escena, el jugador mueve la cámara.",
    "Un toque normal sigue siendo un toque: todavía puedes tocar una torre o un botón. Los botones del HUD nunca se desplazan.",
    "Puedes elegir desplazar solo de lado, o solo arriba y abajo. El dedo reemplaza a **{N:Fixer la caméra}**."]]]],
  ["h2", "¿Para qué sirve «{N:Douceur de la caméra}»?", "elasticite-camera"],
  ["bloc", [["ul", [
    "El nodo **{N:Douceur de la caméra}** ajusta lo rápido que la cámara alcanza al objeto que sigue (con **{N:Fixer la caméra}**).",
    "**Velocidad de seguimiento**: 1 = la cámara va pegada al héroe; 0.1 = lo sigue con suavidad, un poco por detrás (es el ajuste del principio); 0.03 = muy suave.",
    "Úsalo para un juego más tranquilo de mirar, o al contrario para una cámara que nunca suelta al héroe."]]]],
  ["h2", "¿Cómo le doy una descarga eléctrica a un objeto?", "decharge-electrique"],
  ["bloc", [["ul", [
    "Nodo **{N:Électrocution}** sobre el objeto: unos rayos chisporrotean a su alrededor, parpadea, tiembla y suelta chispas.",
    "Ajusta el color de los rayos, la duración en segundos (0 = sin fin, para una valla eléctrica) y la intensidad de 1 a 3. Intensidad 0 = parar.",
    "Ejemplo: el héroe toca una trampa → **{N:Électrocution}** (1 segundo) → **{N:Attendre}** 1 segundo → **{N:Recommencer la scène}**."]]]],
  ["tip", "Todos estos nodos están en el **Blueprint**, categorías **{N:Particules et lumières}**, **{N:Caméra}** y **{N:Effets d'écran et transitions}**. O escribe una palabra (lluvia, destello, zoom…) en **{N:Rechercher un nœud…}**. Para pasar de una escena a otra con un efecto: [Hacer una transición](guide:faire-transition)."]
 ]
}
