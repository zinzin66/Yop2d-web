import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from textes import T
N1 = json.load(open('/tmp/claude-0/noms_next.json')); N3 = json.load(open('/tmp/claude-0/noms_next3.json')); N4 = json.load(open('/tmp/claude-0/noms_next4.json')); N5 = json.load(open('/tmp/claude-0/noms_next5.json'))
SITE = '/home/user/Yop2d-web/guides/source/'
def sub(l, s):
    N = {**N1[l], **N3[l], **N4[l], **N5[l]}
    def r(m):
        k = m.group(1)
        if k not in N: raise SystemExit(f"nom manquant {l} {k}")
        return N[k]
    return re.sub(r"\{N:([^}]+)\}", r, s)
def S(l, x):
    if isinstance(x, list): return [S(l, y) for y in x]
    return sub(l, x)
for l, P in T.items():
    N = {**N1[l], **N3[l], **N4[l], **N5[l]}
    fr = l == "fr"
    def fiche(p, etapes_h, listes, chaine, extra):
        blocs = [["p", S(l, P[p + "_intro"])], ["besoin", [P["besoin"]]]]
        for h, li in zip(etapes_h, listes):
            blocs += [["h2", S(l, P[h])], ["bloc", [["ol", S(l, P[li])]]]]
        blocs += [["h2", P["nodes"]], ["chaine", chaine], ["h2", P["essaie"]], ["p", S(l, P[p + "_ess"])]] + extra
        return {"next": True, "titre_page": P[p + "_title"], "description": P[p + "_desc"], "h1": P[p + "_h1"], "carte": P[p + "_carte"],
                "etapes": [[(lambda t: t[:1].upper() + t[1:])(S(l, P[h]).split(":")[-1].split("：")[-1].strip()), S(l, P[li])[0].replace("**", "")] for h, li in zip(etapes_h, listes)], "blocs": blocs}
    vol, lab = "volume", "volume_label"
    cur = fiche("cur", ["cur_h_1", "cur_h_2", "cur_h_3"], ["cur_1", "cur_2", "cur_3"],
        [["ev", N["NoeudEventValeurUI"], vol], ["→"], ["n", N["modifier_texte"], lab + " · =volume.progression"]],
        [["tip", S(l, P["cur_tip1"])], ["tip", S(l, P["cur_tip2"])], ["tip", S(l, P["cur_tip3"])]])
    sco = fiche("sco", ["sco_h_1", "sco_h_2", "sco_h_3", "sco_h_4"], ["sco_1", "sco_2", "sco_3", "sco_4"],
        [["ev", N["NoeudEventClicObjet"], "plus"], ["→"], ["n", N["ajouter_variable"], "score · + 1"], ["→"], ["n", N["modifier_texte"], "score_label · =score"]],
        [["tip", S(l, P["sco_tip1"])], ["tip", S(l, P["sco_tip2"])]])
    sce = fiche("sce", ["sce_h_1", "sce_h_2", "sce_h_3"], ["sce_1", "sce_2", "sce_3"],
        [["ev", N["NoeudEventClicObjet"], "jouer" if fr else "play"], ["→"], ["n", N["changer_scene"], "Jeu" if fr else "Game"]],
        [["attention", S(l, P["sce_att"])], ["tip", S(l, P["sce_tip1"])]])
    for gid, src in [("faire-curseur", cur), ("faire-score", sco), ("faire-changer-scene", sce)]:
        os.makedirs(SITE + gid, exist_ok=True)
        json.dump(src, open(SITE + gid + "/" + l + ".json", "w"), ensure_ascii=False, indent=1)
print("ok")
