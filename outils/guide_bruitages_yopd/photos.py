#!/usr/bin/env python3
"""Images de l'aide « Créer un bruitage » (YopNext), prises par le robot de YopNext dans les 13 langues (mot « bruitage », essai 284). YopNext doit être compilé pour
ordinateur (outils_essai/controle/compiler.sh du dépôt yopd).
    YOPD=<clone> YOPD_BIN=<fabrication>/bin SORTIE=<dossier> python3 photos.py [langue…]   -> yopd/guides/img/bruitages/<langue>/1..3.png
La photo du menu « Outils » vient de outils/photos_menus_yopd.py, celle des nœuds de outils/guide_bases_yopd/recettes.py (jouer_son)."""
import os, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
ICI, YOPD, SORTIE = os.path.dirname(os.path.abspath(__file__)), os.environ['YOPD'], os.environ['SORTIE']
sys.path.insert(0, os.path.join(YOPD, 'outils_essai', 'controle'))
import robot
SITE = os.path.join(ICI, '../../yopd')
LANGUES = 'fr en es de it pt ru id tr zh ja ar fa'.split()


def photos(t):
    i, langue = t
    cas = 'aide_bruitages_' + langue
    r = robot.lancer(os.environ['YOPD_BIN'], SORTIE, cas, ['neuf', '2d', 'bruitage', 'enligne=file://' + os.path.realpath(SITE) + '/', 'langue=' + langue], ecran=130 + i)
    dossier = os.path.join(SITE, 'guides/img/bruitages', langue)
    os.makedirs(dossier, exist_ok=True)
    for n, nom in enumerate(('2_regler', '3_tous', '6_module'), 1):
        im = Image.open(os.path.join(SORTIE, 'cas', cas, 'bruitage_%s.png' % nom)).convert('RGB').crop((8, 66, 1270, 792))
        im.quantize(96, dither=0).save(os.path.join(dossier, '%d.png' % n), optimize=True)
    return '%s %s' % (langue, r[0])


if __name__ == '__main__':
    with ThreadPoolExecutor(3) as e:
        for r in e.map(photos, enumerate(sys.argv[1:] or LANGUES)):
            print(r, flush=True)
