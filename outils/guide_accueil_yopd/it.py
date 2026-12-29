"""Guide « L'écran d'accueil » (YopNext), en italien. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "La schermata iniziale di YopNext"
MENU = "La schermata iniziale"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "La prima schermata di YopNext: ritrovare i progetti, creare un gioco, aprire un esempio, installare un modulo e regolare la lingua o la grandezza dei pulsanti."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, a partire dalla versione di prova 254. Le schermate sono in inglese."
PIED = "YopNext · La schermata iniziale"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "È la prima schermata di YopNext. In alto ci sono 3 schede: **{N:Mes projets}**, **{N:Exemples}** e **{N:Modules}**. A sinistra scegli; a destra vedi i dettagli e i pulsanti."),
 ('img', 'accueil_1.jpg', "La scheda {N:Mes projets}: i progetti a sinistra, il progetto scelto a destra"),

 ('h2', "{N:Mes projets}", 'projets'),
 ('p', "Tocca un progetto per sceglierlo. Toccalo ancora per aprirlo. A destra:"),
 ('ul', [
  "**{N:Ouvrir}**: modificare il progetto. **{N:▶  Jouer}**: avviare subito il gioco.",
  "**{N:Renommer...}**: cambiare il nome.",
  "**{N:Dupliquer}**: fare una copia, utile prima di un grande cambiamento.",
  "**{N:Copies...}**: YopNext conserva da solo le ultime 3 versioni, una ogni 10 minuti di lavoro. Tocca **{N:Revenir à cette version}** per ritrovare una vecchia versione.",
  "**{N:Supprimer}**: YopNext chiede prima se sei sicuro.",
  "**{N:Importer (zip)...}**, in alto: aggiungere un progetto YopNext ricevuto in un file .zip.",
 ]),
 ('att', "Un progetto eliminato sparisce **per sempre**, con le sue copie."),

 ('h2', "{N:Nouveau projet}", 'nouveau'),
 ('ol', [
  "Tocca **{N:+ Créer un projet...}**, in alto.",
  "Scrivi il nome del tuo gioco.",
  "Scegli la prima scena: **2D**, **3D** o **{N:Novel}** (una storia con scelte).",
  "Scegli lo schermo, **{N:Paysage (couché)}** o **{N:Portrait (debout)}**, poi tocca **{N:Créer}**.",
 ]),
 ('img', 'accueil_2.jpg', "La finestra {N:Nouveau projet}"),
 ('tip', "Hai sbagliato schermo? Si cambia più tardi, nel progetto: **{N:Projet}** → **{N:Écran du jeu...}**"),

 ('h2', "{N:Exemples}", 'exemples'),
 ('p', "Giochi e demo già pronti, da aprire per giocare o per vedere come funzionano."),
 ('img', 'accueil_3.jpg', "La scheda {N:Exemples}: a destra, l'esempio scelto"),
 ('ol', [
  "Trova un esempio con i filtri o con **{N:Chercher}**.",
  "Toccalo per leggere la descrizione, poi tocca **{N:Ouvrir}**. Se serve, viene scaricato.",
  "La tua copia ora è in **{N:Mes projets}**: puoi cambiare tutto.",
 ]),
 ('tip', "Un ✓ indica gli esempi già sul tuo dispositivo. **{N:Ouvrir}** riapre la tua copia; **{N:Nouvelle copie}** riparte dall'esempio originale."),

 ('h2', "{N:Modules}", 'modules'),
 ('p', "Altre immagini, suoni e strumenti per i tuoi giochi. Installi solo ciò che ti serve, e YopNext resta leggero."),
 ('img', 'accueil_4.jpg', "La scheda {N:Modules}: la dimensione è scritta sotto ogni nome"),
 ('ol', [
  "Tocca un modulo, poi **{N:Installer}**.",
  "Nel tuo progetto, vai in **{N:Outils}** → **{N:Assets...}** → **{N:Bibliothèque YopNext}**. Gli strumenti musicali sono in **{N:Outils}** → **{N:Musique...}**",
  "Prendi ciò che ti serve: viene copiato nel tuo progetto.",
 ]),
 ('tip', "Puoi eliminare un modulo per guadagnare spazio: i tuoi progetti conservano ciò che usano già."),

 ('h2', "{N:Réglages} ⚙", 'reglages'),
 ('p', "Tocca la rotella ⚙, in alto a destra."),
 ('img', 'reglages/{langue}.png', "La finestra {N:Réglages}"),
 ('ul', [
  "**{N:Langue}**: 13 lingue tra cui scegliere. Vedi [Scegliere la lingua](guide:langue).",
  "**{N:Taille}**: **{N:Petite}**, **{N:Normale}**, **{N:Grande}** o **{N:Très grande}**, per regolare la grandezza dei testi e dei pulsanti di YopNext. **{N:Petite}** lascia più spazio al tuo gioco: è pensata per il PC. I tuoi giochi non cambiano.",
  "**{N:Statistiques anonymes}**: togli la spunta se non vuoi inviarle.",
  "**{N:Guides}** e **Discord**: leggere le guide o fare una domanda.",
 ]),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**L'elenco degli esempi è quasi vuoto**: serve Internet. Controlla la connessione, poi tocca ↻.",
  "**«{N:Mettez YopNext à jour}» è scritto in rosso**: questo esempio richiede una versione di YopNext più recente della tua.",
  "**I testi sono troppo piccoli**: tocca ⚙, poi scegli **{N:Grande}** in **{N:Taille}**.",
  "**Il progetto si è rovinato dopo un errore**: sceglilo, poi tocca **{N:Copies...}**",
 ]),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "Per regolare la tua prima scena, leggi [Le impostazioni della scena](guide:scene). Per far muovere il tuo eroe, leggi [Il comportamento di un oggetto](guide:comportement)."),
]
