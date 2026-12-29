"""Page « Les bases avec les nœuds » (YopNext), langue : es. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "Lo básico con los nodos"
MENU = "Lo básico con los nodos"
SOUS_TITRE = "Mini fichas: una imagen, unos pocos nodos, los ajustes. Nada más."
DESCRIPTION = "Mini fichas para empezar en YopNext: mover un objeto, saltar, puntos, vidas, cambiar de escena, reproducir un sonido… Una imagen de los nodos conectados y sus ajustes."
DEPUIS = "Los nombres **btn1**, **player**, **coin**… son ejemplos: usa los nombres de tus objetos."
PIED = "YopNext · Lo básico con los nodos"
BLOCS = [

 ('h2', "Mover un objeto con un botón", 'deplacer-bouton'),
 ('p', "Con cada toque en **btn1**, **player** avanza un metro hacia la derecha."),
 ('img', 'bases/{langue}/deplacer_bouton.png', "{N:Au clic sur un objet} → {N:Déplacer de}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: elige **btn1**.",
  "**{N:Déplacer de}**: elige **player**, **{N:X en plus}** = 1, **{N:Y en plus}** = 0.",
 ]),
 ('tip', "Hacia la izquierda: X = -1. Hacia arriba: X = 0 e Y = 1. Las distancias están en metros: con 10, el objeto saldría enseguida de la pantalla."),

 ('h2', "Avanzar mientras se pulsa", 'tenir'),
 ('p', "**player** avanza mientras el dedo siga en **btn1** y se para al levantarlo."),
 ('img', 'bases/{langue}/tenir.png', "{N:Au clic sur un objet} → {N:Avancer} · {N:Fin de clic sur un objet} → {N:Arrêter}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: elige **btn1**.",
  "**{N:Avancer}**: elige **player**, 3 m/s.",
  "**{N:Fin de clic sur un objet}**: elige **btn1**.",
  "**{N:Arrêter}**: elige **player**.",
 ]),
 ('tip', "Son dos cadenas pequeñas y separadas. Para ir hacia la izquierda, pon -3."),

 ('h2', "Saltar con un botón", 'sauter'),
 ('p', "Con cada toque en **btn1**, **player** salta."),
 ('img', 'bases/{langue}/sauter.png', "{N:Au clic sur un objet} → {N:Sauter}"),
 ('ul', [
  "**Antes**: el comportamiento de **player** es **{N:Tombe (gravité)}** y el del suelo es **{N:Solide (ne bouge pas)}**.",
  "**{N:Au clic sur un objet}**: elige **btn1**.",
  "**{N:Sauter}**: elige **player**, 2 m.",
 ]),
 ('tip', "Con el [comportamiento](guide:comportement) **{N:Personnage de plateforme}**, el botón de salto ya está: no hace falta ningún nodo."),

 ('h2', "Mostrar la puntuación", 'afficher-score'),
 ('p', "Cada toque en **btn1** suma 1 punto, y el texto de la pantalla se actualiza solo."),
 ('img', 'bases/{langue}/afficher_score.png', "{N:Au clic sur un objet} → {N:Ajouter à variable}"),
 ('ul', [
  "**Antes**: crea una variable **score**, un número entero que empieza en 0 ([cómo se hace](guide:variables)).",
  "**{N:Texte}**: pon un objeto **{N:Texte}** y escribe dentro `Score: {score}`. Durante el juego, `{score}` se convierte en el número. ¡Sin ningún nodo!",
  "**{N:Au clic sur un objet}**: elige **btn1**.",
  "**{N:Ajouter à variable}**: elige **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Funciona con todas tus variables, por ejemplo `Lives: {lives}`."),

 ('h2', "Recoger una moneda", 'ramasser'),
 ('p', "Cuando **player** toca una moneda, esta desaparece y la puntuación sube 1. Estos 3 nodos sirven para todas las monedas."),
 ('img', 'bases/{langue}/ramasser.png', "{N:Quand touche un tag} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**Antes**: en los ajustes de cada moneda, escribe **coin** en la casilla **{N:Tag}**. Es una etiqueta común a varios objetos.",
  "**{N:Quand touche un tag}**: elige **player**, **{N:Tag}** = **coin**.",
  "**{N:Détruire}**: elige **{N:L'objet concerné}**. Es la moneda que se acaba de tocar.",
  "**{N:Ajouter à variable}**: elige **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Para añadir un sonido, conecta **{N:Jouer un son}** al final."),

 ('h2', "Perder una vida", 'perdre-vie'),
 ('p', "Cuando **player** toca a un enemigo, pierde una vida."),
 ('img', 'bases/{langue}/perdre_vie.png', "{N:Quand touche un tag} → {N:Ajouter à variable}"),
 ('ul', [
  "**Antes**: crea una variable **lives** que empieza en 3 y escribe **enemy** en la casilla **{N:Tag}** de cada enemigo.",
  "**{N:Quand touche un tag}**: elige **player**, **{N:Tag}** = **enemy**.",
  "**{N:Ajouter à variable}**: elige **lives**, **{N:Combien en plus}** = -1.",
 ]),
 ('tip', "Para ganar una vida, haz lo mismo con 1 en lugar de -1."),

 ('h2', "Volver a empezar cuando no quedan vidas", 'recommencer'),
 ('p', "En cuanto **lives** llega a 0, el juego vuelve a empezar desde el principio, con todas las vidas."),
 ('img', 'bases/{langue}/recommencer.png', "{N:Variable changée} → {N:Si variable} → {N:Recommencer le jeu}"),
 ('ul', [
  "**{N:Variable changée}**: elige **lives**.",
  "**{N:Si variable}**: elige **lives**, **{N:est au plus}**, 0.",
 ]),
 ('tip', "Conecta el último nodo a la salida **{N:oui}**. Esta ficha va con «Perder una vida»."),

 ('h2', "Hacer algo cuando la puntuación es 10", 'score-10'),
 ('p', "En cuanto **score** llega a 10, aparece un mensaje."),
 ('img', 'bases/{langue}/score_10.png', "{N:Variable changée} → {N:Si variable} → {N:Petit message}"),
 ('ul', [
  "**{N:Variable changée}**: elige **score**.",
  "**{N:Si variable}**: elige **score**, **{N:est égale à}**, 10.",
  "**{N:Petit message}**: **{N:Le texte}** = **¡Ganaste!**",
 ]),
 ('tip', "Si la puntuación puede pasar de 9 a 12, elige **{N:est au moins}** en lugar de **{N:est égale à}**. Conecta el último nodo a la salida **{N:oui}**."),

 ('h2', "Cambiar de escena", 'changer-scene'),
 ('p', "Un toque en **btn1** abre otra escena."),
 ('img', 'bases/{langue}/changer_scene.png', "{N:Au clic sur un objet} → {N:Aller à la scène}"),
 ('ul', [
  "**Antes**: crea la segunda escena.",
  "**{N:Au clic sur un objet}**: elige **btn1**.",
  "**{N:Aller à la scène}**: elige **Level 2**.",
 ]),
 ('tip', "Para un cambio más suave, usa el nodo **{N:Aller à la scène en fondu}**."),
 ('tip', "En el editor, para pasar rápido de una escena a otra: toca el nombre de la escena, arriba, y luego toca **dos veces** la escena que quieras. Se abre y la ventana se cierra."),

 ('h2', "Ocultar y mostrar un objeto", 'cacher-montrer'),
 ('p', "**btn1** oculta a **player**, **btn2** lo hace volver."),
 ('img', 'bases/{langue}/cacher_montrer.png', "{N:Au clic sur un objet} → {N:Cacher} · {N:Au clic sur un objet} → {N:Montrer}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: elige **btn1**.",
  "**{N:Cacher}**: elige **player**.",
  "**{N:Au clic sur un objet}**: elige **btn2**.",
  "**{N:Montrer}**: elige **player**.",
 ]),
 ('tip', "Con **{N:Détruire}**, el objeto desaparece para siempre. Con **{N:Cacher}**, puede volver."),

 ('h2', "Reproducir un sonido", 'jouer-son'),
 ('p', "Con cada toque en **btn1** suena un sonido."),
 ('img', 'bases/{langue}/jouer_son.png', "{N:Au clic sur un objet} → {N:Jouer un son}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: elige **btn1**.",
  "**{N:Jouer un son}**: elige **{N:Pièce}**.",
 ]),
 ('tip', "Los sonidos que has añadido a tu proyecto están en la misma lista."),

 ('h2', "Esperar y luego actuar", 'attendre'),
 ('p', "2 segundos después del toque en **btn1**, **player** desaparece."),
 ('img', 'bases/{langue}/attendre.png', "{N:Au clic sur un objet} → {N:Attendre} → {N:Cacher}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: elige **btn1**.",
  "**{N:Attendre}**: 2 s.",
  "**{N:Cacher}**: elige **player**.",
 ]),
 ('tip', "Durante la espera, el resto del juego continúa."),

 ('h2', "Disparar una bala", 'tirer'),
 ('p', "Con cada toque en **btn1**, **player** dispara una bala hacia delante."),
 ('img', 'bases/{langue}/tirer.png', "{N:Au clic sur un objet} → {N:Tirer}"),
 ('ul', [
  "**Antes**: pon un objeto **bullet** fuera de la pantalla. Es el modelo: cada disparo hace una copia.",
  "**{N:Au clic sur un objet}**: elige **btn1**.",
  "**{N:Tirer}**: elige **player**, **bullet**, 8 m/s.",
 ]),
 ('tip', "En **{N:Tirer}** se elige primero quién dispara y luego la bala. La bala desaparece sola cuando sale de la pantalla."),

 ('h2', "Destruir un enemigo con una bala", 'toucher-ennemi'),
 ('p', "Cuando una bala toca a un enemigo, el enemigo desaparece."),
 ('img', 'bases/{langue}/toucher_ennemi.png', "{N:Quand touche un tag} → {N:Détruire}"),
 ('ul', [
  "**Antes**: escribe **enemy** en la casilla **{N:Tag}** de cada enemigo.",
  "**{N:Quand touche un tag}**: elige **bullet**, **{N:Tous ses pareils}**, **{N:Tag}** = **enemy**.",
  "**{N:Détruire}**: elige **{N:L'objet concerné}**. Es el enemigo que se acaba de tocar.",
 ]),
 ('tip', "Esta ficha va con «Disparar una bala». Para ganar puntos, conecta **{N:Ajouter à variable}** al final."),

 ('h2', "Un enemigo que persigue al jugador", 'poursuivre'),
 ('p', "Desde el inicio del juego, el enemigo va hacia **player** y lo sigue por todas partes."),
 ('img', 'bases/{langue}/poursuivre.png', "{N:Au démarrage} → {N:Poursuivre}"),
 ('ul', [
  "**{N:Poursuivre}**: elige **enemy**, **player**, 2 m/s.",
 ]),
 ('tip', "Se elige primero quién persigue y luego a quién persigue. Para dar una oportunidad al jugador, deja al enemigo más lento que él."),

 ('h2', "Hacer aparecer enemigos", 'apparaitre'),
 ('p', "Cada 2 segundos, un nuevo enemigo cae desde lo alto de la pantalla, nunca en el mismo sitio."),
 ('img', 'bases/{langue}/apparaitre.png', "{N:Toutes les} → {N:Créer une copie à} · {N:Nombre au hasard}"),
 ('ul', [
  "**Antes**: pon un objeto **enemy** fuera de la pantalla, con el [comportamiento](guide:comportement) **{N:Tombe (gravité)}**. Es el modelo.",
  "**{N:Toutes les}**: 2 s.",
  "**{N:Créer une copie à}**: elige **enemy**, **{N:Y}** = 5.",
  "**{N:Nombre au hasard}**: **{N:De}** = -6, **{N:À}** = 6. Conecta su rombo verde a la casilla **{N:X}**.",
 ]),
 ('tip', "El nodo verde da un número distinto cada vez. Para que los enemigos lleguen siempre al mismo sitio, quítalo y escribe un número en **{N:X}**."),

 ('h2', "Tocar un objeto para hacerlo desaparecer", 'toucher-detruire'),
 ('p', "Tocas el globo: desaparece y ganas 1 punto."),
 ('img', 'bases/{langue}/toucher_detruire.png', "{N:Au clic sur un objet} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: elige **balloon**.",
  "**{N:Détruire}**: elige **balloon**.",
  "**{N:Ajouter à variable}**: elige **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Un objeto se toca igual que un botón: no hace falta poner un botón encima."),

 ('h2', "Una llave que abre una puerta", 'cle-porte'),
 ('p', "Cuando **player** toca la llave, la llave y la puerta desaparecen. ¡El paso queda libre!"),
 ('img', 'bases/{langue}/cle_porte.png', "{N:Quand se touchent} → {N:Détruire} → {N:Détruire}"),
 ('ul', [
  "**Antes**: el comportamiento de la puerta es **{N:Solide (ne bouge pas)}**: bloquea el paso.",
  "**{N:Quand se touchent}**: elige **player**, **key**.",
  "**{N:Détruire}**: elige **key**.",
  "**{N:Détruire}**: elige **door**.",
 ]),
 ('tip', "Para un ruido de puerta, conecta **{N:Jouer un son}** al final."),

 ('h2', "Saber cuándo se entra en una zona", 'zone'),
 ('p', "Una zona es un rectángulo **invisible durante el juego**. Sirve para lanzar algo cuando **player** entra, y otra cosa cuando sale: un mensaje, una puerta, una trampa, la meta…"),
 ('img', 'bases/{langue}/zone_scene.png', "En el editor la zona se ve: es el rectángulo verde seleccionado."),
 ('img', 'bases/{langue}/zone.png', "{N:Quand se touchent} → {N:Petit message} · {N:Ne se touchent plus} → {N:Petit message}"),
 ('ul', [
  "**Antes**: toca **{N:+ Ajouter...}** → **{N:Zone}**. Ponla donde quieras y tira de sus tiradores para agrandarla.",
  "**{N:Quand se touchent}**: elige **player**, **{N:Zone}**.",
  "**{N:Petit message}**: **{N:Le texte}** = **¡Hola!**",
  "**{N:Ne se touchent plus}**: elige **player**, **{N:Zone}**.",
  "**{N:Petit message}**: **{N:Le texte}** = **¡Adiós!**",
 ]),
 ('img', 'bases/{langue}/zone_jeu.png', "Durante el juego es invisible, pero **player** está dentro: aparece el mensaje. La línea de puntos, añadida aquí, muestra dónde está."),
 ('tip', "En lugar del mensaje, conecta lo que quieras: **{N:Détruire}**, **{N:Jouer un son}**, **{N:Aller à la scène}**…"),
 ('tip', "La zona no bloquea a **player**: la atraviesa. Para hacer un muro invisible, elige el [comportamiento](guide:comportement) **{N:Solide (ne bouge pas)}**. Y deja la zona recta: si la giras, sigue reaccionando como si estuviera recta."),

 ('h2', "Volver al inicio al caer", 'tomber'),
 ('p', "Si **player** cae en un agujero, vuelve al lugar donde estaba al principio."),
 ('img', 'bases/{langue}/tomber.png', "{N:Tombe dans le vide} → {N:Remettre au départ}"),
 ('ul', [
  "**{N:Tombe dans le vide}**: elige **player**.",
  "**{N:Remettre au départ}**: elige **player**.",
 ]),
 ('tip', "Para perder también una vida, conecta **{N:Ajouter à variable}** al final, con **lives** y -1."),

 ('h2', "La cámara sigue al jugador", 'camera-suit'),
 ('p', "La vista se mueve con **player**: tu nivel puede ser mucho más grande que la pantalla."),
 ('img', 'bases/{langue}/camera_suit.png', "{N:Au démarrage} → {N:La caméra suit}"),
 ('ul', [
  "**{N:La caméra suit}**: elige **player**.",
 ]),
 ('tip', "Pon un decorado en la escena. Sobre un fondo vacío no se nota que la cámara se mueve."),

 ('h2', "Una cuenta atrás", 'temps'),
 ('p', "El tiempo baja 1 cada segundo y se detiene en 0."),
 ('img', 'bases/{langue}/temps.png', "{N:Toutes les} → {N:Si variable} → {N:Ajouter à variable}"),
 ('ul', [
  "**Antes**: crea una variable **time** que empieza en 30 y pon un objeto **{N:Texte}** donde escribes `Time: {time}`.",
  "**{N:Toutes les}**: 1 s.",
  "**{N:Si variable}**: elige **time**, **{N:est plus grande que}**, 0.",
  "**{N:Ajouter à variable}**: elige **time**, **{N:Combien en plus}** = -1.",
 ]),
 ('tip', "Para hacer algo cuando se acaba el tiempo, usa la ficha [Hacer algo cuando la puntuación es 10](#score-10), con **time** y 0. Conecta bien el último nodo a la salida **{N:oui}**."),

 ('h2', "Un número al azar", 'hasard'),
 ('p', "Cada toque en **btn1** saca un número del 1 al 6, como un dado."),
 ('img', 'bases/{langue}/hasard.png', "{N:Au clic sur un objet} → {N:Tirer au hasard}"),
 ('ul', [
  "**Antes**: crea una variable **number** y pon un objeto **{N:Texte}** donde escribes `{number}`.",
  "**{N:Au clic sur un objet}**: elige **btn1**.",
  "**{N:Tirer au hasard}**: elige **number**, **{N:De}** = 1, **{N:À}** = 6.",
 ]),
 ('tip', "Para una posibilidad de cada dos, saca un número del 1 al 2."),

 ('h2', "Poner música", 'musique'),
 ('p', "La música empieza con el juego y se repite sin parar."),
 ('img', 'bases/{langue}/musique.png', "{N:Au démarrage} → {N:Jouer une musique}"),
 ('ul', [
  "**Antes**: añade una música a los **{N:Assets}** de tu proyecto, o créala con la [herramienta Música](guide:musique).",
  "**{N:Jouer une musique}**: elige **game**.",
 ]),
 ('tip', "La música sigue al cambiar de escena. Para pararla: **{N:Arrêter la musique}**."),

 ('h2', "Guardar la puntuación al cerrar el juego", 'garder-partie'),
 ('p', "La puntuación se guarda en cada cambio y vuelve al abrir de nuevo el juego."),
 ('img', 'bases/{langue}/garder_partie.png', "{N:Variable changée} → {N:Garder la partie} · {N:Au démarrage} → {N:Reprendre la partie}"),
 ('ul', [
  "**{N:Variable changée}**: elige **score**.",
 ]),
 ('tip', "Se guardan todas las variables del juego, no solo la puntuación. Para empezar de cero: **{N:Effacer la partie gardée}**."),

 ('h2', "Poner el juego en pausa", 'pause'),
 ('p', "**btn1** lo detiene todo, **btn2** reanuda el juego."),
 ('img', 'bases/{langue}/pause.png', "{N:Au clic sur un objet} → {N:Pause du jeu} · {N:Au clic sur un objet} → {N:Pause du jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: elige **btn1**.",
  "**{N:Pause du jeu}**: elige **{N:Mettre en pause}**.",
  "**{N:Au clic sur un objet}**: elige **btn2**.",
  "**{N:Pause du jeu}**: elige **{N:Reprendre}**.",
 ]),
 ('tip', "Los botones siguen funcionando durante la pausa: así se puede continuar."),

 ('h2', "Hacer hablar a un personaje", 'dialogue'),
 ('p', "Cuando **player** toca a **friend**, aparece una frase en la parte de abajo de la pantalla."),
 ('img', 'bases/{langue}/dialogue.png', "{N:Quand se touchent} → {N:Dire}"),
 ('ul', [
  "**{N:Quand se touchent}**: elige **player**, **friend**.",
  "**{N:Dire}**: **{N:Qui parle}** = **friend**, **{N:Le texte}** = **¡Hola!**",
 ]),
 ('tip', "Se toca la frase para cerrarla. El juego sigue por detrás: para detenerlo, usa también la ficha [Poner el juego en pausa](#pause)."),

 ('h2', "Cambiar la imagen de un objeto", 'changer-image'),
 ('p', "Un toque en **btn1** le da otra imagen a **player**."),
 ('img', 'bases/{langue}/changer_image.png', "{N:Au clic sur un objet} → {N:Changer l'image}"),
 ('ul', [
  "**Antes**: **player** es una imagen, y una segunda imagen, **happy**, está en los **{N:Assets}** de tu proyecto.",
  "**{N:Au clic sur un objet}**: elige **btn1**.",
  "**{N:Changer l'image}**: elige **player**, **{N:Nom de l'image}** = **happy**.",
 ]),
 ('tip', "Escribe el nombre de la imagen exactamente como en los **{N:Assets}**."),

 ('h2', "Agrandar un objeto", 'grandir'),
 ('p', "Un toque en **btn1** hace a **player** el doble de grande, en medio segundo."),
 ('img', 'bases/{langue}/grandir.png', "{N:Au clic sur un objet} → {N:Grandir en douceur}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: elige **btn1**.",
  "**{N:Grandir en douceur}**: elige **player**, **{N:Taille}** = 2, **{N:Secondes}** = 0.5.",
 ]),
 ('tip', "Para volver al tamaño normal: 1. Para encoger: 0.5."),

 ('h2', "Un objeto que sigue al dedo", 'suivre-doigt'),
 ('p', "Mientras el dedo está en la pantalla, **player** va hacia él."),
 ('img', 'bases/{langue}/suivre_doigt.png', "{N:Au démarrage} → {N:Suivre le doigt}"),
 ('ul', [
  "**{N:Suivre le doigt}**: elige **player**, 10 m/s.",
 ]),
 ('tip', "Al levantar el dedo, se detiene. Para que deje de seguirlo del todo, pon 0 m/s."),

 ('h2', "Una plataforma que va y viene", 'aller-retour'),
 ('p', "Desde el inicio del juego, la plataforma avanza 3 m, vuelve y empieza otra vez."),
 ('img', 'bases/{langue}/aller_retour.png', "{N:Au démarrage} → {N:Aller-retour}"),
 ('ul', [
  "**{N:Aller-retour}**: elige **platform**, 3 m.",
 ]),
 ('tip', "También sirve para un enemigo que hace su ronda. Para llevar al jugador, usa mejor el [comportamiento](guide:comportement) **{N:Plateforme mobile}**: sin ningún nodo."),

 ('h2', "Guardar la mejor puntuación", 'record'),
 ('p', "Cuando la puntuación supera el récord, el récord toma su valor."),
 ('img', 'bases/{langue}/record.png', "{N:Variable changée} → {N:Si variable} → {N:Modifier variable} · {N:Valeur de variable}"),
 ('ul', [
  "**Antes**: crea dos variables, **score** y **record**, que empiezan en 0.",
  "**{N:Variable changée}**: elige **score**.",
  "**{N:Si variable}**: elige **record**, **{N:est plus petite que}**.",
  "**{N:Modifier variable}**: elige **record**.",
  "**{N:Valeur de variable}**: elige **score**. Conecta su rombo verde a las dos casillas, como en la imagen.",
 ]),
 ('tip', "Para recuperar el récord la próxima vez, usa también la ficha [Guardar la puntuación al cerrar el juego](#garder-partie) con dos cambios: elige **record** en lugar de **score**, y conecta **{N:Modifier variable}** (**score**, 0) después de **{N:Reprendre la partie}**, para que la puntuación vuelva a empezar en 0."),

 ('h2', "Hacer girar un objeto", 'tourner'),
 ('p', "Desde el inicio del juego, la rueda gira sin parar."),
 ('img', 'bases/{langue}/tourner.png', "{N:Au démarrage} → {N:Tourner}"),
 ('ul', [
  "**{N:Tourner}**: elige **wheel**, 90 °/s.",
 ]),
 ('tip', "90 °/s es una vuelta en 4 segundos. Con -90, gira en el otro sentido."),

 ('h2', "Hacer temblar la pantalla", 'trembler'),
 ('p', "Cuando **player** toca a un enemigo, la pantalla tiembla y se oye un golpe."),
 ('img', 'bases/{langue}/trembler.png', "{N:Quand touche un tag} → {N:Tremblement} → {N:Jouer un son}"),
 ('ul', [
  "**Antes**: escribe **enemy** en la casilla **{N:Tag}** de cada enemigo.",
  "**{N:Quand touche un tag}**: elige **player**, **{N:Tag}** = **enemy**.",
  "**{N:Tremblement}**: 0.4 s.",
  "**{N:Jouer un son}**: elige **{N:Coup}**.",
 ]),
 ('tip', "Usa un temblor corto: basta con menos de medio segundo."),

 ('h2', "Estrellas al recoger algo", 'etoiles'),
 ('p', "La moneda desaparece en una pequeña lluvia de estrellas."),
 ('img', 'bases/{langue}/etoiles.png', "{N:Quand touche un tag} → {N:Salve de particules} → {N:Détruire}"),
 ('ul', [
  "**Antes**: escribe **coin** en la casilla **{N:Tag}** de cada moneda.",
  "**{N:Quand touche un tag}**: elige **player**, **{N:Tag}** = **coin**.",
  "**{N:Salve de particules}**: elige **{N:L'objet concerné}**, **{N:Étoiles}**.",
  "**{N:Détruire}**: elige **{N:L'objet concerné}**. Es la moneda que se acaba de tocar.",
 ]),
 ('tip', "Pon **{N:Détruire}** al final. Para los puntos, conecta después **{N:Ajouter à variable}**."),

 ('h2', "Ir a un lugar preciso", 'glisser'),
 ('p', "Un toque en **btn1** hace deslizar a **player** hasta un punto, en 1 segundo."),
 ('img', 'bases/{langue}/glisser.png', "{N:Au clic sur un objet} → {N:Glisser vers un point}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: elige **btn1**.",
  "**{N:Glisser vers un point}**: elige **player**, 1 s, **{N:X}** = 4, **{N:Y}** = 1.",
 ]),
 ('tip', "El punto X = 0, Y = 0 es el centro de la escena. Para llegar de golpe, usa **{N:Placer à}**."),

 ('h2', "Saltar tocando la pantalla", 'toucher-ecran'),
 ('p', "Se toca la pantalla en cualquier sitio: **player** salta."),
 ('img', 'bases/{langue}/toucher_ecran.png', "{N:Au toucher de l'écran} → {N:Sauter}"),
 ('ul', [
  "**Antes**: el comportamiento de **player** es **{N:Tombe (gravité)}**, el del suelo es **{N:Solide (ne bouge pas)}**.",
  "**{N:Sauter}**: elige **player**, 2 m.",
 ]),
 ('tip', "Práctico en un teléfono: no hace falta un botón."),

 ('h2', "Moverse con un joystick", 'joystick'),
 ('p', "El jugador empuja el joystick y **player** va en esa dirección."),
 ('img', 'bases/{langue}/joystick.png', "{N:Au démarrage} → {N:Bouger au joystick}"),
 ('ul', [
  "**{N:Bouger au joystick}**: elige **player**, 4 m/s.",
 ]),
 ('tip', "El joystick aparece solo en la pantalla durante el juego. Para ir más rápido, aumenta los m/s."),

 ('h2', "Quedarse dentro de la pantalla", 'rester-ecran'),
 ('p', "Los bordes de la pantalla detienen a **player**."),
 ('img', 'bases/{langue}/rester_ecran.png', "{N:Au démarrage} → {N:Garder dans l'écran}"),
 ('ul', [
  "**{N:Garder dans l'écran}**: elige **player**, **{N:Oui}**.",
 ]),
 ('tip', "Para que salga por el otro lado, usa **{N:Traverser l'écran}** en su lugar."),

 ('h2', "Poner un objeto en el lugar correcto", 'poser'),
 ('p', "Se arrastra **apple** con el dedo. Si se suelta sobre **basket**, has ganado."),
 ('img', 'bases/{langue}/poser.png', "{N:Quand on lâche un objet} → {N:Si se touchent} → {N:Petit message}"),
 ('ul', [
  "**Antes**: el comportamiento de **apple** es **{N:Glissé au doigt}**, con **{N:Gravité (0 = flotte)}** = 0 y **{N:Freinage}** = 10: se queda donde se suelta.",
  "**{N:Quand on lâche un objet}**: elige **apple**.",
  "**{N:Si se touchent}**: elige **apple**, **basket**.",
  "**{N:Petit message}**: **{N:Le texte}** = **¡Ganaste!**",
 ]),
 ('tip', "Con la salida **{N:non}** puedes devolver el objeto a su sitio: conecta **{N:Remettre au départ}**."),

 ('h2', "Cambiar un texto", 'changer-texte'),
 ('p', "Un toque en **btn1** cambia lo que está escrito en la pantalla."),
 ('img', 'bases/{langue}/changer_texte.png', "{N:Au clic sur un objet} → {N:Modifier le texte}"),
 ('ul', [
  "**Antes**: añade un objeto **{N:Texte}** y llámalo **text**.",
  "**{N:Au clic sur un objet}**: elige **btn1**.",
  "**{N:Modifier le texte}**: elige **text**, **{N:Le texte}** = **¡Hola!**",
 ]),
 ('tip', "Para mostrar una variable, escribe su nombre entre llaves, por ejemplo `{score}`."),

 ('h2', "Parpadear al recibir un golpe", 'clignoter'),
 ('p', "Cuando **player** toca a un enemigo, parpadea durante 1 segundo."),
 ('img', 'bases/{langue}/clignoter.png', "{N:Quand touche un tag} → {N:Clignoter}"),
 ('ul', [
  "**Antes**: escribe **enemy** en la casilla **{N:Tag}** de cada enemigo.",
  "**{N:Quand touche un tag}**: elige **player**, **{N:Tag}** = **enemy**.",
  "**{N:Clignoter}**: elige **player**, 1 s.",
 ]),
 ('tip', "Para perder también una vida, usa la ficha [Perder una vida](#perdre-vie) y conecta después **{N:Clignoter}**."),

 ('h2', "Un enemigo que aguanta 3 golpes", 'plusieurs-coups'),
 ('p', "Cada toque en el enemigo le quita una vida. Al tercero, desaparece."),
 ('img', 'bases/{langue}/plusieurs_coups.png', "{N:Au démarrage} → {N:Donner de la vie} · {N:Au clic sur un objet} → {N:Enlever de la vie} · {N:Quand n'a plus de vie} → {N:Détruire}"),
 ('ul', [
  "**{N:Donner de la vie}**: elige **enemy**, **{N:Points de vie}** = 3.",
  "**{N:Au clic sur un objet}**: elige **enemy**.",
  "**{N:Enlever de la vie}**: elige **enemy**, **{N:Combien}** = 1.",
  "**{N:Quand n'a plus de vie}**: elige **enemy**.",
  "**{N:Détruire}**: elige **enemy**.",
 ]),
 ('tip', "Con una bala: empieza por **{N:Quand touche un tag}**, como en la ficha [Destruir un enemigo con una bala](#toucher-ennemi), y elige **{N:L'objet concerné}** en **{N:Enlever de la vie}**."),

 ('h2', "Una barra de vida", 'barre-vie'),
 ('p', "Una pequeña barra encima de **player** muestra las vidas que quedan."),
 ('img', 'bases/{langue}/barre_vie.png', "{N:Au démarrage} → {N:Barre au-dessus} · {N:Variable changée} · {N:Valeur de variable}"),
 ('ul', [
  "**Antes**: crea una variable **lives**, un número entero que empieza en 3.",
  "**{N:Barre au-dessus}**: elige **player**, **{N:Maximum}** = 3.",
  "**{N:Variable changée}**: elige **lives**.",
  "**{N:Valeur de variable}**: elige **lives**. Conecta su rombo verde a la casilla **{N:Valeur}**.",
 ]),
 ('tip', "Los dos eventos van al mismo nodo: la barra está desde el principio y cambia con cada vida perdida. Para perder una vida: [Perder una vida](#perdre-vie)."),

 ('h2', "No disparar demasiado rápido", 'tir-delai'),
 ('p', "Aunque se toque **btn1** muy rápido, sale como mucho una bala cada 0,5 segundos."),
 ('img', 'bases/{langue}/tir_delai.png', "{N:Au clic sur un objet} → {N:Pas plus souvent que} → {N:Tirer}"),
 ('ul', [
  "**Antes**: prepara la bala como en la ficha [Disparar una bala](#tirer).",
  "**{N:Au clic sur un objet}**: elige **btn1**.",
  "**{N:Pas plus souvent que}**: 0.5 s.",
  "**{N:Tirer}**: elige **player**, **bullet**, 8 m/s.",
 ]),
 ('tip', "Conecta bien **{N:Tirer}** a la salida **{N:oui}**. También sirve para un salto o un golpe de espada."),

 ('h2', "Reiniciar cuando se acaba el tiempo", 'temps-fini'),
 ('p', "Después de 30 segundos, la escena vuelve a empezar."),
 ('img', 'bases/{langue}/temps_fini.png', "{N:Au démarrage} → {N:Compte à rebours} · {N:Fin du compte à rebours} → {N:Recommencer la scène}"),
 ('ul', [
  "**{N:Compte à rebours}**: **{N:Nom}** = **timer**, **{N:Secondes}** = 30.",
  "**{N:Fin du compte à rebours}**: **{N:Nom}** = **timer**.",
 ]),
 ('tip', "Escribe el mismo nombre en los dos nodos. Para mostrar los segundos en la pantalla, usa mejor la ficha [Una cuenta atrás](#temps)."),

 ('h2', "Cambiar de escena suavemente", 'fondu'),
 ('p', "Un toque en **btn1**: la pantalla se pone negra y luego aparece la nueva escena."),
 ('img', 'bases/{langue}/fondu.png', "{N:Au clic sur un objet} → {N:Aller à la scène en fondu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: elige **btn1**.",
  "**{N:Aller à la scène en fondu}**: elige **Level 2**, 0.5 s.",
 ]),
 ('tip', "Para un paso más lento, pon 1 s."),

 ('h2', "Quitar y poner el sonido", 'couper-son'),
 ('p', "**btn1** quita todos los sonidos, **btn2** los vuelve a poner."),
 ('img', 'bases/{langue}/couper_son.png', "{N:Au clic sur un objet} → {N:Volume général} · {N:Au clic sur un objet} → {N:Volume général}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: elige **btn1**.",
  "**{N:Volume général}**: elige **{N:Tout}**, 0 %.",
  "**{N:Au clic sur un objet}**: elige **btn2**.",
  "**{N:Volume général}**: elige **{N:Tout}**, 100 %.",
 ]),
 ('tip', "Para quitar solo la música, elige **{N:Musique}** en lugar de **{N:Tout}**."),

 ('h2', "Un botón para salir", 'quitter'),
 ('p', "Un toque en **btn1** cierra el juego."),
 ('img', 'bases/{langue}/quitter.png', "{N:Au clic sur un objet} → {N:Quitter le jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: elige **btn1**.",
 ]),
 ('tip', "En YopNext, el juego se detiene y vuelves a tu proyecto."),
]
