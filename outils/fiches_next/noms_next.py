# Noms exacts de Yop2D Next dans les 10 langues du site (04/12/2026, sorti de construire8.py pour les lots suivants).
# nom(langue, "texte français") : interface = donnees/textes/<langue>.json de Next (clés = français) ;
# nœuds et catégories = aide/noeuds/<langue>/ du site (générés depuis Next, même ordre dans chaque langue).
# Un nom inconnu arrête tout : on n'invente rien.
import glob, json, os, re
ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
LANGUES = ["fr", "en", "es", "de", "it", "pt", "ru", "zh", "ja", "ar"]
GARDES = {"Blueprint"}      # écrit tel quel dans toutes les langues par Next
_T = {}


def _noeuds(l):
    r = {}
    for f in sorted(glob.glob(os.path.join(RACINE, "aide", "noeuds", "fr", "*.json"))):
        a = json.load(open(f))
        b = json.load(open(f.replace(os.sep + "fr" + os.sep, os.sep + l + os.sep)))
        r[a["categorie"]] = b["categorie"]
        for x, y in zip(a["noeuds"], b["noeuds"]): r[x["nom"]] = y["nom"]
    return r


def charger(next_dir="/home/user/yop2d-next"):
    _T["fr_ui"] = set(json.load(open(os.path.join(next_dir, "donnees", "textes", "en.json"))))
    _T["fr_nd"] = set(_noeuds("fr"))
    for l in LANGUES[1:]:
        _T[l] = (json.load(open(os.path.join(next_dir, "donnees", "textes", l + ".json"))), _noeuds(l))


def existe(fr):
    if not _T: charger()
    return fr in GARDES or fr in _T["fr_ui"] or fr in _T["fr_nd"]


def nom(l, fr):
    if not _T: charger()
    if fr in GARDES: return fr
    if not existe(fr): raise SystemExit("Nom inconnu de Next : " + fr)
    if l == "fr": return fr.split("|")[0]       # « Annuler|geste » : même mot français, sens précis (Txt.t2 de Next)
    ui, nd = _T[l]
    v = ui.get(fr) or nd.get(fr)
    if not v: raise SystemExit("Pas de traduction (%s) : %s" % (l, fr))
    return v.strip()


def sub(l, x):
    if isinstance(x, str): return re.sub(r"\{N:([^}]+)\}", lambda m: nom(l, m.group(1)), x)
    if isinstance(x, list): return [sub(l, y) for y in x]
    if isinstance(x, dict): return {k: sub(l, v) for k, v in x.items()}
    return x
