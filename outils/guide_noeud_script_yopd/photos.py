#!/usr/bin/env python3
"""Les scripts en anglais des aides « Scripts » et « Créer un nœud avec un script » (YopD), avec le robot de YopD
(mêmes variables YOPD, YOPD_BIN et SORTIE que outils/guide_bases_yopd/recettes.py).

    python3 photos.py essai             -> joue les scripts de CODES_EN
    python3 photos.py noeuds [langue…]  -> yopd/guides/img/noeud_script/<langue>/carte.png"""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
sys.path.insert(1, os.path.join(ICI, '../guide_bases_yopd'))
import recettes as R
from recettes import N, obj, robot
import codes
S = {}
exec(open(os.path.join(ICI, '../guide_scripts_yopd/codes.py'), encoding='utf-8').read(), S)
SOIN = codes.CODES_EN['soigner'].encode()


def script(i, suite, fichier, sinon=-1, **a):
    return N(i, 'Nœud de script (sorties)' if fichier == 'heal.lua' else 'Nœud de script', suite, sinon=sinon, variable='perso:Scripts/' + fichier, **a)


def essayer(t):
    nom, objets, noeuds, variables, fichiers, i = t
    p = R.projet('en', objets, noeuds, variables)
    r = robot.lancer(R.BIN, R.SORTIE, 'sc_' + nom, ['valeurs', 'photos', 'photo1=2', 'gestes=0;0;0', 'langue=en'], lambda b: robot.ecrire(b, p, fichiers), ecran=90 + i)[:2]
    return nom, r[0], [l[:260] for l in r[1] if l.startswith(('❌', 'variables', 'joué')) or 'cript' in l or 'journal' in l]


if __name__ == '__main__':
    rond = lambda nom, x, **a: obj(nom, 'forme_carre', x, 0, **a)
    if sys.argv[1] == 'essai':
        lancer = lambda f: [N(1, 'Au démarrage', 2), N(2, 'Lancer un script', texte='perso:Scripts/' + f)]
        T = [('heal', [rond('hero', 0)], [N(1, 'Au démarrage', 2), script(2, 3, 'heal.lua', texte='10'), N(3, 'Ajouter à variable', 4, variable='c', texte='1'),
                                         script(4, 5, 'heal.lua', texte='60'), N(5, 'Ajouter à variable', 6, variable='c', texte='10'), script(6, -1, 'heal.lua', 7, texte='5'), N(7, 'Ajouter à variable', variable='c', texte='100')],
              [('health', '50'), ('c', '0')], {'Scripts/heal.lua': SOIN}),
             ('objects', [rond('hero', 0), rond('Door', 2), rond('bad', 4, tag='enemy')], lancer('a.lua'), [('c', '0')],
              {'Scripts/a.lua': (S['CODES_EN']['objets'] + '\nif not door.visible then c = c + 1 end\nif #objects("enemy") == 0 then c = c + 10 end').encode()}),
             ('aim', [rond('hero', 0), rond('goal', 5)], [N(1, 'Au démarrage', 2), script(2, 3, 'aim.lua', texte='="goal"', texte2='fast'), N(3, 'Lancer un script', texte='perso:Scripts/lire.lua')], [('c', '0')],
              {'Scripts/aim.lua': codes.CODES_EN['viser'].encode(), 'Scripts/lire.lua': b'c = math.floor(self.x + 0.5)'}),
             ('power', [rond('hero', 0)], lancer('p.lua'), [('power', '7')], {'Scripts/p.lua': S['CODES_EN']['partager'].encode()}),
             ('hide', [rond('hero', 0)], lancer('m.lua'), [('c', '0')], {'Scripts/m.lua': b'self.visible = false\nif not self.visible then c = 1 end'}),
             ('hello', [rond('hero', 0)], lancer('h.lua'), [('c', '0')], {'Scripts/h.lua': (S['CODES_EN']['premier'] + '\nc = 1').encode()})]
        with ThreadPoolExecutor(4) as e:
            for r in e.map(essayer, [t + (i,) for i, t in enumerate(T)]):
                print(*r, sep='\n   ')
    else:
        R.IMAGES = os.path.join(ICI, '../../yopd/guides/img/noeud_script')
        R.recettes = lambda l: {'carte': ([rond('hero', 0)], [script(1, -1, 'heal.lua', texte='10', x=20)], [('sante' if l == 'fr' else 'health', '50')], 0, 0, 0)}
        langues = sys.argv[2:] or R.LANGUES
        for groupe, source in (([l for l in langues if l == 'fr'], codes.CODES['soigner'].encode()), ([l for l in langues if l != 'fr'], SOIN)):
            R.FICHIERS['carte'] = {'Scripts/heal.lua': source}
            with ThreadPoolExecutor(4) as e:
                for r in e.map(lambda t: R.photo(t[1], 'carte', 90 + t[0]), enumerate(groupe)):
                    print(r, flush=True)
