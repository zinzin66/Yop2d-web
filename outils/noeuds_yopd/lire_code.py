#!/usr/bin/env python3
"""Lit la table des nœuds dans le CODE de YopNext (Yop2DMaquette.cpp) et écrit noeuds.json : noms dans les 13 langues, réglages,
choix, valeurs de départ, sorties, groupe du menu « + ». Rien n'est écrit à la main ici : tout vient du code.
Lancé par generer_noeuds_yopd.py quand on lui donne un clone de YopNext."""
import json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
SOURCE = "Source/Samples/58_Yop2DMaquette/Yop2DMaquette.cpp"
LANGUES = ["en", "es", "de", "it", "pt", "ru", "id", "tr", "ar", "fa", "zh", "ja"]
# Un nœud de script est montré sous le nom de son script, jamais sous ces deux titres
PAS_DANS_LA_PAGE = {"N_SCRIPT_NOEUD", "N_SCRIPT_SI"}
# Les listes remplies par le projet (repères de la table)
REPERES = ["SCENES", "TABLEAUX", "FONCTIONS", "POLICES", "SCRIPTS", "MUSIQUES", "SONS"]


def corps(code, debut, fin):
    i = code.index(debut)
    return code[i + len(debut):code.index(fin, i)]


def sans_commentaires(texte):
    # (les // dans une chaîne n'existent pas dans ces deux tables)
    return re.sub(r"//[^\n]*", "", texte)


def champs(ligne):
    """Découpe une ligne « "Titre", F_ACTION, 1, ... » en respectant les chaînes."""
    return [m.strip() for m in re.findall(r'\s*((?:"(?:[^"\\]|\\.)*"|[^,"])+)', ligne)]


def chaine(v):
    m = re.fullmatch(r'"((?:[^"\\]|\\.)*)"', v)
    return m.group(1).replace('\\"', '"') if m else None


def lire(clone):
    code = open(os.path.join(clone, SOURCE), encoding="utf-8").read()
    noms = [n for n in re.findall(r"\bN_\w+", sans_commentaires(corps(code, "enum TypeNoeud\n{", "};")))]
    constantes = dict(re.findall(r'static const char\* (?:const )?(\w+) = "((?:[^"\\]|\\.)*)";', code))
    i = re.search(r"NOEUDS\[NB_TYPES\]\s*=\s*\n?\{", code).end()
    table = sans_commentaires(code[i:code.index("\n};", i)])
    lignes = re.findall(r'\{\s*("(?:[^"\\]|\\.)*"(?:"(?:[^"\\]|\\.)*"|[^}"])*)\}', table)
    if len(lignes) != len(noms):
        raise SystemExit(f"La table des nœuds a {len(lignes)} lignes et la liste {len(noms)} noms : le code a changé de forme.")
    groupes = [chaine(x) for x in champs(corps(code, "GROUPES[NB_GROUPES] = {", "};"))]
    g_noms = re.search(r"enum[^{]*\{([^}]*\bG_MOUV\b[^}]*)\}", code).group(1)
    g_ordre, n = {}, 0
    for x in sans_commentaires(g_noms).split(","):
        x = x.strip()
        if not x:
            continue
        if "=" in x:
            x, v = [y.strip() for y in x.split("=")]
            n = int(v)
        g_ordre[x] = n
        n += 1
    # GroupeDe : les nœuds rangés un par un
    f = corps(code, "static int GroupeDe(int type)\n{", "\n}")
    a_part = {}
    for bloc, num in re.findall(r"((?:case N_\w+:\s*)+)return (\d+);", f):
        for c in re.findall(r"N_\w+", bloc):
            a_part[c] = int(num)
    novel = set(re.findall(r"N_\w+", corps(open(os.path.join(clone, os.path.dirname(SOURCE), "NovelPlanYop.inl"), encoding="utf-8").read(),
                                           "bool CacheNp(int type)", "}")))
    langues = {l: json.load(open(os.path.join(clone, "bin/Data/Yop/langues", l + ".json"), encoding="utf-8")) for l in LANGUES}
    r = []
    for cle, ligne in zip(noms, lignes):
        if cle in PAS_DANS_LA_PAGE:
            continue
        v = champs(ligne) + [""] * 14
        def num(k):
            s = re.sub(r"f$", "", v[k])
            return float(s) if s and s != "nullptr" else 0.0
        famille = v[1][2:].lower()
        choix = v[8]
        d = {"id": cle, "nom": chaine(v[0]), "famille": famille, "objets": int(num(2))}
        unite = chaine(v[3])
        if unite is not None:
            d["curseur"] = {"unite": unite, "depart": num(4), "pas": num(5), "mini": num(6), "maxi": num(7)}
        texte = chaine(choix)
        if texte is None and choix in constantes:
            texte = constantes[choix]
            d["repere"] = choix
        elif texte is None and choix not in ("", "nullptr"):
            d["repere"] = choix
        if d.get("repere") not in REPERES and texte:
            d["choix"] = texte.split("|")
        elif choix not in ("", "nullptr") and d.get("repere") not in REPERES:
            raise SystemExit(f"{cle} : choix « {choix} » inconnu")
        if num(9):
            d["variable"] = True
        d["champs"] = int(num(10))
        aides = chaine(v[11])
        if aides:
            d["cases"] = [a.rsplit("=", 1) for a in aides.split("|")]
        g = v[12]
        d["groupe"] = (0 if famille == "evenement" else 99 if famille == "valeur" else g_ordre[g] - 1 if g.startswith("G_") else
                       10 if famille == "temps" else 3 if cle in ("N_POUR_ELEMENT", "N_POUR_LIGNE") else
                       6 if famille == "condition" else a_part.get(cle, 5))
        if cle in novel:
            d["novel"] = True
        r.append(d)
    utiles = set(groupes)
    for d in r:
        utiles.add(d["nom"])
        utiles.update(d.get("choix", []))
        utiles.update(c[0] for c in d.get("cases", []))
        utiles.update(c[1] for c in d.get("cases", []) if len(c) > 1)
    trad = {l: {k: t[k] for k in sorted(utiles) if k in t} for l, t in langues.items()}
    return {"groupes": groupes, "noeuds": r, "textes": trad}, langues


if __name__ == "__main__":
    import sys
    d, _ = lire(sys.argv[1])
    print(len(d["noeuds"]))
    for n in d["noeuds"]:
        print(n["groupe"], n["id"], "|", n["nom"], "|", n["objets"], n.get("curseur", ""), n.get("choix", n.get("repere", "")), "VAR" if n.get("variable") else "", n["champs"], n.get("cases", ""), "NOVEL" if n.get("novel") else "")
