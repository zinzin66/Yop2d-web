"""Guide « Prefab » (YopNext), en espagnol. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Crear un prefab en YopNext"
MENU = "Prefab"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "En YopNext, un prefab es una escena convertida en un solo objeto: un personaje con su nombre, un enemigo, un botón... Se crea una vez y se coloca donde quieras, con sus nodos."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 254. Las capturas están en francés."
PIED = "YopNext · los prefabs"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "Un **prefab** es una pequeña escena que colocas dentro de otra **como un solo objeto**. Creas tu enemigo, tu botón o tu personaje **una sola vez** y lo colocas tantas veces como quieras. Sus imágenes, textos, nodos y variables vienen con él."),
 ('p', "El ejemplo de esta guía: un personaje con su nombre encima de la cabeza. Cuando el personaje se mueve, el nombre lo sigue."),

 ('h2', "1. Preparar la escena del prefab", 'preparer'),
 ('ol', [
  "Toca el nombre de la escena, arriba en la pantalla: se abre la ventana **{N:Scènes}**. Toca **{N:+ Scène 2D}**.",
  "Toca **{N:Renommer...}** y pon un nombre claro, por ejemplo «player»: será el nombre del prefab.",
  "En esta escena, coloca primero el **personaje** y después el **texto** encima de su cabeza. Añade nodos si los necesitas.",
  "Vuelve a abrir la ventana **{N:Scènes}**, elige tu escena y toca **{N:→ Prefab}**. Listo.",
 ]),
 ('img', 'prefab_1.jpg', "La escena «player» y la ventana {N:Scènes}: el botón {N:→ Prefab} está a la derecha"),
 ('att', "Coloca el personaje **primero**. El primer objeto de la escena es el que manda: durante el juego, todos los demás lo siguen."),

 ('h2', "2. Colocar el prefab en tu juego", 'poser'),
 ('ol', [
  "Abre la escena de tu juego y toca **{N:+ Ajouter...}**.",
  "En la familia **{N:Prefabs}**, elige **{N:Prefab (une scène posée ici)}** y toca **{N:Ajouter}**.",
  "Abajo se abre una banda con todos tus prefabs. Toca el tuyo: aparece en el centro de la vista, delante de lo que ya hay.",
 ]),
 ('img', 'prefab_2.jpg', "La familia {N:Prefabs} de la ventana de añadir"),
 ('img', 'prefab_3.jpg', "La banda de los prefabs, abajo. En la lista, «player» ocupa una sola línea"),

 ('h2', "3. Un solo bloque", 'bloc'),
 ('p', "El prefab colocado se comporta como **un solo objeto**. Lo rodea un marco naranja. Si lo arrastras, lo giras o lo agrandas, todo lo que contiene lo sigue."),
 ('img', 'prefab_4.jpg', "El bloque «player» desplegado: su imagen y su texto están debajo"),
 ('ul', [
  "**El pequeño «+»** al final de su línea muestra los objetos que contiene; «−» los vuelve a guardar. Toca uno para ajustarlo o moverlo **por separado**.",
  "**{N:Dupliquer}** coloca el prefab otra vez, justo al lado, con sus nodos.",
  "**{N:Supprimer}** quita el bloque entero.",
  "**{N:Défaire}** deshace el bloque: sus objetos vuelven a ser objetos normales.",
 ]),

 ('h2', "4. Durante el juego", 'jeu'),
 ('p', "El botón **{N:En jeu : ensemble}** ya está puesto: cuando el personaje avanza, su nombre avanza con él, **sin ningún nodo**."),
 ('img', 'prefab_5.jpg', "El juego en marcha: el nombre sigue encima del personaje"),
 ('p', "¿Quieres que cada objeto se mueva por su cuenta? Toca ese botón: pasa a **{N:En jeu : libres}**."),
 ('att', "Los objetos siguen los **desplazamientos** del primero. Si gira o cambia de tamaño durante el juego, los demás no lo hacen."),

 ('h2', "5. Modificar un prefab", 'modifier'),
 ('p', "Abre su escena, cambia lo que quieras y ya está: la próxima vez que coloques el prefab, estará al día."),
 ('att', "Las copias **ya colocadas** no cambian. Elimínalas y vuelve a colocar el prefab para tener la nueva versión."),

 ('h2', "Algunas ideas", 'idees'),
 ('ul', [
  "**Un personaje y su vida**: en el texto, escribe `{life}` para mostrar la variable «life». El número se queda encima de su cabeza.",
  "**Un enemigo**: su imagen y los nodos que lo hacen caminar. Colócalo diez veces en tu nivel.",
  "**Un botón de menú**: el fondo, el texto y el nodo que cambia de escena, listos para todas tus pantallas.",
 ]),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**Los objetos se mueven por separado**: este prefab se colocó antes de la versión de prueba 254. Elimina sus objetos y colócalo de nuevo.",
  "**El prefab está gris en la banda**: un prefab 2D va en una escena 2D y un prefab 3D en una escena 3D.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Da vida a tu personaje con [la herramienta Animación](guide:animation) o mejora su nombre con [la ventana Texto](guide:texte)."),
]
