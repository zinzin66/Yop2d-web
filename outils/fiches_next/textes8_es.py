# Textos del lote 8 de Yop2D Next : español (misma forma que T8["en"] de textes8.py ; los {N:...} se quedan tal cual).
T8 = {
 "ou-trouver": {
  "titre_page": "¿Dónde está…? Los botones y menús de Yop2D Next | Yop2D Next",
  "description": "Dónde está el botón Jugar, el Blueprint, el idioma, las herramientas, los ajustes del juego, los nodos para guardar… Los botones y menús de Yop2D Next, uno por uno.",
  "h1": "¿Dónde está…? Los botones de Yop2D",
  "carte": ["¿Dónde está…?", "El botón Jugar, el idioma, las herramientas, los ajustes…"],
  "blocs": [
   ["p", "¿Buscas un botón o un menú? Aquí tienes dónde está cada cosa en Yop2D Next. Los nombres en **negrita** son los que ves en la pantalla."],
   ["tip", "¿Una palabra que no entiendes? Mira [Las palabras de Yop2D](guide:glossaire)."],
   ["h2", "¿Dónde está el botón para jugar a mi juego?"],
   ["bloc", [["ul", [
    "Arriba del editor de la escena, al final de la barra: **{N:Jouer}**, al lado de **{N:Blueprint}** y **{N:Menu}**. El **{N:Blueprint}** también tiene su botón **{N:Jouer}**.",
    "Para parar la partida: el botón redondo **■**, arriba a la derecha de la pantalla.",
    "**{N:Jouer}** inicia la escena **abierta** en el editor, para probarla. El juego terminado (APK, juego web) empieza por la **{N:Scène de départ du jeu}**."]]]],
   ["h2", "¿Dónde cambio el idioma de Yop2D?"],
   ["bloc", [["ul", [
    "En la pantalla de inicio, arriba: el botón con forma de **globo** 🌐. Yop2D existe en 12 idiomas.",
    "La primera vez que lo abres, Yop2D te propone el idioma de tu teléfono.",
    "El idioma de **tu juego**, para tus jugadores, es otra cosa: mira [Un texto en varios idiomas](guide:faire-langues)."]]]],
   ["h2", "¿Dónde está el Blueprint (los nodos)?"],
   ["bloc", [["ul", [
    "El botón **{N:Blueprint}** arriba del editor de la escena. Cada escena tiene su propio Blueprint.",
    "En el Blueprint, la lista de nodos se abre con la **flecha de arriba a la izquierda**. Toca un nodo de la lista: se coloca en el centro.",
    "Para volver a la escena: el botón **{N:Scène}**."]]]],
   ["h2", "¿Cómo añado un objeto a la escena?"],
   ["bloc", [["ul", [
    "El botón **{N:Ajouter}** (icono **+**) arriba del editor.",
    "Elige una categoría: **{N:Formes de base}**, **{N:Textes}**, **{N:Interactifs}**, **{N:Interface (HUD)}**, **{N:Éléments d'interface}**, **{N:Effets}**, **{N:Décors}**, **{N:Prefabs}**, **{N:Fichiers}**, **{N:Outils}**. En una escena 3D también hay **{N:Formes 3D}**, **{N:Modèles 3D}** y **{N:Lumières}** (terreno, agua, coche, lámparas…).",
    "También puedes escribir una palabra en la búsqueda (botón, joystick, texto…). Toca el objeto y luego **{N:Ajouter}**.",
    "Los últimos objetos que añadiste están en **{N:Récents}**. Toca ☆ para poner un objeto en **{N:Favoris}**."]]]],
   ["h2", "¿Dónde están las herramientas (música, efectos de sonido, tablas, animaciones…)?"],
   ["bloc", [["ul", [
    "El botón **{N:Ajouter}** → categoría **{N:Outils}**: **{N:Animations}**, **{N:Créer une musique}**, **{N:Créer un bruitage}**, **{N:Tableaux de données}**, **{N:Retoucher une image}**, **{N:Découper une planche}**, **{N:Créer un mouvement}**, **{N:Créer un parcours}**, **{N:Créer un corps}**, **{N:Textes et dialogues}**, **{N:Journal}**…",
    "Para importar tus propias imágenes y sonidos: la categoría **{N:Fichiers}** (**{N:Importer des images}**, **{N:Sons et musiques}**, **{N:Bibliothèque Yop2D Next}**)."]]]],
   ["h2", "¿Dónde están los ajustes del juego, «Crear el juego» y «Compartir»?"],
   ["bloc", [["ul", [
    "El botón **{N:Menu}** arriba del editor: **{N:Réglages du jeu}** (vertical u horizontal, icono, calidad de la imagen…), **{N:Vérifier mon jeu}**, **{N:Journal}**, **{N:Demander à une IA}**, **{N:Créer le jeu}** (APK, Google Play, juego web), **{N:Partager le projet (.zip)}**, **{N:Mes projets}**."]]]],
   ["h2", "¿Dónde ajusto la velocidad y el salto de mi personaje?"],
   ["bloc", [["ul", [
    "**En 2D**: toca el personaje y luego, en el Inspector, el botón **{N:⚙ Comportement de l'objet}**: líneas **{N:Vitesse}** y **{N:Hauteur de saut}**.",
    "**En 3D**: toca el personaje. En el Inspector, parte **{N:Comportement}**: **{N:Vitesse (mètres par seconde)}** y **{N:Hauteur de saut}**.",
    "Durante el juego: el nodo **{N:Changer le comportement}**. Mira también [Cambiar la altura del salto](guide:faire-hauteur-saut)."]]]],
   ["h2", "¿Dónde están los nodos para guardar la partida?"],
   ["bloc", [["ul", [
    "En la lista de nodos del **{N:Blueprint}**, categoría **{N:Variables & Inventaire}**: **{N:Sauvegarder les variables dans un fichier}**, **{N:Charger les variables depuis un fichier}**, **{N:Si une sauvegarde existe}**, **{N:Supprimer une sauvegarde}**.",
    "O escribe «guardar» en **{N:Rechercher un nœud…}**.",
    "Cómo hacerlo: [Guardar la puntuación al cerrar el juego](guide:faire-sauvegarde)."]]]],
   ["h2", "¿Dónde están las variables del juego?"],
   ["bloc", [["ul", [
    "En el panel **{N:RESSOURCES}** del editor, parte **{N:VARIABLES DU JEU}**. **{N:Nouvelle variable}** crea una.",
    "También puedes crear una desde los ajustes de un nodo (**{N:Ajouter à une variable}**, **{N:Modifier une variable}**…): **{N:Nouvelle variable…}**.",
    "Cómo hacerlo: [Crear y usar una variable](guide:faire-variable)."]]]],
   ["h2", "¿Dónde encuentro mis proyectos?"],
   ["bloc", [["ul", [
    "Inicio → **{N:Mes projets}**. Desde el editor: **{N:Menu}** → **{N:Mes projets}**.",
    "Tu proyecto se guarda **solo** con cada cambio. El botón **{N:Enregistrer}** también lo guarda cuando quieras."]]]],
   ["h2", "¿Dónde encuentro imágenes, sonidos y músicas ya hechos?"],
   ["bloc", [["ul", [
    "Inicio → **{N:Bibliothèque}**, o en el editor: **{N:Ajouter}** → **{N:Fichiers}** → **{N:Bibliothèque Yop2D Next}**. Puedes usarlos libremente en tus juegos."]]]],
   ["h2", "¿Dónde encuentro la explicación de un nodo?"],
   ["bloc", [["ul", [
    "En el **{N:Blueprint}**: botón **{N:Aide}** → **{N:Tous les nœuds expliqués}**.",
    "En la lista de nodos, **{N:Rechercher un nœud…}** también busca en las descripciones: escribe lo que quieres hacer (saltar, sonido, vida…)."]]]],
   ["h2", "¿Dónde están los ejemplos, las guías y los modelos?"],
   ["bloc", [["ul", [
    "Inicio → **{N:Exemples de jeux}**: {N:Des jeux complets à ouvrir et à modifier}.",
    "Inicio → **{N:Apprendre}**: {N:Guides pas à pas, aide des nœuds, vidéos}.",
    "Inicio → **{N:Comment faire ?}**: {N:Sauter, tirer, ramasser, un menu pause : un petit projet par idée}."]]]],
   ["tip", "¿No lo encuentras? Mira también las [recetas «¿Cómo hacer…?»](comment-faire.html) y [Mi juego no funciona](guide:depannage)."]]},

 "differences": {
  "titre_page": "¿Qué diferencia hay entre…? Los nodos que se parecen | Yop2D Next",
  "description": "¿Ir a la escena o Escena siguiente? ¿Colisión A/B o Si el objeto toca el Tag? ¿Al Clic en Objeto u Objeto Mantenido Pulsado? Los nodos de Yop2D Next que se parecen, comparados de forma sencilla.",
  "h1": "¿Qué diferencia hay entre…?",
  "carte": ["¿Qué diferencia hay entre…?", "Los nodos que se parecen, comparados."],
  "blocs": [
   ["p", "Algunos nodos se parecen. Aquí tienes para qué sirve cada uno, para elegir el bueno a la primera."],
   ["h2", "¿Ir a la escena, Ir a la escena (por nombre) o Escena siguiente?"],
   ["bloc", [["ul", [
    "**{N:Changer de scène}**: eliges la escena en una lista. Lo más sencillo, para un botón «Jugar» o «Menú».",
    "**{N:Aller à la scène (par son nom)}**: **escribes** el nombre de la escena, o una fórmula que da ese nombre (por ejemplo, un nombre guardado en una variable).",
    "**{N:Scène suivante}** y **{N:Scène précédente}**: la escena justo después (o justo antes) en la lista de escenas. Práctico para encadenar niveles: ponlos en orden.",
    "**{N:Changer de scène avec transition}**: como **{N:Changer de scène}**, con un efecto (círculo, estrella, telón…).",
    "Estos nodos terminan la cadena: lo que debe pasar después se ajusta en **{N:Au démarrage}** de la nueva escena."]]]],
   ["h2", "¿Colisión A/B, Si el objeto toca el Tag o Salida de zona?"],
   ["bloc", [["ul", [
    "**{N:Quand un objet en touche un autre}**: dos objetos concretos. Se activa una vez, cuando A empieza a tocar a B. También es el evento para «entrar en una zona».",
    "**{N:Quand un objet touche un tag}**: un objeto contra **toda una familia** de objetos (todas las monedas, todos los enemigos). El objeto tocado se convierte en **{N:L'objet impliqué (l'objet touché)}**: el nodo siguiente puede actuar solo sobre él (destruirlo, por ejemplo). Un ajuste limita el contacto a un lado (arriba, abajo, izquierda, derecha).",
    "**{N:Sortie de zone}**: lo contrario: se activa cuando A **deja** de tocar a B.",
    "El más usado: **{N:Quand un objet touche un tag}**, para las monedas, los enemigos, los pinchos."]]]],
   ["h2", "¿Al Clic en Objeto, Fin de clic en Objeto, Objeto Mantenido Pulsado o Dedo presionado?"],
   ["bloc", [["ul", [
    "**{N:Au clic sur un objet}**: en cuanto el dedo toca el objeto. Para un botón.",
    "**{N:Fin de clic sur un objet}**: cuando el dedo se **levanta** encima del objeto.",
    "**{N:Doigt maintenu sur un objet}**: se repite en cada imagen **mientras** el dedo sigue sobre el objeto. Para un botón que se mantiene pulsado (acelerar, correr).",
    "**{N:Doigt appuyé}** y **{N:Fin de clic}**: lo mismo, pero en **cualquier parte** de la pantalla.",
    "Solo el objeto que está **más delante** bajo el dedo recibe el toque: mira [Mi juego no funciona](guide:depannage)."]]]],
   ["h2", "¿Mensaje corto, ventana de alerta, Mostrar diálogo o Decir una frase?"],
   ["bloc", [["ul", [
    "**{N:Petit message en bas de l'écran}**: unos segundos abajo de la pantalla («+1 vida»). No hay nada que tocar.",
    "**{N:Afficher une fenêtre d'alerte}**: una ventana con un título, un mensaje y un botón. El juego puede ponerse en pausa; lo que sigue empieza cuando el jugador toca el botón.",
    "**{N:Afficher un dialogue}**: escribe en un objeto Texto una frase de los textos del juego, en el idioma del jugador.",
    "**{N:Dire une phrase}**: para las historias. El personaje habla en un cuadro de diálogo, letra a letra, con su emoción; el jugador toca la pantalla para seguir."]]]],
   ["tip", "Para el detalle de cada nodo: botón **{N:Aide}** del **{N:Blueprint}** → **{N:Tous les nœuds expliqués}**."]]},

 "faire-plusieurs-objets": {
  "titre_page": "¿Cómo mover varios objetos a la vez? | Yop2D Next",
  "description": "En Yop2D Next: elegir varios objetos (un marco trazado con el dedo), moverlos juntos, copiarlos, duplicarlos o ajustarlos todos a la vez, en 2D y en 3D.",
  "h1": "¿Cómo mover varios objetos a la vez?",
  "carte": ["Mover varios objetos a la vez", "Elegir, mover, copiar un grupo de objetos."],
  "etapes": [["Elegir", "Toca {N:Choisir} arriba del editor."], ["Los objetos", "Traza un marco con el dedo, o toca los objetos uno a uno."], ["Juntos", "Arrastra uno de ellos: todo el grupo lo sigue. Luego {N:Terminé}."]],
  "blocs": [
   ["p", "Un muro de 20 bloques, un bosque, un decorado 3D: en vez de moverlos uno a uno, **elígelos todos** y muévelos con un solo gesto."],
   ["besoin", ["una escena 2D o 3D con varios objetos."]],
   ["h2", "Elegir los objetos"],
   ["bloc", [["ol", [
    "Toca **{N:Choisir}** arriba del editor (al lado de **{N:Vue}**).",
    "Traza un **marco** con el dedo: se eligen todos los objetos que hay dentro.",
    "Toca un objeto para **añadirlo** a la selección; tócalo otra vez para **quitarlo**.",
    "**{N:Tout}**, en la barra de abajo, elige todos los objetos de la escena."]]]],
   ["h2", "Moverlos y cambiarlos"],
   ["bloc", [["ul", [
    "Arrastra **uno** de los objetos elegidos: **todo el grupo** se mueve.",
    "Barra de abajo: **{N:Copier}**, **{N:Coller}**, **{N:Dupliquer}**, **{N:Supprimer}**. En 3D también hay **{N:Glisser}**, **{N:Hauteur}**, **{N:Tourner}**, **{N:Taille}** y **{N:Au sol}**.",
    "En el Inspector, la parte **{N:Ensemble}** ajusta todos los objetos a la vez: desplazarlos, girarlos, cambiar su tamaño, darles el mismo tag o el mismo color, ocultarlos o bloquearlos.",
    "Cuando termines: **{N:Terminé}**."]]]],
   ["h2", "Los nodos"],
   ["p", "No hace falta ningún nodo: todo se hace en el editor."],
   ["tip", "Para actuar sobre todos estos objetos durante el juego, dales el **mismo tag** (línea **{N:Tag (famille d'objets)}**) y luego apunta a ese tag en los nodos: mira [Para qué sirve «¿Sobre qué?»](guide:faire-sur-quoi)."]]},

 "faire-variable": {
  "titre_page": "¿Cómo crear y usar una variable? | Yop2D Next",
  "description": "En Yop2D Next, sin código: crear una variable (puntuación, vidas, dinero, nombre), cambiarla con los nodos, mostrarla en pantalla y comprobarla.",
  "h1": "¿Cómo crear y usar una variable?",
  "carte": ["Crear y usar una variable", "Puntuación, vidas, dinero: crear, cambiar, mostrar."],
  "etapes": [["Crear", "{N:VARIABLES DU JEU} → {N:Nouvelle variable}."], ["Cambiar", "{N:Ajouter à une variable} o {N:Modifier une variable}."], ["Mostrar", "{N:Modifier un texte} con =score."], ["Comprobar", "{N:Si une variable…}."]],
  "blocs": [
   ["p", "Una **variable** es una caja con un nombre que guarda un número o un texto durante la partida: la puntuación, las vidas, el dinero, el nombre del jugador."],
   ["besoin", ["un proyecto abierto en Yop2D Next."]],
   ["h2", "Paso 1: crear la variable"],
   ["bloc", [["ol", [
    "En el panel **{N:RESSOURCES}**, parte **{N:VARIABLES DU JEU}**, toca **{N:Nouvelle variable}**.",
    "**{N:Nom (sans espace)}**: por ejemplo **score**. El nombre empieza por una letra, sin espacios ni signos.",
    "**{N:Type}**: **{N:Nombre entier}** (puntuación, vidas), **{N:Nombre à virgule}** (velocidad, tiempo), **{N:Texte}** (un nombre), **{N:Oui / Non}** (una puerta abierta o cerrada), **{N:Liste d'inventaire}** (los objetos recogidos).",
    "**{N:Valeur de départ}**: por ejemplo **0** para la puntuación, **3** para las vidas. Luego **{N:Valider}**."]]]],
   ["tip", "También puedes crear la variable mientras ajustas un nodo: **{N:Nouvelle variable…}**, abajo de la lista de variables."],
   ["h2", "Paso 2: cambiarla"],
   ["bloc", [["ul", [
    "**{N:Ajouter à une variable}**: suma un número (1 a la puntuación) o lo resta (−1 a las vidas).",
    "**{N:Modifier une variable}**: pone un valor exacto (vidas = 3 al empezar un nivel)."]]]],
   ["h2", "Paso 3: mostrarla"],
   ["p", "Coloca un objeto de texto y usa **{N:Modifier un texte}** con `=score`. El signo **=** es obligatorio: sin él, el texto muestra la palabra «score»."],
   ["h2", "Paso 4: comprobarla"],
   ["bloc", [["ul", [
    "**{N:Si une variable…}**: por ejemplo, si **vies** (vidas) es menor o igual que 0 → has perdido.",
    "**{N:Quand une variable change}**: un evento que se activa en cuanto la variable cambia."]]]],
   ["h2", "Los nodos"],
   ["p", "Ejemplo: el héroe recoge una moneda, la puntuación sube 1 y se muestra."],
   ["chaine", [["ev", "{N:Quand un objet touche un tag}", "Héroe · piece"], ["→"], ["n", "{N:Ajouter à une variable}", "score · 1"], ["→"], ["n", "{N:Modifier un texte}", "TextoPuntuacion · =score"]]],
   ["h2", "Pruébalo"],
   ["p", "Toca **{N:Jouer}** y recoge monedas: el número sube."],
   ["tip", "«{N:Recommencer la scène}» **no** devuelve las variables a su valor inicial: pon «{N:Modifier une variable}» justo antes (mira [Mi juego no funciona](guide:depannage))."]]},

 "faire-sur-quoi": {
  "titre_page": "¿Para qué sirve «¿Sobre qué?» en los ajustes de un nodo? | Yop2D Next",
  "description": "En Yop2D Next: elegir el objeto sobre el que actúa un nodo. Un objeto por su nombre, el objeto implicado (el objeto tocado), el objeto del evento o todos los objetos de un tag.",
  "h1": "¿Para qué sirve «¿Sobre qué?» en los ajustes de un nodo?",
  "carte": ["¿Para qué sirve «¿Sobre qué?»?", "Elegir el objeto: su nombre, el objeto tocado, un tag."],
  "etapes": [["Abrir", "Toca el marco del nodo en el Blueprint."], ["¿Sobre qué?", "Línea {N:Objet}: elige el objeto."], ["Ajustes", "Ajusta lo que hace el nodo."]],
  "blocs": [
   ["p", "Cuando tocas el marco de un nodo en el **{N:Blueprint}**, se abre una ventana en dos partes: **{N:①  Sur quoi ?}** (el objeto sobre el que actúa el nodo) y **{N:②  Réglages}** (lo que hace el nodo: velocidad, duración, texto…). Si el nodo no actúa sobre ningún objeto (por ejemplo **{N:Attendre}**), solo hay ajustes."],
   ["h2", "Las opciones de la línea «Objeto»"],
   ["bloc", [["ul", [
    "**Un objeto por su nombre**: el nodo actúa sobre ese objeto, y solo sobre él.",
    "**{N:L'objet impliqué (l'objet touché)}**: el objeto que el evento acaba de tocar, o que el jugador acaba de tocar con el dedo. Ejemplo: la moneda que recoge el héroe, el enemigo alcanzado por un disparo.",
    "**{N:L'objet de l'événement}**: el objeto elegido en el propio evento. En **{N:Quand un objet touche un tag}**, es el que toca (a menudo el héroe).",
    "**{N:L'objet sélectionné (unité choisie)}**: en un juego por turnos, la unidad que ha elegido el jugador.",
    "**{N:Tags (tous les objets de ce tag)}**: «# ennemi» = el nodo actúa sobre **todos** los objetos que llevan ese tag.",
    "Los objetos de **otras escenas** (el HUD, por ejemplo) están más abajo, por escena."]]]],
   ["p", "En un **evento**, la lista solo propone nombres y tags: el objeto implicado todavía no existe."],
   ["h2", "Los nodos"],
   ["p", "Ejemplo: un solo nodo para **todas** las monedas. Gracias al objeto implicado, solo desaparece la moneda tocada."],
   ["chaine", [["ev", "{N:Quand un objet touche un tag}", "Héroe · piece"], ["→"], ["n", "{N:Détruire un objet}", "{N:L'objet impliqué (l'objet touché)}"], ["→"], ["n", "{N:Ajouter à une variable}", "score · 1"]]],
   ["p", "Algunos nodos tienen una segunda línea, **{N:Objet B}**: por ejemplo, el modelo que se copia o el objetivo al que apuntar."],
   ["h2", "Pruébalo"],
   ["p", "Coloca varias monedas con el tag **piece**, toca **{N:Jouer}** y recógelas: cada una desaparece a su vez."],
   ["tip", "Un tag debe escribirse exactamente igual en todas partes (mayúsculas, acentos, espacios): mira [Mi juego no funciona](guide:depannage)."]]},

 "faire-choisir-comportement": {
  "titre_page": "¿Qué comportamiento elijo para mi objeto? | Yop2D Next",
  "description": "En Yop2D Next: Decorado, Suelo / muro, Cae y rebota, Personaje de plataformas, Patrulla, Personaje visto desde arriba… los comportamientos del objeto explicados, en 2D y en 3D.",
  "h1": "¿Qué comportamiento elijo para mi objeto?",
  "carte": ["¿Qué comportamiento elegir?", "Decorado, suelo, héroe, enemigo, ascensor: la buena opción."],
  "etapes": [["Abrir", "Toca el objeto y luego {N:⚙ Comportement de l'objet}."], ["Elegir", "Una sola opción en {N:① COMMENT IL BOUGE ? (un seul choix)}."], ["Ajustar", "Velocidad, salto, controles en {N:② SES RÉGLAGES}."]],
  "blocs": [
   ["p", "El **comportamiento** dice cómo se mueve un objeto solo: un muro que no se mueve, un héroe que camina y salta, un enemigo que va y viene… No hace falta ningún nodo para eso."],
   ["besoin", ["una escena 2D con un objeto (el 3D se explica más abajo)."]],
   ["h2", "Abrir la ventana"],
   ["p", "Toca el objeto y luego, en el Inspector, el botón **{N:⚙ Comportement de l'objet}**. Parte **{N:① COMMENT IL BOUGE ? (un seul choix)}**:"],
   ["bloc", [["ul", [
    "**{N:Décor}**: {N:Ne bouge pas, ne gêne personne}. Una nube, un árbol al fondo.",
    "**{N:Sol / mur}**: {N:Ne bouge pas, on marche dessus, on s'y cogne}. El suelo, las plataformas, los muros.",
    "**{N:Tombe et rebondit}**: {N:Caisse, ballon, rocher…}",
    "**{N:Personnage de plateforme}**: {N:Marche, saute, grimpe aux échelles (vu de côté)}. Tu héroe, en un juego de plataformas.",
    "**{N:Patrouille (va-et-vient)}**: {N:Marche tout seul d'un côté puis de l'autre : idéal pour un ennemi}",
    "**{N:Personnage vu de dessus}**: {N:Va dans toutes les directions (aussi en vue iso)}. El héroe de un juego visto desde arriba.",
    "**{N:Glissé avec le doigt}**: {N:Le joueur le déplace en le touchant}",
    "**{N:Ascenseur (va et vient)}**: {N:Une plateforme qui bouge toute seule et emporte ce qui est posé dessus}",
    "**{N:Physique réaliste}**: {N:Chute, rebonds, poids, empilements : comme dans la vraie vie}"]]]],
   ["h2", "Los ajustes y las casillas extra"],
   ["bloc", [["ul", [
    "**{N:② SES RÉGLAGES}**: según la opción, **{N:Commandes}** (joystick o botones), **{N:Vitesse}**, **{N:Hauteur de saut}**…",
    "**{N:③ IL EST AUSSI… (plusieurs choix)}**: **{N:Une échelle}**; para un suelo, también **{N:Traversable par dessous}** y **{N:Emporte ce qui est posé dessus}**.",
    "**{N:④ ZONE DE CONTACT}**: la parte del objeto que choca (útil si tu héroe se queda atascado)."]]]],
   ["h2", "En 3D"],
   ["p", "Toca el objeto. En el Inspector, parte **{N:Comportement}**, línea **{N:Comment il bouge}**: **{N:Décor (solide)}**, **{N:Traversable (pièce à ramasser, zone…)}**, **{N:Personnage à la 3e personne}**, **{N:Ennemi qui patrouille (va-et-vient)}**, **{N:Ennemi qui poursuit le héros}**, **{N:Véhicule (voiture, kart… conduit au joystick)}**, **{N:Objet physique (tombe, roule, rebondit)}**, **{N:Plateforme qui bouge (va-et-vient, ascenseur)}**."],
   ["h2", "Los nodos"],
   ["p", "Para cambiar el comportamiento **durante el juego** (velocidad, salto…): el nodo **{N:Changer le comportement}**."],
   ["tip", "{N:Les nœuds sont prioritaires : si un nœud déplace l'objet (Déplacer, Pousser, Glisser vers, Impulsion, Modifier x / y), il fait ce que le nœud dit, même si le comportement ou l'ascenseur dit autre chose.}"]]},

 "_dep": [
  ["Mi objeto no reacciona cuando lo toco", [
   "Solo el objeto que está **más delante** bajo el dedo recibe el toque. Un texto, una imagen, una zona o un panel colocado encima se lo queda: pon tu objeto delante (**{N:Mettre devant}**) o mueve el otro.",
   "Un objeto del **HUD** siempre va antes que los de la escena.",
   "Un objeto oculto (**{N:Visible en jeu}** desmarcado, u ocultado por **{N:Visibilité}**) no recibe el toque.",
   "En **{N:Au clic sur un objet}**, comprueba el objeto elegido: el nombre correcto, o el **# tag** correcto.",
   "Un dedo sobre un joystick no cuenta como un toque."]],
  ["Mi personaje no salta", [
   "Debe tener el comportamiento **{N:Personnage de plateforme}** (botón **{N:⚙ Comportement de l'objet}**).",
   "Solo salta cuando está **sobre un suelo**: un objeto **{N:Sol / mur}**, baldosas sólidas…",
   "Si está elegido **{N:Bouton pour sauter}**, solo ese botón lo hace saltar. Si no, se salta empujando el joystick **hacia arriba**.",
   "Si **{N:Commandes}** está en **{N:Aucune}**, son tus nodos los que lo controlan: hazlo saltar con **{N:Impulsion (saut)}**.",
   "En 3D: parte **{N:Comportement}** en **{N:Personnage à la 3e personne}**, y **{N:Hauteur de saut}** mayor que 0.",
   "¿Salto demasiado pequeño? Mira [Cambiar la altura del salto](guide:faire-hauteur-saut)."]],
  ["Mi personaje se queda atascado en los muros o las esquinas", [
   "Seguramente su zona de contacto es demasiado grande (pelo, espada, espacio vacío alrededor del dibujo).",
   "**{N:⚙ Comportement de l'objet}** → **{N:④ ZONE DE CONTACT}** → **{N:Où il se cogne}**: **{N:Sur mesure}**. Reduce **{N:Largeur de la zone}** y **{N:Hauteur de la zone}** para que se ajusten al cuerpo.",
   "**{N:Décalage X de la zone}** y **{N:Décalage Y de la zone}** mueven la zona (hacia los pies, por ejemplo)."]],
  ["Los ajustes de la cámara 3D no cambian nada", [
   "La parte **{N:CAMÉRA DU HÉROS}** (**{N:Derrière le héros}**, **{N:Par ses yeux}**, **{N:Vue de dessus}**) solo funciona si la escena tiene un **héroe**.",
   "Toca tu personaje. En el Inspector, parte **{N:Comportement}**: **{N:Personnage à la 3e personne}** (o **{N:Véhicule (voiture, kart… conduit au joystick)}**).",
   "Sin héroe, el juego mantiene la vista del editor: colócala y luego **{N:Vue}** → **{N:Utiliser cette vue pour le jeu}**."]],
  ["Un nodo no hace nada", [
   "Abre el **{N:Journal}** (**{N:Menu}** → **{N:Journal}**, o el botón **{N:Journal}** durante la partida): ahí están escritos los problemas de los nodos, con la hora.",
   "En el **{N:Blueprint}**, el botón **{N:Vérifier}** busca los errores frecuentes.",
   "Mira **{N:①  Sur quoi ?}**: ¿el objeto todavía existe? Un objeto renombrado o borrado ya no se encuentra.",
   "El nodo debe estar conectado, con cables, a un evento (mira «No pasa nada cuando juego», más arriba)."]],
 ],
 "_dep_scene": "**{N:Jouer}**, en el editor, inicia la escena **abierta** para probarla. El juego terminado (APK, juego web) empieza por la escena marcada con ★.",
}
