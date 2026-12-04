T = {
 "titre_page": "Preguntas sobre enemigos y combates | Yop2D Next",
 "description": "Perder una vida, saltar sobre un enemigo, enemigos que disparan, huyen o siguen un camino, misiles teledirigidos, jefe, lucha, tower defense: respuestas de Yop2D Next.",
 "h1": "Preguntas sobre enemigos y combates",
 "carte": ["Enemigos y combates", "Perder una vida, enemigos que disparan, un jefe, lucha, tower defense…"],
 "blocs": [
  ["p", "Respuestas cortas a las preguntas sobre **enemigos**, **disparos** y **combates** en Yop2D Next. Los nombres en **negrita** son los que ves en la pantalla."],
  ["tip", "¿Una palabra que no entiendes? Mira [Las palabras de Yop2D](guide:glossaire)."],
  ["h2", "¿Cómo pierdo una vida cuando un enemigo toca al héroe?", "perdre-vie-ennemi"],
  ["bloc", [["ul", [
   "Crea una variable del juego **vidas** (botón **{N:Nouvelle variable}**, valor inicial 3) y pon el tag **enemy** a tus enemigos (línea **{N:Tag (famille d'objets)}** del Inspector).",
   "Nodos: **{N:Quand un objet touche un tag}** (Objeto **hero**, Tag **enemy**) → **{N:Ajouter à une variable}** (**vidas**, **-1**) → **{N:Clignoter}** (Objeto **hero**, Duración **1500**).",
   "Este evento solo se lanza una vez por contacto: el héroe pierde una vida, no todas, aunque se quede pegado al enemigo.",
   "En 3D, un enemigo que persigue al héroe ataca solo cuando está cerca: usa el evento **{N:Quand un ennemi attaque}**.",
   "La receta completa, con el texto de las vidas y el final del juego: [¿Cómo tener 3 vidas?](guide:faire-vies)."]]]],
  ["h2", "¿Cómo mato a un enemigo saltándole encima?", "sauter-sur-ennemi"],
  ["bloc", [["ol", [
   "El héroe tiene el comportamiento **{N:Personnage de plateforme}**. El enemigo tiene el tag **enemy** (por ejemplo un enemigo **{N:Patrouille (va-et-vient)}**).",
   "**{N:Quand un objet touche un tag}**: Objeto **hero**, Tag **enemy**, **{N:Côté touché}** = «La parte de abajo del objeto (apoyado en algo)». El evento solo se lanza cuando la parte de abajo del héroe toca al enemigo.",
   "Luego: **{N:Détruire un objet}** (Objeto = **{N:L'objet impliqué (l'objet touché)}**, el enemigo aplastado) → **{N:Impulsion (saut)}** (Objeto **hero**, Fuerza **-12**): el héroe rebota.",
   "Para perder una vida cuando el enemigo te toca de lado: dos **{N:Quand un objet touche un tag}** más, uno en el lado izquierdo y otro en el lado derecho. No «En cualquier sitio»: si no, saltarle en la cabeza también te quitaría una vida."]]]],
  ["h2", "¿Cómo hago que un enemigo dispare solo?", "ennemi-qui-tire"],
  ["bloc", [["ol", [
   "El modelo del disparo: un objeto pequeño llamado **enemy_shot**, con el tag **enemy_shot**. Ponlo fuera de la pantalla y desmarca **{N:Visible en jeu}**: Yop2D hace una copia para cada disparo.",
   "**{N:Au démarrage}** → **{N:Répéter}** (cada **2** segundos, número de veces **0** = sin fin).",
   "Salida «Cada vez» → **{N:Tirer un objet}**: Objeto A **enemy**, **{N:Objet B}** **hero**, Nombre del modelo **enemy_shot**, **{N:Direction}** «Hacia un objeto (elegido en Objeto B)». El disparo vuela hacia el héroe.",
   "Cuando el disparo toca al héroe: **{N:Quand un objet touche un tag}** (**hero**, **enemy_shot**) → **{N:Détruire un objet}** (el objeto implicado: el disparo) → **{N:Ajouter à une variable}** (**vidas**, **-1**).",
   "¿Varios enemigos? En **{N:Tirer un objet}**, elige Objeto A «# enemy»: todos los objetos con este tag disparan. Más detalles: [¿Cómo disparar un proyectil?](guide:faire-tirer)."]]]],
  ["h2", "¿Cómo hago un enemigo que huye?", "ennemi-qui-fuit"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Fuir un objet}**: Objeto A = el que huye (una gallina), **{N:Objet B}** = el héroe, Velocidad **3**.",
   "Se aleja solo del héroe, sin parar, y se detiene contra las paredes.",
   "Para que no salga de la pantalla: **{N:Garder dans l'écran}**. Para pararlo (lo han atrapado): **{N:Arrêter l'objet}**.",
   "Lo contrario, un enemigo que corre detrás de ti: **{N:Poursuivre un objet}** (mira [Un enemigo que persigue al héroe](guide:faire-poursuite))."]]]],
  ["h2", "¿Cómo hago un enemigo que encuentra su camino en un laberinto?", "ennemi-labyrinthe"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Aller vers un objet (chemin)}**: Objeto A = el fantasma, **{N:Objet B}** = el héroe. Basta con una vez: el camino se vuelve a calcular cuando el héroe se mueve.",
   "Encuentra solo el camino más corto, casilla por casilla, y rodea las paredes: los objetos **{N:Sol / mur}** y las **{N:Tuiles solides}** de un decorado de baldosas.",
   "La salida «Llegado» se lanza cuando toca al héroe. Diagonales = sí: también se mueve en diagonal. Para pararlo: **{N:Arrêter le chemin}**.",
   "Para ir a un sitio exacto (no hacia un objeto): **{N:Aller à un point (chemin)}**."]]]],
  ["h2", "¿Cómo hago que un enemigo siga un camino?", "ennemi-suit-chemin"],
  ["bloc", [["ol", [
   "Toca **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un parcours}**. Pon un **{N:Nom du parcours}** (por ejemplo **road**).",
   "Con **{N:Poser des points}**, toca la escena punto por punto, del principio al final. ▶ **{N:Voir passer}** muestra el recorrido. Un punto con varias salidas es un cruce.",
   "En el Blueprint: **{N:Au démarrage}** → **{N:Suivre le parcours}** (Objeto = el enemigo, recorrido **road**, velocidad **150**). Se coloca al principio y luego va de punto en punto.",
   "La salida «Llegó al final» se lanza al final del recorrido. Para pararlo antes: **{N:Arrêter le parcours}**. En 3D: **{N:Suivre un parcours (3D)}**.",
   "¿Te basta un simple ir y venir? Mira [Un enemigo que va y viene](guide:faire-patrouille)."]]]],
  ["h2", "¿Cómo hago un misil que sigue a su objetivo?", "missile-guide"],
  ["bloc", [["ul", [
   "El modelo: un objeto escondido llamado **missile**, fuera de la pantalla, con la imagen mirando a la **derecha**. Ponle el tag **missile**.",
   "**{N:Lancer un missile guidé (courbe)}**: Objeto A = el que dispara, **{N:Objet B}** = el objetivo, Nombre del modelo **missile**. El misil sale recto y luego gira poco a poco hacia el objetivo: una curva de verdad.",
   "Giro pequeño (2) = curva amplia; giro grande (8) = gira de golpe. Al final de su tiempo de vida, si no ha tocado nada, explota solo.",
   "El misil no hace nada cuando toca: añade **{N:Quand un objet touche un tag}** (el objetivo, tag **missile**) → **{N:Détruire un objet}** (el objeto implicado) → perder una vida."]]]],
  ["h2", "¿Cómo hago un jefe con una barra de vida?", "boss-barre-vie"],
  ["bloc", [["ol", [
   "El jefe se llama **boss**. La barra: **{N:Ajouter}** → **{N:Interface (HUD)}** → **{N:Barre de progression}**, llamada **boss_bar**, con **{N:Valeur maxi}** 20 y **{N:Valeur de départ}** 20.",
   "**{N:Au démarrage}** → **{N:Donner de la vie à l'objet}** (Objeto **boss**, Puntos de vida **20**).",
   "**{N:Quand un objet touche un tag}** (Objeto **boss**, Tag **bullet**) → **{N:Détruire un objet}** (el objeto implicado: la bala) → **{N:Infliger des dégâts}** (Objeto **boss**, Daño **1**).",
   "Salida «Sigue vivo» → **{N:Définir la progression}** (Objeto **boss_bar**, Nuevo progreso `=boss.vie`). Salida «Sin vida»: el jefe desaparece → **{N:Changer de scène}** a tu pantalla de victoria.",
   "En 3D es más corto: en el Inspector del jefe, parte **{N:Vie}**, ajusta **{N:Points de vie (0 = aucun)}** y **{N:Au-dessus de lui (pendant le jeu)}** = **{N:Barre de vie}**. Luego **{N:Enlever des points de vie}** y el evento **{N:Quand un objet n'a plus de vie}**."]]]],
  ["h2", "¿Cómo disparo hacia el sitio que toco en la pantalla?", "tirer-vers-doigt"],
  ["bloc", [["ul", [
   "**{N:Fin de clic}** → **{N:Tirer un objet}**: Objeto A **hero**, Nombre del modelo **bullet**, **{N:Direction}** «Hacia el dedo (donde se toca la pantalla)».",
   "La bala sale del héroe hacia el último sitio tocado. Un dedo sobre un joystick no cuenta: puedes moverte y apuntar a la vez.",
   "También funciona en 3D: el disparo vuela en horizontal, hacia el sitio tocado en el suelo.",
   "El modelo de la bala, la velocidad, las otras direcciones: [¿Cómo disparar un proyectil?](guide:faire-tirer)."]]]],
  ["h2", "¿Cómo hago un juego de lucha (golpes, zonas de golpe)?", "jeu-de-combat"],
  ["bloc", [["ol", [
   "El rival tiene el tag **enemy**. **{N:Au démarrage}** → **{N:Donner de la vie à l'objet}** (Objeto **opponent**, Puntos de vida **100**).",
   "Un botón **Puñetazo** (**{N:Bouton avec texte}**): **{N:Au clic sur un objet}** (**Puñetazo**) → **{N:Jouer l'animation}** (el héroe, su animación de ataque) → **{N:Zone de coup (combat)}** (Objeto **hero**).",
   "Ajustes de la zona: A quién golpea **enemy**, Daño **0** (el nodo siguiente quita la vida). Pon «Mostrar la zona en el juego» en Sí para ver su tamaño y ajustarla. La zona aparece delante del héroe, solo durante el golpe.",
   "Salida «Tocado» → **{N:Infliger des dégâts}** (Objeto = el objeto implicado, el rival tocado; Daño **10**). «Sigue vivo» → **{N:Arrêt sur image (impact)}** y **{N:Jouer un son}**. «Sin vida» → el KO: **{N:Changer de scène}**, por ejemplo.",
   "¿El rival devuelve los golpes? Lo mismo en él, lanzado por un **{N:Répéter}**, con A quién golpea = el tag del héroe (y vida dada al héroe)."]]]],
  ["h2", "¿Cómo hago un juego de tower defense?", "tower-defense"],
  ["bloc", [["ol", [
   "El recorrido de los enemigos: **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un parcours}**, llamado **road** (mira «seguir un camino» más arriba).",
   "Dos modelos fuera de la pantalla, con **{N:Visible en jeu}** desmarcado: **enemy** (tag **enemy**) y **bullet** (tag **bullet**).",
   "Las oleadas: **{N:Au démarrage}** → **{N:Répéter}** (cada 2 s) → **{N:Faire apparaître une copie sur un objet}** (Objeto A y **{N:Objet B}** = **enemy**) → **{N:Suivre le parcours}** (el objeto implicado = la copia, **road**). Salida «Llegó al final» → **{N:Ajouter à une variable}** (**vidas**, **-1**) → **{N:Détruire un objet}** (el objeto implicado).",
   "Una torre: **{N:Au démarrage}** → **{N:Répéter}** (cada 1 s) → **{N:Choisir une cible}** (Objeto **tower**, tag **enemy**, el más cercano, alcance en píxeles **300**) → «Objetivo encontrado» → **{N:Tirer un objet}** (Objeto A **tower**, **{N:Objet B}** = el objeto implicado, modelo **bullet**, dirección «Hacia un objeto»). La torre nunca apunta a un objeto oculto: el modelo **enemy** fuera de la pantalla no es un objetivo.",
   "La bala acierta: **{N:Quand un objet touche un tag}** (Objeto «# enemy», Tag **bullet**) → **{N:Détruire un objet}** (el objeto implicado: la bala) → **{N:Détruire un objet}** (**{N:L'objet de l'événement}**: el enemigo)."]]]],
  ["tip", "Para enemigos que aparecen solos, mira [Enemigos que aparecen](guide:faire-apparitions); para la barra de vida del héroe, [Una barra de vida](guide:faire-barre-vie)."]
 ]
}
