#!/usr/bin/env python3
"""Fabrique l'exemple en ligne « Color » (Color Flood : remplir tout le tableau d'une seule couleur). UNIQUEMENT DES NŒUDS :
aucun script, aucune formule tapée (nœuds verts). Textes du jeu en anglais (demande de l'utilisateur, 23/12/2026).

    python3 outils_essai/color/creer_color.py [dossier de sortie]     -> color/projet.json (+ assets/) et color-<version>.zip

Comment la couleur s'étale : chaque case a ses variables (color, zone = dans la flaque, wave = numéro de la vague qui l'a atteinte).
« wave » : les cases de la vague en cours se peignent, puis « Pour chaque objet proche » donne la vague suivante à leurs voisines
(déjà dans la flaque, ou de la couleur choisie) ; on attend un instant et on recommence tant qu'une case a été atteinte.
"""
import json, os, sys, zipfile
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', 'exemples'))
from creer_exemples import Jeu, DECOR

ID, VERSION = 'color', 1
C = ['#F2555C', '#FFB92E', '#3FBF7F', '#3D9BEE', '#9460D8', '#FF93C4']
INK, GRIS = '#4A3B52', '#8D7C94'
POLICE = 'perso:Polices/Fredoka.ttf'
EGAL, MOINS_DE, AU_MOINS, DIFFERENT = 4, 3, 0, 5  # « Si variable » : les choix de comparaison
# Taille du tableau : côté d'une case (m), coups pour 3 étoiles, coups au plus
TAILLES = {6: ('Small', 1.45, 12, 16, C[2]), 8: ('Medium', 1.09, 16, 20, '#F0A51C'), 10: ('Large', 0.87, 20, 25, C[0])}


class Color(Jeu):
    def __init__(self, scene):
        super().__init__('Color', hauteur=10.8)
        self.nom_scene = scene

    # ----- Les objets : places en pixels d'un écran de 1920 x 1080 (0, 0 en haut à gauche)
    def image(self, nom, fichier, x, y, taille=0.5, ordre=0, **autres):
        return self.objet(nom, 'perso:Images/%s.png' % fichier, (x - 960) / 100, (540 - y) / 100, taille, ordre=ordre, **autres)

    def ecrit(self, nom, x, y, texte, px, couleur=INK, ordre=30, **autres):
        return self.texte(nom, (x - 960) / 100, (540 - y) / 100, texte, px / 45, couleur, police=POLICE, contour=2, ordre=ordre, **autres)

    def bouton(self, nom, x, y, l, texte, couleur, lettres='#FFFFFF', ordre=30, **autres):
        e = 0.9
        return self.objet(nom, 'ui_bouton', (x - 960) / 100, (540 - y) / 100, e, ordre=ordre, echelle=[l / 240, e, 1.0], chaine=False, texte=texte,
                          teinte=couleur, couleur_texte=lettres, couleur_cadre='#FFFFFF', cadre=4 if lettres == '#FFFFFF' else 0, arrondi=100, police=POLICE, **autres)

    # ----- Les nœuds
    def va(self, nom):
        return self.v('Valeur de variable', variable=nom)

    def met(self, variable, valeur):
        """« Modifier variable » : un nombre, ou un nœud vert"""
        c = self.n('Modifier variable', variable=variable, texte='0' if isinstance(valeur, dict) else str(valeur))
        if isinstance(valeur, dict):
            c['lien1'] = valeur['id']
        return c

    def ajoute(self, variable, valeur=1):
        c = self.n('Ajouter à variable', variable=variable, texte='0' if isinstance(valeur, dict) else str(valeur))
        if isinstance(valeur, dict):
            c['lien1'] = valeur['id']
        return c

    def si(self, variable, choix, valeur, oui=(), non=()):
        c = self.n('Si variable', variable=variable, choix=choix, texte='0' if isinstance(valeur, dict) else str(valeur))
        if isinstance(valeur, dict):
            c['lien1'] = valeur['id']
        self._sorties(c, oui, non)
        return c

    def avec(self, type, lien=None, lien2=None, oui=(), non=(), **autres):
        """Une carte dont les cases (ou le curseur) reçoivent un nœud vert"""
        c = self.n(type, **autres)
        if lien:
            c['lien1'] = lien['id']
        if lien2:
            c['lien2'] = lien2['id']
        self._sorties(c, oui, non)
        return c

    def _sorties(self, c, oui, non):
        for cle, suite in (('suite', oui), ('sinon', non)):
            if suite:
                c[cle] = self.suite(*suite)['id']

    def appelle(self, nom):
        return self.n('Appeler un événement', texte=nom)

    def son(self, nom):
        return self.n('Jouer un son', texte='perso:Sons/%s.ogg' % nom)

    def colle(self, debut, variable):
        """Le nom d'une image : « tile_ » et le numéro de la couleur"""
        return self.v('Calcul', debut, self.va(variable), choix=4)

    def rangees(self):
        """Mise en page des cartes : une suite par rangée, chaque branche en dessous, les nœuds verts sous leur carte"""
        par = {c['id']: c for c in self.noeuds}
        verts = {c[l] for c in self.noeuds for l in ('lien1', 'lien2') if c.get(l)}
        vues, bas = set(), [0]

        def pose_vert(i, x, y):
            c = par[i]
            c['x'], c['y'] = x, y
            for k, l in enumerate(('lien1', 'lien2')):
                if c.get(l):
                    y = pose_vert(c[l], x + 30, y + 130)
            return y

        def pose(i, x, y):
            plus = y
            branches = []
            while i > 0 and i not in vues:
                vues.add(i)
                c = par[i]
                c['x'], c['y'] = x, y
                fond = y
                for l in ('lien1', 'lien2'):
                    if c.get(l):
                        fond = pose_vert(c[l], x + 30, fond + 150)
                plus = max(plus, fond)
                if c['sinon'] > 0:
                    branches.append((c['sinon'], x + 260))
                x += 260
                i = c['suite']
            for b, bx in reversed(branches):
                plus = pose(b, bx, plus + 210)
            return plus
        suivies = {c[k] for c in self.noeuds for k in ('suite', 'sinon')}
        for c in self.noeuds:
            if c['id'] not in suivies and c['id'] not in verts:
                bas[0] = pose(c['id'], 20, bas[0] + 10) + 260


def titre():
    j = Color('Title')
    j.image('Paper', 'paper', 960, 540, 1.0, 0)
    lavis = j.image('Wash', 'wash', 960, 540, 1.0, 1, teinte=C[3])
    lettres = [j.image('Letter ' + l, 'letter_%d' % (k + 1), 660 + [-259, -96, 29, 154, 288][k], 215 + [0, 12, -6, 10, 0][k], 0.88, 20 + k) for k, l in enumerate('Color')]
    goutte = j.image('Drop', 'drop', 225, 640, 0.52, 20)
    j.ecrit('Goal', 660, 425, 'Paint the whole board', 44)
    j.ecrit('Goal 2', 660, 480, 'with a single color!', 44)
    j.image('Preview', 'preview', 1430, 545, 0.74, 10)
    etoiles, records, boutons = {}, {}, {}
    for k, (n, (nom, _, _, _, couleur)) in enumerate(TAILLES.items()):
        y = 600 + 128 * k
        boutons[n] = j.bouton(nom, 660, y, 480, '%s   %d x %d' % (nom, n, n), couleur)
        etoiles[n] = j.image('Best star %d' % n, 'star', 945, y, 0.24, 20)
        records[n] = j.ecrit('Best %d' % n, 1002, y, '{best%d}' % n, 44, GRIS)

    e = j.quand('Au démarrage')
    j.suite(e, j.n('Reprendre la partie'), j.n('Jouer une musique', texte='perso:Musiques/color.ogg'), j.n('Transition de l\'écran', choix=1, valeur=0.5),
            *[j.n('Flotter', objet=l, texte='0.1', texte2=str(1.3 + 0.17 * k)) for k, l in enumerate(lettres)], j.n('Flotter', objet=goutte, texte='0.14', texte2='1.7'),
            j.appelle('best'), j.appelle('colors'))
    # Le record de chaque taille : caché tant qu'on n'a pas gagné
    j.suite(j.quand('Quand on appelle', texte='best'), j.si('best6', EGAL, 0, [j.n('Cacher', objet=etoiles[6]), j.n('Cacher', objet=records[6])]))
    j.suite(j.quand('Quand on appelle', texte='best'), j.si('best8', EGAL, 0, [j.n('Cacher', objet=etoiles[8]), j.n('Cacher', objet=records[8])]))
    j.suite(j.quand('Quand on appelle', texte='best'), j.si('best10', EGAL, 0, [j.n('Cacher', objet=etoiles[10]), j.n('Cacher', objet=records[10])]))
    # Le fond change doucement de couleur
    j.suite(j.quand('Quand on appelle', texte='colors'), j.n('Attendre', valeur=4.0), j.avec('Tirer au hasard', variable='color', texte='1', texte2='6'),
            j.avec('Changer la couleur', j.v('Élément de la liste', j.va('color'), variable='colors'), objet=lavis), j.n('Fondu', objet=lavis, valeur=1.5, choix=0), j.appelle('colors'))
    for n, (nom, case, par, maxi, _) in TAILLES.items():
        j.suite(j.quand('Au clic sur un objet', objet=boutons[n]), j.son('tap'), j.appelle('shuffle'), j.met('size', n), j.met('cell', case), j.met('par', par), j.met('max', maxi),
                j.met('best', j.va('best%d' % n)), j.n('Aller à la scène en fondu', choix=1, valeur=0.5))
    # Battre les cartes : les centièmes de seconde où l'on touche le bouton donnent le nombre de tirages pour rien (0 à 396). Sans cela,
    # le premier tableau serait le même à chaque ouverture (YopNext commence toujours ses tirages au même point : SetRandomSeed(1))
    j.suite(j.quand('Quand on appelle', texte='shuffle'), j.met('luck', j.v('Temps de jeu', choix=1)),
            j.met('luck', j.v('Calcul', j.v('Calcul', j.va('luck'), j.v('Transformer un nombre', j.va('luck'), choix=1), choix=1), 400, choix=2)),
            j.avec('Répéter', j.va('luck'), oui=[j.n('Tirer au hasard', variable='number', texte='1', texte2='6')]))
    j.suite(j.quand('Bouton retour'), j.n('Quitter le jeu'))
    return j


def partie():
    j = Color('Game')
    j.image('Paper', 'paper', 960, 540, 1.0, 0)
    lavis = j.image('Wash', 'wash', 960, 540, 1.0, 1)
    j.image('Tray', 'tray', 960, 545, 0.94, 5)
    case = j.image('Tile', 'tile_1', 960, -400, 0.5, 100, tag='tile', visible=False,
                   variables=[{'nom': n, 'sorte': 'entier', 'depart': '0', 'montree': False} for n in ('color', 'zone', 'wave', 'number', 'start', 'oldcolor', 'oldzone')])
    visage = j.image('Face', 'face', 960, -400, 0.5, 900, visible=False)
    j.image('Card', 'card', 270, 222, 0.5, 10)
    j.ecrit('Moves label', 270, 134, 'Moves', 42)
    compteur = j.ecrit('Moves', 270, 226, '{moves}', 108, C[3])
    j.ecrit('Moves max', 270, 326, 'of {max}', 42, GRIS)
    j.image('Card 2', 'card_small', 270, 512, 0.5, 10)
    j.ecrit('Painted label', 270, 462, 'Painted', 40)
    # La barre : un fond pâle, la peinture (un rectangle dont la largeur suit le pourcentage), et un cadre blanc aux bords ronds devant
    j.rect('Bar back', -6.9, 0.2, 3.1, 0.4, '#E9DDE7', DECOR, ordre=20)
    barre = j.rect('Bar paint', -8.45, 0.2, 0.02, 0.4, C[3], DECOR, ordre=21)
    j.image('Bar frame', 'bar_frame', 270, 520, 0.5, 22)
    j.ecrit('Painted percent', 270, 576, '{percent} %', 40)
    annuler = j.bouton('Undo', 270, 725, 380, 'Undo', '#FFFFFF', INK)
    refaire = j.bouton('Restart', 270, 845, 380, 'Restart', '#FFFFFF', INK)
    menu = j.bouton('Menu', 270, 965, 380, 'Menu', '#FFFFFF', INK)
    pots = [j.image('Pot %d' % (k + 1), 'pot_%d' % (k + 1), 1555 + (k % 2) * 225, 270 + (k // 2) * 262, 0.54, 20, tag='pot',
                    variables=[{'nom': 'number', 'sorte': 'entier', 'depart': str(k + 1), 'montree': False}]) for k in range(6)]
    aide = j.ecrit('Hint', 1667, 985, 'Pick a color', 42)
    # Les images que les nœuds choisissent par leur nom : posées ici, cachées, pour que le jeu exporté les emporte
    for k in range(6):
        j.image('Stock', 'tile_%d' % (k + 1), 100 + 150 * k, -900, 0.5, 0, visible=False)
        j.image('Stock', 'paint_%d' % (k + 1), 100 + 150 * k, -1100, 0.5, 0, visible=False)
    j.image('Stock', 'face_happy', 1100, -900, 0.5, 0, visible=False)
    # Les panneaux de fin
    j.image('Veil', 'veil', 960, 540, 50, 1000, visible=False, tag='win, lose')
    j.image('Panel', 'panel', 960, 540, 0.5, 1010, visible=False, tag='win, lose')
    j.image('Happy drop', 'drop_happy', 960, 325, 0.52, 1020, visible=False, tag='win')
    j.image('Sad drop', 'drop_sad', 960, 335, 0.55, 1020, visible=False, tag='lose')
    j.ecrit('Win title', 960, 510, 'Well done!', 92, '#D98C0B', 1020, visible=False, tag='win')
    etoiles = [j.image('Star %d' % (k + 1), 'star_empty', 820 + 140 * k, 630 - (12 if k == 1 else 0), 0.56 if k == 1 else 0.48, 1021, visible=False, tag='win') for k in range(3)]
    j.image('Stock', 'star', 1250, -900, 0.5, 0, visible=False)
    j.ecrit('Win text', 960, 737, 'Board painted in {moves} moves', 42, INK, 1020, visible=False, tag='win')
    record = j.ecrit('New best', 960, 787, 'New best!', 38, C[0], 1020, visible=False)
    menu2 = j.bouton('Menu win', 780, 865, 320, 'Menu', '#EFE4EC', INK, 1020, visible=False, tag='win')
    encore = j.bouton('Play again', 1140, 865, 320, 'Play again', C[2], ordre=1020, visible=False, tag='win')
    j.ecrit('Lose title', 960, 530, 'Out of moves!', 84, '#6B3DAE', 1020, visible=False, tag='lose')
    j.ecrit('Lose text', 960, 630, 'You painted {percent} % of the board.', 42, INK, 1020, visible=False, tag='lose')
    j.ecrit('Lose text 2', 960, 690, 'Give it another go?', 42, GRIS, 1020, visible=False, tag='lose')
    menu3 = j.bouton('Menu lose', 780, 865, 320, 'Menu', '#EFE4EC', INK, 1020, visible=False, tag='lose')
    essayer = j.bouton('Try again', 1140, 865, 320, 'Try again', C[2], ordre=1020, visible=False, tag='lose')
    fetes = [j.objet('Party %d' % (k + 1), 'forme_rond', x, y, 0.3, ordre=1030, visible=False) for k, (x, y) in enumerate([(-6.5, -2.5), (6.5, -2.5), (0, 3.6)])]

    MOI = -1  # « L'objet concerné »
    # ----- Le tableau : une copie de la case « Tile » par place, rangée après rangée
    e = j.quand('Au démarrage')
    copie = [j.avec('Créer une copie à', j.va('px'), j.va('py'), objet=case), j.ajoute('number'), j.ajoute('px', j.va('cell')),
             j.met('@.number', j.va('number')), j.avec('Tirer au hasard', variable='@.start', texte='1', texte2='6'),
             j.avec('Changer l\'image', j.colle('tile_', '@.start'), objet=MOI),
             j.n('Changer la taille', objet=MOI, valeur=0.2), j.avec('Grandir en douceur', j.va('cell'), objet=MOI, texte2='0.3')]
    rangee = j.avec('Répéter', j.va('size'), oui=copie, non=[j.ajoute('py', j.v('Calcul', 0, j.va('cell'), choix=1)), j.n('Attendre', valeur=0.05)])
    demi = lambda: j.v('Calcul', j.va('cell'), j.v('Calcul', j.v('Calcul', j.va('size'), 1, choix=1), 2, choix=3), choix=2)
    coin = j.v('Calcul', 0, demi(), choix=1)
    j.suite(e, j.n('Transition de l\'écran', choix=1, valeur=0.5), j.met('playing', 0), j.met('busy', 1), j.met('number', 0), j.met('step', 0), j.met('percent', 0),
            j.met('total', j.v('Calcul', j.va('size'), j.va('size'), choix=2)), j.met('near', j.v('Calcul', j.va('cell'), 1.2, choix=2)),
            j.met('py', demi()),
            j.avec('Répéter', j.va('size'), oui=[j.met('px', coin), rangee], non=[j.n('Attendre', valeur=0.35), j.appelle('begin')]))
    # ----- Début d'une partie (ou « Restart ») : chaque case reprend sa couleur de départ ; la flaque part de la case 1
    j.suite(j.quand('Quand on appelle', texte='begin'), j.met('busy', 1), j.met('playing', 1), j.met('next', 0), j.met('moves', 0), j.met('canundo', 0),
            j.avec('Pour chaque objet du tag', texte='tile', oui=[
                j.met('@.color', j.va('@.start')), j.met('@.zone', 0), j.avec('Changer l\'image', j.colle('tile_', '@.color'), objet=MOI),
                j.avec('Modifier une propriété', j.v('Calcul', j.va('@.number'), 100), objet=MOI, choix=14),
                j.si('@.number', EGAL, 1, [
                    j.met('@.zone', 1), j.met('color', j.va('@.color')), j.n('Ajouter un tag', objet=MOI, texte='corner'), j.n('Changer l\'image', objet=visage, texte='face'),
                    j.avec('Placer à', j.v("Valeur d'un objet", objet=MOI, choix=0), j.v("Valeur d'un objet", objet=MOI, choix=1), objet=visage),
                    j.avec('Changer la taille', j.va('cell'), objet=visage), j.n('Montrer', objet=visage)])],
                non=[j.appelle('tint'), j.appelle('flood')]))
    # ----- Toucher un pot : sa couleur est retenue (« next »). Si la peinture coule encore, elle sera versée juste après (« check »)
    for p in pots:
        j.suite(j.quand('Au clic sur un objet', objet=p), j.si('playing', EGAL, 1, [
            j.met('next', j.va('@.number')), j.n('Changer la taille', objet=MOI, valeur=1.25), j.n('Grandir en douceur', objet=MOI, texte='1', texte2='0.35'),
            j.n('Salve de particules', objet=MOI, choix=2), j.si('busy', EGAL, 0, [j.appelle('pour')])]))
    verse = [j.met('busy', 1), j.met('canundo', 1), j.met('oldcolor', j.va('color')), j.met('color', j.va('next')), j.met('next', 0), j.ajoute('moves'), j.son('pour'),
             j.n('Changer la taille', objet=compteur, valeur=1.4), j.n('Grandir en douceur', objet=compteur, texte='1', texte2='0.3'),
             j.avec('Pour chaque objet du tag', texte='tile', oui=[j.met('@.oldcolor', j.va('@.color')), j.met('@.oldzone', j.va('@.zone'))], non=[j.appelle('tint'), j.appelle('flood')])]
    j.suite(j.quand('Quand on appelle', texte='pour'), j.si('next', EGAL, j.va('color'), [j.met('next', 0), j.son('no')], verse))
    # ----- La couleur choisie : le fond, le compteur, la barre, et le pot déjà pris devient pâle
    teinte = lambda o: j.avec('Changer la couleur', j.v('Élément de la liste', j.va('color'), variable='colors'), objet=o)
    j.suite(j.quand('Quand on appelle', texte='tint'), teinte(lavis), j.n('Fondu', objet=lavis, valeur=0.75, choix=0), teinte(compteur), teinte(barre),
            j.avec('Pour chaque objet du tag', texte='pot', oui=[j.si('@.number', EGAL, j.va('color'), [j.n('Opacité', objet=MOI, valeur=35.0)], [j.n('Opacité', objet=MOI, valeur=100.0)])]))
    # ----- La couleur se répand, vague après vague
    j.suite(j.quand('Quand on appelle', texte='flood'), j.ajoute('step'), j.met('first', j.va('step')), j.met('filled', 0),
            j.avec('Pour chaque objet du tag', texte='corner', oui=[j.met('@.wave', j.va('step'))], non=[j.appelle('wave')]))
    atteinte = lambda: [j.met('@.zone', 1), j.met('@.wave', j.v('Calcul', j.va('step'), 1)), j.met('reached', 1)]
    voisine = j.avec('Si a le tag', objet=MOI, texte='tile', oui=[
        j.si('@.wave', MOINS_DE, j.va('first'), [
            j.si('@.zone', EGAL, 1, atteinte(), [j.si('@.color', EGAL, j.va('color'), atteinte())])])])
    peinte = [j.met('@.color', j.va('color')), j.ajoute('filled'), j.avec('Changer l\'image', j.colle('paint_', 'color'), objet=MOI),
              j.avec('Modifier une propriété', j.v('Calcul', j.va('@.number'), 300), objet=MOI, choix=14),
              j.avec('Changer la taille', j.v('Calcul', j.va('cell'), 1.18, choix=2), objet=MOI), j.avec('Grandir en douceur', j.va('cell'), objet=MOI, texte2='0.22'),
              j.avec('Pour chaque objet proche', j.va('near'), objet=MOI, valeur=1.0, oui=[voisine])]
    j.suite(j.quand('Quand on appelle', texte='wave'), j.met('reached', 0),
            j.avec('Pour chaque objet du tag', texte='tile', oui=[j.si('@.wave', EGAL, j.va('step'), peinte)],
                   non=[j.ajoute('step'), j.si('reached', EGAL, 1, [j.n('Attendre', valeur=0.03), j.appelle('wave')], [j.appelle('count'), j.appelle('check')])]))
    j.suite(j.quand('Quand on appelle', texte='count'),
            j.met('percent', j.v('Transformer un nombre', j.v('Calcul', j.v('Calcul', j.va('filled'), 100, choix=2), j.va('total'), choix=3), choix=1)),
            j.met('bar', j.v('Calcul', j.va('percent'), 0.031, choix=2)), j.avec('Modifier une propriété', j.va('bar'), objet=barre, choix=2),
            j.avec('Modifier une propriété', j.v('Calcul', -8.45, j.v('Calcul', j.va('bar'), 2, choix=3)), objet=barre, choix=0))
    # ----- Fini ?
    j.suite(j.quand('Quand on appelle', texte='check'), j.met('busy', 0),
            j.si('filled', EGAL, j.va('total'), [j.appelle('win')], [j.si('moves', AU_MOINS, j.va('max'), [j.appelle('lose')], [
                j.si('next', AU_MOINS, 1, [j.appelle('pour')])])]))
    # ----- « Undo » : chaque case retrouve la couleur d'avant (un seul coup en arrière)
    remise = j.avec('Pour chaque objet du tag', texte='tile', oui=[
        j.met('@.color', j.va('@.oldcolor')), j.met('@.zone', j.va('@.oldzone')),
        j.si('@.zone', EGAL, 1, [j.ajoute('filled')], [j.avec('Changer l\'image', j.colle('tile_', '@.color'), objet=MOI),
                                                       j.avec('Modifier une propriété', j.v('Calcul', j.va('@.number'), 100), objet=MOI, choix=14)])],
        non=[j.appelle('tint'), j.appelle('count'), j.appelle('flood')])
    j.suite(j.quand('Au clic sur un objet', objet=annuler), j.si('busy', EGAL, 0, [j.si('playing', EGAL, 1, [j.si('canundo', EGAL, 1, [
        j.met('busy', 1), j.met('canundo', 0), j.son('tap'), j.ajoute('moves', -1), j.met('color', j.va('oldcolor')), j.met('filled', 0), remise], [j.son('no')])])]))
    j.suite(j.quand('Au clic sur un objet', objet=refaire), j.si('busy', EGAL, 0, [j.si('playing', EGAL, 1, [j.son('tap'), j.appelle('begin')])]))
    for m in (menu, menu2, menu3):
        j.suite(j.quand('Au clic sur un objet', objet=m), j.son('tap'), j.n('Aller à la scène en fondu', choix=0, valeur=0.5))
    j.suite(j.quand('Bouton retour'), j.n('Aller à la scène en fondu', choix=0, valeur=0.5))
    # ----- Gagné
    montre = lambda: [j.n('Montrer', objet=MOI), j.n('Fondu', objet=MOI, valeur=0.35, choix=0)]
    etoile = lambda k: [j.n('Changer l\'image', objet=etoiles[k], texte='star'), j.n('Changer la taille', objet=etoiles[k], valeur=1.8),
                        j.n('Grandir en douceur', objet=etoiles[k], texte='1', texte2='0.3'), j.son('star'), j.n('Attendre', valeur=0.35)]
    garde = [j.met('best', j.va('moves')), j.n('Montrer', objet=record), j.appelle('save')]
    troisieme = [*etoile(2)]
    deuxieme = [*etoile(1), j.si('moves', 1, j.va('par'), troisieme)]
    j.suite(j.quand('Quand on appelle', texte='win'), j.met('playing', 0), j.n('Changer l\'image', objet=visage, texte='face_happy'), j.son('win'), j.n('Tremblement', valeur=0.2),
            j.n('Attendre', valeur=0.7), j.avec('Pour chaque objet du tag', texte='win', oui=montre(), non=[
                *[j.n('Salve de particules', objet=f, choix=1) for f in fetes], j.n('Attendre', valeur=0.45), *etoile(0),
                j.appelle('best'), j.si('moves', 1, j.v('Calcul', j.va('par'), 2), deuxieme)]))
    j.suite(j.quand('Quand on appelle', texte='best'), j.si('best', EGAL, 0, [j.appelle('record')], [j.si('moves', MOINS_DE, j.va('best'), [j.appelle('record')])]))
    j.suite(j.quand('Quand on appelle', texte='record'), *garde)
    j.suite(j.quand('Quand on appelle', texte='save'), j.si('size', EGAL, 6, [j.met('best6', j.va('best')), j.n('Garder la partie')], [
        j.si('size', EGAL, 8, [j.met('best8', j.va('best')), j.n('Garder la partie')], [j.met('best10', j.va('best')), j.n('Garder la partie')])]))
    j.suite(j.quand('Au clic sur un objet', objet=encore), j.son('tap'), j.n('Aller à la scène en fondu', choix=1, valeur=0.5))
    # ----- Perdu
    j.suite(j.quand('Quand on appelle', texte='lose'), j.met('playing', 0), j.son('lose'), j.n('Attendre', valeur=0.5), j.avec('Pour chaque objet du tag', texte='lose', oui=montre()))
    j.suite(j.quand('Au clic sur un objet', objet=essayer), j.son('tap'), j.avec('Pour chaque objet du tag', texte='lose', oui=[j.n('Cacher', objet=MOI)], non=[j.appelle('begin')]))
    return j


def fabriquer(sortie):
    j = titre()
    j.suivantes = [partie()]
    for nom, depart in (('size', 10), ('cell', 0.87), ('near', 1.0), ('par', 20), ('max', 25), ('moves', 0), ('percent', 0), ('color', 1), ('oldcolor', 1), ('step', 0), ('first', 0),
                        ('reached', 0), ('filled', 0), ('total', 100), ('number', 0), ('px', 0), ('py', 0), ('bar', 0), ('luck', 0), ('busy', 0), ('playing', 0), ('canundo', 0), ('next', 0),
                        ('best', 0), ('best6', 0), ('best8', 0), ('best10', 0)):
        j.var(nom, depart, 'chiffre' if nom in ('cell', 'near', 'px', 'py', 'bar', 'luck') else 'entier')
    j.var('colors', ', '.join(C), 'liste')
    for s in (j, j.suivantes[0]):
        s.rangees()
    lire = lambda *c: open(os.path.join(ICI, *c), 'rb').read()
    f = {'Images/' + n: lire('images', n) for n in sorted(os.listdir(os.path.join(ICI, 'images')))}
    f.update({'Sons/' + n: lire('sons', n) for n in sorted(os.listdir(os.path.join(ICI, 'sons'))) if n != 'musique.ogg'})
    f.update({'Musiques/color.ogg': lire('sons', 'musique.ogg'), 'Polices/Fredoka.ttf': lire('polices', 'Fredoka.ttf')})
    projet = j.projet()
    if '--propre' in sys.argv:  # la 2e scène réécrite à la façon de YopNext (voir mise_au_propre de creer_exemples.py), AVEC ses images
        import tempfile
        sys.path.insert(0, os.path.join(ICI, '..', 'controle'))
        import robot
        with tempfile.TemporaryDirectory() as d:
            for c, o in f.items():
                os.makedirs(os.path.dirname(os.path.join(d, 'src', 'assets', c)), exist_ok=True)
                open(os.path.join(d, 'src', 'assets', c), 'wb').write(o)
            essai = dict(projet, courante=1)
            robot.lancer('/home/user/yopd-ordinateur/bin', d, 'propre', [], lambda b: robot.ecrire(b, json.dumps(essai, ensure_ascii=False), robot.assets_du_dossier(os.path.join(d, 'src'))), 71)
            scene = json.load(open(os.path.join(d, 'cas', 'propre', 'donnees', 'yop2d', 'maquette', 'projets', 'controle', 'projet.json'), encoding='utf-8'))['scenes'][1]
        assert len(scene['objets']) == len(projet['scenes'][1]['objets']) and len(scene['noeuds']) == len(projet['scenes'][1]['noeuds'])
        projet['scenes'][1] = scene
    texte = json.dumps(projet, ensure_ascii=False, indent=1)
    dossier = os.path.join(sortie, ID)
    for chemin, octets in [('projet.json', texte.encode())] + [('assets/' + c, o) for c, o in f.items()]:
        os.makedirs(os.path.dirname(os.path.join(dossier, chemin)), exist_ok=True)
        open(os.path.join(dossier, chemin), 'wb').write(octets)
    with zipfile.ZipFile(os.path.join(sortie, '%s-%d.zip' % (ID, VERSION)), 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('projet.json', texte)
        for c, o in f.items():
            z.writestr('assets/' + c, o)
    print('%s : %s objets, %s nœuds' % (ID, [len(s['objets']) for s in projet['scenes']], [len(s['noeuds']) for s in projet['scenes']]))


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    fabriquer(args[0] if args else os.path.join(ICI, '..', '..', 'exemples_en_ligne'))
