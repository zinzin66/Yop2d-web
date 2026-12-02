import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from textes2 import G, F
from textes import T
NN = {}
for f in ["noms_next.json", "noms_next3.json", "noms_next4.json", "noms_next5.json", "noms_next6.json"]:
    for l, d in json.load(open("/tmp/claude-0/" + f)).items(): NN.setdefault(l, {}).update(d)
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
    g, f, N, P = G[l], F[l], NN[l], T[l]
    S = lambda x: sub(l, x)
    b = lambda n: f"**{N[n]}**"
    def noeud(n, details=""): return f"**{N[n]}**" + (f" : {details}" if l == "fr" else (f"： {details}" if l in ("zh", "ja") else f": {details}")) if details else f"**{N[n]}**"
    def fiche(p, h, etapes, chaines, essai, extra):
        blocs = [["p", S(f[p + "_i"])], ["besoin", [P["besoin"]]]]
        for titre, items in etapes: blocs += [["h2", S(titre)], ["bloc", [["ol", [S(x) for x in items]]]]]
        blocs += [["h2", P["nodes"]]] + [["chaine", c] for c in chaines] + [["h2", P["essaie"]], ["p", S(essai)]] + extra
        cap = lambda t: t[:1].upper() + t[1:]
        return {"next": True, "titre_page": f[p + "_t"], "description": f[p + "_d"], "h1": f[p + "_h1"], "carte": f[p + "_c"],
                "etapes": [[cap(re.split(r"[:：]", S(t))[-1].strip()), re.sub(r"\*\*|`", "", S(i[0]))] for t, i in etapes], "blocs": blocs}
    O, V = N["Objet"], N["Variable"]
    # --- interrupteur
    inter = fiche("int", None, [
        (f["int_h1s"], [fmt(g["add"], c=N["Éléments d'interface"], t=N["Interrupteur"]), fmt(g["name"], n="musique"), f["int_1b"]]),
        (fmt(g["hn"], i=2), [g["bp"], noeud("NoeudEventValeurUI", f"{O} **musique**"),
            noeud("si_variable", f"{V} **son**, {N['si_variable.comparaison']} **{N['opt_ge']}**, {N['si_variable.valeur']} **1**"),
            fmt(g["out"], s=N["si_variable>port_vrai"], n=N["jouer_musique"]) + f" ({N['jouer_musique.fichier']} : {b('Importer ou écouter des sons…')})" ,
            fmt(g["out"], s=N["si_variable>port_faux"], n=N["arreter_musique"])])],
        [[["ev", N["NoeudEventValeurUI"], "musique"], ["→"], ["cond", N["si_variable"], f"son · {N['opt_ge']} 1"], ["→", N["si_variable>port_vrai"]], ["n", N["jouer_musique"], ""]],
         [["cond", N["si_variable"], ""], ["→", N["si_variable>port_faux"]], ["n", N["arreter_musique"], ""]]],
        f["int_e"], [["tip", S(f["int_tip"])]])
    # --- pause
    pau = fiche("pau", None, [
        (f["pau_h1s"], [f["pau_1"]]),
        (f["pau_h2s"], [fmt(g["add"], c=N["Interactifs"], t=N["Bouton avec texte"]), fmt(g["name_txt"], n="pause", x="II"),
                        fmt(g["add"], c=N["Interactifs"], t=N["Bouton avec texte"]), f["pau_2c"]]),
        (f["pau_h3s"], [g["bp"], noeud("NoeudEventClicObjet", f"{O} **pause**") + " → " + b("pause_jeu") + " → " + noeud("visibilite", f"{O} **reprendre**, {N['visibilite.valeur']} **{N['Oui']}**"),
                        noeud("NoeudEventClicObjet", f"{O} **reprendre**") + " → " + b("reprendre_jeu") + " → " + noeud("visibilite", f"{O} **reprendre**, {N['visibilite.valeur']} **{N['Non']}**")]),
        (f["pau_h4s"], [f["pau_4a"], noeud("NoeudEventStart") + " → " + noeud("ouvrir_hud", f"{N['Scène']} **HUD**")])],
        [[["ev", N["NoeudEventClicObjet"], "pause"], ["→"], ["n", N["pause_jeu"], ""], ["→"], ["n", N["visibilite"], f"reprendre · {N['Oui']}"]],
         [["ev", N["NoeudEventClicObjet"], "reprendre"], ["→"], ["n", N["reprendre_jeu"], ""], ["→"], ["n", N["visibilite"], f"reprendre · {N['Non']}"]],
         [["ev", N["NoeudEventStart"], ""], ["→"], ["n", N["ouvrir_hud"], "HUD"]]],
        f["pau_e"], [["attention", S(f["pau_att"])]])
    # --- barre de vie
    vie = fiche("vie", None, [
        (fmt(g["hv"], i=1, n="vie"), [fmt(g["var"], n="vie", v=100)]),
        (f["vie_h2s"], [fmt(g["add"], c=N["Interface (HUD)"], t=N["Barre de progression"]), fmt(g["name"], n="vie_barre"), f["vie_2b"]]),
        (fmt(g["hb"], i=3), [fmt(g["add"], c=N["Interactifs"], t=N["Bouton avec texte"]), fmt(g["name_txt"], n="aie", x="-10")]),
        (fmt(g["hn"], i=4), [g["bp"], noeud("NoeudEventClicObjet", f"{O} **aie**"), noeud("ajouter_variable", f"{V} **vie**, {N['valeur_aj']} **-10**"),
            noeud("modifier_progression", f"{O} **vie_barre**, {N['modifier_progression.valeur']} `=vie`"),
            noeud("si_variable", f"{V} **vie**, {N['si_variable.comparaison']} **{N['opt_le']}**, {N['si_variable.valeur']} **0**"),
            fmt(g["out"], s=N["si_variable>port_vrai"], n=N["modifier_variable"]) + f" ({V} **vie**, {N['modifier_variable.valeur']} **100**) → " + b("recommencer_scene")])],
        [[["ev", N["NoeudEventClicObjet"], "aie"], ["→"], ["n", N["ajouter_variable"], "vie · -10"], ["→"], ["n", N["modifier_progression"], "vie_barre · =vie"]],
         [["cond", N["si_variable"], f"vie · {N['opt_le']} 0"], ["→", N["si_variable>port_vrai"]], ["n", N["modifier_variable"], "vie · 100"], ["→"], ["n", N["recommencer_scene"], ""]]],
        f["vie_e"], [["attention", S(f["vie_att"])], ["tip", S(f["vie_tip"])]])
    # --- minuteur
    mi = fiche("min", None, [
        (fmt(g["hv"], i=1, n="temps"), [fmt(g["var"], n="temps", v=30)]),
        (fmt(g["ht"], i=2), [fmt(g["add"], c=N["Textes"], t=N["Texte"]), fmt(g["name_txt"], n="temps_label", x="30")]),
        (fmt(g["hn"], i=3), [g["bp"], b("NoeudEventStart") + " → " + f["min_3b"],
            fmt(g["out"], s=N["repeter>port_a_chaque_fois"], n=N["ajouter_variable"]) + f" ({V} **temps**, {N['valeur_aj']} **-1**) → " + noeud("modifier_texte", f"{O} **temps_label**, {N['valeur_mt']} `=temps`"),
            fmt(g["out"], s=N["repeter>port_termine"], n=N["modifier_texte"]) + f" ({O} **temps_label**, {N['valeur_mt']} **{f['txt_ecoule']}**)"])],
        [[["ev", N["NoeudEventStart"], ""], ["→"], ["n", N["repeter"], "1 · 30"], ["→", N["repeter>port_a_chaque_fois"]], ["n", N["ajouter_variable"], "temps · -1"], ["→"], ["n", N["modifier_texte"], "temps_label · =temps"]],
         [["n", N["repeter"], ""], ["→", N["repeter>port_termine"]], ["n", N["modifier_texte"], f["txt_ecoule"]]]],
        f["min_e"], [["tip", S(f["min_tip"])]])
    for gid, src in [("faire-interrupteur", inter), ("faire-pause", pau), ("faire-barre-vie", vie), ("faire-minuteur", mi)]:
        os.makedirs(SITE + gid, exist_ok=True)
        json.dump(src, open(SITE + gid + "/" + l + ".json", "w"), ensure_ascii=False, indent=1)
for l in F: construire(l)
print("ok", list(F))
# fiche « changer de scène » : Yop2D demande 2D ou 3D à la création d'une scène (remarque du 02/12/2026)
for l in G:
    p = SITE + "faire-changer-scene/" + l + ".json"
    d = json.load(open(p))
    tip = ["tip", sub(l, G[l]["scene2d"])]
    if tip not in d["blocs"]:
        i = next(k for k, b in enumerate(d["blocs"]) if b[0] == "bloc")
        d["blocs"].insert(i + 1, tip)
    json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
