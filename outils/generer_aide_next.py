#!/usr/bin/env python3
"""AIDE QU'ON CHERCHE DANS YOP2D NEXT (04/12/2026, maquette validée par l'utilisateur) : fabrique aide_next/<langue>.json,
la liste que Next télécharge pour sa recherche « Comment faire ? » et sa fenêtre d'aide flottante (il en garde une copie
pour sans internet). Une nouvelle fiche apparaît dans Yop2D sans mise à jour Google Play.

Contenu (lu dans les sources du site, rien à écrire à la main) :
- les fiches « Comment faire » (guides/source/faire-*/<langue>.json) avec le résumé et les MOTS PROCHES de
  generer_comment_faire.py (FICHES) ;
- les nœuds (aide/noeuds/<langue>/*.json : rôle, exemple, entrées) ;
- les mots du glossaire (guides/source/glossaire) et les problèmes du dépannage (guides/source/depannage).
Les modèles ne sont pas ici : Next les a déjà (modeles/modeles.json, 12 langues).
Persan (fa) et indonésien (id) : contenu en anglais pour l'instant (décision de l'utilisateur, 04/12/2026).

Texte des blocs = mise en forme de RichTextLabel (BBCode) : [b], [code], [url=fiche:<id>] (autre fiche, ouverte dans Yop2D)
ou [url=https://…] (navigateur). Champ « cherche » = titre + résumé + mots, en minuscules, sans accents (même table que
Next : SANS_ACCENTS ici et dans scripts/editeur/aide_recherche.gd).

Utilisation : python3 outils/generer_aide_next.py   (après generer_guides.py et generer_aide_noeuds.py ; relancé aussi
par generer_comment_faire.py n'est PAS automatique : relancer ce script après une nouvelle fiche)
"""
import glob
import json
import os
import re
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RACINE, "outils"))
import generer_comment_faire as CF  # noqa: E402

SITE = "https://zinzin66.github.io/Yop2d-web/"
LANGUES = ["fr", "en", "es", "de", "it", "pt", "ru", "zh", "ja", "ar"]
EN_ANGLAIS = ["fa", "id"]          # langues de Next sans fiches sur le site : contenu anglais
VERSION = 1                         # forme du fichier ; Next refuse une forme plus récente que la sienne

# même table que scripts/editeur/aide_recherche.gd de Next (lettre accentuée -> lettre simple)
ACCENTS = {"a": "àáâãäåāăą", "e": "èéêëēėęě", "i": "ìíîïīį", "o": "òóôõöøōő", "u": "ùúûüūůű", "c": "çćč", "n": "ñńň", "y": "ýÿ",
           "s": "śšş", "z": "źżž", "g": "ğ", "l": "ł", "d": "ď", "t": "ť", "r": "ř"}
AVEC = "".join(ACCENTS.values())
SANS = "".join(k * len(v) for k, v in ACCENTS.items())
SANS_ACCENTS = str.maketrans(AVEC, SANS)


def cherche(*morceaux):
    t = " ".join(str(m) for m in morceaux if m).lower()
    t = t.replace("œ", "oe").replace("æ", "ae").replace("ß", "ss").translate(SANS_ACCENTS)
    t = re.sub(r"\[/?[a-z]+[^\]]*\]", " ", t)       # sans les balises de mise en forme
    t = re.sub(r"[*`]", "", t)
    return re.sub(r"\s+", " ", t).strip()


def url_guide(nom, langue):
    return SITE + "guides/" + ("" if langue == "fr" else langue + "/") + nom + ".html"


def riche(texte, langue, fiches):
    """Mise en forme du site (**gras**, `code`, [texte](lien)) -> BBCode de RichTextLabel, « [ » du texte protégé."""
    liens = []

    def garder(m):
        cible = m.group(2)
        if cible.startswith("guide:"):
            nom = cible[6:]
            cible = "fiche:" + nom if nom in fiches else url_guide(nom, langue)
        elif cible.startswith("@/"):
            cible = SITE + cible[2:]
        liens.append((m.group(1), cible))
        return "\x01%d\x02" % (len(liens) - 1)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", garder, str(texte))
    t = re.sub(r"<b>(.*?)</b>", r"**\1**", t)
    t = re.sub(r"<[^>]+>", "", t)
    t = t.replace("[", "[lb]")
    t = re.sub(r"\*\*(.+?)\*\*", r"[b]\1[/b]", t)
    t = re.sub(r"`(.+?)`", r"[code]\1[/code]", t)
    for i, (txt, cible) in enumerate(liens):
        txt = re.sub(r"\*\*(.+?)\*\*", r"\1", txt.replace("[", "[lb]"))
        t = t.replace("\x01%d\x02" % i, "[url=%s]%s[/url]" % (cible, txt))
    return t


def blocs_fiche(blocs, langue, fiches):
    """Blocs du site -> blocs simples : ["h", t], ["p", t], ["li", t, numéro ("" = puce)], ["astuce", t], ["attention", t],
    ["besoin", t], ["chaine", [[sorte, nom, détail]…]] (sorte : ev, cond, n)."""
    r = []
    for b in blocs:
        s = b[0]
        if s == "h2": r.append(["h", riche(b[1], langue, fiches)])
        elif s == "p": r.append(["p", riche(b[1], langue, fiches)])
        elif s in ("tip", "attention"): r.append(["astuce" if s == "tip" else "attention", riche(b[1], langue, fiches)])
        elif s == "besoin": r.append(["besoin", riche(" ; ".join(b[1]), langue, fiches)])
        elif s in ("ol", "ul"):
            for i, it in enumerate(b[1]): r.append(["li", riche(it, langue, fiches), str(i + 1) if s == "ol" else ""])
        elif s == "bloc": r += blocs_fiche(b[1], langue, fiches)
        elif s == "chaine": r.append(["chaine", [[x[0], x[1], x[2] if len(x) > 2 else ""] for x in b[1] if x[0] != "→"]])
    return r


def lire(chemin):
    with open(chemin, encoding="utf-8") as f: return json.load(f)


def fiches(langue, noms_fiches):
    r = []
    for fiche, theme, icone, resume, mots in CF.FICHES:
        p = os.path.join(RACINE, "guides", "source", fiche, langue + ".json")
        if not os.path.exists(p): continue
        src = lire(p)
        titre = src["h1"]
        res = resume.get(langue, resume.get("en", ""))
        carte = src.get("carte", ["", ""])
        r.append({"id": fiche, "sorte": "fiche", "titre": titre, "resume": carte[1] if len(carte) > 1 else res, "theme": theme,
                  "cherche": cherche(titre, carte[0], res, carte[1] if len(carte) > 1 else "", mots, CF.THEMES[theme][1].get(langue, "")),
                  "url": url_guide(fiche, langue), "blocs": blocs_fiche(src["blocs"], langue, noms_fiches)})
    return r


def noeuds(langue, noms_fiches):
    r = []
    page = SITE + "noeuds/%s.html" % langue
    for f in sorted(glob.glob(os.path.join(RACINE, "aide", "noeuds", langue, "*.json"))):
        d = lire(f)
        cat = d.get("categorie", "")
        for n in d.get("noeuds", []):
            blocs = [["p", riche(n.get("role", ""), langue, noms_fiches)]]
            if n.get("exemple"): blocs.append(["exemple", riche(n["exemple"], langue, noms_fiches)])
            if n.get("schema"): blocs.append(["p", riche(n["schema"], langue, noms_fiches)])
            stem = os.path.basename(f)
            famille = "ev" if "evenement" in stem else "cond" if ("logique" in stem or "condition" in stem) else "n"
            r.append({"id": "noeud:" + n["nom"], "sorte": "noeud", "titre": n["nom"], "resume": n.get("role", ""), "categorie": cat, "famille": famille,
                      "cherche": cherche(n["nom"], n.get("role", ""), n.get("exemple", ""), cat),
                      "url": page + "#:~:text=" + n["nom"].replace(" ", "%20"), "blocs": blocs})
    return r


def glossaire(langue, noms_fiches):
    p = os.path.join(RACINE, "guides", "source", "glossaire", langue + ".json")
    if not os.path.exists(p): return []
    r, partie = [], ""
    for b in lire(p)["blocs"]:
        if b[0] == "h2": partie = b[1]
        if b[0] != "bloc": continue
        for sb in b[1]:
            if sb[0] not in ("ul", "ol"): continue
            for it in sb[1]:
                m = re.match(r"\s*\*\*(.+?)\*\*\s*[:：]?\s*(.*)", it, re.S)
                if not m: continue
                mot, texte = m.group(1), m.group(2)
                r.append({"id": "mot:" + mot, "sorte": "mot", "titre": mot, "resume": re.sub(r"\*\*|`", "", texte), "categorie": partie,
                          "cherche": cherche(mot, texte), "url": url_guide("glossaire", langue) + "#:~:text=" + mot.replace(" ", "%20"),
                          "blocs": [["p", riche(texte, langue, noms_fiches)]]})
    return r


def depannage(langue, noms_fiches):
    p = os.path.join(RACINE, "guides", "source", "depannage", langue + ".json")
    if not os.path.exists(p): return []
    r, cur = [], None
    for b in lire(p)["blocs"]:
        if b[0] == "h2":
            cur = {"id": "pb:" + b[1], "sorte": "pb", "titre": b[1], "resume": "", "url": url_guide("depannage", langue) + "#:~:text=" +
                   b[1].replace(" ", "%20"), "blocs": []}
            r.append(cur)
        elif cur is not None:
            cur["blocs"] += blocs_fiche([b], langue, noms_fiches)
    for e in r:
        textes = [x[1] for x in e["blocs"] if x[0] in ("p", "li", "astuce", "attention")]
        e["resume"] = re.sub(r"\[/?[a-z]+[^\]]*\]", "", textes[0]).replace("[lb]", "[") if textes else ""
        e["cherche"] = cherche(e["titre"], " ".join(textes))
    return r


def main():
    noms_fiches = {f[0] for f in CF.FICHES}
    os.makedirs(os.path.join(RACINE, "aide_next"), exist_ok=True)
    total = {}
    for langue in LANGUES + EN_ANGLAIS:
        src = "en" if langue in EN_ANGLAIS else langue
        entrees = fiches(src, noms_fiches) + noeuds(src, noms_fiches) + glossaire(src, noms_fiches) + depannage(src, noms_fiches)
        d = {"version": VERSION, "langue": langue, "langue_contenu": src,
             "comment_faire": SITE + "guides/" + ("" if src == "fr" else src + "/") + "comment-faire.html", "entrees": entrees}
        with open(os.path.join(RACINE, "aide_next", langue + ".json"), "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, separators=(",", ":"))
        nb = {}
        for e in entrees: nb[e["sorte"]] = nb.get(e["sorte"], 0) + 1
        total[langue] = nb
    for l, nb in total.items(): print(l, nb)


if __name__ == "__main__":
    main()
