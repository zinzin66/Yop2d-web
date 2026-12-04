# Questions « physique » pour Yop2D Next (fiches K-2 à K-10 de PROPOSITION_FICHES.md ; K-1 est ailleurs). Voir CONSIGNES.md.
T = {}
T["fr"] = {
 "titre_page": "Questions sur la physique (objets qui tombent, roulent, se cassent) | Yop2D Next",
 "description": "Corde, chaîne, porte qui pivote, voiture, pantin, lancer en cloche, explosion, dessin qui tombe, gravité, matière, poids, rebond : réponses pour Yop2D Next.",
 "h1": "Questions sur la physique",
 "carte": ["Physique", "Corde, porte, voiture, lancer, explosion, gravité, matière…"],
 "blocs": [
  ["p", "Des réponses courtes aux questions sur la **physique réaliste** dans Yop2D Next : des objets qui tombent, roulent, rebondissent et se tiennent entre eux. Les noms en **gras** sont ceux que tu vois à l'écran."],
  ["tip", "Presque tout ici demande le comportement **{N:Physique réaliste}** (bouton **{N:⚙ Comportement de l'objet}** de l'Inspecteur). Pour choisir le bon comportement : [Quel comportement choisir ?](guide:faire-choisir-comportement)."],
  ["h2", "Comment faire une corde ou une chaîne ?", "corde-chaine"],
  ["bloc", [["ol", [
   "L'objet qui pend (une lanterne, une caisse) : **{N:Physique réaliste}**, type **{N:Normal (tombe, est poussé)}**. Le crochet : un petit objet en haut ; il peut rester sans physique, il ne bougera pas.",
   "**{N:Au démarrage}** → **{N:Relier deux objets}** : Objet A = la lanterne, **{N:Objet B}** = le crochet, **{N:Sorte de liaison}** « Corde », et « Montrer la corde » sur Oui pour la voir.",
   "« Le doigt peut la couper » sur Oui : le joueur tranche la corde en glissant le doigt dessus, et l'événement **{N:Quand une corde est coupée}** part. Pour la couper avec un nœud : **{N:Couper une liaison}**.",
   "Une chaîne qui plie : plusieurs maillons **{N:Physique réaliste}**, chacun relié au précédent par une liaison « Charnière ».",
   "En 3D : **{N:Attacher deux objets (3D)}**, avec **{N:Rotule (pendule, chaîne)}**."]]]],
  ["h2", "Comment faire une porte qui pivote ou un pont-levis ?", "porte-pont-levis"],
  ["bloc", [["ol", [
   "La porte (ou la planche du pont) : **{N:Physique réaliste}**, type **{N:Normal (tombe, est poussé)}**.",
   "**{N:Au démarrage}** → **{N:Relier deux objets}** : Objet A = la porte, **{N:Objet B}** laissé vide (elle est accrochée au décor), **{N:Sorte de liaison}** « Charnière », point de l'objet A **Gauche** (le côté des gonds ; **Bas** pour un pont-levis). Donne un nom à la liaison, par exemple **pont**.",
   "Limite basse et Limite haute, en degrés : jusqu'où elle peut tourner (par exemple 0 et 90, un quart de tour).",
   "Pour lever le pont : **{N:Régler une liaison}** (liaison **pont**, Moteur : vitesse **45** ; **0** pour l'arrêter). Une porte vue de dessus ne doit pas tomber : **{N:Gravité de cet objet}** = **{N:Aucune (flotte)}**.",
   "En 3D : **{N:Attacher deux objets (3D)}**, avec **{N:Charnière verticale (porte)}** ou **{N:Charnière couchée (pont-levis, balançoire)}**. L'objet doit avoir le comportement **{N:Objet physique (tombe, roule, rebondit)}**."]]]],
  ["h2", "Comment faire une voiture ou un pantin ?", "voiture-pantin"],
  ["bloc", [["ol", [
   "Touche **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un corps}**, et donne-lui un nom (par exemple **voiture**).",
   "Ajoute les pièces avec le bouton **＋** (une image ou une forme) et place-les comme sur un dessin : la caisse et deux roues, ou la tête, le corps, les bras et les jambes d'un pantin.",
   "Choisis **{N:Relier}**, touche deux pièces, puis règle la **{N:Sorte de liaison}** à droite. Voiture : **{N:Roue}**, avec **{N:Moteur}** et sa **{N:Vitesse du moteur}**. Pantin : une **{N:Charnière}** à chaque coude et à chaque genou.",
   "Touche **{N:Essayer}** pour le voir tomber et rouler, puis **{N:Poser dans la scène}**. Pendant le jeu, le nœud **{N:Poser un corps (pantin, voiture…)}** en pose un autre.",
   "Pour démarrer ou arrêter le moteur en jeu : **{N:Régler une liaison}**, avec le nom écrit à la ligne **{N:Nom pour les nœuds :}**. Le joueur construit lui-même son véhicule ? Nœud **{N:Assembler les pièces}**."]]]],
  ["h2", "Comment lancer un objet en cloche (comme Angry Birds) ?", "lancer-en-cloche"],
  ["bloc", [["ol", [
   "L'oiseau et les caisses : **{N:Physique réaliste}**, type **{N:Normal (tombe, est poussé)}**. Le sol : **{N:Sol / mur}**.",
   "Un bouton **Lancer** (**{N:Bouton avec texte}**) : **{N:Au clic sur un objet}** (**Lancer**) → **{N:Lancer (angle et vitesse)}** (Objet **oiseau**, Angle **-45**, Vitesse de départ **1500**).",
   "La gravité fait le reste : l'oiseau décrit une courbe et renverse les caisses. Angle 0 = vers la droite, -90 = vers le haut. Plus de vitesse = plus loin.",
   "Pour que le joueur déplace les objets au doigt : **{N:Doigt appuyé}** → **{N:Saisir avec le doigt (physique)}**.",
   "En 3D : **{N:Lancer en cloche (3D)}** fait retomber l'objet pile sur une cible."]]]],
  ["h2", "Comment faire une explosion qui pousse les caisses ?", "explosion-caisses"],
  ["bloc", [["ul", [
   "Les caisses ont le comportement **{N:Physique réaliste}** : seuls ces objets sont soufflés.",
   "**{N:Au clic sur un objet}** (**bombe**) → **{N:Explosion (souffle physique)}** (Objet **bombe**, rayon **400**, force **1500**) → **{N:Effet de particules}** (modèle Explosion) → **{N:Détruire un objet}** (**bombe**).",
   "Plus une caisse est près du centre, plus elle est projetée fort, et elle se met à tourner. Le nœud ne détruit rien : c'est **{N:Détruire un objet}** qui fait disparaître la bombe.",
   "En 3D : **{N:Souffle d'explosion (3D)}**. L'explosion qui se voit (particules, tremblement) : [Comment faire une explosion ?](guide:faire-explosion)."]]]],
  ["h2", "Comment dessiner au doigt un trait qui devient un objet ?", "dessin-objet"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Dessiner au doigt}** (Encre **2500**). Quand le doigt se lève, le trait devient un vrai objet physique qui tombe et roule.",
   "Réglage « Le dessin… » sur « Reste en place (fixe) » : le trait devient un pont ou un mur qui ne bouge pas.",
   "Quand un trait est fini : événement **{N:Quand un dessin est terminé}**, Objet « # dessin » (le tag des dessins). Le dessin est l'objet impliqué. Si « # dessin » n'est pas encore dans la liste, touche **＋ {N:Écrire un tag…}** (la dernière ligne) et écris **dessin**.",
   "L'encre qui reste (en %) est dans la variable **encre** : **{N:À chaque image}** → **{N:Modifier un texte}** `=encre`. Pour ranger le crayon : **{N:Dessiner au doigt}** avec « Arrêter de dessiner »."]]]],
  ["h2", "Comment régler la gravité de tout le niveau (sur la Lune) ?", "gravite-niveau"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Régler le monde physique}** : Gravité vers le bas **20** % pour la Lune (100 = normale, 0 = espace, négatif = tout tombe vers le haut). La gravité vers la droite fait un vent qui souffle tout le temps.",
   "Il vaut pour les objets **{N:Physique réaliste}**, et aussi pour les héros et les objets qui tombent de **{N:⚙ Comportement de l'objet}** (**{N:Tombe et rebondit}**, **{N:Personnage de plateforme}**…), qui gardent en plus leur propre réglage **{N:Gravité}** (**{N:Légère}**…). Le vent (gravité vers la droite) et la précision ne comptent que pour **{N:Physique réaliste}**.",
   "Un seul objet qui flotte (un ballon) : **{N:Gravité de cet objet}** = **{N:Aucune (flotte)}**, dans les réglages de **{N:Physique réaliste}**.",
   "En 3D : **{N:Gravité (3D)}** (30 % = sur la Lune). Pour que le héros de plateforme saute plus haut : [Comment changer la hauteur de saut ?](guide:faire-hauteur-saut)."]]]],
  ["h2", "À quoi servent Matière, Poids, Rebond et Accroche au sol ?", "matiere-poids-rebond"],
  ["bloc", [["ul", [
   "Ce sont les réglages de **{N:Physique réaliste}**, dans **{N:⚙ Comportement de l'objet}** → **{N:② SES RÉGLAGES}**.",
   "**{N:Matière}** règle tout d'un coup : **{N:Bois}**, **{N:Pierre}**, **{N:Métal}** (très lourd), **{N:Caoutchouc}** (rebondit beaucoup), **{N:Ballon}** (léger et rebondissant), **{N:Glace}** (glisse), **{N:Plume}** (très légère, freinée par l'air).",
   "**{N:Poids}** : un objet lourd pousse les légers et se laisse à peine pousser. **{N:Rebond}** : de rien du tout à beaucoup (une balle).",
   "**{N:Accroche au sol}** : **{N:Glisse}** = comme sur la glace (un palet) ; **{N:Accroche}** = il s'arrête vite (un pneu). **{N:Freinage de l'air}** ralentit l'objet en l'air.",
   "Pour les changer pendant le jeu : nœud **{N:Régler un objet physique}** (en 3D : **{N:Régler un objet physique (3D)}**)."]]]],
  ["h2", "À quoi sert « Objet très rapide (ne traverse jamais un mur fin) » ?", "objet-tres-rapide"],
  ["bloc", [["ul", [
   "Un objet très rapide (une balle, une flèche) peut sauter par-dessus un mur fin entre deux images du jeu : il passe à travers.",
   "Coche **{N:Objet très rapide (ne traverse jamais un mur fin)}** dans les réglages de **{N:Physique réaliste}** : Yop2D vérifie tout le trajet, et le mur l'arrête.",
   "Coche-le seulement pour les objets rapides : il demande un peu plus de travail au téléphone. La case n'existe que pour le type **{N:Normal (tombe, est poussé)}**.",
   "Pour tous les objets à la fois : **{N:Régler le monde physique}**, Précision « Haute »."]]]],
  ["tip", "Rien ne bouge ? Vérifie le type : **{N:Fixe (sol, mur, support)}** ne bouge jamais, **{N:Normal (tombe, est poussé)}** tombe et se fait pousser. Voir aussi [Mon jeu ne marche pas](guide:depannage)."]
 ]
}
T["en"] = {
 "titre_page": "Questions about physics (objects that fall, roll, break) | Yop2D Next",
 "description": "Rope, chain, swinging door, car, ragdoll, throwing in an arc, explosion, drawings that fall, gravity, material, weight, bounce: answers for Yop2D Next.",
 "h1": "Questions about physics",
 "carte": ["Physics", "Rope, door, car, throwing, explosion, gravity, material…"],
 "blocs": [
  ["p", "Short answers to questions about **realistic physics** in Yop2D Next: objects that fall, roll, bounce and hold on to each other. The names in **bold** are the ones you see on the screen."],
  ["tip", "Almost everything here needs the **{N:Physique réaliste}** behaviour (**{N:⚙ Comportement de l'objet}** button in the Inspector). To choose the right behaviour: [Which behaviour to choose?](guide:faire-choisir-comportement)."],
  ["h2", "How do I make a rope or a chain?", "corde-chaine"],
  ["bloc", [["ol", [
   "The hanging object (a lantern, a crate): **{N:Physique réaliste}**, type **{N:Normal (tombe, est poussé)}**. The hook: a small object at the top; it can stay without physics, it won't move.",
   "**{N:Au démarrage}** → **{N:Relier deux objets}**: Object A = the lantern, **{N:Objet B}** = the hook, **{N:Sorte de liaison}** “Rope”, and “Show the rope” set to Yes to see it.",
   "“The finger can cut it” set to Yes: the player cuts the rope by sliding a finger across it, and the **{N:Quand une corde est coupée}** event fires. To cut it with a node: **{N:Couper une liaison}**.",
   "A chain that bends: several **{N:Physique réaliste}** links, each one joined to the one before by a “Hinge” link.",
   "In 3D: **{N:Attacher deux objets (3D)}**, with **{N:Rotule (pendule, chaîne)}**."]]]],
  ["h2", "How do I make a swinging door or a drawbridge?", "porte-pont-levis"],
  ["bloc", [["ol", [
   "The door (or the bridge plank): **{N:Physique réaliste}**, type **{N:Normal (tombe, est poussé)}**.",
   "**{N:Au démarrage}** → **{N:Relier deux objets}**: Object A = the door, **{N:Objet B}** left empty (it hangs on the scenery), **{N:Sorte de liaison}** “Hinge”, point of object A **Left** (the hinge side; **Bottom** for a drawbridge). Give the link a name, for example **bridge**.",
   "Lower limit and Upper limit, in degrees: how far it can turn (for example 0 and 90, a quarter turn).",
   "To raise the bridge: **{N:Régler une liaison}** (link **bridge**, Motor: speed **45**; **0** to stop it). A door seen from above must not fall: **{N:Gravité de cet objet}** = **{N:Aucune (flotte)}**.",
   "In 3D: **{N:Attacher deux objets (3D)}**, with **{N:Charnière verticale (porte)}** or **{N:Charnière couchée (pont-levis, balançoire)}**. The object needs the **{N:Objet physique (tombe, roule, rebondit)}** behaviour."]]]],
  ["h2", "How do I make a car or a ragdoll?", "voiture-pantin"],
  ["bloc", [["ol", [
   "Tap **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un corps}**, and give it a name (for example **car**).",
   "Add the parts with the **＋** button (an image or a shape) and place them like on a drawing: the body and two wheels, or the head, chest, arms and legs of a ragdoll.",
   "Choose **{N:Relier}**, tap two parts, then set the **{N:Sorte de liaison}** on the right. Car: **{N:Roue}**, with **{N:Moteur}** and its **{N:Vitesse du moteur}**. Ragdoll: a **{N:Charnière}** at each elbow and each knee.",
   "Tap **{N:Essayer}** to watch it fall and roll, then **{N:Poser dans la scène}**. During the game, the **{N:Poser un corps (pantin, voiture…)}** node places another one.",
   "To start or stop the motor in the game: **{N:Régler une liaison}**, with the name written on the **{N:Nom pour les nœuds :}** line. The player builds the vehicle? **{N:Assembler les pièces}** node."]]]],
  ["h2", "How do I throw an object in an arc (like Angry Birds)?", "lancer-en-cloche"],
  ["bloc", [["ol", [
   "The bird and the crates: **{N:Physique réaliste}**, type **{N:Normal (tombe, est poussé)}**. The ground: **{N:Sol / mur}**.",
   "A **Throw** button (**{N:Bouton avec texte}**): **{N:Au clic sur un objet}** (**Throw**) → **{N:Lancer (angle et vitesse)}** (Object **bird**, Angle **-45**, Starting speed **1500**).",
   "Gravity does the rest: the bird flies in a curve and knocks the crates over. Angle 0 = to the right, -90 = up. More speed = farther.",
   "So that the player can move objects with a finger: **{N:Doigt appuyé}** → **{N:Saisir avec le doigt (physique)}**.",
   "In 3D: **{N:Lancer en cloche (3D)}** makes the object land right on a target."]]]],
  ["h2", "How do I make an explosion that pushes the crates?", "explosion-caisses"],
  ["bloc", [["ul", [
   "The crates have the **{N:Physique réaliste}** behaviour: only these objects are blown away.",
   "**{N:Au clic sur un objet}** (**bomb**) → **{N:Explosion (souffle physique)}** (Object **bomb**, radius **400**, force **1500**) → **{N:Effet de particules}** (Explosion model) → **{N:Détruire un objet}** (**bomb**).",
   "The closer a crate is to the center, the harder it is thrown, and it starts spinning. The node destroys nothing: **{N:Détruire un objet}** is what makes the bomb disappear.",
   "In 3D: **{N:Souffle d'explosion (3D)}**. The explosion you can see (particles, shaking): [How to make an explosion?](guide:faire-explosion)."]]]],
  ["h2", "How do I draw a line with my finger that becomes an object?", "dessin-objet"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Dessiner au doigt}** (Ink **2500**). When the finger lifts, the line becomes a real physics object that falls and rolls.",
   "“The drawing…” setting on “Stays in place (fixed)”: the line becomes a bridge or a wall that doesn't move.",
   "When a line is finished: **{N:Quand un dessin est terminé}** event, Object “# dessin” (the drawings' tag). The drawing is the involved object. If “# dessin” is not in the list yet, tap **＋ {N:Écrire un tag…}** (the last line) and type **dessin**.",
   "The ink left (in %) is in the **encre** variable: **{N:À chaque image}** → **{N:Modifier un texte}** `=encre`. To put the pencil away: **{N:Dessiner au doigt}** with “Stop drawing”."]]]],
  ["h2", "How do I set the gravity of the whole level (on the Moon)?", "gravite-niveau"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Régler le monde physique}**: Gravity downwards **20** % for the Moon (100 = normal, 0 = space, negative = everything falls upwards). Gravity to the right makes a wind that blows all the time.",
   "It works for **{N:Physique réaliste}** objects, and also for heroes and falling objects of **{N:⚙ Comportement de l'objet}** (**{N:Tombe et rebondit}**, **{N:Personnage de plateforme}**…), which also keep their own **{N:Gravité}** setting (**{N:Légère}**…). The wind (gravity to the right) and the precision only count for **{N:Physique réaliste}**.",
   "Just one floating object (a balloon): **{N:Gravité de cet objet}** = **{N:Aucune (flotte)}**, in the **{N:Physique réaliste}** settings.",
   "In 3D: **{N:Gravité (3D)}** (30 % = on the Moon). To make the platform hero jump higher: [How do I change the jump height?](guide:faire-hauteur-saut)."]]]],
  ["h2", "What are Material, Weight, Bounce and Grip for?", "matiere-poids-rebond"],
  ["bloc", [["ul", [
   "They are the **{N:Physique réaliste}** settings, in **{N:⚙ Comportement de l'objet}** → **{N:② SES RÉGLAGES}**.",
   "**{N:Matière}** sets everything at once: **{N:Bois}**, **{N:Pierre}**, **{N:Métal}** (very heavy), **{N:Caoutchouc}** (bounces a lot), **{N:Ballon}** (light and bouncy), **{N:Glace}** (slides), **{N:Plume}** (very light, slowed down by the air).",
   "**{N:Poids}**: a heavy object pushes light ones and can hardly be pushed. **{N:Rebond}**: from nothing at all to a lot (a ball).",
   "**{N:Accroche au sol}**: **{N:Glisse}** = like on ice (a hockey puck); **{N:Accroche}** = it stops quickly (a tyre). **{N:Freinage de l'air}** slows the object down in the air.",
   "To change them during the game: **{N:Régler un objet physique}** node (in 3D: **{N:Régler un objet physique (3D)}**)."]]]],
  ["h2", "What is “Very fast object (never goes through a thin wall)” for?", "objet-tres-rapide"],
  ["bloc", [["ul", [
   "A very fast object (a bullet, an arrow) can jump over a thin wall between two frames of the game: it goes through it.",
   "Tick **{N:Objet très rapide (ne traverse jamais un mur fin)}** in the **{N:Physique réaliste}** settings: Yop2D checks the whole way, and the wall stops it.",
   "Only tick it for fast objects: it gives the phone a little more work. The box only exists for the **{N:Normal (tombe, est poussé)}** type.",
   "For all objects at once: **{N:Régler le monde physique}**, Precision “High”."]]]],
  ["tip", "Nothing moves? Check the type: **{N:Fixe (sol, mur, support)}** never moves, **{N:Normal (tombe, est poussé)}** falls and can be pushed. See also [My game doesn't work](guide:depannage)."]
 ]
}
