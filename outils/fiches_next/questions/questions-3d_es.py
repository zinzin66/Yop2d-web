T = {
 "titre_page": "Preguntas sobre el 3D | Yop2D Next",
 "description": "Haz un juego en 3D con Yop2D Next: primer juego, cámara, cielo, decorado de bloques, modelos importados y animados, enemigos, luces, coches y un juego más fluido.",
 "h1": "Preguntas sobre el 3D",
 "carte": ["Preguntas sobre el 3D", "Cámara, cielo, modelos, enemigos, coches…"],
 "blocs": [
  ["p", "El 3D es la gran novedad de Yop2D Next. Creas una escena 3D con **{N:Nouvelle scène}** → **{N:Scène 3D}**. Los ajustes de toda la escena (cámara, cielo, controles, minimapa, calidad…) están detrás del botón ⚙ **{N:Scène}**, arriba del **{N:INSPECTEUR}**: la ventana **{N:Réglages de la scène 3D}**."],
  ["tip", "El **héroe** es el objeto que maneja el jugador: un objeto con el comportamiento **{N:Personnage à la 3e personne}** o **{N:Véhicule (voiture, kart… conduit au joystick)}**. ¿Una palabra que no entiendes? Mira [Las palabras de Yop2D](guide:glossaire)."],

  ["h2", "¿Cómo hago mi primer juego en 3D?", "premier-jeu-3d"],
  ["bloc", [["ol", [
    "Panel **{N:RESSOURCES}**, parte **{N:SCÈNES}**: **{N:Nouvelle scène}** → **{N:Scène 3D}**, ponle un nombre y luego **{N:Créer}**.",
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Sol (plaque)}** → **{N:Ajouter}**: el suelo.",
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Chevalier animé}**: el primer personaje que colocas se convierte en el **héroe** (joystick, salto, cámara que lo sigue).",
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Pièce à ramasser}**, varias veces. En el **{N:Blueprint}**: **{N:Quand un objet touche un tag}** (Objeto **{N:Chevalier}**, Tag **piece**) → **{N:Détruire un objet}** (Objeto **{N:L'objet impliqué (l'objet touché)}**).",
    "**{N:Jouer}**: joystick a la izquierda, botón de salto a la derecha, un dedo en cualquier otro sitio gira la cámara."]],
   ["tip", "Para que el juego terminado empiece con esta escena: vuelve a tocarla en la lista de escenas → **{N:Scène de départ du jeu}**."]]],

  ["h2", "¿Cómo muevo, giro o cambio el tamaño de un objeto 3D en el editor?", "deplacer-objet-3d"],
  ["bloc", [["ul", [
    "Toca el objeto: aparece una barra abajo de la vista: **{N:Glisser}** (por el suelo), **{N:Hauteur}** (arriba, abajo), **{N:Tourner}**, **{N:Taille}**, **{N:Au sol}** (lo vuelve a poner en el suelo), **{N:Copier}**.",
    "Activa una herramienta y luego desliza un dedo en cualquier sitio de la vista: el objeto la sigue. Con **{N:Tourner}**, el botón **{N:Crans 15°}** gira a pasitos.",
    "Los números exactos están en el Inspector: **{N:Position (cm)}**, **{N:Rotation (degrés)}**, **{N:Taille}**. 100 cm = 1 metro; Y = altura.",
    "Sin herramienta: un dedo en un sitio vacío gira alrededor de la escena, dos dedos hacen zoom y mueven la vista. Varios objetos a la vez: botón **{N:Choisir}**."]]]],

  ["h2", "¿Cómo construyo un decorado bloque a bloque?", "decor-en-blocs"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Décor en blocs}**: ya hay un suelo de hierba de 16 × 16.",
    "En el Inspector, toca **{N:Construire…}**: la ventana **{N:Construire le décor en blocs}** muestra el suelo visto desde arriba y una vista previa en 3D.",
    "Elige un bloque en **{N:Blocs}** (hierba, tierra, piedra, madera, rampa, escalera) y una herramienta: **{N:Poser}**, **{N:Rectangle}**, **{N:Remplir}**, **{N:Gomme}**, **{N:Pipette}**. Toca las casillas.",
    "**−** y **+** cambian de piso: sube un piso para construir una pared, una torre, un puente.",
    "**{N:Nouveau bloc…}**: tu propia forma (**{N:Cube}**, **{N:Demi-bloc}**, **{N:Rampe}**, **{N:Marches}**) y su **{N:Matière}**, o **{N:Ou un modèle de la bibliothèque 3D}**. **{N:Taille du décor}**: columnas, filas, pisos."]],
   ["tip", "Todo es sólido: el héroe camina encima y sube por las rampas y las escaleras."]]],

  ["h2", "¿Cómo hago un terreno con colinas?", "terrain-collines"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Terrain}**: un terreno de hierba de 40 m con colinas. (También en **{N:RESSOURCES}**, pestaña **{N:Objets}**.)",
    "Inspector, parte **{N:RELIEF}**: **{N:Hauteur des collines (mètres)}** (0 = todo plano), **{N:Taille des collines}** (**{N:Petites}**, **{N:Moyennes}**, **{N:Grandes}**), **{N:Taille du terrain (mètres)}**. **{N:Nouvelle forme au hasard}** dibuja otras colinas.",
    "Parte **{N:MATIÈRE}**: **{N:Herbe}**, **{N:Sable}**, **{N:Neige}**, **{N:Terre}**… El héroe, los enemigos y los coches suben y bajan las colinas.",
    "En la misma familia: **{N:Rampe}**, **{N:Escalier}**, **{N:Eau}**."]]]],

  ["h2", "¿Cómo importo un modelo 3D (.glb, .fbx, .obj)?", "importer-modele-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Importer un modèle 3D}** → **{N:Ajouter}**: la ventana **{N:Modèles 3D}** se abre en **{N:Mes modèles}**. Toca **{N:Importer}** y elige el archivo en tu tableta.",
    "**.glb** es lo mejor (un solo archivo con sus texturas). También funcionan: .gltf, .fbx, .obj, o un **.zip** que contiene el modelo y sus texturas.",
    "El modelo va a **{N:Mes modèles}**: tócalo para colocarlo en la escena. También lo encuentras en **{N:RESSOURCES}** → **{N:Objets}** → **{N:Mes modèles}**.",
    "40 MB como máximo. Yop2D te avisa si el modelo tiene demasiados detalles: para un personaje, intenta quedarte entre 5000 y 30 000 triángulos.",
    "¿Tu personaje camina de lado o hacia atrás? Inspector, línea **{N:Devant du modèle}**: prueba **{N:Gauche}**, **{N:Droite}** o **{N:Derrière}**."]]]],

  ["h2", "¿Cómo animo un personaje 3D que he importado?", "animer-modele-importe"],
  ["bloc", [["ol", [
    "Importa tu modelo y colócalo (pregunta de arriba). Tócalo: en el Inspector, la línea **{N:Animations}** dice cuántas tiene. Un modelo sin animación se queda quieto.",
    "Toca **{N:Animations}**: se abre la ventana **{N:Animations du modèle}**. Para cada momento (**{N:Repos (immobile)}**, **{N:Marche}**, **{N:Course}**, **{N:Saut (départ)}**, **{N:En l'air}**, **{N:Atterrissage}**, **{N:Attaque}**), elige una de las animaciones del modelo, **{N:Aucune}** o **{N:Automatique}** (Yop2D adivina por el nombre en inglés: idle, walk, run, jump…).",
    "Dale un comportamiento (parte **{N:Comportement}**, línea **{N:Comment il bouge}**): **{N:Personnage à la 3e personne}**, **{N:Ennemi qui poursuit le héros}**… Entonces pone sola la animación correcta cuando camina, corre o salta.",
    "Una animación en un momento exacto (saludar, bailar, golpear): nodo **{N:Jouer une animation du modèle (3D)}**. Elige primero el **{N:Objet}** y luego la **{N:Animation}** de la lista; **{N:En boucle}** si tiene que repetirse. Sin bucle, después vuelve a sus animaciones de siempre."]]]],

  ["h2", "¿Cómo elijo la cámara: detrás del héroe, por sus ojos o vista desde arriba?", "choisir-camera"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** (arriba del Inspector) → parte **{N:CAMÉRA DU HÉROS}**: **{N:Derrière le héros}** (tercera persona), **{N:Par ses yeux}** (primera persona) o **{N:Vue de dessus}**. **{N:Distance}**: 0 = según el tamaño del héroe.",
    "Estas opciones solo funcionan si la escena tiene un **héroe** (**{N:Personnage à la 3e personne}** o **{N:Véhicule (voiture, kart… conduit au joystick)}**). Sin héroe, el juego usa la vista del editor: **{N:Vue}** → **{N:Utiliser cette vue pour le jeu}**.",
    "Durante el juego: nodo **{N:Caméra 3D du héros}** (por ejemplo: por sus ojos cuando entra en una casa). Otras cámaras: **{N:Caméra qui suit un objet (3D)}**, **{N:Caméra libre (3D)}**."]]]],

  ["h2", "¿Cómo añado botones de Saltar, Correr y Acción en 3D?", "boutons-sauter-courir-action"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → parte **{N:COMMANDES DU HÉROS}**, opción **{N:Toutes prêtes}**: Yop2D coloca el joystick y los botones durante el juego.",
    "Marca **{N:Bouton Sauter}** (ya marcado), **{N:Bouton Action (attaque, parler, ouvrir…)}**, **{N:Bouton Courir (tenir appuyé)}**. Ajusta también **{N:Taille du joystick}**, **{N:Taille des boutons}**, **{N:Joystick à droite (gaucher)}**, **{N:Transparence}**.",
    "El botón Acción lanza el evento **{N:Au bouton Action}** en el Blueprint, con la animación que elijas: **{N:Coup (épée, poing)}**, **{N:Lancer un sort}** o **{N:Aucune animation}**.",
    "Tus propios botones: opción **{N:Celles de mon HUD}**. Coloca un **{N:Joystick}** y botones en tu escena HUD, y llama a los botones Jump, Run, Action."]]]],

  ["h2", "¿Cómo cambio el cielo, la hora del día y la niebla?", "ciel-heure-brouillard"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:Réglages de la scène 3D}**: la escena cambia en directo al lado.",
    "**{N:MOMENT DE LA JOURNÉE}**: **{N:Matin}**, **{N:Midi}**, **{N:Soir}**, **{N:Nuit}** ajustan el sol, la luz y el cielo de una vez. Luego retoca **{N:SOLEIL}** y **{N:LUMIÈRE D'AMBIANCE}** si quieres.",
    "**{N:CIEL}**: **{N:Ciel dégradé}**, **{N:Couleur unie}** o **{N:Image}** (una imagen el doble de ancha que de alta, como una foto panorámica).",
    "**{N:BROUILLARD}**: **{N:Épaisseur}** (0 % = nada) y **{N:Couleur du brouillard}**.",
    "Durante el juego: nodo **{N:Ambiance 3D}** (cae la noche cuando el héroe entra en el bosque)."]]]],

  ["h2", "¿Cómo añado un minimapa?", "mini-carte"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → parte **{N:MINI-CARTE}**: **{N:En haut à gauche}** o **{N:En haut à droite}** (**{N:Aucune}** para quitarlo).",
    "Durante el juego, un pequeño mapa redondo visto desde arriba muestra 25 m alrededor del héroe: decorado en gris, enemigos en rojo, monedas en amarillo, puntos de control en azul.",
    "Solo aparece durante el juego, no en el editor."]]]],

  ["h2", "¿Cómo recojo monedas en 3D?", "ramasser-3d"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Pièce à ramasser}**: una moneda de oro que gira, se puede atravesar, con el tag **piece**. Coloca varias (**{N:Copier}** en la barra de abajo).",
    "Blueprint: **{N:Quand un objet touche un tag}**: Objeto = tu héroe (por ejemplo **{N:Chevalier}**), **{N:Tag (famille d'objets touchée)}** **piece**.",
    "→ **{N:Détruire un objet}**: Objeto **{N:L'objet impliqué (l'objet touché)}** → **{N:Ajouter à une variable}**: variable **score**, 1."]],
   ["tip", "La variable **score** se crea en **{N:VARIABLES DU JEU}**: mira [Crear y usar una variable](guide:faire-variable). Para mostrarla, mira la pregunta del HUD más abajo."]]],

  ["h2", "¿Cómo hago un enemigo 3D que patrulla y ataca?", "ennemi-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Squelette ennemi}**: hace su ronda, corre hacia el héroe cuando lo ve y ataca de cerca. Ya tiene el tag **ennemi**.",
    "Inspector, parte **{N:Comportement}**: **{N:Vitesse (mètres par seconde)}**, **{N:Il voit le héros à (mètres, 0 = toujours)}**, **{N:Il attaque à (mètres, 0 = jamais)}**, **{N:Une attaque toutes les (secondes)}**, **{N:Longueur de sa ronde (mètres, 0 = reste à sa place)}**. Camina hacia donde mira: cambia el 2.º número (Y) de **{N:Rotation (degrés)}**.",
    "Cuando ataca, se pone en marcha el evento **{N:Quand un ennemi attaque}**: conéctalo a **{N:Ajouter à une variable}** (vidas, -1).",
    "Cualquier modelo puede ser un enemigo: **{N:Comment il bouge}** → **{N:Ennemi qui poursuit le héros}**, o **{N:Ennemi qui patrouille (va-et-vient)}** (ida y vuelta en línea recta, sin perseguir)."]]]],

  ["h2", "¿Cómo evito que el héroe caiga al vacío (o lo dejo caer)?", "tomber-dans-le-vide"],
  ["bloc", [["ul", [
    "Al principio, una escena 3D tiene un suelo invisible en todas partes: nunca te caes, aunque no haya suelo.",
    "Para un juego con agujeros: ⚙ **{N:Scène}** → parte **{N:SOL}** → **{N:Vide autour des sols}**. Un héroe que sale del suelo se cae. **{N:Sol invisible partout}** vuelve a poner el suelo invisible.",
    "Vuelve al último **{N:Point de passage}** que ha tocado (**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Point de passage}**), si no, a su sitio de salida.",
    "En cada caída, se pone en marcha el evento **{N:Quand le héros tombe}**: conéctalo a **{N:Ajouter à une variable}** (vidas, -1)."]]]],

  ["h2", "¿Cómo muestro una puntuación o las vidas (un HUD) en un juego 3D?", "hud-3d"],
  ["bloc", [["ol", [
    "Panel **{N:RESSOURCES}**, parte **{N:SCÈNES}**: **{N:Nouvelle scène}** → **{N:Scène 2D}**, llámala **HUD**. Añade un texto (**{N:Ajouter}** → **{N:Textes}** → **{N:Texte}**) llamado **score_label**.",
    "Blueprint del HUD: **{N:Quand une variable change}** (variable **score**) → **{N:Modifier un texte}**: Objeto **score_label**, `=score`.",
    "Blueprint de la escena 3D: **{N:Au démarrage}** → **{N:Ouvrir un HUD}**: Escena **HUD**.",
    "**{N:Jouer}**: el HUD se ve encima del 3D, y el texto cambia con cada punto ganado."]],
   ["tip", "Una barra de vida encima de un personaje 3D, sin HUD: Inspector, parte **{N:Vie}**, **{N:Au-dessus de lui (pendant le jeu)}** → **{N:Barre de vie}**."]]],

  ["h2", "¿Cómo añado una lámpara, una antorcha o un foco?", "lumieres-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Lumières}**: **{N:Lampe}** (luz redonda), **{N:Torche}** (llama), **{N:Projecteur}** (cono de luz). También en **{N:RESSOURCES}**, pestaña **{N:Objets}**.",
    "Inspector, parte **{N:LUMIÈRE}**: **{N:Sorte}**, **{N:Force (%)}**, **{N:Portée (m)}**, **{N:Vacille comme une flamme}**; más arriba, su **{N:Couleur}**.",
    "Una luz se ve mejor de noche: ⚙ **{N:Scène}** → **{N:MOMENT DE LA JOURNÉE}** → **{N:Nuit}**. Un foco alumbra hacia abajo: gíralo (**{N:Rotation (degrés)}**, X o Z). No más de 8 luces cerca unas de otras.",
    "Durante el juego: nodo **{N:Régler une lumière (3D)}**: **{N:Allumer}**, **{N:Éteindre}**, color, fuerza, alcance, poco a poco con una duración."]]]],

  ["h2", "¿Cómo cambio el material de un objeto (hierba, madera, metal, agua)?", "matiere-3d"],
  ["bloc", [["ul", [
    "Toca una forma (cubo, bola, suelo, rampa, terreno…): Inspector, parte **{N:MATIÈRE}**: **{N:Couleur unie}**, **{N:Herbe}**, **{N:Pierre}**, **{N:Sable}**, **{N:Bois}**, **{N:Briques}**, **{N:Terre}**, **{N:Neige}**, **{N:Métal}**. **{N:Taille du motif (mètres)}** hace el dibujo más grande o más apretado.",
    "**{N:Brille (éclaire autour de lui)}**: para una bola mágica, un cristal, una lámpara.",
    "El agua es un objeto aparte: **{N:Ajouter}** → **{N:Formes 3D}** → **{N:Eau}** (una superficie transparente con ondas; el héroe va más despacio dentro).",
    "Durante el juego, o en un modelo importado: nodo **{N:Matière d'un objet (3D)}** (brillante o mate, metal, su propia luz)."]]]],

  ["h2", "¿Cómo pongo una espada en la mano del personaje?", "epee-dans-la-main"],
  ["bloc", [["ol", [
    "Pon la espada en la escena: **{N:Ajouter}** → **{N:Bibliothèque 3D}** → pestaña **{N:Armes}** (espada, espada grande, escudos), o un modelo importado. Gírala en el editor como debe sostenerse.",
    "Blueprint: **{N:Au démarrage}** → **{N:Accrocher à une main (3D)}**: Objeto = la espada, **{N:Objet B}** = el personaje (un modelo 3D animado), **{N:Comment}**: **{N:Accrocher}**, **{N:Où}**: **{N:Main droite}**.",
    "La espada sigue cada movimiento del personaje. Otros sitios: **{N:Main gauche}**, **{N:Tête}** (un sombrero), **{N:Dos}** (una mochila), **{N:Pied droit}**, **{N:Pied gauche}**.",
    "Para soltarla: el mismo nodo con **{N:Comment}**: **{N:Décrocher}**. Si no encuentra la mano: escribe el nombre del hueso en **{N:Nom exact de l'os (facultatif)}**."]]]],

  ["h2", "¿Cómo hago una cámara de cine (una pequeña escena de película)?", "camera-cinema"],
  ["bloc", [["ul", [
    "Nodo **{N:Caméra cinéma (3D)}**: **{N:Objet}** = lo que quieres mostrar (una puerta que se abre, un jefe que llega), **{N:Durée (secondes)}**, **{N:Distance (mètres)}**, **{N:Hauteur (mètres)}**. Luego la cámara vuelve sola al héroe.",
    "**{N:Le héros attend}** = sí: el jugador no puede moverse durante ese tiempo. Los nodos siguientes empiezan después.",
    "Ejemplo: el héroe toca una palanca → **{N:Bouger en douceur (3D)}** (la puerta sube) → **{N:Caméra cinéma (3D)}** sobre la puerta.",
    "Varios planos: **{N:Caméra à la place d'un objet (3D)}** (objetos pequeños escondidos hacen de cámaras) o **{N:Caméra libre (3D)}**. **{N:Caméra 3D du héros}** devuelve luego la cámara al héroe."]]]],

  ["h2", "¿Cómo sé qué hay delante de un objeto (o si ve al héroe)?", "devant-un-objet"],
  ["bloc", [["ul", [
    "**{N:Rayon : qu'y a-t-il devant ? (3D)}**: un rayo invisible sale del objeto (**{N:Direction}**: **{N:Devant}**, **{N:Derrière}**, **{N:À gauche}**, **{N:À droite}**, **{N:En haut}**, **{N:En bas}**) hasta el **{N:Portée (mètres)}**. Salida **{N:Touche quelque chose}**: el objeto tocado se convierte en el objeto implicado; si no, **{N:Rien}**.",
    "**{N:Seulement les objets du tag (vide = tout)}**: los demás objetos no cuentan (¿una pared delante? ¿un disparo láser?).",
    "**{N:Si l'objet en voit un autre (3D)}**: ¿el objeto ve al **{N:Objet B}**? Bastante cerca, en su **{N:Champ de vision (degrés, 360 = tout autour)}**, sin estar escondido detrás de una pared (**{N:Les murs cachent la vue}**). Salidas **{N:Le voit}** / **{N:Ne le voit pas}**.",
    "Ponlos después de **{N:À chaque image}** para mirar todo el rato (un guardia que da la alarma). Todos los objetos de alrededor: **{N:Pour chaque objet proche (3D)}**."]]]],

  ["h2", "¿Cómo hago un juego de coches en 3D?", "jeu-de-voiture"],
  ["bloc", [["ul", [
    "Lo más fácil: **{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Voiture}**. Se convierte en el héroe si todavía no hay uno: joystick arriba = acelerar, abajo = frenar y luego marcha atrás, izquierda / derecha = girar. La cámara se pone detrás de él.",
    "Inspector: **{N:Vitesse maxi (mètres par seconde)}** y **{N:Maniabilité (%)}**. Tu propio modelo de coche: **{N:Comment il bouge}** → **{N:Véhicule (voiture, kart… conduit au joystick)}**.",
    "Añade un **{N:Terrain}** con colinas y algunos objetos **{N:Caisse qui tombe}** y **{N:Ballon qui rebondit}**: el coche los empuja.",
    "Ejemplos para abrir: pantalla de inicio → **{N:Exemples de jeux}** → **{N:Slalom en voiture}**, **{N:Course dans les collines}**.",
    "Para conducir otra cosa (una canica, una nave espacial): **{N:Déplacer au joystick (3D)}** y **{N:Caméra qui suit un objet (3D)}**, con un **{N:Joystick}** en el HUD."]]]],

  ["h2", "¿Cómo hago mi juego 3D más fluido en un móvil pequeño?", "jeu-3d-fluide"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:NIVEAU DE QUALITÉ}**: **{N:Bas}** (así empieza cada nueva escena 3D). Y además: **{N:OMBRES}** **{N:Aucune}**, **{N:DISTANCE D'AFFICHAGE}** **{N:Proche}**, **{N:LUMIÈRE}** **{N:Simple (rapide)}**.",
    "Parte **{N:QUALITÉ}**: marca **{N:Limiter à 30 images par seconde}** (más estable, el móvil se calienta menos) y baja **{N:Finesse de l'image}**.",
    "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Qualité de l'image 3D}**: **{N:Automatique}** baja la nitidez solo si el aparato del jugador no puede seguir. **{N:Bouton ⚙ du joueur (scènes 3D)}**: el jugador elige él mismo **{N:Bas}**, **{N:Moyen}** o **{N:Haut}**.",
    "Menos objetos y personajes animados, modelos con menos detalles. El indicador **{N:Charge}** del editor 3D te dice si tu escena es demasiado pesada para tu aparato (verde, naranja, rojo): tócalo para ver consejos."]]]],

  ["tip", "¿No funciona como esperabas? Mira [Mi juego no funciona](guide:depannage) y [¿Dónde está…?](guide:ou-trouver)."]
 ]
}
