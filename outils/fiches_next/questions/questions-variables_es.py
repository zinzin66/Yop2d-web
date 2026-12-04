T = {
 "titre_page": "Preguntas sobre variables, textos y datos | Yop2D Next",
 "description": "Números al azar, inventario, tienda, récord, nueva partida, nombre del jugador, fuentes, títulos bonitos, diálogos: respuestas cortas para Yop2D Next.",
 "h1": "Preguntas sobre variables, textos y datos",
 "carte": ["Variables, textos y datos", "Azar, inventario, tienda, récord, fuentes…"],
 "blocs": [
  ["p", "Las preguntas más frecuentes sobre las variables (puntuación, vidas, dinero…), los textos y las partidas guardadas. Los nombres en **negrita** son los que ves en la pantalla."],
  ["tip", "¿Una palabra que no entiendes? Mira [Las palabras de Yop2D](guide:glossaire). Para empezar: [Crear y usar una variable](guide:faire-variable)."],

  ["h2", "¿Cómo impido que una variable pase de un límite?", "variable-limite"],
  ["bloc", [["ul", [
   "Nodo **{N:Garder une variable entre deux valeurs}** (categoría **{N:Variables & Inventaire}**): elige la **{N:Variable}**, luego el **Mínimo** y el **Máximo**. Ejemplo: la vida se queda entre 0 y 100.",
   "Funciona **en el momento en que se ejecuta**: conéctalo justo después de cada **{N:Ajouter à une variable}** que cambia esta variable.",
   "Para un contador que vuelve a 0 (una cifra de un candado), **{N:Ajouter à une variable}** también tiene el ajuste **Volver a 0 después de**."]]]],

  ["h2", "¿Cómo saco un número al azar?", "nombre-hasard"],
  ["bloc", [["ul", [
   "Nodo **{N:Nombre aléatoire}**: pone un número al azar en la **{N:Variable}** elegida. El ajuste **Entre (mín, máx)** contiene `random(1, 6)` (un dado): cambia los dos números, por ejemplo `random(1, 100)`. Pueden salir tanto el primer número como el último.",
   "En cualquier fórmula: `=random(1, 6)` (por ejemplo en **{N:Modifier une variable}**, o para una posición X al azar).",
   "**{N:Nombre au hasard}** es distinto: es un nodo verde (categoría **{N:Valeurs (fils verts)}**) que no guarda nada. Lo conectas al ajuste de otro nodo con el botón 🔗; saca un número nuevo cada vez."]]]],

  ["h2", "¿Cómo hago un inventario?", "inventaire"],
  ["bloc", [["ol", [
   "Crea una variable del juego (**{N:VARIABLES DU JEU}** → **{N:Nouvelle variable}**), por ejemplo **sac**, de tipo **{N:Liste d'inventaire}**.",
   "Cuando el héroe toca un objeto: **{N:Quand un objet touche un tag}** → **{N:Ajouter à l'inventaire}** (Objeto **{N:L'objet impliqué (l'objet touché)}**, Variable **sac**). El nombre del objeto entra en la bolsa, una sola vez.",
   "Para comprobarlo: **{N:Si dans l'inventaire}** (salidas **Verdadero** / **Falso**). Para quitarlo: **{N:Retirer de l'inventaire}**.",
   "Para mostrarlo: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Grille d'inventaire}**, luego **{N:Réglages et style…}** → **{N:Ou les choix d'une variable liste (inventaire), lue pendant le jeu}**: elige **sac**. Cada casilla muestra la imagen del proyecto que tiene el nombre del objeto; si no, su nombre."]]]],
  ["tip", "Estos nodos leen el **nombre** del objeto elegido: tiene que seguir en la escena. Después de recogerlo, escóndelo (**{N:Visibilité}**: no) en vez de destruirlo. Un ejemplo completo: [Una llave que abre una puerta](guide:faire-cle-porte)."],

  ["h2", "¿Cómo combino dos objetos (palo + trapo = antorcha)?", "combiner-objets"],
  ["bloc", [["ul", [
   "Nodo **{N:Combiner deux objets}**: **Objeto A**, **Objeto B** y **Nombre del objeto resultado** (por ejemplo **torche**). A y B desaparecen; una copia de la antorcha aparece donde estaba A.",
   "El objeto resultado tiene que existir en la escena; si no, no cambia nada: coloca una antorcha y desmarca **{N:Visible en jeu}** en el Inspector. La copia sí es visible.",
   "Para dos objetos **de la bolsa**: dos **{N:Retirer de l'inventaire}** (palo, trapo), luego **{N:Ajouter à l'inventaire}** con la antorcha escondida."]]]],

  ["h2", "¿Cómo hago que el juego reaccione cuando cambia una variable?", "quand-variable-change"],
  ["bloc", [["ul", [
   "Evento **{N:Quand une variable change}**: elige la variable. Se activa con cada cambio, venga de donde venga. Ejemplo: cuando **vie** cambia → **{N:Modifier un texte}** `=vie`, y luego comprueba si la vida está en 0.",
   "No se activa cuando empieza el juego, solo cuando el valor cambia.",
   "Funciona con las **{N:VARIABLES DU JEU}**, no con las variables de un objeto."]]]],

  ["h2", "¿Cómo hago una tienda (comprar con monedas)?", "boutique"],
  ["bloc", [["ol", [
   "Una variable del juego **pieces** (**{N:Nombre entier}**) y un botón **Comprar** (**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton avec texte}**).",
   "**{N:Au clic sur un objet}** (el botón) → **{N:Si une variable…}**: **pieces**, **es al menos**, Valor **10** (el precio).",
   "Salida **Verdadero** → **{N:Ajouter à une variable}**: **pieces**, **-10** → **{N:Ajouter à l'inventaire}** (la espada, escondida en la escena) → **{N:Modifier un texte}** `=pieces`.",
   "Salida **Falso** → **{N:Petit message en bas de l'écran}** para decir que no hay monedas suficientes."]]]],
  ["tip", "¿Muchos artículos? Pon los precios en una tabla: mira [Hacer una lista de productos](guide:faire-tableau-produits)."],

  ["h2", "¿Cómo uso una tabla de datos en una fórmula?", "tableau-formule"],
  ["bloc", [["ul", [
   "Escribe `=tableau(\"Monstres\", \"Orc\", \"Vie\")`: el nombre de la tabla, luego la fila y luego la columna, entre comillas. Las mayúsculas y los acentos no importan; si la casilla no existe, el resultado es 0.",
   "Funciona en todos los ajustes que aceptan una fórmula (**{N:Modifier une variable}**, **{N:Modifier un texte}**, **{N:Condition}**…). La fila puede venir de una variable, sin comillas: `=tableau(\"Monstres\", ligne_tableau, \"Vie\")`.",
   "Para dar todas las columnas a un objeto de una vez: **{N:Donner les valeurs d'une ligne (tableau)}**. Paso a paso: [Hacer una lista de productos](guide:faire-tableau-produits).",
   "Después, cada columna es una variable del objeto: para cambiarla, **{N:Ajouter à une variable}** o **{N:Modifier une variable}** la ofrecen en el grupo **{N:Variables des objets (colonnes des tableaux…)}**. No hace falta crear una variable del juego con el mismo nombre."]]]],

  ["h2", "¿Cómo escribo los diálogos de mi juego?", "ecrire-dialogues"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Textes et dialogues}**, luego **{N:Ouvrir}**.",
   "**{N:Nouvelle phrase}**, y luego dale un **{N:Nom de la phrase (pour les nœuds)}**: **intro.bonjour** pone la frase en el grupo **intro**.",
   "Escribe la frase en cada idioma (botón **{N:Langues}** para elegir cuáles se muestran). **{N:Aperçu dans le jeu}** muestra el cuadro de diálogo.",
   "En el **{N:Blueprint}**: **{N:Afficher un dialogue}** escribe la frase en un objeto de texto; en **{N:Dire une phrase}**, toca **{N:Prendre dans les textes du jeu}**."]]]],
  ["tip", "Mira también [Escribir un texto en varios idiomas](guide:faire-langues) y [Hacer hablar a un personaje](guide:faire-parler)."],

  ["h2", "¿Cómo le pido su nombre al jugador?", "demander-prenom"],
  ["bloc", [["ul", [
   "Lo más fácil: el nodo **{N:Demander un texte au joueur (prénom…)}** (Variable **prenom**, de tipo **{N:Texte}**). Se abre una ventana con el teclado; los nodos siguientes empiezan cuando el jugador toca OK.",
   "En **{N:Dire une phrase}**, escribe `{prenom}` en la frase para mostrar el nombre. En un texto: **{N:Modifier un texte}** `=prenom`.",
   "O un campo en tu escena: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Champ de texte}**. En **{N:Réglages et style…}**, elige la **{N:Variable qui reçoit le texte}**, y luego usa el evento **{N:Quand le joueur a fini d'écrire}**."]]]],

  ["h2", "¿Cómo cambio la fuente de un texto?", "changer-police"],
  ["bloc", [["ul", [
   "Toca el texto y luego, en el Inspector, la línea **{N:Police}**: elige una fuente de la biblioteca (cada nombre está escrito con su propia fuente). **{N:Police normale}** vuelve a poner la del principio.",
   "Para un botón o un elemento de interfaz: **{N:Réglages et style…}** → **{N:Police}**.",
   "Tu propia fuente (.ttf u .otf): parte **{N:FICHIERS}** del panel de la izquierda → **{N:Importer (tout)}**. Después aparece en la lista de fuentes.",
   "Durante el juego: nodo **{N:Changer la police du texte}**."]]]],

  ["h2", "¿Cómo hago un título bonito?", "joli-titre"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Textes}** → **{N:Titre stylisé}**. En el Inspector, línea **{N:Style}**: elige un estilo ya hecho (con su fuente) o **{N:Créer un nouveau style…}**.",
   "El lapicito de al lado (**{N:Modifier ce style…}**) ajusta el contorno, la sombra, el neón, el relieve, el degradado, la curva…",
   "Todos los estilos del proyecto: **{N:Ajouter}** → **{N:Outils}** → **{N:Styles de titres}**."]]]],

  ["h2", "¿Cómo muestro un mensajito abajo de la pantalla?", "petit-message"],
  ["bloc", [["ul", [
   "Nodo **{N:Petit message en bas de l'écran}**: escribe el **Mensaje**. Se queda unos 2 segundos y luego desaparece solo.",
   "Empieza con **=** para un cálculo: `=\"Score \" + score`.",
   "Para un mensaje que espera a que el jugador toque OK: **{N:Afficher une fenêtre d'alerte}**. Para un texto que se queda: un objeto de texto y **{N:Modifier un texte}**."]]]],

  ["h2", "¿Cómo hago un texto que se escribe letra a letra?", "lettre-par-lettre"],
  ["bloc", [["ul", [
   "Nodo **{N:Dire une phrase}**: la frase se escribe letra a letra en un cuadro de diálogo. Si tocas la pantalla mientras se escribe, aparece la frase entera; si tocas otra vez, sigue.",
   "La velocidad de las letras se ajusta en **{N:Ajouter}** → **{N:Outils}** → **{N:Style des dialogues}**.",
   "**{N:Afficher un dialogue}** y **{N:Modifier un texte}** muestran todo el texto de golpe. Mira [Hacer hablar a un personaje](guide:faire-parler)."]]]],

  ["h2", "¿Cómo hago un récord (la mejor puntuación)?", "meilleur-score"],
  ["bloc", [["ol", [
   "Dos variables del juego: **score** y **record** (**{N:Nombre entier}**, 0 al principio).",
   "**{N:Au démarrage}** → **{N:Charger les variables depuis un fichier}**: Nombre de la partida **record**, Variables **record**.",
   "Al final de la partida → **{N:Si une variable…}**: **score**, **es mayor que**, Valor `=record`.",
   "Salida **Verdadero** → **{N:Modifier une variable}**: **record**, Valor `=score` → **{N:Sauvegarder les variables dans un fichier}**: Nombre de la partida **record**, Variables **record**.",
   "Para mostrarlo: **{N:Modifier un texte}** `=record`."]]]],
  ["tip", "No olvides el **=** de `=score`: sin él, la variable recibe la palabra «score». Más detalles: [Guardar la puntuación después de cerrar el juego](guide:faire-sauvegarde)."],

  ["h2", "¿Cómo borro la partida guardada (Nueva partida)?", "effacer-sauvegarde"],
  ["bloc", [["ul", [
   "Botón **Nueva partida** → **{N:Supprimer une sauvegarde}**: escribe el mismo **Nombre de la partida** que en **{N:Sauvegarder les variables dans un fichier}** (* borra todas las partidas guardadas del juego, también el récord).",
   "El archivo se borra, pero las variables mantienen su valor durante la partida actual: ponlas otra vez a cero con **{N:Modifier une variable}** (puntuación a 0, vidas a 3…).",
   "Botón **Continuar**: **{N:Au démarrage}** → **{N:Si une sauvegarde existe}** → salida **Falso** → **{N:Visibilité}**: no (el botón se queda escondido mientras no haya nada que continuar).",
   "¿«Guardar el estado» o «en un archivo»? Mira [¿Qué diferencia hay entre…?](guide:differences)."]]]],

  ["tip", "¿No encuentras tu pregunta? Mira [¿Dónde está…?](guide:ou-trouver) y [Mi juego no funciona](guide:depannage)."]
 ]
}
