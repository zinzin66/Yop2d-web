#!/usr/bin/env python3
"""Exemple « Essai mini-jeu » (YopNext, mode Novel) : une histoire, un mini-jeu incrusté avec « Placer une scène », puis la suite.
    python3 exemple.py <fichier.zip>  -> fabrique le projet à ouvrir dans YopNext
    python3 exemple.py essai          -> le robot de YopNext y joue (mêmes variables que photos.py)"""
import json, os, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import photos as F
from photos import N, obj, bloc, robot, R
IMG = 'Images/Pompon/'
GARDER = [IMG + f for f in ('Decors/maison.png', 'Licence.txt', 'Lina/inquiete.png', 'Lina/rit.png', 'Lina/neutre.png', 'Tom/content.png', 'Objets/ours.png')]
FICHIERS = {n: F.FICHIERS[n] for n in GARDER}


def image(nom, fichier, x, y, taille, ordre, **a):
    return obj(nom, 'perso:' + IMG + fichier, x, y, taille=taille, ordre=ordre, **a)


def projet():
    cadre = {'x': 0.0, 'y': 0.0, 'hauteur': 9.0}

    def histoire(i, nom, lina, lignes, suites, noeuds, fin):
        return {'nom': nom, 'mode': '2d', 'plan': {'id': i, 'x': 40 + 300 * (i - 1), 'y': 30, 'suites': suites}, 'variables': [], 'cadre': cadre, 'noeuds': noeuds,
                'dialogue': {'lignes': [{'qui': 'Lina', 'texte': t, 'duree': 0} for t in lignes], 'fin': fin},
                'objets': [image('Décor', 'Decors/maison.png', 0, 0, 1.0, 0), image('Lina', lina, -4, -1.1, 1.0, 1)]}
    mur = '#2B2F4A'
    mini = {'nom': 'Mini-jeu', 'mode': '2d', 'plan': {'id': 2, 'x': 340, 'y': 30, 'suites': []}, 'variables': [], 'cadre': cadre,
            'objets': [image('player', 'Tom/content.png', -3.4, -0.7, 0.17, 14, comportement=3, reglages={'commandes': 1, 'vitesse': 3.0}),
                       image('ours', 'Objets/ours.png', 4.1, -1.1, 0.33, 13, tag='ours'),
                       bloc('fond', 0, 0.2, 9.2, 5.2, '#8FD3F4', 10), bloc('sol', 0, -2.0, 9.2, 0.8, '#4C8A4A', 11, comportement=1),
                       bloc('caisse', 0.2, -1.2, 0.8, 0.8, '#B5793A', 12, comportement=1),
                       bloc('mur gauche', -4.7, 0.2, 0.2, 5.6, mur, 12, comportement=1), bloc('mur droit', 4.7, 0.2, 0.2, 5.6, mur, 12, comportement=1),
                       bloc('mur haut', 0, 2.9, 9.6, 0.2, mur, 12, comportement=1), bloc('mur bas', 0, -2.5, 9.6, 0.2, mur, 12),
                       obj('joystick', 'joystick', -6.4, -2.9, taille=1.7, teinte='#7C5CFF', ordre=20), obj('saut', 'bouton_action', 6.6, -3.0, taille=1.1, teinte='#E5484D', action=2, texte_bouton='A', ordre=20)],
            'noeuds': [N(1, 'Quand touche un tag', 2, objet=0, texte='ours', x=20), N(2, 'Aller à la scène', choix=2, x=225)]}
    debut = histoire(1, "L'histoire", 'Lina/inquiete.png', ["Oh non ! Mon ours Pompon est tombé dans le jardin.", "Tu peux aider Tom à le retrouver ? Le joystick pour marcher, le bouton A pour sauter."], [],
                     [N(1, 'Quand le dialogue est fini', 2, x=20), N(2, 'Placer une scène', choix=1, texte='0', texte2='0', x=225)], 'efface')
    fin = histoire(3, 'La suite', 'Lina/rit.png', ["Tu as retrouvé Pompon ! Merci !"], [{'vers': 1, 'quand': 'choix', 'texte': 'Rejouer'}], [], 'reste')
    return json.dumps({'version': 2, 'nom': 'Essai mini-jeu', 'mode': '2d', 'ecran': 'paysage', 'temps_reel': True, 'novel': True, 'langueNovel': 'fr', 'variables': [], 'tableaux': [], 'fonctions': [],
                       'personnagesNovel': {'narrateur': {'nom': ''}, 'liste': [{'nom': 'Lina', 'couleur': '#F2A7C3', 'image': IMG + 'Lina/neutre.png'}]},
                       'courante': 0, 'depart': 0, 'scenes': [debut, mini, fin]}, ensure_ascii=False)


def essai(t):
    nom, mots, ecran = t
    r = robot.lancer(R.BIN, R.SORTIE, nom, ['valeurs', 'photos'] + mots, lambda b: robot.ecrire(b, projet(), FICHIERS), ecran=ecran)[:2]
    return nom, r[0], [l[:150] for l in r[1] if l.startswith(('❌', 'ouvert', 'joué', 'novel'))]


if __name__ == '__main__':
    if sys.argv[1] == 'essai':
        tap, saut = F.TAP, '0.912:0.855>0.912:0.855'
        debut = ['0', tap, tap, tap]
        with ThreadPoolExecutor(3) as e:
            for r in e.map(essai, [('ex_debut', ['photo1=0.8', 'gestes=0;0'], 90), ('ex_jeu', ['photo1=4', 'gestes=' + ';'.join(debut + ['0'] * 6)], 91),
                                   ('ex_fin', ['manche=1,0', 'photo1=13', 'gestes=' + ';'.join(debut + [saut] * 8 + ['0'] * 3 + ['0.5:0.5>0.5:0.5'])], 92)]):
                print(*r)
    else:
        with zipfile.ZipFile(sys.argv[1], 'w', zipfile.ZIP_DEFLATED) as z:
            z.writestr('projet.json', projet())
            for n, o in FICHIERS.items():
                z.writestr('assets/' + n, o)
        print(sys.argv[1], os.path.getsize(sys.argv[1]) // 1024, 'Ko')
