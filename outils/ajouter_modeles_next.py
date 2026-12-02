#!/usr/bin/env python3
"""MODÈLES PROPRES À YOP2D NEXT (01/12/2026) : ceux qui n'existent pas dans le Yop2D actuel (ils utilisent des nœuds de Next).
Source : outils/modeles_next/<id>/ = modele.json (nom, description, catégorie, ordre, essai_min, textes en 10 langues) +
projet/ (le projet, textes en français) + vignette.png. Les textes du projet (« contenuTexte » égal au français d'un texte de
modele.json) deviennent « {{t:cle}} » : Next les met dans la langue de l'utilisateur à l'ouverture.
Écrit modeles/<id>-<empreinte>.zip, modeles/<id>.png et ajoute / met à jour l'entrée dans modeles/modeles.json
(« essai_min » : une version de Next plus ancienne refuse le modèle et demande une mise à jour).
Relancé tout seul à la fin de generer_modeles.py.   python3 outils/ajouter_modeles_next.py

LANGUES EN PLUS (02/12/2026) : les textes des modèles (catégories, noms, descriptions, textes {{t:cle}} du jeu) qui n'ont pas
l'arabe (ar), le persan (fa) ou l'indonésien (id) les prennent dans outils/modeles_langues/<langue>.json
{"texte français": "traduction"} (traduits par Claude, pas relus). Un texte déjà traduit dans la source n'est jamais remplacé.
Nouveau texte français dans un modèle -> ajouter sa traduction dans ces fichiers (le script liste ceux qui manquent)."""
import hashlib, io, json, os, zipfile

DATE = (2026, 1, 1, 0, 0, 0)
DOSSIER_LANGUES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "modeles_langues")
LANGUES_PLUS = ["ar", "fa", "id"]
_TABLES = {}
MANQUANTS = []


def completer_langues(o):
    """ajoute ar / fa / id (s'ils manquent) à chaque texte {"fr": …, "en": …} trouvé dans o (dictionnaire ou liste), sur place"""
    if not _TABLES:
        for lg in LANGUES_PLUS:
            f = os.path.join(DOSSIER_LANGUES, lg + ".json")
            _TABLES[lg] = json.load(open(f, encoding="utf-8")) if os.path.isfile(f) else {}
    if isinstance(o, dict):
        if isinstance(o.get("fr"), str) and "en" in o:
            for lg in LANGUES_PLUS:
                if not o.get(lg):
                    t = _TABLES[lg].get(o["fr"])
                    if t:
                        o[lg] = t
                    elif o["fr"] and (lg, o["fr"]) not in MANQUANTS:
                        MANQUANTS.append((lg, o["fr"]))
            return o
        for v in o.values():
            completer_langues(v)
    elif isinstance(o, list):
        for v in o:
            completer_langues(v)
    return o


def signaler_manquants():
    if MANQUANTS:
        print("TEXTES SANS TRADUCTION (à ajouter dans outils/modeles_langues/<langue>.json, sinon affichés en anglais) :")
        for lg, t in MANQUANTS:
            print("  %s : %s" % (lg, t.replace("\n", " ")[:90]))


def main():
    site = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    src = os.path.join(site, "outils", "modeles_next")
    sortie = os.path.join(site, "modeles")
    lj = os.path.join(sortie, "modeles.json")
    d = json.load(open(lj, encoding="utf-8"))
    liste = d["modeles"]
    for mid in sorted(os.listdir(src)) if os.path.isdir(src) else []:
        mj = os.path.join(src, mid, "modele.json")
        if not os.path.isfile(mj):
            continue
        m = completer_langues(json.load(open(mj, encoding="utf-8")))
        projet = os.path.join(src, mid, "projet")
        fichiers = {}
        for racine, _, noms in os.walk(projet):
            for n in noms:
                p = os.path.join(racine, n)
                fichiers[os.path.relpath(p, projet).replace(os.sep, "/")] = open(p, "rb").read()
        # textes du projet -> {{t:cle}}
        pj = json.loads(fichiers["projet.json"].decode("utf-8"))
        francais = {str(v.get("fr", "")): k for k, v in m.get("textes", {}).items()}
        n_remplaces = 0
        for sc in pj.get("scenes", []):
            for o in sc.get("objets", []):
                t = o.get("contenuTexte")
                if isinstance(t, str) and t in francais:
                    o["contenuTexte"] = "{{t:%s}}" % francais[t]
                    n_remplaces += 1
        fichiers["projet.json"] = json.dumps(pj, ensure_ascii=False, indent=2).encode("utf-8")
        fichiers["modele_textes.json"] = json.dumps(m.get("textes", {}), ensure_ascii=False, indent=1).encode("utf-8")
        tampon = io.BytesIO()
        with zipfile.ZipFile(tampon, "w", zipfile.ZIP_DEFLATED) as z:
            for rel in sorted(fichiers):
                info = zipfile.ZipInfo(rel, DATE)
                info.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info, fichiers[rel])
        octets = tampon.getvalue()
        nom_zip = "%s-%s.zip" % (mid, hashlib.sha1(octets).hexdigest()[:8])
        for f in os.listdir(sortie):
            if f.startswith(mid + "-") and f.endswith(".zip") and f != nom_zip:
                os.remove(os.path.join(sortie, f))
        open(os.path.join(sortie, nom_zip), "wb").write(octets)
        vig = os.path.join(src, mid, "vignette.png")
        if os.path.isfile(vig):
            open(os.path.join(sortie, mid + ".png"), "wb").write(open(vig, "rb").read())
        entree = {"id": mid, "nom": m.get("nom", {}), "description": m.get("description", {}), "categorie": m.get("categorie", ""),
                  "ordre": m.get("ordre", 999), "fichier": nom_zip, "image": mid + ".png", "taille": len(octets)}
        if m.get("essai_min"):
            entree["essai_min"] = int(m["essai_min"])
        liste[:] = [x for x in liste if x.get("id") != mid] + [entree]
        print("%-20s %6d Ko  %d textes traduits  (Next : essai %s au moins)" % (mid, len(octets) // 1024, n_remplaces, m.get("essai_min", "-")))
    liste.sort(key=lambda x: (x["ordre"], x["id"]))
    json.dump(d, open(lj, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    signaler_manquants()


if __name__ == "__main__":
    main()
