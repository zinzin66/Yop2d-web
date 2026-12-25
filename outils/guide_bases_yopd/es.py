"""Page « Les bases avec les nœuds » (YopD), langue : es. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "Lo básico con los nodos"
MENU = "Lo básico con los nodos"
SOUS_TITRE = "Mini fichas: una imagen, unos pocos nodos, los ajustes. Nada más."
DESCRIPTION = "Mini fichas para empezar en YopD: mover un objeto, saltar, puntos, vidas, cambiar de escena, reproducir un sonido… Una imagen de los nodos conectados y sus ajustes."
DEPUIS = "Los nombres **btn1**, **player**, **coin**… son ejemplos: usa los nombres de tus objetos."
PIED = "YopD · Lo básico con los nodos"
BLOCS = [
 ('ul', [
  "[Mover un objeto con un botón](#deplacer-bouton)",
  "[Avanzar mientras se pulsa](#tenir)",
  "[Saltar con un botón](#sauter)",
  "[Mostrar la puntuación](#afficher-score)",
  "[Recoger una moneda](#ramasser)",
  "[Perder una vida](#perdre-vie)",
  "[Volver a empezar cuando no quedan vidas](#recommencer)",
  "[Hacer algo cuando la puntuación es 10](#score-10)",
  "[Cambiar de escena](#changer-scene)",
  "[Ocultar y mostrar un objeto](#cacher-montrer)",
  "[Reproducir un sonido](#jouer-son)",
  "[Esperar y luego actuar](#attendre)",
 ]),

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
]
