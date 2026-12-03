#!/usr/bin/env python3
"""Prépare l'aide des nœuds pour YOP2D NEXT (dépôt privé zinzin66/yop2d-next, lecture seule).

Utilisation :
  python3 outils/importer_noeuds_next.py <clone de yop2d-next>
  python3 outils/generer_aide_noeuds.py <clone de yop2d-next>
  python3 outils/generer_pages_noeuds.py

Ce script :
  1. ajoute à aide/source/descriptions/<langue>.json les descriptions de Next qui manquent au site
     (donnees/yop2d/descriptions/<langue>.json de Next) ; celles déjà écrites sur le site ne changent pas ;
  2. écrit aide/source/noeuds_next.json : les nœuds et événements PROPRES À NEXT (pas dans le catalogue repris du
     Yop2D actuel : 3D, vidéo, interface…), lus dans _noeuds_next() de scripts/logique/noeuds_yop2d.gd, avec leurs
     noms, réglages et descriptions traduits en 10 langues grâce à donnees/textes/<langue>.json de Next.
generer_aide_noeuds.py lit ensuite noeuds_next.json.
"""
import json
import os
import re
import sys

LANGUES = ["fr", "en", "es", "de", "it", "pt", "ru", "zh", "ja", "ar"]
RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(RACINE, "aide", "source")


def bloc(texte, debut):
    """Texte entre l'accolade ouvrante à la position debut et l'accolade fermante qui lui correspond."""
    n, i, chaine = 0, debut, False
    while i < len(texte):
        c = texte[i]
        if chaine:
            if c == "\\":
                i += 1
            elif c == '"':
                chaine = False
        elif c == '"':
            chaine = True
        elif c == "{":
            n += 1
        elif c == "}":
            n -= 1
            if n == 0:
                return texte[debut:i + 1]
        i += 1
    raise SystemExit("accolade non fermée")


def en_json(gd, variables=None):
    """Dictionnaire GDScript de _noeuds_next -> JSON. Txt.t("x") devient "⟦x⟧" (texte à traduire),
    {langue: ...} devient la chaîne, "a" + "b" est recollé, les variables (var x := ...) sont remplacées."""
    for nom, valeur in (variables or {}).items():
        gd = re.sub(r'(?<![\w"])' + nom + r'(?![\w"])', lambda _m: valeur, gd)
    gd = re.sub(r'Txt\.t\("((?:[^"\\]|\\.)*)"\)', "\"\u27e6\\1\u27e7\"", gd)
    chaine = r'"(?:[^"\\]|\\.)*"'
    while True:
        g2 = re.sub(r'(' + chaine + r')\s*\+\s*(' + chaine + r')', lambda m: m.group(1)[:-1] + m.group(2)[1:], gd)
        if g2 == gd:
            break
        gd = g2
    gd = re.sub(r'\{langue:\s*(' + chaine + r')\s*\}', r"\1", gd)
    return json.loads(gd)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    next_ = sys.argv[1]
    gd = open(os.path.join(next_, "scripts", "logique", "noeuds_yop2d.gd"), encoding="utf-8").read()
    corps = gd[gd.index("func _noeuds_next()"):]
    corps = corps[:corps.index("\nstatic func")]
    textes = {l: json.load(open(os.path.join(next_, "donnees", "textes", f"{l}.json"), encoding="utf-8"))
              for l in LANGUES if l != "fr"}

    def tr(fr):
        """fr : texte où chaque ⟦morceau⟧ est traduit (le reste est recopié tel quel)."""
        if "\u27e6" not in fr:
            return {l: fr for l in LANGUES}
        r = {"fr": re.sub("\u27e6(.*?)\u27e7", r"\1", fr)}
        for l in LANGUES[1:]:
            def un(m):
                v = textes[l].get(m.group(1))
                if not v:
                    print(f"  traduction manquante ({l}) : {m.group(1)[:70]}")
                return v or m.group(1)
            r[l] = re.sub("\u27e6(.*?)\u27e7", un, fr)
        return r

    variables = {}
    for m in re.finditer(r'\n\tvar (\w+)\s*:?=\s*', corps):
        debut = m.end()
        if corps[debut] == "{":
            variables[m.group(1)] = bloc(corps, debut)
        else:
            variables[m.group(1)] = corps[debut:corps.index("\n", debut)].strip()

    noeuds, noms, descriptions = [], {}, {}
    for m in re.finditer(r'catalogue\["(\w+)"\]\s*=\s*\{', corps):
        n = en_json(bloc(corps, m.end() - 1), variables)
        noeuds.append({"cle": n["cle"], "categorie": n["categorie"], "nom": tr(n["nom"]),
                       "objet": bool(n.get("objet")), "objetB": bool(n.get("objetB")),
                       "champs": [{"cle": c["cle"], "nom": tr(c["nom"])} for c in n.get("champs", [])]})
    for m in re.finditer(r'textes\["(\w+)"\]\s*=\s*Txt\.t\(("(?:[^"\\]|\\.)*")\)', corps):
        noms[m.group(1)] = tr("\u27e6" + json.loads(m.group(2)) + "\u27e7")
    for m in re.finditer(r'descriptions\["(\w+)"\]\s*=\s*Txt\.t\(("(?:[^"\\]|\\.)*")\)', corps):
        descriptions[m.group(1)] = tr("\u27e6" + json.loads(m.group(2)) + "\u27e7")

    # Nœuds 3D rangés dans les petites catégories du panneau de Next (SOUS_3D : Caméra, Mouvements, Physique…)
    m = re.search(r'const SOUS_3D := \{', gd)
    if m:
        sous = json.loads(bloc(gd, m.end() - 1))
        rang = {cle: cat for cat, cles in sous.items() for cle in cles}
        for n in noeuds:
            if n["categorie"] == "cat_3d" and n["cle"] in rang:
                n["categorie"] = rang[n["cle"]]
        ordre = [cle for cles in sous.values() for cle in cles]
        noeuds.sort(key=lambda n: ordre.index(n["cle"]) + 1 if n["cle"] in ordre else 0)

    with open(os.path.join(SOURCE, "noeuds_next.json"), "w", encoding="utf-8") as f:
        json.dump({"commentaire": "FABRIQUÉ par outils/importer_noeuds_next.py depuis Yop2D Next : ne pas modifier à la main.",
                   "noeuds": noeuds, "noms": noms}, f, ensure_ascii=False, indent=1)
        f.write("\n")

    ajouts = 0
    for l in LANGUES:
        chemin = os.path.join(SOURCE, "descriptions", f"{l}.json")
        site = json.load(open(chemin, encoding="utf-8"))
        nxt = json.load(open(os.path.join(next_, "donnees", "yop2d", "descriptions", f"{l}.json"), encoding="utf-8"))
        for cle, texte in list(nxt.items()) + [(k, v[l]) for k, v in descriptions.items()]:
            if cle not in site:
                site[cle] = texte if isinstance(texte, list) else [texte, None]
                ajouts += 1
        with open(chemin, "w", encoding="utf-8") as f:
            json.dump(site, f, ensure_ascii=False, indent=1)
            f.write("\n")
    print(f"{len(noeuds)} nœuds et {len(noms)} noms propres à Next ; {ajouts} descriptions ajoutées (toutes langues).")


if __name__ == "__main__":
    main()
