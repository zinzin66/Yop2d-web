"""Guide « YopNext sur PC » (YopNext), langue : it. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "YopNext su PC (Windows): installarlo ed esportare in .exe"
MENU = "YopNext su PC"
SOUS_TITRE = "Guida · versione Windows"
DESCRIPTION = "YopNext esiste anche per i PC con Windows 10 e 11: installa la versione PC, passa un progetto dal tablet al PC ed esporta il tuo gioco in .exe."
DEPUIS = "ℹ️ Per YopNext su Windows, a partire dalla versione di prova Windows 11."
PIED = "YopNext · YopNext su PC"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "È lo stesso YopNext di Android, con il mouse e uno schermo grande. Puoi iniziare un gioco sul tablet e continuarlo sul PC. La versione PC sa anche creare un gioco per Windows, in un solo file **.exe**."),
 ('tip', "La versione PC migliora a ogni versione di prova. Ricordati di conservare una copia dei tuoi progetti."),

 ('h2', "Installare YopNext", 'installer'),
 ('ol', [
  "Controlla il tuo PC: serve Windows 10 o 11, a 64 bit.",
  "Scarica la versione Windows (un file zip) dalla [pagina di YopNext](accueil:essai).",
  "Fai clic destro sullo zip, poi «Estrai tutto». Non avviare YopNext da dentro lo zip.",
  "Apri la cartella `YopNext`, poi fai doppio clic su `YopNext.exe`.",
 ]),
 ('tip', "Lascia `YopNext.pak` accanto a `YopNext.exe`: YopNext ne ha bisogno per avviarsi."),

 ('h2', "Mouse e tastiera", 'souris'),
 ('ul', [
  "**La rotella**: zoom, nella scena e nella pagina dei nodi.",
  "**Il tasto destro o centrale, tenuto premuto**: spostare la vista della scena.",
  "**Il tasto F11**: entrare o uscire dallo schermo intero.",
  "**Il tasto Esc**: ferma il gioco che stai provando. Nell'editor chiude ciò che è aperto, una cosa alla volta: un menu, poi una finestra.",
  "**Ctrl + Z e Ctrl + Y**: annullare e rifare.",
  "**Importare un'immagine o un suono**: si apre la solita finestra di Windows per scegliere il file.",
 ]),

 ('h2', "Dal tablet al PC", 'passer'),
 ('p', "Un progetto passa da un dispositivo all'altro in un file zip."),
 ('ol', [
  "Sul tablet: **{N:Projet}** → **{N:Partager le projet (zip)...}** → **{N:Exporter le projet (zip)}**.",
  "Copia il file zip sul PC (cavo USB, chiavetta USB, e-mail…).",
  "Sul PC: nella schermata iniziale, scegli **{N:Importer (zip)...}**.",
 ]),
 ('tip', "Dal PC al tablet è uguale. Il progetto importato è una copia: lavora su un solo dispositivo alla volta."),
 ('tip', "**Senza cavo, via internet**: quando esporti, scegli **Google Drive** o **Dropbox** nella finestra che chiede dove salvare il file (l'app deve essere installata). Sul PC, scarica lo zip dal loro sito, poi importalo."),

 ('h2', "Pubblicare il gioco dal PC", 'publier'),
 ('p', "Apri **{N:Projet}** → **{N:Publier le jeu (.exe, page web)...}**. Su PC puoi creare un gioco per Windows (.exe) o un gioco web:"),
 ('ul', [
  "✅ **{N:Exporter le jeu pour Windows (.exe)}**: un gioco per i PC con Windows. YopNext su Android non ha questo pulsante.",
  "✅ **{N:Exporter le jeu web (un fichier HTML)}**: una pagina che si apre in un browser.",
  "❌ **{N:Exporter le jeu en APK (Android)}**: non ancora possibile su PC. Passa il progetto su un dispositivo Android ed esporta l'APK da lì.",
 ]),

 ('h2', "Il gioco in .exe", 'exe'),
 ('ul', [
  "**Un solo file**, di circa 30-40 MB. Dallo così com'è: il giocatore non ha bisogno di YopNext.",
  "**Schermo intero**: il gioco parte a schermo intero. F11 cambia modalità. Esc esce dallo schermo intero, poi chiude il gioco.",
  "**L'icona**: aggiungi al progetto un'immagine chiamata `icon`. Altrimenti il gioco usa l'icona di YopNext.",
  "**L'avviso di Windows**: il giocatore può vedere «PC protetto da Windows», perché il file non è firmato. Avvisalo.",
  "**Una nuova versione**: tieni lo stesso nome del gioco e il giocatore ritroverà le sue partite.",
 ]),

 ('h2', "Non ancora possibile su PC", 'limites'),
 ('ul', [
  "**Creare un APK**: serve un dispositivo Android.",
  "**Riprodurre i video**: per ora funzionano solo su Android e nel gioco web.",
  "**Scrivere uno script dentro YopNext**: si apre nel Blocco note di Windows.",
 ]),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**«PC protetto da Windows»**: la versione di prova non è firmata. Se il file viene davvero dal nostro sito o dal nostro Discord, scegli «Ulteriori informazioni», poi «Esegui comunque».",
  "**YopNext non si avvia**: controlla che lo zip sia estratto e che `YopNext.pak` sia accanto a `YopNext.exe`.",
  "**È lento, o c'è un difetto**: inviaci il file `DIAGNOSTIC.txt`, accanto a `YopNext.exe`, su [Discord](https://discord.gg/nHqCcqHZNQ). Non contiene nulla di personale.",
 ]),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "Per lo schermo del gioco e le altre esportazioni, leggi [Menu Progetto](guide:projet). Per gestire i tuoi progetti, leggi [La schermata iniziale](guide:accueil)."),
]
