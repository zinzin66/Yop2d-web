#!/usr/bin/env python3
"""Image des nœuds de l'aide « Caméra d'une scène 3D » (YopNext), prise par le robot de YopNext (mêmes variables YOPD, YOPD_BIN et SORTIE que
outils/guide_bases_yopd/recettes.py) :  python3 photos.py [langue…]  -> yopd/guides/img/camera3d/<langue>/respiration.png"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '../guide_bases_yopd'))
import recettes as R
from recettes import N, obj, robot
from PIL import Image
IMAGES = os.path.join(ICI, '../../yopd/guides/img/camera3d')


def noeuds(langue='fr'):
    heros = obj('heros' if langue == 'fr' else 'hero', 'forme_carre', 0, 1)
    # essayé en jeu 3D, vue « Dans ses yeux », héros à l'arrêt : la vue monte pendant 2 s puis redescend pendant 2 s, sans fin
    return {'respiration': ([heros], [N(1, 'Au démarrage', 2), N(2, 'Répéter toutes les', texte='4', texte2='0', sinon=3, x=225),
                                      N(3, 'Grandir en douceur', 4, objet=0, texte='1.05', texte2='2', x=430), N(4, 'Attendre', 5, valeur=2.0, x=635),
                                      N(5, 'Grandir en douceur', objet=0, texte='1', texte2='2', x=840)])}


def photo(langue, ecran, large=1900):
    """Comme R.photo, dans une fenêtre plus large : 5 cartes sur une ligne (plus serrées, leurs fils font des boucles)."""
    objets, liste = noeuds(langue)['respiration']
    p = R.projet(langue, objets, [dict(n, x=n['x'] + 260, y=n['y'] + 50) for n in liste], {})
    cas = 'photo_%s_respiration' % langue
    r = robot.lancer(R.BIN, R.SORTIE, cas, ['photo_noeuds', 'photos', 'fenetre=%dx900' % large, 'gestes=0', 'langue=' + langue], lambda b: robot.ecrire(b, p, None), ecran=ecran)
    im = Image.open(os.path.join(R.SORTIE, 'cas', cas, 'noeuds.png')).convert('RGB').crop((0, 64, large, 900))
    fond, px = im.getpixel((large - 20, 820)), im.load()
    plein = [(x, y) for x in range(200, large, 2) for y in range(0, 836, 2) if sum(abs(a - b) for a, b in zip(px[x, y], fond)) > 40]
    xs, ys = [x for x, _ in plein], [y for _, y in plein]
    os.makedirs(os.path.join(IMAGES, langue), exist_ok=True)
    im.crop((min(xs) - 30, max(0, min(ys) - 30), min(large, max(xs) + 30), max(ys) + 30)).quantize(128, dither=0).save(os.path.join(IMAGES, langue, 'respiration.png'), optimize=True)
    return '%s %s' % (langue, r[0])


if __name__ == '__main__':
    with ThreadPoolExecutor(4) as e:
        for r in e.map(lambda t: photo(t[1], 90 + t[0]), enumerate(sys.argv[1:] or R.LANGUES)):
            print(r, flush=True)
