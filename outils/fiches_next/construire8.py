# Lot 1 de PROPOSITION_FICHES.md (04/12/2026) : pages « ou-trouver » (Où trouver… ?) et « differences » (Quelle différence
# entre… ?), 4 fiches (faire-plusieurs-objets, faire-variable, faire-sur-quoi, faire-choisir-comportement) et des problèmes
# de plus dans « depannage ».
# Textes : textes8.py (fr, en) et textes8_<langue>.py ; {N:texte français} = nom EXACT de Yop2D Next dans la langue,
# lu ICI dans les fichiers de Next (donnees/textes/<langue>.json pour l'interface) et dans aide/noeuds/<langue>/ du site
# (noms des nœuds et des catégories, générés depuis Next). Un nom introuvable arrête le script : on n'invente rien.
# Lancer : python3 outils/fiches_next/construire8.py [clone de yop2d-next]
#          puis python3 outils/generer_guides.py <clone du moteur avec lang_ar> et python3 outils/generer_comment_faire.py
import glob, json, os, re, sys
ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
SITE = os.path.join(RACINE, "guides", "source")
NEXT = sys.argv[1] if len(sys.argv) > 1 else "/home/user/yop2d-next"
sys.path.insert(0, ICI)
from textes8 import T8

LANGUES = ["fr", "en", "es", "de", "it", "pt", "ru", "zh", "ja", "ar"]


def _noeuds(l):
    """{nom français: nom dans la langue} pour les nœuds et les catégories (mêmes fichiers, même ordre dans chaque langue)"""
    r = {}
    for f in sorted(glob.glob(os.path.join(RACINE, "aide", "noeuds", "fr", "*.json"))):
        a = json.load(open(f))
        b = json.load(open(f.replace(os.sep + "fr" + os.sep, os.sep + l + os.sep)))
        r[a["categorie"]] = b["categorie"]
        assert len(a["noeuds"]) == len(b["noeuds"]), f
        for x, y in zip(a["noeuds"], b["noeuds"]): r[x["nom"]] = y["nom"]
    return r


TABLES = {}
for _l in LANGUES:
    if _l == "fr": continue
    t = json.load(open(os.path.join(NEXT, "donnees", "textes", _l + ".json")))
    TABLES[_l] = (t, _noeuds(_l))
FR_NOEUDS = set(_noeuds("fr"))
FR_UI = set(json.load(open(os.path.join(NEXT, "donnees", "textes", "en.json"))))


GARDES = {"Blueprint"}      # écrit tel quel dans toutes les langues par Next (bouton_barre("account_tree", "Blueprint", …))


def nom(l, fr):
    if fr in GARDES: return fr
    if fr not in FR_UI and fr not in FR_NOEUDS: raise SystemExit("Nom inconnu de Next : " + fr)
    if l == "fr": return fr
    ui, nd = TABLES[l]
    v = ui.get(fr) or nd.get(fr)
    if not v: raise SystemExit("Pas de traduction (%s) : %s" % (l, fr))
    return v.strip()


def sub(l, x):
    if isinstance(x, str): return re.sub(r"\{N:([^}]+)\}", lambda m: nom(l, m.group(1)), x)
    if isinstance(x, list): return [sub(l, y) for y in x]
    if isinstance(x, dict): return {k: sub(l, v) for k, v in x.items()}
    return x


def ecrire(gid, l, src):
    os.makedirs(os.path.join(SITE, gid), exist_ok=True)
    json.dump(src, open(os.path.join(SITE, gid, l + ".json"), "w"), ensure_ascii=False, indent=1)


for l in LANGUES:
    if l not in T8: print("pas encore traduit :", l); continue
    T = sub(l, T8[l])
    for gid in ["ou-trouver", "differences", "faire-plusieurs-objets", "faire-variable", "faire-sur-quoi", "faire-choisir-comportement"]:
        src = dict(T[gid])
        src["next"] = True
        ecrire(gid, l, src)
    # dépannage : problèmes ajoutés avant le dernier conseil (refait proprement à chaque lancement : on retire d'abord les nôtres)
    p = os.path.join(SITE, "depannage", l + ".json")
    dep = json.load(open(p))
    nos = {q for q, _ in T["_dep"]}
    blocs, saute = [], False
    for b in dep["blocs"]:
        if b[0] == "h2": saute = b[1] in nos
        elif b[0] != "bloc": saute = False
        if not saute: blocs.append(b)
    # une ligne de plus au 9e problème, « Mon jeu commence sur la mauvaise scène » (textes5.py)
    i = [k for k, b in enumerate(blocs) if b[0] == "h2"][8]
    ul = blocs[i + 1][1][0][1]
    if T["_dep_scene"] not in ul: ul.append(T["_dep_scene"])
    fin = blocs.pop()            # le dernier conseil (« Tu ne trouves pas ? »)
    for q, r in T["_dep"]: blocs += [["h2", q], ["bloc", [["ul", r]]]]
    blocs.append(fin)
    dep["blocs"] = blocs
    json.dump(dep, open(p, "w"), ensure_ascii=False, indent=1)
    print("ok", l)
