import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from textes2 import G
from textes3 import G3, F3
from textes import T
NN = {}
for f in ["noms_next.json", "noms_next3.json", "noms_next4.json", "noms_next5.json", "noms_next6.json", "noms_next7.json", "noms_next8.json"]:
    for l, d in json.load(open("/tmp/claude-0/" + f)).items(): NN.setdefault(l, {}).update(d)
for l in NN: NN[l]["avec"] = NN[l]["Avec ses animations (%s)"].replace("(%s)", "").replace("（%s）", "").strip()
SITE = "/home/user/Yop2d-web/guides/source/"
def sub(l, s):
    def r(m):
        k = m.group(1)
        if k not in NN[l]: raise SystemExit(f"nom manquant {l} {k}")
        return NN[l][k]
    return re.sub(r"\{N:([^}]+)\}", r, s)
def fmt(_t, **kw):
    for k, v in kw.items(): _t = _t.replace("{" + k + "}", str(v))
    return _t
def construire(l):
    g, h, f, N, P = G[l], G3[l], F3[l], NN[l], T[l]
    S = lambda x: sub(l, x)
    b = lambda n: f"**{N[n]}**"
    sep = " : " if l == "fr" else ("： " if l in ("zh", "ja") else ": ")
    def noeud(n, details=""): return f"**{N[n]}**" + (sep + details if details else "")
    def fiche(p, etapes, chaines, extra):
        blocs = [["p", S(f[p + "_i"])], ["besoin", [P["besoin"]]]]
        for titre, items in etapes: blocs += [["h2", S(titre)], ["bloc", [["ol", [S(x) for x in items]]]]]
        blocs += [["h2", P["nodes"]]] + ([["chaine", c] for c in chaines] if chaines else [["p", S(h["nonode"])]])
        blocs += [["h2", P["essaie"]], ["p", S(f[p + "_e"])]] + [[k, S(v)] for k, v in extra]
        cap = lambda t: t[:1].upper() + t[1:]
        return {"next": True, "titre_page": f[p + "_t"], "description": f[p + "_d"], "h1": f[p + "_h1"], "carte": f[p + "_c"],
                "etapes": [[cap(re.split(r"[:：]", S(t))[-1].strip()), re.sub(r"\*\*|`", "", S(i[0]))] for t, i in etapes], "blocs": blocs}
    O, OB, V = N["Objet"], N["Objet B"], N["Variable"]
    hs = lambda i, w: fmt(h["hs"], i=i, x=h[w])
    put = lambda n: fmt(h["put"], n=n)
    comp = lambda o, c: fmt(h["comp"], o=o, c=N[c])
    bib = lambda th, w: fmt(h["bib"], f=N[th], x=h[w])
    add = lambda c, t: fmt(g["add"], c=N[c], t=N[t])
    sol = (hs(1, "w_ground"), [put("sol"), h["wide"], comp("sol", "comp_sol")])
    heros_dessus = [put("heros"), comp("heros", "comp_dessus"), add("Interactifs", "fa_joystick")]
    start = ["ev", N["NoeudEventStart"], ""]
    fiches = {}
    # --- caméra qui suit
    fiches["faire-camera"] = fiche("cam", [(hs(1, "w_hero"), heros_dessus),
        (fmt(g["hn"], i=2), [g["bp"], noeud("NoeudEventStart") + " → " + noeud("fixer_camera", f"{O} **heros**")])],
        [[start, ["→"], ["n", N["fixer_camera"], "heros"]]], [("tip", f["cam_tip"])])
    # --- animation selon le mouvement
    fiches["faire-animations"] = fiche("ani", [sol,
        (hs(2, "w_hero"), [bib("th_personnages", "w_one"), fmt(g["name"], n="heros")]),
        (hs(3, "w_cmd"), [comp("heros", "comp_plateforme"), f["ani_3"], add("Interactifs", "fa_joystick")])],
        None, [("tip", f["ani_tip"])])
    # --- sauter avec un bouton
    fiches["faire-sauter-bouton"] = fiche("sau", [sol,
        (hs(2, "w_hero"), [put("heros"), comp("heros", "comp_plateforme")]),
        (hs(3, "w_cmd"), [add("Interactifs", "fa_joystick"), add("Interactifs", "Bouton avec texte"), fmt(g["name_txt"], n="saut", x=f["sau_txt"])]),
        (hs(4, "w_set"), [h["reopen"], f["sau_3"]])],
        None, [("tip", N["comp_saut_joystick"])])
    # --- patrouille
    fiches["faire-patrouille"] = fiche("pat", [sol,
        (hs(2, "w_enemy"), [bib("th_ennemis", "w_onee"), fmt(g["name"], n="garde") + " " + f["pat_2"], comp("garde", "comp_patrouille")])],
        None, [("tip", N["comp_patrouille_note"])])
    # --- poursuite
    fiches["faire-poursuite"] = fiche("pou", [(hs(1, "w_hero"), heros_dessus), (hs(2, "w_enemy"), [put("ennemi")]),
        (fmt(g["hn"], i=3), [g["bp"], noeud("NoeudEventStart") + " → " + noeud("poursuivre", f"{O} **ennemi**, {OB} **heros**, {N['poursuivre.vitesse']} **4**")])],
        [[start, ["→"], ["n", N["poursuivre"], "ennemi → heros · 4"]]], [("tip", f["pou_tip"])])
    # --- tirer
    fiches["faire-tirer"] = fiche("tir", [(hs(1, "w_hero"), [put("heros")]), (hs(2, "w_model"), [put("balle"), f["tir_2"]]),
        (hs(3, "w_btn"), [add("Interactifs", "Bouton avec texte"), fmt(g["name_txt"], n="feu", x=f["tir_txt"])]),
        (fmt(g["hn"], i=4), [g["bp"], noeud("NoeudEventClicObjet", f"{O} **feu**"),
            noeud("tirer", f"{O} **heros**, {N['tirer.modele']} **balle**, {N['tirer.direction']} **0** ({h['right']})")])],
        [[["ev", N["NoeudEventClicObjet"], "feu"], ["→"], ["n", N["tirer"], "heros · balle · 0"]]], [("tip", f["tir_tip"])])
    # --- bruitage au contact
    fiches["faire-bruitage"] = fiche("son", [(hs(1, "w_hero"), heros_dessus),
        (hs(2, "w_coin"), [put("piece"), fmt(h["tag"], t="piece")]),
        (fmt(g["hn"], i=3), [g["bp"], noeud("NoeudEventCollisionTag", f"{O} **heros**, {N['NoeudEventCollisionTag.Tag']} **piece**"), f["son_3"]])],
        [[["ev", N["NoeudEventCollisionTag"], "heros · piece"], ["→"], ["n", N["jouer_son"], ""]]], [("tip", f["son_tip"])])
    # --- musique de fond
    fiches["faire-musique"] = fiche("mus", [(fmt(g["hn"], i=1), [g["bp"], b("NoeudEventStart") + " → " + b("jouer_musique"), f["mus_1"]])],
        [[start, ["→"], ["n", N["jouer_musique"], N["jouer_musique.boucle"].split("(")[0].strip() + " · " + N["oui"]]]], [("tip", f["mus_tip"])])
    # --- garder le score
    fiches["faire-sauvegarde"] = fiche("sav", [(fmt(g["hv"], i=1, n="score"), [fmt(g["var"], n="score", v=0)]),
        (fmt(g["ht"], i=2), [add("Textes", "Texte"), fmt(g["name_txt"], n="score_label", x="0")]),
        (fmt(g["hb"], i=3), [add("Interactifs", "Bouton avec texte"), fmt(g["name_txt"], n="plus", x="+1")]),
        (fmt(g["hn"], i=4), [g["bp"],
            noeud("NoeudEventStart") + " → " + noeud("charger_variables", f"{N['charger_variables.variables']} **score**"),
            fmt(g["out"], s=N["charger_variables>port_charge"], n=N["modifier_texte"]) + f" ({O} **score_label**, {N['valeur_mt']} `=score`)",
            noeud("NoeudEventClicObjet", f"{O} **plus**") + " → " + noeud("ajouter_variable", f"{V} **score**, {N['valeur_aj']} **1**") + " → " + b("modifier_texte") + " (`=score`) → "
            + noeud("sauvegarder_variables", f"{N['sauvegarder_variables.variables']} **score**")])],
        [[start, ["→"], ["n", N["charger_variables"], "score"], ["→", N["charger_variables>port_charge"]], ["n", N["modifier_texte"], "score_label · =score"]],
         [["ev", N["NoeudEventClicObjet"], "plus"], ["→"], ["n", N["ajouter_variable"], "score · 1"], ["→"], ["n", N["modifier_texte"], "=score"], ["→"], ["n", N["sauvegarder_variables"], "score"]]],
        [("tip", f["sav_tip"])])
    for gid, src in fiches.items():
        os.makedirs(SITE + gid, exist_ok=True)
        json.dump(src, open(SITE + gid + "/" + l + ".json", "w"), ensure_ascii=False, indent=1)
for l in F3: construire(l)
print("ok", list(F3))
