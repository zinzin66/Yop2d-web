import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from textes2 import G
from textes3 import G3
from textes4 import G4, F4
from textes import T
NN = {}
for f in ["noms_next.json", "noms_next3.json", "noms_next4.json", "noms_next5.json", "noms_next6.json", "noms_next7.json", "noms_next8.json", "noms_next9.json", "noms_next10.json"]:
    for l, d in json.load(open("/tmp/claude-0/" + f)).items(): NN.setdefault(l, {}).update(d)
for l in NN:
    NN[l]["avec"] = NN[l]["Avec ses animations (%s)"].replace("(%s)", "").replace("（%s）", "").strip()
    for k in list(NN[l]):
        if k.startswith("o_"): NN[l][k] = NN[l][k][:1].upper() + NN[l][k][1:]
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
    g, h, w, f, N, P = G[l], G3[l], G4[l], F4[l], NN[l], T[l]
    S = lambda x: sub(l, x)
    b = lambda n: f"**{N[n]}**"
    sep = " : " if l == "fr" else ("： " if l in ("zh", "ja") else ": ")
    def noeud(n, d=""): return f"**{N[n]}**" + (sep + d if d else "")
    def fiche(p, etapes, chaines, extra):
        blocs = [["p", S(f[p + "_i"])], ["besoin", [P["besoin"]]]]
        for titre, items in etapes: blocs += [["h2", S(titre)], ["bloc", [["ol", [S(x) for x in items]]]]]
        blocs += [["h2", P["nodes"]]] + ([["chaine", c] for c in chaines] if chaines else [["p", S(h["nonode"])]])
        blocs += [["h2", P["essaie"]], ["p", S(f[p + "_e"])]] + [[k, S(v)] for k, v in extra]
        cap = lambda t: t[:1].upper() + t[1:]
        return {"next": True, "titre_page": f[p + "_t"], "description": f[p + "_d"], "h1": f[p + "_h1"], "carte": f[p + "_c"],
                "etapes": [[cap(re.split(r"[:：]", S(t))[-1].strip()), re.sub(r"\*\*|`", "", S(i[0]))] for t, i in etapes], "blocs": blocs}
    O, OB, V, SC = N["Objet"], N["Objet B"], N["Variable"], N["Scène"]
    IMPL = N["L'objet impliqué (l'objet touché)"]
    hs = lambda i, x: fmt(h["hs"], i=i, x=h[x])
    hn = lambda i: fmt(g["hn"], i=i)
    put = lambda n: fmt(h["put"], n=n)
    comp = lambda o, c: fmt(h["comp"], o=o, c=N[c])
    add = lambda c, t: fmt(g["add"], c=N[c], t=N[t])
    btn = lambda n, x: [add("Interactifs", "Bouton avec texte"), fmt(g["name_txt"], n=n, x=x)]
    txt = lambda n, x: [add("Textes", "Texte"), fmt(g["name_txt"], n=n, x=x)]
    var = lambda i, n, v: (fmt(g["hv"], i=i, n=n), [fmt(g["var"], n=n, v=v)])
    newsc = lambda s: fmt(w["newscene"], s=s)
    gosc = lambda s: fmt(w["goscene"], s=s)
    sol = (hs(1, "w_ground"), [put("sol"), h["wide"], comp("sol", "comp_sol")])
    heros_dessus = [put("heros"), comp("heros", "comp_dessus"), add("Interactifs", "fa_joystick")]
    tagev = lambda o, t: noeud("NoeudEventCollisionTag", f"{O} **{o}**, {N['NoeudEventCollisionTag.Tag']} **{t}**")
    clic = lambda o: noeud("NoeudEventClicObjet", f"{O} **{o}**")
    E = lambda k, d="": ["ev", N[k], d]
    Nn = lambda k, d="": ["n", N[k], d]
    C = lambda k, d="": ["cond", N[k], d]
    A = ["→"]
    VRAI = N["si_variable>port_vrai"]
    ge, le = N["opt_ge"], N["opt_le"]
    sj, sp, s2, st, sr = w["sc_jeu"], w["sc_perdu"], w["sc_n2"], w["sc_titre"], w["sc_reglages"]
    fi = {}
    # --- gagner
    fi["faire-gagner"] = fiche("gag", [(f["gag_h1s"], heros_dessus),
        (f["gag_h2s"], [put("piece"), fmt(h["tag"], t="piece"), w["more"]]),
        (f["gag_h3s"], txt("bravo", w["t_bravo"]) + [w["hidden"]]),
        var(4, "score", 0),
        (f["gag_h5s"], [g["bp"], tagev("heros", "piece"), noeud("detruire_objet", f"{O} **{IMPL}**"),
            noeud("ajouter_variable", f"{V} **score**, {N['valeur_aj']} **1**"),
            noeud("si_variable", f"{V} **score**, {N['si_variable.comparaison']} **{ge}**, {N['si_variable.valeur']} **3**"),
            fmt(g["out"], s=VRAI, n=N["visibilite"]) + f" ({O} **bravo**, {N['visibilite.valeur']} **{N['Oui']}**) → " + b("pause_jeu")])],
        [[E("NoeudEventCollisionTag", "heros · piece"), A, Nn("detruire_objet", IMPL), A, Nn("ajouter_variable", "score · 1"), A, C("si_variable", f"score · {ge} 3")],
         [C("si_variable"), ["→", VRAI], Nn("visibilite", f"bravo · {N['Oui']}"), A, Nn("pause_jeu")]], [("tip", f["gag_tip"])])
    # --- perdre
    fi["faire-perdre"] = fiche("per", [(f["per_h1s"], heros_dessus + [put("ennemi"), fmt(h["tag"], t="ennemi")]),
        (f["per_h2s"], [newsc(sp)] + txt("perdu_label", w["t_perdu"]) + btn("rejouer", w["t_rejouer"])),
        (f["per_h3s"], [g["bp"], clic("rejouer") + " → " + noeud("changer_scene", f"{SC} **{sj}**")]),
        (f["per_h4s"], [fmt(w["goscene"], s=sj), g["bp"], tagev("heros", "ennemi") + " → " + noeud("changer_scene", f"{SC} **{sp}**")])],
        [[E("NoeudEventCollisionTag", "heros · ennemi"), A, Nn("changer_scene", sp)], [E("NoeudEventClicObjet", "rejouer"), A, Nn("changer_scene", sj)]],
        [("tip", f["per_tip"])])
    # --- 3 vies
    fi["faire-vies"] = fiche("vie", [var(1, "vies", 3), (f["vie_h2s"], txt("vies_label", "3")),
        (f["vie_h3s"], heros_dessus + [put("ennemi"), fmt(h["tag"], t="ennemi")]),
        (hn(4), [g["bp"], tagev("heros", "ennemi"), noeud("ajouter_variable", f"{V} **vies**, {N['valeur_aj']} **-1**"),
            noeud("modifier_texte", f"{O} **vies_label**, {N['valeur_mt']} `=vies`"),
            noeud("clignotement", f"{O} **heros**, {N['clignotement.duree']} **1500**"),
            noeud("si_variable", f"{V} **vies**, {N['si_variable.comparaison']} **{le}**, {N['si_variable.valeur']} **0**"),
            fmt(g["out"], s=VRAI, n=N["modifier_variable"]) + f" ({V} **vies**, {N['modifier_variable.valeur']} **3**) → " + b("recommencer_scene")])],
        [[E("NoeudEventCollisionTag", "heros · ennemi"), A, Nn("ajouter_variable", "vies · -1"), A, Nn("modifier_texte", "=vies"), A, Nn("clignotement", "heros · 1500"), A, C("si_variable", f"vies · {le} 0")],
         [C("si_variable"), ["→", VRAI], Nn("modifier_variable", "vies · 3"), A, Nn("recommencer_scene")]], [("tip", f["vie_tip"])])
    # --- niveau suivant
    fi["faire-niveau-suivant"] = fiche("niv", [(f["niv_h1s"], [newsc(s2)]),
        (f["niv_h2s"], [f["niv_2a"]] + heros_dessus + [put("porte"), fmt(h["tag"], t="sortie")]),
        (f["niv_h3s"], [g["bp"], tagev("heros", "sortie") + " → " + noeud("changer_scene", f"{SC} **{s2}**")])],
        [[E("NoeudEventCollisionTag", "heros · sortie"), A, Nn("changer_scene", s2)]], [("tip", f["niv_tip"])])
    # --- apparitions
    fi["faire-apparitions"] = fiche("app", [(f["app_h1s"], [put("modele"), w["hidden"]]), (f["app_h2s"], [put("depart"), f["app_2b"]]),
        (f["app_h3s"], [g["bp"], b("NoeudEventStart") + " → " + f["app_3b"],
            fmt(g["out"], s=N["repeter>port_a_chaque_fois"], n=N["generer_clone"]) + f" ({O} **depart**, {OB} **modele**)"])],
        [[E("NoeudEventStart"), A, Nn("repeter", "2 · 0"), ["→", N["repeter>port_a_chaque_fois"]], Nn("generer_clone", "depart · modele")]], [("tip", f["app_tip"])])
    # --- flèches à l'écran
    fi["faire-fleches"] = fiche("fle", [sol, (hs(2, "w_hero"), [put("heros"), comp("heros", "comp_plateforme")]),
        (f["fle_h3s"], btn("gauche", "◀") + btn("droite", "▶") + btn("saut", "▲")),
        (f["fle_h4s"], [h["reopen"], f["fle_4"]])], None, [("tip", f["fle_tip"])])
    # --- garder dans l'écran
    fi["faire-garder-ecran"] = fiche("ecr", [(hs(1, "w_hero"), heros_dessus),
        (hn(2), [g["bp"], b("img") + " → " + noeud("garder_dans_ecran", f"{O} **heros**")])],
        [[E("img"), A, Nn("garder_dans_ecran", "heros")]], [("tip", f["ecr_tip"])])
    # --- vue de dessus
    fi["faire-vue-dessus"] = fiche("des", [(hs(1, "w_hero"), [fmt(h["bib"], f=N["th_ninja"], x=h["w_one"]), fmt(g["name"], n="heros")]),
        (hs(2, "w_cmd"), [comp("heros", "comp_dessus"), add("Interactifs", "fa_joystick")])], None, [("tip", f["des_tip"])])
    # --- clé et porte
    fi["faire-cle-porte"] = fiche("cle", [var(1, "cle", 0), (hs(2, "w_hero"), heros_dessus),
        (f["cle_h3s"], [put("cle_obj"), fmt(h["tag"], t="cle")]),
        (f["cle_h4s"], [put("porte"), fmt(h["tag"], t="porte"), comp("porte", "comp_sol")]),
        (f["cle_h5s"], [g["bp"], tagev("heros", "cle") + " → " + noeud("detruire_objet", f"{O} **{IMPL}**") + " → " + noeud("modifier_variable", f"{V} **cle**, {N['modifier_variable.valeur']} **1**"),
            tagev("heros", "porte") + " → " + noeud("si_variable", f"{V} **cle**, {N['si_variable.comparaison']} **{ge}**, {N['si_variable.valeur']} **1**"),
            fmt(g["out"], s=VRAI, n=N["detruire_objet"]) + f" ({O} **porte**)"])],
        [[E("NoeudEventCollisionTag", "heros · cle"), A, Nn("detruire_objet", IMPL), A, Nn("modifier_variable", "cle · 1")],
         [E("NoeudEventCollisionTag", "heros · porte"), A, C("si_variable", f"cle · {ge} 1"), ["→", VRAI], Nn("detruire_objet", "porte")]], [("tip", f["cle_tip"])])
    # --- glisser au doigt
    fi["faire-glisser"] = fiche("gli", [(hs(1, "w_set"), [put("caisse"), f["gli_1"]])], None, [("tip", f["gli_tip"])])
    # --- plateforme mobile
    fi["faire-plateforme-mobile"] = fiche("pla", [sol, (hs(2, "w_hero"), [put("heros"), comp("heros", "comp_plateforme"), add("Interactifs", "fa_joystick")]),
        (f["pla_h3s"], [put("plateforme"), comp("plateforme", "comp_ascenseur"), f["pla_3"]])], None, [("tip", f["pla_tip"])])
    # --- chute
    fi["faire-chute"] = fiche("chu", [sol, (f["chu_h2s"], [put("caisse"), f["chu_2a"], comp("caisse", "comp_tombe")])], None, [("tip", f["chu_tip"])])
    # --- cacher / montrer
    fi["faire-cacher-montrer"] = fiche("cac", [(f["cac_h1s"], [put("coffre")]), (f["cac_h2s"], btn("cacher", w["t_cacher"]) + btn("montrer", w["t_montrer"])),
        (hn(3), [g["bp"], clic("cacher") + " → " + noeud("visibilite", f"{O} **coffre**, {N['visibilite.valeur']} **{N['Non']}**"),
                 clic("montrer") + " → " + noeud("visibilite", f"{O} **coffre**, {N['visibilite.valeur']} **{N['Oui']}**")])],
        [[E("NoeudEventClicObjet", "cacher"), A, Nn("visibilite", f"coffre · {N['Non']}")], [E("NoeudEventClicObjet", "montrer"), A, Nn("visibilite", f"coffre · {N['Oui']}")]],
        [("tip", f["cac_tip"])])
    # --- faire parler
    NAR = N["Narrateur (personne ne parle)"]
    dire = lambda t: noeud("dire_phrase", f"{N['dire_phrase.personnage']} **{NAR}**, {N['dire_phrase.phrase']} **{t}**")
    fi["faire-parler"] = fiche("par", [(f["par_h1s"], [put("villageois")]),
        (f["par_h2s"], [g["bp"], clic("villageois") + " → " + dire(w["t_bonjour"]),
            fmt(g["out"], s=N["dire_phrase>port_ensuite"], n=N["dire_phrase"]) + f" ({N['dire_phrase.phrase']} **{w['t_suite']}**)"])],
        [[E("NoeudEventClicObjet", "villageois"), A, Nn("dire_phrase", w["t_bonjour"]), ["→", N["dire_phrase>port_ensuite"]], Nn("dire_phrase", w["t_suite"])]],
        [("tip", f["par_tip"])])
    # --- question à 2 réponses
    fi["faire-question"] = fiche("que", [(hn(1), [g["bp"], b("NoeudEventStart") + " → " + noeud("poser_choix",
            f"{N['poser_choix.personnage']} **{NAR}**, {N['poser_choix.question']} **{w['t_q']}**, {N['poser_choix.reponse1']} **{w['t_oui']}**, {N['poser_choix.reponse2']} **{w['t_non']}**"),
            fmt(g["out"], s=N["poser_choix>port_reponse1"], n=N["dire_phrase"]) + f" ({N['dire_phrase.phrase']} **{w['t_r1']}**)",
            fmt(g["out"], s=N["poser_choix>port_reponse2"], n=N["dire_phrase"]) + f" ({N['dire_phrase.phrase']} **{w['t_r2']}**)"])],
        [[E("NoeudEventStart"), A, C("poser_choix", w["t_q"]), ["→", N["poser_choix>port_reponse1"]], Nn("dire_phrase", w["t_r1"])],
         [C("poser_choix"), ["→", N["poser_choix>port_reponse2"]], Nn("dire_phrase", w["t_r2"])]], [("tip", f["que_tip"])])
    # --- plusieurs langues
    fi["faire-langues"] = fiche("lan", [(hn(1), [g["bp"], b("NoeudEventStart") + " → " + dire(w["t_bonjour"])]),
        (f["lan_h2s"], [f["lan_2a"], f["lan_2b"], f["lan_2c"]])],
        [[E("NoeudEventStart"), A, Nn("dire_phrase", w["t_bonjour"] + " / [..]")]], [("tip", f["lan_tip"])])
    # --- écran titre
    fi["faire-ecran-titre"] = fiche("tit", [(f["tit_h1s"], [newsc(st)]),
        (f["tit_h2s"], txt("titre", w["t_titre"]) + btn("jouer", w["t_jouer"])), (f["tit_h3s"], [fmt(f["tit_3"], s=st)]),
        (f["tit_h4s"], [g["bp"], clic("jouer") + " → " + noeud("changer_scene", f"{SC} **{sj}**")])],
        [[E("NoeudEventClicObjet", "jouer"), A, Nn("changer_scene", sj)]], [("tip", f["tit_tip"])])
    # --- transition
    fi["faire-transition"] = fiche("tra", [(f["tra_h1s"], [fmt(f["tra_1"], s=sj)]),
        (hn(2), [g["bp"], clic("jouer"), fmt(f["tra_2b"], s=sj)])],
        [[E("NoeudEventClicObjet", "jouer"), A, Nn("changer_scene_transition", f"{sj} · {N['o_h_tr_rond']}")]], [("tip", f["tra_tip"])])
    # --- écran de réglages
    fi["faire-reglages"] = fiche("reg", [(f["reg_h1s"], [newsc(sr)]), (f["reg_h2s"], [f["reg_2"]]),
        (f["reg_h3s"], btn("retour", w["t_retour"]) + [g["bp"], clic("retour") + " → " + noeud("changer_scene", f"{SC} **{st}**")]),
        (f["reg_h4s"], [f["reg_4a"]] + btn("reglages", w["t_reglages"]) + [g["bp"], clic("reglages") + " → " + noeud("changer_scene", f"{SC} **{sr}**")])],
        [[E("NoeudEventClicObjet", "reglages"), A, Nn("changer_scene", sr)], [E("NoeudEventClicObjet", "retour"), A, Nn("changer_scene", st)]],
        [("tip", f["reg_tip"])])
    # --- explosion
    fi["faire-explosion"] = fiche("exp", [(f["exp_h1s"], [put("caisse")]),
        (f["exp_h2s"], [g["bp"], clic("caisse") + " → " + noeud("effet_particules", f"{O} **caisse**, {N['effet_particules.modele']} **{N['o_Explosion']}**")
            + " → " + noeud("detruire_objet", f"{O} **caisse**")])],
        [[E("NoeudEventClicObjet", "caisse"), A, Nn("effet_particules", N["o_Explosion"]), A, Nn("detruire_objet", "caisse")]], [("tip", f["exp_tip"])])
    # --- trembler
    fi["faire-trembler"] = fiche("tre", [(hs(1, "w_btn"), btn("secouer", w["t_secouer"])),
        (f["tre_h2s"], [g["bp"], clic("secouer") + " → " + noeud("tremblement_camera", f"{N['tremblement_camera.duree']} **500**")])],
        [[E("NoeudEventClicObjet", "secouer"), A, Nn("tremblement_camera", "500")]], [("tip", f["tre_tip"])])
    # --- nuit et lampe
    fi["faire-nuit-lampe"] = fiche("nui", [(hs(1, "w_hero"), heros_dessus),
        (hn(2), [g["bp"], b("NoeudEventStart") + " → " + noeud("lumiere_ambiance", f"{N['lumiere_ambiance.niveau']} **85**")
            + " → " + noeud("lumiere_source", f"{O} **heros**, {N['lumiere_source.rayon']} **250**")])],
        [[E("NoeudEventStart"), A, Nn("lumiere_ambiance", "85"), A, Nn("lumiere_source", "heros · 250")]], [("tip", f["nui_tip"])])
    # --- APK, jeu web, icône
    fi["faire-apk"] = fiche("apk", [(f["apk_h1s"], [w["menu_jeu"], fmt("**{x}**.", x=N["Application Android (APK)"]), f["apk_1c"]]),
        (f["apk_h2s"], [f["apk_2a"], f["apk_2b"]])], None, [("tip", f["apk_tip"])])
    fi["faire-jeu-web"] = fiche("web", [(f["apk_h1s"], [w["menu_jeu"], fmt("**{x}**.", x=N["Jeu web (HTML)"]), f["web_1c"]]),
        (f["web_h2s"], [f["web_2a"]])], None, [("tip", f["web_tip"])])
    fi["faire-icone"] = fiche("ico", [(f["ico_h1s"], [w["menu_jeu"], fmt("**{x}**.", x=N["Application Android (APK)"])]),
        (f["ico_h2s"], [f["ico_2a"], f["ico_2b"], f["ico_2c"]])], None, [("tip", f["ico_tip"])])
    # fiches sans nœud mais qui ne parlent pas de comportement : le bloc « Les nœuds » est retiré
    for k in ["faire-apk", "faire-jeu-web", "faire-icone", "faire-glisser"]:
        bl = fi[k]["blocs"]
        i = next(j for j, x in enumerate(bl) if x == ["h2", P["nodes"]])
        del bl[i:i + 2]
    for gid, src in fi.items():
        os.makedirs(SITE + gid, exist_ok=True)
        json.dump(src, open(SITE + gid + "/" + l + ".json", "w"), ensure_ascii=False, indent=1)
    return list(fi)
for l in F4: IDS = construire(l)
if __name__ == "__main__": print("ok", list(F4), len(IDS))
