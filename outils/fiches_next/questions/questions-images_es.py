T = {
 "titre_page": "Preguntas sobre imágenes, animaciones y herramientas de dibujo | Yop2D Next",
 "description": "Hacer una animación, cortar una hoja de sprites, quitar el fondo de una imagen, pixel art nítido, mapas de casillas, parallax, sombra, desenfoque: las respuestas.",
 "h1": "Preguntas sobre imágenes, animaciones y herramientas de dibujo",
 "carte": ["Imágenes y animaciones", "Animaciones, hojas de sprites, fondos, casillas, pixel art…"],
 "blocs": [
  ["p", "Respuestas cortas a las preguntas sobre **imágenes**, **animaciones** y las **herramientas de dibujo** de Yop2D Next. Los nombres en **negrita** son los que ves en la pantalla."],
  ["tip", "¿Una palabra que no entiendes? Mira [Las palabras de Yop2D](guide:glossaire)."],
  ["h2", "¿Cómo hago una animación (andar, saltar)?", "creer-animation"],
  ["bloc", [["ol", [
   "Toca **{N:Ajouter}** → **{N:Outils}** → **{N:Animations}**.",
   "Toca **+** y ponle un nombre a la animación (por ejemplo **hero_walk**).",
   "Toca **{N:+ Ajouter des images (plusieurs d'un coup)}**: elige las imágenes en orden (en **{N:Projet}**, la Biblioteca o **{N:Importer depuis la tablette}**) y luego **{N:Valider}**.",
   "Más rápido: un personaje de la **{N:Bibliothèque Yop2D Next}** colocado «con sus animaciones», una hoja de sprites cortada (pregunta siguiente) o el **{N:Atelier personnage}**.",
   "Para que se reproduzca: un comportamiento (pregunta «poner nombre a las animaciones») o el nodo **{N:Jouer l'animation}**."]]]],
  ["h2", "¿Cómo convierto una hoja de sprites en una animación?", "planche-animation"],
  ["bloc", [["ol", [
   "Toca **{N:Ajouter}** → **{N:Outils}** → **{N:Découper une planche}** y elige la imagen grande (o impórtala).",
   "Ajusta **{N:Colonnes}** y **{N:Lignes}**: Yop2D ya te propone un número. Las casillas vacías se saltan.",
   "Elige **{N:Une animation par ligne}** (Yop2D propone nombres como walk_down, walk_left; toca ✎ para cambiarlos) o **{N:Choisir les images à la main}** (toca las casillas en orden).",
   "Toca el botón **Crear…** (lleva escrito el número de animaciones): las animaciones aparecen en **{N:Animations}** y en el nodo **{N:Jouer l'animation}**.",
   "También: panel **{N:RESSOURCES}**, pestaña **{N:Fichiers}**, toca la imagen → **{N:Découper en animations}**."]]]],
  ["h2", "¿Cómo pongo nombre a las animaciones para que se reproduzcan solas?", "noms-animations"],
  ["bloc", [["ul", [
   "Con **{N:Personnage de plateforme}**: pon **idle**, **walk**, **jump**, **climb** o **crouch** en el nombre (las palabras francesas repos, marche, saut, grimpe, accroupi también sirven).",
   "Con **{N:Personnage vu de dessus}**: añade la dirección, por ejemplo **walk_up**, **walk_down**, **walk_left**, **walk_right**.",
   "¿Varios personajes? Empieza por el nombre del objeto: **hero_walk**, **villain_walk**.",
   "Para comprobarlo: **{N:⚙ Comportement de l'objet}**, sección **{N:ANIMATIONS JOUÉES TOUTES SEULES}**. Toca una línea para elegir tú una animación; **{N:(automatique, par le nom)}** vuelve a elegir por el nombre.",
   "Receta completa: [Una animación que sigue el movimiento](guide:faire-animations)."]]]],
  ["h2", "¿Cómo reproduzco una animación con un nodo?", "jouer-animation-noeud"],
  ["bloc", [["ul", [
   "Nodo **{N:Jouer l'animation}**: elige el objeto, la animación, su velocidad (imágenes por segundo) y si se repite en bucle. Ejemplo: **{N:Au démarrage}** → **{N:Jouer l'animation}**.",
   "**{N:Arrêter l'animation}** vuelve a la primera imagen; **{N:Pause de l'animation}** y **{N:Reprendre l'animation}** la congelan y la vuelven a poner en marcha; **{N:Vitesse de l'animation}** la hace más lenta o más rápida.",
   "Una animación lanzada por un nodo va antes que las animaciones automáticas del comportamiento mientras se reproduce (útil para un ataque)."]]]],
  ["h2", "¿Cómo quito el fondo de una imagen?", "effacer-fond"],
  ["bloc", [["ol", [
   "Toca **{N:Ajouter}** → **{N:Outils}** → **{N:Retoucher une image}** y elige la imagen. O toca el objeto y luego **{N:Retoucher l'image…}** en el Inspector.",
   "Herramienta **{N:Effacer le fond}**: toca el fondo y se vuelve transparente. Ajusta **{N:Tolérance}** si quedan bordes.",
   "Termina con la **{N:Gomme}** y luego **{N:Rogner les bords vides}** para quitar el espacio vacío de alrededor.",
   "**{N:Enregistrer}** sustituye la imagen (los objetos que la usan también cambian); **{N:Enregistrer une copie}** guarda la original."]]]],
  ["h2", "¿Por qué mi pixel art se ve borroso?", "pixel-art-flou"],
  ["bloc", [["ul", [
   "Una imagen pequeña que se agranda se suaviza: los píxeles se ven borrosos.",
   "Botón **{N:Menu}** → **{N:Réglages du jeu}** → marca **{N:Pixel art : pixels nets}** y luego **{N:Valider}**. Los píxeles siguen siendo cuadrados nítidos.",
   "Este ajuste vale para todo el proyecto: déjalo sin marcar si tus imágenes están dibujadas en alta definición."]]]],
  ["h2", "¿Cómo pinto hierba y flores con el dedo?", "peindre-herbe"],
  ["bloc", [["ol", [
   "En una escena 2D, toca **{N:Ajouter}** → **{N:Outils}** → **{N:Pinceau de décor}**.",
   "**{N:Ajouter des images…}**: hierba, flores, piedrecitas. Toca una o varias (se mezclan).",
   "Un dedo = pintar, dos dedos = mover y hacer zoom. **{N:Gomme}** para borrar. Elige **{N:Devant}** o **{N:Derrière}** de los personajes.",
   "Toca **{N:Terminé}**: todo lo que has pintado se convierte en un solo objeto **{N:Décor peint}**. No bloquea nada, salvo si marcas **{N:Bloque les personnages}**."]]]],
  ["h2", "¿Cómo hago que un árbol se mueva con el viento?", "arbre-vent"],
  ["bloc", [["ol", [
   "Toca **{N:Ajouter}** → **{N:Outils}** → **{N:Animer un décor}** y elige la imagen del árbol (o una bandera, una llama…).",
   "Paso **{N:1 Squelette}**: **{N:Poser pour moi}** coloca cadenas de huesos. El 1.er punto se queda sujeto, la punta es la que más se mueve.",
   "Paso **{N:3 Animer}**: elige el movimiento (**{N:Balancer au vent}**, **{N:Drapeau, tissu}**, **{N:Flamme, bougie}**…).",
   "Paso **{N:4 Dans le jeu}**: marca **{N:Bouge dès le départ du jeu}** (si no, se queda quieto) y luego **{N:Poser dans la scène}**."]]]],
  ["h2", "¿Cómo hago un mapa de casillas?", "decor-tuiles"],
  ["bloc", [["ol", [
   "En una escena 2D, toca **{N:Ajouter}** → **{N:Décors}** → **{N:Décor en tuiles}**: se abre la ventana **{N:Configurer les tuiles}**.",
   "**{N:Changer d'image}**: elige la imagen llena de casillas. Revisa **{N:Taille d'une case}** (Yop2D a menudo la adivina) y el **{N:Taille de la carte (en cases)}**.",
   "**{N:Marquer les tuiles solides}**: toca las casillas que bloquean al jugador (suelo, paredes), se vuelven naranjas. Luego **{N:Valider}**.",
   "En el Inspector, toca **{N:Peindre}**: coloca las casillas con el dedo (**{N:Gomme}**, **{N:Rectangle}**, **{N:Remplir}**, **{N:Pipette}**)."]]]],
  ["h2", "¿Cómo importo un nivel hecho con Tiled?", "niveau-tiled"],
  ["bloc", [["ul", [
   "Mete el nivel (.tmx o .tmj) y sus imágenes de casillas en un **.zip**.",
   "En una escena 2D: **{N:Ajouter}** → **{N:Fichiers}** → **{N:Niveau Tiled}** y luego elige el zip.",
   "Cada capa de casillas se convierte en un **{N:Décor en tuiles}**. Las casillas con una propiedad \"solid\" o \"collision\" se vuelven sólidas. Las capas de objetos se convierten en zonas, con su tipo como tag."]]]],
  ["h2", "¿Cómo hago que un objeto se mueva por pasos (movimiento)?", "mouvement-etapes"],
  ["bloc", [["ol", [
   "Toca **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un mouvement}** y elige el **{N:Objet de la scène}** que quieres mover.",
   "Toca **{N:+ Étape}** y arrastra el objeto hasta donde debe estar en este paso. Ajusta **{N:Durée jusqu'à l'étape suivante}** y el **{N:Allure}** (también giro, tamaño, transparencia).",
   "**{N:Voir}** muestra el resultado; **{N:Boucle}** hace que vuelva a empezar. Toca **{N:Enregistrer}** y ponle un nombre.",
   "En el **{N:Blueprint}**: **{N:Jouer le mouvement (étapes)}** (objeto + nombre del movimiento). **{N:Arrêter le mouvement}** lo para donde está.",
   "Para una plataforma sencilla que va y viene: [Una plataforma que se mueve](guide:faire-plateforme-mobile)."]]]],
  ["h2", "¿Cómo hago un fondo que se desplaza más despacio (parallax)?", "fond-parallaxe"],
  ["bloc", [["ul", [
   "Necesitas una cámara que se mueva: [Una cámara que sigue al héroe](guide:faire-camera).",
   "Luego **{N:Au démarrage}** → **{N:Défilement du décor (profondeur)}**: elige el objeto del fondo (montañas, cielo) y escribe **0.5**. Se desplaza la mitad de rápido: parece que está lejos.",
   "**1** = normal; más pequeño = más lejos (**0** = pegado a la pantalla); más grande que 1 = delante, en primer plano.",
   "Pon un nodo por cada capa del fondo (por ejemplo 0.2 para el cielo, 0.5 para las montañas)."]]]],
  ["h2", "¿Cómo pongo una sombra debajo de un objeto?", "ombre-objet"],
  ["bloc", [["ul", [
   "Nodo **{N:Ombre sous l'objet}**: una sombra suave debajo del objeto, que lo sigue cuando se mueve. Ejemplo: **{N:Au démarrage}** → **{N:Ombre sous l'objet}** sobre el héroe.",
   "Ajustas su fuerza, su anchura y su altura. Para quitarla: el mismo nodo con **no**.",
   "Con un tag, todos los objetos del tag tienen su sombra a la vez."]]]],
  ["h2", "¿Cómo hago que una imagen se vea borrosa (fondo)?", "image-floue"],
  ["bloc", [["ul", [
   "Nodo **{N:Flou de l'objet}**: un desenfoque suave (de 3 a 6) en el decorado lejano da profundidad. **0** = nítido otra vez. Con un tag, todo el grupo se vuelve borroso.",
   "Para un desenfoque que esté siempre, dentro de la propia imagen: **{N:Retoucher une image}** → **{N:Contour, ombre, flou…}** → **{N:Flou}**."]]]],
  ["tip", "Para un héroe que anda, salta y se para con la animación correcta: [Una animación que sigue el movimiento](guide:faire-animations)."]
 ]
}
