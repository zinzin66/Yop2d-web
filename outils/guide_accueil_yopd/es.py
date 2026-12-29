"""Guide « L'écran d'accueil » (YopNext), en espagnol. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "La pantalla de inicio de YopNext"
MENU = "La pantalla de inicio"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "La primera pantalla de YopNext: encontrar tus proyectos, crear un juego, abrir un ejemplo, instalar un módulo y ajustar el idioma o el tamaño de los botones."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 254. Las capturas están en inglés."
PIED = "YopNext · La pantalla de inicio"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "Es la primera pantalla de YopNext. Arriba hay 3 pestañas: **{N:Mes projets}**, **{N:Exemples}** y **{N:Modules}**. A la izquierda eliges; a la derecha ves los detalles y los botones."),
 ('img', 'accueil_1.jpg', "La pestaña {N:Mes projets}: los proyectos a la izquierda, el proyecto elegido a la derecha"),

 ('h2', "{N:Mes projets}", 'projets'),
 ('p', "Toca un proyecto para elegirlo. Tócalo otra vez para abrirlo. A la derecha:"),
 ('ul', [
  "**{N:Ouvrir}**: modificar el proyecto. **{N:▶  Jouer}**: iniciar el juego enseguida.",
  "**{N:Renommer...}**: cambiar su nombre.",
  "**{N:Dupliquer}**: hacer una copia, práctico antes de un gran cambio.",
  "**{N:Copies...}**: YopNext guarda solo las 3 últimas versiones, una cada 10 minutos de trabajo. Toca **{N:Revenir à cette version}** para recuperar una versión antigua.",
  "**{N:Supprimer}**: YopNext pregunta primero si estás seguro.",
  "**{N:Importer (zip)...}**, arriba: añadir un proyecto de YopNext recibido en un archivo .zip.",
 ]),
 ('att', "Un proyecto eliminado desaparece **para siempre**, con sus copias."),

 ('h2', "{N:Nouveau projet}", 'nouveau'),
 ('ol', [
  "Toca **{N:+ Créer un projet...}**, arriba.",
  "Escribe el nombre de tu juego.",
  "Elige la primera escena: **2D**, **3D** o **{N:Novel}** (una historia con decisiones).",
  "Elige la pantalla, **{N:Paysage (couché)}** o **{N:Portrait (debout)}**, y toca **{N:Créer}**.",
 ]),
 ('img', 'accueil_2.jpg', "La ventana {N:Nouveau projet}"),
 ('tip', "¿Te equivocaste de pantalla? Se cambia más tarde, en el proyecto: **{N:Projet}** → **{N:Écran du jeu...}**"),

 ('h2', "{N:Exemples}", 'exemples'),
 ('p', "Juegos y demos ya hechos, para abrirlos y jugar o para ver cómo funcionan."),
 ('img', 'accueil_3.jpg', "La pestaña {N:Exemples}: a la derecha, el ejemplo elegido"),
 ('ol', [
  "Busca un ejemplo con los filtros o con **{N:Chercher}**.",
  "Tócalo para leer su descripción y luego toca **{N:Ouvrir}**. Se descarga si hace falta.",
  "Tu copia está ahora en **{N:Mes projets}**: puedes cambiarlo todo.",
 ]),
 ('tip', "Un ✓ marca los ejemplos que ya están en tu aparato. **{N:Ouvrir}** vuelve a abrir tu copia; **{N:Nouvelle copie}** empieza otra vez desde el ejemplo original."),

 ('h2', "{N:Modules}", 'modules'),
 ('p', "Más imágenes, sonidos e instrumentos para tus juegos. Solo instalas lo que te sirve, y YopNext sigue siendo ligero."),
 ('img', 'accueil_4.jpg', "La pestaña {N:Modules}: el tamaño está escrito debajo de cada nombre"),
 ('ol', [
  "Toca un módulo y luego **{N:Installer}**.",
  "En tu proyecto, ve a **{N:Outils}** → **{N:Assets...}** → **{N:Bibliothèque YopNext}**. Los instrumentos están en **{N:Outils}** → **{N:Musique...}**",
  "Toma lo que necesites: se copia en tu proyecto.",
 ]),
 ('tip', "Puedes eliminar un módulo para ganar espacio: tus proyectos conservan lo que ya usan."),

 ('h2', "{N:Réglages} ⚙", 'reglages'),
 ('p', "Toca la rueda dentada ⚙, arriba a la derecha."),
 ('img', 'reglages/{langue}.png', "La ventana {N:Réglages}"),
 ('ul', [
  "**{N:Langue}**: 13 idiomas para elegir. Lee [Elegir el idioma](guide:langue).",
  "**{N:Taille}**: **{N:Petite}**, **{N:Normale}**, **{N:Grande}** o **{N:Très grande}**, para ajustar el tamaño de los textos y los botones de YopNext. **{N:Petite}** deja más espacio para tu juego: está pensado para PC. Tus juegos no cambian.",
  "**{N:Statistiques anonymes}**: desmarca la casilla si no quieres enviarlas.",
  "**{N:Guides}** y **Discord**: leer las ayudas o hacer una pregunta.",
 ]),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**La lista de ejemplos está casi vacía**: hace falta Internet. Comprueba la conexión y toca ↻.",
  "**«{N:Mettez YopNext à jour}» aparece en rojo**: ese ejemplo pide una versión de YopNext más reciente que la tuya.",
  "**Los textos son demasiado pequeños**: toca ⚙ y elige **{N:Grande}** en **{N:Taille}**.",
  "**El proyecto se estropeó por un error**: elígelo y toca **{N:Copies...}**",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Para ajustar tu primera escena, lee [Los ajustes de la escena](guide:scene). Para mover a tu héroe, lee [El comportamiento de un objeto](guide:comportement)."),
]
