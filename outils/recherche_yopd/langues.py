"""Les 11 autres langues de la page « Je veux faire… » : langues/<langue>.txt (fr et en sont dans textes.py et idees.py).

[textes] clé = texte    [vides] petits mots ignorés    [themes] clé = nom    [idees] identifiant | titre | mots proches
Une idée, un thème ou un texte qui manque arrête le générateur."""
import os, re, sys

DOSSIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'langues')


def lire(langue):
    r, partie = {'textes': {}, 'vides': '', 'themes': {}, 'idees': {}}, None
    for num, ligne in enumerate(open(os.path.join(DOSSIER, langue + '.txt'), encoding='utf-8'), 1):
        ligne = ligne.strip()
        if not ligne or ligne.startswith('#'):
            continue
        if ligne[0] == '[' and ligne[1:-1] in r:
            partie = ligne[1:-1]
        elif partie == 'vides':
            r['vides'] += ligne + ' '
        elif partie == 'idees' and ligne.count('|') == 2:
            cle, titre, mots = (x.strip() for x in ligne.split('|'))
            r['idees'][cle] = (titre, mots)
        elif partie in ('textes', 'themes') and ' = ' in ligne:
            cle, texte = ligne.split(' = ', 1)
            r[partie][cle.strip()] = texte.strip()
        else:
            sys.exit('langues/%s.txt, ligne %d : pas compris' % (langue, num))
    return r


def controler(langue, r, textes_en, themes, idees):
    fautes = []
    for quoi, voulu, vu in (('textes', set(textes_en), set(r['textes'])), ('themes', set(themes), set(r['themes'])), ('idees', set(idees), set(r['idees']))):
        if voulu != vu:
            fautes.append('%s : manque %s, en trop %s' % (quoi, sorted(voulu - vu), sorted(vu - voulu)))
    for k, v in r['textes'].items():
        rep = lambda x: sorted(re.findall(r'\{[^}]*\}', x))
        if k in textes_en and rep(v) != rep(textes_en[k]):
            fautes.append('textes %s : repères %s au lieu de %s' % (k, rep(v), rep(textes_en[k])))
    fautes += ['idée %s : titre ou mots vides' % k for k, (t, m) in r['idees'].items() if not t or not m]
    if not r['vides']:
        fautes.append('[vides] est vide')
    return fautes


def completer(langues, TEXTES, MOTS_VIDES, THEMES, IDEES):
    for l in langues:
        if l in TEXTES:
            continue
        r = lire(l)
        fautes = controler(l, r, TEXTES['en'], [t[0] for t in THEMES], [i['id'] for i in IDEES])
        if fautes:
            sys.exit('langues/%s.txt :\n  ' % l + '\n  '.join(fautes))
        TEXTES[l], MOTS_VIDES[l] = r['textes'], r['vides']
        for cle, _, noms in THEMES:
            noms[l] = r['themes'][cle]
        for i in IDEES:
            i['textes'][l] = r['idees'][i['id']]


if __name__ == '__main__':   # python3 outils/recherche_yopd/langues.py <langue> : contrôle un fichier
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from recherche_yopd.idees import IDEES, THEMES
    from recherche_yopd.textes import TEXTES
    for l in sys.argv[1:]:
        print(l, ':', '\n  '.join(controler(l, lire(l), TEXTES['en'], [t[0] for t in THEMES], [i['id'] for i in IDEES])) or 'OK')
