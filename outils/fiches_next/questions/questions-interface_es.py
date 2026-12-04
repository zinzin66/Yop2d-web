T = {
 "titre_page": "Preguntas sobre el editor de Yop2D Next | Yop2D Next",
 "description": "Crear un juego 2D o 3D, el Inspector, las escenas, los archivos, la vista, deshacer, el Registro: el editor de Yop2D Next explicado pregunta a pregunta.",
 "h1": "Preguntas sobre el editor de Yop2D Next",
 "carte": ["Preguntas sobre el editor", "Escenas, Inspector, vista, deshacer, Registro…"],
 "blocs": [
  ["p", "¿Cómo funciona la pantalla donde construyes tu juego? Aquí tienes las preguntas más frecuentes, cada una con una respuesta corta. Los nombres en **negrita** son los que ves en la pantalla."],
  ["tip", "¿Una palabra que no entiendes? Mira [Las palabras de Yop2D](guide:glossaire). ¿Buscas un botón? Mira [¿Dónde está…?](guide:ou-trouver)."],

  ["h2", "¿Cómo creo un juego nuevo (2D o 3D)?", "nouveau-jeu"],
  ["bloc", [["ol", [
    "En la pantalla de inicio, toca **{N:Nouveau jeu}** (o **{N:Mes projets}** → **{N:Nouveau jeu}**).",
    "Escribe el nombre de tu juego y luego **{N:Créer}**. El editor se abre con una primera escena **2D** vacía.",
    "Para un juego **3D**: en el panel **{N:RESSOURCES}** (a la izquierda), parte **{N:SCÈNES}**, toca **+** → **{N:Scène 3D}**, dale un nombre y luego **{N:Créer}**.",
    "Toca esa escena 3D (ya abierta) → **{N:Scène de départ du jeu}**. Después puedes borrar la primera escena 2D.",
    "Un mismo juego puede mezclar escenas 2D y escenas 3D."]]]],

  ["h2", "¿Para qué sirve el Inspector?", "inspecteur"],
  ["bloc", [["ul", [
    "Es el panel **{N:INSPECTEUR}**, a la derecha. Toca un objeto de la escena: el Inspector muestra **sus ajustes**.",
    "Arriba, su nombre (tócalo para cambiar el nombre del objeto). Luego **{N:⚙ Comportement de l'objet}** (cómo se mueve), **{N:Position et taille}**, **{N:Devant / derrière (Z)}**, **{N:Pour les nœuds (tag, parent)}**, **{N:Réglages de l'objet}** (imagen, color, texto…).",
    "En una escena 3D, el botón ⚙ **{N:Scène}** arriba del Inspector abre los **{N:Réglages de la scène 3D…}**.",
    "¿El panel está cerrado? Toca la flecha arriba a la derecha de la pantalla. En un teléfono pequeño, solo se abre un panel a la vez."]]]],

  ["h2", "¿Para qué sirve la lista de objetos de la escena?", "liste-objets"],
  ["bloc", [["ul", [
    "En el panel **{N:RESSOURCES}** (a la izquierda), la parte « OBJETOS DE » con el nombre de tu escena muestra **todos los objetos** de la escena, incluso los que están escondidos detrás de otros. El que está más delante aparece arriba.",
    "Toca un nombre para **elegir** el objeto: sus ajustes se abren en el Inspector. A partir de 6 objetos, **{N:Filtrer les objets}** encuentra un objeto por su nombre.",
    "A la derecha de cada objeto: el **ojo** (**{N:Visible en jeu}**) y el **candado** (**{N:Verrouillé (ne bouge pas au doigt)}**).",
    "**Mantén pulsado** un objeto y arrástralo sobre otro: se convierte en su **hijo** (lo sigue a todas partes). Si lo sueltas en un espacio vacío: ya no tiene padre.",
    "El **+** de la barra del título abre la ventana **{N:Ajouter}** para añadir uno."]]]],

  ["h2", "¿Cómo añado, cambio el nombre, copio o borro una escena?", "scenes"],
  ["bloc", [["ul", [
    "Panel **{N:RESSOURCES}** (a la izquierda), parte **{N:SCÈNES}**.",
    "**Añadir**: el **+** de la barra del título → **{N:Scène 2D}** o **{N:Scène 3D}** → un nombre → **{N:Créer}**.",
    "**Abrir** otra escena: toca su nombre.",
    "Toca la escena que **ya está abierta** para ver su menú: **{N:Renommer la scène}**, **{N:Dupliquer la scène}**, **{N:Scène de départ du jeu}**, **{N:Supprimer la scène}**. Los nodos que nombran la escena siguen su nuevo nombre.",
    "Cuidado: borrar una escena también borra sus objetos, y **{N:Annuler|geste}** no la recupera. Para pasar de una escena a otra durante el juego: [Cambiar de escena](guide:faire-changer-scene)."]]]],

  ["h2", "¿Cómo elijo la escena donde empieza el juego?", "scene-depart"],
  ["bloc", [["ul", [
    "Abre la escena que quieras y luego tócala otra vez en la parte **{N:SCÈNES}** → **{N:Scène de départ du jeu}**. Sube al principio de la lista, con una ★.",
    "El juego terminado (APK, juego web) empieza con esta escena.",
    "**{N:Jouer}**, en el editor, lanza la escena **abierta**, para que la pruebes enseguida."]]]],

  ["h2", "¿Para qué sirve la parte « ARCHIVOS »?", "fichiers"],
  ["bloc", [["ul", [
    "Abajo del todo del panel **{N:RESSOURCES}**: **todo lo que contiene tu proyecto** (imágenes, sonidos, fuentes, animaciones, vídeos, movimientos, títulos, textos…), ordenado por tipo, con **{N:Chercher un fichier…}**.",
    "**{N:Importer (tout)}** añade tus propios archivos y los ordena solo. **+ {N:Dossier}** crea una carpeta para imágenes o sonidos.",
    "Toca una imagen: **{N:Poser dans la scène}**, **{N:Retoucher}**, **{N:Renommer}**, **{N:Remplacer}**, **{N:Découper en animations}**, **{N:Supprimer}**. Toca un sonido para escucharlo.",
    "**Mantén pulsado** un archivo: **{N:Renommer}**, **{N:Supprimer}**, y para una imagen, un sonido o una fuente **{N:Déplacer vers…}** (a una carpeta). Los objetos y nodos que lo usan lo siguen."]]]],

  ["h2", "¿Cómo hago zoom y me muevo por la escena?", "zoom-deplacer"],
  ["bloc", [["ul", [
    "**En 2D**: arrastra un dedo sobre un espacio vacío para mover la vista; separa o junta **dos dedos** para hacer zoom.",
    "**En 3D**: un dedo sobre un espacio vacío **gira alrededor** de la escena; **dos dedos** hacen zoom y mueven la vista.",
    "¿Te has perdido? **{N:Vue}** → **{N:Recentrer sur l'écran du jeu}** (en 3D: **{N:Recentrer sur les objets}**). **{N:Vue}** también tiene **{N:Zoom +}** y **{N:Zoom −}**.",
    "En el **{N:Blueprint}**: también con dos dedos, y el botón **{N:Tout voir}** muestra todos los nodos."]]]],

  ["h2", "¿Para qué sirve el botón « Vista »?", "bouton-vue"],
  ["bloc", [["ul", [
    "Ajusta lo que **tú** ves en el editor (no el juego): **{N:Grille aimantée}**, **{N:Recentrer sur l'écran du jeu}**, **{N:Zoom +}**, **{N:Zoom −}**.",
    "En 3D: **{N:Recentrer sur les objets}**, **{N:Utiliser cette vue pour le jeu}** (el juego empieza con esta vista, si no hay un héroe al que siga la cámara) y **{N:Réglages de la scène 3D…}** (sol, cielo, niebla, calidad…).",
    "En 2D, las líneas de puntos muestran la pantalla del juego: lo que verá el jugador."]]]],

  ["h2", "¿Para qué sirve « Cuadrícula magnética »?", "grille-aimantee"],
  ["bloc", [["ul", [
    "**{N:Vue}** → **{N:Grille aimantée}**: aparece una cuadrícula y, cuando arrastras un objeto, se **pega** a sus líneas. Muy útil para alinear plataformas o muros.",
    "El espacio entre las líneas se ajusta en **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Taille de la grille}** (de 10 a 200).",
    "Toca **{N:Grille aimantée}** otra vez para quitarla."]]]],

  ["h2", "¿Cómo deshago un error?", "annuler"],
  ["bloc", [["ul", [
    "El botón **{N:Annuler|geste}** arriba del editor; **{N:Refaire}** vuelve a poner lo que acabas de deshacer. El **{N:Blueprint}** también tiene sus propios botones **{N:Annuler|geste}** y **{N:Refaire}**.",
    "Yop2D recuerda los **últimos 60 cambios**, mientras te quedes en la misma escena. Si cambias de escena o vas al **{N:Blueprint}**, la lista empieza otra vez desde cero.",
    "**{N:Annuler|geste}** no recupera una escena borrada."]]]],

  ["h2", "¿Cómo pongo una nota adhesiva en mi escena?", "post-it"],
  ["bloc", [["ul", [
    "En una escena 2D: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Note}**. Escribe tu texto en el Inspector (**{N:Texte}**).",
    "La nota **solo se ve en el editor**: el jugador nunca la ve. Genial para dejarte un recordatorio (« poner una puerta aquí »).",
    "En el **{N:Blueprint}**, el botón **{N:Post-it}** pone una nota entre los nodos, y **{N:Cadre}** dibuja un marco alrededor de un grupo de nodos."]]]],

  ["h2", "¿Para qué sirve « Revisar mi juego »?", "verifier-mon-jeu"],
  ["bloc", [["ul", [
    "**{N:Menu}** → **{N:Vérifier mon jeu}** (o el botón **{N:Vérifier}** del **{N:Blueprint}**): Yop2D lee todo tu juego, sin cambiar nada, y busca los errores más comunes.",
    "**{N:À CORRIGER}**: lo que impide que un nodo funcione (ningún objeto elegido, una variable que no existe, un nodo sin conectar, un archivo que falta…).",
    "**{N:CONSEILS}**: lo que suele faltar (una zona que nunca se usa, sin música…).",
    "**{N:Voir le nœud}** o **{N:Voir l'objet}** te lleva directo al problema. Mira también [Mi juego no funciona](guide:depannage)."]]]],

  ["h2", "¿Para qué sirve el « Registro »?", "journal"],
  ["bloc", [["ul", [
    "Anota, con la hora, los **mensajes de tu juego** y los **problemas de los nodos** durante **{N:Jouer}**: para entender lo que no funciona.",
    "Para abrirlo: el botón **{N:Journal}** arriba a la derecha durante el juego, o **{N:Menu}** → **{N:Journal}**.",
    "El nodo **{N:Noter dans le journal (pour déboguer)}** escribe en él lo que quieras (por ejemplo el valor de la puntuación): así ves si una parte de tus nodos se ha ejecutado de verdad.",
    "**{N:Copier}** lo copia todo (para enseñarlo en Discord o a una IA); **{N:Effacer}** vacía el registro. El jugador de tu juego nunca lo ve."]]]],

  ["h2", "¿Para qué sirve « Preguntar a una IA »?", "demander-ia"],
  ["bloc", [["ol", [
    "**{N:Menu}** → **{N:Demander à une IA}** (o, en el **{N:Blueprint}**, **{N:Aide}** → **{N:Demander à une IA}**).",
    "Elige tu IA (ChatGPT, Gemini, Claude…).",
    "Toca **{N:Message pour l'IA}**: Yop2D copia un mensaje que le explica Yop2D a la IA. Desde el Blueprint, **{N:Mes nœuds}** copia también tus nodos.",
    "Pega el mensaje en la IA y luego escribe lo que quieres hacer y lo que pasa en su lugar.",
    "Yop2D no envía nada solo: eres tú quien pega el texto."]]]],

  ["tip", "¿No encuentras tu pregunta? Mira [¿Dónde está…?](guide:ou-trouver), [¿Qué diferencia hay entre…?](guide:differences) y [Mi juego no funciona](guide:depannage)."]
 ]
}
