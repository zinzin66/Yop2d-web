# Ajouts à la page « Mon jeu ne marche pas » (depannage) : español (misma forma que T["en"] en ajouts_depannage.py ; los {N:...} se quedan igual).
T = {
 "blocs": [
  ["h2", "Mi animación no se reproduce", "animation-ne-se-joue-pas"],
  ["bloc", [["ul", [
    "En **{N:Jouer l'animation}**, elige la **{N:Animation}**. Si no, Yop2D escribe abajo de la pantalla: **{N:« Jouer l'animation » : aucune animation choisie.}** Una animación borrada o con otro nombre da **{N:Animation introuvable :}**",
    "Se reproduce **una sola vez** y luego se queda en su última imagen: pon **En bucle (sí / no)** en **sí** (para caminar, una llama…).",
    "Dos nodos que lanzan cada uno **una animación distinta en cada fotograma** la hacen volver sin parar a su primera imagen: lánzala una vez, cuando cambia el movimiento. Mira también **{N:①  Sur quoi ?}**: el nodo debe apuntar al objeto correcto.",
    "Un personaje con un comportamiento (plataformas, patrulla…) cambia de animación solo, según sus nombres (**{N:Animations automatiques}**). Tu animación va primero mientras se reproduce. Mira [La animación según el movimiento](guide:faire-animations).",
    "Para un modelo 3D importado: **{N:Jouer une animation du modèle (3D)}**."]]]],
  ["h2", "Mi música no para, vuelve a empezar o suena dos veces", "musique-ne-s-arrete-pas"],
  ["bloc", [["ul", [
    "La música **sigue sonando cuando cambias de escena**: es a propósito. Para pararla: **{N:Arrêter la musique}**, justo antes de cambiar de escena o en **{N:Au démarrage}** de la escena siguiente.",
    "**{N:Jouer la musique}** siempre empieza **desde el principio**. Bajo **{N:À chaque image}**, vuelve a empezar todo el rato: ponla bajo **{N:Au démarrage}**.",
    "Si cada escena lanza la misma música (o después de **{N:Recommencer la scène}**), vuelve a empezar: lánzala una sola vez, en la primera escena.",
    "¿Dos músicas a la vez? Seguro que una se lanzó con **{N:Jouer un son}**: los sonidos suenan uno encima de otro. Con **{N:Jouer la musique}**, solo suena una música: la nueva reemplaza a la anterior.",
    "Mira [Una música de fondo en bucle](guide:faire-musique)."]]]],
  ["h2", "No oigo mi sonido", "son-ne-s-entend-pas"],
  ["bloc", [["ul", [
    "Sube el volumen del teléfono con sus botones, durante el juego (el volumen multimedia, no el del tono de llamada).",
    "Mira el **Volumen** del nodo (**{N:Jouer un son}**, **{N:Jouer la musique}**): 0 = en silencio, 100 = al máximo.",
    "¿Ves el mensaje **{N:Aucun fichier son choisi.}** o **{N:Son introuvable ou illisible :}**? Vuelve a elegir el sonido. El juego reproduce archivos .ogg, .mp3 y .wav.",
    "En 3D, el sonido de un objeto (la parte **{N:SON AUTOUR DE LUI}** del Inspector) solo se oye cerca de él: sube **{N:S'entend jusqu'à (mètres)}**.",
    "Durante **{N:Mettre le jeu en pause}**, la música espera a **{N:Reprendre le jeu}**. Juego web: mira «Mi juego web no tiene sonido», más abajo."]]]],
  ["h2", "Mi variable tiene un valor raro", "variable-valeur-bizarre"],
  ["bloc", [["ul", [
    "¿Escribiste una **palabra** como valor (en **{N:Modifier une variable}**)? Si esa palabra también es el nombre de una variable, de un objeto, o una palabra que Yop2D conoce (como `jeu`), Yop2D la **calcula** en vez de guardar la palabra. Pon el texto entre comillas: `\"fini\"`.",
    "Una variable **{N:Nombre entier}** redondea: 2.5 se vuelve 3. Para guardar decimales, elige **{N:Nombre à virgule}** (toca la variable en **{N:VARIABLES DU JEU}**).",
    "Una palabra no cabe en una variable de número: se queda en 0, y Yop2D lo dice abajo de la pantalla. Para un nombre o un mensaje, elige **{N:Texte}**.",
    "¿Una variable del juego y una variable de un objeto tienen el mismo nombre? El nodo que apunta al objeto cambia la del objeto. Mira «¿Variable del juego o variable del objeto?» en [¿Qué diferencia hay entre…?](guide:differences).",
    "Para ver su valor durante el juego: **{N:Noter dans le journal (pour déboguer)}**, luego **{N:Menu}** → **{N:Journal}**."]]]],
  ["h2", "Mi enemigo se cae al vacío", "ennemi-tombe-dans-le-vide"],
  ["bloc", [["ul", [
    "Dale el comportamiento **{N:Patrouille (va-et-vient)}** (botón **{N:⚙ Comportement de l'objet}**): da media vuelta solo en el borde de su suelo y contra una pared. También funciona sobre una **{N:Zone à plusieurs points}**.",
    "Encuentra el borde en los objetos **{N:Sol / mur}**: ponlo sobre una plataforma que tenga ese comportamiento.",
    "Ponlo **sobre su suelo** desde el principio: en el aire, no camina hasta que aterriza.",
    "Un enemigo movido por nodos (**{N:Avancer en continu}**, **{N:Pousser un objet}**, **{N:Glisser vers}**…) no mira el vacío: se cae. Los nodos van antes que el comportamiento.",
    "Cómo hacerlo: [Un enemigo que va y viene](guide:faire-patrouille)."]]]],
  ["h2", "Mis objetos no están en el mismo sitio en otro teléfono", "autre-telephone"],
  ["bloc", [["ul", [
    "No todas las pantallas tienen la misma forma. Ve a **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}**.",
    "**{N:Garder la forme}**: todo se queda en su sitio, con bandas negras si la pantalla es más alargada. **{N:Étirer}**: toda la pantalla, pero las imágenes pueden quedar un poco estiradas.",
    "**{N:Remplir}**: toda la pantalla, sin estirar nada; el fondo sigue por los lados. Pon algo de fondo más allá de las líneas de puntos.",
    "Con **{N:Remplir}**, un botón o una puntuación deben quedarse en su esquina: tócalo y luego, en el Inspector, **{N:Coller au bord de l'écran}** y elige la flecha de su esquina (↖, ↗…)."]]]],
  ["h2", "Mi juego 3D va lento (se traba, va a tirones)", "jeu-3d-lent"],
  ["bloc", [["ul", [
    "Toca el indicador **{N:Charge}** del editor 3D: te dice qué pesa más en la escena. **{N:Tester mon appareil}** lo hace más preciso.",
    "**{N:Vue}** → **{N:Réglages de la scène 3D…}**: **{N:NIVEAU DE QUALITÉ}** en **{N:Bas}**, **{N:OMBRES}** en **{N:Aucune}**, **{N:DISTANCE D'AFFICHAGE}** en **{N:Proche}**, **{N:LUMIÈRE}** en **{N:Simple (rapide)}**. **{N:Limiter à 30 images par seconde}** hace el juego más fluido.",
    "Usa menos **personajes animados** (son lo que más pesa) y menos luces. Un modelo importado muy detallado puede pesar tanto como decenas de piezas de decorado.",
    "Para tus jugadores: **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Qualité de l'image 3D}** → **{N:Bouton ⚙ du joueur (scènes 3D)}**, o el nodo **{N:Changer la qualité 3D}** en tu menú de opciones."]]]],
  ["h2", "Me sale el mensaje «Nombre desconocido en una fórmula»", "nom-inconnu-formule"],
  ["bloc", [["ul", [
    "El mensaje completo: **{N:Nom inconnu dans une formule (objet ou variable supprimé ou renommé ?) :}** seguido del nombre que da el problema y de la fórmula. Sale abajo de la pantalla y en el **{N:Journal}**.",
    "El nombre se tiene que escribir **exactamente** como la variable o el objeto, mayúsculas incluidas (`Score` no es `score`). Comprueba que todavía existe: **{N:VARIABLES DU JEU}**, lista de objetos de la escena.",
    "Un **texto** en una fórmula va **entre comillas**: `=\"Bravo \" + prenom`. Sin comillas, Bravo se toma por el nombre de una variable.",
    "En una fórmula, el nombre de un objeto se escribe **sin espacios ni tildes**: cambia el nombre del objeto «Mi héroe» por `heros`.",
    "Solo se encuentran los objetos de la escena abierta y del HUD: no los de otra escena."]]]],
  ["h2", "Me sale el mensaje «Unos nodos dan vueltas sin \"Esperar\"»", "noeuds-tournent-en-rond"],
  ["bloc", [["ul", [
    "El mensaje completo: **{N:Des nœuds tournent en rond sans « Attendre » : la chaîne a été arrêtée.}** Un cable vuelve a un nodo de antes, sin ningún **{N:Attendre}** en medio: esa cadena no pararía nunca y congelaría la pantalla. Yop2D la detiene, el resto del juego sigue.",
    "Añade un **{N:Attendre}** en la vuelta, o mejor: usa **{N:Répéter}** (mira [Un temporizador](guide:faire-minuteur)). Para actuar todo el rato, ya existe **{N:À chaque image}**.",
    "Un mensaje parecido: «Los nodos hacían demasiado trabajo de golpe…». Demasiadas vueltas a la vez (dos **{N:Pour chaque objet (d'un tag)}** uno dentro de otro…): haz menos vueltas, o añade un **{N:Attendre}**.",
    "**{N:Trop d'événements qui s'appellent les uns les autres (boucle arrêtée).}**: dos **{N:Quand un événement est appelé}** se lanzan el uno al otro con **{N:Appeler un événement}**."]]]],
  ["h2", "Mi modelo 3D importado está todo blanco o invisible", "modele-3d-blanc"],
  ["bloc", [["ul", [
    "Lo más seguro: un archivo **.glb**, que lleva el modelo **y** sus imágenes (texturas). **{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Importer un modèle 3D}**.",
    "Un **.obj** o un **.gltf** necesita los archivos guardados a su lado (.mtl, imágenes): importa un **.zip** que lleve el modelo Y sus imágenes.",
    "Mensaje **{N:Fichier 3D illisible}**: el archivo está dañado o incompleto. Expórtalo otra vez en .glb (Blender, Sketchfab…). Un modelo de más de 40 MB no se abre.",
    "¿Invisible? Puede que sea diminuto o enorme (mira la pregunta siguiente). **{N:Vue}** → **{N:Recentrer sur les objets}** devuelve la vista a la escena."]]]],
  ["h2", "Mi modelo 3D es enorme o diminuto", "modele-3d-taille"],
  ["bloc", [["ul", [
    "Un modelo importado guarda el tamaño que eligió quien lo hizo. Tócalo y luego **{N:Taille}** en la barra de abajo, o los números de **{N:Taille}** en el Inspector.",
    "Durante el juego: el nodo **{N:Taille (3D)}**.",
    "Yop2D te avisa cuando un modelo está **muy detallado** (muchos triángulos): hará el juego más lento. Usa una versión más sencilla («low poly»)."]]]],
  ["h2", "Mi personaje 3D camina de espaldas (o de lado)", "perso-3d-de-dos"],
  ["bloc", [["ul", [
    "El modelo se hizo mirando hacia otro lado. Tócalo: en el Inspector, parte **{N:Devant du modèle}**, prueba **{N:Derrière}**, **{N:Gauche}** o **{N:Droite}** hasta que camine recto hacia delante.",
    "Este ajuste existe para los modelos 3D importados."]]]],
  ["h2", "Mi objeto con física atraviesa la pared", "physique-traverse-le-mur"],
  ["bloc", [["ul", [
    "La pared tiene que bloquear: comportamiento **{N:Sol / mur}**, una **{N:Zone à plusieurs points}**, tiles sólidos, o un objeto **{N:Physique réaliste}** de tipo **{N:Fixe (sol, mur, support)}**. Un simple decorado no bloquea nada.",
    "Objeto muy rápido (bala, bola de cañón): en **{N:⚙ Comportement de l'objet}**, marca **{N:Objet très rapide (ne traverse jamais un mur fin)}**.",
    "**{N:Fantôme (on passe à travers, mais il sent les contacts)}** tiene que estar sin marcar.",
    "**{N:Déplacer un objet}** y **{N:Glisser vers}** ponen el objeto donde quieren, incluso dentro de una pared. Para moverlo respetando las paredes: **{N:Pousser (force physique)}**."]]]],
  ["h2", "No consigo apuntar a una copia", "copies-meme-nom"],
  ["bloc", [["ul", [
    "Una copia toma el nombre de su modelo, seguido de «_clone_» y un número: cada copia tiene un nombre distinto, pero no lo conoces de antemano.",
    "No apuntes a una copia por su nombre. Apúntalas por su **tag** (las copias guardan el tag del modelo): **{N:Tags (tous les objets de ce tag)}**.",
    "Justo después de **{N:Créer un objet}** o **{N:Faire apparaître une copie sur un objet}**, el nodo siguiente puede apuntar a **{N:L'objet impliqué (l'objet touché)}**: es la copia que acaba de aparecer.",
    "Para actuar sobre cada copia, una tras otra: **{N:Pour chaque objet (d'un tag)}**."]]]],
  ["h2", "Mi juego (APK) no se instala", "apk-ne-s-installe-pas"],
  ["bloc", [["ul", [
    "Android te pide **permitir instalar** desde la aplicación que abre el archivo (Archivos, Chrome…): acepta, es normal para un juego que no viene de Google Play. Play Protect también puede avisarte: elige instalar de todos modos.",
    "¿Se rechaza la actualización? El juego ya instalado se firmó con otra clave (otra tableta, o antes de reinstalar Yop2D Next). Recupera tu clave guardada (**{N:Menu}** → **{N:Créer le jeu}** → **{N:Ma clé de signature}** → **{N:Reprendre ma clé}**) y vuelve a crear el juego. Sin copia de la clave, desinstala primero el juego antiguo (sus partidas guardadas se perderán).",
    "Para una actualización, el **{N:Numéro de version du jeu}** nunca puede ser menor que el del juego instalado: súbelo (1.1, 1.2…) en cada versión nueva.",
    "Cómo hacerlo: [Crear el APK](guide:faire-apk)."]]]],
  ["h2", "Mi juego web no tiene sonido", "jeu-web-sans-son"],
  ["bloc", [["ul", [
    "Los navegadores **esperan a que el jugador toque la pantalla** antes de reproducir cualquier sonido. Una música lanzada justo en **{N:Au démarrage}** puede quedarse en silencio.",
    "Empieza con una pantalla de título con un botón «Jugar»: una música lanzada después de ese toque se oye enseguida. Mira [Una pantalla de título](guide:faire-ecran-titre).",
    "Abre el juego con **Chrome**, mira el volumen del teléfono y que la pestaña no esté silenciada."]]]],
  ["h2", "Ya no encuentro un objeto en la escena", "objet-introuvable"],
  ["bloc", [["ul", [
    "Panel **{N:RESSOURCES}**, lista de objetos de la escena: toca su nombre. El objeto queda seleccionado y el Inspector muestra sus ajustes: cambia **X** e **Y** para traerlo de vuelta a la pantalla del juego.",
    "¿Muchos objetos? Escribe una parte del nombre en **{N:Filtrer les objets}** (la casilla aparece a partir de 6 objetos).",
    "**{N:Vue}** → **{N:Recentrer sur l'écran du jeu}** (en 3D: **{N:Recentrer sur les objets}**) devuelve la vista.",
    "Un ojo tachado a la derecha de su nombre = **{N:Visible en jeu}** sin marcar: el objeto se ve pálido en el editor y oculto durante el juego.",
    "¿No está en la lista? Puede que esté en otra escena (**{N:SCÈNES}**), o en la escena HUD."]]]]
 ]
}
