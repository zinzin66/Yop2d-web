#!/usr/bin/env python3
"""Fabrique la page « Je veux faire… » de YopNext : yopd/recherche.html (français), yopd/<langue>/recherche.html.

    python3 outils/generer_recherche_yopd.py [clone de YopNext]        (lancé aussi par generer_yopd.py)

On tape ce qu'on veut faire ; la page montre les tutoriels, les exemples en ligne et les nœuds. Tout se passe dans la page (pas de serveur).
- Les EXEMPLES sont trouvés tout seuls : le script ouvre chaque zip de yopd/projets.json et regarde ses nœuds, objets et comportements.
  NOUVEAU PROJET EN LIGNE = relancer ce script.
- Les idées et leurs mots proches : outils/recherche_yopd/idees.py. Les textes de la page : textes.py. Le moteur de recherche : recherche.js.
- Les RÉGLAGES (Inspecteur, Comportement, Écran du jeu ; fr et en) : recherche_yopd/reglages.py, contrôlés avec le code de YopNext par generer_reglages_yopd.py.
- noms.json : les noms exacts des nœuds dans chaque langue, refaits quand on donne le clone de YopNext (à faire quand YopNext a de nouveaux nœuds).
"""
import html, json, math, os, re, sys, zipfile

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import generer_yopd as gen
from recherche_yopd.idees import IDEES, THEMES
from recherche_yopd.textes import TEXTES, MOTS_VIDES
from recherche_yopd.langues import completer
from recherche_yopd.reglages import LIEUX, REGLAGES, TEXTES_REGLAGES
from accueil_yopd import DISCORD

LANGUES_RECHERCHE = gen.LANGUES_RECHERCHE
completer(LANGUES_RECHERCHE, TEXTES, MOTS_VIDES, THEMES, IDEES)   # les textes de recherche_yopd/langues/
NOMS = os.path.join(ICI, 'recherche_yopd', 'noms.json')
MAX_EXEMPLES = 6
INFO_REGLAGES = json.load(open(os.path.join(ICI, 'recherche_yopd', 'reglages.json'), encoding='utf-8'))
NOMS_REGLAGES = INFO_REGLAGES['noms']
COMPS = {'2d1': "Solide (ne bouge pas)", '2d2': "Tombe (gravité)", '2d3': "Personnage de plateforme", '2d4': "Personnage vu de dessus", '2d5': "Patrouille",
         '2d6': "Plateforme mobile", '2d7': "Glissé au doigt", '3d1': "Solide (ne bouge pas)", '3d2': "Tombe (gravité)",
         '3d3': "Personnage (joystick, saut)", '3d5': "Patrouille", '3d6': "Plateforme mobile", '3d7': "Glissé au doigt", '3d8': "Voiture"}
OBJETS = {'joystick': "Joystick", 'bouton_action': "Bouton d'action", 'ui_compteur': "Compteur", 'ui_bouton': "Bouton avec texte", 'ui_onglets': "Onglets", 'ui_panneau': "Panneau", 'ui_curseur': "Curseur",
          'ui_case': "Case à cocher", 'ui_interrupteur': "Interrupteur", 'ui_liste': "Liste de choix", 'ui_choix': "Choix unique",
          'ui_nombre': "Nombre − / +", 'ui_etoiles': "Étoiles", 'ui_jauge': "Jauge ronde", 'barre_progression': "Barre de progression",
          'ui_champ': "Champ de texte", 'ui_inventaire': "Grille d'inventaire", 'particules2d': "Particules", 'forme_particules': "Particules",
          'video': "Vidéo", 'portrait': "Portrait", 'forme_lampe': "Lampe", 'forme_torche': "Torche", 'forme_projecteur': "Projecteur",
          'prefab': "Prefab (une scène posée ici)"}
MOTS_YOPD = ['Exemples', 'Comportement', '+ Ajouter', 'Outils']


def lire_noms(clone):
    """{"noeuds": [noms français], "en": {français: anglais}...}"""
    if not clone:
        return json.load(open(NOMS, encoding='utf-8'))
    code = open(os.path.join(clone, 'Source/Samples/58_Yop2DMaquette/Yop2DMaquette.cpp'), encoding='utf-8').read()
    debut = code.index('static const InfoNoeud NOEUDS[')
    noeuds = re.findall(r'^    \{"([^"]+)", F_\w+', code[debut:code.index('\n};', debut)], re.M)
    noms = {'noeuds': sorted(set(noeuds))}
    voulus = set(noeuds) | set(COMPS.values()) | set(OBJETS.values()) | set(MOTS_YOPD) | {o for i in IDEES for o in i['outils']}
    for langue in LANGUES_RECHERCHE:
        if langue != 'fr':
            table = json.load(open(os.path.join(clone, 'bin/Data/Yop/langues/%s.json' % langue), encoding='utf-8'))
            manque = sorted(voulus - set(table))
            if manque:
                sys.exit('Noms de YopNext inconnus en %s : %s' % (langue, ', '.join(manque)))
            noms[langue] = {n: table[n] for n in sorted(voulus)}
    open(NOMS, 'w', encoding='utf-8').write(json.dumps(noms, ensure_ascii=False, indent=1, sort_keys=True) + '\n')
    return noms


def lire_projets():
    projets = json.load(open(os.path.join(gen.RACINE, 'yopd/projets.json'), encoding='utf-8'))['projets']
    for p in projets:
        with zipfile.ZipFile(os.path.join(gen.RACINE, 'yopd', p['fichier'])) as z:
            d = json.loads(z.read('projet.json'))
        noeuds, objets, comps = [], set(), set()
        for s in d['scenes'] + [f for f in d.get('fonctions', []) if isinstance(f, dict)]:
            noeuds += [n['type'] for n in s.get('noeuds', [])]
            for o in s.get('objets', []):
                objets.add(o.get('modele', ''))
                if o.get('comportement'):
                    comps.add('%s%d' % (s.get('mode', d['mode']), o['comportement']))
        p['_noeuds'], p['_objets'], p['_comps'], p['_taille'] = set(noeuds), objets, comps, len(noeuds)
    return projets


def valeur(p, noeuds, compte):
    """Un exemple est bon s'il montre un nœud rare, s'il le cite dans sa présentation, et s'il est petit (plus facile à lire)."""
    v = 0
    for n in noeuds:
        v += 1.0 / compte.get(n, 1) + (2 if '« %s »' % n in p['description']['fr'] else 0)
    if p['id'].startswith('essai_'):
        v -= 0.6   # les projets d'essai passent après les vrais petits jeux
    return v - math.log(p['_taille'] + 5) / 4


def exemples(idee, projets, compte):
    """[(numéro du projet, [quoi regarder : noms français])], les meilleurs d'abord."""
    r = []
    for num, p in enumerate(projets):
        vus = [n for n in idee['noeuds'] if n in p['_noeuds']]
        autres = [OBJETS[o] for o in idee['objets'] if o in p['_objets']] + [COMPS[c] for c in idee['comps'] if c in p['_comps']]
        force = p['id'] in idee['projets']
        if not (vus or autres or force):
            continue
        cites = [n for n in vus if '« %s »' % n in p['description']['fr']]
        regarde = list(dict.fromkeys(cites + vus + autres)) or [n for n in idee['aussi'] if n in p['_noeuds']]
        rang = -idee['projets'].index(p['id']) if force else -100
        r.append((rang, valeur(p, vus, compte) + 0.3 * len(autres), num, regarde[:3]))
    r.sort(key=lambda x: (-x[0], -x[1], x[2]))
    return [[num, regarde] for _, _, num, regarde in r[:MAX_EXEMPLES]]


def donnees(langue, noms, projets, ici):
    connus = set(noms['noeuds'])
    compte = {n: sum(n in p['_noeuds'] for p in projets) for n in connus}
    ids = {p['id'] for p in projets}
    N = lambda n: n if langue == 'fr' else noms[langue][n]
    liste = sorted(connus, key=lambda n: (N(n), n))
    rang = {n: i for i, n in enumerate(liste)}
    guides = {}
    for guide, t in gen.textes_guides(langue):
        dossier = dict(gen.GUIDES)[guide]
        noms_g = gen.lire_noms(dossier, None)
        propre = lambda x: html.unescape(re.sub('<[^>]+>', '', gen.forme(x, langue, ici, noms_g)))
        adresse = gen.relatif(ici, gen.page_guide(guide, langue))
        guides[guide] = [t.TITRE, adresse, '']
        for b in t.BLOCS:
            if b[0] == 'h2':
                guides[guide + '#' + b[2]] = [t.TITRE, adresse + '#' + b[2], re.sub(r'^\d+\.\s*', '', propre(b[1]))]
    idees = []
    for i in IDEES:
        for n in i['noeuds'] + i['aussi']:
            if n not in connus:
                sys.exit('idees.py, %s : nœud inconnu « %s »' % (i['id'], n))
        for p in i['projets']:
            if p not in ids:
                sys.exit('idees.py, %s : projet inconnu « %s »' % (i['id'], p))
        for g in i['guides']:
            if g not in guides:
                sys.exit('idees.py, %s : guide inconnu « %s »' % (i['id'], g))
        titre, mots = i['textes'][langue]
        ex = [[num, [N(x) for x in quoi]] for num, quoi in exemples(i, projets, compte)]
        idees.append(dict(id=i['id'], h=i['theme'], i=i['icone'], t=titre, m=mots, n=[rang[n] for n in i['noeuds']], a=[rang[n] for n in i['aussi']],
                          c=list(dict.fromkeys(N(COMPS[c]) for c in i['comps'] if c not in ('2d1', '3d1'))),
                          o=list(dict.fromkeys(N(OBJETS[o]) for o in i['objets'])), u=[N(o) for o in i['outils']], g=i['guides'], e=ex))
    noeuds, fiches_n = [], fiches_noeuds(langue, ici)
    for n in liste:
        qui = [num for num, p in enumerate(projets) if n in p['_noeuds']]
        qui.sort(key=lambda num: -valeur(projets[num], [n], compte))
        noeuds.append([N(n), compte[n], qui[:MAX_EXEMPLES]] + fiches_n.get(n, []))
    pr = [dict(n=p['nom'][langue], t=p['theme'][langue], d=p['description'][langue], v=gen.relatif(ici, 'yopd/' + p['vignette']), s=p['essai_min']) for p in projets]
    return dict(idees=idees, noeuds=noeuds, projets=pr, guides=guides, reglages=reglages(langue))


def fiches_noeuds(langue, ici):
    """{nom français: [explication, adresse de la fiche]} (page « Tous les nœuds » ; rien pour une langue qui ne l'a pas encore)."""
    import generer_noeuds_yopd as gn
    if langue not in gn.LANGUES_NOEUDS:
        return {}
    data = gn.charger()
    traduire, adresse = data['traduire'](langue), gen.relatif(ici, gn.page(langue))
    return {d['nom']: [re.sub(r'\{N:([^}]+)\}', lambda m: '**%s**' % traduire(m.group(1)), d['texte'][langue]), adresse + '#' + gn.ancre(d)] for d in data['noeuds']}


def reglages(langue):
    """Les fiches des réglages (rien pour une langue sans textes) : id, groupe g, titre t, chemin l, explication x, « seulement » s, départ et choix d, mots m."""
    if langue not in TEXTES_REGLAGES:
        return []
    t, info = TEXTES_REGLAGES[langue], INFO_REGLAGES
    def N(n):
        if n not in info['noms']['en']:
            sys.exit('reglages.py : « %s » inconnu ; lancer generer_reglages_yopd.py <clone de YopNext>' % n)
        return n if langue == 'fr' else info['noms'][langue][n]
    propre = lambda x: re.sub(r'\{N:([^}]+)\}', lambda m: '**%s**' % N(m.group(1)), x)
    nombre = lambda x: ('%g' % x).replace('.', ',' if langue == 'fr' else '.')
    chemins = {cle: chemin for cle, _, chemin in LIEUX}
    fiches = []
    for g in REGLAGES:
        texte, seulement, mots, *titre = g['textes'][langue]
        chemin = [N(c) for c in chemins[g['lieu']]]
        chemin[0] = '**%s** (%s)' % (chemin[0], t['projet'] if g['lieu'] == 'ecran' else t['droite'] + (', ' + t['haut'] if g['lieu'] == 'haut' else ''))
        chemin[1:] = ['**%s**' % c for c in chemin[1:]]
        if g['id'] != 'reglages-scene' and g['lieu'] != 'ecran':
            chemin.insert(0, t['choisir'])
        plus, c = [], info['compo'].get(g['id'])
        if c:
            seulement = '%s %s%s.' % (t['facons'], ', '.join('**%s**' % N(p) for p in c['pour']), (' ; ' if langue == 'fr' else '; ') + t['troisd'] if g['id'].startswith(('c-voiture_', 'c-forme_solide')) else '' if c['trois'] else (' ; ' if langue == 'fr' else '; ') + t['deuxd'])
            if c['choix']:
                plus.append('%s %s' % (t['choix'], ', '.join(N(x) for x in c['choix'])))
            plus.append('%s %s' % (t['depart'], N(c['choix'][int(c['depart'])]) if c['choix'] else t['coche' if c['depart'] else 'pas_coche'] if c['sorte'] == 1 else nombre(c['depart'])))
        elif len(g['noms']) == 1 and g['noms'][0] in info['choix'] and set(info['choix'][g['noms'][0]]) != {'Non', 'Oui'}:
            plus.append('%s %s' % (t['choix'], ', '.join(N(x) for x in info['choix'][g['noms'][0]])))
        noms = list(dict.fromkeys(N(n) for n in g['noms'] if '%1' not in n))
        fiches.append(dict(id=g['id'], g=g['lieu'], t=titre[0] if titre else ' / '.join(noms[:2]), l=chemin, x=propre(texte), s=propre(seulement or ''), d=' · '.join(plus),
                           m=' '.join([mots] + noms)))
    return fiches


STYLE = '''.boite { position: relative; max-width: 620px; margin: 1.2rem auto 0; }
#q { width: 100%; font: inherit; font-size: 1.15rem; padding-block: 0.85rem; padding-inline: 1.1rem 3.2rem; border-radius: 14px; border: 2px solid var(--teal);
 background: var(--fond-sombre); color: var(--text); }
#q::placeholder { color: var(--text-dim); } #q::-webkit-search-cancel-button { display: none; }
#q:focus-visible, button:focus-visible, a:focus-visible { outline: 3px solid var(--ambre); outline-offset: 2px; }
#x { position: absolute; inset-inline-end: 4px; top: 50%; transform: translateY(-50%); width: 48px; height: 48px; border: 0; background: none; color: var(--text-dim);
 font-size: 1.2rem; cursor: pointer; }
.puces { display: flex; flex-wrap: wrap; gap: 0.5rem; margin: 0.8rem 0; }
.puces button, .noeuds button { font: inherit; cursor: pointer; border: 1px solid var(--bordure); background: var(--card); color: var(--text); min-height: 44px;
 border-radius: 999px; padding: 0.4rem 1rem; text-align: start; }
.puces button:hover, .noeuds button:hover { border-color: var(--teal); }
.puces button.on { border-color: var(--teal); color: var(--teal); font-weight: 600; }
.idees { display: grid; gap: 0.5rem; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); }
.idees a { display: flex; align-items: center; gap: 0.7rem; min-height: 52px; padding: 0.5rem 0.9rem; background: var(--card); border: 1px solid var(--bordure);
 border-radius: 10px; color: var(--text); text-decoration: none; line-height: 1.35; }
.idees a:hover { border-color: var(--teal); }
.idees h3 { grid-column: 1 / -1; color: var(--ambre); margin: 1rem 0 0; font-size: 1.05rem; }
#res h2 { margin-top: 1.8rem; } #res h2 small { font-weight: normal; color: var(--text-dim); }
.pour { font-size: 1.25rem; font-weight: 700; margin: 0.4rem 0 0; color: white; }
.exemples { display: grid; gap: 1rem; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); }
.ex { background: var(--card); border: 1px solid var(--bordure); border-radius: 12px; overflow: hidden; display: flex; flex-direction: column; }
.ex img { width: 100%; height: auto; aspect-ratio: 16 / 9; object-fit: cover; display: block; background: var(--fond-sombre); }
.ex > div { padding: 0.7rem 0.9rem 0.9rem; line-height: 1.5; }
.ex b { color: white; font-size: 1.05rem; display: block; } .ex small { color: var(--text-dim); display: block; }
.ex p { margin: 0.45rem 0 0; font-size: 0.95rem; }
.ex details { margin-top: 0.4rem; font-size: 0.92rem; color: var(--text-dim); } .ex summary { cursor: pointer; padding: 0.35rem 0; color: var(--teal); }
.tuto { display: block; background: var(--card); border: 1px solid var(--bordure); border-radius: 10px; padding: 0.75rem 1rem; margin: 0.5rem 0; text-decoration: none; }
.tuto:hover { border-color: var(--teal); } .tuto small { display: block; color: var(--text-dim); }
.noeuds { display: flex; flex-wrap: wrap; gap: 0.5rem; } .noeuds button { border-radius: 8px; border-color: var(--teal); }
.noeuds button.aussi { border-color: var(--bordure); } .noeuds small { color: var(--text-dim); margin-inline-start: 0.4rem; }
.note { color: var(--text-dim); font-size: 0.95rem; }
.reglage { background: var(--card); border: 1px solid var(--bordure); border-inline-start: 4px solid var(--teal); border-radius: 10px; padding: 0.8rem 1rem; margin: 0.6rem 0; }
.reglage b { display: block; color: white; font-size: 1.1rem; } .reglage p { margin: 0.4rem 0 0; } .reglage .chemin { color: var(--teal); }
.reglage .bas { color: var(--text-dim); font-size: 0.95rem; }
[hidden] { display: none !important; }'''


def faire_page(langue, noms, projets):
    t = TEXTES[langue]
    ici = gen.page_recherche(langue)
    adresses = {l: gen.page_recherche(l) for l in LANGUES_RECHERCHE}
    haut = '../' if langue == 'fr' else '../../'
    d = donnees(langue, noms, projets, ici)
    N = lambda m: m.group(1) if langue == 'fr' else noms[langue][m.group(1)]
    t = {k: re.sub(r'\{N:([^}]+)\}', N, v) for k, v in t.items()}
    s = gen.debut(langue, ici, '%s | YopNext' % t['titre'], t['description'], adresses, haut, 'recherche')
    s.insert(s.index('</head>'), '<style>%s</style>' % STYLE)
    s += ['<header>', '<h1>%s</h1>' % html.escape(t['titre']), '<p>%s</p>' % html.escape(t['sous']),
          '<div class="boite"><input id="q" type="search" autocomplete="off" enterkeyhint="search" placeholder="%s" aria-label="%s">'
          '<button id="x" type="button" aria-label="%s" hidden>✕</button></div>' % tuple(html.escape(x) for x in (t['case'], t['titre'], t['effacer'])),
          gen.ligne_langues(langue, ici, adresses), '</header>', '<main>', '<div id="res" aria-live="polite" hidden></div>',
          '<section id="choix">', '<h2>%s</h2>' % html.escape(t['idees']),
          '<div class="puces" id="themes"><button type="button" class="on" data-t="">%s</button>' % html.escape(t['tout'])
          + ''.join('<button type="button" data-t="%s">%s %s</button>' % (c, i, html.escape(n[langue])) for c, i, n in THEMES)
          + ('<button type="button" data-t="reglages">⚙️ %s</button>' % html.escape(TEXTES_REGLAGES[langue]['tous']) if d['reglages'] else '') + '</div>', '<div class="idees">']
    for cle, icone, nom in THEMES:   # la liste est écrite dans la page : lisible aussi par les moteurs de recherche
        s.append('<h3 data-t="%s">%s %s</h3>' % (cle, icone, html.escape(nom[langue])))
        s += ['<a href="?i=%s" data-i="%s" data-t="%s"><span aria-hidden="true">%s</span>%s</a>' % (i['id'], i['id'], cle, i['i'], html.escape(i['t']))
              for i in d['idees'] if i['h'] == cle]
    if d['reglages']:
        t.update(reglage=TEXTES_REGLAGES[langue]['titre'], seulement=TEXTES_REGLAGES[langue]['seulement'], verbes=TEXTES_REGLAGES[langue]['verbes'])
        for cle, nom, _ in LIEUX:
            nom = re.sub(r'\{N:([^}]+)\}', lambda m: m.group(1) if langue == 'fr' else NOMS_REGLAGES[langue][m.group(1)], nom[langue])
            s.append('<h3 data-t="reglages">⚙️ %s%s</h3>' % ('' if cle == 'ecran' else html.escape(TEXTES_REGLAGES[langue]['objet']) + ' : ', html.escape(nom)))
            s += ['<a href="?r=%s" data-r="%s" data-t="reglages">%s</a>' % (r['id'], r['id'], html.escape(r['t'])) for r in d['reglages'] if r['g'] == cle]
    # « --> » et « </script> » ne doivent pas fermer le script
    js = open(os.path.join(ICI, 'recherche_yopd', 'recherche.js'), encoding='utf-8').read()
    data = json.dumps(dict(d, T=t, vides=MOTS_VIDES[langue], discord=DISCORD), ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    s += ['</div>', '</section>', '</main>', '<footer>%s</footer>' % html.escape(t['pied']), '<script>const D=%s;\n%s</script>' % (data, js), '</body>', '</html>', '']
    return '\n'.join(s)


def faire_recherche(clone=None):
    noms, projets = lire_noms(clone), lire_projets()
    for langue in LANGUES_RECHERCHE:
        gen.ecrire(gen.page_recherche(langue), faire_page(langue, noms, projets))


if __name__ == '__main__':
    faire_recherche(sys.argv[1] if len(sys.argv) > 1 else None)
