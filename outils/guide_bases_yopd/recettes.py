#!/usr/bin/env python3
"""Les recettes de la page « Les bases avec les nœuds » (YopD) : le robot de YopD essaie chacune, puis photographie ses nœuds dans les 13 langues.

    YOPD=<clone de YopD> YOPD_BIN=<dossier bin de YopD compilé par outils_essai/controle/compiler.sh> SORTIE=<dossier de travail> \
        python3 recettes.py essai            -> joue les recettes et vérifie le résultat
        python3 recettes.py photos [langue…] -> yopd/guides/img/bases/<langue>/<recette>.png
        (à la fin : le nom d'une seule recette avec RECETTE=<nom>)
NOUVELLE FICHE = une ligne dans recettes() + ses textes dans les 13 fichiers de langue."""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(os.environ['YOPD'], 'outils_essai/controle'))
import robot
BIN, SORTIE = os.environ['YOPD_BIN'], os.environ['SORTIE']
IMAGES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../yopd/guides/img/bases')
LANGUES = ['fr', 'en', 'es', 'de', 'it', 'pt', 'ru', 'id', 'tr', 'zh', 'ja', 'ar', 'fa']
N = robot.noeud
TAP = 'gestes=0.5:0.75;0.5:0.75;0.5:0.75'
BRAVO = {'fr': 'Gagné !', 'en': 'You win!', 'es': '¡Ganaste!', 'de': 'Gewonnen!', 'it': 'Hai vinto!', 'pt': 'Você venceu!', 'ru': 'Победа!',
         'id': 'Kamu menang!', 'tr': 'Kazandın!', 'zh': '你赢了！', 'ja': 'クリア！', 'ar': 'لقد فزت!', 'fa': 'بردی!'}


def obj(nom, modele, x, y, **a):
    o = dict(nom=nom, modele=modele, x=float(x), y=float(y), z=0.0, angle=0.0, taille=1.0, comportement=0)
    o.update(a)
    return o


def recettes(langue='fr'):
    """nom -> (objets, nœuds, variables {nom: départ}, mots du robot, lectures [(seconde, variable, formule)], {variable: (min, max)})"""
    fr = langue == 'fr'
    piece, vies, ennemi = ('piece', 'vies', 'ennemi') if fr else ('coin', 'lives', 'enemy')
    btn = obj('btn1', 'ui_bouton', 0, -3, texte='btn1', taille=1.5)
    btn2 = obj('btn2', 'ui_bouton', 5, -3, texte='btn2', taille=1.5)
    player = obj('player', 'forme_carre', -4, 1, teinte='#4DA6FF')
    texte = obj('texte score', 'texte', 0, 4, texte='Score : {score}')
    rond = lambda nom, x, couleur, tag: obj(nom, 'forme_rond', x, 1, teinte=couleur, taille=0.8, tag=tag)
    clic = lambda i, suite: N(i, 'Au clic sur un objet', suite, objet=0)
    marche = dict(player, comportement=4)
    return {
        'deplacer_bouton': ([btn, player], [clic(1, 2), N(2, 'Déplacer de', objet=1, texte='1', texte2='0')], {}, [TAP],
                            [(4, 'x', '=player.x')], {'x': (-1, -1)}),
        'tenir': ([btn, player], [clic(1, 2), N(2, 'Avancer', objet=1, valeur=3.0), N(3, 'Fin de clic sur un objet', 4, objet=0, x=20, y=170), N(4, 'Arrêter', objet=1, x=250, y=170)], {}, [TAP],
                  [(3, 'x', '=player.x'), (4.2, 'x2', '=player.x')], {'x': (-2, 2), 'x2': (-2, 2)}),
        'sauter': ([btn, dict(player, comportement=2, x=-4.0, y=-0.5), obj('sol', 'forme_carre', -4, -1.5, comportement=1, taille=1.0, echelle=[4.0, 1.0, 1.0], chaine=False)],
                   [clic(1, 2), N(2, 'Sauter', objet=1, valeur=2.0)], {}, ['gestes=0;0;0.5:0.75'],
                   [(1.5, 'bas', '=player.y'), (2.3, 'haut', '=player.y'), (4, 'retour', '=player.y')], {'bas': (-1, 0), 'haut': (0.5, 2), 'retour': (-1, 0)}),
        'afficher_score': ([btn, texte], [clic(1, 2), N(2, 'Ajouter à variable', variable='score', texte='1')], {'score': 0}, [TAP], [], {'score': (3, 3)}),
        'ramasser': ([marche, rond(piece, -1, '#FFC83D', piece), rond(piece + ' 2', 1, '#FFC83D', piece), texte],
                     [N(1, 'Quand touche un tag', 2, objet=0, texte=piece), N(2, 'Détruire', 3, objet=-1), N(3, 'Ajouter à variable', variable='score', texte='1')],
                     {'score': 0}, ['manche=1,0'], [], {'score': (2, 2)}),
        'perdre_vie': ([marche, rond(ennemi, 0, '#E5484D', ennemi)], [N(1, 'Quand touche un tag', 2, objet=0, texte=ennemi), N(2, 'Ajouter à variable', variable=vies, texte='-1')],
                       {vies: 3}, ['manche=1,0'], [], {vies: (2, 2)}),
        # essai : une vie au départ ; si le jeu recommence, « vies » est revenue à 1 (sinon elle resterait à 0)
        'recommencer': ([btn], [N(1, 'Variable changée', 2, variable=vies), N(2, 'Si variable', 3, variable=vies, choix=1, texte='0'), N(3, 'Recommencer le jeu')],
                        {vies: 1}, ['gestes=0;0.5:0.75;0;0;0;0'], [], {vies: (1, 1)}),
        'score_10': ([btn, texte], [N(1, 'Variable changée', 2, variable='score'), N(2, 'Si variable', 3, variable='score', choix=4, texte='10'), N(3, 'Petit message', texte=BRAVO[langue])],
                     {'score': 7}, [TAP, 'photo1=2.0'], [], {'score': (10, 10)}),
        'changer_scene': ([btn], [clic(1, 2), N(2, 'Aller à la scène', choix=1)], {}, [TAP], [], {'arrivee': (1, 1)}),
        'cacher_montrer': ([btn, player, btn2], [clic(1, 2), N(2, 'Cacher', objet=1), N(3, 'Au clic sur un objet', 4, objet=2, x=20, y=170), N(4, 'Montrer', objet=1, x=250, y=170)],
                           {}, ['gestes=0.5:0.75;0;0;0;0.81:0.75', 'photo1=1.6'], [(1.6, 'cache', '=player.visible'), (4.4, 'montre', '=player.visible')], {}),
        'jouer_son': ([btn], [clic(1, 2), N(2, 'Jouer un son', choix=0)], {}, [TAP], [], {}),
        'attendre': ([btn, player], [clic(1, 2), N(2, 'Attendre', 3, valeur=2.0), N(3, 'Cacher', objet=1)], {}, ['gestes=0.5:0.75', 'photo1=1.8'], [], {}),
    }


def projet(langue, objets, noeuds, variables, lectures=(), arrivee=False, moins_une=None):
    scene = lambda nom, o, n: {'nom': nom, 'mode': '2d', 'objets': o, 'variables': [], 'noeuds': n, 'cadre': {'x': 0.0, 'y': 0.0, 'hauteur': 12.0}}
    noeuds, noms = list(noeuds), dict(variables)
    i = 50
    for seconde, variable, formule in lectures:
        noeuds += [N(i, 'Au démarrage', i + 1), N(i + 1, 'Attendre', i + 2, valeur=float(seconde)), N(i + 2, 'Modifier variable', variable=variable, texte=formule)]
        noms[variable] = -99
        i += 3
    if moins_une:
        noeuds += [N(i, 'Au clic sur un objet', i + 1, objet=0), N(i + 1, 'Ajouter à variable', variable=moins_une, texte='-1')]
    if arrivee:
        noms['arrivee'] = 0
    n2 = [N(1, 'Au démarrage', 2), N(2, 'Modifier variable', variable='arrivee', texte='1')] if arrivee else []
    deux = 'Niveau 2' if langue == 'fr' else 'Level 2'
    return json.dumps({'version': 2, 'nom': 'Bases', 'mode': '2d', 'ecran': 'paysage', 'tableaux': [], 'courante': 0, 'depart': 0, 'fonctions': [],
                       'variables': [{'nom': v, 'sorte': 'virgule' if d == -99 else 'entier', 'depart': str(d), 'montree': False} for v, d in noms.items()],
                       'scenes': [scene('Niveau 1' if langue == 'fr' else 'Level 1', objets, noeuds), scene(deux, [], n2)]}, ensure_ascii=False)


def essai(nom, ecran):
    objets, noeuds, variables, mots, lectures, attendu = recettes()[nom]
    p = projet('fr', objets, noeuds, variables, lectures, nom == 'changer_scene', 'vies' if nom == 'recommencer' else 'score' if False else None)
    if nom == 'score_10':
        d = json.loads(p)
        d['scenes'][0]['noeuds'] += [N(80, 'Au clic sur un objet', 81, objet=0), N(81, 'Ajouter à variable', variable='score', texte='1')]
        p = json.dumps(d, ensure_ascii=False)
    etat, lignes, _ = robot.lancer(BIN, SORTIE, nom, ['valeurs', 'photos'] + ([] if any(m.startswith('photo1') for m in mots) else ['photo1=0.4']) + mots, lambda b: robot.ecrire(b, p), ecran=ecran)[:3]
    ligne = next((l for l in lignes if l.startswith('variables :')), 'variables :')
    vu = dict(m.split('=') for m in ligne[11:].split() if '=' in m)
    faux = [v for v, (a, b) in attendu.items() if v not in vu or not a - 0.02 <= float(vu[v]) <= b + 0.02]
    return '%-16s %s %s | %s | %s' % (nom, etat, 'FAUX : ' + str(faux) if faux else 'bon', vu, next((l for l in lignes if l.startswith('joué')), ''))


def photo(langue, nom, ecran):
    from PIL import Image
    objets, noeuds, variables, _, _, _ = recettes(langue)[nom]
    p = projet(langue, objets, [dict(n, x=n['x'] + 260, y=n['y'] + 50) for n in noeuds], variables)
    cas = 'photo_%s_%s' % (langue, nom)
    r = robot.lancer(BIN, SORTIE, cas, ['photo_noeuds', 'photos', 'fenetre=1600x900', 'gestes=0', 'langue=' + langue], lambda b: robot.ecrire(b, p), ecran=ecran)
    im = Image.open(os.path.join(SORTIE, 'cas', cas, 'noeuds.png')).convert('RGB').crop((0, 64, 1600, 900))
    fond, px = im.getpixel((1580, 820)), im.load()
    plein = [(x, y) for x in range(200, 1600, 2) for y in range(0, 836, 2) if sum(abs(a - b) for a, b in zip(px[x, y], fond)) > 40]
    xs, ys = [x for x, _ in plein], [y for _, y in plein]
    os.makedirs(os.path.join(IMAGES, langue), exist_ok=True)
    im.crop((min(xs) - 30, max(0, min(ys) - 30), max(xs) + 30, max(ys) + 30)).quantize(128, dither=0).save(os.path.join(IMAGES, langue, nom + '.png'), optimize=True)
    return '%s %s %s' % (langue, nom, r[0])


if __name__ == '__main__':
    noms = [os.environ['RECETTE']] if os.environ.get('RECETTE') else list(recettes())
    if sys.argv[1] == 'essai':
        travail = [lambda i=i, n=n: essai(n, 90 + i) for i, n in enumerate(noms)]
    else:
        travail = [lambda i=i, l=l, n=n: photo(l, n, 90 + i) for i, (l, n) in enumerate((l, n) for l in (sys.argv[2:] or LANGUES) for n in noms)]
    with ThreadPoolExecutor(4) as e:
        for r in e.map(lambda t: t(), travail):
            print(r, flush=True)
