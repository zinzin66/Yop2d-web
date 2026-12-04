T = {
 "titre_page": "Domande sul Comportamento dell'oggetto (⚙) | Yop2D Next",
 "description": "Scala, piattaforma attraversabile, ascensore, oggetti da raccogliere, pulsanti, zona di contatto, animazioni, telefono inclinato: la finestra ⚙ di Yop2D Next.",
 "h1": "Domande sul Comportamento dell'oggetto (⚙)",
 "carte": ["Domande sul Comportamento (⚙)", "Scala, ascensore, pulsanti, zona di contatto…"],
 "blocs": [
  ["p", "La finestra **{N:⚙ Comportement de l'objet}** si apre dall'Ispettore: tocca un oggetto, poi questo pulsante. Ecco le domande più frequenti sulle sue impostazioni. Per scegliere il comportamento giusto, guarda [Quale comportamento scegliere?](guide:faire-choisir-comportement)."],
  ["tip", "Una parola che non capisci? Guarda [Le parole di Yop2D](guide:glossaire)."],
  ["h2", "Come faccio una scala?", "echelle"],
  ["bloc", [["ol", [
    "Metti la scala (un'immagine o un **{N:Carré}**). Toccala, poi **{N:⚙ Comportement de l'objet}**: lascia **{N:Décor}** e spunta **{N:Une échelle}**, nella parte **{N:③ IL EST AUSSI… (plusieurs choix)}**.",
    "Il tuo eroe deve essere un **{N:Personnage de plateforme}**, con **{N:Peut grimper aux échelles}** su **{N:oui}** (lo è già all'inizio).",
    "Nel gioco: metti l'eroe davanti alla scala e spingi il joystick in alto o in basso. Con i pulsanti: **{N:Bouton haut}** e **{N:Bouton bas}**.",
    "Per lasciare la scala: salta, oppure spingi il joystick di lato. L'animazione **{N:Sur l'échelle}** parte da sola se il tuo personaggio ne ha una (un nome con « climb » o « grimpe »)."]]]],
  ["tip", "Un eroe guidato dai nodi (**{N:Commandes}** su **{N:Aucune}**): metti **{N:Peut grimper aux échelles}** su **{N:oui}**. Quando i tuoi nodi lo fanno salire sulla scala, si aggrappa e non ricade."],
  ["h2", "Come faccio una piattaforma che si attraversa saltando da sotto?", "traversable-par-dessous"],
  ["bloc", [["ul", [
    "Tocca la piattaforma → **{N:⚙ Comportement de l'objet}** → **{N:Sol / mur}**, poi spunta **{N:Traversable par dessous}**.",
    "L'eroe la attraversa saltando da sotto e atterra sopra, come in tanti giochi di piattaforme.",
    "Questa casella esiste per **{N:Sol / mur}** e per **{N:Ascenseur (va et vient)}**."]]]],
  ["h2", "Come faccio un ascensore?", "ascenseur"],
  ["bloc", [["ul", [
    "Scegli **{N:Ascenseur (va et vient)}**: la piattaforma si muove da sola e porta con sé quello che ci sta sopra. Parte dal suo posto nella scena.",
    "**{N:Il part vers}**: **{N:Le haut}**, **{N:Le bas}**, **{N:La droite}** o **{N:La gauche}**. **{N:Distance}**: da **{N:Courte}** a **{N:Très longue}**. Regola anche **{N:Vitesse}** e **{N:Pause à chaque bout}**.",
    "**{N:Il part}**: **{N:Tout de suite}**, oppure **{N:Quand on monte dessus}**.",
    "**{N:Si quelqu'un est écrasé}**: **{N:Le repousse}**, **{N:Recommence la scène}** o **{N:Retire une vie}** (serve una variabile « vies »).",
    "Passo dopo passo: [Una piattaforma che si muove](guide:faire-plateforme-mobile)."]]]],
  ["h2", "Come faccio un oggetto da raccogliere?", "ramassable"],
  ["bloc", [["ul", [
    "Dai un tag all'oggetto (per esempio **piece**), poi: **{N:Quand un objet touche un tag}** (il tuo eroe, tag **piece**) → **{N:Détruire un objet}** (**{N:L'objet impliqué (l'objet touché)}**) → **{N:Ajouter à une variable}** (il punteggio, +1).",
    "Per un inventario: **{N:Ajouter à l'inventaire}** (una variabile di tipo **{N:Liste d'inventaire}**), poi distruggi l'oggetto o nascondilo con **{N:Visibilité}**: **{N:Si dans l'inventaire}** lo ritrova in tutti e due i casi.",
    "Esempi completi: [Mostrare un punteggio](guide:faire-score), [Una chiave che apre una porta](guide:faire-cle-porte)."]]]],
  ["h2", "Come si gioca inclinando il telefono?", "pencher-telephone"],
  ["bloc", [["ul", [
    "Una pallina che rotola: **{N:⚙ Comportement de l'objet}** → **{N:Physique réaliste}**, **{N:Type d'objet}** su **{N:Normal (tombe, est poussé)}**, poi spunta **{N:Bille : roule quand on penche le téléphone}**. Rotola senza cadere (vista dall'alto) e rimbalza sugli oggetti **{N:Sol / mur}**.",
    "Un personaggio: **{N:⚙ Comportement de l'objet}** → **{N:Personnage vu de dessus}** o **{N:Personnage de plateforme}**, poi **{N:Commandes}** su **{N:Incliner}**. Perché un personaggio platform salti, scegli un **{N:Bouton pour sauter}**.",
    "Per i tuoi nodi: `inclinaison.x` e `inclinaison.y` vanno da -1 a 1 (per esempio **{N:À chaque image}** → **{N:Pousser un objet}** con Aggiungi X `=inclinaison.x * 6`). Lo «zero» è il modo in cui il giocatore tiene il telefono all'avvio del gioco. **{N:Remettre l'inclinaison à zéro}** lo rifà (per esempio con un pulsante «Ricentra»).",
    "Serve un vero telefono o tablet: provalo con **{N:Jouer}**."]]]],
  ["h2", "Come muovo l'eroe con i pulsanti invece del joystick?", "commandes-boutons"],
  ["bloc", [["ol", [
    "Metti i tuoi pulsanti: **{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton d'action}** (o un'immagine qualsiasi). Dai loro nomi chiari: sinistra, destra, salto…",
    "Tocca l'eroe → **{N:⚙ Comportement de l'objet}** → **{N:Commandes}**: **{N:Boutons}**.",
    "Scegli l'oggetto per ogni riga: **{N:Bouton gauche}**, **{N:Bouton droite}**; per un eroe visto dall'alto o che si arrampica, anche **{N:Bouton haut}** e **{N:Bouton bas}**; per un eroe di piattaforme, **{N:Bouton pour sauter}**.",
    "Nel gioco, l'eroe si muove finché il dito resta sul pulsante. Funziona anche con più dita insieme."]]]],
  ["h2", "A cosa serve la zona di contatto (« {N:Où il se cogne} »)?", "zone-contact"],
  ["bloc", [["ul", [
    "È la parte dell'oggetto che sbatte contro i muri e tocca gli altri oggetti (anche per **{N:Quand un objet touche un tag}**).",
    "**{N:Tout l'objet}**: tutta l'immagine. **{N:Sur mesure}**: un rettangolo che scegli tu, più piccolo dell'immagine.",
    "Dove: parte **{N:④ ZONE DE CONTACT}**, riga **{N:Où il se cogne}** → **{N:Sur mesure}**, poi **{N:Largeur de la zone}**, **{N:Hauteur de la zone}**, **{N:Décalage X de la zone}**, **{N:Décalage Y de la zone}**. Puoi anche trascinare le maniglie sull'oggetto.",
    "Utile quando l'immagine ha spazio vuoto intorno, capelli o una spada: l'eroe resta bloccato, o viene colpito da troppo lontano."]]]],
  ["h2", "Come scelgo le animazioni che partono da sole?", "animations-auto"],
  ["bloc", [["ul", [
    "Per un **{N:Personnage de plateforme}** o un **{N:Personnage vu de dessus}**: parte **{N:ANIMATIONS JOUÉES TOUTES SEULES}**, riga **{N:Animations automatiques}** su **{N:oui}**.",
    "Yop2D trova ogni animazione dal suo nome: « walk » (o marche), « idle » (repos), « jump » (saut), « climb » (grimpe), « crouch » (accroupi). Più personaggi? Comincia con il nome dell'oggetto: « hero_walk ».",
    "Per sceglierne un'altra, tocca la riga (**{N:Immobile}**, **{N:Marche}**, **{N:En l'air}**, **{N:Sur l'échelle}**, **{N:Bas au sol}**), poi l'animazione. **{N:Vitesse des animations}** regola la loro velocità.",
    "Su **{N:non}**, scegli tu con il nodo **{N:Jouer l'animation}**. Passo dopo passo: [Animazione che segue il movimento](guide:faire-animations)."]]]],
  ["h2", "A cosa serve « {N:La vitesse suit une variable (en %)} »?", "vitesse-variable"],
  ["bloc", [["ul", [
    "La velocità dell'oggetto segue una variabile, in percentuale: 100 = la velocità che hai scelto, 50 = metà, 0 = non si muove più, 200 = il doppio.",
    "Dove: sotto **{N:Vitesse}**, riga **{N:La vitesse suit une variable (en %)}** → scegli la tua variabile. Creala prima (per esempio **energy**, valore iniziale 100).",
    "Poi i tuoi nodi cambiano la variabile: nel fango, **{N:Modifier une variable}** energy = 50; con un bonus, 150. Guarda [Creare e usare una variabile](guide:faire-variable)."]]]],
  ["h2", "A cosa serve « {N:Emporte ce qui est posé dessus} »?", "emporte"],
  ["bloc", [["ul", [
    "Per un **{N:Sol / mur}** che muovi tu: l'eroe che ci sta sopra si muove con lui, invece di restare fermo e cadere.",
    "Dove: **{N:Sol / mur}**, poi spunta **{N:Emporte ce qui est posé dessus}**.",
    "Muovi questo terreno con **{N:Jouer le mouvement (étapes)}** (strumento **{N:Créer un mouvement}**) o **{N:Suivre le parcours}** (strumento **{N:Créer un parcours}**).",
    "Più semplice: **{N:Ascenseur (va et vient)}** si muove da solo e porta già con sé quello che ci sta sopra."]]]],
  ["h2", "Come cambio il comportamento durante il gioco?", "changer-en-jeu"],
  ["bloc", [["ul", [
    "Il nodo **{N:Changer le comportement}** (categoria **{N:Mouvements & IA}**).",
    "Cambia **{N:Comment il bouge}** (da **{N:Décor}** a **{N:Glissé avec le doigt}**, e anche **{N:Ascenseur (va et vient)}** e **{N:Physique réaliste}**), la **{N:Vitesse}**, la **{N:Hauteur de saut}** e la scala. **{N:(ne pas changer)}** lascia il valore com'è.",
    "Esempio: il giocatore tira una leva → la cassa passa a **{N:Tombe et rebondit}** e cade.",
    "Cambia anche i **{N:Commandes}** dell'eroe: **{N:Joystick}**, **{N:Boutons}** o **{N:Aucune}** (allora sono i nodi a guidarlo). Per una velocità che cambia piano piano: **{N:La vitesse suit une variable (en %)}** (sopra)."]]]],
  ["h2", "A cosa servono le direzioni (4, vista iso, sinistra / destra)?", "directions"],
  ["bloc", [["ul", [
    "È un'impostazione del **{N:Personnage vu de dessus}**, riga **{N:Directions}**. L'eroe si muove sempre in tutte le direzioni: questa scelta dice quali **animazioni** usa.",
    "**{N:4 (haut bas gauche droite)}**: un'animazione per direzione, per esempio « walk_up », « walk_down », « walk_left », « walk_right » (e « idle_up »…).",
    "**{N:Vue iso}**: per una mappa a caselle a rombo. 4 direzioni in diagonale (« walk_ne », « walk_nw », « walk_se », « walk_sw ») e sale o scende più piano, come su un rombo.",
    "**{N:Gauche / droite}**: una sola animazione, girata quando va a sinistra. Passo dopo passo: [Un gioco visto dall'alto](guide:faire-vue-dessus)."]]]],
  ["h2", "Come faccio un gioco a 2 giocatori con 2 joystick?", "deux-joysticks"],
  ["bloc", [["ul", [
    "Metti **2 {N:Joystick}** (uno a sinistra, uno a destra) e **2 eroi**, per esempio 2 **{N:Personnage vu de dessus}**.",
    "Tocca il 1° joystick → Ispettore → **{N:Objet piloté}**: scegli il 1° eroe. Fai lo stesso con il 2° joystick e il 2° eroe.",
    "Nel gioco, ogni giocatore muove il suo eroe con il suo joystick. Un eroe che nessun joystick ha scelto segue il primo joystick libero."]]]],
  ["tip", "Per la velocità e l'altezza del salto, guarda [Cambiare l'altezza del salto](guide:faire-hauteur-saut) e [Dove trovo…?](guide:ou-trouver). Il personaggio e i suoi comandi: [Domande sul personaggio](guide:questions-personnage)."]
 ]
}
