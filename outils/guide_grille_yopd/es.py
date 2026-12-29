"""Guide « Construire avec la grille (3D) » (YopNext), langue : es. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "Construir con la cuadrícula magnética en YopNext"
MENU = "Construir con la cuadrícula (3D)"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "Construye una casa o una carretera en 3D en YopNext: la cuadrícula pega las piezas borde con borde, con pincel, rectángulo y goma, y las paredes son sólidas."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 276. Las capturas están en francés."
PIED = "YopNext · Construir con la cuadrícula (3D)"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "En una escena 3D, la cuadrícula magnética pega las piezas borde con borde: paredes, suelos, carreteras. Construyes una casa sin ajustar cada posición a mano."),

 ('h2', "Activar la cuadrícula", 'allumer'),
 ('img', 'grille_1.jpg', "La ventana {N:Grille aimantée}: arriba, el botón de cuadrícula está azul"),
 ('ol', [
  "Abre una escena 3D y toca el botón de cuadrícula, arriba, al lado de **{N:Déplacer}**. Se pone azul y se abre la ventana.",
  "Toca una pared de tu edificio.",
  "Toca **{N:Comme l'objet}** debajo de **{N:Taille des cases}** y luego debajo de **{N:Hauteur d'un étage}**: la cuadrícula toma el tamaño de esa pared.",
 ]),
 ('tip', "Activar la cuadrícula no mueve nada. La cruz cierra la ventana, pero la cuadrícula sigue activa: toca el botón de cuadrícula para volver a ver la ventana, y otra vez para desactivarla."),

 ('h2', "Colocar una pieza", 'placer'),
 ('ul', [
  "**Arrastrar con el dedo**: la pieza se pega a las casillas.",
  "**{N:Tourner d'un quart}**: la pieza gira 90°.",
  "**{N:Dupliquer à côté}**: una copia se coloca justo al lado, borde con borde.",
  "**{N:Étage}**: elige el piso con − y +. Los objetos nuevos llegan ahí, y **{N:Y poser l'objet}** lleva allí la pieza elegida.",
 ]),

 ('h2', "Construir más rápido: pincel, rectángulo, goma", 'pinceau'),
 ('p', "Toca primero la pieza que quieres copiar y luego elige una herramienta:"),
 ('ul', [
  "**{N:Pinceau}**: arrastra el dedo, las piezas se colocan debajo.",
  "**{N:Rectangle}**: arrastra de una esquina a la otra. Una pared da la vuelta, un suelo lo llena todo.",
  "**{N:Gomme}**: pasa sobre las piezas que quieres quitar. Solo se van las iguales a la primera que tocaste.",
 ]),
 ('img', 'grille_2.jpg', "Con el pincel, los suelos se colocan uno al lado del otro"),
 ('img', 'grille_3.jpg', "Con el rectángulo: las paredes dan la vuelta y luego el suelo rellena"),
 ('tip', "**↶** deshace todo un trazo de una vez. Para mover la vista mientras pintas, usa dos dedos. Para guardar la herramienta, tócala otra vez."),

 ('h2', "Paredes sólidas de una vez", 'solide'),
 ('p', "Con la cuadrícula activa, un modelo 3D añadido llega ya como **{N:Solide (ne bouge pas)}**, con la forma **{N:Exacte}**: la pared detiene al jugador, la puerta lo deja pasar. Sus copias también. Con la cuadrícula desactivada, llega como **{N:Décor (traversable)}**."),
 ('p', "¿Tu edificio ya está construido? Ajusta una sola pieza:"),
 ('ol', [
  "Toca una pared. En **{N:Réglages}**, parte **{N:Comportement}**, toca **{N:Réglages...}**.",
  "Elige **{N:Solide (ne bouge pas)}**.",
  "Arriba en la ventana, toca **{N:Appliquer aux pareils}**. Todas las paredes hechas con ese modelo toman los mismos ajustes.",
 ]),
 ('img', 'grille_4.jpg', "El número dice cuántas piezas más se ajustarán"),
 ('tip', "Repítelo para cada tipo de pieza: suelo, puerta, ventana. Este botón también funciona en 2D. Para una forma simple (cubo, círculo...), solo se ajustan las piezas del mismo color y tamaño."),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**No veo el botón de cuadrícula**: solo existe en una escena 3D.",
  "**Queda un hueco entre las piezas**: las casillas no tienen el tamaño de la pieza. Toca la pieza y luego **{N:Comme l'objet}**.",
  "**La goma deja una pieza**: tiene un candado. Quítalo en la lista de objetos.",
  "**El pincel rechaza un prefab**: usa **{N:Dupliquer à côté}**.",
  "**Ya no se puede caminar por la hierba**: llegó sólida. Vuelve a ponerla en **{N:Décor (traversable)}**.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "En **{N:Exemples}**, abre el proyecto en línea «Prueba de cuadrícula magnética»: una casa ya montada y piezas para unir. Lee también [Comportamiento](guide:comportement) y [Prefab](guide:prefab)."),
]
