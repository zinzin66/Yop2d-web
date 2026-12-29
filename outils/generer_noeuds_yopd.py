#!/usr/bin/env python3
"""Page « Tous les nœuds de YopNext » (25/12/2026) : yopd/noeuds.html (français), yopd/<langue>/noeuds.html ; la même liste va dans
llms-full.txt pour les IA (liste_ia(), appelée par llms_yopd.py).

    python3 outils/generer_noeuds_yopd.py [clone de YopNext]        (lancé aussi par generer_yopd.py)

- Noms, réglages, choix, valeurs de départ, sorties : lus dans le CODE de YopNext par noeuds_yopd/lire_code.py -> noeuds_yopd/noeuds.json
  (refait seulement quand on donne le clone de YopNext ; sans clone, le fichier gardé sert).
- Explications : noeuds_yopd/<langue>.txt, une ligne par nœud. NOUVEAU NŒUD DANS YOPD = lancer avec le clone : le script S'ARRÊTE et dit
  quels nœuds n'ont pas d'explication (ou lesquels n'existent plus). 2D / 3D seulement : noeuds_yopd/modes.txt.
- 13 langues : <langue>.txt + page_<langue>.json (les textes de la page ; fr et en sont dans PAGE ci-dessous). NOUVEAU NŒUD = une ligne dans chacun des 13
  fichiers ; contrôle : python3 outils/noeuds_yopd/verifier.py [langue].
- Adresses directes : noeuds.html#glisser_point (l'identifiant du code, sans « N_ », en minuscules) ou noeuds.html?q=mots.
"""
import html, json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
DOSSIER = os.path.join(ICI, 'noeuds_yopd')
LANGUES_NOEUDS = [l for l in ('fr', 'en', 'es', 'de', 'it', 'pt', 'ru', 'id', 'tr', 'zh', 'ja', 'ar', 'fa') if os.path.exists(os.path.join(DOSSIER, l + '.txt'))]
VALEURS = 99          # le « groupe » des nœuds verts
ICONES = {0: '⚡', 1: '🏃', 2: '📦', 3: '🔢', 4: '💬', 5: '🎮', 6: '❓', 7: '🎨', 8: '🎥', 9: '🧲', 10: '⏱️', 99: '🟢'}
BOUCLES = ('N_POUR_ELEMENT', 'N_POUR_LIGNE', 'N_FOIS', 'N_POUR_TAG', 'N_POUR_PROCHE')
# Les petits titres écrits dans le code hors de la table (sinon la case n'a pas de titre)
CASES = {'N_MODIFIER': ["Nouvelle valeur"], 'N_AJOUTER': ["Combien en plus"], 'N_CONDITION': ["Vraie si"], 'N_LIMITER': ["Pas moins que", "Pas plus que"],
         'N_LISTE_AJOUTER': ["Quoi ajouter"], 'N_LISTE_RETIRER': ["Quoi retirer"], 'N_SI_CONTIENT': ["Quoi chercher"], 'N_DEMANDER': ["La question"],
         'N_ECRIRE': ["Le texte"], 'N_TEXTE': ["Le texte"], 'N_AFFICHER': ["Le texte"], 'N_V_HASARD': ["De", "À"], 'N_V_CALCUL': ["A", "B"],
         'N_V_CASE': ["Ligne", "Colonne"]}
SONS_FOURNIS = ["Pièce", "Saut", "Explosion", "Coup"]

PAGE = {
 'fr': dict(titre="Tous les nœuds de YopNext", menu="Tous les nœuds",
  sous="Chaque nœud expliqué simplement, avec ses réglages. Il y en a {n}.",
  description="La liste complète des {n} nœuds de YopNext : à quoi sert chaque nœud, ses réglages, ses choix, ses sorties, 2D ou 3D.",
  chercher="Chercher un nœud : sauter, vie, caméra…", effacer="Effacer", tout="Tous", valeurs="Valeurs (nœuds verts)",
  rien="Aucun nœud trouvé. Essaie un autre mot, ou la page « Je veux faire… » :", trouves="{n} nœud(s)",
  lire="Comment lire cette page", concerne="L'objet concerné", version="Liste tirée de l'essai {e} de YopNext.",
  aide=["**Un nœud** est une petite carte. On les relie par un fil : quand le premier a fini, le suivant commence.",
        "**{N:Événements}** : ils commencent une suite (« quand on touche… »). Les autres nœuds se mettent derrière.",
        "**{N:Conditions}** : ils posent une question. La suite part par « oui » ou par « non », puis par « ensuite » dans les deux cas.",
        "**Nœuds verts** : ils donnent une valeur. On les branche avec le petit bouton vert à côté d'une case ou d'un curseur ; ils ne sont pas dans le menu « + ».",
        "**{N:L'objet concerné}** : l'objet qui vient de faire partir la suite (celui qu'on a touché, la copie qui vient d'apparaître…). Beaucoup de nœuds le proposent en tête de leur liste d'objets.",
        "Les distances sont en **mètres**. Une image de 100 pixels fait 1 mètre.",
        "Un curseur ou une case accepte aussi un nœud vert. Une case accepte aussi une formule qui commence par =."],
  plus="Pour débuter, va plutôt voir [Les bases avec les nœuds](guide:bases).",
  objet="Objet", objet1="un objet de la scène", objet2="deux objets de la scène", variable="Variable", var="une variable à choisir",
  curseur="Curseur", de="de {a} à {b}", depart="au départ : {v}", choix="Choix", sorties="Sorties", d2="2D seulement", d3="3D seulement", novel="Projet Novel",
  exemples="🎮 {n} projet(s) d'exemple", aides="📖 Aide", liste="Liste",
  reperes=dict(SCENES="les scènes du projet", TABLEAUX="les tableaux de données du projet", FONCTIONS="tes « Mes nœuds »", POLICES="la police de YopNext ou une police du projet",
               SCRIPTS="les scripts du projet", MUSIQUES="les musiques du projet", SONS="{s}, ou un son du projet")),
 'en': dict(titre="All the nodes of YopNext", menu="All the nodes",
  sous="Every node explained simply, with its settings. There are {n} of them.",
  description="The complete list of the {n} nodes of YopNext: what each node does, its settings, its choices, its outputs, 2D or 3D.",
  chercher="Search for a node: jump, health, camera…", effacer="Clear", tout="All", valeurs="Values (green nodes)",
  rien="No node found. Try another word, or the \"I want to make…\" page:", trouves="{n} node(s)",
  lire="How to read this page", concerne="The object involved", version="List taken from YopNext test build {e}.",
  aide=["**A node** is a small card. Cards are joined by a wire: when the first one is done, the next one starts.",
        "**{N:Événements}**: they start a chain (\"when something is touched…\"). The other nodes go behind them.",
        "**{N:Conditions}**: they ask a question. The chain leaves through \"yes\" or \"no\", then through \"then\" in both cases.",
        "**Green nodes**: they give a value. Plug them in with the small green button next to a box or a slider; they are not in the \"+\" menu.",
        "**{N:L'objet concerné}**: the object that has just started the chain (the one that was touched, the copy that has just appeared…). Many nodes offer it at the top of their list of objects.",
        "Distances are in **meters**. A 100-pixel image is 1 meter wide.",
        "A slider or a box also accepts a green node. A box also accepts a formula that starts with =."],
  plus="If you are just starting, go to [The basics with nodes](guide:bases) first.",
  objet="Object", objet1="one object of the scene", objet2="two objects of the scene", variable="Variable", var="a variable to choose",
  curseur="Slider", de="from {a} to {b}", depart="at first: {v}", choix="Choices", sorties="Outputs", d2="2D only", d3="3D only", novel="Novel project",
  exemples="🎮 {n} example project(s)", aides="📖 Help", liste="List",
  reperes=dict(SCENES="the scenes of the project", TABLEAUX="the data tables of the project", FONCTIONS="your \"My nodes\"", POLICES="YopNext's font or a font of the project",
               SCRIPTS="the scripts of the project", MUSIQUES="the music files of the project", SONS="{s}, or a sound of the project")),
}
PAGE.update({l: json.load(open(os.path.join(DOSSIER, 'page_%s.json' % l), encoding='utf-8')) for l in LANGUES_NOEUDS if l not in PAGE})
# Ce qui sépare un titre de son explication
DEUX_POINTS = {'fr': ' : ', 'zh': '：', 'ja': '：'}


def lire_textes(langue):
    r = {}
    for num, ligne in enumerate(open(os.path.join(DOSSIER, langue + '.txt'), encoding='utf-8'), 1):
        ligne = ligne.strip()
        if ligne and not ligne.startswith('#'):
            cle, _, texte = ligne.partition(': ')
            if not re.fullmatch(r'N_\w+', cle) or not texte or cle in r:
                sys.exit('noeuds_yopd/%s.txt, ligne %d : « %s » (vide, en double ou mal écrit)' % (langue, num, ligne[:60]))
            r[cle] = texte
    return r


def lire_modes():
    r = {}
    for ligne in open(os.path.join(DOSSIER, 'modes.txt'), encoding='utf-8'):
        if not ligne.startswith('#') and ':' in ligne:
            mode, _, noms = ligne.partition(':')
            r.update({n: mode.strip() for n in noms.split()})
    return r


def nom_sorties(d):
    """Les mots écrits à côté des sorties d'une carte (vide : une seule sortie, sans nom)."""
    n = d['id']
    if n == 'N_CHOIX':
        return ['1', '2', '3', '4', 'temps']
    if n == 'N_SELON':
        return ['1', '2', 'aucun']
    if n == 'N_SEQUENCE':
        return ['1', '2']
    if n == 'N_REPETER_TOUTES':
        return ['début', 'chaque', 'fin']
    if n in BOUCLES:
        return ['chaque', 'fin']
    return ['oui', 'non', 'ensuite'] if d['famille'] == 'condition' else []


def charger(clone=None):
    fichier = os.path.join(DOSSIER, 'noeuds.json')
    textes, modes = {l: lire_textes(l) for l in LANGUES_NOEUDS}, lire_modes()
    if clone:
        from noeuds_yopd.lire_code import lire
        data, langues = lire(clone)
        utiles = {n for t in textes.values() for x in t.values() for n in re.findall(r'\{N:([^}]+)\}', x)}
        utiles |= {n for p in PAGE.values() for x in p['aide'] for n in re.findall(r'\{N:([^}]+)\}', x)}
        utiles |= {c for l in CASES.values() for c in l} | set(SONS_FOURNIS) | {s for d in data['noeuds'] for s in nom_sorties(d)}
        for l, table in langues.items():
            data['textes'][l].update({k: table[k] for k in utiles if k in table})
            data['textes'][l] = dict(sorted(data['textes'][l].items()))
        ancien = json.load(open(fichier, encoding='utf-8')) if os.path.exists(fichier) else {}
        # Le numéro de l'essai : le plus grand « ESSAI N » écrit dans le CLAUDE.md du clone
        memoire = open(os.path.join(clone, 'CLAUDE.md'), encoding='utf-8').read()
        data['essai'] = max([int(x) for x in re.findall(r'ESSAI (\d{3}) FABRIQUÉ|ESSAI (\d{3}) \(Android\)', memoire) for x in x if x] or [ancien.get('essai', 0)])
        with open(fichier, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
            f.write('\n')
    data = json.load(open(fichier, encoding='utf-8'))
    connus = [d['id'] for d in data['noeuds']]
    for l, t in textes.items():
        manque, trop = [n for n in connus if n not in t], [n for n in t if n not in connus]
        if manque or trop:
            noms = {d['id']: d['nom'] for d in data['noeuds']}
            sys.exit('noeuds_yopd/%s.txt : explications manquantes : %s ; nœuds qui n\'existent plus : %s'
                     % (l, ', '.join('%s (%s)' % (n, noms[n]) for n in manque) or '-', ', '.join(trop) or '-'))
    inconnus = [n for n in list(modes) + list(CASES) if n not in connus]
    if inconnus:
        sys.exit('noeuds_yopd/modes.txt ou CASES : nœuds inconnus : %s' % ', '.join(inconnus))
    for d in data['noeuds']:
        d['mode'] = modes.get(d['id'])
        d['texte'] = {l: textes[l][d['id']] for l in LANGUES_NOEUDS}
        d['sorties'] = nom_sorties(d)
        if len(CASES.get(d['id'], [])) + len(d.get('cases', [])) < d['champs'] and d['id'] != 'N_V_SCRIPT' and d['id'] != 'N_SI_VARIABLE':
            sys.exit('%s : une case de « %s » n\'a pas de titre : compléter CASES de generer_noeuds_yopd.py' % (d['id'], d['nom']))
    data['traduire'] = lambda langue: (lambda x: x) if langue == 'fr' else (lambda x: data['textes'][langue].get(x) or absent(x, langue))
    return data


SANS_TRADUCTION = set()


def absent(x, langue):
    if re.search(r'[A-Za-zÀ-ÿ]{3}', x) and not re.fullmatch(r'#\w+|cases|force|px', x):
        SANS_TRADUCTION.add((langue, x))   # YopNext lui-même montre alors le français
    return x


def ancre(d):
    return d['id'][2:].lower()


def nombre(v):
    return ('%g' % v)


def reglages(d, langue, N):
    """[(titre du réglage, explication)], dans l'ordre de la carte."""
    p, r = PAGE[langue], []
    if d['objets']:
        r.append((p['objet'], p['objet%d' % d['objets']]))
    if d.get('variable') or d['id'] == 'N_V_VARIABLE':
        r.append((p['variable'], p['var']))
    if 'curseur' in d:
        c = d['curseur']
        u = c['unite'] if c['unite'] in ('', '%', '°') else ' ' + N(c['unite'])
        r.append((p['curseur'], '%s (%s)' % (p['de'].format(a=nombre(c['mini']), b=nombre(c['maxi']) + u), p['depart'].format(v=nombre(c['depart']) + u))))
    if 'repere' in d and 'choix' not in d:
        r.append((p['liste'], p['reperes'][d['repere']].replace('{s}', ', '.join(N(s) for s in SONS_FOURNIS))))
    if 'choix' in d:
        r.append((p['choix'], ' · '.join(N(x) for x in d['choix'])))
    cases = [[x] for x in CASES.get(d['id'], [])] or d.get('cases', [])
    for c in cases:
        r.append((N(c[0]), p['depart'].format(v=N(c[1])) if len(c) > 1 and c[1] else ''))
    if d['sorties']:
        r.append((p['sorties'], ' · '.join(N(x) for x in d['sorties'])))
    return r


def ordre_groupes(data):
    return [(i, data['groupes'][i]) for i in range(len(data['groupes']))] + [(VALEURS, None)]


def faire_page(langue, data, gen):
    from generer_recherche_yopd import lire_projets, IDEES
    p, N = PAGE[langue], data['traduire'](langue)
    ici = page(langue)
    adresses = {l: page(l) for l in LANGUES_NOEUDS}
    haut = '../' if langue == 'fr' else '../../'
    total = len(data['noeuds'])
    par_nom = {d['nom']: d for d in data['noeuds']}
    noms_gen = {l: data['textes'][l] for l in data['textes']}

    def forme(texte):
        # {N:…} : un nœud devient un lien vers sa fiche, un autre mot de YopNext est en gras
        def nom(m):
            d = par_nom.get(m.group(1))
            return '<a href="#%s">%s</a>' % (ancre(d), html.escape(N(m.group(1)))) if d else '<strong>%s</strong>' % html.escape(N(m.group(1)))
        morceaux = re.split(r'(\*\*\{N:[^}]+\}\*\*|\{N:[^}]+\})', texte)
        return ''.join('<strong>%s</strong>' % html.escape(N(x[5:-3])) if x.startswith('**{N:') else nom(re.match(r'\{N:([^}]+)\}', x)) if x.startswith('{N:')
                       else gen.forme(x, langue, ici, noms_gen) for x in morceaux)

    projets = lire_projets()
    compte = {n: sum(n in q['_noeuds'] for q in projets) for n in par_nom}
    aides, mots = {}, {}
    titres = {g: getattr(t, 'MENU', t.TITRE) for g, t in gen.textes_guides(langue)}
    for i in IDEES:
        for n in i['noeuds']:
            mots.setdefault(n, []).extend([i['textes'][langue][0], i['textes'][langue][1]])
            for g in i['guides']:
                aides.setdefault(n, {}).setdefault(g.split('#')[0], g)

    s = gen.debut(langue, ici, '%s | YopNext' % p['titre'], p['description'].format(n=total), adresses, haut, 'noeuds')
    s.insert(s.index('</head>'), '<style>%s</style>' % STYLE)
    s += ['<header>', '<h1>%s</h1>' % html.escape(p['titre']), '<p>%s</p>' % html.escape(p['sous'].format(n=total)),
          '<div class="boite"><input id="q" type="search" autocomplete="off" enterkeyhint="search" placeholder="%s" aria-label="%s">'
          '<button id="x" type="button" aria-label="%s" hidden>✕</button></div>' % tuple(html.escape(x) for x in (p['chercher'], p['chercher'], p['effacer'])),
          gen.ligne_langues(langue, ici, adresses), '</header>', '<main>',
          '<div class="puces" id="groupes"><button type="button" class="on" data-g="">%s</button>' % html.escape(p['tout'])
          + ''.join('<button type="button" data-g="%d">%s %s</button>' % (g, ICONES[g], html.escape(N(nom) if nom else p['valeurs'])) for g, nom in ordre_groupes(data)) + '</div>',
          '<p id="compte" class="note" aria-live="polite" hidden></p>',
          '<p id="rien" class="tip" hidden>%s <a href="%s">🔍 %s</a></p>' % (html.escape(p['rien']), gen.relatif(ici, gen.page_recherche(langue)), html.escape(titre_recherche(langue))),
          '<details class="lire" open><summary>%s</summary><ul>%s</ul><p>%s</p></details>'
          % (html.escape(p['lire']), ''.join('<li>%s</li>' % forme(x) for x in p['aide']), forme(p['plus']))]
    s.append('<div id="liste">')
    for g, nom_g in ordre_groupes(data):
        s.append('<section class="groupe" data-g="%d"><h2 id="g%d">%s %s</h2>' % (g, g, ICONES[g], html.escape(N(nom_g) if nom_g else p['valeurs'])))
        for d in sorted((d for d in data['noeuds'] if d['groupe'] == g), key=lambda d: trier(N(d['nom']))):
            badges = [p['d2'] if d['mode'] == '2D' else p['d3']] if d['mode'] else []
            badges += [p['novel']] if d.get('novel') else []
            lignes = ''.join('<li><b>%s</b>%s</li>' % (html.escape(a), html.escape(DEUX_POINTS.get(langue, ': ') + b) if b else '') for a, b in reglages(d, langue, N))
            liens = []
            if compte[d['nom']]:
                liens.append('<a href="%s?n=%s">%s</a>' % (gen.relatif(ici, gen.page_recherche(langue)), html.escape(url(N(d['nom']))), html.escape(pluriel(p['exemples'], compte[d['nom']]))))
            for guide, cible in list(aides.get(d['nom'], {}).items())[:2]:
                adresse, _, point = cible.partition('#')
                liens.append('<a href="%s%s">%s%s%s</a>' % (gen.relatif(ici, gen.page_guide(adresse, langue)), '#' + point if point else '', p['aides'], DEUX_POINTS.get(langue, ': '), html.escape(titres[guide])))
            s.append('<article class="noeud %s" id="%s" data-m="%s"><h3>%s%s</h3><p>%s</p>%s%s</article>'
                     % ({'evenement': 'ev', 'condition': 'co', 'valeur': 'va'}.get(d['famille'], 'ac'), ancre(d), html.escape(' '.join(dict.fromkeys(' '.join(mots.get(d['nom'], [])).split()))),
                        html.escape(N(d['nom'])), ''.join(' <span class="badge">%s</span>' % html.escape(b) for b in badges), forme(d['texte'][langue]),
                        '<ul>%s</ul>' % lignes if lignes else '', '<p class="liens">%s</p>' % ' '.join(liens) if liens else ''))
        s.append('</section>')
    s.append('</div>')
    s.append('<p class="note">%s</p>' % html.escape(p['version'].format(e=data['essai'])))
    s += ['</main>', '<footer>YopNext · %s</footer>' % html.escape(p['titre']), '<script>const TROUVES=%s;\n%s</script>' % (json.dumps(p['trouves'], ensure_ascii=False), JS), '</body>', '</html>', '']
    return '\n'.join(s)


def pluriel(texte, n):
    return texte.format(n=n).replace('(s)', 's' if n > 1 else '')


def url(texte):
    from urllib.parse import quote
    return quote(texte)


def trier(nom):
    import unicodedata
    return re.sub('[\u0300-\u036f]', '', unicodedata.normalize('NFD', nom.lower())).replace('ı', 'i')


def titre_recherche(langue):
    from generer_recherche_yopd import TEXTES
    return TEXTES[langue]['titre']


def page(langue):
    return 'yopd/noeuds.html' if langue == 'fr' else 'yopd/%s/noeuds.html' % langue


def langue_noeuds(langue):
    return langue if langue in LANGUES_NOEUDS else 'en'


STYLE = '''.groupe, #liste { display: flex; flex-direction: column; }
.boite { position: relative; max-width: 620px; margin: 1.2rem auto 0; }
#q { width: 100%; font: inherit; font-size: 1.15rem; padding-block: 0.85rem; padding-inline: 1.1rem 3.2rem; border-radius: 14px; border: 2px solid var(--teal);
 background: var(--fond-sombre); color: var(--text); }
#q::placeholder { color: var(--text-dim); } #q::-webkit-search-cancel-button { display: none; }
#q:focus-visible, button:focus-visible, a:focus-visible, summary:focus-visible { outline: 3px solid var(--ambre); outline-offset: 2px; }
#x { position: absolute; inset-inline-end: 4px; top: 50%; transform: translateY(-50%); width: 48px; height: 48px; border: 0; background: none; color: var(--text-dim);
 font-size: 1.2rem; cursor: pointer; }
.puces { display: flex; flex-wrap: wrap; gap: 0.5rem; margin: 0.8rem 0; }
.puces button { font: inherit; cursor: pointer; border: 1px solid var(--bordure); background: var(--card); color: var(--text); min-height: 44px; border-radius: 999px; padding: 0.4rem 1rem; }
.puces button:hover { border-color: var(--teal); } .puces button.on { border-color: var(--teal); color: var(--teal); font-weight: 600; }
.lire { background: var(--card); border: 1px solid var(--bordure); border-radius: 10px; padding: 0.4rem 1rem; margin: 1rem 0; }
.lire summary { cursor: pointer; font-weight: 700; padding: 0.5rem 0; min-height: 44px; }
.lire li { margin-bottom: 0.4rem; }
.noeud { background: var(--card); border: 1px solid var(--bordure); border-inline-start: 5px solid var(--teal); border-radius: 10px; padding: 0.8rem 1.1rem; margin: 0.7rem 0; scroll-margin-top: 7rem; }
.noeud.ev { border-inline-start-color: #e0736b; } .noeud.co { border-inline-start-color: var(--ambre); } .noeud.ac { border-inline-start-color: #85b7eb; } .noeud.va { border-inline-start-color: #6fd36f; }
.noeud:target { outline: 3px solid var(--ambre); }
.noeud h3 { margin: 0; color: white; font-size: 1.15rem; }
.noeud p { margin: 0.4rem 0 0; } .noeud ul { margin: 0.5rem 0 0; padding-inline-start: 1.2rem; color: var(--text-dim); font-size: 0.95rem; }
.noeud li { margin: 0.15rem 0; } .noeud li b { display: inline; color: var(--text); font-weight: 600; }
.badge { display: inline-block; font-size: 0.78rem; font-weight: 600; color: var(--ambre); border: 1px solid var(--ambre); border-radius: 999px; padding: 0.05rem 0.6rem; margin-inline-start: 0.4rem; vertical-align: middle; }
.liens { display: flex; flex-wrap: wrap; gap: 0.2rem 1.2rem; font-size: 0.93rem; } .liens a { padding: 0.45rem 0; }
.note { color: var(--text-dim); font-size: 0.95rem; }
@media (max-width: 640px) { #groupes { flex-wrap: nowrap; overflow-x: auto; margin-inline: -1rem; padding: 0.2rem 1rem 0.5rem; } #groupes button { flex: none; } }
[hidden] { display: none !important; }'''

JS = r'''const $ = id => document.getElementById(id), q = $('q'), fiches = [...document.querySelectorAll('.noeud')], groupes = [...document.querySelectorAll('.groupe')];
const COLLE = /^(zh|ja)/.test(document.documentElement.lang); // chinois, japonais : pas d'espaces entre les mots
const LETTRES = { œ: 'oe', ß: 'ss', ı: 'i', ى: 'ي', ی: 'ي', ک: 'ك', ة: 'ه', ـ: '' };
const norme = s => s.normalize('NFKC').normalize('NFD').replace(/[\u0300-\u036f\u064b-\u065f\u0670\u200c-\u200f]/g, '').normalize('NFC').toLowerCase()
  .replace(/[œßıىیکةـ]/g, c => LETTRES[c]).replace(/[^\p{L}\p{N}\p{M}ー]+/gu, ' ').trim();
fiches.forEach(f => { f.n = ' ' + norme(f.querySelector('h3').textContent); f.t = f.n + ' ' + norme(f.textContent) + ' '; f.m = f.t + norme(f.dataset.m) + ' '; });
const AL = document.documentElement.lang === 'ar'; // « القفز » répond aussi à « قفز »
let groupe = '';
function filtrer() {
  // le début de chaque mot, « s » final oublié ; d'abord le nom, sinon toute la fiche, sinon les mots proches
  const mots = norme(q.value).split(' ').filter(m => m.length > (COLLE ? 0 : 1) || /\d/.test(m)).map(m => m.length > 3 ? m.replace(/[sx]$/, '') : m);
  // (un mot de 3 lettres ou moins doit être entier dans le texte : « vie » ne trouve pas « vient »)
  const bon = (f, ou) => mots.every(m => f[ou].includes(COLLE ? m : ' ' + m + (ou !== 'n' && m.length < 4 ? ' ' : '')) || (AL && f[ou].includes(' ال' + m)));
  let ou = ['n', 't', 'm'].find(o => fiches.some(f => bon(f, o)));
  if (ou === 't' || ou === 'n' && fiches.filter(f => bon(f, 't')).length < 4) ou = 'm'; // aucun nom trouvé, ou peu de réponses : les mots proches en plus
  let n = 0;
  fiches.forEach(f => {
    const vu = (!mots.length || (ou && (bon(f, 'n') || bon(f, ou === 'm' ? 'm' : 't')))) && (!groupe || f.closest('.groupe').dataset.g === groupe);
    f.hidden = !vu; n += vu;
  });
  groupes.forEach(g => {
    g.hidden = !g.querySelector('.noeud:not([hidden])');
    // les nœuds dont le NOM contient les mots passent devant, et leur groupe aussi
    g.style.order = mots.length && !fiches.some(f => f.closest('.groupe') === g && !f.hidden && bon(f, 'n')) ? 1 : 0;
    [...g.querySelectorAll('.noeud')].forEach(f => f.style.order = mots.length && !bon(f, 'n') ? 1 : 0);
  });
  const cherche = mots.length > 0;
  $('x').hidden = !q.value; $('rien').hidden = n > 0; document.querySelector('.lire').hidden = cherche || !!groupe;
  $('compte').hidden = !cherche && !groupe; $('compte').textContent = TROUVES.replace('{n}', n).replace('(s)', n > 1 ? 's' : '');
}
q.oninput = filtrer;
$('x').onclick = () => { q.value = ''; filtrer(); q.focus(); };
const choisir = g => { groupe = g; document.querySelectorAll('#groupes button').forEach(b => { b.classList.toggle('on', b.dataset.g === g); b.setAttribute('aria-pressed', b.dataset.g === g); }); filtrer(); };
document.querySelectorAll('#groupes button').forEach(b => b.onclick = () => choisir(b.dataset.g));
// un lien vers une fiche cachée par la recherche : on remontre tout
const aller = () => { const f = $(decodeURIComponent(location.hash.slice(1))); if (f && f.hidden) { q.value = ''; choisir(''); f.scrollIntoView(); } };
addEventListener('hashchange', aller);
document.addEventListener('click', e => { const a = e.target.closest('a[href^="#"]'); if (a && a.hash === location.hash) aller(); });
q.value = new URLSearchParams(location.search).get('q') || '';
if (q.value) filtrer();'''


def liste_ia(site):
    """La même liste, en anglais et en texte simple, pour llms-full.txt."""
    data = charger()
    N, p = data['traduire']('en'), PAGE['en']
    simple = lambda x: re.sub(r'\{N:([^}]+)\}', lambda m: '"%s"' % N(m.group(1)), x).replace('**', '')
    s = ['### YopNext: all the nodes', '(%s)' % (site + page('en')), '',
         'The complete list of the %d nodes of YopNext (test build %d): exact English name, French name in brackets, what it does, its settings. '
         'Use ONLY these names and settings when you explain a YopNext game; if a node is not in this list, YopNext does not have it. '
         'Direct link to a node: the page above + the #anchor given after its name.' % (len(data['noeuds']), data['essai']), '', p['lire'].replace('this page', 'the list') + ':', '']
    s += ['- ' + simple(x) for x in p['aide']]
    for g, nom in ordre_groupes(data):
        s += ['', '#### ' + ('YopNext nodes, "%s" group of the "+" menu' % N(nom) if nom else 'YopNext green nodes (values to plug into a box or a slider)'), '']
        for d in data['noeuds']:
            if d['groupe'] != g:
                continue
            plus = [x for x in (d['mode'] and p['d%s' % d['mode'][0]], 'only offered in a Novel project' if d.get('novel') else None) if x]
            r = '; '.join('%s: %s' % (a, b) if b else a for a, b in reglages(d, 'en', N))
            s.append('- %s [%s] (#%s)%s: %s%s' % (N(d['nom']), d['nom'], ancre(d), ' (%s)' % ', '.join(plus) if plus else '', simple(d['texte']['en']), ' Settings: %s.' % r if r else ''))
    return s + ['']


def faire_noeuds(clone=None):
    import generer_yopd as gen
    data = charger(clone)
    for langue in LANGUES_NOEUDS:
        gen.ecrire(page(langue), faire_page(langue, data, gen))
    for langue, x in sorted(SANS_TRADUCTION):
        print('  (YopNext montre ce mot en français en %s : « %s »)' % (langue, x))


if __name__ == '__main__':
    faire_noeuds(sys.argv[1] if len(sys.argv) > 1 else None)
