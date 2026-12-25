#!/usr/bin/env python3
"""Les 3 dessins de la fiche « L'essentiel à savoir » (sans aucun mot : les mêmes dans les 13 langues).
    python3 outils/guide_essentiel_yopd/dessins.py     (demande node + playwright)
-> yopd/guides/img/essentiel_scene.png, essentiel_objets.png, essentiel_3d.png"""
import os, subprocess, tempfile

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'yopd', 'guides', 'img')
FOND, GRIS, JAUNE, ROUGE, VERT, BLEU, BLANC = '#1A1F26', '#333d49', '#FAC775', '#ff6b6b', '#5DCAA5', '#6fb1ff', '#ECEEF0'
DEFS = '<defs>' + ''.join('<marker id="%s" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
                          '<path d="M0 0L10 5L0 10z" fill="%s"/></marker>' % (n, c) for n, c in (('r', ROUGE), ('v', VERT), ('b', BLEU), ('j', JAUNE))) + '</defs>'


def ligne(x1, y1, x2, y2, c, e=4, fin=''):
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, c, e, ' marker-end="url(#%s)"' % fin if fin else '')


def texte(x, y, t, c=BLANC, taille=22, ancre='middle'):
    return '<text x="%s" y="%s" fill="%s" font-size="%s" font-weight="700" text-anchor="%s">%s</text>' % (x, y, c, taille, ancre, t)


def point(x, y, c=ROUGE, r=9):
    return '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="#fff" stroke-width="3"/>' % (x, y, r, c)


def scene():   # le cadre jaune de 16 x 9 m, 0,0 au milieu ; 1 m = 50 points
    X, Y = lambda m: 500 + m * 50, lambda m: 290 - m * 50
    s = [ligne(X(i), Y(4.5), X(i), Y(-4.5), GRIS, 1.5) for i in range(-8, 9)] + [ligne(X(-8), Y(j), X(8), Y(j), GRIS, 1.5) for j in range(-4, 5)]
    s.append('<rect x="%s" y="%s" width="800" height="450" fill="none" stroke="%s" stroke-width="5"/>' % (X(-8), Y(4.5), JAUNE))
    s += [ligne(X(-7.6), Y(0), X(7.6), Y(0), ROUGE, 4, 'r'), ligne(X(0), Y(-4.2), X(0), Y(4.1), VERT, 4, 'v'),
          texte(X(7.3), Y(-0.75), 'X +', ROUGE, 26), texte(X(-7.3), Y(-0.75), 'X −', ROUGE, 26),
          texte(X(0.65), Y(3.6), 'Y +', VERT, 26), texte(X(0.65), Y(-4.1), 'Y −', VERT, 26),
          point(X(0), Y(0), BLANC, 10), texte(X(-0.75), Y(-0.75), '0 ; 0', BLANC, 26)]
    for x, y, cx, cy in ((-8, 4.5, 0, 14), (8, 4.5, 0, 14), (-8, -4.5, 0, -30), (8, -4.5, 0, -30)):
        s += [point(X(x), Y(y), JAUNE), texte(X(x) + cx, Y(y) - cy - (6 if cy > 0 else 0), ('%s ; %s' % (x, y)).replace('-', '−'), JAUNE, 24)]
    s += ['<rect x="%s" y="%s" width="60" height="60" rx="8" fill="%s"/>' % (X(4) - 30, Y(2) - 30, BLEU), point(X(4), Y(2)),
          texte(X(4), Y(2) - 42, '4 ; 2', BLANC, 26)]
    s += ['<circle cx="%s" cy="%s" r="30" fill="%s"/>' % (X(-5), Y(-3), BLEU), point(X(-5), Y(-3)), texte(X(-5), Y(-3) - 42, '−5 ; −3', BLANC, 26)]
    return 1000, 580, s


def objets():   # le centre d'un objet 2D, puis les angles
    s = ['<rect x="60" y="100" width="300" height="180" rx="12" fill="%s"/>' % BLEU, ligne(60, 190, 360, 190, '#ffffff66', 2), ligne(210, 100, 210, 280, '#ffffff66', 2),
         point(210, 190, ROUGE, 12), ligne(75, 315, 345, 315, JAUNE, 3, 'j'), ligne(345, 315, 75, 315, JAUNE, 3, 'j'), texte(210, 350, '300 px = 3 m', JAUNE, 26)]
    cx, cy, r = 700, 200, 105
    s += ['<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="3"/>' % (cx, cy, r, GRIS)]
    s += [ligne(cx, cy, cx + r - 8, cy, ROUGE, 5, 'r'), ligne(cx, cy, cx, cy - r + 8, VERT, 5, 'v'), ligne(cx, cy, cx - r + 8, cy, GRIS, 4), ligne(cx, cy, cx, cy + r - 8, GRIS, 4)]
    s += ['<path d="M %s %s A 60 60 0 0 0 %s %s" fill="none" stroke="%s" stroke-width="5" marker-end="url(#j)"/>' % (cx + 60, cy, cx + 12, cy - 59, JAUNE), point(cx, cy, BLANC, 9)]
    s += [texte(cx + r + 14, cy + 9, '0°', ROUGE, 28, 'start'), texte(cx, cy - r - 16, '90°', VERT, 28), texte(cx - r - 14, cy + 9, '180°', BLANC, 28, 'end'),
          texte(cx, cy + r + 34, '270° = −90°', BLANC, 28), texte(cx + 72, cy - 48, '+', JAUNE, 34)]
    return 1000, 380, s


def trois_d():   # sol en perspective : X à droite, Y en haut, Z vers le fond
    P = lambda x, y, z: (430 + x * 80 + z * 48, 380 - y * 80 - z * 40)
    def l3(a, b, c, e=1.5, fin=''):
        return ligne(*P(*a), *P(*b), c, e, fin)
    s = [l3((i, 0, -2), (i, 0, 4), GRIS) for i in range(-4, 5)] + [l3((-4, 0, k), (4, 0, k), GRIS) for k in range(-2, 5)]
    s += [l3((0, 0, 0), (0, 0, 3.6), BLEU, 6, 'b'), l3((0, 0, 0), (3.6, 0, 0), ROUGE, 6, 'r'), l3((0, 0, 0), (0, 3.4, 0), VERT, 6, 'v')]
    # un cube de 1 m posé sur le sol, son repère en bas
    a = lambda *q: ' '.join('%s,%s' % P(*x) for x in q)
    x, z = 3, 0.9
    s += ['<polygon points="%s" fill="%s"/>' % (a(*f), c) for f, c in (
        ([(x - .5, 1, z - .5), (x + .5, 1, z - .5), (x + .5, 1, z + .5), (x - .5, 1, z + .5)], '#ffe0a8'),
        ([(x + .5, 0, z - .5), (x + .5, 1, z - .5), (x + .5, 1, z + .5), (x + .5, 0, z + .5)], '#c98f3a'),
        ([(x - .5, 0, z - .5), (x + .5, 0, z - .5), (x + .5, 1, z - .5), (x - .5, 1, z - .5)], JAUNE))]
    s += [point(*P(x, 0, z), ROUGE, 9), point(*P(0, 0, 0), BLANC, 10)]
    gx, gy = P(0, 0, 0)
    s += [texte(gx - 14, gy + 38, '0 ; 0 ; 0', BLANC, 26), texte(P(3.8, 0, 0)[0] + 20, P(3.8, 0, 0)[1] + 9, 'X +', ROUGE, 30, 'start'),
          texte(P(0, 3.6, 0)[0], P(0, 3.6, 0)[1] - 6, 'Y +', VERT, 30), texte(P(0, 0, 3.8)[0] + 22, P(0, 0, 3.8)[1] - 8, 'Z +', BLEU, 30, 'start')]
    return 1000, 500, s


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as tmp:
        for nom, (l, h, s) in (('scene', scene()), ('objets', objets()), ('3d', trois_d())):
            page = os.path.join(tmp, nom + '.html')
            open(page, 'w', encoding='utf-8').write('<meta charset="utf-8"><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
                'style="background:%s;display:block" font-family="Arial,sans-serif">%s%s</svg>' % (l, h, FOND, DEFS, ''.join(s)))
            js = ("const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:%d,height:%d},deviceScaleFactor:2});"
                  "await p.goto('file://%s');await p.screenshot({path:%r});await b.close()})()" % (l, h, page, os.path.abspath(os.path.join(IMG, 'essentiel_%s.png' % nom))))
            subprocess.run(['node', '-e', js], check=True)
