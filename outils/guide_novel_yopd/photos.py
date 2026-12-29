#!/usr/bin/env python3
"""Essais et images de la partie « Un mini-jeu dans ton histoire » de l'aide « Le mode Novel » (YopNext), avec le robot de YopNext
(mêmes variables YOPD, YOPD_BIN et SORTIE que outils/guide_bases_yopd/recettes.py).

    python3 photos.py essai             -> histoire, mini-jeu (carte ou scène placée), puis retour à l'histoire (c = 1)
    python3 photos.py jeu               -> yopd/guides/img/novel_6.jpg
    python3 photos.py noeuds [langue…]  -> yopd/guides/img/novel/<langue>/<nom>.png"""
import json, os, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '../guide_bases_yopd'))
import recettes as R
from recettes import N, obj, robot
GUIDES = os.path.join(ICI, '../../yopd/guides/img')
POMPON = zipfile.ZipFile(os.path.join(ICI, '../../yopd/novel_pompon-3.zip'))
P = json.loads(POMPON.read('projet.json'))
FICHIERS = {n[len('assets/'):]: POMPON.read(n) for n in POMPON.namelist() if n.startswith('assets/') and not n.endswith('/')}
TAP = '0.5:0.8>0.5:0.8'


def noeuds(langue):
    """Les scènes : 0 = l'histoire, 1 = le mini-jeu, 2 = la suite, 3 = le menu du joueur."""
    ours = 'ours' if langue == 'fr' else 'bear'
    return {'lancer': [N(20, 'Quand le dialogue est fini', 21, x=20), N(21, 'Placer une scène', choix=1, texte='0', texte2='0', x=225)],
            'gagner': [N(10, 'Quand touche un tag', 11, objet=0, texte=ours, x=20), N(11, 'Aller à la scène', choix=2, x=225)]}


def bloc(nom, x, y, large, haut, teinte, ordre, **a):
    return obj(nom, 'forme_carre', x, y, teinte=teinte, ordre=ordre, echelle=[large, haut, 1.0], chaine=False, **a)


def projet(langue, facon='placer', ours=2.5):
    fr, n = langue == 'fr', noeuds(langue)
    noms = ('La forêt', 'Mini-jeu', 'La suite') if fr else ('The forest', 'Mini-game', 'What happens next')
    menu = json.loads(json.dumps(next(s for s in P['scenes'] if s['nom'] == 'Menu du joueur')))
    menu['nom'] = 'Menu du joueur' if fr else json.load(open(os.path.join(os.environ['YOPD'], 'bin/Data/Yop/langues/%s.json' % langue), encoding='utf-8'))['Menu du joueur']
    compter = lambda v: [N(1, 'Au démarrage', 2), N(2, 'Ajouter à variable', variable=v, texte='1')]
    decor = [o for o in P['scenes'][0]['objets'] if str(o.get('modele', '')).startswith('perso:')][:1]

    def histoire(i, texte, plus):
        return {'nom': noms[i], 'mode': '2d', 'plan': {'id': i + 1, 'x': 300 * i, 'y': 30, 'suites': [{'vers': 2, 'quand': 'fin'}] if i == 0 and facon == 'carte' else []},
                'dialogue': {'lignes': [{'qui': 'Lina', 'texte': texte, 'duree': 0}], 'fin': 'efface' if i == 0 else 'reste'},
                'objets': decor, 'variables': [], 'noeuds': plus, 'cadre': {'x': 0.0, 'y': 0.0, 'hauteur': 9.0}}
    debut = n['lancer'] if facon == 'placer' else []
    mini = {'nom': noms[1], 'mode': '2d', 'plan': {'id': 2, 'x': 300, 'y': 30, 'suites': []}, 'variables': [], 'cadre': {'x': 0.0, 'y': 0.0, 'hauteur': 9.0}, 'noeuds': n['gagner'],
            'objets': [obj('player', 'forme_carre', -3.6, -0.9, teinte='#E5484D', ordre=3, comportement=3, reglages={'commandes': 1, 'vitesse': 3.0}),
                       bloc('fenetre', 0, 0.2, 9.4, 5.4, '#2B2F4A', 0), bloc('fond', 0, 0.2, 9.0, 5.0, '#8FD3F4', 1), bloc('sol', 0, -1.9, 9.0, 0.8, '#4C8A4A', 2, comportement=1),
                       obj('ours' if fr else 'bear', 'perso:Images/Pompon/Objets/ours.png', ours, -0.8, taille=0.7, ordre=3, tag='ours' if fr else 'bear')]}
    if facon != 'carte':  # par-dessus l'image ou dans la scène, YopNext ne montre pas son joystick : le mini-jeu a le sien
        mini['objets'] += [obj('joystick', 'joystick', -6.4, -2.9, taille=1.7, teinte='#7C5CFF'), obj('saut', 'bouton_action', 6.6, -3.0, taille=1.1, teinte='#E5484D', action=2, texte_bouton='A')]
    if facon != 'photo':
        mini['noeuds'] = mini['noeuds'] + compter('mini')
    d = dict(P, nom='Mini', langueNovel='fr', courante=0, depart=0, fonctions=[], scenes=[histoire(0, "Attrape l'ours !", debut), mini, histoire(2, 'Bravo !', compter('c')), menu], titreJoueur=True,
             variables=P['variables'] + [{'nom': v, 'sorte': 'entier', 'depart': '0', 'montree': False} for v in ('mini', 'c')])
    return json.dumps(d, ensure_ascii=False)


def jouer(cas, facon, photo, ecran, ours):
    r = robot.lancer(R.BIN, R.SORTIE, cas, ['valeurs', 'photos', 'photo1=%s' % photo, 'gestes=' + ';'.join(['0', TAP, '0'] + ['0.1:0.845>0.16:0.845'] * 7)],
                     lambda b: robot.ecrire(b, projet('fr', facon, ours), FICHIERS), ecran=ecran)[:2]
    v = [m for l in r[1] if l.startswith('variables') for m in l.split() if m.split('=')[0] in ('mini', 'c')]
    return cas, r[0], v, [l[:110] for l in r[1] if l.startswith('❌') or 'HUD' in l]


if __name__ == '__main__':
    if sys.argv[1] in ('essai', 'jeu'):
        T = [('nv_' + f, f, 8, 90 + i, -1.8) for i, f in enumerate(('placer', 'carte'))] if sys.argv[1] == 'essai' else [('nv_jeu', 'placer', 3.6, 90, 2.5)]
        with ThreadPoolExecutor(3) as e:
            for r in e.map(lambda t: jouer(*t), T):
                print(*r)
        if sys.argv[1] == 'jeu':
            from PIL import Image
            Image.open(os.path.join(R.SORTIE, 'cas/nv_jeu/jeu1.png')).convert('RGB').crop((0, 50, 1280, 740)).resize((1000, 539), Image.LANCZOS).save(os.path.join(GUIDES, 'novel_6.jpg'), quality=86, optimize=True)
    else:
        R.IMAGES = os.path.join(GUIDES, 'novel')
        R.recettes = lambda l: {k: (0, n, l, 0, 0, 0) for k, n in noeuds(l).items()}

        def une(l, o, n, v):
            d = json.loads(projet(l))
            d['scenes'][0]['noeuds'], d['scenes'][0]['objets'] = n, d['scenes'][1]['objets']
            d['scenes'][3].update(objets=[], noeuds=[], cadre={'x': 0.0, 'y': 0.0, 'hauteur': 9.0})  # un seul cadre partout : pas de message à l'écran
            return json.dumps(d, ensure_ascii=False)
        R.projet = une
        for k in noeuds('fr'):
            R.FICHIERS[k] = FICHIERS
        travail = [(l, n) for l in (sys.argv[2:] or R.LANGUES) for n in noeuds('fr')]
        with ThreadPoolExecutor(4) as e:
            for r in e.map(lambda t: R.photo(t[1][0], t[1][1], 90 + t[0]), enumerate(travail)):
                print(r, flush=True)
