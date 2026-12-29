"""Guide « Portrait animé » (YopNext), espagnol (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "El retrato animado: una imagen que parpadea y habla"
MENU = "Retrato animado"
SOUS_TITRE = "Guía · con un vídeo y capturas"
DESCRIPTION = "En YopNext, una sola imagen de un personaje visto de frente se convierte en un retrato vivo: parpadea, respira, inclina la cabeza y habla. Rodeas la cabeza, los ojos y la boca con el dedo."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 210. El vídeo y las capturas son de la versión de prueba 211, en francés."
PIED = "YopNext · el retrato animado"
BLOCS = [
 ('h2', "Lo que vamos a hacer", 'but'),
 ('p', "Con **una sola imagen** de un personaje, YopNext crea un retrato vivo: **parpadea**, **respira**, **inclina la cabeza** y **habla** (la boca se abre y se cierra). Solo tienes que enseñarle a YopNext dónde están la cabeza, los ojos, la boca y el cuello."),
 ('video', 'k1eGkgPxdeE', "El vídeo: hacer un retrato animado de principio a fin"),
 ('tip', "Elige una imagen donde el personaje esté **visto de frente**, con los ojos bien abiertos. Con un fondo transparente, el resultado queda más limpio."),

 ('h2', "1. Importar la imagen del personaje", 'image'),
 ('ol', [
  "Abre los **{N:Assets}** y luego la carpeta **{N:Images}**.",
  "Toca **{N:Importer...}** y elige la imagen en tu tableta.",
 ]),
 ('img', 'portrait_1.jpg', "La imagen «femme1» (mujer1) en la carpeta {N:Images}"),

 ('h2', "2. Abrir la herramienta Retrato animado", 'ouvrir'),
 ('ol', [
  "Sin salir de los {N:Assets}, baja hasta la carpeta **{N:Portraits}**.",
  "Toca **{N:Créer}**.",
 ]),
 ('img', 'portrait_2.jpg', "La carpeta {N:Portraits}, todavía vacía, y el botón {N:Créer}"),
 ('p', "También puedes abrir la herramienta con **{N:Outils}** → **{N:Portrait animé...}**. Para cambiar un retrato ya hecho: elígelo en {N:Portraits} y toca **{N:Modifier}**."),

 ('h2', "3. Elegir la imagen y ponerle un nombre", 'choisir'),
 ('ol', [
  "Toca **{N:Image...}**: las imágenes del proyecto aparecen en miniatura. Toca la tuya.",
  "Escribe un **{N:Nom}** (aquí, «Portrait», retrato).",
 ]),
 ('img', 'portrait_3.jpg', "La herramienta {N:Portrait animé}: a la izquierda los botones, arriba las 5 partes, abajo la barra de herramientas"),
 ('p', "Arriba hay cinco pestañas: **{N:Tête}**, **{N:Œil gauche}**, **{N:Œil droit}**, **{N:Bouche}** y **{N:Cou}**. Cuando una parte está hecha, aparece una marca ✓."),

 ('h2', "4. Rodear la cabeza, los ojos y la boca", 'entourer'),
 ('p', "Empieza por la pestaña **{N:Tête}**. La barra de herramientas de abajo sirve para trazar el contorno:"),
 ('ul', [
  "**{N:Points (outil)|Points}**: toca la imagen para poner un punto. Arrastra un punto para ajustarlo. Arrastra un **círculo pequeño** (en medio de un lado) para añadir un punto.",
  "**{N:Entourer}**: rodea la parte con el dedo, de un solo trazo.",
  "**{N:Main}**: mueve la imagen sin dibujar nada.",
  "**{N:Bouger}**: desplaza una parte entera de una vez (un ojo mal colocado, por ejemplo).",
  "**{N:Enlever}**: toca un punto sin mover el dedo y se pone blanco; {N:Enlever} lo borra.",
  "**↶** y **↷** deshacen o rehacen, tantas veces como haga falta (a partir de la versión de prueba 259). **{N:Tout voir}**: muestra la imagen entera.",
 ]),
 ('tip', "Para **hacer zoom**, separa dos dedos sobre la imagen, sea cual sea la herramienta elegida. Mientras haces zoom no se dibuja nada."),
 ('img', 'portrait_4.jpg', "El contorno del ojo izquierdo, con puntos: el punto blanco está elegido y {N:Enlever} está listo"),
 ('p', "Una vez rodeada la cabeza, YopNext coloca los ojos y la boca **por sí solo** una primera vez (el botón **{N:Trouver pour moi}** hace lo mismo). Revisa cada pestaña y corrige lo que esté mal colocado. Toca un ojo o la boca en la imagen para ir directamente a esa parte."),
 ('att', "Rodea la cabeza **con margen**, incluido el pelo: un mechón que se salga del contorno se queda quieto cuando la cabeza se inclina."),
 ('img', 'portrait_5.jpg', "Todas las partes están hechas: cada pestaña tiene su marca ✓"),
 ('p', "Última pestaña, **{N:Cou}**: hay un punto amarillo debajo de la barbilla. La cabeza se inclina alrededor de él. Arrástralo si hace falta."),

 ('h2', "5. Probar, guardar y poner en la escena", 'finir'),
 ('ul', [
  "**{N:Essayer}**: el retrato cobra vida (parpadeos, respiración, cabeza que se inclina). **{N:Retoucher}** vuelve al contorno.",
  "**{N:Parler}**: la boca se abre y se cierra, para comprobar que está bien.",
  "**{N:Enregistrer}**: el retrato va a la carpeta {N:Portraits} de los {N:Assets}.",
  "**{N:Poser dans la scène}**: aparece un objeto **{N:Portrait}** en la escena, ya animado.",
 ]),
 ('tip', "El retrato es un solo archivo, con su imagen incluida: se va solo con tu juego exportado."),

 ('h2', "6. Hacerlo hablar con los nodos", 'noeuds'),
 ('p', "Sin que hagas nada, el retrato parpadea, respira e inclina la cabeza de vez en cuando. Para ir más lejos, hay dos nodos:"),
 ('ul', [
  "**{N:Faire parler (portrait)}**: la boca se mueve durante los segundos que elijas (0 = se calla).",
  "**{N:Pencher la tête (portrait)}**: {N:À gauche}, {N:À droite}, {N:Tout droit} o {N:Toute seule}.",
 ]),
 ('p', "Por ejemplo: **{N:Au démarrage}** → **{N:Faire parler (portrait)}** durante 3 segundos, mientras se muestra un texto."),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Un retrato es perfecto para las historias: lee [El modo Novel](guide:novel) para construir una historia hecha de viñetas."),
]
