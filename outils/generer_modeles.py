#!/usr/bin/env python3
"""MODÈLES DE PROJET À TÉLÉCHARGER (pour Yop2D Next : le moteur ne les contient plus, ils sont sur le site).

    python3 outils/generer_modeles.py <clone de zinzin66/yop2d-moteur>

Lit app/src/editeur/assets/modeles/<id>/ du moteur (modele.json + projet/ + vignette.png) et écrit dans modeles/ :
  - <id>-<empreinte>.zip : le projet du modèle + les images / sons / polices de la bibliothèque qu'il utilise
    + modele_textes.json (les textes {{t:cle}} en 12 langues : Next les remplace dans la langue de l'utilisateur) ;
  - <id>.png : la vignette ;
  - modeles.json : catégories (nom en 12 langues, ordre) + modèles (nom, description, catégorie, ordre, fichier, taille).
Le moteur donne 9 langues ; l'arabe, le persan et l'indonésien viennent de outils/modeles_langues/<langue>.json (voir
ajouter_modeles_next.py, completer_langues).
Les modèles « guide » (projets de départ des guides intégrés du Yop2D actuel) sont sautés.
Un modèle modifié dans le moteur -> relancer : l'empreinte change, l'ancien zip est effacé.
"""
import hashlib, io, json, os, re, sys, zipfile
from ajouter_modeles_next import completer_langues, signaler_manquants

CHEMIN = re.compile(r'assets_ludexa/[^"\r\n,;|]+?\.(png|jpg|jpeg|webp|ogg|wav|mp3|ttf|otf)')
DATE = (2026, 1, 1, 0, 0, 0)


def main():
    moteur = sys.argv[1]
    base = os.path.join(moteur, "app/src/editeur/assets")
    src = os.path.join(base, "modeles")
    biblio = os.path.join(base, "bibliotheque")
    site = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sortie = os.path.join(site, "modeles")
    os.makedirs(sortie, exist_ok=True)
    categories = completer_langues(json.load(open(os.path.join(src, "categories.json"), encoding="utf-8")))
    liste, gardes = [], set()
    for mid in sorted(os.listdir(src)):
        mj = os.path.join(src, mid, "modele.json")
        if not os.path.isfile(mj):
            continue
        m = json.load(open(mj, encoding="utf-8"))
        if m.get("guide"):
            continue
        completer_langues(m)
        projet = os.path.join(src, mid, "projet")
        fichiers = {}          # chemin dans le zip -> octets
        for racine, _, noms in os.walk(projet):
            for n in noms:
                p = os.path.join(racine, n)
                fichiers[os.path.relpath(p, projet).replace(os.sep, "/")] = open(p, "rb").read()
        # images, sons, polices de la bibliothèque cités dans les textes du projet
        cites = set()
        for rel, data in fichiers.items():
            if rel.endswith((".json", ".txt")):
                for mm in CHEMIN.finditer(data.decode("utf-8", "ignore")):
                    c = mm.group(0).replace("\\/", "/")
                    if ".." not in c:
                        cites.add(c)
        for c in list(cites):
            if "/Histoire/Personnages/" in c and "." in c:
                b, e = c.rsplit(".", 1)
                cites.update({b + "_cligne." + e, b + "_parle." + e})
        absents = []
        for c in sorted(cites):
            if c in fichiers:
                continue
            p = os.path.join(biblio, c[len("assets_ludexa/"):])
            if os.path.isfile(p):
                fichiers[c] = open(p, "rb").read()
            elif "_cligne." not in c and "_parle." not in c:
                absents.append(c)
        fichiers["modele_textes.json"] = json.dumps(m.get("textes", {}), ensure_ascii=False, indent=1).encode("utf-8")
        tampon = io.BytesIO()
        with zipfile.ZipFile(tampon, "w", zipfile.ZIP_DEFLATED) as z:
            for rel in sorted(fichiers):
                info = zipfile.ZipInfo(rel, DATE)
                info.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info, fichiers[rel])
        octets = tampon.getvalue()
        nom_zip = "%s-%s.zip" % (mid, hashlib.sha1(octets).hexdigest()[:8])
        open(os.path.join(sortie, nom_zip), "wb").write(octets)
        gardes.add(nom_zip)
        vignette = os.path.join(src, mid, "vignette.png")
        if os.path.isfile(vignette):
            open(os.path.join(sortie, mid + ".png"), "wb").write(open(vignette, "rb").read())
            gardes.add(mid + ".png")
        liste.append({"id": mid, "nom": m.get("nom", {}), "description": m.get("description", {}),
                      "categorie": m.get("categorie", ""), "ordre": m.get("ordre", 999),
                      "fichier": nom_zip, "image": mid + ".png", "taille": len(octets)})
        print("%-20s %6d Ko %s" % (mid, len(octets) // 1024, ("  ABSENTS : " + ", ".join(absents)) if absents else ""))
    liste.sort(key=lambda x: (x["ordre"], x["id"]))
    gardes.add("modeles.json")
    for f in os.listdir(sortie):
        if f not in gardes and not os.path.isdir(os.path.join(site, "outils", "modeles_next", f.rsplit("-", 1)[0].rsplit(".", 1)[0])):
            os.remove(os.path.join(sortie, f))
    json.dump({"categories": categories, "modeles": liste}, open(os.path.join(sortie, "modeles.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("%d modèles, %.1f Mo" % (len(liste), sum(x["taille"] for x in liste) / 1048576))
    signaler_manquants()
    # les modèles propres à Yop2D Next (outils/modeles_next/), qui ne sont pas dans le Yop2D actuel
    import subprocess
    subprocess.run([sys.executable, os.path.join(site, "outils", "ajouter_modeles_next.py")], check=True)


if __name__ == "__main__":
    main()
