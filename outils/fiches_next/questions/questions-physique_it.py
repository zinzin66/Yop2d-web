T = {
 "titre_page": "Domande sulla fisica (oggetti che cadono, rotolano, si rompono) | Yop2D Next",
 "description": "Corda, catena, porta che oscilla, auto, manichino, lancio ad arco, esplosione, disegni che cadono, gravità, materiale, peso, rimbalzo: le risposte per Yop2D Next.",
 "h1": "Domande sulla fisica",
 "carte": ["Fisica", "Corda, porta, auto, lancio, esplosione, gravità, materiale…"],
 "blocs": [
  ["p", "Risposte brevi alle domande sulla **fisica realistica** in Yop2D Next: oggetti che cadono, rotolano, rimbalzano e si tengono tra loro. I nomi in **grassetto** sono quelli che vedi sullo schermo."],
  ["tip", "Quasi tutto qui ha bisogno del comportamento **{N:Physique réaliste}** (pulsante **{N:⚙ Comportement de l'objet}** nell'Ispettore). Per scegliere il comportamento giusto: [Quale comportamento scegliere?](guide:faire-choisir-comportement)."],
  ["h2", "Come faccio una corda o una catena?", "corde-chaine"],
  ["bloc", [["ol", [
   "L'oggetto appeso (una lanterna, una cassa): **{N:Physique réaliste}**, tipo **{N:Normal (tombe, est poussé)}**. Il gancio: un piccolo oggetto in alto; può restare senza fisica, non si muoverà.",
   "**{N:Au démarrage}** → **{N:Relier deux objets}**: Oggetto A = la lanterna, **{N:Objet B}** = il gancio, **{N:Sorte de liaison}** « Corda », e « Mostra la corda » su Sì per vederla.",
   "« Il dito può tagliarla » su Sì: il giocatore taglia la corda facendoci scorrere sopra il dito, e parte l'evento **{N:Quand une corde est coupée}**. Per tagliarla con un nodo: **{N:Couper une liaison}**.",
   "Una catena che si piega: più anelli **{N:Physique réaliste}**, ognuno collegato a quello prima con un legame « Cerniera ».",
   "In 3D: **{N:Attacher deux objets (3D)}**, con **{N:Rotule (pendule, chaîne)}**."]]]],
  ["h2", "Come faccio una porta che oscilla o un ponte levatoio?", "porte-pont-levis"],
  ["bloc", [["ol", [
   "La porta (o l'asse del ponte): **{N:Physique réaliste}**, tipo **{N:Normal (tombe, est poussé)}**.",
   "**{N:Au démarrage}** → **{N:Relier deux objets}**: Oggetto A = la porta, **{N:Objet B}** vuoto (è appesa allo scenario), **{N:Sorte de liaison}** « Cerniera », punto dell'oggetto A **Sinistra** (il lato dei cardini; **Basso** per un ponte levatoio). Dai un nome al legame, per esempio **bridge**.",
   "Limite basso e Limite alto, in gradi: quanto può girare (per esempio 0 e 90, un quarto di giro).",
   "Per alzare il ponte: **{N:Régler une liaison}** (legame **bridge**, Motore: velocità **45**; **0** per fermarlo). Una porta vista dall'alto non deve cadere: **{N:Gravité de cet objet}** = **{N:Aucune (flotte)}**.",
   "In 3D: **{N:Attacher deux objets (3D)}**, con **{N:Charnière verticale (porte)}** o **{N:Charnière couchée (pont-levis, balançoire)}**. L'oggetto deve avere il comportamento **{N:Objet physique (tombe, roule, rebondit)}**."]]]],
  ["h2", "Come faccio un'auto o un manichino?", "voiture-pantin"],
  ["bloc", [["ol", [
   "Tocca **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un corps}**, e dagli un nome (per esempio **car**).",
   "Aggiungi i pezzi con il pulsante **＋** (un'immagine o una forma) e mettili come in un disegno: la carrozzeria e due ruote, oppure la testa, il petto, le braccia e le gambe di un manichino.",
   "Scegli **{N:Relier}**, tocca due pezzi, poi imposta la **{N:Sorte de liaison}** a destra. Auto: **{N:Roue}**, con **{N:Moteur}** e la sua **{N:Vitesse du moteur}**. Manichino: una **{N:Charnière}** a ogni gomito e a ogni ginocchio.",
   "Tocca **{N:Essayer}** per vederlo cadere e rotolare, poi **{N:Poser dans la scène}**. Durante il gioco, il nodo **{N:Poser un corps (pantin, voiture…)}** ne mette un altro.",
   "Per accendere o spegnere il motore nel gioco: **{N:Régler une liaison}**, con il nome scritto sulla riga **{N:Nom pour les nœuds :}**. È il giocatore a costruire il veicolo? Nodo **{N:Assembler les pièces}**."]]]],
  ["h2", "Come lancio un oggetto ad arco (come in Angry Birds)?", "lancer-en-cloche"],
  ["bloc", [["ol", [
   "L'uccello e le casse: **{N:Physique réaliste}**, tipo **{N:Normal (tombe, est poussé)}**. Il terreno: **{N:Sol / mur}**.",
   "Un pulsante **Throw** (**{N:Bouton avec texte}**): **{N:Au clic sur un objet}** (**Throw**) → **{N:Lancer (angle et vitesse)}** (Oggetto **bird**, Angolo **-45**, Velocità di partenza **1500**).",
   "La gravità fa il resto: l'uccello vola in curva e butta giù le casse. Angolo 0 = verso destra, -90 = verso l'alto. Più velocità = più lontano.",
   "Perché il giocatore possa spostare gli oggetti con il dito: **{N:Doigt appuyé}** → **{N:Saisir avec le doigt (physique)}**.",
   "In 3D: **{N:Lancer en cloche (3D)}** fa atterrare l'oggetto proprio su un bersaglio."]]]],
  ["h2", "Come faccio un'esplosione che spinge via le casse?", "explosion-caisses"],
  ["bloc", [["ul", [
   "Le casse hanno il comportamento **{N:Physique réaliste}**: solo questi oggetti vengono sbalzati via.",
   "**{N:Au clic sur un objet}** (**bomb**) → **{N:Explosion (souffle physique)}** (Oggetto **bomb**, raggio **400**, forza **1500**) → **{N:Effet de particules}** (modello Esplosione) → **{N:Détruire un objet}** (**bomb**).",
   "Più una cassa è vicina al centro, più forte viene lanciata, e si mette a girare. Il nodo non distrugge niente: è **{N:Détruire un objet}** che fa sparire la bomba.",
   "In 3D: **{N:Souffle d'explosion (3D)}**. L'esplosione che si vede (particelle, scossa): [Come faccio un'esplosione?](guide:faire-explosion)."]]]],
  ["h2", "Come disegno con il dito una linea che diventa un oggetto?", "dessin-objet"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Dessiner au doigt}** (Inchiostro **2500**). Quando il dito si alza, la linea diventa un vero oggetto fisico che cade e rotola.",
   "Impostazione « Il disegno… » su « Resta al suo posto (fisso) »: la linea diventa un ponte o un muro che non si muove.",
   "Quando una linea è finita: evento **{N:Quand un dessin est terminé}**, Oggetto « # dessin » (il tag dei disegni). Il disegno è l'oggetto coinvolto. Se « # dessin » non è ancora nella lista, tocca **＋ {N:Écrire un tag…}** (l'ultima riga) e scrivi **dessin**.",
   "L'inchiostro che resta (in %) è nella variabile **encre**: **{N:À chaque image}** → **{N:Modifier un texte}** `=encre`. Per mettere via la matita: **{N:Dessiner au doigt}** con « Smetti di disegnare »."]]]],
  ["h2", "Come imposto la gravità di tutto il livello (sulla Luna)?", "gravite-niveau"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Régler le monde physique}**: Gravità verso il basso **20** % per la Luna (100 = normale, 0 = spazio, negativo = tutto cade verso l'alto). Una gravità verso destra fa un vento che soffia sempre.",
   "Vale per gli oggetti **{N:Physique réaliste}**, e anche per gli eroi e gli oggetti che cadono di **{N:⚙ Comportement de l'objet}** (**{N:Tombe et rebondit}**, **{N:Personnage de plateforme}**…), che in più tengono la loro impostazione **{N:Gravité}** (**{N:Légère}**…). Il vento (gravità verso destra) e la precisione contano solo per **{N:Physique réaliste}**.",
   "Un solo oggetto che galleggia (un palloncino): **{N:Gravité de cet objet}** = **{N:Aucune (flotte)}**, nelle impostazioni di **{N:Physique réaliste}**.",
   "In 3D: **{N:Gravité (3D)}** (30 % = sulla Luna). Per far saltare più in alto l'eroe di piattaforme: [Come cambio l'altezza del salto?](guide:faire-hauteur-saut)."]]]],
  ["h2", "A cosa servono Materiale, Peso, Rimbalzo e Presa?", "matiere-poids-rebond"],
  ["bloc", [["ul", [
   "Sono le impostazioni di **{N:Physique réaliste}**, in **{N:⚙ Comportement de l'objet}** → **{N:② SES RÉGLAGES}**.",
   "**{N:Matière}** regola tutto in una volta: **{N:Bois}**, **{N:Pierre}**, **{N:Métal}** (pesantissimo), **{N:Caoutchouc}** (rimbalza tanto), **{N:Ballon}** (leggero e rimbalzante), **{N:Glace}** (scivola), **{N:Plume}** (leggerissima, frenata dall'aria).",
   "**{N:Poids}**: un oggetto pesante spinge quelli leggeri e si sposta a fatica. **{N:Rebond}**: da niente del tutto a tantissimo (una palla).",
   "**{N:Accroche au sol}**: **{N:Glisse}** = come sul ghiaccio (un disco da hockey); **{N:Accroche}** = si ferma presto (uno pneumatico). **{N:Freinage de l'air}** rallenta l'oggetto nell'aria.",
   "Per cambiarle durante il gioco: nodo **{N:Régler un objet physique}** (in 3D: **{N:Régler un objet physique (3D)}**)."]]]],
  ["h2", "A cosa serve « Oggetto velocissimo (non attraversa mai un muro sottile) »?", "objet-tres-rapide"],
  ["bloc", [["ul", [
   "Un oggetto molto veloce (un proiettile, una freccia) può saltare un muro sottile tra due immagini del gioco: lo attraversa.",
   "Spunta **{N:Objet très rapide (ne traverse jamais un mur fin)}** nelle impostazioni di **{N:Physique réaliste}**: Yop2D controlla tutto il tragitto, e il muro lo ferma.",
   "Spuntalo solo per gli oggetti veloci: dà al telefono un po' più di lavoro. La casella esiste solo per il tipo **{N:Normal (tombe, est poussé)}**.",
   "Per tutti gli oggetti insieme: **{N:Régler le monde physique}**, Precisione « Alta »."]]]],
  ["tip", "Non si muove niente? Controlla il tipo: **{N:Fixe (sol, mur, support)}** non si muove mai, **{N:Normal (tombe, est poussé)}** cade e può essere spinto. Guarda anche [Il mio gioco non funziona](guide:depannage)."]
 ]
}
