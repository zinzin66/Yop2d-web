"""Guide « Faire un beau titre » (YopNext), en espagnol (mêmes blocs que fr.py)."""
TITRE = "Hacer un título bonito para tu juego"
MENU = "Títulos"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "En YopNext, la herramienta Títulos convierte un texto en el logo de un juego: 12 modelos, paletas de colores, relieve, imágenes dentro de las letras y animaciones, sin ningún nodo."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 252. Las capturas están en francés."
PIED = "YopNext · la herramienta Títulos"
BLOCS = [
 ('h2', "Lo que vamos a hacer", 'but'),
 ('p', "La herramienta **{N:Titres}** convierte unas pocas palabras en un **verdadero título de juego**: letras de oro, de hielo o de llamas, con relieve, una sombra e incluso una animación. Todo se hace tocando, **sin ningún programa de dibujo**."),
 ('tip', "¿Tienes prisa? Abre la herramienta, escribe tu título, toca un modelo y luego **{N:Poser dans la scène}**. Eso es todo."),

 ('h2', "1. Abrir la herramienta", 'ouvrir'),
 ('p', "En una escena 2D, toca **{N:Outils}** y luego **{N:Titres...}**."),
 ('img', 'menus/{langue}/outils.png', "El menú {N:Outils}: {N:Titres...} está en el grupo {N:Images et décors}"),
 ('p', "¿Ya tienes un texto en tu escena? Abre la [ventana Texto](guide:texte), página **{N:Style}**, y toca **{N:En faire un titre...}**: la herramienta se abre con tus palabras."),

 ('h2', "2. Escribir y elegir un modelo", 'modele'),
 ('ol', [
  "Escribe tu título en la casilla que está encima de la imagen. **{N:+ Ligne}** añade una línea, hasta cuatro.",
  "Toca uno de los doce **{N:Modèles}**, a la izquierda: cada uno está escrito en su propio estilo.",
  "Con dos dedos sobre la imagen, amplía o mueve la vista. **{N:Ajuster}** la vuelve a colocar bien, **{N:Fond}** cambia el color de detrás, para comprobar que el título se sigue leyendo bien.",
 ]),
 ('img', 'titres_1.jpg', "El modelo {N:Dessin animé} y la página {N:Couleurs}"),
 ('tip', "Toca una parte del título en la imagen, por ejemplo su contorno: la herramienta abre sola el ajuste que le corresponde."),

 ('h2', "3. Los colores", 'couleurs'),
 ('ul', [
  "**{N:Un toucher, tout change}**: doce grupos de colores que combinan bien. Empieza por aquí.",
  "**{N:Surprends-moi}** lo cambia todo al azar: el modelo, los colores, la fuente, la forma y la animación. Toca otra vez para tener otra idea.",
  "**{N:L'intérieur des lettres}**: **{N:Uni}**, **{N:Dégradé}**, **{N:Métal}** o **{N:Image}**.",
  "Debajo, cada botón cambia un solo color: el de arriba, el de abajo, el contorno, la sombra…",
 ]),

 ('h2', "4. La forma de las letras", 'lettres'),
 ('img', 'titres_2.jpg', "La página {N:Lettres}: la forma, el espacio y la fuente"),
 ('ul', [
  "**{N:Droit}**, **{N:Arc}**, **{N:Vague}**, **{N:Gonflé}** o **{N:Dansant}**: la forma de toda la línea.",
  "**{N:Entre les lettres}** y **{N:Entre les lignes}** separan o juntan el texto, **{N:Penché}** inclina las letras.",
  "**{N:Police}** cambia el dibujo de las letras. También puedes usar una fuente tuya.",
 ]),

 ('h2', "5. Los efectos", 'effets'),
 ('img', 'titres_3.jpg', "La página {N:Effets}: toca ON u OFF para encender o apagar un efecto, toca su nombre para ajustarlo"),
 ('p', "Hay siete: **{N:Contour}**, **{N:Deuxième contour}**, **{N:Épaisseur 3D}**, **{N:Bord en relief}**, **{N:Brillance}**, **{N:Ombre}** y **{N:Lueur}**."),
 ('tip', "Un contorno oscuro y una sombra suelen bastar para que un título se lea bien en todas partes."),

 ('h2', "6. Una imagen dentro de las letras", 'image'),
 ('img', 'titres_4.jpg', "La página {N:Image}: lava, madera, hierba, estrellas, piedra, tigre y lunares"),
 ('p', "Toca una imagen: rellena las letras. **{N:Mes images...}** muestra las de tu proyecto."),

 ('h2', "7. Animar el título", 'animer'),
 ('img', 'titres_5.jpg', "La página {N:Animer}: la animación se ve en la imagen"),
 ('ul', [
  "**{N:Reflet}**: una luz atraviesa las letras.",
  "**{N:Respire}**: el título crece y encoge suavemente.",
  "**{N:Flotte}**: sube y baja.",
  "**{N:Arrive}**: aparece al principio de la escena.",
  "**{N:Néon}**: parpadea como un letrero luminoso.",
 ]),
 ('p', "**{N:Vitesse}** ajusta el ritmo. La animación funciona en el juego **sin ningún nodo**."),

 ('h2', "8. Ponerlo en el juego", 'poser'),
 ('ol', [
  "Ponle un nombre a tu estilo, arriba a la izquierda.",
  "Toca **{N:Poser dans la scène}**: el título aparece en la escena, y su estilo se guarda en **{N:Mes titres}**.",
  "Arrástralo a su sitio, como cualquier otro objeto.",
 ]),
 ('ul', [
  "¿Has partido de un texto que **ya estaba en la escena**? Toca mejor **{N:Enregistrer}**: ese texto toma el estilo. {N:Poser dans la scène} añadiría otro.",
  "En la **{N:Bibliothèque...}**, la opción **{N:Titres}** muestra tus títulos y los modelos: un toque los coloca.",
 ]),
 ('p', "Un título sigue siendo un texto de verdad: el nodo **{N:Modifier le texte}** funciona, y una puntuación como `{score}` también. Para devolverle sus letras sencillas, elige **{N:Aucun}** en **{N:Style du titre}**, en sus ajustes."),
 ('att', "Los títulos se colocan en una escena 2D o en un HUD (lo que se queda fijo por encima del juego), no entre los objetos de una escena 3D."),
]
