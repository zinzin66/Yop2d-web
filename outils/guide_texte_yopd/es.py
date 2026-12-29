"""Guide « Écrire et placer un texte » (YopNext), en espagnol (mêmes blocs que fr.py)."""
TITRE = "Escribir y colocar un texto en tu juego"
MENU = "Texto"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "En YopNext, la ventana Texto sirve para escribir una puntuación, una instrucción o un mensaje, colocarlo con el dedo sobre la escena real y elegir su fuente, su color y su contorno."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 252. Las capturas están en francés."
PIED = "YopNext · la ventana Texto"
BLOCS = [
 ('h2', "Lo que vamos a hacer", 'but'),
 ('p', "Una puntuación, una instrucción, el nombre de un botón: la ventana **Texto** permite **escribir**, **colocar** y **decorar** un texto en un mismo sitio, viendo tu escena real mientras lo ajustas."),
 ('tip', "Para un título grande con relieve, oro o llamas, mira mejor [Hacer un título bonito](guide:titres)."),

 ('h2', "1. Abrir la ventana", 'ouvrir'),
 ('ol', [
  "En una escena 2D, toca **{N:+ Ajouter}** y coloca un objeto **{N:Texte}**.",
  "**Tócalo dos veces**: la ventana se abre.",
 ]),
 ('p', "Otro camino: elige el texto y luego toca **{N:Modifier le texte...}** en sus ajustes, a la derecha."),
 ('img', 'texte_1.jpg', "A la derecha, debajo de la casilla del texto: el botón {N:Modifier le texte...}"),
 ('p', "También funciona con los botones, los paneles, las notas y los bocadillos. En una escena 3D, el texto se escribe directamente en sus ajustes."),

 ('h2', "2. Escribir", 'ecrire'),
 ('ol', [
  "Quédate en la página **{N:Écrire}** y toca **{N:Écrire...}**: se abre el teclado.",
  "Escribe tu texto. La tecla Intro pasa a la línea siguiente. La escena cambia mientras escribes.",
  "Toca **{N:Valider}** cuando hayas terminado.",
 ]),
 ('p', "Para mostrar un número que cambia, como una puntuación, toca **{N:+ Variable}** y elige tu variable. Se escribe entre llaves, por ejemplo `{score}`, y el juego la sustituye por su valor."),
 ('tip', "Una puntuación puede llegar a ser muy larga. Toca **{N:Essai : grands nombres}** para ver enseguida si hay sitio suficiente."),

 ('h2', "3. Colocar", 'placer'),
 ('img', 'texte_2.jpg', "La página {N:Placer}: el marco amarillo es la pantalla del juego, el marco azul es la caja del texto"),
 ('ul', [
  "**Con el dedo**: arrastra el texto. Aparecen guías rosas cuando está justo en el centro o alineado cerca de un borde.",
  "**{N:Dans l'écran}**: nueve casillas pequeñas para enviarlo con un toque a una esquina, a un borde o al centro.",
  "**Los cuadrados azules** cambian el tamaño de la caja, no el de las letras. Si la caja es estrecha, el texto pasa solo a la línea siguiente.",
  "**El círculo** de encima hace girar el texto.",
  "**{N:Toute la largeur}** estira la caja de un borde a otro de la pantalla. **{N:Ajuster au texte}** la ciñe a las palabras.",
  "**{N:Dans la boîte}**: el texto se pone a la izquierda, en el centro o a la derecha, y arriba, en medio o abajo.",
  "**{N:Entre les lignes}** separa las líneas, **{N:Marge}** deja un espacio vacío alrededor del texto.",
 ]),
 ('p', "**{N:Voir de près}** amplía la vista alrededor del texto. Tócalo otra vez para volver a ver toda la pantalla."),
 ('att', "Una franja roja te avisa cuando el texto se sale de su caja o de la pantalla. Sus botones lo corrigen con un toque: **{N:Agrandir la boîte}**, **{N:Rapetisser}** o **{N:Ramener dans l'écran}**."),
 ('tip', "**{N:Rapetisser pour tenir}** es útil para una puntuación o un juego en varios idiomas: las letras se hacen más pequeñas solo cuando falta sitio."),

 ('h2', "4. Darle estilo", 'style'),
 ('img', 'texte_3.jpg', "La página {N:Style}: fuente, tamaño, colores y contorno"),
 ('ul', [
  "**{N:Départ rapide}**: cuatro estilos ya hechos, **{N:Score}**, **{N:Dialogue}**, **{N:Comique}** y **{N:Pixel}**. Lo más fácil para empezar.",
  "**{N:Taille}** cambia el tamaño de las letras.",
  "**{N:Couleur du texte}**: doce colores, y el botón **...** para elegir cualquier otro.",
  "**{N:Contour}**, **{N:Ombre}** o **{N:Sans contour}**: un contorno oscuro hace que el texto se lea bien sobre cualquier fondo.",
 ]),
 ('p', "Para un botón o un panel, esta página solo ajusta la fuente y el color del texto."),

 ('h2', "5. Elegir la fuente", 'police'),
 ('p', "Toca **{N:Police}** arriba en la página **{N:Style}**. Cada nombre está escrito con su propia fuente."),
 ('img', 'texte_4.jpg', "Las 14 fuentes incluidas, e {N:Importer...} para las tuyas"),
 ('p', "Las fuentes incluidas son libres: puedes usarlas en un juego gratuito o en uno que vendas. **{N:Importer...}** toma un archivo `.ttf` o `.otf` de tu tableta."),
 ('p', "También puedes cambiar la fuente sin abrir la ventana, en los ajustes del texto, a la derecha."),
 ('att', "Antes de importar una fuente encontrada en Internet, comprueba que su licencia permite usarla en un juego."),

 ('h2', "6. Guardar o cancelar", 'garder'),
 ('ul', [
  "**↶** y **↷** deshacen o rehacen, tantas veces como haga falta.",
  "**{N:Valider}** lo guarda todo y cierra la ventana.",
  "**{N:Annuler}** cierra la ventana y deja el texto como estaba antes.",
 ]),
 ('p', "En el juego, el nodo **{N:Modifier le texte}** cambia las palabras. La caja, la fuente y los colores se quedan igual."),
]
