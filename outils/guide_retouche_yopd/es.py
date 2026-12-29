"""Guide « Retoucher une image » (YopNext), en espagnol (mêmes blocs que fr.py)."""
TITRE = "Retocar una imagen en YopNext"
MENU = "Retoque"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "En YopNext, la herramienta Retoque corrige los pequeños defectos de una imagen sin salir del motor: borrar una raya que sobra, hacer transparente un fondo, repintar un detalle, recortar, voltear, aclarar. También sirve para dibujar en pixel art, imagen por imagen."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 279. Las capturas están en francés."
PIED = "YopNext · la herramienta Retoque"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "Una imagen importada suele tener un **pequeño defecto**: una raya que sobra, un fondo blanco que tapa el decorado, vacío alrededor del personaje, colores demasiado oscuros. La herramienta **{N:Retouche}** lo corrige **dentro de YopNext**, con el dedo, sin ningún programa de dibujo."),
 ('img', 'retouche_1.jpg', "La herramienta {N:Retouche}: la imagen a la izquierda, la barra de las 8 herramientas colocada encima, los ajustes a la derecha"),
 ('tip', "El tablero gris que hay detrás de la imagen no forma parte de la imagen: muestra lo que es **transparente**. En el juego, ahí se verá el decorado."),

 ('h2', "1. Abrir una imagen", 'ouvrir'),
 ('p', "Hay tres caminos, elige el que más te convenga:"),
 ('ul', [
  "**Desde la escena**: toca un objeto que muestre una de tus imágenes y luego toca el **icono del pincel** que hay bajo su nombre, en la ventana de ajustes del objeto.",
  "**Desde los {N:Assets}**: abre la carpeta **{N:Images}**, toca una imagen y luego **{N:Modifier}**.",
  "**Desde el menú {N:Outils}**: toca **{N:Retouche...}**. Si no hay ningún objeto de imagen elegido, aparecen miniaturas: toca la imagen que quieres retocar.",
 ]),
 ('p', "Para pasar a otra imagen sin cerrar la herramienta, toca el **icono de carpeta** arriba a la derecha. La **hoja con un +**, justo al lado, empieza un dibujo nuevo."),
 ('att', "Se retocan las imágenes **de tu proyecto** (las que has importado). Una imagen muy grande se reduce a 2048 píxeles de lado."),

 ('h2', "2. Moverse y hacer zoom", 'zoom'),
 ('ul', [
  "**Dos dedos** que se separan o se juntan: acercar y alejar, con cualquier herramienta.",
  "La herramienta **{N:Main}**: un dedo mueve la imagen y no se dibuja nada. Práctica para mirar sin riesgo.",
  "El botón del marco (a la derecha de las dos flechas): volver a ver **toda la imagen**.",
 ]),
 ('img', 'retouche_3.jpg', "Muy de cerca se ve cada píxel de la imagen: ideal para limpiar un borde"),
 ('tip', "¿Te molesta la barra de herramientas? Agárrala por su **asa de tres rayas**, a la izquierda, y déjala en otro sitio."),

 ('h2', "3. Las ocho herramientas", 'outils'),
 ('ul', [
  "**{N:Main}**: mover la imagen.",
  "**{N:Pinceau}**: pintar con el color elegido.",
  "**{N:Gomme}**: borrar. Lo que borras se vuelve transparente.",
  "**{N:Formes}**: dibujar una **línea**, un **rectángulo** o un **círculo**. Elige la forma en la parte de arriba de la ventana, arrastra el dedo y suelta. **{N:Contour}**: solo el borde. **{N:Plein}**: todo relleno.",
  "**{N:Pipette}**: toca la imagen para **coger su color**; la herramienta de antes vuelve sola.",
  "**{N:Pot}**: toca una zona y se rellena con el color.",
  "**{N:Fond}**: toca el fondo y se vuelve **transparente**. Es la herramienta que necesitas para quitar un fondo blanco.",
  "**{N:Sélection}**: desliza el dedo para trazar un marco y luego **{N:Rogner}** (quedarte solo con el marco), **{N:Effacer}** o **{N:Remplir}**. **{N:Tout}** coge toda la imagen. **{N:Copier}** o **{N:Couper}**, y luego **{N:Coller}**: desliza el trozo adonde quieras, incluso a otra imagen, y toca al lado para dejarlo.",
 ]),
 ('img', 'retouche_7.jpg', "La herramienta {N:Formes}: la forma se ve mientras arrastras, y su tamaño aparece a la derecha (aquí 12 × 12)"),
 ('p', "Debajo de los botones de arriba, a la derecha, la página **{N:Outil}** solo muestra los ajustes útiles para la herramienta elegida:"),
 ('ul', [
  "**{N:Couleur}**: toca el botón para abrir la ventana de colores, toca un color ya preparado, o escribe un código como `#F5D94A`. Lo más fácil para un retoque: la **{N:Pipette}**, que coge el color que está justo al lado del defecto.",
  "**{N:Taille}**: de 1 píxel (un detalle) a 200 píxeles (una zona grande). Los botones **−** y **+** cambian el tamaño paso a paso.",
  "**{N:Opacité}**: a 100, el trazo lo cubre todo; más bajo, deja ver lo que hay debajo.",
  "**{N:Bord net}** / **{N:Bord doux}**: toca el botón para cambiar. Nítido para el pixel art, suave para un dibujo liso.",
  "**{N:Tolérance}** (para {N:Pot} y {N:Fond}): a 0, solo se coge el color exacto; más alto, también los colores parecidos. Súbela si el fondo no es de un solo color.",
  "**{N:Zone touchée}** / **{N:Toute l'image}**: rellenar solo la zona que tocas, o todos los sitios de ese color de una vez.",
 ]),

 ('h2', "4. Cambiar toda la imagen", 'image'),
 ('p', "Toca **{N:Image}** (al lado de **{N:Outil}**) para ver los ajustes que afectan a la imagen entera:"),
 ('img', 'retouche_2.jpg', "La página {N:Image}"),
 ('ul', [
  "**{N:Miroir}**: voltear la imagen de izquierda a derecha. **{N:Tête en bas}**: de arriba abajo.",
  "**{N:Tourner}**: un cuarto de vuelta.",
  "**{N:Rogner le vide}**: quitar el vacío transparente de alrededor. Así el objeto tiene el tamaño real del dibujo y sus contactos son más precisos.",
  "**{N:Clarté}**, **{N:Contraste}**, **{N:Saturation}**: desliza un control y el resultado se ve enseguida. **{N:Valider}** lo guarda, **{N:Remettre}** lo deja como antes.",
 ]),

 ('p', "Para **cambiar un color en todas partes** sin volver a pintar, toca **{N:Remplacer une couleur...}**:"),
 ('img', 'retouche_8.jpg', "El rojo del corazón va a volverse blanco, en una imagen o en toda la animación"),
 ('ol', [
  "**{N:Cette couleur}**: toca en el dibujo el color que quieres cambiar.",
  "**{N:devient}**: toca una muestra de color, u otro color del dibujo. Toca otra vez la casilla para abrir la ventana de colores.",
  "**{N:Cette image}** cambia el dibujo abierto. En una animación, el botón de al lado cambia **todas las imágenes** de golpe y las guarda enseguida.",
 ]),
 ('tip', "¿No te gusta el resultado? Toca una sola vez la flecha hacia la izquierda y todo vuelve, incluso en una animación entera."),

 ('h2', "5. Equivocarse sin riesgo", 'annuler'),
 ('p', "La **flecha hacia la izquierda** deshace la última acción, la **flecha hacia la derecha** la rehace. Puedes volver hasta 30 acciones atrás."),
 ('tip', "Mientras no hayas tocado **{N:Enregistrer}**, tu imagen original no ha cambiado."),

 ('h2', "6. Guardar o hacer una copia", 'enregistrer'),
 ('ul', [
  "**{N:Enregistrer}** **sustituye** la imagen. Todos los objetos de tu juego que la muestran cambian enseguida.",
  "**{N:Dupliquer}** escribe una **imagen nueva** al lado (su nombre termina en «copia») y deja la antigua intacta. Práctico para hacer una variante: el mismo personaje con otra camiseta.",
 ]),
 ('p', "Una estrellita (*) al lado del nombre de la imagen indica que hay retoques sin guardar. Si cierras en ese momento, la cruz pide que la toques una segunda vez."),
 ('att', "**{N:Enregistrer}** no se puede deshacer una vez cerrada la herramienta. Si dudas, toca primero **{N:Dupliquer}**."),

 ('h2', "7. Dibujar en pixel art", 'pixel'),
 ('p', "Toca **{N:Outils}** y luego **{N:Pixel art...}**. Es la misma herramienta, ya preparada para dibujar **punto por punto**. Elige **{N:Nouveau dessin}** o **{N:Nouvelle animation}**, de 16, 32 o 64 puntos de lado."),
 ('img', 'retouche_4.jpg', "{N:Pixel art...}: elegir el tamaño del dibujo o abrir una imagen del proyecto"),
 ('ul', [
  "**{N:Pixel art}**: un pincel cuadrado, sin desenfoque. Se activa solo con una imagen pequeña (64 puntos de lado como máximo).",
  "**{N:Grille}**: ver cada casilla del dibujo.",
  "**{N:Miroir}**: lo que dibujas se hace también al otro lado. **↔**: a la izquierda y a la derecha. **↕**: arriba y abajo. **+**: los dos.",
  "**{N:Pixels nets}**: en el juego, la imagen agrandada conserva sus cuadrados nítidos en vez de verse borrosa. Ya está activado en un dibujo nuevo.",
 ]),
 ('tip', "Empieza con algo pequeño: 16 × 16 para una moneda o un corazón, 32 × 32 para un personaje."),
 ('att', "Un dibujo nuevo solo existe en tu proyecto después de tocar **{N:Enregistrer}**. Lo encontrarás en **{N:Assets}**, carpeta **{N:Images}**."),

 ('h2', "8. Hacer una animación", 'animer'),
 ('p', "A la izquierda, el panel **{N:Images}** muestra las imágenes de la animación, de arriba abajo. Con un solo dibujo, toca la pestaña para abrirlo, luego **+**, y pon dos nombres: el del personaje y el de la animación. Una animación llamada «walk» o «jump» se reproduce sola en el momento justo."),
 ('img', 'retouche_5.jpg', "El panel {N:Images} a la izquierda. La imagen anterior se ve en transparencia detrás del dibujo"),
 ('ul', [
  "Toca una miniatura para dibujar esa imagen. La que dejas se **guarda sola**.",
  "**+**: añadir una copia de la imagen, justo después. Cambia un poco el dibujo y repite.",
  "**Mantén el dedo** sobre una miniatura para moverla.",
  "**▶**: ver la animación. Los **dos cuadrados**: ver la imagen anterior en transparencia, para colocar bien la siguiente.",
  "**•••**: **{N:Copier}**, **{N:Coller}**, **{N:Image vide}**, **{N:Supprimer}**, la **{N:Vitesse}** y **{N:Poser dans la scène}**.",
 ]),

 ('h2', "9. Usar una paleta de colores", 'palette'),
 ('p', "Un buen pixel art suele usar **pocos colores**. Toca el **icono de paleta**, al lado del código del color."),
 ('img', 'retouche_6.jpg', "La pequeña ventana de las paletas"),
 ('ul', [
  "**{N:Fichier...}**: importar una paleta `.hex`, `.gpl`, `.pal` o `.txt`. El sitio [Lospec](https://lospec.com/palette-list) ofrece muchas.",
  "**{N:Depuis l'image}**: hacer una paleta con los colores del dibujo.",
  "**{N:+ Ma couleur}** y **{N:Enlever}**: añadir el color elegido, o quitar uno.",
  "**{N:Mettre l'image dans ces couleurs}**: cada punto toma el color más parecido de la paleta. La flecha hacia la izquierda lo deshace.",
 ]),

 ('h2', "10. Dibujar en capas", 'calques'),
 ('p', "Una **capa** es una hoja transparente puesta sobre tu dibujo. Pon el cuerpo en una hoja y los ojos en otra: puedes rehacer los ojos sin estropear el cuerpo. Toca el **icono de las hojas apiladas**, al lado de **{N:Image}**."),
 ('img', 'retouche_9.jpg', "Tres capas: el cuerpo, los ojos y la corona. Se dibuja en la que está en azul"),
 ('ul', [
  "**+**: añadir una hoja vacía encima. Dibujas en ella enseguida. Una imagen tiene 16 capas como máximo, menos si es muy grande.",
  "**Toca una capa** para dibujar en ella. Tócala otra vez para cambiar su nombre.",
  "**El ojo**: ocultar o mostrar la capa. No se puede dibujar en una capa oculta.",
  "**Los botones de abajo**, de izquierda a derecha: añadir, duplicar, subir, bajar, **unir** con la capa de abajo, borrar.",
  "**{N:Opacité}**: hacer toda la capa más o menos transparente.",
 ]),
 ('p', "En la página **{N:Image}**, **{N:Miroir}**, **{N:Tourner}**, **{N:Rogner le vide}** y **{N:Remplacer une couleur...}** cambian **todas las capas**. **{N:Clarté}**, **{N:Contraste}** y **{N:Saturation}** solo cambian la capa elegida."),
 ('tip', "En una animación, cada imagen tiene sus propias capas. El **+** del panel **{N:Images}** copia la imagen con las suyas: solo queda mover lo que cambia."),
 ('p', "En el juego se ve **una sola imagen**: las capas unidas, sin las que has ocultado. Toca **{N:Enregistrer}**: tus capas se guardan aparte y las encuentras al volver a abrir la imagen."),

 ('h2', "Tres retoques frecuentes", 'exemples'),
 ('ol', [
  "**Quitar un fondo blanco**: herramienta **{N:Fond}**, toca el blanco. Si queda un borde claro, sube un poco la **{N:Tolérance}** y vuelve a probar, o termina con la **{N:Gomme}** haciendo zoom.",
  "**Borrar una raya que sobra**: haz zoom con dos dedos, **{N:Pipette}** sobre el color de al lado y luego **{N:Pinceau}** en tamaño pequeño. En un borde, usa mejor la **{N:Gomme}**.",
  "**Un personaje demasiado pequeño dentro de su imagen**: página **{N:Image}**, **{N:Rogner le vide}** y luego **{N:Enregistrer}**.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "¿Tu imagen ya está limpia? Dale vida con [la herramienta Animación](guide:animation), o convierte una cara en un [retrato animado](guide:portrait)."),
]
