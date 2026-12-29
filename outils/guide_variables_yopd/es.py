"""Guide « Les variables » (YopNext), en espagnol. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Las variables en YopNext"
MENU = "Variables"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "Crear una variable en YopNext para contar una puntuación, unas vidas o recordar un nombre: variable del juego, de la escena o de un objeto, con capturas."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 254. Las capturas están en inglés."
PIED = "YopNext · Variables"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "Una variable es una **caja con un nombre** que recuerda un valor durante el juego: la puntuación, las vidas, la llave encontrada, el nombre del jugador. Los nodos cambian lo que hay dentro."),

 ('h2', "¿Juego, escena u objeto?", 'portee'),
 ('ul', [
  "**{N:Jeu}**: el valor se conserva al cambiar de escena. Es la buena elección para una puntuación o unas vidas.",
  "**{N:Scène}**: sirve solo para esta escena y vuelve a empezar cada vez. Por ejemplo, las monedas de este nivel.",
  "**{N:Objet}**: cada objeto tiene la suya. Por ejemplo, una «vida» para cada enemigo.",
 ]),
 ('tip', "¿Dudas? Elige **{N:Jeu}**: funciona en todas partes."),

 ('h2', "Crear una variable", 'creer'),
 ('ol', [
  "A la izquierda, debajo de la lista **{N:Objets de la scène}**, toca **{N:Variables...}**",
  "Toca **{N:+ Variable}**: se abre una ventana pequeña.",
  "Elige **{N:Jeu}**, **{N:Scène}** u **{N:Objet}**. El botón **{N:Objet}** aparece si hay un objeto elegido.",
  "Escribe su nombre, por ejemplo puntos, y elige su tipo.",
  "**{N:Départ}**: su valor cuando empieza el juego. Después toca **{N:Valider}**.",
 ]),
 ('img', 'variables_2.jpg', "Una variable nueva, con los 5 tipos"),

 ('h2', "Los 5 tipos", 'sortes'),
 ('ul', [
  "**{N:Nombre entier}**: 0, 3, 100. Para una puntuación, unas vidas, unas monedas.",
  "**{N:Nombre à virgule}**: 1.5 o 0.25. Para una velocidad, una duración.",
  "**{N:Texte}**: una palabra o una frase, como un nombre.",
  "**{N:Oui / Non}**: la puerta está abierta, o no.",
  "**{N:Liste}**: varias cosas seguidas, como un inventario. Al inicio, sepáralas con comas: manzana, llave.",
 ]),

 ('h2', "La ventana {N:Variables}", 'fenetre'),
 ('img', 'variables_1.jpg', "La ventana {N:Variables}: las del juego, luego las de la escena, luego las del objeto elegido"),
 ('ul', [
  "Toca una variable para cambiarla. Si cambias su nombre, los nodos la siguen solos.",
  "**{N:Supprimer}** pide tocar dos veces. YopNext te dice antes cuántos nodos la usan.",
 ]),

 ('h2', "Para un solo objeto", 'objet'),
 ('ol', [
  "Toca el objeto en la escena.",
  "Abajo del todo en la ventana **{N:Réglages}**, toca **{N:+ Variable}**.",
  "Pon un nombre y un valor inicial, y toca **{N:Valider}**.",
 ]),
 ('img', 'variables_3.jpg', "Abierta desde el objeto, la ventana dice para quién es la variable"),
 ('tip', "Si copias el objeto, la copia tiene la misma variable, con su propio valor."),

 ('h2', "Usarla", 'servir'),
 ('ul', [
  "**{N:Modifier variable}**: poner un valor. **{N:Ajouter à variable}**: sumar 1 a la puntuación, quitar 1 vida con −1.",
  "**{N:Si variable}**: hacer algo solo si, por ejemplo, la puntuación pasa de 10.",
  "**{N:Variable changée}**: se inicia en cuanto cambia el valor.",
 ]),
 ('tip', "Para mostrarla al jugador, escribe su nombre entre llaves en un texto: `{puntos}`. Para la de un objeto: `{Enemigo.vida}`."),
 ('p', "Para una prueba rápida, marca **{N:Visible en jeu}**: su nombre y su valor se escriben arriba en la pantalla. Funciona con las variables del juego y de la escena, no con las de un objeto."),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**El nombre se rechaza**: empieza por una letra, sin signos especiales. Un espacio se convierte en un guion bajo _.",
  "**La puntuación vuelve a cero** al cambiar de escena: es una variable de la escena. Ábrela y elige **{N:Jeu}**.",
  "**Un nodo está rojo**: su variable se ha eliminado. Elige otra en el nodo.",
  "**Todo vuelve a empezar** al cerrar el juego: es normal. Para conservar los valores, usa los nodos **{N:Garder la partie}** y **{N:Reprendre la partie}**.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Para escribir una bonita puntuación en pantalla, lee [Texto](guide:texte). Para los demás ajustes, lee [Los ajustes de un objeto](guide:objet)."),
]
