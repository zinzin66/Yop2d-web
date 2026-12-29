"""Guide « Comportement » (YopNext), en italien. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Il comportamento di un oggetto in YopNext"
MENU = "Comportamento"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "In YopNext, il comportamento di un oggetto lo fa camminare, saltare, cadere o pattugliare senza nessun nodo. Gli 8 modi di muoversi e tutte le loro impostazioni, con schermate."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, a partire dalla versione di prova 254. Le schermate sono in inglese."
PIED = "YopNext · Comportamento"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "Il **comportamento** dice come si muove un oggetto durante il gioco: blocca, cade, corre e salta, fa la ronda... Scegli da una lista, regoli qualche numero, e funziona **senza nessun nodo**."),
 ('p', "I nodi servono poi per il resto: contare le monete, perdere una vita, aprire una porta."),

 ('h2', "1. Aprire la finestra", 'ouvrir'),
 ('ol', [
  "Tocca il tuo oggetto nella scena. A destra si apre la finestra **{N:Réglages}**.",
  "Scendi fino alla parte **{N:Comportement}**. Il menu mostra come si muove l'oggetto: puoi già cambiarlo qui.",
  "Tocca **{N:Réglages...}** subito sotto: si apre la grande finestra **{N:Comportement}**.",
 ]),
 ('img', 'comportement_1.jpg', "L'oggetto «pantin 1» è selezionato. A destra, la parte {N:Comportement} e il suo pulsante {N:Réglages...}"),

 ('h2', "2. Leggere la finestra", 'fenetre'),
 ('ul', [
  "**{N:Façon de bouger}**: le 8 scelte. Una breve frase sotto spiega quella selezionata.",
  "**{N:Mouvement}**: la velocità, il salto, la distanza...",
  "**{N:Physique}**: il peso, il rimbalzo, la gravità...",
  "**{N:Il est aussi...}**: altre caselle da spuntare, per esempio **{N:Une échelle}**.",
 ]),
 ('tip', "La finestra mostra solo le impostazioni utili alla scelta attuale. Non c'è nulla da confermare: chiudi con la croce, poi tocca **{N:▶  Jouer}** per provare."),

 ('h2', "Scenario e solido", 'decor'),
 ('p', "**{N:Décor (traversable)}**: l'oggetto non blocca nulla, si passa davanti o dietro. È la scelta giusta per uno sfondo, una nuvola, un fiore."),
 ('p', "**{N:Solide (ne bouge pas)}**: l'oggetto blocca gli altri e non si muove. È la scelta giusta per un pavimento, un muro, una cassa fissa."),
 ('img', 'comportement_2.jpg', "Il modo {N:Solide (ne bouge pas)} e le sue tre caselle"),
 ('ul', [
  "**{N:Capteur (détecte, sans choc)}**: ci si passa attraverso, ma i nodi come **{N:Quand se touchent}** funzionano lo stesso. Comodo per una moneta o un traguardo.",
  "**{N:Traversable par dessous}**: il personaggio salta attraverso la piattaforma e ci si posa sopra.",
  "**{N:Une échelle}**: un personaggio che ha **{N:Grimpe aux échelles}** può salirci. Per una scala scegli piuttosto **{N:Décor (traversable)}**: un oggetto solido sbarra la strada.",
 ]),
 ('tip', "L'oggetto tocca nel vuoto intorno al disegno? Regola la sua [zona di contatto](guide:zone)."),

 ('h2', "Cade", 'tombe'),
 ('p', "Con **{N:Tombe (gravité)}**, l'oggetto cade, rotola, rimbalza e si può spingere: un pallone, una cassa, una roccia."),
 ('img', 'comportement_3.jpg', "Il modo {N:Tombe (gravité)}: tutto si regola nella colonna {N:Physique}"),
 ('ul', [
  "**{N:Poids (densité)}**: più il numero è grande, più l'oggetto è difficile da spingere. Non cade più in fretta.",
  "**{N:Rebond (0 à 1)}**: 0 = nessun rimbalzo. Per un pallone, prova `0.8`.",
  "**{N:Frottement (0 = glace)}**: 0 = scivola come sul ghiaccio.",
  "**{N:Gravité (0 = flotte)}**: 1 = normale, 2 = più forte, 0 = galleggia, un numero negativo = sale.",
  "**{N:Freinage}** e **{N:Freinage de rotation}**: più il numero è grande, prima l'oggetto rallenta o smette di girare.",
  "**{N:Ne tourne pas}**: l'oggetto resta dritto, non si ribalta.",
  "**{N:Objet très rapide (balle)}**: da spuntare se un oggetto lanciato molto forte attraversa i muri.",
 ]),

 ('h2', "Personaggio da piattaforme", 'plateforme'),
 ('p', "Con **{N:Personnage de plateforme}**, il tuo eroe cammina, salta e si arrampica. I pulsanti del giocatore compaiono da soli sullo schermo durante il gioco."),
 ('img', 'comportement_4.jpg', "Il modo {N:Personnage de plateforme} e le sue impostazioni di salto"),
 ('ul', [
  "**{N:Commandes}**: **{N:Boutons}** (i tasti < e >), **{N:Joystick}**, **{N:Pencher}** (inclinando il dispositivo) o **{N:Aucune}** (se ne occupano i tuoi nodi).",
  "**{N:Vitesse (m/s)}**: 4 = avanza di 4 metri al secondo.",
  "**{N:Hauteur de saut (m)}**: più il numero è grande, più salta in alto.",
  "**{N:Sauts à la suite}**: 2 = doppio salto.",
  "**{N:Grimpe aux échelles}**: sale sugli oggetti dove hai spuntato **{N:Une échelle}**, con il joystick verso l'alto o tenendo premuto il pulsante di salto.",
  "**{N:L'image se retourne}**: l'immagine guarda dalla parte in cui va. Disegnala rivolta a destra.",
 ]),
 ('tip', "Una pressione breve fa un salto piccolo, una lunga fa un salto grande."),
 ('att', "Il pavimento deve essere impostato su **{N:Solide (ne bouge pas)}**. Altrimenti il personaggio lo attraversa e cade."),

 ('h2', "Personaggio visto dall'alto", 'dessus'),
 ('p', "Con **{N:Personnage vu de dessus}**, il personaggio va in tutte le direzioni e non cade: un gioco d'avventura, un labirinto, un'astronave."),
 ('img', 'comportement_5.jpg', "Il modo {N:Personnage vu de dessus}: il joystick è già scelto"),
 ('ul', [
  "**{N:Commandes}**: **{N:Joystick}**, **{N:Pencher}** o **{N:Aucune}**.",
  "**{N:Directions}**: puoi vietare le diagonali con **{N:4 directions}**, oppure lasciare solo sinistra e destra, o su e giù.",
 ]),

 ('h2', "Pattuglia", 'patrouille'),
 ('p', "Con **{N:Patrouille}**, l'oggetto va avanti e indietro da solo e si gira contro un muro: un nemico, una guardia."),
 ('img', 'comportement_6.jpg', "Il modo {N:Patrouille} e la sua impostazione {N:Poursuit le héros (m)}"),
 ('ul', [
  "**{N:Départ vers}**: il lato verso cui parte per primo. Verso l'alto o il basso, vola.",
  "**{N:Distance (m)}**: fin dove va, a partire da dove l'hai messo.",
  "**{N:Pause au bout (s)}**: quanto aspetta prima di ripartire.",
  "**{N:Demi-tour au bord du vide}**: non cade dalla sua piattaforma.",
  "**{N:Poursuit le héros (m)}**: se l'eroe è più vicino di questa distanza, il nemico gli corre dietro. 0 = mai.",
 ]),
 ('att', "Il nemico insegue solo gli oggetti impostati su **{N:Personnage de plateforme}**, e solo se i loro **{N:Commandes}** non sono su **{N:Aucune}**."),

 ('h2', "Piattaforma mobile", 'mobile'),
 ('p', "Con **{N:Plateforme mobile}**, l'oggetto va avanti e indietro e porta il personaggio che ci sta sopra. Per un ascensore, imposta **{N:Départ vers}** su **{N:Haut}**."),
 ('img', 'comportement_7.jpg', "Il modo {N:Plateforme mobile}: velocità, direzione, distanza e pausa"),
 ('p', "Non si ferma contro un muro: fa sempre tutta la sua distanza. Spunta **{N:Traversable par dessous}** se l'eroe deve poterci salire da sotto."),

 ('h2', "Trascinato con il dito", 'glisse'),
 ('p', "Con **{N:Glissé au doigt}**, il giocatore prende l'oggetto e lo sposta con il dito. Quando lo lascia, cade. Per un puzzle, metti **{N:Gravité (0 = flotte)}** a 0: resta dove lo si lascia."),

 ('h2', "In 3D", '3d'),
 ('p', "La finestra è la stessa, con meno impostazioni. **{N:Personnage de plateforme}** si chiama **{N:Personnage (joystick, saut)}**, e **{N:Personnage vu de dessus}** non esiste. Dalla prova 282 c'è anche **{N:Voiture}**: leggi [Creare un'auto](guide:voiture)."),

 ('h2', "Entrare in una casa in 3D: la forma solida", 'forme'),
 ('p', "Dalla prova 271, l'impostazione **{N:Forme solide}** (colonna **{N:Physique}**) dice quale forma blocca gli altri oggetti. Un modello 3D che passi da **{N:Décor (traversable)}** a **{N:Solide (ne bouge pas)}** riceve **{N:Exacte}** da solo. In un vecchio progetto, sceglila tu."),
 ('ul', [
  "**{N:Boîte}**: una scatola invisibile attorno al modello. Semplice e veloce, ma non si può entrare.",
  "**{N:Exacte}**: la vera forma del modello, con i suoi vuoti: si entra dalla porta, si passa sotto l'arco.",
  "**{N:Simplifiée}**: un involucro senza vuoti, più leggero: va bene per una roccia.",
 ]),
 ('img', 'comportement_8.jpg', "La porta è aperta: il cavaliere passa tra le due case"),
 ('tip', "Con **{N:Exacte}**, un pezzo animato blocca dove lo vedi: porta chiusa, ti ferma; porta aperta, passi. Se la porta spinge il tuo personaggio aprendosi, gira l'oggetto di 180°."),
 ('att', "Un oggetto su **{N:Tombe (gravité)}** non ha mai vuoti, nemmeno con **{N:Exacte}**: una biglia non resta in una ciotola che cade."),
 ('tip', "Trucco: per dare le stesse impostazioni a tutti gli oggetti uguali, tocca **{N:Appliquer aux pareils}** in alto nella finestra (versione di prova 276). Vedi [Costruire con la griglia (3D)](guide:grille)."),

 ('h2', "Cambiarlo durante il gioco", 'jeu'),
 ('p', "Il nodo **{N:Changer le comportement}** dà a un oggetto un altro modo di muoversi durante la partita: una cassa solida che comincia a cadere, una guardia che si ferma. Tutto torna come prima quando fermi il gioco."),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**L'oggetto cade fuori dallo schermo**: sotto non c'è nulla di solido. Imposta il pavimento su **{N:Solide (ne bouge pas)}**.",
  "**L'oggetto attraversa il pavimento**: guarda se **{N:Capteur (détecte, sans choc)}** è spuntato, su di lui o sul pavimento, e togli la spunta.",
  "**Il personaggio non si muove**: guarda **{N:Commandes}**, forse è su **{N:Aucune}**, e controlla che la velocità non sia 0.",
  "**Il nemico non insegue nessuno**: **{N:Poursuit le héros (m)}** è a 0, oppure l'eroe non è impostato su **{N:Personnage de plateforme}**.",
  "**Il personaggio non sale sulla scala**: servono due caselle, **{N:Grimpe aux échelles}** su di lui e **{N:Une échelle}** sulla scala.",
 ]),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "Fai muovere le gambe del tuo eroe con [lo strumento Animazione](guide:animation), o conserva il tuo nemico già pronto in [un prefab](guide:prefab) per metterlo dieci volte."),
]
