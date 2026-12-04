T = {
 "titre_page": "Preguntas sobre el Blueprint y los nodos | Yop2D Next",
 "description": "Añadir y conectar nodos, ordenar, copiar a otra escena, escribir una fórmula, repetir una acción, crear tu propio nodo: el Blueprint de Yop2D Next explicado.",
 "h1": "Preguntas sobre el Blueprint y los nodos",
 "carte": ["El Blueprint y los nodos", "Añadir, conectar, ordenar, fórmulas, repetir, mis nodos…"],
 "blocs": [
  ["p", "El **{N:Blueprint}** es la pantalla donde colocas los nodos que dan vida a tu juego. Aquí tienes las respuestas a las preguntas más frecuentes. Los nombres en **negrita** son los que ves en la pantalla."],
  ["tip", "¿Una palabra que no entiendes? Mira [Las palabras de Yop2D](guide:glossaire)."],

  ["h2", "¿Cómo añado un nodo?", "ajouter-noeud"],
  ["bloc", [["ul", [
   "En el **{N:Blueprint}**, toca la **flecha de arriba a la izquierda**: se abre la lista **{N:NŒUDS}**.",
   "Escribe una palabra sencilla en **{N:Rechercher un nœud…}** (saltar, sonido, vida…), o abre una categoría. Los nodos que usaste hace poco están en **{N:RÉCENTS}**.",
   "Toca el nodo: aparece en el centro de la pantalla y se abre su ventana de ajustes (si tiene ajustes).",
   "Otra forma: arrastra el dedo desde el círculo de salida de un nodo y suéltalo en un sitio vacío. Se abre la lista **{N:Et ensuite ?}**: el nodo que elijas se coloca **ya conectado**."]]]],

  ["h2", "¿Cómo conecto dos nodos (y corto un cable)?", "relier-noeuds"],
  ["bloc", [["ul", [
   "Arrastra el dedo desde el **círculo derecho** de un nodo (su salida) hasta el círculo **{N:Entrer}** a la izquierda del nodo siguiente. Aparece un cable: el 2.º nodo se ejecutará después del 1.º.",
   "Una salida tiene **un solo cable**: si la conectas a otro sitio, el cable viejo desaparece. Para hacer varias cosas, pon los nodos uno detrás de otro, o usa **{N:Séquence}**.",
   "Para cortar un cable: saca su punta del círculo **{N:Entrer}** donde está enchufado y suéltala en un sitio vacío. Aparece el mensaje **{N:Fil coupé}**.",
   "Un nodo que ningún cable une a un evento (como **{N:Au démarrage}**) nunca se ejecuta."]]]],

  ["h2", "¿Por qué algunos nodos están en «{N:Nœuds 3D seulement}»?", "noeuds-3d"],
  ["bloc", [["ul", [
   "Estos nodos (**{N:Caméra 3D}**, **{N:Mouvements 3D}**, **{N:Physique 3D}**…) están hechos para las **escenas 3D**. En una escena 2D no sirven para nada.",
   "En una escena 2D, esta parte está **plegada abajo** de la lista, para que no te moleste. Tócala para abrirla.",
   "En una escena 3D, está **abierta arriba** de la lista. Los demás nodos (**{N:NŒUDS 2D ET 3D}**) también funcionan en 3D."]]]],

  ["h2", "¿Cómo ordeno un Blueprint desordenado?", "ranger-blueprint"],
  ["bloc", [["ul", [
   "Toca **{N:Ranger}** en la barra de arriba: cada evento y lo que le sigue quedan alineados, de izquierda a derecha.",
   "¿No te gusta el resultado? **{N:Annuler|geste}** devuelve los nodos a su sitio.",
   "**{N:Tout voir}** muestra todos los nodos a la vez. Para agrupar nodos bajo un título: **{N:Cadre}** (mira la pregunta sobre las notas adhesivas, más abajo)."]]]],

  ["h2", "¿Cómo copio nodos a otra escena?", "copier-autre-scene"],
  ["bloc", [["ol", [
   "Toca **{N:Choisir}** y luego los nodos que quieres copiar (o arrastra el dedo en un sitio vacío para dibujar un recuadro a su alrededor).",
   "Toca **{N:Copier}** y luego **{N:Terminé}**.",
   "Cambia de escena con el botón que muestra el **nombre de la escena** (▾), arriba del **{N:Blueprint}**.",
   "Toca **{N:Coller}**: arrastra los nodos a su sitio y luego **{N:Terminé}**. También funciona en otro proyecto.",
   "Revisa el objeto elegido en **{N:①  Sur quoi ?}**: puede que la nueva escena no tenga un objeto con el mismo nombre."]]]],

  ["h2", "¿Para qué sirve una nota adhesiva en el Blueprint?", "post-it"],
  ["bloc", [["ul", [
   "Una **{N:Post-it}** es una nota para ti («aquí el jugador pierde una vida»). **No cambia nada** en el juego.",
   "Toca **{N:Post-it}** en la barra de arriba, escribe un **{N:Titre}** y un **{N:Texte}**, elige un **{N:Couleur}**. Tócala más tarde para cambiarla; **{N:Retirer}** la borra.",
   "El botoncito **–** la pliega en un pequeño icono «i».",
   "**{N:Cadre}** dibuja un recuadro alrededor de unos nodos, con un título y una explicación (botón **?**). Si mueves el marco, se mueven los nodos que tiene dentro."]]]],

  ["h2", "¿Cómo escribo una fórmula (=score + 1)?", "formule"],
  ["bloc", [["ul", [
   "En un ajuste, empieza con **=**: `=score + 1` da el valor de la variable score, más 1. Sin **=**, un ajuste de texto muestra exactamente lo que escribiste, palabra por palabra.",
   "Ejemplos que funcionan: `=random(1, 6)` (un número del 1 al 6, el 6 incluido), `=player.x + 50` (la posición del objeto player, más 50), `=\"Score : \" + score`, `=distance(player, boss)`.",
   "En una pantalla bastante ancha (tableta), la columna **{N:VALEURS À INSÉRER}** está a la izquierda de la ventana de ajustes: toca un campo y luego un valor (**{N:Le hasard (1 à 6)}**, una variable, la posición de un objeto). Se añade a la fórmula, sin escribir nada.",
   "En **{N:Condition}**, no hace falta **=**: escribe `score >= 10`. Para elegir entre los distintos nodos de prueba, mira [¿Qué diferencia hay entre…?](guide:differences)."]]]],

  ["h2", "¿Qué son los nodos verdes y los cables verdes?", "fils-verts"],
  ["bloc", [["ul", [
   "Un nodo verde (categoría **{N:Valeurs (fils verts)}**) no hace nada solo: **calcula un número** durante el juego (**{N:Nombre au hasard}**, **{N:Valeur d'un objet}**, **{N:Calcul}**, **{N:Distance entre 2 objets}**…).",
   "Su cable verde reemplaza un ajuste de otro nodo: por ejemplo, la velocidad viene de **{N:Nombre au hasard}**.",
   "Para añadir uno: en la ventana de ajustes, toca **{N:Brancher une valeur}** junto al ajuste y luego elige el nodo verde. O arrastra el rombo ◆ de un nodo verde sobre un nodo: **{N:Brancher sur quel réglage ?}**.",
   "Para quitarlo: **{N:Débrancher}** (✕). Muchas veces una fórmula hace lo mismo más rápido: mira la pregunta sobre las fórmulas."]]]],

  ["h2", "¿Cómo hago algo cada 2 segundos?", "toutes-les-2-secondes"],
  ["bloc", [["ol", [
   "Conecta **{N:Au démarrage}** → **{N:Répéter}**.",
   "Ajusta **{N:Répéter}**: 2 segundos entre cada vez, y el número de veces (0 = sin fin). Dale un nombre (por ejemplo «lluvia») si quieres pararlo más tarde.",
   "Conecta su salida del medio («Cada vez») a tu acción: **{N:Créer un objet}**, **{N:Jouer un son}**…",
   "Para pararlo: **{N:Arrêter un minuteur}** con el mismo nombre (vacío = todos los temporizadores).",
   "No lo pongas debajo de **{N:À chaque image}**. Para hacer algo **una sola vez** después de un rato: **{N:Attendre}**. Ejemplo completo: [Hacer aparecer enemigos](guide:faire-apparitions)."]]]],

  ["h2", "¿Para qué sirve el nodo «{N:Séquence}»?", "sequence"],
  ["bloc", [["ul", [
   "Ejecuta sus salidas **1, 2, 3, 4** una detrás de otra, a partir de un solo evento.",
   "Ejemplo: **{N:Au démarrage}** → **{N:Séquence}**: 1 = colocar al jugador, 2 = poner la música, 3 = mostrar la puntuación.",
   "Es útil porque una salida tiene un solo cable: **{N:Séquence}** te da 4 puntos de partida bien ordenados. Una salida sin cable se salta.",
   "Cuidado: un **{N:Attendre}** en la rama 1 no retrasa la rama 2. Para esperar, pon los nodos uno detrás de otro."]]]],

  ["h2", "¿Para qué sirve el nodo «{N:Selon la valeur}»?", "selon-la-valeur"],
  ["bloc", [["ul", [
   "Elige **una salida** según un valor, en vez de apilar varias pruebas.",
   "Escribe el valor que quieres probar (por ejemplo `=bonus`, una variable) y hasta 6 casos (1, 2, 3… o palabras: espada, arco).",
   "El nodo sigue la salida del primer caso que coincide: 1 = espada, 2 = arco, 3 = varita. Si ningún caso coincide, sigue **{N:Aucun}**.",
   "Después, continúa por su última salida («Después»), sea cual sea el caso."]]]],

  ["h2", "¿Para qué sirve «{N:Pas plus d'une fois toutes les…}» (que algo no se repita demasiado rápido)?", "cooldown"],
  ["bloc", [["ul", [
   "Deja pasar una acción **como mucho una vez** por cada espera, en segundos. Perfecto para un disparo o un salto que no se puede repetir sin parar.",
   "Ejemplo: **{N:Au clic sur un objet}** (botón de disparo) → **{N:Pas plus d'une fois toutes les…}** 0.5 → salida **{N:Prêt}** → **{N:Tirer un objet}**.",
   "¿Demasiado pronto? El nodo sigue la otra salida («Aún no»): déjala vacía, o pon un sonidito.",
   "Si eliges un objeto en **{N:①  Sur quoi ?}**, cada objeto tiene su propia espera (cada enemigo dispara a su ritmo). Mira también [Disparar](guide:faire-tirer)."]]]],

  ["h2", "¿Cómo hago «para cada enemigo…»?", "pour-chaque-ennemi"],
  ["bloc", [["ul", [
   "Lo más fácil: muchos nodos aceptan **{N:Tags (tous les objets de ce tag)}** en **{N:①  Sur quoi ?}**. Así el nodo actúa sobre **todos** los enemigos a la vez.",
   "Para tratar a los enemigos **uno por uno** (probarlos, contarlos): **{N:Pour chaque objet (d'un tag)}**. Escribe el tag (enemy).",
   "Su salida **{N:Pour chacun}** se ejecuta una vez por enemigo. Cada vez, ese enemigo se convierte en **{N:L'objet impliqué (l'objet touché)}**: elígelo en **{N:①  Sur quoi ?}** de los nodos siguientes. Ejemplo de prueba: **{N:Condition}** `implique.x > 500`.",
   "Cuando han pasado todos, sigue **{N:Fini}**. Mira también [Varios objetos que hacen lo mismo](guide:faire-plusieurs-objets)."]]]],

  ["h2", "¿Cómo envío un «mensaje» para ejecutar los mismos nodos desde varios sitios?", "message-evenement"],
  ["bloc", [["ul", [
   "En Yop2D, los objetos no tienen cada uno sus propios nodos: cada escena tiene **un solo Blueprint** para todos sus objetos.",
   "Coloca un evento **{N:Quand un événement est appelé}** y dale un nombre (perdido). Pon debajo los nodos que quieres ejecutar.",
   "En cualquier sitio del mismo **{N:Blueprint}**, **{N:Appeler un événement}** con el mismo nombre ejecuta esos nodos. Los prefabs colocados en la escena también lo oyen.",
   "Entre la escena y el HUD (dos Blueprints): cambia una variable del juego y atrápala con **{N:Quand une variable change}**. Para nodos que puedes usar en **todas** las escenas: mira la pregunta siguiente."]]]],

  ["h2", "¿Cómo creo mi propio nodo?", "mon-noeud"],
  ["bloc", [["ol", [
   "En el **{N:Blueprint}**, toca el botón que muestra el **nombre de la escena** (▾), luego **{N:Créer mon nœud…}** y dale un nombre (PerderVida). También en el panel **{N:RESSOURCES}** del editor, parte **{N:MES NŒUDS}**.",
   "Se abre un Blueprint nuevo, con **{N:Au démarrage}**: ahí empieza tu nodo. Pon debajo los nodos que quieres ejecutar.",
   "Si quieres: **{N:Réglages de mon nœud}** → **{N:Ajouter une entrée}** (por ejemplo «points»). En tu nodo, escribe `=points`.",
   "Vuelve a tu escena (el mismo botón ▾). Usa **{N:Lancer un de mes nœuds}** y elige tu nodo: funciona en todas las escenas del proyecto."]]]],

  ["tip", "Todos los nodos, uno por uno: en el **{N:Blueprint}**, botón **{N:Aide}** → **{N:Tous les nœuds expliqués}**. ¿Un nodo que no hace nada? Mira [Mi juego no funciona](guide:depannage)."]
 ]
}
