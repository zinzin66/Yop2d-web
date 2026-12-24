#!/usr/bin/env python3
"""Lit les RÉGLAGES dans le code de YopD et dit lesquels n'ont pas de fiche dans outils/recherche_yopd/reglages.py.

    python3 outils/generer_reglages_yopd.py <clone de YopD>
    puis python3 outils/generer_recherche_yopd.py

- Refait outils/recherche_yopd/reglages.json : façons de bouger, valeurs de départ, choix des menus, noms traduits.
- S'ARRÊTE (sans rien écrire) s'il trouve un réglage sans fiche, ou une fiche dont le réglage n'existe plus.
À lancer quand un essai de YopD ajoute ou renomme un réglage. Pour l'instant : l'Inspecteur (fenêtre « Réglages »),
les fenêtres « Comportement », « Écran du jeu » et « Réglages de la scène ».
"""
import glob, json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from recherche_yopd.reglages import LIEUX, REGLAGES, SANS_FICHE

SORTIE = os.path.join(ICI, 'recherche_yopd', 'reglages.json')
CHAINE = r'"((?:[^"\\]|\\.)*)"'


def corps(code, debut):
    """Le texte entre la première « { » après debut et la « } » qui la ferme."""
    i = code.index('{', debut)
    n = 0
    for m in re.finditer(r'"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)\'|//[^\n]*|/\*.*?\*/|[{}]', code[i:], re.S):
        n += {'{': 1, '}': -1}.get(m.group(), 0)
        if n == 0:
            return code[i:i + m.end()]
    raise ValueError('accolade jamais fermée')


def textes(bloc):
    """Les textes qu'on lit à l'écran dans un morceau de code qui construit une fenêtre."""
    bloc = re.sub(r'(?m)//.*$', '', bloc)
    trouves = re.findall(r'\b(?:Texte|Bouton|T)\([^"();]*(?:\([^()]*\))?[^"();]*' + CHAINE, bloc)
    for liste in re.findall(r'(?:CHOIX\[2\]\[3\] = |for \(const char\* choix : )(\{.*?\})(?:;|\))', bloc):
        if 'CHOIX[2][3]' in bloc and '{{' in liste:
            trouves += re.findall(CHAINE, liste)
    trouves += [t for paire in re.findall(r'\? ' + CHAINE + r' : ' + CHAINE, bloc) for t in paire]
    return {t.strip() for t in trouves if t.strip()}


def lire(clone):
    dossier = os.path.join(clone, 'Source/Samples/58_Yop2DMaquette')
    codes = {os.path.basename(f): open(f, encoding='utf-8').read() for f in glob.glob(os.path.join(dossier, '*.inl')) + glob.glob(os.path.join(dossier, '*.cpp'))}
    code = codes['Yop2DMaquette.cpp']

    # L'Inspecteur : sa construction, et celle des morceaux rangés dans d'autres fichiers (CreerFondFb(apparence)…)
    debut = code.index('fenetreReglages_ = Fenetre("Réglages"')
    fin = code.index('// ---------- La petite fenêtre « Nouveau projet »', debut)
    bloc = code[debut:fin]
    vus = textes(bloc)
    for nom in set(re.findall(r'\b(Creer\w+)\((?:icones|place|apparence|comportement|variables)\b', bloc)) - {'CreerReglagesPropres'}:
        definition = [(c, m) for c in codes.values() for m in re.finditer(r'void %s\(UIElement\* \w+\)' % nom, c)]
        if not definition:
            sys.exit('%s : introuvable dans le code de YopD' % nom)
        vus |= textes(corps(definition[0][0], definition[0][1].end()))
    vus |= textes(corps(code, code.index('void MontrerReglagesObjet()')))   # les titres qui changent selon l'objet
    vus |= textes(corps(codes['InspecteurPixelsYop.inl'], codes['InspecteurPixelsYop.inl'].index('void TitresIp(')))
    vus -= {'texte', 'icone'}

    # Les réglages propres (ReglagesUIYop.inl) : ceux d'avant RP_IMAGE sont dans l'Inspecteur, les autres dans la fenêtre « Style »
    c = codes['ReglagesUIYop.inl']
    enum = re.sub(r'//.*', '', corps(c, c.index('RP_BASCULE') - 40 if c.index('RP_BASCULE') > 40 else 0))
    ordre = re.findall(r'\bRP_\w+', enum)
    propres = re.findall(r'\{' + CHAINE + r', RPS_\w+, (?:nullptr|' + CHAINE + r')\}', c)
    if 'RP_IMAGE' not in ordre or len(propres) != len(ordre):
        sys.exit('ReglagesUIYop.inl : la liste des réglages propres a changé de forme (%d noms, %d réglages)' % (len(ordre), len(propres)))
    choix = {}
    for titre, liste in propres[:ordre.index('RP_IMAGE')]:
        vus.add(titre)
        if liste:
            choix[titre] = liste.split('|')

    # La fenêtre « Comportement »
    noms = re.findall(CHAINE, re.search(r'COMPORTEMENTS\[NB_COMPORTEMENTS\] = (\{.*?\});', code, re.S).group(1))
    codes_cp = re.findall(r'CP_\w+', re.search(r'enum \{ (CP_DECOR.*?) \}', code).group(1))
    codes_rc = re.findall(r'RC_\w+', re.search(r'enum \{ (RC_COMMANDES.*?)NB_R', code, re.S).group(1))
    valeur = lambda expr: eval(re.sub(r'\bCPB\((CP_\w+)\)', lambda m: str(1 << codes_cp.index(m.group(1))), expr), {'__builtins__': {}}, masques)
    masques = {}
    for m in re.finditer(r'static const unsigned (CP_CORPS|CP_LIBRES) = (.*?);', code):
        masques[m.group(1)] = valeur(m.group(2))
    en3d = set(re.findall(r'RC_\w+', re.search(r'REGLAGES_3D = (.*?);', code, re.S).group(1)))
    # Compo3DPermis : les façons de bouger qui existent en 3D
    permis = re.search(r'static bool Compo3DPermis\(int c\) \{ return (.*?); \}', code).group(1)
    expr = re.sub(r'CP_\w+', lambda m: str(codes_cp.index(m.group())), permis).replace('&&', ' and ').replace('||', ' or ')
    trois = [bool(eval(expr, {'__builtins__': {}}, {'c': k})) for k in range(len(noms))]
    compo = {}
    lignes = re.findall(r'^    \{' + CHAINE + ', ' + CHAINE + r', (\d), ([\d.f-]+), ([\d.f-]+), ([\d.f-]+), (?:nullptr|' + CHAINE + r'), (.+?), (\d)\}', corps(code, code.index('REGLAGES_COMPO[NB_R] = ')), re.M)
    if len(lignes) != len(codes_rc):
        sys.exit('REGLAGES_COMPO a changé de forme : %d lignes lues, %d réglages' % (len(lignes), len(codes_rc)))
    for rc, (cle, nom, sorte, defaut, _, _, liste, pour, _) in zip(codes_rc, lignes):
        masque = valeur(pour)
        qui = [k for k in range(len(noms)) if masque >> k & 1]
        compo['c-' + cle] = dict(nom=nom, sorte=int(sorte), depart=float(defaut.rstrip('f')), choix=liste.split('|') if liste else [], pour=[noms[k] for k in qui],
                                 trois=rc in en3d and any(trois[k] for k in qui))
    # La fenêtre « Écran du jeu » et ses deux lignes rangées ailleurs : chaque titre ou bouton, et les choix de la liste qui le suit
    blocs = [code[code.index('fenetreEcran_ = Fenetre('):code.index('CreerChoixTq();')]]
    blocs += [corps(codes[f], codes[f].index('void %s()' % n)) for f, n in (('TempsReelYop.inl', 'CreerChoixTq'), ('TailleEcranYop.inl', 'CreerTailleTe'))]
    ecran = set()
    for b in blocs:
        titre = None
        for sorte, texte in re.findall(r'\b(Texte|Bouton|AddItem)\([^";]*' + CHAINE, re.sub(r'(?m)//.*$', '', b)):
            if sorte == 'AddItem':
                choix.setdefault(titre, []).append(texte)
            elif texte:
                titre = texte
                ecran.add(texte)
    # La fenêtre « Réglages de la scène » : les lignes de chaque page, puis la page « Image » (EtalonnageYop.inl) et la page des ciels
    c = codes['ReglagesSceneYop.inl']
    bloc = re.sub(r'(?m)//.*$', '', corps(c, c.index('void CreerFenetreScene()')))
    scene = set()
    for titre, liste in re.findall(r'(?:MenuReglage|CurseurReglage|CouleurReglage)\(\w+, ' + CHAINE + r', \d(?:, \{(.*?)\})?', bloc):
        scene.add(titre)
        if liste:
            choix[titre] = re.findall(CHAINE, liste)
    lignes = len(re.findall(r'\b(?:MenuReglage|CurseurReglage|CouleurReglage)\(', bloc))
    scene |= {t for paire in re.findall(r'\? ' + CHAINE + ' : ' + CHAINE, bloc) for t in paire} | set(re.findall(r'\bTexte\(\w+, ' + CHAINE, bloc))
    scene |= set(re.findall(CHAINE, re.search(r'BOUTONS_VUE\[3\] = (\{.*?\});', bloc).group(1)))
    e = codes['EtalonnageYop.inl']
    curseurs = re.findall(r'\{"\w+", ' + CHAINE + r', -?\d+, \d+, [01]\}', e)
    if len(curseurs) != int(re.search(r'NB_CURSEURS_ET = (\d+)', e).group(1)) or lignes != 16:
        sys.exit('« Réglages de la scène » a changé de forme (%d curseurs de la page Image, %d lignes ailleurs) : relire les fiches et ce script' % (len(curseurs), lignes))
    scene |= set(curseurs)
    for titre, liste in re.findall(r'= MenuEt\([^"]*' + CHAINE + r', \{(.*?)\}', e):
        scene.add(titre)
        choix[titre] = re.findall(CHAINE, liste)
    choix['Style tout prêt'] = re.findall(r'(?m)^\s*\{' + CHAINE + r', \d, \d,', e)
    scene.add(re.search(r'i == 0 \? String\(' + CHAINE + r'\) : cielsPhotos_', codes['CielYop.inl']).group(1))
    scene.discard('')
    return vus, choix, compo, ecran, scene


def principal(clone):
    vus, choix, compo, ecran, scene = lire(clone)
    fautes = []
    inspecteur = {n for g in REGLAGES if g['lieu'] in ('haut', 'place', 'apparence', 'comportement', 'variables') for n in g['noms']}
    for fenetre, lieu, lus in (('Écran du jeu', 'ecran', ecran), ('Réglages de la scène', 'scene-', scene)):
        ecrits = {n for g in REGLAGES if g['lieu'].startswith(lieu) for n in g['noms']}
        if lus != ecrits:
            fautes.append('%s : sans fiche %s ; fiche en trop %s' % (fenetre, sorted(lus - ecrits), sorted(ecrits - lus)))
    sans = sorted(vus - inspecteur - SANS_FICHE)
    if sans:
        fautes.append("Réglages de l'Inspecteur sans fiche : " + ', '.join('« %s »' % x for x in sans))
    # (un titre de section ou un mot d'aide peut être cité par une fiche sans être dans ces morceaux de code : on le cherche partout)
    fiches = {g['id']: g for g in REGLAGES if g['lieu'] == 'compo'}
    for cle in sorted(set(compo) - set(fiches)):
        fautes.append('Réglage de « Comportement » sans fiche : %s (« %s »)' % (cle, compo[cle]['nom']))
    for cle in sorted(set(fiches) - set(compo)):
        fautes.append("La fiche %s ne correspond plus à un réglage de YopD" % cle)
    for cle in set(fiches) & set(compo):
        if fiches[cle]['noms'][0] != compo[cle]['nom']:
            fautes.append('%s : YopD dit « %s », la fiche dit « %s »' % (cle, compo[cle]['nom'], fiches[cle]['noms'][0]))
    tables = {f[:-5]: json.load(open(os.path.join(clone, 'bin/Data/Yop/langues', f), encoding='utf-8'))
              for f in sorted(os.listdir(os.path.join(clone, 'bin/Data/Yop/langues'))) if f.endswith('.json')}
    voulus = {n for g in REGLAGES for n in g['noms']} | {n for _, _, chemin in LIEUX for n in chemin}
    voulus |= {n for g in REGLAGES for t in g['textes'].values() for x in t if x for n in re.findall(r'\{N:([^}]+)\}', x)}
    voulus |= {n for _, titres, _ in LIEUX for t in titres.values() for n in re.findall(r'\{N:([^}]+)\}', t)}
    voulus |= {x for c in compo.values() for x in c['choix'] + c['pour']} | {x for l in choix.values() for x in l} | {'Personnage (joystick, saut)', 'Non', 'Oui'}
    voulus = {n for n in voulus if not n.isdigit()}   # « 60 », « 30 » : pareils partout
    for langue, table in tables.items():
        manque = sorted(voulus - set(table))
        if manque:
            fautes.append('Noms inconnus de YopD en %s : %s' % (langue, ', '.join(manque)))
    if fautes:
        sys.exit('\n'.join(fautes) + '\n-> outils/recherche_yopd/reglages.py (rien écrit)')
    donnees = dict(compo=compo, choix=choix, noms={l: {n: t[n] for n in sorted(voulus)} for l, t in tables.items()})
    open(SORTIE, 'w', encoding='utf-8').write(json.dumps(donnees, ensure_ascii=False, indent=1, sort_keys=True) + '\n')
    print('OK : %d textes de l\'Inspecteur et %d réglages de « Comportement », %d de « Écran du jeu », %d de « Réglages de la scène » vérifiés, %d fiches' % (len(vus), len(compo), len(ecran), len(scene), len(REGLAGES)))


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    principal(sys.argv[1])
