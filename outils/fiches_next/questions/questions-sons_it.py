T = {
 "titre_page": "Domande su suoni, musica e video | Yop2D Next",
 "description": "Creare la tua musica e i tuoi effetti sonori, fermare o cambiare la musica, un pulsante per togliere l'audio, un video nel gioco: le risposte per Yop2D Next.",
 "h1": "Domande su suoni, musica e video",
 "carte": ["Suoni, musica e video", "Creare musica ed effetti sonori, togliere l'audio, aggiungere un video…"],
 "blocs": [
  ["p", "Risposte brevi alle domande su **suoni**, **musica** e **video** in Yop2D Next. I nomi in **grassetto** sono quelli che vedi sullo schermo."],
  ["tip", "Una parola che non capisci? Guarda [Le parole di Yop2D](guide:glossaire)."],
  ["h2", "Come creo la mia musica?", "creer-musique"],
  ["bloc", [["ol", [
   "Tocca **{N:Ajouter}** → **{N:Outils}** → **{N:Créer une musique}**.",
   "Tocca **{N:Bloc}** (icona **+**): blocchi già pronti (calmo, azione, mistero…) per la **{N:Mélodie}**, gli **{N:Accords}**, la **{N:Ligne de basse}** e la **{N:Batterie}**. Tocca ▶ per ascoltare, poi tocca il nome di un blocco per prenderlo: va in **{N:Mes blocs}**, già scelto.",
   "Tocca un quadratino sulla sua traccia: il blocco viene messo lì. Per metterne un altro, toccalo in **{N:Mes blocs}**. Tocca **{N:Écouter}** per sentire il risultato.",
   "Vuoi scrivere le tue note? **{N:Créer mon propre bloc…}**, oppure **{N:Modifier le bloc}** per cambiare un blocco (il pulsante **{N:Propose-moi une idée}** ti aiuta).",
   "Tocca **{N:Créer le son}**: dagli un nome, e la musica va nei suoni del progetto. Suonala con il nodo **{N:Jouer la musique}** (guarda [Musica di sottofondo in loop](guide:faire-musique))."]]]],
  ["h2", "Come uso le musiche già pronte?", "musiques-toutes-faites"],
  ["bloc", [["ul", [
   "In **{N:Créer une musique}**: pulsante **{N:Ouvrir}** → **{N:Musiques toutes faites (à modifier)…}**. La prima volta serve internet.",
   "Tocca ▶ per ascoltare, oppure tocca una musica per aprirla. Cambia quello che vuoi, poi tocca **{N:Créer le son}**.",
   "Senza internet: **{N:Ajouter}** → **{N:Fichiers}** → **{N:Sons et musiques}** → **{N:Bibliothèque Yop2D Next}**, famiglia **{N:Musiques}**.",
   "La tua musica (.ogg, .mp3, .wav): **{N:Sons et musiques}** → **{N:Importer des sons}**."]]]],
  ["h2", "Come fermo o cambio la musica?", "arreter-changer-musique"],
  ["bloc", [["ul", [
   "Per fermarla: nodo **{N:Arrêter la musique}** (per esempio nella schermata di game over).",
   "Per cambiarla: un altro **{N:Jouer la musique}** con un'altra musica. Suona una sola musica alla volta: la nuova prende il posto della vecchia.",
   "La musica continua quando cambi scena. Se la scena dopo tiene la stessa musica, non rimettere **{N:Jouer la musique}**: ricomincerebbe dall'inizio.",
   "**{N:Mettre le jeu en pause}** mette in pausa anche la musica; **{N:Reprendre le jeu}** la fa ripartire dallo stesso punto."]]]],
  ["h2", "Come faccio un pulsante « Audio spento »?", "bouton-son-coupe"],
  ["bloc", [["ul", [
   "Nodo **{N:Volume général}** (categoria **{N:Audio}**): **0** = tutti i suoni del gioco tacciono, **100** = volume normale. Metti un **{N:Interrupteur}** (**{N:Ajouter}** → **{N:Éléments d'interface}**) e salva il suo valore in una variabile, per esempio **suono**.",
   "Nodi: **{N:Quand un élément d'interface change}** → **{N:Si une variable…}** (suono vale almeno 1) → **{N:Volume général}** **100**; altrimenti → **{N:Volume général}** **0**.",
   "**{N:Volume général}** spegne tutto in una volta: musica, effetti sonori, voci e video. Senza interruttore: due pulsanti 🔇 / 🔊 con **{N:Au clic sur un objet}** → **{N:Volume général}** **0** (o **100**).",
   "Ricetta passo passo: [Un interruttore ON / OFF](guide:faire-interrupteur). Per una schermata delle opzioni: [Una schermata delle impostazioni](guide:faire-reglages)."]]]],
  ["h2", "Come creo un effetto sonoro (laser, salto, esplosione)?", "creer-bruitage"],
  ["bloc", [["ol", [
   "Tocca **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un bruitage}**.",
   "A sinistra, **{N:Tout prêts (réglables à fond)}**: **{N:Laser}**, **{N:Saut}**, **{N:Pièce}**, **{N:Explosion}**… Tocca un suono: lo senti subito. **{N:Au hasard}** ne inventa uno.",
   "A destra, cambia le impostazioni (altezza, durata, eco…): il suono si risente dopo ogni modifica.",
   "Tocca **{N:Enregistrer}** e dagli un nome: l'effetto sonoro va nei suoni del progetto. Suonalo con **{N:Jouer un son}** (guarda [Un effetto sonoro al contatto](guide:faire-bruitage))."]]]],
  ["h2", "Come faccio un suono più forte da vicino?", "son-plus-fort-de-pres"],
  ["bloc", [["ul", [
   "**In 3D**, un suono in loop (cascata, fuoco da campo): tocca l'oggetto, poi nell'Ispettore, parte **{N:SON AUTOUR DE LUI}**, scegli un **{N:Son en boucle}** e regola **{N:S'entend jusqu'à (mètres)}**.",
   "**In 3D**, un suono suonato una volta sola (un'esplosione lontana, una porta che cigola): nodo **{N:Jouer un son à cet endroit (3D)}**. È più forte quando la telecamera è vicina.",
   "**In 2D** anche: tocca l'oggetto, poi nell'Ispettore, parte **{N:Avancé (contour, écran)}** → **{N:Son en boucle}**, e regola **{N:S'entend jusqu'à (pixels)}**. Il suono è più forte quando l'oggetto è vicino al centro dello schermo."]]]],
  ["h2", "Come metto un video nel mio gioco?", "mettre-video"],
  ["bloc", [["ol", [
   "In una scena 2D, tocca **{N:Ajouter}** → **{N:Décors}** → **{N:Vidéo}**. In una scena 3D: **{N:Ajouter}** → **{N:Effets}** → **{N:Écran vidéo}** (uno schermo in piedi nella scena).",
   "Nell'Ispettore, tocca la riga **{N:Vidéo}** → **{N:Importer une vidéo de la tablette…}** (meglio .mp4). Yop2D la prepara: può volerci un momento.",
   "La casella **{N:Commence toute seule au début de la scène}** è già spuntata. Puoi anche spuntare **{N:En boucle}** o **{N:Sans le son}**. Per una scena animata, allarga l'oggetto su tutto lo schermo del gioco.",
   "Nodi: **{N:Jouer la vidéo}**, **{N:Mettre la vidéo en pause}**, **{N:Arrêter la vidéo}**. Dopo l'introduzione: **{N:Quand la vidéo est finie}** → **{N:Changer de scène}**."]]]],
  ["tip", "Per far partire la musica all'inizio del gioco: [Musica di sottofondo in loop](guide:faire-musique). Per un suono quando tocchi un oggetto: [Un effetto sonoro al contatto](guide:faire-bruitage)."]
 ]
}
