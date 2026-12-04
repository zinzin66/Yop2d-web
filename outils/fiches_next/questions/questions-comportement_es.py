T = {
 "titre_page": "Preguntas sobre el Comportamiento del objeto (⚙) | Yop2D Next",
 "description": "Escalera, plataforma que se cruza por debajo, ascensor, objetos para recoger, botones, zona de choque, animaciones, inclinar el móvil: la ventana ⚙ explicada.",
 "h1": "Preguntas sobre el Comportamiento del objeto (⚙)",
 "carte": ["Preguntas sobre el Comportamiento (⚙)", "Escalera, ascensor, botones, zona de choque…"],
 "blocs": [
  ["p", "La ventana **{N:⚙ Comportement de l'objet}** se abre desde el Inspector: toca un objeto y luego este botón. Aquí tienes las preguntas más frecuentes sobre sus ajustes. Para elegir el buen comportamiento, mira [¿Qué comportamiento elijo?](guide:faire-choisir-comportement)."],
  ["tip", "¿Una palabra que no entiendes? Mira [Las palabras de Yop2D](guide:glossaire)."],
  ["h2", "¿Cómo hago una escalera?", "echelle"],
  ["bloc", [["ol", [
    "Coloca la escalera (una imagen o un **{N:Carré}**). Tócala y luego **{N:⚙ Comportement de l'objet}**: deja **{N:Décor}** y marca **{N:Une échelle}**, en la parte **{N:③ IL EST AUSSI… (plusieurs choix)}**.",
    "Tu héroe tiene que ser un **{N:Personnage de plateforme}**, con **{N:Peut grimper aux échelles}** en **{N:oui}** (ya lo está al principio).",
    "En el juego: pon al héroe delante de la escalera y empuja el joystick hacia arriba o hacia abajo. Con botones: **{N:Bouton haut}** y **{N:Bouton bas}**.",
    "Para soltar la escalera: salta, o empuja el joystick hacia un lado. La animación **{N:Sur l'échelle}** se pone sola si tu personaje tiene una (un nombre con «climb» o «grimpe»)."]]]],
  ["tip", "Un héroe movido por nodos (**{N:Commandes}** en **{N:Aucune}**): pon **{N:Peut grimper aux échelles}** en **{N:oui}**. Cuando tus nodos lo hacen subir por la escalera, se agarra y no se cae."],
  ["h2", "¿Cómo hago una plataforma que se cruza saltando desde abajo?", "traversable-par-dessous"],
  ["bloc", [["ul", [
    "Toca la plataforma → **{N:⚙ Comportement de l'objet}** → **{N:Sol / mur}** y marca **{N:Traversable par dessous}**.",
    "El héroe la atraviesa saltando desde abajo y cae encima, como en muchos juegos de plataformas.",
    "Esta casilla existe para **{N:Sol / mur}** y para **{N:Ascenseur (va et vient)}**."]]]],
  ["h2", "¿Cómo hago un ascensor?", "ascenseur"],
  ["bloc", [["ul", [
    "Elige **{N:Ascenseur (va et vient)}**: la plataforma se mueve sola y lleva lo que está encima. Sale desde su sitio en la escena.",
    "**{N:Il part vers}**: **{N:Le haut}**, **{N:Le bas}**, **{N:La droite}** o **{N:La gauche}**. **{N:Distance}**: de **{N:Courte}** a **{N:Très longue}**. Ajusta también **{N:Vitesse}** y **{N:Pause à chaque bout}**.",
    "**{N:Il part}**: **{N:Tout de suite}**, o **{N:Quand on monte dessus}**.",
    "**{N:Si quelqu'un est écrasé}**: **{N:Le repousse}**, **{N:Recommence la scène}** o **{N:Retire une vie}** (necesitas una variable «vies»).",
    "Paso a paso: [Una plataforma que se mueve](guide:faire-plateforme-mobile)."]]]],
  ["h2", "¿Cómo hago un objeto que se puede recoger?", "ramassable"],
  ["bloc", [["ul", [
    "Ponle un tag al objeto (por ejemplo **piece**) y luego: **{N:Quand un objet touche un tag}** (tu héroe, tag **piece**) → **{N:Détruire un objet}** (**{N:L'objet impliqué (l'objet touché)}**) → **{N:Ajouter à une variable}** (la puntuación, +1).",
    "Para un inventario: **{N:Ajouter à l'inventaire}** (una variable de tipo **{N:Liste d'inventaire}**) y luego destruye el objeto o escóndelo con **{N:Visibilité}**: **{N:Si dans l'inventaire}** lo encuentra en los dos casos.",
    "Ejemplos completos: [Mostrar una puntuación](guide:faire-score), [Una puerta y una llave](guide:faire-cle-porte)."]]]],
  ["h2", "¿Cómo juego inclinando el móvil?", "pencher-telephone"],
  ["bloc", [["ul", [
    "Una bola que rueda: **{N:⚙ Comportement de l'objet}** → **{N:Physique réaliste}**, **{N:Type d'objet}** en **{N:Normal (tombe, est poussé)}** y marca **{N:Bille : roule quand on penche le téléphone}**. Rueda sin caer (vista desde arriba) y rebota en los objetos **{N:Sol / mur}**.",
    "Un personaje: **{N:⚙ Comportement de l'objet}** → **{N:Personnage vu de dessus}** o **{N:Personnage de plateforme}**, luego **{N:Commandes}** en **{N:Incliner}**. Para que un personaje de plataformas salte, elige un **{N:Bouton pour sauter}**.",
    "Para tus propios nodos: `inclinaison.x` e `inclinaison.y` van de -1 a 1 (por ejemplo **{N:À chaque image}** → **{N:Pousser un objet}** con Añadir X `=inclinaison.x * 6`). El «cero» es la forma en que el jugador sostiene el teléfono al empezar el juego. **{N:Remettre l'inclinaison à zéro}** lo vuelve a fijar (por ejemplo con un botón «Recentrar»).",
    "Necesitas un móvil o una tableta de verdad: pruébalo con **{N:Jouer}**."]]]],
  ["h2", "¿Cómo muevo al héroe con botones en vez del joystick?", "commandes-boutons"],
  ["bloc", [["ol", [
    "Coloca tus botones: **{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton d'action}** (o cualquier imagen). Dales nombres claros: izquierda, derecha, saltar…",
    "Toca al héroe → **{N:⚙ Comportement de l'objet}** → **{N:Commandes}**: **{N:Boutons}**.",
    "Elige el objeto de cada línea: **{N:Bouton gauche}**, **{N:Bouton droite}**; para un héroe visto desde arriba o que trepa, también **{N:Bouton haut}** y **{N:Bouton bas}**; para un héroe de plataformas, **{N:Bouton pour sauter}**.",
    "En el juego, el héroe se mueve mientras el dedo está en el botón. Funciona con varios dedos a la vez."]]]],
  ["h2", "¿Para qué sirve la zona de choque («{N:Où il se cogne}»)?", "zone-contact"],
  ["bloc", [["ul", [
    "Es la parte del objeto que choca con las paredes y toca los otros objetos (también para **{N:Quand un objet touche un tag}**).",
    "**{N:Tout l'objet}**: toda la imagen. **{N:Sur mesure}**: un rectángulo que tú ajustas, más pequeño que la imagen.",
    "Dónde: parte **{N:④ ZONE DE CONTACT}**, línea **{N:Où il se cogne}** → **{N:Sur mesure}**, y luego **{N:Largeur de la zone}**, **{N:Hauteur de la zone}**, **{N:Décalage X de la zone}**, **{N:Décalage Y de la zone}**. También puedes arrastrar las asas sobre el objeto.",
    "Útil cuando la imagen tiene espacio vacío alrededor, pelo o una espada: el héroe se queda atascado, o lo tocan desde demasiado lejos."]]]],
  ["h2", "¿Cómo elijo las animaciones que se ponen solas?", "animations-auto"],
  ["bloc", [["ul", [
    "Para un **{N:Personnage de plateforme}** o un **{N:Personnage vu de dessus}**: parte **{N:ANIMATIONS JOUÉES TOUTES SEULES}**, línea **{N:Animations automatiques}** en **{N:oui}**.",
    "Yop2D encuentra cada animación por su nombre: «walk» (o marche), «idle» (repos), «jump» (saut), «climb» (grimpe), «crouch» (accroupi). ¿Varios personajes? Empieza con el nombre del objeto: «hero_walk».",
    "Para elegir otra, toca la línea (**{N:Immobile}**, **{N:Marche}**, **{N:En l'air}**, **{N:Sur l'échelle}**, **{N:Bas au sol}**) y luego la animación. **{N:Vitesse des animations}** ajusta su velocidad.",
    "En **{N:non}**, eliges tú con el nodo **{N:Jouer l'animation}**. Paso a paso: [La animación que sigue el movimiento](guide:faire-animations)."]]]],
  ["h2", "¿Para qué sirve «{N:La vitesse suit une variable (en %)}»?", "vitesse-variable"],
  ["bloc", [["ul", [
    "La velocidad del objeto sigue una variable, en porcentaje: 100 = la velocidad que pusiste, 50 = la mitad de rápido, 0 = ya no se mueve, 200 = el doble de rápido.",
    "Dónde: debajo de **{N:Vitesse}**, línea **{N:La vitesse suit une variable (en %)}** → elige tu variable. Créala antes (por ejemplo **energia**, valor inicial 100).",
    "Luego tus nodos cambian la variable: en el barro, **{N:Modifier une variable}** energia = 50; con un bonus, 150. Mira [Crear y usar una variable](guide:faire-variable)."]]]],
  ["h2", "¿Para qué sirve «{N:Emporte ce qui est posé dessus}»?", "emporte"],
  ["bloc", [["ul", [
    "Para un **{N:Sol / mur}** que mueves tú: el héroe que está encima se mueve con él, en vez de quedarse quieto y caerse.",
    "Dónde: **{N:Sol / mur}** y marca **{N:Emporte ce qui est posé dessus}**.",
    "Mueve este suelo con **{N:Jouer le mouvement (étapes)}** (herramienta **{N:Créer un mouvement}**) o **{N:Suivre le parcours}** (herramienta **{N:Créer un parcours}**).",
    "Más fácil: **{N:Ascenseur (va et vient)}** se mueve solo y ya lleva lo que está encima."]]]],
  ["h2", "¿Cómo cambio el comportamiento durante el juego?", "changer-en-jeu"],
  ["bloc", [["ul", [
    "El nodo **{N:Changer le comportement}** (categoría **{N:Mouvements & IA}**).",
    "Cambia **{N:Comment il bouge}** (de **{N:Décor}** a **{N:Glissé avec le doigt}**, y también **{N:Ascenseur (va et vient)}** y **{N:Physique réaliste}**), la **{N:Vitesse}**, la **{N:Hauteur de saut}** y la escalera. **{N:(ne pas changer)}** deja el valor como está.",
    "Ejemplo: el jugador tira de una palanca → la caja pasa a **{N:Tombe et rebondit}** y cae.",
    "También cambia los **{N:Commandes}** del héroe: **{N:Joystick}**, **{N:Boutons}** o **{N:Aucune}** (entonces son los nodos los que lo manejan). Para una velocidad que cambia poco a poco: **{N:La vitesse suit une variable (en %)}** (arriba)."]]]],
  ["h2", "¿Para qué sirven las direcciones (4, vista iso, izquierda / derecha)?", "directions"],
  ["bloc", [["ul", [
    "Es un ajuste del **{N:Personnage vu de dessus}**, línea **{N:Directions}**. El héroe siempre se mueve en todas las direcciones: esta opción dice qué **animaciones** usa.",
    "**{N:4 (haut bas gauche droite)}**: una animación por dirección, por ejemplo «walk_up», «walk_down», «walk_left», «walk_right» (y «idle_up»…).",
    "**{N:Vue iso}**: para un mapa de casillas en rombo. 4 direcciones en diagonal («walk_ne», «walk_nw», «walk_se», «walk_sw») y sube o baja más despacio, como sobre un rombo.",
    "**{N:Gauche / droite}**: una sola animación, girada cuando va a la izquierda. Paso a paso: [Un juego con vista desde arriba](guide:faire-vue-dessus)."]]]],
  ["h2", "¿Cómo hago un juego de 2 jugadores con 2 joysticks?", "deux-joysticks"],
  ["bloc", [["ul", [
    "Pon **2 {N:Joystick}** (uno a la izquierda, otro a la derecha) y **2 héroes**, por ejemplo 2 **{N:Personnage vu de dessus}**.",
    "Toca el 1.er joystick → Inspector → **{N:Objet piloté}**: elige el 1.er héroe. Haz lo mismo con el 2.º joystick y el 2.º héroe.",
    "En el juego, cada jugador mueve su héroe con su joystick. Un héroe que ningún joystick ha elegido sigue al primer joystick libre."]]]],
  ["tip", "Para la velocidad y la altura del salto, mira [Cambiar la altura del salto](guide:faire-hauteur-saut) y [¿Dónde está…?](guide:ou-trouver). El personaje y sus controles: [Preguntas sobre el personaje](guide:questions-personnage)."]
 ]
}
