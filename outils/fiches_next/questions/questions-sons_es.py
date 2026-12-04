T = {
 "titre_page": "Preguntas sobre sonidos, música y vídeo | Yop2D Next",
 "description": "Crea tu propia música y tus efectos de sonido, para o cambia la música, un botón para quitar el sonido, más fuerte de cerca, un vídeo en tu juego: las respuestas.",
 "h1": "Preguntas sobre sonidos, música y vídeo",
 "carte": ["Sonidos, música y vídeo", "Crear música y efectos de sonido, quitar el sonido, poner un vídeo…"],
 "blocs": [
  ["p", "Respuestas cortas a las preguntas sobre **sonidos**, **música** y **vídeo** en Yop2D Next. Los nombres en **negrita** son los que ves en la pantalla."],
  ["tip", "¿Una palabra que no entiendes? Mira [Las palabras de Yop2D](guide:glossaire)."],
  ["h2", "¿Cómo creo mi propia música?", "creer-musique"],
  ["bloc", [["ol", [
   "Toca **{N:Ajouter}** → **{N:Outils}** → **{N:Créer une musique}**.",
   "Toca **{N:Bloc}** (icono **+**): bloques ya hechos (tranquilo, acción, misterio…) para la **{N:Mélodie}**, los **{N:Accords}**, la **{N:Ligne de basse}** y la **{N:Batterie}**. Toca ▶ para escuchar y luego toca el nombre de un bloque para cogerlo: va a **{N:Mes blocs}**, ya elegido.",
   "Toca una casilla de su pista: el bloque se coloca ahí. Para poner otro, tócalo en **{N:Mes blocs}**. Toca **{N:Écouter}** para oír el resultado.",
   "¿Quieres escribir tus propias notas? **{N:Créer mon propre bloc…}**, o **{N:Modifier le bloc}** para cambiar un bloque (el botón **{N:Propose-moi une idée}** te ayuda).",
   "Toca **{N:Créer le son}**: ponle un nombre y la música va a los sonidos del proyecto. Hazla sonar con el nodo **{N:Jouer la musique}** (mira [Música de fondo en bucle](guide:faire-musique))."]]]],
  ["h2", "¿Cómo uso la música ya hecha?", "musiques-toutes-faites"],
  ["bloc", [["ul", [
   "En **{N:Créer une musique}**: botón **{N:Ouvrir}** → **{N:Musiques toutes faites (à modifier)…}**. La primera vez necesitas internet.",
   "Toca ▶ para escuchar, o toca una música para abrirla. Cambia lo que quieras y luego toca **{N:Créer le son}**.",
   "Sin internet: **{N:Ajouter}** → **{N:Fichiers}** → **{N:Sons et musiques}** → **{N:Bibliothèque Yop2D Next}**, familia **{N:Musiques}**.",
   "Tu propia música (.ogg, .mp3, .wav): **{N:Sons et musiques}** → **{N:Importer des sons}**."]]]],
  ["h2", "¿Cómo paro o cambio la música?", "arreter-changer-musique"],
  ["bloc", [["ul", [
   "Para pararla: nodo **{N:Arrêter la musique}** (por ejemplo en la pantalla de fin de partida).",
   "Para cambiarla: otro **{N:Jouer la musique}** con otra música. Solo suena una música a la vez: la nueva sustituye a la anterior.",
   "La música sigue sonando cuando cambias de escena. Si la escena siguiente usa la misma música, no vuelvas a poner **{N:Jouer la musique}**: empezaría otra vez desde el principio.",
   "**{N:Mettre le jeu en pause}** también pausa la música; **{N:Reprendre le jeu}** la vuelve a poner desde el mismo sitio."]]]],
  ["h2", "¿Cómo hago un botón «Sin sonido»?", "bouton-son-coupe"],
  ["bloc", [["ul", [
   "Nodo **{N:Volume général}** (categoría **{N:Audio}**): **0** = todos los sonidos del juego se callan, **100** = volumen normal. Pon un **{N:Interrupteur}** (**{N:Ajouter}** → **{N:Éléments d'interface}**) y guarda su valor en una variable, por ejemplo **sonido**.",
   "Nodos: **{N:Quand un élément d'interface change}** → **{N:Si une variable…}** (sonido vale al menos 1) → **{N:Volume général}** **100**; si no → **{N:Volume général}** **0**.",
   "**{N:Volume général}** lo calla todo de una vez: música, efectos de sonido, voces y vídeos. Sin interruptor: dos botones 🔇 / 🔊 con **{N:Au clic sur un objet}** → **{N:Volume général}** **0** (o **100**).",
   "Receta paso a paso: [Un interruptor ON / OFF](guide:faire-interrupteur). Para una pantalla de opciones: [Una pantalla de ajustes](guide:faire-reglages)."]]]],
  ["h2", "¿Cómo hago un efecto de sonido (láser, salto, explosión)?", "creer-bruitage"],
  ["bloc", [["ol", [
   "Toca **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un bruitage}**.",
   "A la izquierda, **{N:Tout prêts (réglables à fond)}**: **{N:Laser}**, **{N:Saut}**, **{N:Pièce}**, **{N:Explosion}**… Toca un sonido: lo oyes enseguida. **{N:Au hasard}** se inventa uno.",
   "A la derecha, cambia los ajustes (tono, duración, eco…): el sonido vuelve a sonar después de cada cambio.",
   "Toca **{N:Enregistrer}** y ponle un nombre: el efecto de sonido va a los sonidos del proyecto. Hazlo sonar con **{N:Jouer un son}** (mira [Un efecto de sonido al tocar](guide:faire-bruitage))."]]]],
  ["h2", "¿Cómo hago un sonido que suena más fuerte de cerca?", "son-plus-fort-de-pres"],
  ["bloc", [["ul", [
   "**En 3D**, un sonido en bucle (cascada, hoguera): toca el objeto y luego, en el Inspector, sección **{N:SON AUTOUR DE LUI}**, elige un **{N:Son en boucle}** y ajusta **{N:S'entend jusqu'à (mètres)}**.",
   "**En 3D**, un sonido que suena una vez (una explosión lejana, una puerta que cruje): nodo **{N:Jouer un son à cet endroit (3D)}**. Suena más fuerte cuando la cámara está cerca.",
   "**En 2D** también: toca el objeto y, en el Inspector, parte **{N:Avancé (contour, écran)}** → **{N:Son en boucle}**, y ajusta **{N:S'entend jusqu'à (pixels)}**. El sonido es más fuerte cuando el objeto está cerca del centro de la pantalla."]]]],
  ["h2", "¿Cómo pongo un vídeo en mi juego?", "mettre-video"],
  ["bloc", [["ol", [
   "En una escena 2D, toca **{N:Ajouter}** → **{N:Décors}** → **{N:Vidéo}**. En una escena 3D: **{N:Ajouter}** → **{N:Effets}** → **{N:Écran vidéo}** (una pantalla de pie en la escena).",
   "En el Inspector, toca la línea **{N:Vidéo}** → **{N:Importer une vidéo de la tablette…}** (mejor en .mp4). Yop2D la prepara: puede tardar un poco.",
   "La casilla **{N:Commence toute seule au début de la scène}** ya está marcada. También puedes marcar **{N:En boucle}** o **{N:Sans le son}**. Para una escena de vídeo, estira el objeto sobre toda la pantalla del juego.",
   "Nodos: **{N:Jouer la vidéo}**, **{N:Mettre la vidéo en pause}**, **{N:Arrêter la vidéo}**. Después de la introducción: **{N:Quand la vidéo est finie}** → **{N:Changer de scène}**."]]]],
  ["tip", "Para poner música cuando empieza el juego: [Música de fondo en bucle](guide:faire-musique). Para un sonido al tocar un objeto: [Un efecto de sonido al tocar](guide:faire-bruitage)."]
 ]
}
