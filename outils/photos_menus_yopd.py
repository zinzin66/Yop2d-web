#!/usr/bin/env python3
"""Photos des menus « Outils » et « Projet » de YopNext pour les aides, prises par le robot de YopNext dans les 13 langues (mot « menuhaut », essai 283) :
    YOPD=<clone de YopNext> YOPD_BIN=<dossier bin compilé par outils_essai/controle/compiler.sh> SORTIE=<dossier de travail> python3 outils/photos_menus_yopd.py [langue…]
        -> yopd/guides/img/menus/<langue>/outils.png et projet.png
UN OUTIL AJOUTÉ OU DÉPLACÉ DANS LE MENU « OUTILS » DE YOPD = RELANCER (utilisées par les aides musique, titres, animation-3d, noeud-script, projet)."""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, 'guide_bases_yopd'))
import recettes as R
from PIL import Image
IMAGES = os.path.join(ICI, '../yopd/guides/img/menus')
JEU = {'fr': 'Mon jeu', 'en': 'My game', 'es': 'Mi juego', 'de': 'Mein Spiel', 'it': 'Il mio gioco', 'pt': 'Meu jogo', 'ru': 'Моя игра', 'id': 'Gimku',
       'tr': 'Oyunum', 'zh': '我的游戏', 'ja': 'マイゲーム', 'ar': 'لعبتي', 'fa': 'بازی من'}


def photo(langue, ecran):
    p = R.projet(langue, [R.obj('texte' if langue == 'fr' else 'text', 'texte', 0, 0, texte=R.BONJOUR[langue])], [], {})
    p = json.loads(p)
    p = json.dumps(dict(p, nom=JEU[langue], scenes=[dict(s, nom=JEU[langue]) for s in p['scenes'][:1]]), ensure_ascii=False)
    cas = 'photo_%s_menus' % langue
    r = R.robot.lancer(R.BIN, R.SORTIE, cas, ['menuhaut', 'fenetre=1600x738', 'taille=2', 'gestes=0', 'langue=' + langue], lambda b: R.robot.ecrire(b, p, None), ecran=ecran)
    os.makedirs(os.path.join(IMAGES, langue), exist_ok=True)
    for numero, nom in ((1, 'outils'), (5, 'projet')):
        im = Image.open(os.path.join(R.SORTIE, 'cas', cas, 'menu_haut_%d.png' % numero)).convert('RGB')
        im.quantize(128, dither=0).save(os.path.join(IMAGES, langue, nom + '.png'), optimize=True)
    return '%s %s' % (langue, r[0])


if __name__ == '__main__':
    with ThreadPoolExecutor(4) as e:
        for r in e.map(lambda t: photo(t[1], 90 + t[0]), enumerate(sys.argv[1:] or R.LANGUES)):
            print(r, flush=True)
