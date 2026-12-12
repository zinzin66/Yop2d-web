"""Relève les nœuds utilisés dans les exemples Yop2D du site (exemples/*.zip), avec leur nom français.
Usage : python3 outils/conversion_yopd/releve.py <clone de zinzin66/yop2d-moteur, branche mise-a-jour-1-0>
Écrit outils/conversion_yopd/releve.json (lu par classer.py)."""
import json, zipfile, glob, os, sys, collections
ICI = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(os.path.dirname(ICI))
sys.path.insert(0, os.path.join(SITE, 'outils'))
A = os.path.join(sys.argv[1], 'app/src/main/assets')
def lj(texte):
    return json.loads("\n".join(l for l in texte.split("\n") if not l.strip().startswith("//")).lstrip('﻿'))
cat = lj(open(A+'/catalogue_noeuds.json', encoding='utf-8').read())
fr = lj(open(A+'/lang_fr.json', encoding='utf-8').read())
nom = {}
for n in cat['noeuds']:
    k = n['cle']; nk = n.get('nomCle')
    v = fr.get(nk) if nk else None
    if not v:
        v = n.get('nom'); v = v.get('fr') if isinstance(v, dict) else v
    nom[k] = v or k
import generer_aide_noeuds as g
for cle_lang, classe in g.EVENEMENTS:
    nom[classe] = fr.get(cle_lang, classe)
usage = collections.Counter(); exemples = collections.defaultdict(set); erreurs = []
par_ex = {}
for z in sorted(glob.glob(os.path.join(SITE, 'exemples/*.zip'))):
    ex = os.path.basename(z).rsplit('-', 1)[0]
    zf = zipfile.ZipFile(z); par_ex[ex] = collections.Counter()
    for f in zf.namelist():
        if f.startswith('logique/') and f.endswith('.json') and not f.endswith('blueprint.json'):
            try: d = lj(zf.read(f).decode('utf-8'))
            except Exception as e: erreurs.append((ex, f, str(e)[:60])); continue
            for n in d.get('noeuds', []):
                k = n.get('cleNoeud') or n['classeType'].split('.')[-1]
                usage[k] += 1; exemples[k].add(ex); par_ex[ex][k] += 1
json.dump({'nom': {k: nom.get(k, k) for k in usage}, 'usage': usage, 'exemples': {k: sorted(v) for k, v in exemples.items()},
           'par_ex': par_ex, 'tous_noms': nom}, open(os.path.join(ICI, 'releve.json'), 'w'), ensure_ascii=False, indent=1)
print(len(par_ex), 'exemples,', sum(usage.values()), 'noeuds,', len(usage), 'sortes ; erreurs :', erreurs)
for k, c in usage.most_common(): print(c, k, '=', nom.get(k, '??'))
