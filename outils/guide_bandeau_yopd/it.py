"""Guide « Bouger, tourner, pencher (3D) » (YopNext), langue : it. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Spostare, ruotare e inclinare un oggetto 3D in YopNext"
MENU = "Spostare, ruotare, inclinare (3D)"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "La piccola barra degli oggetti 3D di YopNext: spostare, ruotare, inclinare, ingrandire, mettere a terra. Per fare uno scivolo, un tetto o un barile sdraiato."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, a partire dalla versione di prova 280. Le schermate sono in francese."
PIED = "YopNext · Spostare, ruotare, inclinare (3D)"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "In una scena 3D, una piccola barra appare appena tocchi un oggetto. Serve a spostarlo, ruotarlo, inclinarlo e cambiarne la dimensione: uno scivolo, un tetto, un barile sdraiato."),
 ('img', 'bandeau_1.jpg', "La barra, in alto: qui è scelto lo scivolo"),

 ('h2', "I pulsanti della barra", 'boutons'),
 ('ul', [
  "**{N:Bouger}**: una freccia sposta l'oggetto in una sola direzione. L'anello giallo lo ruota.",
  "**{N:Tourner}**: l'anello **giallo** ruota l'oggetto, quello **rosso** lo inclina avanti o indietro, quello **blu** a sinistra o a destra.",
  "**{N:Taille}**: un cubo colorato allunga l'oggetto in una sola direzione. Il cubo bianco ingrandisce tutto.",
  "**{N:Au sol (bandeau)|Au sol}**: mette l'oggetto a terra, anche se è inclinato.",
  "**{N:Droit (bandeau)|Droit}**: l'oggetto non è più inclinato.",
  "**X**: chiude la barra e nessun oggetto è più scelto. Comodo quando non c'è più uno spazio vuoto da toccare.",
 ]),
 ('img', 'bandeau_3.jpg', "Con {N:Taille}: tre cubi colorati e il cubo bianco al centro"),
 ('tip', "La barra ti dà fastidio? Trascinala per la maniglia, le 3 lineette a sinistra. YopNext ricorda la sua posizione."),

 ('h2', "Fare uno scivolo", 'pencher'),
 ('ol', [
  "Con **{N:+ Ajouter...}**, aggiungi un **{N:Cube}**. Con **{N:Taille}**, allungalo per farne un'asse.",
  "Tocca **{N:Tourner}** e tira l'anello rosso. L'angolo viene mostrato e si aggancia ogni 15°.",
  "Tocca **{N:Bouger}** e alza l'asse con la freccia verde.",
  "In **{N:Réglages}**, parte **{N:Comportement}**, scegli **{N:Solide (ne bouge pas)}**.",
  "Aggiungi una **{N:Boule}** sopra, in **{N:Tombe (gravité)}**. Avvia il gioco: rotola fino in fondo.",
 ]),
 ('img', 'bandeau_2.jpg', "L'asse è inclinata di 30° con l'anello rosso"),

 ('h2', "Un angolo preciso", 'angle'),
 ('p', "In **{N:Réglages}**, parte **{N:Place}**, ci sono tre righe: **{N:Rotation (degrés)}**, **{N:Pencher en avant / en arrière}** e **{N:Pencher à gauche / à droite}**. Scrivi un numero o fai scorrere il cursore."),
 ('img', 'bandeau_4.jpg', "Un tetto: un lato inclinato di 35, l'altro di -35"),

 ('h2', "Inclinare durante il gioco", 'jeu'),
 ('p', "Il nodo **{N:Pencher un objet (3D)}** inclina un oggetto mentre il gioco è in corso: un ponte levatoio, una botola, un'altalena. Serve YopNext dalla prova 281 in poi."),
 ('ul', [
  "**{N:En avant}**, **{N:En arrière}**, **{N:À gauche}**, **{N:À droite}**: il verso. **{N:Tout droit}** rimette l'oggetto dritto.",
  "**{N:Angle (°)}**: lo stesso numero che c'è in **{N:Réglages}**. **{N:Secondes}**: la durata del movimento; 0 = di colpo.",
  "**{N:Ce qui ne bouge pas}**: **{N:Milieu (bascule)}** per un'asse, **{N:Bas (pont-levis)}** per un ponte, **{N:Haut (trappe)}** per una botola.",
 ]),
 ('img', 'bandeau_5.jpg', "Il cavaliere cammina sulla lastra gialla: il ponte si abbassa"),
 ('tip', "Ciò che sta sopra segue il movimento. Per richiudere, aggiungi un secondo nodo con {N:Tout droit}."),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**Non vedo la barra**: esiste solo in una scena 3D, con un oggetto scelto. Se **{N:Pinceau}** o un altro strumento della griglia è acceso, mettilo via.",
  "**I pulsanti sono grigi**: l'oggetto ha un lucchetto, oppure **{N:Déplacer}** è spento in alto sullo schermo.",
  "**Niente anello rosso né blu**: un oggetto **{N:Personnage (joystick, saut)}** o **{N:Patrouille}** resta sempre in piedi.",
  "**La palla attraversa l'asse**: l'asse non è **{N:Solide (ne bouge pas)}**.",
  "**Il nodo non inclina l'oggetto**: {N:Personnage (joystick, saut)} e {N:Patrouille} restano sempre in piedi, anche nel gioco.",
 ]),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "In **{N:Exemples}**, apri il progetto online «Prova inclinazione»: uno scivolo, un'asse da inclinare e un tetto da finire. E «Prova ponte levatoio»: un ponte, una botola e un'altalena che si muovono durante il gioco. Leggi anche [Costruire con la griglia](guide:grille) e [Comportamento](guide:comportement)."),
]
