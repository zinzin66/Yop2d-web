#!/usr/bin/env python3
"""Fabrique le MODULE « Particules » de YopNext : 48 images de particules DESSINÉES ICI (blanches sur fond transparent, 128 x 128, pour être
teintées par l'outil « Particules » de YopNext), en 4 thèmes. Rien ne vient d'ailleurs : elles sont offertes en CC0.

Écrit : yopd/modules/particules-<empreinte>.zip (index.json, Licence.txt, Images/Packs/particules/<Thème>/<nom>.png)
        yopd/module_particules.png (la vignette de l'onglet « Modules », 640 x 360)
Puis lancer : python3 outils/generer_modules_yopd.py   (il ajoute le module à yopd/modules.json ; ses textes en 13 langues y sont).

Ajouter une image : une fonction de dessin + une ligne dans THEMES, relancer les deux scripts (nouvelle empreinte = « Mettre à jour » dans YopNext).
"""
import glob, hashlib, io, json, math, os, zipfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

RACINE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
T, G = 128, 4          # taille finale, et dessin 4 fois plus grand (bords lisses)
C = T * G // 2         # le centre du grand dessin


def toile():
    im = Image.new('L', (T * G, T * G), 0)
    return im, ImageDraw.Draw(im)


def finir(im, flou=0.0):
    """Du grand dessin en gris à l'image finale : blanche, le gris devient la transparence."""
    if flou:
        im = im.filter(ImageFilter.GaussianBlur(flou * G))
    a = im.resize((T, T), Image.LANCZOS)
    return Image.merge('RGBA', (Image.new('L', (T, T), 255),) * 3 + (a,))


def depuis(alpha):
    """D'un tableau 128 x 128 de 0 à 1."""
    a = Image.fromarray((np.clip(alpha, 0, 1) * 255).astype('uint8'), 'L')
    return Image.merge('RGBA', (Image.new('L', (T, T), 255),) * 3 + (a,))


def grille():
    y, x = np.mgrid[0:T, 0:T]
    x = (x + 0.5 - T / 2) / (T / 2)
    y = (y + 0.5 - T / 2) / (T / 2)
    return x, y, np.hypot(x, y), np.arctan2(y, x)


def pts(liste, r=1.0):
    return [(C + x * C * r, C + y * C * r) for x, y in liste]


def polygone(n, r=0.8, tourne=-90):
    return [(r * math.cos(math.radians(tourne + 360 * k / n)), r * math.sin(math.radians(tourne + 360 * k / n))) for k in range(n)]


def etoile(n, r1=0.9, r2=0.38, tourne=-90):
    p = []
    for k in range(n * 2):
        r = r1 if k % 2 == 0 else r2
        a = math.radians(tourne + 180 * k / n)
        p.append((r * math.cos(a), r * math.sin(a)))
    return p


def forme(points, flou=0.0, trait=0):
    im, d = toile()
    if trait:
        d.line(pts(points) + [pts(points)[0]], fill=255, width=trait * G, joint='curve')
    else:
        d.polygon(pts(points), fill=255)
    return finir(im, flou)


# ---------- Nature
def feuille(large=0.42):
    p = []
    for k in range(41):
        t = k / 40
        p.append((large * math.sin(math.pi * t) * (1 - 0.35 * t), -0.85 + 1.7 * t))
    p += [(-x, y) for x, y in reversed(p)]
    im, d = toile()
    d.polygon(pts(p), fill=255)
    d.line(pts([(0, -0.8), (0, 0.95)]), fill=90, width=3 * G)   # la nervure (plus transparente)
    for t in (-0.4, -0.1, 0.2):
        d.line(pts([(0, t + 0.15), (large * 0.6, t - 0.05)]), fill=120, width=2 * G)
        d.line(pts([(0, t + 0.15), (-large * 0.6, t - 0.05)]), fill=120, width=2 * G)
    return finir(im).rotate(-28, Image.BICUBIC)


def petale():
    p = [(0.5 * math.sin(math.pi * k / 40) ** 0.8 * (1 if k < 41 else -1), -0.85 + 1.7 * (k / 40)) for k in range(41)]
    p += [(-x, y) for x, y in reversed(p)]
    x, y, r, a = grille()
    im, d = toile()
    d.polygon(pts(p), fill=255)
    base = np.asarray(finir(im).split()[3]) / 255.0
    return depuis(base * (0.55 + 0.45 * np.clip(0.9 - y, 0, 1))).rotate(20, Image.BICUBIC)


def plume():
    im, d = toile()
    for k in range(60):
        t = k / 59
        l = 0.36 * math.sin(math.pi * t) ** 0.6
        y = -0.8 + 1.5 * t
        d.line(pts([(0, y + 0.1), (l, y - 0.06)]), fill=235, width=5 * G)
        d.line(pts([(0, y + 0.1), (-l, y - 0.06)]), fill=235, width=5 * G)
    d.line(pts([(0, -0.85), (0, 0.95)]), fill=255, width=3 * G)
    return finir(im, 0.4).rotate(-35, Image.BICUBIC)


def flocon(sorte):
    im, d = toile()
    for k in range(6):
        a = math.radians(60 * k)
        u, v = math.cos(a), math.sin(a)
        d.line(pts([(0, 0), (0.88 * u, 0.88 * v)]), fill=255, width=(6 if sorte != 2 else 4) * G)
        for pos, lg in ((0.5, 0.26), (0.72, 0.16)) if sorte != 3 else ((0.6, 0.3),):
            for cote in (1, -1):
                b = a + cote * math.radians(55)
                d.line(pts([(pos * u, pos * v), (pos * u + lg * math.cos(b), pos * v + lg * math.sin(b))]), fill=255, width=(5 if sorte != 2 else 3) * G)
    if sorte == 3:
        d.polygon(pts(polygone(6, 0.24, 0)), fill=255)
    return finir(im, 0.3)


def goutte():
    p = [(0.46 * math.sin(math.pi * t) ** 1.0 * (0.25 + 0.75 * t), -0.9 + 1.55 * t) for t in [k / 40 for k in range(41)]]
    p = [(x, y) for x, y in p]
    im, d = toile()
    d.polygon(pts(p + [(-x, y) for x, y in reversed(p)]), fill=255)
    d.ellipse([C - 0.5 * C, C + 0.05 * C, C + 0.5 * C, C + 0.9 * C], fill=255)
    return finir(im)


def eclaboussure():
    im, d = toile()
    d.ellipse([C - 0.3 * C, C - 0.3 * C, C + 0.3 * C, C + 0.3 * C], fill=255)
    hasard = np.random.RandomState(7)
    for k in range(9):
        a = math.radians(40 * k + hasard.uniform(-10, 10))
        l = hasard.uniform(0.5, 0.9)
        d.line(pts([(0, 0), (l * math.cos(a), l * math.sin(a))]), fill=255, width=int(hasard.uniform(5, 10)) * G)
        r = hasard.uniform(0.06, 0.12) * C
        x, y = C + l * C * math.cos(a), C + l * C * math.sin(a)
        d.ellipse([x - r, y - r, x + r, y + r], fill=255)
    return finir(im, 0.5)


def brin():
    im, d = toile()
    for dx, h, penche in ((-0.3, 0.9, -0.25), (0.0, 1.5, 0.1), (0.3, 1.1, 0.35)):
        p = [(dx + penche * t * t - 0.07 * (1 - t), 0.9 - h * t) for t in [k / 20 for k in range(21)]]
        q = [(dx + penche * t * t + 0.07 * (1 - t), 0.9 - h * t) for t in [k / 20 for k in range(21)]]
        d.polygon(pts(p + list(reversed(q))), fill=255)
    return finir(im)


def trefle():
    im, d = toile()
    for a in (-90, 30, 150):
        x, y = C + 0.36 * C * math.cos(math.radians(a)), C - 0.1 * C + 0.36 * C * math.sin(math.radians(a))
        d.ellipse([x - 0.33 * C, y - 0.33 * C, x + 0.33 * C, y + 0.33 * C], fill=255)
    d.line(pts([(0, 0), (0.12, 0.9)]), fill=255, width=6 * G)
    return finir(im)


def nuage(graine=3, doux=6.0):
    """Une bouffée : des ronds flous qui se chevauchent."""
    hasard = np.random.RandomState(graine)
    im, d = toile()
    for k in range(9):
        x, y, r = C + hasard.uniform(-0.38, 0.38) * C, C + hasard.uniform(-0.3, 0.3) * C, hasard.uniform(0.22, 0.4) * C
        d.ellipse([x - r, y - r, x + r, y + r], fill=int(hasard.uniform(150, 255)))
    return finir(im, doux)


# ---------- Lumière
def lueur(puissance=2.0):
    x, y, r, a = grille()
    return depuis(np.clip(1 - r, 0, 1) ** puissance)


def halo():
    x, y, r, a = grille()
    return depuis(np.exp(-((r - 0.62) / 0.12) ** 2) + 0.25 * np.clip(1 - r / 0.62, 0, 1) ** 2)


def eclat(branches=4, fin=0.035):
    """Une étoile de lumière : des rayons très fins qui s'éteignent vers le bout, et un cœur brillant."""
    x, y, r, a = grille()
    total = np.clip(1 - r / 0.35, 0, 1) ** 2
    for k in range(branches):
        t = math.pi * k / branches
        loin = np.abs(x * math.cos(t) + y * math.sin(t))
        cote = np.abs(-x * math.sin(t) + y * math.cos(t))
        total = np.maximum(total, np.exp(-(cote / fin) ** 2) * np.clip(1 - loin / 0.97, 0, 1) ** 1.3)
    return depuis(total)


def rayon():
    x, y, r, a = grille()
    return depuis(np.exp(-(x / 0.09) ** 2) * np.clip(1 - np.abs(y) / 0.95, 0, 1) ** 0.8)


def scintillement():
    x, y, r, a = grille()
    total = np.zeros_like(r)
    for cx, cy, g in ((-0.35, -0.3, 0.55), (0.4, -0.05, 0.4), (-0.05, 0.45, 0.3), (0.25, -0.55, 0.22), (-0.5, 0.3, 0.2)):
        u, v = (x - cx) / g, (y - cy) / g
        total = np.maximum(total, np.clip(1 - (np.abs(u) ** 0.5 + np.abs(v) ** 0.5), 0, 1) ** 0.8)
    return depuis(total * 1.3)


def eclair(graine):
    hasard = np.random.RandomState(graine)
    p = [(0.0, -0.95)]
    while p[-1][1] < 0.9:
        p.append((float(np.clip(p[-1][0] + hasard.uniform(-0.32, 0.32), -0.6, 0.6)), p[-1][1] + hasard.uniform(0.14, 0.3)))
    im, d = toile()
    d.line(pts(p), fill=255, width=7 * G, joint='curve')
    k = len(p) // 2
    d.line(pts([p[k], (p[k][0] + 0.4, p[k][1] + 0.3), (p[k][0] + 0.35, p[k][1] + 0.55)]), fill=220, width=4 * G, joint='curve')
    net = np.asarray(finir(im).split()[3]) / 255.0
    doux = np.asarray(finir(im, 5).split()[3]) / 255.0
    return depuis(net + doux * 0.8)


# ---------- Formes
def anneau(double=False):
    x, y, r, a = grille()
    v = np.exp(-((r - 0.8) / 0.045) ** 2)
    if double:
        v = np.maximum(v, np.exp(-((r - 0.5) / 0.045) ** 2))
    return depuis(v)


def lune():
    im, d = toile()
    d.ellipse([C - 0.8 * C, C - 0.8 * C, C + 0.8 * C, C + 0.8 * C], fill=255)
    d.ellipse([C - 0.35 * C, C - 0.95 * C, C + 1.15 * C, C + 0.55 * C], fill=0)
    return finir(im)


def fleche():
    return forme([(0, -0.9), (0.6, -0.15), (0.24, -0.15), (0.24, 0.85), (-0.24, 0.85), (-0.24, -0.15), (-0.6, -0.15)])


def plus(tourne=0):
    b = 0.24
    p = [(-b, -0.85), (b, -0.85), (b, -b), (0.85, -b), (0.85, b), (b, b), (b, 0.85), (-b, 0.85), (-b, b), (-0.85, b), (-0.85, -b), (-b, -b)]
    return forme(p).rotate(tourne, Image.BICUBIC)


def carre_arrondi():
    im, d = toile()
    d.rounded_rectangle([C - 0.72 * C, C - 0.72 * C, C + 0.72 * C, C + 0.72 * C], 0.22 * C, fill=255)
    return finir(im)


def spirale():
    im, d = toile()
    p = [(0.085 * t * math.cos(t), 0.085 * t * math.sin(t)) for t in [k * 0.1 for k in range(105)]]
    d.line(pts(p), fill=255, width=8 * G, joint='curve')
    return finir(im, 0.4)


# ---------- Fête
def coeur(creux=False):
    p = []
    for k in range(120):
        t = 2 * math.pi * k / 120
        p.append((16 * math.sin(t) ** 3 / 19.0, -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 19.0 - 0.05))
    return forme(p, trait=9) if creux else forme(p)


def note(double=False):
    im, d = toile()

    def tete(x, y):
        t = Image.new('L', im.size, 0)
        ImageDraw.Draw(t).ellipse([C + (x - 0.26) * C, C + (y - 0.19) * C, C + (x + 0.26) * C, C + (y + 0.19) * C], fill=255)
        return t.rotate(20, Image.BICUBIC, center=(C + x * C, C + y * C))
    if double:
        im.paste(255, mask=tete(-0.42, 0.62))
        im.paste(255, mask=tete(0.4, 0.45))
        d = ImageDraw.Draw(im)
        d.line(pts([(-0.2, 0.6), (-0.2, -0.6)]), fill=255, width=7 * G)
        d.line(pts([(0.62, 0.43), (0.62, -0.77)]), fill=255, width=7 * G)
        d.polygon(pts([(-0.235, -0.62), (0.655, -0.79), (0.655, -0.5), (-0.235, -0.33)]), fill=255)
    else:
        im.paste(255, mask=tete(-0.12, 0.6))
        d = ImageDraw.Draw(im)
        d.line(pts([(0.1, 0.58), (0.1, -0.85)]), fill=255, width=7 * G)
        d.polygon(pts([(0.1, -0.87), (0.55, -0.45), (0.5, -0.05), (0.42, -0.35), (0.1, -0.52)]), fill=255)
    return finir(im)


def ruban():
    im, d = toile()
    p = [(0.42 * math.sin(4.2 * t), -0.9 + 1.8 * t / 3.0) for t in [k * 0.05 for k in range(61)]]
    d.line(pts(p), fill=255, width=20 * G, joint='curve')
    return finir(im)


def serpentin():
    im, d = toile()
    p = [((0.15 + 0.2 * t / 12) * math.cos(t) + 0.1, -0.85 + 1.7 * t / 12.6 + 0.12 * math.sin(t)) for t in [k * 0.1 for k in range(127)]]
    d.line(pts(p), fill=255, width=9 * G, joint='curve')
    return finir(im)


def diamant():
    im, d = toile()
    d.polygon(pts([(-0.8, -0.3), (-0.45, -0.75), (0.45, -0.75), (0.8, -0.3), (0, 0.85)]), fill=255)
    for a, b in (((-0.8, -0.3), (0.8, -0.3)), ((-0.45, -0.75), (-0.28, -0.3)), ((0.45, -0.75), (0.28, -0.3)), ((-0.28, -0.3), (0, 0.85)), ((0.28, -0.3), (0, 0.85)), ((0, -0.75), (-0.28, -0.3)), ((0, -0.75), (0.28, -0.3))):
        d.line(pts([a, b]), fill=120, width=3 * G)
    return finir(im)


def piece():
    x, y, r, a = grille()
    v = (r < 0.82) * 1.0
    v = v * np.where(np.abs(r - 0.64) < 0.035, 0.5, 1.0)
    v = v * np.where((np.abs(x) < 0.09) & (np.abs(y) < 0.38), 0.5, 1.0)
    lisse = Image.fromarray((v * 255).astype('uint8'), 'L').resize((T * 2, T * 2), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.2)).resize((T, T), Image.LANCZOS)
    return Image.merge('RGBA', (Image.new('L', (T, T), 255),) * 3 + (lisse,))


def bulle():
    x, y, r, a = grille()
    v = np.exp(-((r - 0.78) / 0.05) ** 2) + 0.16 * (r < 0.78)
    v = np.maximum(v, 0.9 * np.exp(-(((x + 0.33) / 0.13) ** 2 + ((y + 0.38) / 0.2) ** 2)))
    return depuis(v)


def ballon():
    im, d = toile()
    d.ellipse([C - 0.52 * C, C - 0.9 * C, C + 0.52 * C, C + 0.3 * C], fill=255)
    d.polygon(pts([(0, 0.26), (-0.1, 0.42), (0.1, 0.42)]), fill=255)
    p = [(0.06 * math.sin(9 * t), 0.42 + 0.5 * t) for t in [k / 20 for k in range(21)]]
    d.line(pts(p), fill=200, width=3 * G, joint='curve')
    d.ellipse([C - 0.3 * C, C - 0.7 * C, C - 0.12 * C, C - 0.4 * C], fill=150)
    return finir(im)


def filante():
    x, y, r, a = grille()
    u = (x + y) / math.sqrt(2)      # le long de la traînée
    v = (x - y) / math.sqrt(2)
    queue = np.exp(-(v / (0.04 + 0.1 * np.clip(u + 0.9, 0, 2) / 1.5)) ** 2) * np.clip((u + 0.95) / 1.5, 0, 1) ** 1.5 * (u < 0.55)
    im, d = toile()
    d.polygon([(C + (0.52 + px * 0.4) * C, C + (0.52 + py * 0.4) * C) for px, py in etoile(5, 1.0, 0.42)], fill=255)
    tete = np.asarray(finir(im).split()[3]) / 255.0
    return depuis(np.maximum(queue * 0.8, tete))


def trait():
    x, y, r, a = grille()
    return depuis(np.exp(-(x / 0.07) ** 2) * np.clip((0.95 - y) / 1.9, 0, 1) ** 1.6 * (np.abs(y) < 0.95))


def sourire():
    im, d = toile()
    d.ellipse([C - 0.8 * C, C - 0.8 * C, C + 0.8 * C, C + 0.8 * C], fill=255)
    for x in (-0.3, 0.3):
        d.ellipse([C + (x - 0.1) * C, C - 0.38 * C, C + (x + 0.1) * C, C - 0.1 * C], fill=70)
    d.arc([C - 0.45 * C, C - 0.35 * C, C + 0.45 * C, C + 0.5 * C], 20, 160, fill=70, width=7 * G)
    return finir(im)


# Les 4 thèmes : (dossier, noms fr et en du thème, [(fichier, dessin)])
THEMES = [
    ('Nature', {'fr': 'Nature', 'en': 'Nature'}, [
        ('feuille', lambda: feuille()), ('feuille_ronde', lambda: feuille(0.62)), ('petale', petale), ('plume', plume),
        ('flocon_1', lambda: flocon(1)), ('flocon_2', lambda: flocon(2)), ('flocon_3', lambda: flocon(3)), ('goutte', goutte),
        ('eclaboussure', eclaboussure), ('herbe', brin), ('trefle', trefle), ('nuage', lambda: nuage(3))]),
    ('Lumiere', {'fr': 'Lumière', 'en': 'Light'}, [
        ('etoile_4', lambda: forme(etoile(4, 0.92, 0.28), 0.3)), ('etoile_5', lambda: forme(etoile(5), 0.3)), ('etoile_6', lambda: forme(etoile(6, 0.9, 0.5), 0.3)),
        ('etoile_8', lambda: forme(etoile(8, 0.9, 0.55), 0.3)), ('eclat', lambda: eclat(2)), ('eclat_double', lambda: eclat(4)), ('lueur', lueur),
        ('lueur_vive', lambda: lueur(0.8)), ('halo', halo), ('rayon', rayon), ('scintillement', scintillement), ('eclair', lambda: eclair(5))]),
    ('Formes', {'fr': 'Formes', 'en': 'Shapes'}, [
        ('triangle', lambda: forme(polygone(3, 0.9))), ('losange', lambda: forme([(0, -0.9), (0.6, 0), (0, 0.9), (-0.6, 0)])), ('pentagone', lambda: forme(polygone(5, 0.85))),
        ('hexagone', lambda: forme(polygone(6, 0.85, 0))), ('carre_arrondi', carre_arrondi), ('anneau_fin', anneau), ('anneau_double', lambda: anneau(True)),
        ('lune', lune), ('fleche', fleche), ('plus', plus), ('croix', lambda: plus(45)), ('spirale', spirale)]),
    ('Fete', {'fr': 'Fête', 'en': 'Party'}, [
        ('coeur', coeur), ('coeur_creux', lambda: coeur(True)), ('note', note), ('note_double', lambda: note(True)), ('ruban', ruban), ('serpentin', serpentin),
        ('diamant', diamant), ('piece', piece), ('bulle', bulle), ('ballon', ballon), ('etoile_filante', filante), ('sourire', sourire)]),
]
EN_PLUS = [('Nature', 'fumee', lambda: nuage(11, 9.0)), ('Lumiere', 'trainee', trait)]  # (rangées à la fin de leur thème)

LICENCE = """Module « Particules » de YopNext : images de particules dessinées pour YopNext.
Licence : Creative Commons Zero (CC0, domaine public) - https://creativecommons.org/publicdomain/zero/1.0/
Vous pouvez les utiliser dans vos jeux, même vendus, sans rien demander ni citer personne.

YopNext "Particles" module: particle images drawn for YopNext.
License: Creative Commons Zero (CC0, public domain). Use them in your games, even sold ones, with no credit needed.
"""


def png(image):
    s = io.BytesIO()
    image.save(s, 'PNG', optimize=True)
    return s.getvalue()


def fabriquer():
    fichiers, themes, toutes = {}, [], []
    for dossier, noms, images in THEMES:
        images = images + [(n, f) for d, n, f in EN_PLUS if d == dossier]
        elements = []
        for nom, dessin in images:
            image = dessin()
            assert image.size == (T, T) and image.mode == 'RGBA', nom
            chemin = 'Images/Packs/particules/%s/%s.png' % (dossier, nom)
            fichiers[chemin] = png(image)
            elements.append({'t': 'img', 'c': chemin, 'n': nom})
            toutes.append(image)
        themes.append({'id': 'particules/' + dossier, 'nom': noms, 'type': 'image', 'e': elements})
    index = {'format': 1, 'id': 'particules', 'nom': {'fr': 'Particules', 'en': 'Particles'}, 'licence': 'Images/Packs/particules/Licence.txt', 'themes': themes}
    fichiers['index.json'] = json.dumps(index, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    fichiers['Images/Packs/particules/Licence.txt'] = LICENCE.encode('utf-8')
    # Un zip toujours pareil pour les mêmes images (dates fixes) : son empreinte ne change que si une image change
    s = io.BytesIO()
    with zipfile.ZipFile(s, 'w', zipfile.ZIP_DEFLATED) as z:
        for nom in sorted(fichiers):
            z.writestr(zipfile.ZipInfo(nom, (2026, 12, 23, 0, 0, 0)), fichiers[nom], zipfile.ZIP_DEFLATED)
    octets = s.getvalue()
    dossier = os.path.join(RACINE, 'yopd', 'modules')
    os.makedirs(dossier, exist_ok=True)
    for ancien in glob.glob(os.path.join(dossier, 'particules-*.zip')):
        os.remove(ancien)
    nom = 'particules-%s.zip' % hashlib.sha256(octets).hexdigest()[:8]
    open(os.path.join(dossier, nom), 'wb').write(octets)
    # La vignette de l'onglet « Modules » : 8 images teintées sur fond sombre
    vignette = Image.new('RGBA', (640, 360), (22, 26, 32, 255))
    choix = ['flocon_1', 'feuille', 'eclat_double', 'etoile_5', 'coeur', 'bulle', 'note_double', 'etoile_filante']
    teintes = [(190, 230, 255), (120, 220, 110), (255, 240, 170), (255, 205, 70), (255, 95, 130), (130, 215, 255), (200, 150, 255), (255, 170, 80)]
    par_nom = {e['n']: Image.open(io.BytesIO(fichiers[e['c']])) for t in themes for e in t['e']}
    for i, n in enumerate(choix):
        v = par_nom[n].resize((136, 136), Image.LANCZOS)
        couleur = Image.new('RGBA', v.size, teintes[i] + (255,))
        couleur.putalpha(v.split()[3])
        vignette.alpha_composite(couleur, (80 + (i % 4) * 160 - 68, 95 + (i // 4) * 170 - 68))
    s = io.BytesIO()
    vignette.convert('RGB').quantize(128).save(s, 'PNG', optimize=True)
    open(os.path.join(RACINE, 'yopd', 'module_particules.png'), 'wb').write(s.getvalue())
    print('%s : %d images, %d Ko' % (nom, len(toutes), len(octets) // 1024))
    return toutes


if __name__ == '__main__':
    fabriquer()
