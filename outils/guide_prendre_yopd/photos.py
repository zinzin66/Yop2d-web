#!/usr/bin/env python3
"""Essais et images de l'aide « Prendre, tenir et lancer un objet » (YopNext) et du HUD de l'aide « Boutons et interface », avec le robot de YopNext
(mêmes variables YOPD, YOPD_BIN et SORTIE que outils/guide_bases_yopd/recettes.py, dont ce script reprend la photo des nœuds).

    python3 photos.py essai             -> joue les recettes (2D à droite et à gauche, 3D dans deux directions) et montre où va la balle
    python3 photos.py bouton            -> un vrai appui sur le bouton « Action » du HUD
    python3 photos.py jeu               -> yopd/guides/img/prendre_1..2.jpg et interface_5.jpg
    python3 photos.py noeuds [langue…]  -> yopd/guides/img/prendre/<langue>/<nom>.png"""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '../guide_bases_yopd'))
import recettes as R
from recettes import N, obj, robot
sys.path.insert(0, os.path.join(os.environ['YOPD'], 'outils_essai/camera_doigt'))
import formes3d as f3
import creer_essai_camera as camera
GUIDES = os.path.join(ICI, '../../yopd/guides/img')


def mots(langue):
    return ('balle', 'balle en main', 'en_main', 'balle à lancer') if langue == 'fr' else ('ball', 'held ball', 'holding', 'ball to throw')


def prendre(langue):
    """Objets : 0 = player, 1 = la balle en main (accrochée au départ, cachée). Le ramassage est le même en 2D et en 3D."""
    balle, _, var, _ = mots(langue)
    return [N(1, 'Au démarrage', 2, x=20), N(2, 'Accrocher à', 3, objet=1, objet2=0, x=225), N(3, 'Cacher', objet=1, x=430),
            N(4, 'Quand touche un tag', 5, objet=0, texte=balle, x=20), N(5, 'Si variable', 6, variable=var, choix=4, texte='0', x=225),
            N(6, 'Modifier variable', 7, variable=var, texte='1', x=430), N(7, 'Détruire', 8, objet=-1, x=20, y=230), N(8, 'Montrer', objet=1, x=225, y=230)]


def lancer(langue, trois_d):
    """2 = la balle à lancer (loin du jeu, « Tombe »), le modèle des copies. Sans le délai avant le tag, player reprendrait la balle tout de suite."""
    balle, _, var = mots(langue)[:3]
    return [N(11, 'Bouton appuyé', 12, choix=3, x=20), N(12, 'Si variable', 13, variable=var, choix=4, texte='1', x=225), N(13, 'Modifier variable', 14, variable=var, texte='0', x=430),
            N(14, 'Faire apparaître', 15, objet=2, objet2=1, x=20, y=195) if trois_d else N(14, 'Tirer', 15, objet=0, objet2=2, valeur=8.0, choix=1, x=20, y=195),
            N(15, 'Régler la vitesse (3D)', 16, objet=-1, texte='8', texte2='5', x=225, y=195) if trois_d else N(15, 'Pousser (angle, force)', 16, objet=-1, texte='90', texte2='6', x=225, y=195),
            N(16, 'Cacher', 17, objet=1, x=430, y=195), N(17, 'Attendre', 18, valeur=0.5, x=20, y=375), N(18, 'Donner un tag', objet=-1, texte=balle, x=225, y=375)]


def objets2d(langue, sens=1):
    b, m, _, modele = mots(langue)
    return [obj('player', 'forme_carre', -5 * sens, 0, teinte='#4DA6FF', comportement=3, reglages={'commandes': 1, 'vitesse': 2.0}),
            obj(m, 'forme_rond', -5 * sens + 0.8, 0.2, teinte='#FF7A3D', taille=0.6),
            obj(modele, 'forme_rond', -28, -0.2, teinte='#FF7A3D', taille=0.6, comportement=2),
            obj(b, 'forme_rond', -3 * sens, -0.2, teinte='#FF7A3D', taille=0.6, tag=b),
            obj('sol' if langue == 'fr' else 'ground', 'forme_carre', 0, -3.5, teinte='#4C8A4A', comportement=1, echelle=[60.0, 6.0, 1.0], chaine=False)]


def objets3d(langue, cote=False, main=3.2, ecart=0.55):
    b, m, _, modele = mots(langue)
    x, z = (0, -8) if not cote else (-8, 0)
    ax, az = (0, 1) if not cote else (1, 0)
    o3, bloc = f3.o3, lambda nom, px, pz, e, t, **a: dict(f3.o3(nom, 'forme_cube', px, 0, pz, 1), echelle=e, chaine=False, teinte=t, **a)
    angle = 270.0 if cote else 180.0
    return [dict(o3('player', 'perso:Modeles3D/Chevalier.glb', x, 0, z, 3, commandes=1, vitesse=3), angle=angle),
            dict(o3(m, 'forme_boule', x + ax * main + az * ecart, 1.5, z + az * main - ax * ecart, 0, 0.35), angle=angle, teinte='#FF7A3D'),
            dict(o3(modele, 'forme_boule', 0, 0.3, -40, 2, 0.5), teinte='#FF7A3D'),
            dict(o3(b, 'forme_boule', x + ax * 4, 0.3, z + az * 4, 0, 0.5), teinte='#FF7A3D', tag=b),
            bloc('mur', ax * 24, az * 24, [20.0, 4.0, 0.5] if not cote else [0.5, 4.0, 20.0], '#9AA3AD')] + \
           [bloc('bloc %d' % i, ax * k + az * d, az * k + ax * d, [1.2, 1.6, 1.2], '#E9C46A') for i, (k, d) in enumerate(((4, -4), (4, 4), (13, -4), (13, 4)))]


def projet(langue, objets, noeuds, trois_d, vue=2, hud=False, tour=0.0, cadre=12.0):
    var = mots(langue)[2]
    noms = {v for n in noeuds for v in [n.get('variable')] if v} | {var}
    scene = {'nom': 'Niveau 1' if langue == 'fr' else 'Level 1', 'mode': '3d' if trois_d else '2d', 'objets': objets, 'variables': [], 'noeuds': noeuds}
    if trois_d:
        scene.update(vue={'x': 0.0, 'z': 0.0, 'tour': tour, 'hauteur': 30.0, 'distance': 20.0}, reglages={'suivi': 'player', 'vue': vue})
    else:
        scene['cadre'] = {'x': 0.0, 'y': 0.0, 'hauteur': cadre}
    ui = lambda nom, cle, x, y, taille, teinte, **a: dict(obj(nom, cle, x, y, taille=taille, teinte=teinte), **a)
    h = {'nom': 'HUD', 'mode': '2d', 'variables': [], 'noeuds': [], 'cadre': {'x': 0.0, 'y': 0.0, 'hauteur': 12.0},
         'objets': [ui('joystick', 'joystick', -7, -3.3, 2.6, '#7C5CFF'), ui('saut', 'bouton_action', 8, -1.4, 1.7, '#E5484D', action=2, texte_bouton='A'),
                    ui('action', 'bouton_action', 6, -4, 1.7, '#4CC38A', action=3, texte_bouton='B')] if hud else []}
    return json.dumps({'version': 2, 'nom': 'Prendre', 'mode': scene['mode'], 'ecran': 'paysage', 'tableaux': [], 'courante': 0, 'depart': 0, 'fonctions': [],
                       'variables': [{'nom': v, 'sorte': 'entier' if v == var else 'virgule', 'depart': '0' if v == var else '-99', 'montree': False} for v in sorted(noms)],
                       'scenes': [scene, h]}, ensure_ascii=False)


def jouer(nom, p, manche, photo, ecran):
    etat, lignes = robot.lancer(R.BIN, R.SORTIE, nom, ['valeurs', 'photos', 'manche=' + manche, 'photo1=%s' % photo, 'gestes=' + ';'.join('0' * 14)],
                                lambda b: robot.ecrire(b, p, camera.fichiers()), ecran=ecran)[:2]
    return nom, etat, [l for l in lignes if l.startswith(('variables', '❌'))]


def essai():
    lire = lambda i, s, f: [N(i, 'Au démarrage', i + 1), N(i + 1, 'Attendre', i + 2, valeur=float(s)), N(i + 2, 'Modifier variable', variable=f[0], texte=f[1])]
    travail = []
    for nom, o, m, trois_d, vue in (('droite2d', objets2d('fr'), '1,0', False, 0), ('gauche2d', objets2d('fr', -1), '-1,0', False, 0), ('yeux3d', objets3d('fr'), '0,1', True, 2),
                                    ('cote3d', objets3d('fr', True), '0,1', True, 2), ('dos3d', objets3d('fr', main=1.2), '0,1', True, 1)):
        n = prendre('fr') + lancer('fr', trois_d)
        n[8] = N(11, 'Au démarrage', 10)  # à la place du doigt sur le bouton : au bout de 3 s
        n.append(N(10, 'Attendre', 12, valeur=3.0))
        # à l'instant du lancer, puis 0,6 s après : la copie est « l'objet impliqué »
        n[-2] = N(18, 'Donner un tag', 20, objet=-1, texte='balle')
        for k, (v, f) in enumerate((('bx', '=objet.x'), ('by', '=objet.y'), ('bz', '=objet.z'), ('px', '=player.x'), ('pz', '=player.z'))):
            n.append(N(20 + k, 'Modifier variable', 21 + k if k < 4 else -1, variable=v, texte=f))
        n += lire(60, 2.8, ('avant', '=en_main')) + lire(70, 6.5, ('apres', '=en_main'))
        travail.append((nom, projet('fr', o, n, trois_d, vue, tour=90.0 if nom == 'cote3d' else 0.0), m, 3.4))
    with ThreadPoolExecutor(4) as e:
        for r in e.map(lambda t: jouer(*t[1], 90 + t[0]), enumerate(travail)):
            print(*r)


def bouton():
    """Un VRAI appui du doigt sur le bouton « B » (Action) du HUD, dans une autre scène que les nœuds : lances = le nombre de balles parties (-98 = une)."""
    for trois_d in (True, False):
        n = prendre('fr') + lancer('fr', trois_d) + [N(30, 'Au démarrage', 31), N(31, 'Ouvrir le HUD', choix=1), N(61, 'Ajouter à variable', 14, variable='lances', texte='1')]
        n[10] = dict(n[10], suite=61)  # on compte les balles lancées
        assert n[10]['type'] == N(1, 'Modifier variable')['type']
        p = projet('fr', objets3d('fr') if trois_d else objets2d('fr'), n, trois_d, 2, hud=True)
        etat, lignes = robot.lancer(R.BIN, R.SORTIE, 'bouton%d' % trois_d, ['valeurs', 'photos', 'manche=0,1' if trois_d else 'manche=1,0', 'photo1=2.5',
                                    'gestes=' + ';'.join(['0'] * 5 + ['0.78:0.8>0.78:0.8'] * 4)], lambda b: robot.ecrire(b, p, camera.fichiers()), ecran=90 + trois_d)[:2]
        print('3D' if trois_d else '2D', etat, [l for l in lignes if l.startswith(('variables', '❌', 'joué'))])


def jeu():
    from PIL import Image
    direct = lambda n: [N(11, 'Au démarrage', 10)] + n[1:] + [N(10, 'Attendre', 12, valeur=3.0)]  # à la place du doigt sur le bouton
    ciel = obj('ciel', 'forme_carre', 0, 4, teinte='#6FB7E8', echelle=[60.0, 20.0, 1.0], chaine=False, ordre=-5)
    travail = []
    for nom, trois_d, vue, photo in (('tenu2d', False, 0, 2.6), ('lance2d', False, 0, 3.4), ('tenu3d', True, 2, 2.6), ('lance3d', True, 2, 3.45), ('hud3d', True, 1, 1.0), ('transparent3d', True, 1, 2.6)):
        o = objets3d('fr', ecart=0.3) if trois_d else objets2d('fr') + [ciel]
        n = prendre('fr') + direct(lancer('fr', trois_d)) + ([N(30, 'Au démarrage', 31), N(31, 'Ouvrir le HUD', choix=1)] if trois_d else [])
        if nom == 'transparent3d':  # essai seulement : le corps devient invisible, ramasse encore, et la balle en main reste visible
            n += [N(40, 'Au démarrage', 41), N(41, 'Opacité', objet=0, valeur=0.0)]
        travail.append((nom, projet('fr', o, n, trois_d, vue, hud=trois_d, cadre=7.0), '0,1' if trois_d else '1,0', photo))
    with ThreadPoolExecutor(4) as e:
        for r in e.map(lambda t: jouer(*t[1], 90 + t[0]), enumerate(travail)):
            print(*r)
    vue = lambda nom: Image.open(os.path.join(R.SORTIE, 'cas', nom, 'jeu1.png')).convert('RGB').crop((0, 66, 1280, 790))
    for sortie, noms in (('prendre_1.jpg', ('tenu2d', 'lance2d')), ('prendre_2.jpg', ('tenu3d', 'lance3d')), ('interface_5.jpg', ('hud3d',))):
        im = Image.new('RGB', (1280 * len(noms) + 20 * (len(noms) - 1), 724), 'white')
        for i, nom in enumerate(noms):
            im.paste(vue(nom), (1300 * i, 0))
        large = 1400 if len(noms) > 1 else 1000
        im.resize((large, round(im.height * large / im.width)), Image.LANCZOS).save(os.path.join(GUIDES, sortie), quality=86, optimize=True)


def noeuds(langue):
    """nom -> (nœuds, en 3D ?). Hors du français, les noms des objets sont en anglais."""
    p = prendre(langue)
    return {'debut': (p[:3], False), 'ramasser': (p[3:], False), 'lancer_2d': (lancer(langue, False), False), 'lancer_3d': (lancer(langue, True), True),
            'corps': ([N(1, 'Au démarrage', 2), N(2, 'Opacité', objet=0, valeur=0.0)], True), 'hud': ([N(1, 'Au démarrage', 2), N(2, 'Ouvrir le HUD', choix=1)], False)}


if __name__ == '__main__':
    if sys.argv[1] != 'noeuds':
        {'essai': essai, 'bouton': bouton, 'jeu': jeu}[sys.argv[1]]()
    else:
        trois = {n: t for n, (_, t) in noeuds('fr').items()}
        R.IMAGES = os.path.join(GUIDES, 'prendre')
        R.recettes = lambda l: {k: ((objets3d if t else objets2d)(l), n, {'trois_d': t}, [], [], {}) for k, (n, t) in noeuds(l).items()}
        R.projet = lambda l, o, n, v: projet(l, o, [dict(x, y=x['y'] - (0 if v['trois_d'] else 45)) for x in n], v['trois_d'])
        travail = [(l, n) for l in (sys.argv[2:] or R.LANGUES) for n in trois if n in os.environ.get('RECETTE', n).split(',')]
        for n in trois:
            if trois[n]:
                R.FICHIERS[n] = camera.fichiers()
        with ThreadPoolExecutor(4) as e:
            for r in e.map(lambda t: R.photo(t[1][0], t[1][1], 90 + t[0]), enumerate(travail)):
                print(r, flush=True)
