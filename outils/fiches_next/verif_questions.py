# Vérifie un fichier de questions (outils/fiches_next/questions/<page>.py, et ses traductions <page>_<langue>.py).
# Usage : python3 outils/fiches_next/verif_questions.py <page> [langue]
#  sans langue : vérifie fr et en (noms {N:...} connus de Next, liens vers des guides qui existent, identifiants uniques).
#  avec langue : compare la traduction à l'anglais (même forme, mêmes {N:...}, mêmes liens, mêmes `code`) et résout les noms.
import importlib.util, os, re, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import noms_next
RACINE = noms_next.RACINE
GUIDES = set(os.listdir(os.path.join(RACINE, "guides", "source")))


def charge(f):
    s = importlib.util.spec_from_file_location("m", f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.T


page = sys.argv[1]
base = charge(os.path.join(ICI, "questions", page + ".py"))
err = []


def textes(x):
    if isinstance(x, str): yield x
    elif isinstance(x, list):
        for y in x: yield from textes(y)
    elif isinstance(x, dict):
        for y in x.values(): yield from textes(y)


def controle(l, T):
    ids = []
    for t in textes(T):
        for n in re.findall(r"\{N:([^}]+)\}", t):
            if not noms_next.existe(n): err.append("%s : nom inconnu de Next : %s" % (l, n))
        for g in re.findall(r"\(guide:([a-z0-9-]+)\)", t):
            if g not in GUIDES and not g.startswith("questions-"): err.append("%s : guide inconnu : %s" % (l, g))
        if "Godot" in t or "godot" in t: err.append("%s : le mot Godot est interdit : %s" % (l, t[:80]))
    def h2(x):
        if isinstance(x, list):
            if len(x) == 3 and x[0] == "h2": ids.append(x[2])
            for y in x: h2(y)
        elif isinstance(x, dict):
            for y in x.values(): h2(y)
    h2(T)
    for i in ids:
        if not re.fullmatch(r"[a-z0-9-]+", i): err.append("%s : identifiant pas en minuscules simples : %s" % (l, i))
    if len(ids) != len(set(ids)): err.append("%s : identifiants en double" % l)


def forme(a, b, ch, l):
    if type(a) != type(b): err.append(ch + " : type différent"); return
    if isinstance(a, dict):
        if set(a) != set(b): err.append(ch + " : clés différentes %s" % (set(a) ^ set(b)))
        for k in a:
            if k in b: forme(a[k], b[k], ch + "/" + k, l)
    elif isinstance(a, list):
        if len(a) != len(b): err.append(ch + " : %d éléments au lieu de %d" % (len(b), len(a))); return
        if a and isinstance(a[0], str) and a[0] in ("p", "h2", "tip", "bloc", "ul", "ol", "besoin", "chaine", "ev", "n", "→") and a[0] != b[0]:
            err.append(ch + " : bloc %s au lieu de %s" % (b[0], a[0]))
        if len(a) == 3 and a[0] == "h2" and a[2] != b[2]: err.append(ch + " : identifiant changé (%s) : ne pas le traduire" % b[2])
        for i, (x, y) in enumerate(zip(a, b)): forme(x, y, ch + "[%d]" % i, l)
    elif isinstance(a, str):
        for motif in (r"\{N:[^}]+\}", r"\(guide:[a-z0-9-]+\)", r"`[^`]+`"):
            if sorted(re.findall(motif, a)) != sorted(re.findall(motif, b)):
                err.append(ch + " : %s pas pareils\n   en : %s\n   %s : %s" % (motif, a, l, b))


if len(sys.argv) > 2:
    l = sys.argv[2]
    tr = charge(os.path.join(ICI, "questions", "%s_%s.py" % (page, l)))
    forme(base["en"], tr, page + ":" + l, l)
    controle(l, tr)
    if not err:
        try: noms_next.sub(l, tr)
        except SystemExit as e: err.append(str(e))
else:
    for l in ("fr", "en"):
        if l not in base: err.append("langue manquante : " + l); continue
        controle(l, base[l])
    if not err: forme(base["fr"], base["en"], page + ":fr/en", "en")
    if not err:
        for l in noms_next.LANGUES:
            try: noms_next.sub(l, base["en"])
            except SystemExit as e: err.append(str(e))
print("\n".join(err) if err else "OK " + page + (" " + sys.argv[2] if len(sys.argv) > 2 else ""))
