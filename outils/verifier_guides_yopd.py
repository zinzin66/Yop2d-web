#!/usr/bin/env python3
"""Vérifie les guides de YopNext d'une langue par rapport à l'anglais : python3 outils/verifier_guides_yopd.py <langue> [clone de YopNext]
Mêmes blocs, mêmes ancres, mêmes noms {N:...}, mêmes `codes`, mêmes liens, pas de « Godot », rien de resté en anglais."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generer_yopd import GUIDES, charger

langue, clone = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else '/home/user/yopd'
table = json.load(open(os.path.join(clone, 'bin/Data/Yop/langues/%s.json' % langue), encoding='utf-8'))
nb = 0


def plat(b):
    return [b[1]] if b[0] in ('h2', 'p', 'tip', 'att') else list(b[1]) if b[0] in ('ol', 'ul') \
        else [b[2]] if b[0] in ('img', 'video') else list(b[1]) + [c for ligne in b[2] for c in ligne] if b[0] == 'table' else []


def comparer(ou, a, b):
    global nb
    for quoi, motif in (('noms', r'\{N:[^}]+\}'), ('codes', r'`[^`]+`'), ('liens', r'\]\([^)]+\)')):
        x, y = sorted(re.findall(motif, a)), sorted(re.findall(motif, b))
        if x != y:
            nb += 1
            print('%s : %s différents\n   en %s\n   %s %s' % (ou, quoi, x, langue, y))
    if a.count('**') != b.count('**'):
        nb += 1
        print(ou, ': gras différent (%d / %d)' % (a.count('**') // 2, b.count('**') // 2))
    for n in re.findall(r'\{N:([^}|]+)', b):
        if n not in table:
            nb += 1
            print(ou, ': nom inconnu de YopNext', n)
    if a == b and len(re.sub(r'\{N:[^}]+\}|`[^`]+`|[^A-Za-z]', '', a)) > 14:
        nb += 1
        print(ou, ': resté en anglais :', a[:80])
    if 'Godot' in b:
        nb += 1
        print(ou, ': mot interdit')


for guide, dossier in GUIDES:
    if not os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), dossier, langue + '.py')):
        nb += 1
        print(dossier, ': fichier manquant')
        continue
    e, t = charger(dossier, 'en'), charger(dossier, langue)
    for cle in ('TITRE', 'MENU', 'SOUS_TITRE', 'DESCRIPTION', 'DEPUIS', 'PIED'):
        comparer('%s %s' % (guide, cle), getattr(e, cle, ''), getattr(t, cle, ''))
    if len(e.BLOCS) != len(t.BLOCS):
        nb += 1
        print(guide, ': %d blocs au lieu de %d' % (len(t.BLOCS), len(e.BLOCS)))
    for i, (x, y) in enumerate(zip(e.BLOCS, t.BLOCS)):
        px, py = plat(x), plat(y)
        if x[0] != y[0] or len(px) != len(py) or (x[0] in ('code', 'img', 'video') and x[1] != y[1]) or (x[0] == 'h2' and x[2] != y[2]):
            nb += 1
            print(guide, 'bloc', i, ': pas le même', x[:2], y[:2])
            continue
        for k, (p, q) in enumerate(zip(px, py)):
            comparer('%s bloc %d.%d' % (guide, i, k), p, q)
    if hasattr(e, 'ORDRES'):
        if len(e.TABLE) != len(t.TABLE) or set(e.ORDRES) != set(t.ORDRES):
            nb += 1
            print(guide, ': tableau des ordres différent', set(e.ORDRES) ^ set(t.ORDRES))
        for k in e.ORDRES:
            comparer('%s ordre %s' % (guide, k), e.ORDRES[k], t.ORDRES.get(k, ''))
print('problèmes', nb)
