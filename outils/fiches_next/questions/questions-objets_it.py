T = {
 "titre_page": "Domande sugli oggetti e sull'Ispettore | Yop2D Next",
 "description": "Visibile nel gioco, bloccato, tag, oggetto genitore, davanti / dietro, dimensione, apparizione, copie, prefab, zone, distruggere: le impostazioni degli oggetti di Yop2D Next.",
 "h1": "Domande sugli oggetti e sull'Ispettore",
 "carte": ["Domande sugli oggetti", "Tag, genitore, copie, prefab, zone, colore…"],
 "blocs": [
  ["p", "Hai messo un oggetto e ti chiedi a cosa servono le sue impostazioni? Ecco le domande più frequenti, con una risposta breve. Le impostazioni di un oggetto sono nell'**Ispettore**: tocca l'oggetto, poi apri il pannello **{N:INSPECTEUR}** (freccia in alto a destra). I nomi in **grassetto** sono quelli che vedi sullo schermo."],
  ["tip", "Una parola che non capisci? Guarda [Le parole di Yop2D](guide:glossaire). Cerchi un pulsante? Guarda [Dove trovo…?](guide:ou-trouver)."],

  ["h2", "A cosa serve « {N:Déplaçable avec le doigt (en jeu)} »?", "deplacable-doigt"],
  ["bloc", [["ul", [
    "Quando è acceso, il **giocatore** può prendere l'oggetto e trascinarlo con il dito **durante il gioco** (un pezzo di puzzle, una carta, una calamita…).",
    "È la stessa cosa del comportamento **{N:Glissé avec le doigt}** in **{N:⚙ Comportement de l'objet}**. L'oggetto si ferma contro i muri.",
    "Per reagire quando il giocatore lo prende o lo lascia: eventi **{N:Début du glissement}** e **{N:Fin du glissement}**. Guarda [Spostare un oggetto con il dito](guide:faire-glisser)."]]]],

  ["h2", "A cosa serve « {N:Verrouillé (ne bouge pas au doigt)} »?", "verrouille"],
  ["bloc", [["ul", [
    "È il **lucchetto**, a destra dell'oggetto nella lista degli oggetti del pannello **{N:RESSOURCES}**, e in alto nell'Ispettore.",
    "Quando è chiuso, l'oggetto non si muove più **nell'editor**: non puoi spostarlo o cambiarne la dimensione con il dito per sbaglio. Comodo per uno sfondo o un grande scenario.",
    "Ha una cornice arancione quando lo scegli. Non cambia **niente nel gioco**. Tocca di nuovo il lucchetto per sbloccarlo."]]]],

  ["h2", "A cosa serve « {N:Visible en jeu} »?", "visible-en-jeu"],
  ["bloc", [["ul", [
    "Quando è spento, l'oggetto c'è, ma è **nascosto** quando il gioco parte. Nell'editor è solo più chiaro. È anche l'**occhio** a destra dell'oggetto nella lista degli oggetti.",
    "Per mostrarlo durante il gioco: nodo **{N:Visibilité}** (Visibile = sì). Per animarlo nello stesso momento, guarda « far apparire un oggetto dolcemente » più sotto.",
    "Un modello nascosto serve spesso per fare delle **copie**: le copie sono visibili. Guarda [Nascondere e mostrare un oggetto](guide:faire-cacher-montrer)."]]]],

  ["h2", "Che cos'è un tag (famiglia di oggetti)?", "tag"],
  ["bloc", [["ul", [
    "Una **parola** che dai a più oggetti per sceglierli **tutti insieme**: « nemico », « moneta », « muro ». Si mette nell'Ispettore, parte **{N:Pour les nœuds (tag, parent)}**, riga **{N:Tag (famille d'objets)}**.",
    "Nei nodi, scegli « # nemico » invece di un oggetto: **{N:Quand un objet touche un tag}**, **{N:Détruire par tag}**, **{N:Pour chaque objet (d'un tag)}**…",
    "Un oggetto può avere più tag, separati da virgole: « nemico, volante ». Le **copie** tengono il tag del loro modello.",
    "Durante il gioco, **{N:Donner un tag (famille d'objets)}** ne dà uno nuovo. Guarda [Capire « Su cosa? »](guide:faire-sur-quoi)."]]]],

  ["h2", "A cosa serve « {N:Objet Parent} »?", "objet-parent"],
  ["bloc", [["ul", [
    "L'oggetto diventa il **figlio** di un altro: quando il genitore si muove, il figlio lo **segue**, nell'editor e nel gioco. Esempi: un nome o una barra della vita sopra un personaggio, una spada nella sua mano.",
    "Ispettore, parte **{N:Pour les nœuds (tag, parent)}**, riga **{N:Objet Parent}**: scegli il genitore (**{N:Aucun}** per staccarlo).",
    "Più veloce: nella lista degli oggetti, **tieni premuto** l'oggetto, poi trascinalo sul suo genitore.",
    "Quando il genitore viene distrutto, i suoi figli spariscono con lui. Il figlio segue la **posizione** del genitore (non la sua rotazione)."]]]],

  ["h2", "Come metto un oggetto davanti a un altro?", "devant-derriere"],
  ["bloc", [["ul", [
    "Ispettore, parte **{N:Position et taille}**, riga **{N:Devant / derrière (Z)}**: **{N:Devant}** lo mette davanti a tutti gli altri, **{N:Derrière}** dietro a tutti gli altri.",
    "Il numero in mezzo è il suo posto: **più è grande, più l'oggetto è davanti**.",
    "Durante il gioco: nodo **{N:Mettre devant / derrière}** (più grande = davanti).",
    "Gli oggetti dell'**{N:Interface (HUD)}** (pulsanti, punteggio) restano sempre davanti alla scena."]]]],

  ["h2", "Come attacco un pulsante al bordo dello schermo?", "coller-bord"],
  ["bloc", [["ol", [
    "Vai in **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}** e scegli **{N:Remplir}** (il gioco usa tutto lo schermo, senza bande nere).",
    "Tocca il pulsante, poi nell'Ispettore apri **{N:Avancé (contour, écran)}** → **{N:Coller au bord de l'écran}**.",
    "Tocca la freccia del bordo o dell'angolo che vuoi (↖ ↑ ↗ ← → ↙ ↓ ↘). « · » = non si sposta.",
    "Su un telefono più lungo del tuo gioco, il pulsante resta attaccato a quel bordo. I suoi figli lo seguono."]]]],

  ["h2", "Come cambio l'immagine di un oggetto?", "changer-image"],
  ["bloc", [["ul", [
    "Nell'editor: tocca l'oggetto immagine, poi nell'Ispettore, parte **{N:Réglages de l'objet}**: **{N:Changer l'image…}**. **{N:Retoucher l'image…}** apre lo strumento per ritoccare (gomma, sfondo trasparente…).",
    "Durante il gioco: nodo **{N:Changer l'image}** (per esempio una porta chiusa che diventa aperta).",
    "Per un'immagine che si muove (camminare, saltare): le animazioni. Guarda [Animare con il movimento](guide:faire-animations)."]]]],

  ["h2", "Come cambio la dimensione senza deformare?", "taille-proportions"],
  ["bloc", [["ul", [
    "Ispettore, parte **{N:Position et taille}**: tocca la piccola **catena** alla fine della riga **{N:Taille}** (**{N:Garder les proportions}**). Compare il messaggio **{N:Proportions gardées}**.",
    "Cambia la larghezza: l'altezza segue da sola, l'immagine non viene schiacciata.",
    "Più oggetti scelti con **{N:Choisir}**: la riga **{N:Taille %}** li ingrandisce tutti insieme (200 = due volte più grande).",
    "Durante il gioco: nodo **{N:Agrandir / rétrécir}**, con lo **stesso** numero per la dimensione orizzontale e la dimensione verticale."]]]],

  ["h2", "Come faccio apparire un oggetto dolcemente?", "apparition-douce"],
  ["bloc", [["ul", [
    "Ispettore → **{N:Avancé (contour, écran)}** → **{N:Apparition / disparition animée}**: **{N:Fondu}**, **{N:Glisse depuis le haut}** (o dal basso, da sinistra, da destra), **{N:Grandit}**, **{N:Grandit avec un rebond}**. Regola anche la **{N:Durée (secondes)}**.",
    "L'animazione parte quando un nodo **mostra o nasconde** l'oggetto (**{N:Visibilité}**, per esempio). Con **{N:Aussi au début de la scène}**, parte anche all'inizio.",
    "Un altro modo: il nodo **{N:Fondu}** cambia la trasparenza dolcemente (0 = invisibile, 1 = normale).",
    "Questa impostazione esiste per gli oggetti **2D**."]]]],

  ["h2", "Come do dei punti vita a un oggetto?", "points-de-vie"],
  ["bloc", [["ul", [
    "**In 3D**: Ispettore, parte **{N:Vie}** → **{N:Points de vie (0 = aucun)}**. **{N:Au-dessus de lui (pendant le jeu)}** può mostrare la sua **{N:Barre de vie}**, **{N:Son nom}**, o **{N:Son nom et sa barre de vie}**. Il nodo **{N:Enlever des points de vie}** li abbassa; a zero, parte **{N:Quand un objet n'a plus de vie}** e l'oggetto sparisce.",
    "**In 2D**: questa riga non è nell'Ispettore. All'inizio, usa **{N:Donner de la vie à l'objet}**, poi **{N:Infliger des dégâts}** a ogni colpo (uscite « ancora vivo » e « niente più vita ») e **{N:Soigner}** per una pozione. Anche **{N:Enlever des points de vie}** funziona con questa vita. C'è una sola vita: quando arriva a zero, parte anche **{N:Quand un objet n'a plus de vie}** (anche con **{N:Infliger des dégâts}** o **{N:Zone de coup (combat)}**).",
    "Per la vita dell'**eroe** con una barra sullo schermo: [Fare una barra della vita](guide:faire-barre-vie) o [3 vite](guide:faire-vies)."]]]],

  ["h2", "Come do un suono a un oggetto (cascata, fuoco)?", "son-objet"],
  ["bloc", [["ul", [
    "**In 3D**: Ispettore, parte **{N:SON AUTOUR DE LUI}** → **{N:Son en boucle}**: scegli un suono del progetto. Regola **{N:S'entend jusqu'à (mètres)}** e **{N:Volume (%)}**.",
    "Durante il gioco, il suono va in loop dove c'è l'oggetto: più forte quando ti avvicini. Per un suono suonato una volta sola nello stesso posto: **{N:Jouer un son à cet endroit (3D)}**.",
    "**In 2D**, questa impostazione non esiste: usa i nodi **{N:Jouer un son}** e **{N:Jouer la musique}**. Guarda [Musica in loop](guide:faire-musique)."]]]],

  ["h2", "Come faccio brillare un oggetto?", "briller"],
  ["bloc", [["ul", [
    "**In 2D**: nodo **{N:Halo lumineux}** (colore e dimensione del bagliore), per esempio su un bonus. Per una vera luce che illumina intorno (torcia, lanterna): **{N:Source de lumière (torche, lanterne…)}**.",
    "**In 3D**, per una forma (cubo, palla…): Ispettore, parte **{N:Matière}** → **{N:Brille (éclaire autour de lui)}**: brilla con il suo colore (cristallo, sfera magica).",
    "Il nodo **{N:Mélange des couleurs (effet lumineux)}** su « Schiarire » dà anche un effetto di luce a una fiamma. Guarda [La notte e una lampada](guide:faire-nuit-lampe)."]]]],

  ["h2", "A cosa serve una « {N:Zone} »?", "zone"],
  ["bloc", [["ul", [
    "Un rettangolo **invisibile nel gioco** che serve a **sentire un contatto**: un traguardo, una trappola, una porta d'uscita. Pulsante **{N:Ajouter}** → **{N:Formes de base}** → **{N:Zone}**.",
    "Quando un oggetto ci entra: evento **{N:Quand un objet en touche un autre}** (A = l'eroe, B = la zona). Quando esce: **{N:Sortie de zone}**.",
    "Dai un tag a più zone (« trappola ») per controllarle tutte con **{N:Quand un objet touche un tag}**.",
    "Non blocca nessuno. Per un muro di forma libera, guarda la domanda seguente."]]]],

  ["h2", "A cosa serve « {N:Zone à plusieurs points} »?", "zone-plusieurs-points"],
  ["bloc", [["ul", [
    "Un **muro** o un **recinto** della forma che vuoi (una collina, una grotta, la riva di un lago). **{N:Ajouter}** → **{N:Formes de base}** → **{N:Zone à plusieurs points}**.",
    "Trascina i cerchietti per cambiare la forma; tocca il cerchietto piccolo tra due punti per aggiungerne uno. Spegni **{N:Déplacer}** nella barra in alto per vedere i cerchietti.",
    "Il pulsante della modalità passa da **{N:Mode : interdit d'entrer (mur)}** a **{N:Mode : interdit de sortir (enclos)}**. L'eroe e i nemici rispettano il limite. Ci si può anche appoggiare e camminare sopra, come su un terreno (una collina); la **{N:Patrouille (va-et-vient)}** si gira al suo bordo invece di cadere.",
    "Nel gioco è invisibile. Per farne un terreno che si vede: **{N:Terrain : invisible en jeu  (touche pour le remplir)}**."]]]],

  ["h2", "Che cos'è un prefab?", "prefab"],
  ["bloc", [["ul", [
    "Una **scena messa come un solo oggetto** in un'altra scena: un nemico, un pulsante, una casa… fatto **una volta**, messo **dappertutto**.",
    "**{N:Ajouter}** → **{N:Prefabs}** → **{N:Prefab (une scène posée ici)}**: scegli la scena da mettere, oppure **{N:Nouvelle scène vide pour ce prefab}**.",
    "**{N:Modifier sa scène}** (Ispettore) apre la sua scena: **{N:Ce que tu changes dans sa scène change tous ses exemplaires.}** I suoi nodi funzionano in ogni copia.",
    "Durante il gioco: **{N:Placer une copie d'une scène}** ne mette una nuova, **{N:Détruire les copies d'une scène}** le toglie."]]]],

  ["h2", "Come do valori diversi a ogni copia di un prefab?", "prefab-valeurs"],
  ["bloc", [["ul", [
    "Nell'Ispettore di un prefab, la parte **{N:VALEURS DE CET EXEMPLAIRE}** ti fa cambiare il valore di partenza delle variabili **della sua scena**.",
    "Ma Yop2D Next non sa ancora **creare** queste variabili di scena: questa parte compare solo per un progetto importato dal vecchio Yop2D che ne aveva.",
    "Nel frattempo: per una copia davvero diversa (più veloce, di un altro colore), copia la sua scena con **{N:Dupliquer la scène}**, cambia la copia, e metti questo nuovo prefab."]]]],

  ["h2", "Come creo delle copie di un oggetto durante il gioco?", "creer-copies"],
  ["bloc", [["ul", [
    "Metti un oggetto **modello** (spesso nascosto: **{N:Visible en jeu}** spento), poi scegli uno di questi 4 nodi:",
    "**{N:Créer un objet}**: copia l'oggetto della riga **{N:Objet}** e lo mette alla posizione X, Y. Comodo per copiare **{N:L'objet impliqué (l'objet touché)}**.",
    "**{N:Créer une copie de l'objet}**: la stessa cosa, ma il modello si sceglie in **{N:Objet B}**. Esempio: un sasso che cade in un posto a caso, X = `random(0, 800)`.",
    "**{N:Faire apparaître une copie sur un objet}**: niente X, Y. La copia dell'**{N:Objet B}** (il modello) appare in **mezzo** all'oggetto A (un cannone, una porta), girata come lui.",
    "**{N:Placer une copie d'une scène}**: copia tutta una **scena** (un prefab) con i suoi oggetti e i suoi nodi, in X, Y. Toglile con **{N:Détruire les copies d'une scène}**."]],
   ["ul", [
    "Con i primi 3, la copia diventa **{N:L'objet impliqué (l'objet touché)}**: il nodo dopo può regolarla (velocità, animazione…). È visibile e davanti agli altri.",
    "La copia ha **un altro nome** rispetto al modello ma tiene il suo **tag**: per farla reagire (contatto, tocco), scegli il tag (« # nemico »), non il nome.",
    "Per lanciare un proiettile c'è anche **{N:Tirer un objet}**: guarda [Sparare](guide:faire-tirer). Per nemici che continuano ad arrivare: [Far apparire dei nemici](guide:faire-apparitions)."]]]],

  ["h2", "Come distruggo un oggetto (o tutti i nemici)?", "detruire"],
  ["bloc", [["ul", [
    "Un oggetto: **{N:Détruire un objet}**. Dopo un contatto, scegli **{N:L'objet impliqué (l'objet touché)}** per distruggere la moneta o il nemico che è stato toccato.",
    "Tutti gli oggetti di una famiglia: **{N:Détruire par tag}** (per esempio il tag « nemico » per una bomba).",
    "Più tardi: **{N:Détruire l'objet après un délai (secondes)}** (un'esplosione che sparisce dopo 0,5 secondi).",
    "I suoi figli (**{N:Objet Parent}**) spariscono con lui. Le copie di un prefab: **{N:Détruire les copies d'une scène}**."]]]],

  ["h2", "Come arrotondo gli angoli?", "arrondir-angles"],
  ["bloc", [["ul", [
    "Un **elemento dell'interfaccia** (pulsante, pannello, lista…): Ispettore → **{N:Réglages et style…}** → **{N:Forme}**: **{N:Coins arrondis}**, poi **{N:Arrondi des coins}**. Ci sono anche **{N:Pilule}** e **{N:Rond}**.",
    "Una **{N:Zone à plusieurs points}** (collina, rampa): Ispettore → **{N:Arrondir les angles…}**: **{N:Un peu (petite courbe)}**, **{N:Moyen}** o **{N:Beaucoup (grande courbe, rampe)}**.",
    "Una semplice **immagine** non si può arrotondare in Yop2D Next: preparala già arrotondata (con gli angoli trasparenti) prima di importarla."]]]],

  ["h2", "Come cambio il colore di un oggetto nel gioco?", "changer-couleur"],
  ["bloc", [["ul", [
    "Una **forma** (quadrato, cerchio), un **testo** o un pulsante: nodo **{N:Modifier la couleur}**. Scrivi un nome (rosso, verde, blu, giallo, nero, bianco…) o un codice come `#FF8800`.",
    "Un'**immagine**: **{N:Modifier la couleur}** la tinge del colore scelto (bianco = i suoi veri colori). Usa **{N:Filtre de couleur}** (bianco e nero, seppia, inversione; « Nessuno » per tornare indietro), oppure **{N:Couleur d'équipe (remplace le rose du dessin)}** per colorare una parte del disegno.",
    "Per renderlo trasparente: **{N:Fondu}** o **{N:Transparence}**."]]]],

  ["h2", "Come faccio lampeggiare un oggetto (quando viene colpito)?", "clignoter"],
  ["bloc", [["ul", [
    "Nodo **{N:Clignoter}**: scegli l'oggetto, la velocità e la durata **in millisecondi** (1000 = 1 secondo; 0 = senza fine). Un altro **{N:Clignoter}** impostato per fermarsi lo ferma.",
    "Lampeggiare **non** lo rende invincibile da solo. Per questo: una variabile « invincibile » messa a 1 quando viene colpito, **{N:Attendre}** 1 secondo, poi rimessa a 0.",
    "Prima di togliere una vita, **{N:Si une variable…}** controlla che « invincibile » valga 0. Guarda [3 vite](guide:faire-vies)."]]]],

  ["h2", "Come giro un'immagine (guardare a sinistra)?", "retourner-image"],
  ["bloc", [["ul", [
    "Un **personaggio** che si muove con **{N:⚙ Comportement de l'objet}** (**{N:Personnage de plateforme}**, **{N:Patrouille (va-et-vient)}**, **{N:Personnage vu de dessus}**) si gira **da solo**. Devi solo dire da che parte guarda il tuo disegno: **{N:Son image regarde}** **{N:à gauche}** o **{N:à droite}**.",
    "Altrimenti: nodo **{N:Effet miroir (retourner)}** (Orizzontale = sinistra / destra, Verticale = su / giù). Impostazione **{N:Sens}**: « Inverti (cambia ogni volta) » gira l'immagine ogni volta (due volte = torna com'era); « Capovolto » la mette sempre al contrario; « Al dritto (normale) » la rimette com'era.",
    "Per scegliere un lato preciso, **{N:Modifier une propriété}**: la dimensione orizzontale a -1 (girata) o a 1 (normale)."]]]],

  ["h2", "Come faccio girare un oggetto senza fermarsi?", "tourner-continu"],
  ["bloc", [["ul", [
    "Nodo **{N:Faire tourner l'objet en continu}**, per esempio in **{N:Au démarrage}**: velocità in gradi al secondo (360 = un giro al secondo, negativo = nell'altro senso, 0 = fermo). Una sega, una ruota, un'elica.",
    "**In 3D**, per una moneta o un bonus: Ispettore → **{N:Tourne sur lui-même (degrés par seconde)}** (oggetto di scenario o che si attraversa). Per girare di un angolo preciso: **{N:Tourner (3D)}**.",
    "La rotazione si ferma quando il gioco è in pausa."]]]],

  ["h2", "Come attacco un oggetto a un altro nel gioco?", "accrocher"],
  ["bloc", [["ul", [
    "Perché un oggetto ne **segua** un altro: **{N:Lier deux objets}** (A = quello che segue, B = quello che viene seguito). È l'**{N:Objet Parent}** dell'Ispettore, ma durante il gioco. A segue B quando si muove **e quando gira**. Per staccarlo: lo stesso nodo, impostazione **Azione** = « Stacca: A non segue più nessuno ».",
    "Con la **fisica** (pendolo, ponte, corda, macchina): **{N:Relier deux objets}** in 2D (i due oggetti hanno il comportamento fisico), **{N:Attacher deux objets (3D)}** in 3D; **{N:Couper une liaison}** o **{N:Détacher (3D)}** per staccare.",
    "**In 3D**, una spada o una torcia nella mano di un personaggio animato: **{N:Accrocher à une main (3D)}**."]]]],

  ["tip", "Non lo trovi? Guarda le [schede « Come fare? »](comment-faire.html) e [Il mio gioco non funziona](guide:depannage)."]]}
