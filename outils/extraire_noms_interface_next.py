#!/usr/bin/env python3
"""Noms des boutons et fenêtres de YOP2D NEXT dans toutes les langues, pour llms-full.txt.
python3 outils/extraire_noms_interface_next.py <clone de yop2d-next>  ->  aide/source/noms_interface_next.json
(lu par generer_llms_full.py à la place de noms_interface.json). Textes français = ceux de Txt.t("…") de Next,
traductions = donnees/textes/<langue>.json de Next. Ajouter une ligne à NOMS pour un nouveau bouton."""
import json, os, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGUES = ["fr", "es", "de", "it", "pt", "ru", "zh", "ja", "ar"]
NOMS = [  # (rôle en anglais, texte français exact de Next)
    ("Menu ☰: game settings", "Réglages du jeu"), ("Menu ☰: check the game", "Vérifier mon jeu"),
    ("Menu ☰: ask an AI", "Demander à une IA"), ("Menu ☰: build the game (APK, AAB, web)", "Créer le jeu"),
    ("Create the game: Android app", "Application Android (APK)"), ("Create the game: Google Play file", "Google Play (AAB)"),
    ("Create the game: web game", "Jeu web (HTML)"), ("Menu ☰: share the project", "Partager le projet (.zip)"),
    ("Projects screen", "Mes projets"), ("Projects screen: import a zip", "Importer un projet (.zip)"),
    ("Add window", "Ajouter"), ("Add window: tools", "Outils"), ("Add window: scenery", "Décors"),
    ("Add window: interface objects", "Interface (HUD)"), ("Add window: effects", "Effets"), ("Add window: prefabs", "Prefabs"),
    ("Add window: 3D shapes", "Formes 3D"), ("Add window: 3D models", "Modèles 3D"), ("Add window: import a 3D model", "Importer un modèle 3D"),
    ("Built-in library", "Bibliothèque Yop2D"), ("3D library", "Bibliothèque 3D"),
    ("Tool: tile scenery", "Décor en tuiles"), ("Tool: block scenery (3D)", "Décor en blocs"), ("Tool: decor brush", "Pinceau de décor"),
    ("Tool: animate scenery", "Animer un décor"), ("Tool: create a body", "Créer un corps"), ("Tool: data tables", "Tableaux de données"),
    ("Tool: music", "Créer une musique"), ("Tool: sound effect", "Créer un bruitage"), ("Tool: movement by steps", "Créer un mouvement"),
    ("Tool: path for enemies", "Créer un parcours"), ("Tool: cut a sprite sheet", "Découper une planche"),
    ("Tool: edit an image", "Retoucher une image"), ("Tool: title styles", "Styles de titres"), ("Tool: dialogue box style", "Style des dialogues"),
    ("Tool: story characters", "Personnages d'histoire"), ("Tool: texts and dialogues", "Textes et dialogues"),
    ("Tool: import a Tiled level", "Niveau Tiled"), ("Object behavior window", "Comportement de l'objet"),
    ("Resources panel", "Ressources"), ("Resources: reusable nodes", "Mes nœuds"), ("Variables", "Variables"),
    ("Blueprint: copy the nodes as text", "Copier le script"), ("3D scene settings", "Réglages de la scène 3D…"),
    ("Device test (3D)", "Tester mon appareil"), ("Templates", "Modèles"), ("Examples", "Exemples"), ("Learn (guides)", "Apprendre"),
]


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    t = {l: json.load(open(os.path.join(sys.argv[1], "donnees", "textes", f"{l}.json"), encoding="utf-8")) for l in LANGUES[1:] + ["en"]}
    sortie = []
    for role, fr in NOMS:
        noms = {"fr": fr, "en": t["en"].get(fr)}
        for l in LANGUES[1:]:
            noms[l] = t[l].get(fr)
        manque = [l for l, v in noms.items() if not v]
        if manque:
            print("  manque", fr, manque)
            continue
        sortie.append({"role": role, "noms": noms})
    with open(os.path.join(RACINE, "aide", "source", "noms_interface_next.json"), "w", encoding="utf-8") as f:
        json.dump(sortie, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(len(sortie), "noms")


if __name__ == "__main__":
    main()
