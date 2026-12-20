#!/usr/bin/env python3
"""Fabrique le guide « Les scripts dans YopD » : yopd/guides/scripts.html (français) et yopd/guides/<langue>/scripts.html (en, pt, ru :
les 4 langues de YopD).

    python3 outils/generer_guide_scripts_yopd.py [clone de YopD]

Textes : outils/guide_scripts_yopd/<langue>.py (mêmes blocs, même ordre) ; morceaux de script et liste des ordres : codes.py.
{N:nom français} = le nom exact d'un bouton de YopD : lu dans outils/guide_scripts_yopd/noms.json, que le script refait depuis
bin/Data/Yop/langues/ quand on lui donne le clone de YopD. Un nom inconnu arrête le script.
NOUVEL ORDRE DES SCRIPTS = une ligne dans ORDRES de codes.py + son explication dans les 4 fichiers de langue.
Les pages ne sont PAS dans le sitemap et disent « noindex » : YopD n'est pas encore sorti.
"""
import html, importlib, json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(ICI, 'guide_scripts_yopd')
RACINE = os.path.dirname(ICI)
sys.path.insert(0, SOURCE)
import codes

LANGUES = ['fr', 'en', 'pt', 'ru']
NOMS_LANGUES = {'fr': 'Français', 'en': 'English', 'pt': 'Português', 'ru': 'Русский'}
GUILLEMETS = {'fr': ('« ', ' »'), 'en': ('“', '”'), 'pt': ('“', '”'), 'ru': ('«', '»')}
SITE = 'https://zinzin66.github.io/Yop2d-web/'
STYLE = '''pre { background: #10182c; color: #ffd98a; border: 1px solid #2c3a5e; border-radius: 8px; padding: 12px 14px; overflow-x: auto;
 font-size: 0.95em; line-height: 1.45; direction: ltr; text-align: left; }
pre code { background: none; border: 0; padding: 0; color: inherit; font-size: 1em; }
table.ordres { width: 100%; border-collapse: collapse; margin: 12px 0 24px; }
table.ordres th { text-align: left; padding: 6px 8px; border-bottom: 2px solid #2c3a5e; }
table.ordres td { padding: 6px 8px; border-bottom: 1px solid #2c3a5e; vertical-align: top; }
table.ordres td:first-child { white-space: nowrap; }
table.ordres tr.titre td { font-weight: bold; padding-top: 16px; border-bottom: 2px solid #2c3a5e; }
@media (max-width: 640px) { table.ordres td:first-child { white-space: normal; } }'''


def chemin(langue):
    return 'yopd/guides/scripts.html' if langue == 'fr' else 'yopd/guides/%s/scripts.html' % langue


def lire_noms(clone):
    fichier = os.path.join(SOURCE, 'noms.json')
    noms = json.load(open(fichier, encoding='utf-8')) if os.path.exists(fichier) else {}
    if clone:
        voulus = set()
        for langue in LANGUES:
            texte = open(os.path.join(SOURCE, langue + '.py'), encoding='utf-8').read()
            voulus.update(re.findall(r'\{N:([^}]+)\}', texte))
        for langue in LANGUES[1:]:
            table = json.load(open(os.path.join(clone, 'bin/Data/Yop/langues/%s.json' % langue), encoding='utf-8'))
            noms[langue] = {n: table[n] for n in sorted(voulus) if n in table}
        open(fichier, 'w', encoding='utf-8').write(json.dumps(noms, ensure_ascii=False, indent=1, sort_keys=True) + '\n')
    return noms


def forme(texte, langue, noms):
    def nom(m):
        fr = m.group(1)
        if langue == 'fr':
            return fr
        if fr not in noms.get(langue, {}):
            sys.exit('Nom de YopD inconnu en %s : « %s » (relancer avec le clone de YopD)' % (langue, fr))
        return noms[langue][fr]
    texte = html.escape(re.sub(r'\{N:([^}]+)\}', nom, texte), quote=False)
    texte = re.sub(r'`([^`]+)`', r'<code>\1</code>', texte)
    return re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', texte)


def page(langue, noms):
    t = importlib.import_module(langue)
    f = lambda texte: forme(texte, langue, noms)
    haut = '../../' if langue == 'fr' else '../../../'
    adresse = lambda l: SITE + chemin(l)
    relatif = lambda l: os.path.relpath(os.path.join(RACINE, chemin(l)), os.path.dirname(os.path.join(RACINE, chemin(langue))))
    s = ['<!DOCTYPE html>', '<html lang="%s">' % langue, '<head>', '<meta charset="UTF-8">',
         '<meta name="viewport" content="width=device-width, initial-scale=1.0">',
         '<title>%s | YopD</title>' % html.escape(t.TITRE),
         '<meta name="description" content="%s">' % html.escape(t.DESCRIPTION),
         '<meta name="robots" content="noindex">',
         '<link rel="canonical" href="%s">' % adresse(langue)]
    s += ['<link rel="alternate" hreflang="%s" href="%s">' % (l, adresse(l)) for l in LANGUES]
    s += ['<link rel="stylesheet" href="%sguides/guide.css">' % haut, '<style>', STYLE, '</style>', '</head>', '<body>', '<header>',
          '<a href="%s">%s</a>' % (haut + ('index.html' if langue == 'en' else langue + '/index.html'), t.RETOUR),
          '<h1>%s</h1>' % html.escape(t.TITRE), '<p>%s</p>' % html.escape(t.SOUS_TITRE),
          '<p class="langues">' + ' · '.join('<strong>%s</strong>' % NOMS_LANGUES[l] if l == langue else
                                             '<a href="%s" hreflang="%s">%s</a>' % (relatif(l), l, NOMS_LANGUES[l]) for l in LANGUES) + '</p>',
          '</header>', '<main>', '<p class="depuis">%s</p>' % f(t.DEPUIS)]
    for bloc in t.BLOCS:
        sorte = bloc[0]
        if sorte == 'h2':
            s.append('<h2 id="%s">%s</h2>' % (bloc[2], f(bloc[1])))
        elif sorte == 'p':
            s.append('<p>%s</p>' % f(bloc[1]))
        elif sorte in ('ol', 'ul'):
            s.append('<div class="method"><%s>' % sorte + ''.join('<li>%s</li>' % f(x) for x in bloc[1]) + '</%s></div>' % sorte)
        elif sorte == 'tip':
            s.append('<p class="tip">💡 %s</p>' % f(bloc[1]))
        elif sorte == 'att':
            s.append('<p class="attention">⚠️ %s</p>' % f(bloc[1]))
        elif sorte == 'code':
            s.append('<pre><code>%s</code></pre>' % html.escape(codes.CODES[bloc[1]], quote=False))
        elif sorte == 'ordres':
            s.append('<table class="ordres"><tr><th>%s</th><th>%s</th></tr>' % tuple(html.escape(x) for x in t.TABLE))
            for ordre, cle in codes.ORDRES:
                if ordre == 't':
                    s.append('<tr class="titre"><td colspan="2">%s</td></tr>' % f(t.ORDRES[cle]))
                else:
                    s.append('<tr><td><code>%s</code></td><td>%s</td></tr>' % (html.escape(ordre, quote=False), f(t.ORDRES[cle])))
            s.append('</table>')
        else:
            sys.exit('Bloc inconnu : %r' % (sorte,))
    s += ['</main>', '<footer>%s</footer>' % html.escape(t.PIED), '</body>', '</html>', '']
    return '\n'.join(s)


def main():
    noms = lire_noms(sys.argv[1] if len(sys.argv) > 1 else None)
    formes = None
    for langue in LANGUES:
        t = importlib.import_module(langue)
        forme_blocs = [(b[0], len(b[1]) if b[0] in ('ol', 'ul') else (b[1] if b[0] == 'code' else b[2] if b[0] == 'h2' else 0)) for b in t.BLOCS]
        if formes is None:
            formes = forme_blocs
        elif forme_blocs != formes:
            sys.exit('%s.py : les blocs ne sont pas les mêmes que dans fr.py' % langue)
        manque = [c for o, c in codes.ORDRES if c not in t.ORDRES]
        if manque:
            sys.exit('%s.py : explications manquantes : %s' % (langue, ', '.join(manque)))
        sortie = os.path.join(RACINE, chemin(langue))
        os.makedirs(os.path.dirname(sortie), exist_ok=True)
        open(sortie, 'w', encoding='utf-8').write(page(langue, noms))
        print(chemin(langue))


if __name__ == '__main__':
    main()
