# Glosario y solución de problemas de Yop2D Next : español (mismas claves que F5["en"] de textes5.py).
F5 = dict(
 glo_t="Las palabras de Yop2D (glosario) | Yop2D",
 glo_d="Tag, variable, escena, HUD, nodo, evento… Todas las palabras de Yop2D explicadas de forma sencilla, con un ejemplo.",
 glo_h1="Las palabras de Yop2D",
 glo_c=["Las palabras de Yop2D", "Tag, variable, escena, HUD… explicados de forma sencilla."],
 glo_i="¿Una palabra te bloquea? Aquí tienes las palabras que encuentras en Yop2D, explicadas en dos líneas, con un ejemplo.",
 glo_h_jeu="Tu juego", glo_h_obj="Los objetos", glo_h_noe="Los nodos", glo_h_fin="Compartir tu juego",
 jeu=[
  "**Proyecto**: tu juego entero (sus escenas, sus imágenes, sus sonidos, sus nodos). Lo encuentras en «Mis proyectos».",
  "**{N:Scène}**: una pantalla de tu juego. Ejemplo: un menú, el nivel 1, el nivel 2, una pantalla «Has perdido».",
  "**{N:Scène de départ du jeu}**: la escena que se abre al iniciar el juego. Tiene una ★ en la lista de escenas.",
  "**HUD**: una escena colocada **encima** del juego, para lo que siempre se queda en pantalla: puntuación, vidas, botones. Se abre con **{N:ouvrir_hud}**.",
  "**Coordenadas x e y**: el lugar de un objeto. **x** va de izquierda a derecha, **y** de arriba abajo (y más grande = más abajo).",
 ],
 obj=[
  "**{N:Objet}**: todo lo que colocas en una escena: una imagen, un texto, un botón, un joystick, una forma…",
  "**{N:Inspecteur}**: el panel que muestra los ajustes del objeto seleccionado: nombre, tamaño, color, imagen, tag…",
  "**Comportamiento**: la forma en que un objeto se mueve solo, elegida en **{N:comp_bouton}**. Ejemplo: **{N:comp_plateforme}**, **{N:comp_sol}**, **{N:comp_patrouille}**.",
  "**Tag**: una familia de objetos. Todas las monedas tienen el tag **piece**: un solo nodo sirve para todas. Línea **{N:Tag (famille d'objets)}** del Inspector.",
  "**Animación**: una serie de imágenes que da vida a un objeto (caminar, saltar…). Los personajes de la **{N:Bibliothèque}** llegan con sus animaciones.",
  "**{N:Bibliothèque}**: las imágenes, sonidos y músicas listos de Yop2D, de uso libre en tus juegos.",
  "**Modelo y copia**: un objeto oculto que sirve de modelo; el juego hace **copias** de él durante la partida (disparos, enemigos que aparecen…).",
  "**Prefab**: un objeto listo para usar (con sus imágenes y sus nodos) que añades a tu proyecto, como un botón animado o una barra de vida.",
 ],
 noe=[
  "**{N:Blueprint}**: la pantalla donde conectas los nodos. Es el «cerebro» de la escena.",
  "**Nodo**: un bloque que hace una sola cosa: «{N:jouer_son}», «{N:detruire_objet}», «{N:ajouter_variable}»…",
  "**Evento**: el nodo que **pone en marcha** una cadena: «{N:NoeudEventStart}», «{N:NoeudEventClicObjet}», «{N:tag}», «{N:img}»…",
  "**Cable (conectar)**: la línea entre dos nodos. La salida de un nodo va a la entrada del siguiente: se ejecutan en ese orden.",
  "**Salida**: un nodo puede tener varias salidas. Ejemplo: «{N:si_variable}» tiene **{N:si_variable>port_vrai}** y **{N:si_variable>port_faux}**.",
  "**{N:Variable}**: una caja que guarda un número o un texto: la puntuación, las vidas, el dinero. Cambia con «{N:ajouter_variable}» o «{N:modifier_variable}».",
  "**Fórmula**: un valor calculado, que empieza por **=**. Ejemplo: `=score` escribe el valor de la variable score, `=score + 1` suma 1.",
  "**{N:L'objet impliqué (l'objet touché)}**: el objeto que acaba de provocar el evento. Ejemplo: la moneda que el héroe acaba de tocar.",
 ],
 fin=[
  "**APK**: el archivo de una aplicación Android. Tu juego se convierte en una aplicación de verdad para instalar (mira [Crear el APK](guide:faire-apk)).",
  "**Juego web (HTML)**: tu juego en un solo archivo que se juega en el navegador (mira [Un juego web para compartir](guide:faire-jeu-web)).",
 ],
 glo_tip="¿Buscas cómo hacer algo? Las [recetas «¿Cómo hacer…?»](comment-faire.html) dan los pasos, uno a uno.",
 dep_t="Mi juego no funciona: las soluciones | Yop2D",
 dep_d="No pasa nada, el contacto no funciona, la variable no vuelve a cero… Los problemas más frecuentes en Yop2D y cómo solucionarlos.",
 dep_h1="Mi juego no funciona: las soluciones",
 dep_c=["Mi juego no funciona", "Los problemas más frecuentes y cómo solucionarlos."],
 dep_i="Los problemas que más encuentran los principiantes, y cómo solucionarlos. Busca el que se parece al tuyo.",
 pb=[
  ["No pasa nada cuando juego", [
   "Cada cadena de nodos debe **empezar por un evento** («{N:NoeudEventStart}», «{N:NoeudEventClicObjet}»…). Un nodo solo, sin conectar a nada, no hace nada.",
   "Comprueba que estás en el **{N:Blueprint} de la escena correcta**: cada escena tiene el suyo.",
   "Comprueba los **cables**: la salida del nodo anterior debe ir a la entrada del siguiente.",
  ]],
  ["El contacto entre dos objetos no funciona", [
   "El tag debe estar escrito **exactamente igual** en el Inspector y en «{N:tag}»: ni una mayúscula de más, ni un espacio, ni un acento distinto.",
   "¿Varios tags para un objeto? Sepáralos con una **coma**: `ennemi, danger`.",
   "El contacto solo se activa **al empezar** el contacto: si los dos objetos ya se tocan al principio, no pasa nada.",
  ]],
  ["El texto muestra «score» en vez del número", [
   "Escribe **`=score`** con el signo **=** delante: sin él, Yop2D escribe la palabra tal cual.",
  ]],
  ["La variable no vuelve a cero cuando vuelvo a empezar", [
   "«{N:recommencer_scene}» vuelve a colocar los objetos, pero **no las variables del juego**.",
   "Justo antes, añade «{N:modifier_variable}» para devolver la variable a su valor inicial (mira [Una barra de vida](guide:faire-barre-vie)).",
  ]],
  ["Los botones dejan de responder durante la pausa", [
   "Durante la pausa, la escena del juego ya no reacciona. Los botones deben estar en un **HUD**, una escena colocada encima del juego (mira [Un menú de pausa](guide:faire-pause)).",
  ]],
  ["Mi personaje atraviesa el suelo", [
   "El suelo debe tener el comportamiento **{N:comp_sol}** (en **{N:comp_bouton}**).",
   "El personaje debe tener un comportamiento que conozca el suelo: **{N:comp_plateforme}**.",
  ]],
  ["Mi personaje no se mueve con el joystick", [
   "Debe haber un objeto **{N:fa_joystick}** en la escena (**{N:Ajouter}** → **{N:Interactifs}** → **{N:fa_joystick}**).",
   "El personaje debe tener el comportamiento **{N:comp_plateforme}** o **{N:comp_dessus}**, con la línea **{N:comp_commandes}** en **{N:comp_joystick}**.",
  ]],
  ["Mis copias no aparecen", [
   "En «{N:generer_clone}», el **{N:Objet}** es donde aparece la copia, y el **{N:Objet B}** es el modelo que se copia.",
   "El modelo puede estar oculto (**{N:Visible en jeu}** desmarcado): las copias sí se ven.",
  ]],
  ["Mi juego empieza en la escena equivocada", [
   "Vuelve a tocar la escena correcta en la lista y luego **{N:Scène de départ du jeu}**: aparece una ★ a su lado.",
  ]],
  ["El juego va lento o una acción se repite sin parar", [
   "«{N:img}» se ejecuta unas 60 veces por segundo: no pongas ahí un nodo que cree objetos o que reproduzca un sonido.",
   "Para hacer algo de vez en cuando, usa mejor «{N:repeter}» (mira [Un temporizador](guide:faire-minuteur)).",
  ]],
 ],
 dep_ia="¿No lo encuentras? Describe tu problema a una IA con la guía [Pedir ayuda a una IA](guide:aide-ia), o haz tu pregunta en Discord.",
 dep_glo="¿Una palabra que no entiendes? Mira [Las palabras de Yop2D](guide:glossaire).",
)
