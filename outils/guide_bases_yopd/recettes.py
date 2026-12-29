#!/usr/bin/env python3
"""Les recettes de la page « Les bases avec les nœuds » (YopNext) : le robot de YopNext essaie chacune, puis photographie ses nœuds dans les 13 langues.

    YOPD=<clone de YopNext> YOPD_BIN=<dossier bin de YopNext compilé par outils_essai/controle/compiler.sh> SORTIE=<dossier de travail> \
        python3 recettes.py essai            -> joue les recettes et vérifie le résultat
        python3 recettes.py photos [langue…] -> yopd/guides/img/bases/<langue>/<recette>.png
        (quelques recettes seulement : RECETTE=<nom>,<nom>)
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

BONJOUR = {'fr': 'Bonjour !', 'en': 'Hello!', 'es': '¡Hola!', 'de': 'Hallo!', 'it': 'Ciao!', 'pt': 'Olá!', 'ru': 'Привет!',
           'id': 'Halo!', 'tr': 'Merhaba!', 'zh': '你好！', 'ja': 'こんにちは！', 'ar': 'مرحبًا!', 'fa': 'سلام!'}

ZONE = {'fr': 'Zone', 'en': 'Zone', 'es': 'Zona', 'de': 'Zone', 'it': 'Zona', 'pt': 'Zona', 'ru': 'Зона', 'id': 'Zona', 'tr': 'Bölge', 'zh': '区域', 'ja': 'ゾーン', 'ar': 'منطقة', 'fa': 'ناحیه'}  # le nom que YopNext donne à une zone
REVOIR = {'fr': 'À bientôt !', 'en': 'Bye!', 'es': '¡Adiós!', 'de': 'Bis bald!', 'it': 'A presto!',
          'pt': 'Até logo!', 'ru': 'До скорого!', 'id': 'Dadah!', 'tr': 'Görüşürüz!', 'zh': '再见！', 'ja': 'またね！', 'ar': 'إلى اللقاء!', 'fa': 'به امید دیدار!'}


def obj(nom, modele, x, y, **a):
    o = dict(nom=nom, modele=modele, x=float(x), y=float(y), z=0.0, angle=0.0, taille=1.0, comportement=0)
    o.update(a)
    return o


def recettes(langue='fr'):
    """nom -> (objets, nœuds, variables {nom: départ}, mots du robot, lectures [(seconde, variable, formule)], {variable: (min, max)})"""
    fr = langue == 'fr'
    piece, vies, ennemi = ('piece', 'vies', 'ennemi') if fr else ('coin', 'lives', 'enemy')
    ballon, cle, porte, temps, nombre = ('ballon', 'cle', 'porte', 'temps', 'nombre') if fr else ('balloon', 'key', 'door', 'time', 'number')
    ami, content, plateau, roue = ('ami', 'content', 'plateforme', 'roue') if fr else ('friend', 'happy', 'platform', 'wheel')
    pomme, panier, chrono = ('pomme', 'panier', 'chrono') if fr else ('apple', 'basket', 'timer')
    mot = obj('texte' if fr else 'text', 'texte', 0, 4, texte='…')
    balle = obj('balle' if fr else 'bullet', 'forme_rond', -20, 1, teinte='#FFFFFF', taille=0.4)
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
        # essai : la première balle part vers l'ennemi ; il reste la balle modèle, cachée hors de l'écran
        'tirer': ([btn, player, balle], [clic(1, 2), N(2, 'Tirer', objet=1, objet2=2, valeur=8.0)], {}, ['gestes=0;0.5:0.75;0;0', 'photo1=1.7'], [], {}),
        'toucher_ennemi': ([balle, rond(ennemi, 3, '#E5484D', ennemi), player, btn], [N(1, 'Quand touche un tag', 2, objet=0, choix=1, texte=ennemi), N(2, 'Détruire', objet=-1)],
                           {}, ['gestes=0;0.5:0.75;0;0;0', 'photo1=2.2'], [], {}),
        'poursuivre': ([dict(player, x=4.0), rond(ennemi, -4, '#E5484D', ennemi)], [N(1, 'Au démarrage', 2), N(2, 'Poursuivre', objet=1, objet2=0, valeur=2.0)],
                       {}, ['gestes=0'], [(0.5, 'x', '=' + ennemi + '.x'), (2.5, 'x2', '=' + ennemi + '.x')], {'x': (-4, -2.5), 'x2': (-0.5, 1.5)}),
        'apparaitre': ([dict(rond(ennemi, 0, '#E5484D', ennemi), x=-20.0, comportement=2)],
                       [N(1, 'Toutes les', 2, valeur=2.0), N(2, 'Créer une copie à', objet=0, texte='0', texte2='5', lien1=3), N(3, 'Nombre au hasard', texte='-6', texte2='6', x=20, y=200)],
                       {}, ['gestes=0;0;0;0', 'photo1=2.5'], [], {}),
        'toucher_detruire': ([rond(ballon, 0, '#FFC83D', ballon), texte], [clic(1, 2), N(2, 'Détruire', 3, objet=0), N(3, 'Ajouter à variable', variable='score', texte='1')],
                             {'score': 0}, ['gestes=0.5:0.42;0.5:0.42', 'photo1=1.8'], [], {'score': (1, 1)}),
        'cle_porte': ([marche, rond(cle, -1, '#FFC83D', ''), obj(porte, 'forme_carre', 2, 1, teinte='#8A5A2B', comportement=1)],
                      [N(1, 'Quand se touchent', 2, objet=0, objet2=1), N(2, 'Détruire', 3, objet=1), N(3, 'Détruire', objet=2)], {}, ['manche=1,0', 'photo1=2.5'],
                      [(4, 'x', '=player.x')], {'x': (3, 40)}),
        # la zone est faite comme par « + Ajouter » -> Zone (une forme_carre avec la clé « zone ») ; photos du jeu et de l'éditeur : photo_zone()
        'zone': ([dict(marche, y=0.0), obj(ZONE[langue], 'forme_carre', 0, 0, teinte='#2FB7A8', taille=2.0, zone=True)],
                 [N(1, 'Quand se touchent', 2, objet=0, objet2=1), N(2, 'Petit message', texte=BONJOUR[langue]), N(3, 'Ne se touchent plus', 4, objet=0, objet2=1, x=20, y=170),
                  N(4, 'Petit message', texte=REVOIR[langue], x=250, y=170)], {}, ['manche=1,0', 'gestes=0;0;0;0', 'photo1=1.0'], [(4, 'x', '=player.x')], {'x': (4, 40), 'entre': (1, 1), 'sorti': (1, 1)}),
        'tomber': ([dict(player, comportement=2, x=0.0, y=3.0), obj('sol', 'forme_carre', -5, -3, comportement=1)], [N(1, 'Tombe dans le vide', 2, objet=0), N(2, 'Remettre au départ', objet=0)],
                   {}, ['gestes=0;0;0;0'], [(5, 'y', '=player.y')], {'y': (-12, 3.1)}),
        'camera_suit': ([marche, obj('sol', 'forme_carre', 0, -2)], [N(1, 'Au démarrage', 2), N(2, 'La caméra suit', objet=0)], {}, ['manche=1,0', 'photo1=3.5'], [], {}),
        'temps': ([obj('texte temps', 'texte', 0, 4, texte=('Temps' if fr else 'Time') + ' : {' + temps + '}')],
                  [N(1, 'Toutes les', 2, valeur=1.0), N(2, 'Si variable', 3, variable=temps, choix=2, texte='0'), N(3, 'Ajouter à variable', variable=temps, texte='-1')],
                  {temps: 2}, ['gestes=0;0;0;0;0', 'photo1=1.6'], [], {temps: (0, 0)}),
        'hasard': ([btn, obj('texte', 'texte', 0, 4, texte='{' + nombre + '}')], [clic(1, 2), N(2, 'Tirer au hasard', variable=nombre, texte='1', texte2='6')],
                   {nombre: 0}, [TAP], [], {nombre: (1, 6)}),
        'musique': ([btn], [N(1, 'Au démarrage', 2), N(2, 'Jouer une musique', texte='perso:Musiques/%s.wav' % ('jeu' if fr else 'game'))], {}, ['gestes=0'], [], {}),
        'garder_partie': ([btn, texte], [N(1, 'Variable changée', 2, variable='score'), N(2, 'Garder la partie'), N(3, 'Au démarrage', 4, x=20, y=170), N(4, 'Reprendre la partie', x=250, y=170)],
                          {'score': 0}, ['gestes=0;0.5:0.75;0.5:0.75'], [], {'score': (42, 44)}),
        # essai : pendant la pause, player n'avance plus ; btn2 le fait repartir (photo pendant la pause)
        'pause': ([btn, btn2, player], [clic(1, 2), N(2, 'Pause du jeu', choix=0), N(3, 'Au clic sur un objet', 4, objet=1, x=20, y=170), N(4, 'Pause du jeu', choix=1, x=250, y=170)],
                  {}, ['gestes=0.5:0.75;0;0;0.81:0.75;0;0', 'photo1=2.0'], [], {}),
        'dialogue': ([marche, rond(ami, 0, '#4CC38A', '')], [N(1, 'Quand se touchent', 2, objet=0, objet2=1), N(2, 'Dire', texte=ami, texte2=BONJOUR[langue])],
                     {}, ['manche=1,0', 'gestes=0;0;0;0', 'photo1=0.85'], [], {}),  # le robot ferme la phrase au bout de 0,25 s
        'changer_image': ([btn, dict(player, modele='perso:Images/hero.png', teinte='#FFFFFF')], [clic(1, 2), N(2, "Changer l'image", objet=1, texte=content)], {}, ['gestes=0;0.5:0.75', 'photo1=2.5'], [], {}),
        'grandir': ([btn, player], [clic(1, 2), N(2, 'Grandir en douceur', objet=1, texte='2', texte2='0.5')], {}, ['gestes=0;0.5:0.75', 'photo1=3'], [], {}),
        'suivre_doigt': ([player], [N(1, 'Au démarrage', 2), N(2, 'Suivre le doigt', objet=0, valeur=10.0)], {}, ['gestes=0.8:0.3;0.8:0.3;0.8:0.3', 'photo1=2.5'],
                         [(4, 'x', '=player.x')], {'x': (-3, 8)}),
        'aller_retour': ([obj(plateau, 'forme_carre', 0, 0, teinte='#8A5A2B')], [N(1, 'Au démarrage', 2), N(2, 'Aller-retour', objet=0, valeur=3.0)], {}, ['gestes=0'],
                         [(t, 'x%d' % t, '=%s.x' % plateau) for t in (1, 2, 3, 4)], {}),
        'record': ([btn, obj('texte record', 'texte', 0, 4, texte='Record : {record}')],
                   [N(1, 'Variable changée', 2, variable='score'), N(2, 'Si variable', 3, variable='record', choix=3, texte='0', lien1=4),
                    N(3, 'Modifier variable', variable='record', texte='0', lien1=4), N(4, 'Valeur de variable', variable='score', x=20, y=230)],
                   {'score': 0, 'record': 2}, [TAP], [], {'record': (3, 3)}),
        'tourner': ([rond(roue, 0, '#FFC83D', '')], [N(1, 'Au démarrage', 2), N(2, 'Tourner', objet=0, valeur=90.0)], {}, ['gestes=0'],
                    [(1, 'a', '=%s.angle' % roue), (2, 'b', '=%s.angle' % roue)], {}),
        'trembler': ([marche, rond(ennemi, 0, '#E5484D', ennemi)], [N(1, 'Quand touche un tag', 2, objet=0, texte=ennemi), N(2, 'Tremblement', 3, valeur=0.4), N(3, 'Jouer un son', choix=3)],
                     {}, ['manche=1,0'], [], {}),
        'etoiles': ([marche, rond(piece, 0, '#FFC83D', piece)], [N(1, 'Quand touche un tag', 2, objet=0, texte=piece), N(2, 'Salve de particules', 3, objet=-1, choix=4), N(3, 'Détruire', objet=-1)],
                    {}, ['manche=1,0', 'photo1=1.3'], [], {}),
        'glisser': ([btn, player], [clic(1, 2), N(2, 'Glisser vers un point', objet=1, choix=2, texte='4', texte2='1')], {}, ['gestes=0;0.5:0.75;0;0'],
                    [(4, 'x', '=player.x')], {'x': (4, 4)}),
        'toucher_ecran': ([dict(player, comportement=2, x=-4.0, y=-0.5), obj('sol', 'forme_carre', -4, -1.5, comportement=1, echelle=[4.0, 1.0, 1.0], chaine=False)],
                          [N(1, "Au toucher de l'écran", 2), N(2, 'Sauter', objet=0, valeur=2.0)], {}, ['gestes=0;0;0.7:0.3'],
                          [(1.5, 'bas', '=player.y'), (2.3, 'haut', '=player.y')], {'bas': (-1, 0), 'haut': (0.5, 2)}),
        # 4e série (25/12/2026)
        'joystick': ([player], [N(1, 'Au démarrage', 2), N(2, 'Bouger au joystick', objet=0, valeur=4.0)], {}, ['manche=1,0'], [(1, 'x', '=player.x'), (2, 'x2', '=player.x')], {}),
        'rester_ecran': ([marche], [N(1, 'Au démarrage', 2), N(2, "Garder dans l'écran", objet=0, choix=0)], {}, ['manche=1,0', 'gestes=0;0;0;0;0', 'photo1=5'], [(5, 'x', '=player.x')], {'x': (5, 11)}),
        'poser': ([obj(pomme, 'forme_rond', -4, 1, teinte='#E5484D', comportement=7, reglages={'gravite': 0.0, 'frein': 10.0}), obj(panier, 'forme_carre', 4, -1, teinte='#8A5A2B', taille=2.0)],
                  [N(1, 'Quand on lâche un objet', 2, objet=0), N(2, 'Si se touchent', 3, objet=0, objet2=1), N(3, 'Petit message', texte=BRAVO[langue])],
                  {}, ['gestes=0;0.312:0.454>0.687:0.6;0;0', 'photo1=2.2'], [(4, 'x', '=%s.x' % pomme)], {'x': (3, 5)}),
        'changer_texte': ([btn, mot], [clic(1, 2), N(2, 'Modifier le texte', objet=1, texte=BONJOUR[langue])], {}, ['gestes=0;0.5:0.75;0', 'photo1=2.5'], [], {}),
        'clignoter': ([marche, rond(ennemi, 0, '#E5484D', ennemi)], [N(1, 'Quand touche un tag', 2, objet=0, texte=ennemi), N(2, 'Clignoter', objet=0, valeur=1.0)],
                      {}, ['manche=1,0', 'photo1=1.3'], [], {}),
        'plusieurs_coups': ([rond(ennemi, 0, '#E5484D', ennemi)], [N(1, 'Au démarrage', 2), N(2, 'Donner de la vie', objet=0, texte='3'), N(3, 'Au clic sur un objet', 4, objet=0, x=20, y=170),
                            N(4, 'Enlever de la vie', objet=0, texte='1', x=250, y=170), N(5, "Quand n'a plus de vie", 6, objet=0, x=20, y=330), N(6, 'Détruire', objet=0, x=250, y=330)],
                            {}, ['gestes=0;0.5:0.417;0.5:0.417;0;0.5:0.417;0'], [(2.4, 'avant', '=count("%s")' % ennemi), (3.6, 'apres', '=count("%s")' % ennemi)], {'avant': (1, 1), 'apres': (0, 0)}),
        'barre_vie': ([marche, rond(ennemi, 0, '#E5484D', ennemi)], [N(1, 'Au démarrage', 3), N(2, 'Variable changée', 3, variable=vies, x=20, y=130), N(3, 'Barre au-dessus', objet=0, texte='0', texte2='3', lien1=4, x=300, y=10),
                      N(4, 'Valeur de variable', variable=vies, x=20, y=270)], {vies: 3}, ['manche=1,0', 'photo1=1.4'], [], {vies: (2, 2)}),
        'tir_delai': ([btn, player, balle], [clic(1, 2), N(2, 'Pas plus souvent que', 3, valeur=0.5), N(3, 'Tirer', objet=1, objet2=2, valeur=8.0)],
                      {}, ['gestes=0.5:0.75;0.5:0.75;0.5:0.75', 'photo1=1.7'], [], {}),
        'temps_fini': ([texte], [N(1, 'Au démarrage', 2), N(2, 'Compte à rebours', texte=chrono, texte2='30'), N(3, 'Fin du compte à rebours', 4, texte=chrono, x=20, y=200), N(4, 'Recommencer la scène', x=250, y=200)],
                       {}, ['gestes=0;0;0;0;0'], [], {}),
        'fondu': ([btn], [clic(1, 2), N(2, 'Aller à la scène en fondu', choix=1, valeur=0.5)], {}, ['gestes=0;0.5:0.75;0;0'], [], {'arrivee': (1, 1)}),
        'couper_son': ([btn, btn2], [clic(1, 2), N(2, 'Volume général', choix=0, valeur=0.0), N(3, 'Au clic sur un objet', 4, objet=1, x=20, y=170), N(4, 'Volume général', choix=0, valeur=100.0, x=250, y=170)],
                       {}, ['gestes=0;0.5:0.75;0;0.81:0.75;0'], [], {}),
        'quitter': ([btn], [clic(1, 2), N(2, 'Quitter le jeu')], {}, ['gestes=0;0.5:0.75;0;0'], [], {}),
        'attendre': ([btn, player], [clic(1, 2), N(2, 'Attendre', 3, valeur=2.0), N(3, 'Cacher', objet=1)], {}, ['gestes=0.5:0.75', 'photo1=1.8'], [], {}),
    }


# Les fiches « musique » et « changer d'image » : de vrais fichiers dans les Assets du projet, pour que le nœud montre un nom de fichier
FICHIERS = {'musique': {'Musiques/%s.wav' % n: robot.son_wav(30, 330) for n in ('jeu', 'game')},
            'changer_image': {'Images/hero.png': robot.png_soleil(), 'Images/content.png': robot.png_soleil(160), 'Images/happy.png': robot.png_soleil(160)}}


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
    p = projet('fr', objets, noeuds, variables, lectures, nom in ('changer_scene', 'fondu'), 'vies' if nom == 'recommencer' else 'score' if False else None)
    if nom == 'score_10':
        d = json.loads(p)
        d['scenes'][0]['noeuds'] += [N(80, 'Au clic sur un objet', 81, objet=0), N(81, 'Ajouter à variable', variable='score', texte='1')]
        p = json.dumps(d, ensure_ascii=False)
    if nom == 'pause':
        d = json.loads(p)
        d['scenes'][0]['noeuds'] += [N(80, 'Au démarrage', 81), N(81, 'Tourner', objet=2, valeur=90.0)]
        p = json.dumps(d, ensure_ascii=False)
    # Les nœuds en plus pour essayer (pas sur l'image)
    plus = {'zone': [N(80, 'Quand se touchent', 81, objet=0, objet2=1), N(81, 'Ajouter à variable', variable='entre', texte='1'),
                     N(82, 'Ne se touchent plus', 83, objet=0, objet2=1), N(83, 'Ajouter à variable', variable='sorti', texte='1')],
            'barre_vie': [N(80, 'Quand touche un tag', 81, objet=0, texte='ennemi'), N(81, 'Ajouter à variable', variable='vies', texte='-1')],
            'temps_fini': [N(80, 'Au démarrage', 81), N(81, 'Ajouter à variable', variable='tours', texte='1')]}.get(nom)
    if plus:
        d = json.loads(p)
        d['scenes'][0]['noeuds'] += plus
        if nom == 'zone':
            d['variables'] += [{'nom': v, 'sorte': 'entier', 'depart': '0', 'montree': False} for v in ('entre', 'sorti')]
        if nom == 'temps_fini':  # 2 secondes au lieu de 30 : la scène recommence au moins une fois
            d['scenes'][0]['noeuds'][1]['texte2'] = '2'
            d['variables'].append({'nom': 'tours', 'sorte': 'entier', 'depart': '0', 'montree': False})
        p = json.dumps(d, ensure_ascii=False)
    if nom == 'record':
        d = json.loads(p)
        d['scenes'][0]['noeuds'] += [N(80, 'Au clic sur un objet', 81, objet=0), N(81, 'Ajouter à variable', variable='score', texte='1')]
        p = json.dumps(d, ensure_ascii=False)
    if nom in ('garder_partie', 'toucher_ennemi'):  # le nœud qui manque à l'image pour l'essayer : le score monte ; la balle part
        d = json.loads(p)
        d['scenes'][0]['noeuds'] += [N(80, 'Au clic sur un objet', 81, objet=0 if nom == 'garder_partie' else 3),
                                     N(81, 'Ajouter à variable', variable='score', texte='1') if nom == 'garder_partie' else N(81, 'Tirer', objet=2, objet2=0, valeur=8.0)]
        p = json.dumps(d, ensure_ascii=False)
    def ecrire(b):
        robot.ecrire(b, p, FICHIERS.get(nom))
        if nom == 'garder_partie':  # une partie gardée la fois d'avant : 42 points
            for dossier in ('projets/controle', 'projets'):
                os.makedirs(os.path.join(b, dossier), exist_ok=True)
            json.dump({'score': {'s': 0, 'n': 42.0, 't': ''}}, open(os.path.join(b, 'projets/controle/projet.partie'), 'w'))
    etat, lignes, _ = robot.lancer(BIN, SORTIE, nom, ['valeurs', 'photos'] + ([] if any(m.startswith('photo1') for m in mots) else ['photo1=0.4']) + mots, ecrire, ecran=ecran)[:3]
    ligne = next((l for l in lignes if l.startswith('variables :')), 'variables :')
    vu = dict(m.split('=') for m in ligne[11:].split() if '=' in m)
    faux = [v for v, (a, b) in attendu.items() if v not in vu or not a - 0.02 <= float(vu[v]) <= b + 0.02]
    return '%-16s %s %s | %s | %s' % (nom, etat, 'FAUX : ' + str(faux) if faux else 'bon', vu, next((l for l in lignes if l.startswith('joué')), ''))


def photo(langue, nom, ecran):
    from PIL import Image
    objets, noeuds, variables, _, _, _ = recettes(langue)[nom]
    p = projet(langue, objets, [dict(n, x=n['x'] + 260, y=n['y'] + 50) for n in noeuds], variables)
    cas = 'photo_%s_%s' % (langue, nom)
    r = robot.lancer(BIN, SORTIE, cas, ['photo_noeuds', 'photos', 'fenetre=1600x900', 'gestes=0', 'langue=' + langue], lambda b: robot.ecrire(b, p, FICHIERS.get(nom)), ecran=ecran)
    im = Image.open(os.path.join(SORTIE, 'cas', cas, 'noeuds.png')).convert('RGB').crop((0, 64, 1600, 900))
    fond, px = im.getpixel((1580, 820)), im.load()
    plein = [(x, y) for x in range(200, 1600, 2) for y in range(0, 836, 2) if sum(abs(a - b) for a, b in zip(px[x, y], fond)) > 40]
    xs, ys = [x for x, _ in plein], [y for _, y in plein]
    os.makedirs(os.path.join(IMAGES, langue), exist_ok=True)
    im.crop((min(xs) - 30, max(0, min(ys) - 30), max(xs) + 30, max(ys) + 30)).quantize(128, dither=0).save(os.path.join(IMAGES, langue, nom + '.png'), optimize=True)
    return '%s %s %s' % (langue, nom, r[0])



def photo_zone(langue, ecran):
    """Fiche « zone » : l'éditeur juste après « + Ajouter » -> Zone (zone_scene.png), et le jeu quand player est dedans (zone_jeu.png)."""
    from PIL import Image, ImageDraw
    objets, noeuds, variables, mots, _, _ = recettes(langue)['zone']
    etats = []
    for image, prise, objs, plus in (('zone_scene', 'prets.png', objets[:1], ['prets=zone', 'gestes=0']), ('zone_jeu', 'jeu1.png', objets, ['photos'] + mots)):
        cas = 'photo_%s_%s' % (langue, image)
        p = projet(langue, objs, noeuds if image == 'zone_jeu' else [], variables)
        etats.append(robot.lancer(BIN, SORTIE, cas, plus + ['fenetre=1600x900', 'langue=' + langue], lambda b: robot.ecrire(b, p, None), ecran=ecran)[0])
        im = Image.open(os.path.join(SORTIE, 'cas', cas, prise)).convert('RGB')
        if image == 'zone_jeu':  # un pointillé là où est la zone (2 m sur 2 au milieu ; 1 m = 70 points), puis seulement le milieu de l'écran
            d = ImageDraw.Draw(im)
            for k in range(0, 140, 20):
                for trait in ((730 + k, 410, 740 + k, 410), (730 + k, 550, 740 + k, 550), (730, 410 + k, 730, 420 + k), (870, 410 + k, 870, 420 + k)):
                    d.line(trait, fill='#2FB7A8', width=3)
            im = im.crop((400, 290, 1200, 790))
        im.quantize(128, dither=0).save(os.path.join(IMAGES, langue, image + '.png'), optimize=True)
    return '%s zone_scene, zone_jeu %s' % (langue, etats)


if __name__ == '__main__':
    noms = os.environ['RECETTE'].split(',') if os.environ.get('RECETTE') else list(recettes())
    if sys.argv[1] == 'essai':
        travail = [lambda i=i, n=n: essai(n, 90 + i) for i, n in enumerate(noms)]
    else:
        travail = [lambda i=i, l=l, n=n: photo(l, n, 90 + i) for i, (l, n) in enumerate((l, n) for l in (sys.argv[2:] or LANGUES) for n in noms)]
        if 'zone' in noms:
            travail += [lambda i=i, l=l: photo_zone(l, 90 + i) for i, l in enumerate(sys.argv[2:] or LANGUES, len(travail))]
    with ThreadPoolExecutor(4) as e:
        for r in e.map(lambda t: t(), travail):
            print(r, flush=True)
