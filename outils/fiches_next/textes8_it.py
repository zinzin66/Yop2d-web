# Testi del lotto 1 (04/12/2026) in italiano, vedi construire8.py (stessa forma di T8["en"] in textes8.py ; i {N:...} restano così).
T8 = {
 "ou-trouver": {
  "titre_page": "Dove trovo…? I pulsanti e i menu di Yop2D Next | Yop2D Next",
  "description": "Dov'è il pulsante Gioca, il Blueprint, la lingua, gli strumenti, le impostazioni del gioco, i nodi per salvare… I pulsanti e i menu di Yop2D Next, uno per uno.",
  "h1": "Dove trovo…? I pulsanti di Yop2D",
  "carte": ["Dove trovo…?", "Il pulsante Gioca, la lingua, gli strumenti, le impostazioni…"],
  "blocs": [
   ["p", "Cerchi un pulsante o un menu? Ecco dove si trova ogni cosa in Yop2D Next. I nomi in **grassetto** sono quelli che vedi sullo schermo."],
   ["tip", "Una parola che non capisci? Vedi [Le parole di Yop2D](guide:glossaire)."],
   ["h2", "Dov'è il pulsante per giocare al mio gioco?"],
   ["bloc", [["ul", [
    "In alto nell'editor della scena, alla fine della barra: **{N:Jouer}**, accanto a **{N:Blueprint}** e **{N:Menu}**. Anche il **{N:Blueprint}** ha il suo pulsante **{N:Jouer}**.",
    "Per fermare la partita: il pulsante rotondo **■**, in alto a destra dello schermo.",
    "**{N:Jouer}** avvia la scena **aperta** nell'editor, per provarla. Il gioco finito (APK, gioco web) invece comincia dalla **{N:Scène de départ du jeu}**."]]]],
   ["h2", "Dove cambio la lingua di Yop2D?"],
   ["bloc", [["ul", [
    "Nella schermata iniziale, in alto: il pulsante a forma di **globo** 🌐. Yop2D esiste in 12 lingue.",
    "Al primissimo avvio, Yop2D propone la lingua del tuo telefono.",
    "La lingua del **tuo gioco**, per i tuoi giocatori, è un'altra cosa: vedi [Un testo in più lingue](guide:faire-langues)."]]]],
   ["h2", "Dov'è il Blueprint (i nodi)?"],
   ["bloc", [["ul", [
    "Pulsante **{N:Blueprint}** in alto nell'editor della scena. Ogni scena ha il suo Blueprint.",
    "Nel Blueprint, la lista dei nodi si apre con la **freccia in alto a sinistra**. Tocca un nodo della lista: viene messo al centro.",
    "Per tornare alla scena: pulsante **{N:Scène}**."]]]],
   ["h2", "Come aggiungo un oggetto alla scena?"],
   ["bloc", [["ul", [
    "Pulsante **{N:Ajouter}** (icona **+**) in alto nell'editor.",
    "Scegli una categoria: **{N:Formes de base}**, **{N:Textes}**, **{N:Interactifs}**, **{N:Interface (HUD)}**, **{N:Éléments d'interface}**, **{N:Effets}**, **{N:Décors}**, **{N:Prefabs}**, **{N:Fichiers}**, **{N:Outils}**. In una scena 3D ci sono anche **{N:Formes 3D}**, **{N:Modèles 3D}** e **{N:Lumières}** (terreno, acqua, auto, lampade…).",
    "Puoi anche scrivere una parola nella ricerca (pulsante, joystick, testo…). Tocca l'oggetto, poi **{N:Ajouter}**.",
    "Gli ultimi oggetti aggiunti sono in **{N:Récents}**. Tocca ☆ per mettere un oggetto nei **{N:Favoris}**."]]]],
   ["h2", "Dove sono gli strumenti (musica, effetti sonori, tabelle, animazioni…)?"],
   ["bloc", [["ul", [
    "Pulsante **{N:Ajouter}** → categoria **{N:Outils}**: **{N:Animations}**, **{N:Créer une musique}**, **{N:Créer un bruitage}**, **{N:Tableaux de données}**, **{N:Retoucher une image}**, **{N:Découper une planche}**, **{N:Créer un mouvement}**, **{N:Créer un parcours}**, **{N:Créer un corps}**, **{N:Textes et dialogues}**, **{N:Journal}**…",
    "Per importare le tue immagini e i tuoi suoni: categoria **{N:Fichiers}** (**{N:Importer des images}**, **{N:Sons et musiques}**, **{N:Bibliothèque Yop2D Next}**)."]]]],
   ["h2", "Dove sono le impostazioni del gioco, «Crea il gioco» e «Condividi»?"],
   ["bloc", [["ul", [
    "Pulsante **{N:Menu}** in alto nell'editor: **{N:Réglages du jeu}** (verticale o orizzontale, icona, qualità dell'immagine…), **{N:Vérifier mon jeu}**, **{N:Journal}**, **{N:Demander à une IA}**, **{N:Créer le jeu}** (APK, Google Play, gioco web), **{N:Partager le projet (.zip)}**, **{N:Mes projets}**."]]]],
   ["h2", "Dove regolo la velocità e il salto del mio personaggio?"],
   ["bloc", [["ul", [
    "**In 2D**: tocca il personaggio, poi nell'Ispettore il pulsante **{N:⚙ Comportement de l'objet}**: righe **{N:Vitesse}** e **{N:Hauteur de saut}**.",
    "**In 3D**: tocca il personaggio. Nell'Ispettore, parte **{N:Comportement}**: **{N:Vitesse (mètres par seconde)}** e **{N:Hauteur de saut}**.",
    "Durante il gioco: nodo **{N:Changer le comportement}**. Vedi anche [Cambiare l'altezza del salto](guide:faire-hauteur-saut)."]]]],
   ["h2", "Dove sono i nodi per salvare la partita?"],
   ["bloc", [["ul", [
    "Nella lista dei nodi del **{N:Blueprint}**, categoria **{N:Variables & Inventaire}**: **{N:Sauvegarder les variables dans un fichier}**, **{N:Charger les variables depuis un fichier}**, **{N:Si une sauvegarde existe}**, **{N:Supprimer une sauvegarde}**.",
    "Oppure scrivi «salva» in **{N:Rechercher un nœud…}**.",
    "Istruzioni: [Tenere il punteggio (salvataggio)](guide:faire-sauvegarde)."]]]],
   ["h2", "Dove sono le variabili del gioco?"],
   ["bloc", [["ul", [
    "Nel pannello **{N:RESSOURCES}** dell'editor, parte **{N:VARIABLES DU JEU}**. **{N:Nouvelle variable}** ne crea una.",
    "Puoi anche crearne una dalle impostazioni di un nodo (**{N:Ajouter à une variable}**, **{N:Modifier une variable}**…): **{N:Nouvelle variable…}**.",
    "Istruzioni: [Creare e usare una variabile](guide:faire-variable)."]]]],
   ["h2", "Dove ritrovo i miei progetti?"],
   ["bloc", [["ul", [
    "Schermata iniziale → **{N:Mes projets}**. Dall'editor: **{N:Menu}** → **{N:Mes projets}**.",
    "Il tuo progetto si salva **da solo** a ogni modifica. Anche il pulsante **{N:Enregistrer}** lo salva quando vuoi."]]]],
   ["h2", "Dove trovo immagini, suoni e musiche già pronti?"],
   ["bloc", [["ul", [
    "Schermata iniziale → **{N:Bibliothèque}**, oppure nell'editor: **{N:Ajouter}** → **{N:Fichiers}** → **{N:Bibliothèque Yop2D Next}**. Puoi usarli liberamente nei tuoi giochi."]]]],
   ["h2", "Dove trovo la spiegazione di un nodo?"],
   ["bloc", [["ul", [
    "Nel **{N:Blueprint}**: pulsante **{N:Aide}** → **{N:Tous les nœuds expliqués}**.",
    "Nella lista dei nodi, **{N:Rechercher un nœud…}** cerca anche nelle descrizioni: scrivi quello che vuoi fare (saltare, suono, vita…)."]]]],
   ["h2", "Dove sono gli esempi, le guide e i modelli?"],
   ["bloc", [["ul", [
    "Schermata iniziale → **{N:Exemples de jeux}**: {N:Des jeux complets à ouvrir et à modifier}.",
    "Schermata iniziale → **{N:Apprendre}**: {N:Guides pas à pas, aide des nœuds, vidéos}.",
    "Schermata iniziale → **{N:Comment faire ?}**: {N:Sauter, tirer, ramasser, un menu pause : un petit projet par idée}."]]]],
   ["tip", "Non lo trovi? Guarda anche le [ricette «Come faccio a…?»](comment-faire.html) e [Il mio gioco non funziona](guide:depannage)."]]},

 "differences": {
  "titre_page": "Che differenza c'è tra…? I nodi che si somigliano | Yop2D Next",
  "description": "Cambiare scena o Scena successiva? Collisione A/B o Se oggetto tocca Tag? Al tocco sull'oggetto o Tenuto sull'oggetto? I nodi di Yop2D Next che si somigliano, confrontati in modo semplice.",
  "h1": "Che differenza c'è tra…?",
  "carte": ["Che differenza c'è tra…?", "I nodi che si somigliano, confrontati."],
  "blocs": [
   ["p", "Alcuni nodi si somigliano. Ecco a cosa serve ognuno, per scegliere quello giusto al primo colpo."],
   ["h2", "Cambiare scena, Andare alla scena (con il nome) o Scena successiva?"],
   ["bloc", [["ul", [
    "**{N:Changer de scène}**: scegli la scena in una lista. Il più semplice, per un pulsante «Gioca» o «Menu».",
    "**{N:Aller à la scène (par son nom)}**: **scrivi** il nome della scena, o una formula che dà quel nome (per esempio un nome tenuto in una variabile).",
    "**{N:Scène suivante}** e **{N:Scène précédente}**: la scena subito dopo (o subito prima) nella lista delle scene. Comodo per passare da un livello all'altro: mettili in ordine.",
    "**{N:Changer de scène avec transition}**: come **{N:Changer de scène}**, con un effetto (cerchio, stella, sipario…).",
    "Questi nodi chiudono la catena: quello che deve succedere dopo si regola in **{N:Au démarrage}** della nuova scena."]]]],
   ["h2", "Collisione A/B, Se oggetto tocca Tag o Uscita dalla zona?"],
   ["bloc", [["ul", [
    "**{N:Quand un objet en touche un autre}**: due oggetti precisi. Parte una volta, quando A comincia a toccare B. È anche l'evento per «entrare in una zona».",
    "**{N:Quand un objet touche un tag}**: un oggetto contro **tutta una famiglia** di oggetti (tutte le monete, tutti i nemici). L'oggetto toccato diventa **{N:L'objet impliqué (l'objet touché)}**: il nodo successivo può agire solo su di lui (distruggerlo, per esempio). Un'impostazione limita il contatto a un lato (sopra, sotto, sinistra, destra).",
    "**{N:Sortie de zone}**: il contrario: parte quando A **smette** di toccare B.",
    "Il più usato: **{N:Quand un objet touche un tag}**, per monete, nemici, spuntoni."]]]],
   ["h2", "Al tocco sull'oggetto, Fine del tocco sull'oggetto, Tenuto sull'oggetto o Dito premuto?"],
   ["bloc", [["ul", [
    "**{N:Au clic sur un objet}**: appena il dito tocca l'oggetto. Per un pulsante.",
    "**{N:Fin de clic sur un objet}**: quando il dito si **solleva** sopra l'oggetto.",
    "**{N:Doigt maintenu sur un objet}**: si ripete a ogni immagine **finché** il dito resta sull'oggetto. Per un pulsante da tenere premuto (accelerare, correre).",
    "**{N:Doigt appuyé}** e **{N:Fin de clic}**: la stessa cosa, ma **in qualsiasi punto** dello schermo.",
    "Solo l'oggetto **più davanti** sotto il dito riceve il tocco: vedi [Il mio gioco non funziona](guide:depannage)."]]]],
   ["h2", "Piccolo messaggio, finestra di avviso, Mostrare un dialogo o Dire una frase?"],
   ["bloc", [["ul", [
    "**{N:Petit message en bas de l'écran}**: qualche secondo in basso sullo schermo («+1 vita»). Niente da toccare.",
    "**{N:Afficher une fenêtre d'alerte}**: una finestra con un titolo, un messaggio e un pulsante. Il gioco può andare in pausa; il seguito parte quando il giocatore tocca il pulsante.",
    "**{N:Afficher un dialogue}**: scrive in un oggetto Testo una frase dei testi del gioco, nella lingua del giocatore.",
    "**{N:Dire une phrase}**: per le storie. Il personaggio parla in un fumetto, lettera dopo lettera, con la sua emozione; il giocatore tocca lo schermo per continuare."]]]],
   ["tip", "Per i dettagli di ogni nodo: pulsante **{N:Aide}** del **{N:Blueprint}** → **{N:Tous les nœuds expliqués}**."]]},

 "faire-plusieurs-objets": {
  "titre_page": "Come sposto più oggetti in una volta? | Yop2D Next",
  "description": "In Yop2D Next: scegliere più oggetti (riquadro tracciato con il dito), spostarli insieme, copiarli, duplicarli o regolarli tutti in una volta, in 2D e in 3D.",
  "h1": "Come sposto più oggetti in una volta?",
  "carte": ["Spostare più oggetti in una volta", "Scegliere, spostare, copiare un gruppo di oggetti."],
  "etapes": [["Scegliere", "Tocca {N:Choisir} in alto nell'editor."], ["Gli oggetti", "Traccia un riquadro con il dito, o tocca gli oggetti uno per uno."], ["Insieme", "Trascinane uno: tutto il gruppo lo segue. Poi {N:Terminé}."]],
  "blocs": [
   ["p", "Un muro fatto di 20 blocchi, una foresta, un paesaggio 3D: invece di spostarli uno per uno, **sceglili tutti** e spostali con un solo gesto."],
   ["besoin", ["una scena 2D o 3D con più oggetti."]],
   ["h2", "Scegliere gli oggetti"],
   ["bloc", [["ol", [
    "Tocca **{N:Choisir}** in alto nell'editor (accanto a **{N:Vue}**).",
    "Traccia un **riquadro** con il dito: tutti gli oggetti dentro vengono scelti.",
    "Tocca un oggetto per **aggiungerlo** alla scelta; toccalo di nuovo per **toglierlo**.",
    "**{N:Tout}**, nella barra in basso, sceglie tutti gli oggetti della scena."]]]],
   ["h2", "Spostarli e modificarli"],
   ["bloc", [["ul", [
    "Trascina **uno** degli oggetti scelti: **tutto il gruppo** si muove.",
    "Barra in basso: **{N:Copier}**, **{N:Coller}**, **{N:Dupliquer}**, **{N:Supprimer}**. In 3D ci sono anche **{N:Glisser}**, **{N:Hauteur}**, **{N:Tourner}**, **{N:Taille}** e **{N:Au sol}**.",
    "Nell'Ispettore, la parte **{N:Ensemble}** regola tutti gli oggetti in una volta: spostarli, ruotarli, cambiarne la dimensione, dare loro lo stesso tag o lo stesso colore, nasconderli o bloccarli.",
    "Quando hai finito: **{N:Terminé}**."]]]],
   ["h2", "I nodi"],
   ["p", "Nessun nodo necessario: si fa tutto nell'editor."],
   ["tip", "Per agire su tutti questi oggetti durante il gioco, dai loro lo **stesso tag** (riga **{N:Tag (famille d'objets)}**), poi scegli quel tag nei nodi: vedi [A cosa serve «Su cosa?»](guide:faire-sur-quoi)."]]},

 "faire-variable": {
  "titre_page": "Come creo e uso una variabile? | Yop2D Next",
  "description": "In Yop2D Next, senza codice: creare una variabile (punteggio, vite, soldi, nome), cambiarla con i nodi, mostrarla sullo schermo e controllarla.",
  "h1": "Come creo e uso una variabile?",
  "carte": ["Creare e usare una variabile", "Punteggio, vite, soldi: creare, cambiare, mostrare."],
  "etapes": [["Creare", "{N:VARIABLES DU JEU} → {N:Nouvelle variable}."], ["Cambiare", "{N:Ajouter à une variable} o {N:Modifier une variable}."], ["Mostrare", "{N:Modifier un texte} con =score."], ["Controllare", "{N:Si une variable…}."]],
  "blocs": [
   ["p", "Una **variabile** è una scatola con un nome, che conserva un numero o un testo durante la partita: il punteggio, le vite, i soldi, il nome del giocatore."],
   ["besoin", ["un progetto aperto in Yop2D Next."]],
   ["h2", "Passo 1: creare la variabile"],
   ["bloc", [["ol", [
    "Nel pannello **{N:RESSOURCES}**, parte **{N:VARIABLES DU JEU}**, tocca **{N:Nouvelle variable}**.",
    "**{N:Nom (sans espace)}**: per esempio **score**. Il nome comincia con una lettera, senza spazi né segni.",
    "**{N:Type}**: **{N:Nombre entier}** (punteggio, vite), **{N:Nombre à virgule}** (velocità, tempo), **{N:Texte}** (un nome), **{N:Oui / Non}** (una porta aperta o chiusa), **{N:Liste d'inventaire}** (gli oggetti raccolti).",
    "**{N:Valeur de départ}**: per esempio **0** per il punteggio, **3** per le vite. Poi **{N:Valider}**."]]]],
   ["tip", "Puoi anche creare la variabile mentre regoli un nodo: **{N:Nouvelle variable…}**, in fondo alla lista delle variabili."],
   ["h2", "Passo 2: cambiarla"],
   ["bloc", [["ul", [
    "**{N:Ajouter à une variable}**: aggiunge un numero (1 al punteggio) o ne toglie uno (−1 alle vite).",
    "**{N:Modifier une variable}**: mette un valore preciso (vite = 3 all'inizio di un livello)."]]]],
   ["h2", "Passo 3: mostrarla"],
   ["p", "Metti un oggetto testo, poi usa **{N:Modifier un texte}** con `=score`. Il segno **=** è obbligatorio: senza, il testo mostra la parola «score»."],
   ["h2", "Passo 4: controllarla"],
   ["bloc", [["ul", [
    "**{N:Si une variable…}**: per esempio, se **vies** (vite) è minore o uguale a 0 → hai perso.",
    "**{N:Quand une variable change}**: un evento che parte appena la variabile cambia."]]]],
   ["h2", "I nodi"],
   ["p", "Esempio: l'eroe raccoglie una moneta, il punteggio sale di 1 e viene mostrato."],
   ["chaine", [["ev", "{N:Quand un objet touche un tag}", "Eroe · piece"], ["→"], ["n", "{N:Ajouter à une variable}", "score · 1"], ["→"], ["n", "{N:Modifier un texte}", "TestoPunteggio · =score"]]],
   ["h2", "Prova"],
   ["p", "Tocca **{N:Jouer}** e raccogli le monete: il numero sale."],
   ["tip", "«{N:Recommencer la scène}» **non** rimette le variabili al loro valore iniziale: metti «{N:Modifier une variable}» subito prima (vedi [Il mio gioco non funziona](guide:depannage))."]]},

 "faire-sur-quoi": {
  "titre_page": "A cosa serve «Su cosa?» nelle impostazioni di un nodo? | Yop2D Next",
  "description": "In Yop2D Next: scegliere l'oggetto su cui agisce un nodo. Un oggetto con il suo nome, l'oggetto coinvolto (l'oggetto toccato), l'oggetto dell'evento o tutti gli oggetti di un tag.",
  "h1": "A cosa serve «Su cosa?» nelle impostazioni di un nodo?",
  "carte": ["A cosa serve «Su cosa?»", "Scegliere il bersaglio: il suo nome, l'oggetto toccato, un tag."],
  "etapes": [["Aprire", "Tocca il riquadro del nodo nel Blueprint."], ["Su cosa?", "Riga {N:Objet}: scegli l'oggetto bersaglio."], ["Impostazioni", "Regola quello che fa il nodo."]],
  "blocs": [
   ["p", "Quando tocchi il riquadro di un nodo nel **{N:Blueprint}**, si apre una finestra in due parti: **{N:①  Sur quoi ?}** (l'oggetto su cui agisce il nodo) e **{N:②  Réglages}** (quello che fa il nodo: velocità, durata, testo…). Se il nodo non agisce su nessun oggetto (per esempio **{N:Attendre}**), ci sono solo le impostazioni."],
   ["h2", "Le scelte della riga «Oggetto»"],
   ["bloc", [["ul", [
    "**Un oggetto con il suo nome**: il nodo agisce su quell'oggetto, e solo su quello.",
    "**{N:L'objet impliqué (l'objet touché)}**: l'oggetto che l'evento ha appena toccato, o che il giocatore ha appena toccato con il dito. Esempio: la moneta che l'eroe raccoglie, il nemico colpito da un tiro.",
    "**{N:L'objet de l'événement}**: l'oggetto scelto nell'evento stesso. In **{N:Quand un objet touche un tag}**, è quello che tocca (spesso l'eroe).",
    "**{N:L'objet sélectionné (unité choisie)}**: in un gioco a turni, l'unità che il giocatore ha scelto.",
    "**{N:Tags (tous les objets de ce tag)}**: «# ennemi» = il nodo agisce su **tutti** gli oggetti che hanno quel tag.",
    "Gli oggetti delle **altre scene** (l'HUD, per esempio) sono più in basso, divisi per scena."]]]],
   ["p", "In un **evento**, la lista propone solo nomi e tag: l'oggetto coinvolto non esiste ancora."],
   ["h2", "I nodi"],
   ["p", "Esempio: un solo nodo per **tutte** le monete. Grazie all'oggetto coinvolto, sparisce solo la moneta toccata."],
   ["chaine", [["ev", "{N:Quand un objet touche un tag}", "Eroe · piece"], ["→"], ["n", "{N:Détruire un objet}", "{N:L'objet impliqué (l'objet touché)}"], ["→"], ["n", "{N:Ajouter à une variable}", "score · 1"]]],
   ["p", "Alcuni nodi hanno una seconda riga, **{N:Objet B}**: per esempio il modello da copiare, o il bersaglio da mirare."],
   ["h2", "Prova"],
   ["p", "Metti più monete con il tag **piece**, tocca **{N:Jouer}** e raccoglile: spariscono una alla volta."],
   ["tip", "Un tag deve essere scritto esattamente uguale dappertutto (maiuscole, accenti, spazi): vedi [Il mio gioco non funziona](guide:depannage)."]]},

 "faire-choisir-comportement": {
  "titre_page": "Quale comportamento scelgo per il mio oggetto? | Yop2D Next",
  "description": "In Yop2D Next: Decorazione, Suolo / muro, Cade e rimbalza, Personaggio da piattaforme, Pattuglia, Personaggio visto dall'alto… i comportamenti degli oggetti spiegati, in 2D e in 3D.",
  "h1": "Quale comportamento scelgo per il mio oggetto?",
  "carte": ["Quale comportamento scegliere?", "Decorazione, suolo, eroe, nemico, ascensore: la scelta giusta."],
  "etapes": [["Aprire", "Tocca l'oggetto, poi {N:⚙ Comportement de l'objet}."], ["Scegliere", "Una sola scelta in {N:① COMMENT IL BOUGE ? (un seul choix)}."], ["Regolare", "Velocità, salto, comandi in {N:② SES RÉGLAGES}."]],
  "blocs": [
   ["p", "Il **comportamento** dice come un oggetto si muove da solo: un muro che non si muove, un eroe che cammina e salta, un nemico che va avanti e indietro… Non serve nessun nodo per questo."],
   ["besoin", ["una scena 2D con un oggetto (il 3D è spiegato più in basso)."]],
   ["h2", "Aprire la finestra"],
   ["p", "Tocca l'oggetto, poi nell'Ispettore il pulsante **{N:⚙ Comportement de l'objet}**. Parte **{N:① COMMENT IL BOUGE ? (un seul choix)}**:"],
   ["bloc", [["ul", [
    "**{N:Décor}**: {N:Ne bouge pas, ne gêne personne}. Una nuvola, un albero sullo sfondo.",
    "**{N:Sol / mur}**: {N:Ne bouge pas, on marche dessus, on s'y cogne}. Il suolo, le piattaforme, i muri.",
    "**{N:Tombe et rebondit}**: {N:Caisse, ballon, rocher…}",
    "**{N:Personnage de plateforme}**: {N:Marche, saute, grimpe aux échelles (vu de côté)}. Il tuo eroe, in un gioco di piattaforme.",
    "**{N:Patrouille (va-et-vient)}**: {N:Marche tout seul d'un côté puis de l'autre : idéal pour un ennemi}",
    "**{N:Personnage vu de dessus}**: {N:Va dans toutes les directions (aussi en vue iso)}. L'eroe di un gioco visto dall'alto.",
    "**{N:Glissé avec le doigt}**: {N:Le joueur le déplace en le touchant}",
    "**{N:Ascenseur (va et vient)}**: {N:Une plateforme qui bouge toute seule et emporte ce qui est posé dessus}",
    "**{N:Physique réaliste}**: {N:Chute, rebonds, poids, empilements : comme dans la vraie vie}"]]]],
   ["h2", "Le impostazioni e le caselle in più"],
   ["bloc", [["ul", [
    "**{N:② SES RÉGLAGES}**: secondo la scelta, **{N:Commandes}** (joystick o pulsanti), **{N:Vitesse}**, **{N:Hauteur de saut}**…",
    "**{N:③ IL EST AUSSI… (plusieurs choix)}**: **{N:Une échelle}**; per un suolo, anche **{N:Traversable par dessous}** e **{N:Emporte ce qui est posé dessus}**.",
    "**{N:④ ZONE DE CONTACT}**: la parte dell'oggetto che sbatte contro le cose (utile se il tuo eroe resta incastrato)."]]]],
   ["h2", "In 3D"],
   ["p", "Tocca l'oggetto. Nell'Ispettore, parte **{N:Comportement}**, riga **{N:Comment il bouge}**: **{N:Décor (solide)}**, **{N:Traversable (pièce à ramasser, zone…)}**, **{N:Personnage à la 3e personne}**, **{N:Ennemi qui patrouille (va-et-vient)}**, **{N:Ennemi qui poursuit le héros}**, **{N:Véhicule (voiture, kart… conduit au joystick)}**, **{N:Objet physique (tombe, roule, rebondit)}**, **{N:Plateforme qui bouge (va-et-vient, ascenseur)}**."],
   ["h2", "I nodi"],
   ["p", "Per cambiare il comportamento **durante il gioco** (velocità, salto…): nodo **{N:Changer le comportement}**."],
   ["tip", "{N:Les nœuds sont prioritaires : si un nœud déplace l'objet (Déplacer, Pousser, Glisser vers, Impulsion, Modifier x / y), il fait ce que le nœud dit, même si le comportement ou l'ascenseur dit autre chose.}"]]},

 "_dep": [
  ["Il mio oggetto non reagisce quando lo tocco", [
   "Solo l'oggetto **più davanti** sotto il dito riceve il tocco. Un testo, un'immagine, una zona o un pannello messo sopra lo prende al suo posto: porta il tuo oggetto davanti (**{N:Mettre devant}**) o sposta l'altro.",
   "Un oggetto dell'**HUD** passa sempre prima di quelli della scena.",
   "Un oggetto nascosto (**{N:Visible en jeu}** senza spunta, o nascosto da **{N:Visibilité}**) non riceve il tocco.",
   "In **{N:Au clic sur un objet}**, controlla l'oggetto scelto: il nome giusto, o il **# tag** giusto.",
   "Un dito posato su un joystick non conta come un tocco."]],
  ["Il mio personaggio non salta", [
   "Deve avere il comportamento **{N:Personnage de plateforme}** (pulsante **{N:⚙ Comportement de l'objet}**).",
   "Salta solo quando **sta su un suolo**: un oggetto **{N:Sol / mur}**, delle tessere solide…",
   "Se è scelto **{N:Bouton pour sauter}**, solo quel pulsante lo fa saltare. Altrimenti si salta spingendo il joystick **verso l'alto**.",
   "Se **{N:Commandes}** è su **{N:Aucune}**, sono i tuoi nodi a guidarlo: fallo saltare con **{N:Impulsion (saut)}**.",
   "In 3D: parte **{N:Comportement}** su **{N:Personnage à la 3e personne}**, e **{N:Hauteur de saut}** più grande di 0.",
   "Salto troppo piccolo? Vedi [Cambiare l'altezza del salto](guide:faire-hauteur-saut)."]],
  ["Il mio personaggio resta incastrato nei muri o negli angoli", [
   "La sua zona di contatto è probabilmente troppo grande (capelli, spada, spazio vuoto intorno al disegno).",
   "**{N:⚙ Comportement de l'objet}** → **{N:④ ZONE DE CONTACT}** → **{N:Où il se cogne}**: **{N:Sur mesure}**. Rimpicciolisci **{N:Largeur de la zone}** e **{N:Hauteur de la zone}** perché aderiscano al corpo.",
   "**{N:Décalage X de la zone}** e **{N:Décalage Y de la zone}** spostano la zona (verso i piedi, per esempio)."]],
  ["Le impostazioni della telecamera 3D non cambiano niente", [
   "La parte **{N:CAMÉRA DU HÉROS}** (**{N:Derrière le héros}**, **{N:Par ses yeux}**, **{N:Vue de dessus}**) funziona solo se la scena ha un **eroe**.",
   "Tocca il tuo personaggio. Nell'Ispettore, parte **{N:Comportement}**: **{N:Personnage à la 3e personne}** (o **{N:Véhicule (voiture, kart… conduit au joystick)}**).",
   "Senza eroe, il gioco tiene la vista dell'editor: sistemala, poi **{N:Vue}** → **{N:Utiliser cette vue pour le jeu}**."]],
  ["Un nodo non fa niente", [
   "Apri il **{N:Journal}** (**{N:Menu}** → **{N:Journal}**, o il pulsante **{N:Journal}** durante la partita): lì sono scritti i problemi dei nodi, con l'ora.",
   "Nel **{N:Blueprint}**, il pulsante **{N:Vérifier}** cerca gli errori più frequenti.",
   "Guarda **{N:①  Sur quoi ?}**: l'oggetto bersaglio esiste ancora? Un oggetto rinominato o cancellato non viene più trovato.",
   "Il nodo deve essere collegato con dei fili a un evento (vedi «Non succede niente quando gioco», più in alto)."]],
 ],
 "_dep_scene": "**{N:Jouer}**, nell'editor, avvia la scena **aperta** per provarla. Il gioco finito (APK, gioco web) comincia dalla scena segnata con ★.",
}
