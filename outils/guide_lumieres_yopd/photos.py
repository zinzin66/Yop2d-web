#!/usr/bin/env python3
"""Images de l'aide « Régler les lumières » (YopNext), prises par le robot de YopNext (mêmes variables YOPD, YOPD_BIN, SORTIE et RECETTE que
outils/guide_bases_yopd/recettes.py, dont ce script reprend la photo des nœuds).

    python3 photos.py jeu               -> yopd/guides/img/lumieres_1..2.jpg (la nuit en 2D, trois lampes en 3D)
    python3 photos.py noeuds [langue…]  -> yopd/guides/img/lumieres/<langue>/<nom>.png"""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '../guide_bases_yopd'))
import recettes as R
from recettes import N, obj, robot
from PIL import Image
GUIDES = os.path.join(ICI, '../../yopd/guides/img')


def noeuds(langue='fr'):
    fr = langue == 'fr'
    heros, lampe = obj('heros' if fr else 'hero', 'forme_carre', -4, 1), obj('lampe' if fr else 'lamp', 'forme_rond', 0, 1)
    clic = N(1, 'Au clic sur un objet', 2, objet=0)
    return {
        'nuit_2d': ([heros], [N(1, 'Au démarrage', 2), N(2, 'Obscurité', 3, valeur=85.0), N(3, 'Lumière', objet=0, valeur=4.0)]),
        'lampe_couleur': ([lampe], [clic, N(2, 'Changer la couleur', objet=0, texte='#303030')]),
        'lampe_douce': ([lampe], [clic, N(2, 'Changer la couleur', 3, objet=0, texte='#808080'), N(3, 'Attendre', 4, valeur=0.5, x=20, y=190), N(4, 'Changer la couleur', objet=0, texte='#303030', x=250, y=190)]),
        # essayé en jeu pendant 5 s : 36 fois fort, 15 fois faible
        'gresille': ([lampe], [N(1, 'Au démarrage', 2), N(2, 'Répéter toutes les', texte='0.1', texte2='0', sinon=3, x=225), N(3, 'Une chance sur 100', 4, valeur=70.0, sinon=5, x=430),
                               N(4, 'Changer la couleur', objet=0, texte='#ffffff', x=635), N(5, 'Changer la couleur', objet=0, texte='#303030', x=635, y=170)]),
    }


def sauver(cas, source, sortie):
    im = Image.open(os.path.join(R.SORTIE, 'cas', cas, source)).convert('RGB')
    bas = 800 if source == 'jeu1.png' and cas == 'lum_2d' else 600
    im.crop((0, 64, im.width, bas)).resize((1000, round(1000 * (bas - 64) / im.width)), Image.LANCZOS).save(os.path.join(GUIDES, sortie), quality=86, optimize=True)


def jeu():
    # 2D : la nuit, un lutin et un feu qui éclairent, une étoile dans le noir
    sol = obj('sol', 'forme_carre', 0, -5, teinte='#4C8A4A', echelle=[30.0, 4.0, 1.0], chaine=False, comportement=1)
    ciel = obj('ciel', 'forme_carre', 0, 2, teinte='#6FB7E8', echelle=[30.0, 14.0, 1.0], chaine=False, ordre=-5)
    objets = [ciel, sol, obj('lutin', 'Images2D/imp/imp.scml', -4.5, -1.9, taille=1.0), obj('feu', 'particules2d', 4, -2.6),
              obj('caisse', 'Images2D/Box.png', 1.2, -2.5, taille=3.0), obj('caisse 2', 'Images2D/Box.png', 7.5, -2.5, taille=3.0), obj('caisse 3', 'Images2D/Box.png', -8, -2.5, taille=3.0)]
    p = R.projet('fr', objets, [N(1, 'Au démarrage', 2), N(2, 'Obscurité', 3, valeur=85.0), N(3, 'Lumière', 4, objet=2, valeur=4.0), N(4, 'Lumière', objet=3, valeur=2.5)], {})
    print(robot.lancer(R.BIN, R.SORTIE, 'lum_2d', ['photos', 'photo1=1.0', 'gestes=0;0'], lambda b: robot.ecrire(b, p, None), ecran=90)[0:2])
    sauver('lum_2d', 'jeu1.png', 'lumieres_1.jpg')
    # 3D : trois lampes pareilles, trois couleurs ; 2e partie : un nœud baisse la 1re et colore la 3e
    o3 = lambda nom, cle, x, y, z, **a: obj(nom, cle, x, y, z=z, taille0=1.0, **a)
    sol = o3('sol', 'forme_cube', 0, 0, 0, teinte='#9AA0A8', echelle=[26.0, 0.2, 16.0], chaine=False)
    mur = o3('mur', 'forme_cube', 0, 0, 3.0, teinte='#B08A6A', echelle=[26.0, 6.0, 0.3], chaine=False)
    lampes = [o3('lampe %d' % (i + 1), 'forme_lampe', x, 1.4, 1.0, taille=0.6, teinte=c) for i, (x, c) in enumerate(((-7, '#FFFFFF'), (0, '#808080'), (7, '#303030')))]
    boites = [o3('boite %d' % i, 'Crate_Wooden', x + 1.6, 0.2, 0.6) for i, x in enumerate((-7, 0, 7))]
    for nom, liste in (('lum_3d', []), ('lum_3d_clic', [N(1, 'Au démarrage', 2), N(2, 'Attendre', 3, valeur=1.0), N(3, 'Changer la couleur', 4, objet=2, texte='#303030'), N(4, 'Changer la couleur', objet=4, texte='#FF8020')])):
        scene = {'nom': 'Nuit', 'mode': '3d', 'objets': [sol, mur] + lampes + boites, 'variables': [], 'noeuds': liste,
                 'vue': {'x': 0.0, 'z': 0.0, 'tour': 0.0, 'hauteur': 24.0, 'distance': 17.0},
                 'reglages': {'soleil_force': 0, 'lumiere': '#1C2030', 'ciel': '#0A0E1C'}}
        q = json.dumps({'version': 2, 'nom': 'Lampes', 'mode': '3d', 'ecran': 'paysage', 'variables': [], 'tableaux': [], 'courante': 0, 'depart': 0, 'fonctions': [], 'scenes': [scene]}, ensure_ascii=False)
        r = robot.lancer(R.BIN, R.SORTIE, nom, ['photos', 'photo1=0.5', 'gestes=0;0;0'], lambda b: robot.ecrire(b, q, None), ecran=91)
        print(r[0:2])
    sauver('lum_3d', 'jeu1.png', 'lumieres_2.jpg')


if __name__ == '__main__':
    if sys.argv[1] == 'jeu':
        jeu()
    else:
        R.recettes, R.IMAGES = lambda l: {k: v + ({}, [], [], {}) for k, v in noeuds(l).items()}, os.path.join(GUIDES, 'lumieres')
        travail = [(l, n) for l in (sys.argv[2:] or R.LANGUES) for n in noeuds() if n in os.environ.get('RECETTE', n).split(',')]
        with ThreadPoolExecutor(4) as e:
            for r in e.map(lambda t: R.photo(t[1][0], t[1][1], 90 + t[0]), enumerate(travail)):
                print(r, flush=True)
