#!/usr/bin/env python3
"""EXEMPLES PROPRES À YOP2D NEXT (02/12/2026) : les jeux 3D d'exemple (et tout exemple qui demande Next).
Décision de l'utilisateur : rien dans l'APK, tout sur le site ; Next les télécharge quand on les touche (page « Exemples »).

Source :
  - outils/exemples_next/source.json (ce dépôt) : id, ordre, version, essai_min, nom et description en 12 langues (avec fa, id) ;
  - <clone de yop2d-next>/outils/exemples3d/<id>.zip et <id>.png (fabriqués par outils/creer_exemples_3d.gd et
    outils/capture_vignettes_3d.gd de Next).
Écrit exemples_next/<id>-<empreinte>.zip, exemples_next/<id>-<empreinte>.png et exemples_next/exemples_next.json
(lu par scripts/editeur/page_exemples.gd de Next). L'empreinte change avec le contenu : le cache du site et celui de Next
ne gardent jamais un ancien fichier. Les anciens fichiers du même exemple sont effacés.
Le Yop2D actuel ne lit PAS ce dossier (il lit exemples/exemples.json).

    python3 outils/ajouter_exemples_next.py <clone de zinzin66/yop2d-next>
"""
import glob, hashlib, json, os, shutil, sys

LANGUES = ["fr", "en", "es", "de", "it", "pt", "ru", "zh", "ja", "ar", "fa", "id"]   # 12 langues de Next (persan et indonésien depuis le 02/12/2026)


def empreinte(chemin):
    return hashlib.sha1(open(chemin, "rb").read()).hexdigest()[:8]


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    next_ = os.path.abspath(sys.argv[1])
    site = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    src = json.load(open(os.path.join(site, "outils", "exemples_next", "source.json"), encoding="utf-8"))
    sortie = os.path.join(site, "exemples_next")
    os.makedirs(sortie, exist_ok=True)
    liste = []
    gardes = set()
    for ex in sorted(src["exemples"], key=lambda e: e.get("ordre", 0)):
        eid = ex["id"]
        zip_src = os.path.join(next_, "outils", "exemples3d", eid + ".zip")
        png_src = os.path.join(next_, "outils", "exemples3d", eid + ".png")
        if not os.path.isfile(zip_src):
            print("ABSENT (sauté) :", zip_src)
            continue
        for lg in LANGUES:
            for champ in ("nom", "description"):
                if not ex.get(champ, {}).get(lg):
                    print("TEXTE MANQUANT :", eid, champ, lg)
        z = "%s-%s.zip" % (eid, empreinte(zip_src))
        shutil.copyfile(zip_src, os.path.join(sortie, z))
        gardes.add(z)
        entree = {"id": eid, "nom": ex["nom"], "description": ex["description"], "fichier": z,
                  "taille": os.path.getsize(os.path.join(sortie, z)), "version": ex.get("version", 1),
                  "essai_min": ex.get("essai_min", 0), "trois_d": True}
        if os.path.isfile(png_src):
            p = "%s-%s.png" % (eid, empreinte(png_src))
            shutil.copyfile(png_src, os.path.join(sortie, p))
            gardes.add(p)
            entree["image"] = p
        liste.append(entree)
    # anciens fichiers (autre empreinte) effacés
    for f in glob.glob(os.path.join(sortie, "*.zip")) + glob.glob(os.path.join(sortie, "*.png")):
        if os.path.basename(f) not in gardes:
            os.remove(f)
            print("effacé :", os.path.basename(f))
    json.dump({"commentaire": "FABRIQUÉ par outils/ajouter_exemples_next.py : ne pas modifier à la main.", "exemples_next": liste},
              open(os.path.join(sortie, "exemples_next.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    total = sum(e["taille"] for e in liste)
    print("%d exemples Next, %d Ko -> exemples_next/" % (len(liste), total // 1024))


if __name__ == "__main__":
    main()
