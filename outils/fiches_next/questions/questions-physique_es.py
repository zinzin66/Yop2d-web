T = {
 "titre_page": "Preguntas sobre la física (objetos que caen, ruedan, se rompen) | Yop2D Next",
 "description": "Cuerda, cadena, puerta que gira, coche, muñeco, lanzar en curva, explosión, dibujos que caen, gravedad, material, peso, rebote: respuestas de Yop2D Next.",
 "h1": "Preguntas sobre la física",
 "carte": ["Física", "Cuerda, puerta, coche, lanzar, explosión, gravedad, material…"],
 "blocs": [
  ["p", "Respuestas cortas a las preguntas sobre la **física realista** en Yop2D Next: objetos que caen, ruedan, rebotan y se sujetan entre ellos. Los nombres en **negrita** son los que ves en la pantalla."],
  ["tip", "Casi todo aquí necesita el comportamiento **{N:Physique réaliste}** (botón **{N:⚙ Comportement de l'objet}** del Inspector). Para elegir el buen comportamiento: [¿Qué comportamiento elijo?](guide:faire-choisir-comportement)."],
  ["h2", "¿Cómo hago una cuerda o una cadena?", "corde-chaine"],
  ["bloc", [["ol", [
   "El objeto que cuelga (un farol, una caja): **{N:Physique réaliste}**, tipo **{N:Normal (tombe, est poussé)}**. El gancho: un objeto pequeño arriba; puede quedarse sin física, no se moverá.",
   "**{N:Au démarrage}** → **{N:Relier deux objets}**: Objeto A = el farol, **{N:Objet B}** = el gancho, **{N:Sorte de liaison}** «Cuerda», y «Mostrar la cuerda» en Sí para verla.",
   "«El dedo puede cortarla» en Sí: el jugador corta la cuerda pasando el dedo por encima, y se lanza el evento **{N:Quand une corde est coupée}**. Para cortarla con un nodo: **{N:Couper une liaison}**.",
   "Una cadena que se dobla: varios eslabones con **{N:Physique réaliste}**, cada uno unido al anterior con una unión «Bisagra».",
   "En 3D: **{N:Attacher deux objets (3D)}**, con **{N:Rotule (pendule, chaîne)}**."]]]],
  ["h2", "¿Cómo hago una puerta que gira o un puente levadizo?", "porte-pont-levis"],
  ["bloc", [["ol", [
   "La puerta (o la tabla del puente): **{N:Physique réaliste}**, tipo **{N:Normal (tombe, est poussé)}**.",
   "**{N:Au démarrage}** → **{N:Relier deux objets}**: Objeto A = la puerta, **{N:Objet B}** vacío (cuelga del decorado), **{N:Sorte de liaison}** «Bisagra», punto del objeto A **Izquierda** (el lado de la bisagra; **Abajo** para un puente levadizo). Ponle un nombre a la unión, por ejemplo **puente**.",
   "Límite inferior y Límite superior, en grados: cuánto puede girar (por ejemplo 0 y 90, un cuarto de vuelta).",
   "Para subir el puente: **{N:Régler une liaison}** (unión **puente**, Motor: velocidad **45**; **0** para pararlo). Una puerta vista desde arriba no debe caer: **{N:Gravité de cet objet}** = **{N:Aucune (flotte)}**.",
   "En 3D: **{N:Attacher deux objets (3D)}**, con **{N:Charnière verticale (porte)}** o **{N:Charnière couchée (pont-levis, balançoire)}**. El objeto necesita el comportamiento **{N:Objet physique (tombe, roule, rebondit)}**."]]]],
  ["h2", "¿Cómo hago un coche o un muñeco de trapo?", "voiture-pantin"],
  ["bloc", [["ol", [
   "Toca **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un corps}** y ponle un nombre (por ejemplo **coche**).",
   "Añade las piezas con el botón **＋** (una imagen o una forma) y colócalas como en un dibujo: la carrocería y dos ruedas, o la cabeza, el pecho, los brazos y las piernas de un muñeco.",
   "Elige **{N:Relier}**, toca dos piezas y luego ajusta el **{N:Sorte de liaison}** a la derecha. Coche: **{N:Roue}**, con **{N:Moteur}** y su **{N:Vitesse du moteur}**. Muñeco: una **{N:Charnière}** en cada codo y cada rodilla.",
   "Toca **{N:Essayer}** para verlo caer y rodar, y luego **{N:Poser dans la scène}**. Durante el juego, el nodo **{N:Poser un corps (pantin, voiture…)}** coloca otro.",
   "Para encender o apagar el motor en el juego: **{N:Régler une liaison}**, con el nombre escrito en la línea **{N:Nom pour les nœuds :}**. ¿El jugador construye el vehículo? Nodo **{N:Assembler les pièces}**."]]]],
  ["h2", "¿Cómo lanzo un objeto en curva (como en Angry Birds)?", "lancer-en-cloche"],
  ["bloc", [["ol", [
   "El pájaro y las cajas: **{N:Physique réaliste}**, tipo **{N:Normal (tombe, est poussé)}**. El suelo: **{N:Sol / mur}**.",
   "Un botón **Lanzar** (**{N:Bouton avec texte}**): **{N:Au clic sur un objet}** (**Lanzar**) → **{N:Lancer (angle et vitesse)}** (Objeto **bird**, Ángulo **-45**, Velocidad inicial **1500**).",
   "La gravedad hace el resto: el pájaro vuela en curva y tira las cajas. Ángulo 0 = hacia la derecha, -90 = hacia arriba. Más velocidad = más lejos.",
   "Para que el jugador pueda mover objetos con el dedo: **{N:Doigt appuyé}** → **{N:Saisir avec le doigt (physique)}**.",
   "En 3D: **{N:Lancer en cloche (3D)}** hace que el objeto caiga justo sobre un objetivo."]]]],
  ["h2", "¿Cómo hago una explosión que empuja las cajas?", "explosion-caisses"],
  ["bloc", [["ul", [
   "Las cajas tienen el comportamiento **{N:Physique réaliste}**: solo estos objetos salen volando.",
   "**{N:Au clic sur un objet}** (**bomb**) → **{N:Explosion (souffle physique)}** (Objeto **bomb**, radio **400**, fuerza **1500**) → **{N:Effet de particules}** (modelo Explosión) → **{N:Détruire un objet}** (**bomb**).",
   "Cuanto más cerca del centro está una caja, más fuerte sale lanzada, y se pone a girar. El nodo no destruye nada: **{N:Détruire un objet}** es lo que hace desaparecer la bomba.",
   "En 3D: **{N:Souffle d'explosion (3D)}**. La explosión que se ve (partículas, temblor): [¿Cómo hacer una explosión?](guide:faire-explosion)."]]]],
  ["h2", "¿Cómo dibujo con el dedo una línea que se convierte en objeto?", "dessin-objet"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Dessiner au doigt}** (Tinta **2500**). Cuando el dedo se levanta, la línea se convierte en un objeto físico de verdad que cae y rueda.",
   "El ajuste «El dibujo…» en «Se queda en su sitio (fijo)»: la línea se convierte en un puente o una pared que no se mueve.",
   "Cuando una línea está terminada: evento **{N:Quand un dessin est terminé}**, Objeto «# dessin» (el tag de los dibujos). El dibujo es el objeto implicado. Si «# dessin» todavía no está en la lista, toca **＋ {N:Écrire un tag…}** (la última línea) y escribe **dessin**.",
   "La tinta que queda (en %) está en la variable **encre**: **{N:À chaque image}** → **{N:Modifier un texte}** `=encre`. Para guardar el lápiz: **{N:Dessiner au doigt}** con «Dejar de dibujar»."]]]],
  ["h2", "¿Cómo ajusto la gravedad de todo el nivel (en la Luna)?", "gravite-niveau"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Régler le monde physique}**: Gravedad hacia abajo **20** % para la Luna (100 = normal, 0 = el espacio, negativo = todo cae hacia arriba). Una gravedad hacia la derecha hace un viento que sopla todo el tiempo.",
   "Vale para los objetos con **{N:Physique réaliste}**, y también para los héroes y los objetos que caen de **{N:⚙ Comportement de l'objet}** (**{N:Tombe et rebondit}**, **{N:Personnage de plateforme}**…), que además guardan su propio ajuste **{N:Gravité}** (**{N:Légère}**…). El viento (gravedad hacia la derecha) y la precisión solo cuentan para **{N:Physique réaliste}**.",
   "Un solo objeto que flota (un globo): **{N:Gravité de cet objet}** = **{N:Aucune (flotte)}**, en los ajustes de **{N:Physique réaliste}**.",
   "En 3D: **{N:Gravité (3D)}** (30 % = en la Luna). Para que el héroe de plataformas salte más alto: [¿Cómo cambio la altura del salto?](guide:faire-hauteur-saut)."]]]],
  ["h2", "¿Para qué sirven Material, Peso, Rebote y Agarre?", "matiere-poids-rebond"],
  ["bloc", [["ul", [
   "Son los ajustes de **{N:Physique réaliste}**, en **{N:⚙ Comportement de l'objet}** → **{N:② SES RÉGLAGES}**.",
   "**{N:Matière}** lo ajusta todo de una vez: **{N:Bois}**, **{N:Pierre}**, **{N:Métal}** (muy pesado), **{N:Caoutchouc}** (rebota mucho), **{N:Ballon}** (ligero y saltarín), **{N:Glace}** (resbala), **{N:Plume}** (muy ligera, frenada por el aire).",
   "**{N:Poids}**: un objeto pesado empuja a los ligeros y casi no se deja empujar. **{N:Rebond}**: de nada en absoluto a mucho (una pelota).",
   "**{N:Accroche au sol}**: **{N:Glisse}** = como sobre hielo (un disco de hockey); **{N:Accroche}** = se para rápido (un neumático). **{N:Freinage de l'air}** frena el objeto en el aire.",
   "Para cambiarlos durante el juego: nodo **{N:Régler un objet physique}** (en 3D: **{N:Régler un objet physique (3D)}**)."]]]],
  ["h2", "¿Para qué sirve «Objeto muy rápido (nunca atraviesa una pared fina)»?", "objet-tres-rapide"],
  ["bloc", [["ul", [
   "Un objeto muy rápido (una bala, una flecha) puede saltarse una pared fina entre dos fotogramas del juego: la atraviesa.",
   "Marca **{N:Objet très rapide (ne traverse jamais un mur fin)}** en los ajustes de **{N:Physique réaliste}**: Yop2D comprueba todo el trayecto, y la pared lo para.",
   "Márcalo solo para los objetos rápidos: le da un poco más de trabajo al móvil. La casilla solo existe para el tipo **{N:Normal (tombe, est poussé)}**.",
   "Para todos los objetos a la vez: **{N:Régler le monde physique}**, Precisión «Alta»."]]]],
  ["tip", "¿No se mueve nada? Mira el tipo: **{N:Fixe (sol, mur, support)}** no se mueve nunca, **{N:Normal (tombe, est poussé)}** cae y se puede empujar. Mira también [Mi juego no funciona](guide:depannage)."]
 ]
}
