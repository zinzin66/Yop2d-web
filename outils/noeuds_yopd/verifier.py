#!/usr/bin/env python3
"""Contrôle les traductions de la page « Tous les nœuds » : python3 outils/noeuds_yopd/verifier.py [langue]
Mêmes nœuds, mêmes repères {N:…}, mêmes nombres et codes que l'anglais ; page_<langue>.json : mêmes clés et mêmes repères."""
import json, os, re, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ICI))


def lire(langue):
    lignes = [l.rstrip('\n') for l in open(os.path.join(ICI, langue + '.txt'), encoding='utf-8')]
    return [tuple(l.split(': ', 1)) if ': ' in l else (l, '') for l in lignes if l.strip() and not l.startswith('#')]


def reperes(t):
    return sorted(re.findall(r'\{[^}]+\}|\*\*|\(guide:\w+\)', t))


def codes(t):
    t = re.sub(r'\{N:[^}]+\}', '', t)
    return sorted(re.findall(r'#[0-9a-fA-F]{6}|\d+(?:[.,]\d+)?', t.replace(',', '.')))


def plat(x, chemin=''):
    if isinstance(x, dict):
        return {k: v for c, y in x.items() for k, v in plat(y, chemin + '/' + c).items()}
    if isinstance(x, list):
        return {k: v for i, y in enumerate(x) for k, v in plat(y, '%s/%d' % (chemin, i)).items()}
    return {chemin: x}


def verifier(langue):
    en, t, fautes = lire('en'), lire(langue), []
    if [a for a, _ in en] != [a for a, _ in t]:
        manque, trop = [a for a, _ in en if a not in dict(t)], [a for a, _ in t if a not in dict(en)]
        fautes.append('nœuds manquants %s, en trop %s, ou ordre / doublon' % (manque[:9], trop[:9]))
    t = dict(t)
    for cle, x in en:
        y = t.get(cle, '')
        if not y or y == x:
            fautes.append('%s : pas traduit' % cle)
        elif reperes(x) != reperes(y):
            fautes.append('%s : repères %s au lieu de %s' % (cle, reperes(y), reperes(x)))
        elif codes(x) != codes(y):
            fautes.append('%s : nombres %s au lieu de %s (normal si un nombre est écrit en lettres)' % (cle, codes(y), codes(x)))
    import generer_noeuds_yopd as gn
    a, b = plat(gn.PAGE['en']), plat(json.load(open(os.path.join(ICI, 'page_%s.json' % langue), encoding='utf-8')))
    if set(a) != set(b):
        fautes.append('page_%s.json : clés différentes %s' % (langue, sorted(set(a) ^ set(b))))
    fautes += ['page_%s.json %s : repères' % (langue, k) for k in a if k in b and reperes(a[k]) != reperes(b[k])]
    print('%s : %s' % (langue, 'tout est bon' if not fautes else '\n  '.join(['%d remarque(s)' % len(fautes)] + fautes)))
    return not fautes


if __name__ == '__main__':
    langues = sys.argv[1:] or ['es', 'de', 'it', 'pt', 'ru', 'id', 'tr', 'zh', 'ja', 'ar', 'fa']
    sys.exit(0 if all([verifier(l) for l in langues]) else 1)
