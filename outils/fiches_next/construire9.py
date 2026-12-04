# Lots 2 et 3 de PROPOSITION_FICHES.md (04/12/2026) : toutes les questions restantes, rangées par thème sur des pages
# « questions-<thème> » (une question = un titre h2 avec un identifiant, pour un lien direct page.html#identifiant),
# + des problèmes de plus dans « depannage » et des comparaisons de plus dans « differences ».
# Textes : questions/<page>.py (fr, en) et questions/<page>_<langue>.py (une langue) ; consignes : questions/CONSIGNES.md.
# {N:texte français} = nom EXACT de Yop2D Next dans la langue (noms_next.py) ; un nom inconnu arrête le script.
# Lancer APRÈS construire8.py (qui réécrit « differences » et une partie de « depannage ») :
#   python3 outils/fiches_next/construire8.py && python3 outils/fiches_next/construire9.py
#   puis generer_guides.py <clone du moteur avec lang_ar>, generer_comment_faire.py, generer_llms_full.py, generer_accueil.py
import importlib.util, json, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import noms_next
from noms_next import LANGUES, RACINE, sub
if len(sys.argv) > 1: noms_next.charger(sys.argv[1])
SITE = os.path.join(RACINE, "guides", "source")
Q = os.path.join(ICI, "questions")
spec = importlib.util.spec_from_file_location("gg", os.path.join(RACINE, "outils", "generer_guides.py"))
PAGES = open(spec.origin, encoding="utf-8").read().split("PAGES_QUESTIONS = ")[1].split("\n")[0]
PAGES = json.loads(PAGES)


def charge(f):
    s = importlib.util.spec_from_file_location("m", f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.T


def textes(page, l):
    """textes d'une page dans une langue (None si pas encore traduite)"""
    if l in ("fr", "en"):
        f = os.path.join(Q, page + ".py")
        return charge(f).get(l) if os.path.exists(f) else None
    f = os.path.join(Q, "%s_%s.py" % (page, l))
    return charge(f) if os.path.exists(f) else None


manque = []
for l in LANGUES:
    for page in PAGES:
        T = textes(page, l)
        if T is None: manque.append(page + ":" + l); continue
        src = sub(l, T)
        src["next"] = True
        os.makedirs(os.path.join(SITE, page), exist_ok=True)
        json.dump(src, open(os.path.join(SITE, page, l + ".json"), "w"), ensure_ascii=False, indent=1)
    # ajouts : nos titres ont un 3e élément (identifiant) ; on les retire d'abord, puis on les remet avant le dernier conseil
    for page in ("depannage", "differences"):
        T = textes("ajouts_" + page, l)
        if T is None: manque.append("ajouts_" + page + ":" + l); continue
        p = os.path.join(SITE, page, l + ".json")
        d = json.load(open(p))
        blocs, saute = [], False
        for b in d["blocs"]:
            if b[0] == "h2": saute = len(b) > 2
            elif b[0] != "bloc": saute = False
            if not saute: blocs.append(b)
        fin = blocs.pop() if blocs[-1][0] == "tip" else None
        blocs += sub(l, T["blocs"])
        if fin: blocs.append(fin)
        d["blocs"] = blocs
        json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
    print("ok", l)
if manque: print("pas encore écrit :", " ".join(manque))
