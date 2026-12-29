"""Guide « Zone de contact » (YopNext), langue de. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Die Kontaktzone eines Objekts einstellen"
MENU = "Kontaktzone"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "In YopNext legt das Werkzeug Kontaktzone fest, wo ein Bild die anderen wirklich berührt: Rechteck, Kreis, automatischer Umriss oder Punkte von Hand. Schluss mit Berührungen im leeren Raum um die Zeichnung."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Testversion 286."
PIED = "YopNext · Kontaktzone"
BLOCS = [

 ('h2', "Wofür das gut ist", 'but'),
 ('p', "Ein Bild ist immer ein Rechteck, aber deine Zeichnung füllt es nicht aus. Die **Kontaktzone** ist der Teil, der wirklich berührt: Ein Ball hält an der Zeichnung an, nicht am leeren Raum darum. Du musst keinen unsichtbaren Kreis mehr hinter deiner Figur verstecken."),

 ('h2', "1. Das Werkzeug öffnen", 'ouvrir'),
 ('p', "Es gibt drei Wege, alle führen zum selben Bildschirm (nur in 2D):"),
 ('ul', [
  "Über ein Objekt: Tippe es an, dann oben im Fenster **{N:Réglages}** auf das Symbol mit den Punkten an den Ecken. Die Schaltfläche **{N:Zone de contact...}** findest du auch im Teil **{N:Comportement}**.",
  "Über das Menü: **{N:Outils}**, dann **{N:Zone de contact...}**.",
  "Über deine Bilder: **{N:Outils}**, **{N:Assets...}**, ein Bild antippen, dann **{N:Zone}**.",
 ]),
 ('img', 'zone_1.jpg', "Das Symbol oben rechts und die Schaltfläche {N:Zone de contact...} im Teil {N:Comportement}"),

 ('h2', "2. Eine Form wählen", 'forme'),
 ('ul', [
  "**{N:Rectangle}**: Ziehe an den weißen Kreisen. **{N:Serrer sur le dessin}** gibt ihm sofort die richtige Größe.",
  "**{N:Rond}**: die beste Wahl für einen Ball oder eine runde Figur.",
  "**{N:Automatique}**: YopNext folgt dem Umriss der Zeichnung, ohne den transparenten Teil. **{N:Simple}**, **{N:Moyen}** oder **{N:Précis}** bestimmt, wie fein.",
  "**{N:À la main}**: Du setzt die Punkte selbst.",
 ]),
 ('img', 'zone_2.jpg', "{N:Automatique} ist der L-förmigen Zeichnung gefolgt: Die Lücke zählt nicht mehr"),
 ('tip', "Du musst nichts speichern: Alles bleibt sofort erhalten. Ein Fehler? Tippe auf **↶**."),

 ('h2', "3. Die Punkte von Hand setzen", 'points'),
 ('p', "Beginne mit **{N:Automatique}** und tippe dann auf **{N:Retoucher les points}**: Du musst nur noch korrigieren."),
 ('ul', [
  "Ziehe einen Punkt, um ihn zu verschieben.",
  "Tippe auf ein kleines **+** zwischen zwei Punkten, um einen hinzuzufügen.",
  "Wähle einen Punkt und tippe auf **{N:Enlever le point}**.",
  "Mit zwei Fingern zoomst du heran und arbeitest genauer.",
 ]),
 ('img', 'zone_3.jpg', "Der orange Punkt ist der, der gerade verschoben wird"),

 ('h2', "4. Alle Bilder oder nur ein Objekt?", 'qui'),
 ('p', "Die Zone gehört zum Bild: Alle Objekte, die es zeigen, benutzen sie. Das ist **{N:Cette image partout}**. Öffnest du das Werkzeug über ein Objekt, kannst du **{N:Cet objet seulement}** wählen: Die anderen ändern sich nicht."),

 ('h2', "5. Ausprobieren, ohne das Spiel zu starten", 'essayer'),
 ('p', "Tippe auf **{N:Essayer}** und ziehe den orangen Ball an deine Zeichnung: YopNext sagt dir, ob er sie berührt. **{N:Faire tomber des balles}** zeigt, wie Bälle darauf rollen."),
 ('img', 'zone_4.jpg', "Der orange Ball ist auf der Zone: Er berührt sie"),

 ('h2', "Gut zu wissen", 'savoir'),
 ('ul', [
  "**Plattformfigur**: Nimm lieber einen Kreis oder ein Rechteck. Mit einem genauen Umriss kann sie an kleinen Ecken hängen bleiben.",
  "**Animierte Figur**: Eine einzige Zone gilt für alle ihre Bilder.",
  "**Neues Bild**: Wenn du es zum ersten Mal platzierst, setzt YopNext ein enges Rechteck um die Zeichnung. Bilder, die dein Projekt schon benutzt, ändern sich nicht.",
  "**Der Finger**: **{N:Au clic sur un objet}** reagiert immer auf das ganze Bild.",
 ]),

 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Man geht hindurch**: Das Objekt steht auf **{N:Décor (traversable)}**. Wähle **{N:Solide (ne bouge pas)}** im Teil **{N:Comportement}**.",
  "**Bei Berührung passiert nichts**: Die Zone gibt nur die Form vor. Erst der Knoten **{N:Quand se touchent}** löst etwas aus.",
 ]),

 ('h2', "Wie es weitergeht", 'plus'),
 ('p', "Bestimme mit [dem Verhalten](guide:comportement), wie sich dein Objekt bewegt, oder entferne den Hintergrund deines Bildes mit [Retusche](guide:retouche)."),
]
