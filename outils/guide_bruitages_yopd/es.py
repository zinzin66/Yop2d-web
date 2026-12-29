"""Guide « Créer un bruitage » (YopNext), en espagnol (mêmes blocs que fr.py)."""
TITRE = "Crear un efecto de sonido para tu juego"
MENU = "Efectos de sonido"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "En YopNext, la herramienta Efectos de sonido crea los sonidos de tu juego: láser, salto, moneda, explosión… Tocas un sonido, lo oyes, lo cambias y lo pones en tu juego. 29 sonidos ya hechos y 435 sonidos reales grabados."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 284."
PIED = "YopNext · la herramienta Efectos de sonido"
BLOCS = [
 ('h2', "Un sonido en tres pasos", 'rapide'),
 ('ol', [
  "Toca **{N:Outils}** y luego **{N:Bruitages...}**.",
  "En la lista de la izquierda, toca un sonido, por ejemplo **{N:Laser}**: lo oyes enseguida.",
  "¿Te gusta? Toca **{N:Créer le son}** y luego **{N:Valider}**. Ya está en tu proyecto.",
 ]),
 ('img', 'menus/{langue}/outils.png', "El menú {N:Outils}: {N:Bruitages...} está en el grupo {N:Effets et sons}"),

 ('h2', "Elegir un sonido", 'choisir'),
 ('img', 'bruitages/{langue}/1.png', "A la izquierda, la lista de sonidos. A la derecha, el dibujo del sonido y sus ajustes"),
 ('ul', [
  "Toca el nombre de un grupo para abrirlo o cerrarlo: **{N:Tirs et coups}**, **{N:Personnage}**, **{N:Gagner et perdre}**, **{N:Boutons et menus}**, **{N:Décor (bruitage)|Décor}**.",
  "**{N:Au hasard}** inventa un sonido. Toca otra vez el mismo botón: sale otro.",
  "**{N:Varier un peu}** conserva tu sonido, pero lo cambia ligeramente.",
  "**{N:▶ Écouter}** lo vuelve a tocar. También puedes tocar su dibujo.",
  "**↶** y **↷** deshacen o rehacen: no pierdes nada por probar.",
 ]),
 ('tip', "En un teléfono en vertical, la lista y los ajustes no se ven a la vez: pasa de una a otros con **{N:Choisir}** y **{N:Régler}**."),

 ('h2', "Cambiar el sonido", 'regler'),
 ('p', "Desliza un control y suéltalo: oyes el resultado."),
 ('ul', [
  "**{N:Quel son ?}**: de qué está hecho el sonido. Por ejemplo, **{N:Console (son)|Console}** para un videojuego antiguo, **{N:Souffle}** para el viento o una explosión, **{N:Métal (son)|Métal}** para una campana.",
  "**{N:Hauteur (bruitage)|Hauteur}**: grave o agudo.",
  "**{N:Glissement (bruitage)|Glissement}**: el sonido sube (un salto) o baja (un láser).",
  "**{N:Durée (bruitage)|Durée}**: corto o largo.",
  "**{N:Souffle mélangé}**: añade ruido, para un sonido más sucio.",
  "**{N:Vibrato (la note tremble)}**: la nota tiembla.",
 ]),

 ('h2', "¿Dónde se oye?", 'lieu'),
 ('p', "Debajo de los controles, **{N:Où l'entend-on ?}** coloca el sonido en algún lugar, con un solo toque: **{N:Petite pièce}**, **{N:Grotte}**, **{N:Au loin}**, **{N:Radio}**, **{N:Sous l'eau}**, **{N:Derrière un mur}**, **{N:Console rétro}** o **{N:Robot}**. **{N:Sans effet}** lo quita todo."),

 ('h2', "Los sonidos reales grabados", 'vrais'),
 ('p', "Al final de la lista, toca **{N:Télécharger}**: llegan 435 sonidos reales (impactos, pasos, voces…). Solo necesitas Internet una vez."),
 ('img', 'bruitages/{langue}/3.png', "Los {N:Vrais sons enregistrés} y los botones de {N:Où l'entend-on ?}"),
 ('ul', [
  "**{N:Hauteur (demi-tons)}**: más grave o más agudo.",
  "**{N:Vitesse (bruitage)|Vitesse}**: más lento o más rápido.",
  "**{N:Couper le début}** y **{N:Couper la fin}**: quédate solo con el trozo bueno.",
 ]),
 ('tip', "La casilla **{N:Chercher}** encuentra un sonido por su nombre. Los sonidos reales tienen nombres en inglés: prueba `wood` (madera), `metal` o `glass` (cristal)."),

 ('h2', "Todos los ajustes", 'tout'),
 ('p', "No los necesitas para hacer buenos sonidos. Si quieres ir más lejos, toca **{N:Tous les réglages}** y luego el nombre de una parte para abrirla."),
 ('img', 'bruitages/{langue}/2.png', "{N:Tous les réglages}: la palabra {N:réglé} señala las partes que has cambiado"),
 ('ul', [
  "**{N:Le son de départ}**: por ejemplo, **{N:Saut de note (demi-tons)}**, el pequeño «ding» más agudo de una moneda.",
  "**{N:Le volume au fil du son}**: empieza de golpe o poco a poco, se apaga rápido o despacio.",
  "**{N:Un 2e son mélangé}**: dos sonidos a la vez, para un ruido más rico.",
  "**{N:Filtre (son)|Filtre}**: más apagado, más fino o como por teléfono.",
  "**{N:Effets (son)|Effets}**: la sala, el eco, la distorsión, el sonido retro.",
  "**{N:Répéter (son)|Répéter}**: el sonido suena varias veces, como unos pasos.",
  "**{N:Pour finir}**: el volumen y **{N:Jouer à l'envers}**.",
 ]),

 ('h2', "Oírlo en el juego", 'jeu'),
 ('p', "Tu sonido está en los **{N:Assets}**, carpeta **{N:Sons}**. Para que suene, usa el nodo **{N:Jouer un son}** y elige tu sonido en su lista."),
 ('img', 'bases/{langue}/jouer_son.png', "Con cada toque en el botón, se oye el sonido"),
 ('p', "¿Empiezas con los nodos? Lee [Reproducir un sonido](guide:bases#jouer-son)."),

 ('h2', "Retocar un sonido ya hecho", 'modifier'),
 ('ol', [
  "Toca **{N:Outils}**, luego **{N:Assets...}**, y abre la carpeta **{N:Sons}**.",
  "Elige tu sonido y toca **{N:Modifier}**. Vuelven todos sus ajustes.",
  "Cámbialo y luego toca **{N:Créer le son}** y **{N:Valider}**.",
 ]),
 ('p', "Mismo nombre: el sonido nuevo sustituye al antiguo en todo tu juego. Otro nombre: conservas los dos."),
 ('tip', "Tus sonidos también están en la herramienta, en el grupo **{N:Mes bruitages}**."),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**{N:Modifier} rechaza mi sonido**: no se hizo con esta herramienta. Solo se pueden retocar los sonidos creados aquí.",
  "**La herramienta dice que falta el módulo**: tu sonido parte de un sonido real grabado. Toca **{N:Télécharger}** en la lista. En el juego, el sonido funciona incluso sin el módulo.",
  "**Quiero un sonido más largo**: un efecto de sonido dura 12 segundos como máximo. Para una música, lee [Música](guide:musique).",
 ]),
]
