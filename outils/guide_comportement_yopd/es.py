"""Guide « Comportement » (YopNext), en espagnol. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "El comportamiento de un objeto en YopNext"
MENU = "Comportamiento"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "En YopNext, el comportamiento de un objeto lo hace andar, saltar, caer o patrullar sin ningún nodo. Las 8 formas de moverse y todos sus ajustes, con capturas."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 254. Las capturas están en inglés."
PIED = "YopNext · Comportamiento"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "El **comportamiento** dice cómo se mueve un objeto durante el juego: bloquea, cae, corre y salta, hace su ronda... Eliges en una lista, ajustas unos números y funciona **sin ningún nodo**."),
 ('p', "Los nodos sirven después para lo demás: contar monedas, perder una vida, abrir una puerta."),

 ('h2', "1. Abrir la ventana", 'ouvrir'),
 ('ol', [
  "Toca tu objeto en la escena. La ventana **{N:Réglages}** se abre a la derecha.",
  "Baja hasta la parte **{N:Comportement}**. El menú muestra cómo se mueve el objeto: ya puedes cambiarlo aquí.",
  "Toca **{N:Réglages...}** justo debajo: se abre la ventana grande **{N:Comportement}**.",
 ]),
 ('img', 'comportement_1.jpg', "El objeto «pantin 1» está elegido. A la derecha, la parte {N:Comportement} y su botón {N:Réglages...}"),

 ('h2', "2. Leer la ventana", 'fenetre'),
 ('ul', [
  "**{N:Façon de bouger}**: las 8 opciones. Una frase corta debajo explica la elegida.",
  "**{N:Mouvement}**: la velocidad, el salto, la distancia...",
  "**{N:Physique}**: el peso, el rebote, la gravedad...",
  "**{N:Il est aussi...}**: casillas adicionales, por ejemplo **{N:Une échelle}**.",
 ]),
 ('tip', "La ventana solo muestra los ajustes útiles para la opción elegida. No hay nada que confirmar: cierra con la cruz y toca **{N:▶  Jouer}** para probar."),

 ('h2', "Decorado y sólido", 'decor'),
 ('p', "**{N:Décor (traversable)}**: el objeto no bloquea nada, se pasa por delante o por detrás. Es lo adecuado para un fondo, una nube, una flor."),
 ('p', "**{N:Solide (ne bouge pas)}**: el objeto bloquea a los demás y no se mueve. Es lo adecuado para un suelo, un muro, una caja fija."),
 ('img', 'comportement_2.jpg', "La forma {N:Solide (ne bouge pas)} y sus tres casillas"),
 ('ul', [
  "**{N:Capteur (détecte, sans choc)}**: se atraviesa, pero los nodos como **{N:Quand se touchent}** siguen funcionando. Práctico para una moneda o una línea de meta.",
  "**{N:Traversable par dessous}**: el personaje salta a través de la plataforma y se posa encima.",
  "**{N:Une échelle}**: un personaje que tiene **{N:Grimpe aux échelles}** puede subir por él. Para una escalera, elige mejor **{N:Décor (traversable)}**: un objeto sólido cierra el paso.",
 ]),
 ('tip', "¿El objeto toca en el vacío alrededor del dibujo? Ajusta su [zona de contacto](guide:zone)."),

 ('h2', "Cae", 'tombe'),
 ('p', "Con **{N:Tombe (gravité)}**, el objeto cae, rueda, rebota y se puede empujar: un balón, una caja, una roca."),
 ('img', 'comportement_3.jpg', "La forma {N:Tombe (gravité)}: todo se ajusta en la columna {N:Physique}"),
 ('ul', [
  "**{N:Poids (densité)}**: cuanto mayor es el número, más cuesta empujar el objeto. No cae más rápido.",
  "**{N:Rebond (0 à 1)}**: 0 = no rebota. Para un balón, prueba `0.8`.",
  "**{N:Frottement (0 = glace)}**: 0 = resbala como sobre el hielo.",
  "**{N:Gravité (0 = flotte)}**: 1 = normal, 2 = más fuerte, 0 = flota, un número negativo = sube.",
  "**{N:Freinage}** y **{N:Freinage de rotation}**: cuanto mayor es el número, antes frena el objeto o antes deja de girar.",
  "**{N:Ne tourne pas}**: el objeto se queda derecho, no se vuelca.",
  "**{N:Objet très rapide (balle)}**: márcalo si un objeto lanzado muy fuerte atraviesa los muros.",
 ]),

 ('h2', "Personaje de plataformas", 'plateforme'),
 ('p', "Con **{N:Personnage de plateforme}**, tu héroe anda, salta y trepa. Los botones del jugador aparecen solos en la pantalla durante el juego."),
 ('img', 'comportement_4.jpg', "La forma {N:Personnage de plateforme} y sus ajustes de salto"),
 ('ul', [
  "**{N:Commandes}**: **{N:Boutons}** (las teclas < y >), **{N:Joystick}**, **{N:Pencher}** (inclinando el aparato) o **{N:Aucune}** (se encargan tus nodos).",
  "**{N:Vitesse (m/s)}**: 4 = avanza 4 metros por segundo.",
  "**{N:Hauteur de saut (m)}**: cuanto mayor es el número, más alto salta.",
  "**{N:Sauts à la suite}**: 2 = doble salto.",
  "**{N:Grimpe aux échelles}**: sube por los objetos en los que marcaste **{N:Une échelle}**, con el joystick hacia arriba o manteniendo pulsado el botón de salto.",
  "**{N:L'image se retourne}**: la imagen mira hacia donde va. Dibújala mirando a la derecha.",
 ]),
 ('tip', "Una pulsación corta da un salto pequeño; una larga, un salto grande."),
 ('att', "El suelo debe estar en **{N:Solide (ne bouge pas)}**. Si no, el personaje lo atraviesa y cae."),

 ('h2', "Personaje visto desde arriba", 'dessus'),
 ('p', "Con **{N:Personnage vu de dessus}**, el personaje va en todas las direcciones y no cae: un juego de aventuras, un laberinto, una nave."),
 ('img', 'comportement_5.jpg', "La forma {N:Personnage vu de dessus}: el joystick ya está elegido"),
 ('ul', [
  "**{N:Commandes}**: **{N:Joystick}**, **{N:Pencher}** o **{N:Aucune}**.",
  "**{N:Directions}**: puedes prohibir las diagonales con **{N:4 directions}**, o dejar solo izquierda y derecha, o arriba y abajo.",
 ]),

 ('h2', "Patrulla", 'patrouille'),
 ('p', "Con **{N:Patrouille}**, el objeto va y viene solo y da media vuelta contra un muro: un enemigo, un guardia."),
 ('img', 'comportement_6.jpg', "La forma {N:Patrouille} y su ajuste {N:Poursuit le héros (m)}"),
 ('ul', [
  "**{N:Départ vers}**: el lado hacia el que sale primero. Hacia arriba o hacia abajo, vuela.",
  "**{N:Distance (m)}**: hasta dónde va, desde el lugar donde lo pusiste.",
  "**{N:Pause au bout (s)}**: cuánto espera antes de volver.",
  "**{N:Demi-tour au bord du vide}**: no se cae de su plataforma.",
  "**{N:Poursuit le héros (m)}**: si el héroe está más cerca que esta distancia, el enemigo corre tras él. 0 = nunca.",
 ]),
 ('att', "El enemigo solo persigue a los objetos puestos en **{N:Personnage de plateforme}**, y solo si sus **{N:Commandes}** no están en **{N:Aucune}**."),

 ('h2', "Plataforma móvil", 'mobile'),
 ('p', "Con **{N:Plateforme mobile}**, el objeto va y viene y lleva al personaje que está encima. Para un ascensor, pon **{N:Départ vers}** en **{N:Haut}**."),
 ('img', 'comportement_7.jpg', "La forma {N:Plateforme mobile}: velocidad, dirección, distancia y pausa"),
 ('p', "No se detiene contra un muro: siempre recorre toda su distancia. Marca **{N:Traversable par dessous}** si el héroe debe poder subirse desde abajo."),

 ('h2', "Arrastrado con el dedo", 'glisse'),
 ('p', "Con **{N:Glissé au doigt}**, el jugador coge el objeto y lo mueve con el dedo. Al soltarlo, cae. Para un puzle, pon **{N:Gravité (0 = flotte)}** a 0: se queda donde lo sueltan."),

 ('h2', "En 3D", '3d'),
 ('p', "La ventana es la misma, con menos ajustes. **{N:Personnage de plateforme}** se llama **{N:Personnage (joystick, saut)}**, y **{N:Personnage vu de dessus}** no existe. A partir de la prueba 282, también está **{N:Voiture}**: lee [Hacer un coche](guide:voiture)."),

 ('h2', "Entrar en una casa en 3D: la forma sólida", 'forme'),
 ('p', "A partir del ensayo 271, el ajuste **{N:Forme solide}** (columna **{N:Physique}**) dice qué forma bloquea a los demás objetos. Un modelo 3D que pasas de **{N:Décor (traversable)}** a **{N:Solide (ne bouge pas)}** recibe **{N:Exacte}** solo. En un proyecto antiguo, elígela tú."),
 ('ul', [
  "**{N:Boîte}**: una caja invisible alrededor del modelo. Sencilla y rápida, pero no se puede entrar.",
  "**{N:Exacte}**: la forma real del modelo, con sus huecos: se entra por la puerta, se pasa bajo el arco.",
  "**{N:Simplifiée}**: una envoltura sin huecos, más ligera: buena para una roca.",
 ]),
 ('img', 'comportement_8.jpg', "La puerta está abierta: el caballero pasa entre las dos casas"),
 ('tip', "Con **{N:Exacte}**, una pieza animada bloquea allí donde se ve: puerta cerrada, te detiene; puerta abierta, pasas. Si la puerta empuja a tu personaje al abrirse, gira el objeto 180°."),
 ('att', "Un objeto en **{N:Tombe (gravité)}** nunca tiene huecos, ni siquiera con **{N:Exacte}**: una canica no se queda en un cuenco que cae."),
 ('tip', "Truco: para dar los mismos ajustes a todos los objetos iguales, toca **{N:Appliquer aux pareils}** arriba en la ventana (versión de prueba 276). Mira [Construir con la cuadrícula (3D)](guide:grille)."),

 ('h2', "Cambiarlo durante el juego", 'jeu'),
 ('p', "El nodo **{N:Changer le comportement}** da a un objeto otra forma de moverse durante la partida: una caja sólida que empieza a caer, un guardia que se para. Todo vuelve a ser como antes cuando detienes el juego."),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**El objeto cae fuera de la pantalla**: no hay nada sólido debajo. Pon el suelo en **{N:Solide (ne bouge pas)}**.",
  "**El objeto atraviesa el suelo**: mira si **{N:Capteur (détecte, sans choc)}** está marcado, en él o en el suelo, y desmárcalo.",
  "**El personaje no se mueve**: mira **{N:Commandes}**, quizá está en **{N:Aucune}**, y comprueba que la velocidad no sea 0.",
  "**El enemigo no persigue a nadie**: **{N:Poursuit le héros (m)}** está a 0, o el héroe no está en **{N:Personnage de plateforme}**.",
  "**El personaje no sube por la escalera**: hacen falta dos casillas, **{N:Grimpe aux échelles}** en él y **{N:Une échelle}** en la escalera.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Haz andar las piernas de tu héroe con [la herramienta Animación](guide:animation), o guarda tu enemigo ya ajustado en [un prefab](guide:prefab) para colocarlo diez veces."),
]
