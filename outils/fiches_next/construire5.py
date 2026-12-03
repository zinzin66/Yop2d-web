import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from construire4 import NN, sub          # noms exacts de Next (fabrique aussi les fiches du lot 4 : sans effet)
from textes5 import F5
SITE = "/home/user/Yop2d-web/guides/source/"
for l, f in F5.items():
    S = lambda x: sub(l, x)
    glo = {"next": True, "titre_page": f["glo_t"], "description": f["glo_d"], "h1": f["glo_h1"], "carte": f["glo_c"],
           "blocs": [["p", S(f["glo_i"])]] + sum(([["h2", f[h]], ["bloc", [["ul", [S(x) for x in f[k]]]]]] for h, k in
                     [("glo_h_jeu", "jeu"), ("glo_h_obj", "obj"), ("glo_h_noe", "noe"), ("glo_h_fin", "fin")]), []) + [["tip", S(f["glo_tip"])]]}
    dep = {"next": True, "titre_page": f["dep_t"], "description": f["dep_d"], "h1": f["dep_h1"], "carte": f["dep_c"],
           "blocs": [["p", S(f["dep_i"])], ["tip", S(f["dep_glo"])]] + sum(([["h2", S(q)], ["bloc", [["ul", [S(x) for x in r]]]]] for q, r in f["pb"]), [])
                    + [["tip", S(f["dep_ia"])]]}
    for gid, src in [("glossaire", glo), ("depannage", dep)]:
        os.makedirs(SITE + gid, exist_ok=True)
        json.dump(src, open(SITE + gid + "/" + l + ".json", "w"), ensure_ascii=False, indent=1)
print("ok", list(F5))
