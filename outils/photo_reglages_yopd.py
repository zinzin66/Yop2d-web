#!/usr/bin/env python3
"""Photo de la fenêtre « Réglages » (roue ⚙ de l'accueil de YopNext) dans les 13 langues, prise par le robot de YopNext (mot « accueil ») :
    YOPD=<clone de YopNext> YOPD_BIN=<dossier bin compilé par outils_essai/controle/compiler.sh> SORTIE=<dossier de travail> python3 outils/photo_reglages_yopd.py [langue…]
        -> yopd/guides/img/reglages/<langue>.png
À RELANCER si cette fenêtre change (utilisée par les aides « accueil » et « langue »). ESSAI = le numéro écrit en bas de la fenêtre."""
import os, sys
from concurrent.futures import ThreadPoolExecutor
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
sys.path.insert(0, os.path.join(ICI, 'guide_bases_yopd'))
import recettes as R
from photos_menus_yopd import JEU
from PIL import Image
import json
IMAGES = os.path.join(ICI, '../yopd/guides/img/reglages')
ESSAI = os.environ.get('ESSAI', '287')


def photo(langue, ecran):
    p = json.loads(R.projet(langue, [], [], {}))
    p = json.dumps(dict(p, nom=JEU[langue]), ensure_ascii=False)
    cas = 'photo_%s_reglages' % langue
    r = R.robot.lancer(R.BIN, R.SORTIE, cas, ['accueil', 'essai=' + ESSAI, 'fenetre=1600x900', 'taille=-1', 'langue=' + langue], lambda b: R.robot.ecrire(b, p, None), ecran=ecran)
    im = Image.open(os.path.join(R.SORTIE, 'cas', cas, 'accueil_reglages.png')).convert('RGB').crop((960, 0, 1600, 440))
    os.makedirs(IMAGES, exist_ok=True)
    im.quantize(128, dither=0).save(os.path.join(IMAGES, langue + '.png'), optimize=True)
    return langue + ' ok' # (la suite du contrôle de l'accueil demande les projets en ligne : son résultat ne compte pas ici)


if __name__ == '__main__':
    with ThreadPoolExecutor(4) as e:
        for r in e.map(lambda t: photo(t[1], 90 + t[0]), enumerate(sys.argv[1:] or R.LANGUES)):
            print(r, flush=True)
