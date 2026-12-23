"""Guide « Retoucher une image » (YopD), en espagnol (mêmes blocs que fr.py)."""
TITRE = "Retocar una imagen en YopD"
MENU = "Retoque"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "En YopD, la herramienta Retoque corrige los pequeños defectos de una imagen sin salir del motor: borrar una raya que sobra, hacer transparente un fondo, repintar un detalle, recortar, voltear, aclarar."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopD, a partir de la versión de prueba 253. Las capturas están en francés."
PIED = "YopD · la herramienta Retoque"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "Una imagen importada suele tener un **pequeño defecto**: una raya que sobra, un fondo blanco que tapa el decorado, vacío alrededor del personaje, colores demasiado oscuros. La herramienta **{N:Retouche}** lo corrige **dentro de YopD**, con el dedo, sin ningún programa de dibujo."),
 ('img', 'retouche_1.jpg', "La herramienta {N:Retouche}: la imagen a la izquierda, la barra de las 7 herramientas colocada encima, los ajustes a la derecha"),
 ('tip', "El tablero gris que hay detrás de la imagen no forma parte de la imagen: muestra lo que es **transparente**. En el juego, ahí se verá el decorado."),

 ('h2', "1. Abrir una imagen", 'ouvrir'),
 ('p', "Hay tres caminos, elige el que más te convenga:"),
 ('ul', [
  "**Desde la escena**: toca un objeto que muestre una de tus imágenes y luego toca el **icono del pincel** que hay bajo su nombre, en la ventana de ajustes del objeto.",
  "**Desde los {N:Assets}**: abre la carpeta **{N:Images}**, toca una imagen y luego **{N:Modifier}**.",
  "**Desde el menú {N:Outils}**: toca **{N:Retouche...}**. Si no hay ningún objeto de imagen elegido, aparecen miniaturas: toca la imagen que quieres retocar.",
 ]),
 ('p', "Para pasar a otra imagen sin cerrar la herramienta, toca **{N:Image...}** arriba a la derecha."),
 ('att', "Se retocan las imágenes **de tu proyecto** (las que has importado). Una imagen muy grande se reduce a 2048 píxeles de lado."),

 ('h2', "2. Moverse y hacer zoom", 'zoom'),
 ('ul', [
  "**Dos dedos** que se separan o se juntan: acercar y alejar, con cualquier herramienta.",
  "La herramienta **{N:Main}**: un dedo mueve la imagen y no se dibuja nada. Práctica para mirar sin riesgo.",
  "El botón del marco (a la derecha de las dos flechas): volver a ver **toda la imagen**.",
 ]),
 ('img', 'retouche_3.jpg', "Muy de cerca se ve cada píxel de la imagen: ideal para limpiar un borde"),
 ('tip', "¿Te molesta la barra de herramientas? Agárrala por su **asa de tres rayas**, a la izquierda, y déjala en otro sitio."),

 ('h2', "3. Las siete herramientas", 'outils'),
 ('ul', [
  "**{N:Main}**: mover la imagen.",
  "**{N:Pinceau}**: pintar con el color elegido.",
  "**{N:Gomme}**: borrar. Lo que borras se vuelve transparente.",
  "**{N:Pipette}**: toca la imagen para **coger su color**; la herramienta de antes vuelve sola.",
  "**{N:Pot}**: toca una zona y se rellena con el color.",
  "**{N:Fond}**: toca el fondo y se vuelve **transparente**. Es la herramienta que necesitas para quitar un fondo blanco.",
  "**{N:Sélection}**: desliza el dedo para trazar un marco y luego **{N:Rogner}** (quedarte solo con el marco), **{N:Effacer}** o **{N:Remplir}**. **{N:Tout}** coge toda la imagen.",
 ]),
 ('p', "Debajo de los botones de arriba, a la derecha, la página **{N:Outil}** solo muestra los ajustes útiles para la herramienta elegida:"),
 ('ul', [
  "**{N:Couleur}**: 16 colores ya preparados, o un código como `#F5D94A`. Lo más fácil para un retoque: la **{N:Pipette}**, que coge el color que está justo al lado del defecto.",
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

 ('h2', "5. Equivocarse sin riesgo", 'annuler'),
 ('p', "La **flecha hacia la izquierda** deshace la última acción, la **flecha hacia la derecha** la rehace. Puedes volver hasta 30 acciones atrás."),
 ('tip', "Mientras no hayas tocado **{N:Enregistrer}**, tu imagen original no ha cambiado."),

 ('h2', "6. Guardar o hacer una copia", 'enregistrer'),
 ('ul', [
  "**{N:Enregistrer}** **sustituye** la imagen. Todos los objetos de tu juego que la muestran cambian enseguida.",
  "**{N:Copie}** escribe una **imagen nueva** al lado (su nombre termina en «copia») y deja la antigua intacta. Práctico para hacer una variante: el mismo personaje con otra camiseta.",
 ]),
 ('p', "Una estrellita (*) al lado del nombre de la imagen indica que hay retoques sin guardar. Si cierras en ese momento, la cruz pide que la toques una segunda vez."),
 ('att', "**{N:Enregistrer}** no se puede deshacer una vez cerrada la herramienta. Si dudas, haz primero una **{N:Copie}**."),

 ('h2', "Tres retoques frecuentes", 'exemples'),
 ('ol', [
  "**Quitar un fondo blanco**: herramienta **{N:Fond}**, toca el blanco. Si queda un borde claro, sube un poco la **{N:Tolérance}** y vuelve a probar, o termina con la **{N:Gomme}** haciendo zoom.",
  "**Borrar una raya que sobra**: haz zoom con dos dedos, **{N:Pipette}** sobre el color de al lado y luego **{N:Pinceau}** en tamaño pequeño. En un borde, usa mejor la **{N:Gomme}**.",
  "**Un personaje demasiado pequeño dentro de su imagen**: página **{N:Image}**, **{N:Rogner le vide}** y luego **{N:Enregistrer}**.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "¿Tu imagen ya está limpia? Dale vida con [la herramienta Animación](guide:animation), o convierte una cara en un [retrato animado](guide:portrait)."),
]
