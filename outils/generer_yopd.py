#!/usr/bin/env python3
"""Fabrique la partie YopD du site : la page d'accueil de YopD (yopd/index.html en français, yopd/<langue>/index.html) et ses guides
(yopd/guides/<guide>.html en français, yopd/guides/<langue>/<guide>.html), dans les 4 langues de YopD (fr, en, pt, ru).

    python3 outils/generer_yopd.py [clone de YopD]

Chaque page a la même barre en haut : « YopD » (retour à l'accueil de YopD), le menu déroulant « Aides » (la liste GUIDES ci-dessous,
dans cet ordre) et « Yop2D » (accueil du site).
NOUVEAU GUIDE = un dossier outils/<dossier>/ avec fr.py, en.py, pt.py, ru.py (TITRE, MENU, SOUS_TITRE, DESCRIPTION, DEPUIS, PIED, BLOCS :
mêmes blocs dans les 4 langues) et codes.py (CODES), une ligne dans GUIDES, une page dans sitemap.xml ; images dans yopd/guides/img/.
Blocs : ('h2', titre, ancre), ('p', texte), ('ol' | 'ul', [textes]), ('tip', texte), ('att', texte), ('code', clé de CODES),
('img', fichier de yopd/guides/img/, légende), et ('ordres',) pour la table des ordres du guide des scripts.
Mise en forme des textes : **gras**, `code`, [texte](guide:autre_guide) ou [texte](https://...), {N:nom français} = le nom exact d'un
bouton de YopD, lu dans <dossier>/noms.json, que le script refait depuis bin/Data/Yop/langues/ quand on lui donne le clone de YopD
(un nom inconnu arrête le script).
Textes de l'accueil de YopD : ACCUEIL ci-dessous. Le nombre de projets en ligne est lu dans yopd/projets.json.
"""
import html, importlib.util, json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
SITE = 'https://zinzin66.github.io/Yop2d-web/'
DISCORD = 'https://discord.gg/nHqCcqHZNQ'
LANGUES = ['fr', 'en', 'pt', 'ru']
NOMS_LANGUES = {'fr': 'Français', 'en': 'English', 'pt': 'Português', 'ru': 'Русский'}

# (nom de la page, dossier des textes) : l'ordre du menu « Aides »
GUIDES = [
    ('scripts', 'guide_scripts_yopd'),
    ('noeud-script', 'guide_noeud_script_yopd'),
]

ACCUEIL = {
 'fr': {
  'titre': "YopD, le prochain Yop2D", 'aides': "Aides", 'retour': "Yop2D",
  'description': "YopD est la prochaine version de Yop2D, en test : créer des jeux 2D et 3D sur tablette et téléphone, avec des nœuds. Ses aides et ses guides.",
  'accroche': "La prochaine version de Yop2D, en cours de test",
  'intro': "YopD garde l'esprit de Yop2D : on crée des jeux sur sa tablette ou son téléphone en reliant des **nœuds**, sans rien programmer. Il est construit sur un moteur plus léger, pensé aussi pour les appareils modestes.",
  'liste_titre': "Ce qu'il sait déjà faire",
  'liste': ["Des jeux en **2D et en 3D**, avec un éditeur de terrain 3D.",
            "Des **nœuds** pour tout, et des nœuds verts pour les valeurs : rien à taper.",
            "Un mode **Novel** pour raconter des histoires à choix.",
            "Des **scripts Lua** pour ceux qui veulent aller plus loin (facultatifs).",
            "L'import des projets du Yop2D actuel.",
            "{n} projets à ouvrir depuis l'onglet « En ligne » de son accueil.",
            "4 langues pour l'instant : français, anglais, portugais, russe."],
  'test': "YopD est essayé en ce moment par un groupe de testeurs, et il change presque chaque jour. Pour suivre son avancée ou poser une question : [le Discord de Yop2D](%s)." % DISCORD,
  'aides_titre': "Les aides de YopD", 'aides_plus': "D'autres aides arrivent petit à petit.",
  'pied': "YopD · par le développeur de Yop2D"},
 'en': {
  'titre': "YopD, the next Yop2D", 'aides': "Help", 'retour': "Yop2D",
  'description': "YopD is the next version of Yop2D, in testing: make 2D and 3D games on a tablet or phone, with nodes. Its help pages and guides.",
  'accroche': "The next version of Yop2D, currently in testing",
  'intro': "YopD keeps the spirit of Yop2D: you make games on your tablet or phone by connecting **nodes**, without programming. It is built on a lighter engine, designed for modest devices too.",
  'liste_titre': "What it can already do",
  'liste': ["**2D and 3D** games, with a 3D terrain editor.",
            "**Nodes** for everything, and green nodes for values: nothing to type.",
            "A **Novel** mode to tell stories with choices.",
            "**Lua scripts** for those who want to go further (optional).",
            "Import of projects made with the current Yop2D.",
            "{n} projects to open from the “Online” tab of its home screen.",
            "4 languages for now: French, English, Portuguese, Russian."],
  'test': "YopD is being tried right now by a group of testers, and it changes almost every day. To follow its progress or ask a question: [the Yop2D Discord](%s)." % DISCORD,
  'aides_titre': "YopD help pages", 'aides_plus': "More help pages are coming little by little.",
  'pied': "YopD · by the Yop2D developer"},
 'pt': {
  'titre': "YopD, o próximo Yop2D", 'aides': "Ajuda", 'retour': "Yop2D",
  'description': "YopD é a próxima versão do Yop2D, em teste: criar jogos 2D e 3D no tablet ou no celular, com nós. Suas páginas de ajuda e guias.",
  'accroche': "A próxima versão do Yop2D, em fase de teste",
  'intro': "O YopD mantém o espírito do Yop2D: você cria jogos no tablet ou no celular ligando **nós**, sem programar. Ele é construído sobre um motor mais leve, pensado também para aparelhos modestos.",
  'liste_titre': "O que ele já sabe fazer",
  'liste': ["Jogos em **2D e 3D**, com um editor de terreno 3D.",
            "**Nós** para tudo, e nós verdes para os valores: nada para digitar.",
            "Um modo **Novel** para contar histórias com escolhas.",
            "**Scripts Lua** para quem quer ir mais longe (opcionais).",
            "Importação dos projetos do Yop2D atual.",
            "{n} projetos para abrir pela aba “Online” da tela inicial.",
            "4 idiomas por enquanto: francês, inglês, português, russo."],
  'test': "O YopD está sendo testado agora por um grupo de testadores e muda quase todos os dias. Para acompanhar o progresso ou fazer uma pergunta: [o Discord do Yop2D](%s)." % DISCORD,
  'aides_titre': "Ajuda do YopD", 'aides_plus': "Outras páginas de ajuda chegam aos poucos.",
  'pied': "YopD · pelo desenvolvedor do Yop2D"},
 'ru': {
  'titre': "YopD — следующий Yop2D", 'aides': "Помощь", 'retour': "Yop2D",
  'description': "YopD — следующая версия Yop2D, сейчас в тестировании: создавать 2D- и 3D-игры на планшете или телефоне с помощью узлов. Справка и руководства.",
  'accroche': "Следующая версия Yop2D, сейчас в тестировании",
  'intro': "YopD сохраняет дух Yop2D: игры создаются на планшете или телефоне соединением **узлов**, без программирования. Он построен на более лёгком движке, рассчитанном и на скромные устройства.",
  'liste_titre': "Что он уже умеет",
  'liste': ["Игры в **2D и 3D**, с редактором 3D-ландшафта.",
            "**Узлы** для всего и зелёные узлы для значений: ничего не нужно печатать.",
            "Режим **Novel**, чтобы рассказывать истории с выбором.",
            "**Скрипты Lua** для тех, кто хочет большего (по желанию).",
            "Импорт проектов из нынешнего Yop2D.",
            "{n} проектов можно открыть на вкладке «Онлайн» главного экрана.",
            "Пока 4 языка: французский, английский, португальский, русский."],
  'test': "Сейчас YopD пробует группа тестировщиков, и он меняется почти каждый день. Чтобы следить за новостями или задать вопрос: [Discord Yop2D](%s)." % DISCORD,
  'aides_titre': "Справка YopD", 'aides_plus': "Новые страницы справки будут появляться понемногу.",
  'pied': "YopD · от разработчика Yop2D"},
}

STYLE = '''.yopd-barre { position: sticky; top: 0; z-index: 10; display: flex; align-items: center; gap: 0.8rem; flex-wrap: wrap;
 padding: 0.5rem 1rem; background: #11151b; border-bottom: 1px solid var(--bordure); }
.yopd-barre .marque { display: flex; align-items: center; text-decoration: none; }
.yopd-barre .marque img { height: 30px; width: auto; }
.yopd-barre .retour { margin-left: auto; font-size: 0.9rem; }
.yopd-barre details { position: relative; }
.yopd-barre summary { list-style: none; cursor: pointer; padding: 0.3rem 0.9rem; border: 1px solid var(--bordure); border-radius: 999px;
 font-weight: 600; color: var(--text); }
.yopd-barre summary::-webkit-details-marker { display: none; }
.yopd-barre details[open] summary { border-color: var(--teal); color: var(--teal); }
.yopd-barre .liste { position: absolute; left: 0; top: calc(100% + 6px); min-width: 260px; max-width: 86vw; background: var(--card);
 border: 1px solid var(--bordure); border-radius: 10px; padding: 0.4rem; box-shadow: 0 8px 24px rgba(0,0,0,0.5); }
.yopd-barre .liste a { display: block; padding: 0.5rem 0.7rem; border-radius: 6px; text-decoration: none; color: var(--text); }
.yopd-barre .liste a:hover, .yopd-barre .liste a.ici { background: var(--survol); color: var(--teal); }
.logo-yopd { display: block; max-width: min(420px, 90%); height: auto; margin: 0 auto 0.6rem; }
.cartes { display: grid; gap: 0.8rem; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); margin-top: 1rem; }
.cartes a { display: block; background: var(--card); border: 1px solid var(--bordure); border-radius: 10px; padding: 0.9rem 1rem;
 text-decoration: none; color: var(--text-dim); }
.cartes a:hover { border-color: var(--teal); }
.cartes b { display: block; color: var(--teal); margin-bottom: 0.3rem; }
pre { background: #10182c; color: #ffd98a; border: 1px solid #2c3a5e; border-radius: 8px; padding: 12px 14px; overflow-x: auto;
 font-size: 0.95em; line-height: 1.45; direction: ltr; text-align: left; }
pre code { background: none; border: 0; padding: 0; color: inherit; font-size: 1em; }
table.ordres { width: 100%; border-collapse: collapse; margin: 12px 0 24px; }
table.ordres th { text-align: left; padding: 6px 8px; border-bottom: 2px solid #2c3a5e; }
table.ordres td { padding: 6px 8px; border-bottom: 1px solid #2c3a5e; vertical-align: top; }
table.ordres td:first-child { white-space: nowrap; }
table.ordres tr.titre td { font-weight: bold; padding-top: 16px; border-bottom: 2px solid #2c3a5e; }
@media (max-width: 640px) { table.ordres td:first-child { white-space: normal; } }'''


def charger(dossier, nom):
    """Charge outils/<dossier>/<nom>.py sous un nom unique (plusieurs guides ont un fr.py)."""
    chemin_py = os.path.join(ICI, dossier, nom + '.py')
    spec = importlib.util.spec_from_file_location('%s_%s' % (dossier, nom), chemin_py)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def page_accueil(langue):
    return 'yopd/index.html' if langue == 'fr' else 'yopd/%s/index.html' % langue


def page_guide(guide, langue):
    return 'yopd/guides/%s.html' % guide if langue == 'fr' else 'yopd/guides/%s/%s.html' % (langue, guide)


def relatif(depuis, vers):
    return os.path.relpath(os.path.join(RACINE, vers), os.path.dirname(os.path.join(RACINE, depuis)))


def lire_noms(dossier, clone):
    fichier = os.path.join(ICI, dossier, 'noms.json')
    noms = json.load(open(fichier, encoding='utf-8')) if os.path.exists(fichier) else {}
    if clone:
        voulus = set()
        for langue in LANGUES:
            texte = open(os.path.join(ICI, dossier, langue + '.py'), encoding='utf-8').read()
            voulus.update(re.findall(r'\{N:([^}]+)\}', texte))
        for langue in LANGUES[1:]:
            table = json.load(open(os.path.join(clone, 'bin/Data/Yop/langues/%s.json' % langue), encoding='utf-8'))
            noms[langue] = {n: table[n] for n in sorted(voulus) if n in table}
        open(fichier, 'w', encoding='utf-8').write(json.dumps(noms, ensure_ascii=False, indent=1, sort_keys=True) + '\n')
    return noms


def forme(texte, langue, ici, noms=None):
    """Mise en forme d'un texte ; `ici` = chemin de la page, pour les liens (guide:x)."""
    def nom(m):
        fr = m.group(1)
        if langue == 'fr':
            return fr
        if noms is None or fr not in noms.get(langue, {}):
            sys.exit('Nom de YopD inconnu en %s : « %s » (relancer avec le clone de YopD)' % (langue, fr))
        return noms[langue][fr]
    texte = html.escape(re.sub(r'\{N:([^}]+)\}', nom, texte), quote=False)

    def lien(m):
        cible = m.group(2)
        if cible.startswith('guide:'):
            guide = cible[6:]
            if guide not in dict(GUIDES):
                sys.exit('Lien vers un guide inconnu : %s' % guide)
            cible = relatif(ici, page_guide(guide, langue))
        return '<a href="%s">%s</a>' % (cible, m.group(1))
    texte = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lien, texte)
    texte = re.sub(r'`([^`]+)`', r'<code>\1</code>', texte)
    return re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', texte)


def textes_guides(langue):
    return [(guide, charger(dossier, langue)) for guide, dossier in GUIDES]


def debut(langue, ici, titre, description, adresses, haut, actuel):
    """En-tête HTML + barre YopD (logo, menu « Aides », retour à Yop2D). adresses = {langue: page} ; actuel = guide ouvert ou None."""
    a = ACCUEIL[langue]
    s = ['<!DOCTYPE html>', '<html lang="%s">' % langue, '<head>', '<meta charset="UTF-8">',
         '<meta name="viewport" content="width=device-width, initial-scale=1.0">',
         '<title>%s</title>' % html.escape(titre),
         '<meta name="description" content="%s">' % html.escape(description),
         '<link rel="canonical" href="%s">' % (SITE + adresses[langue]),
         '<meta property="og:title" content="%s">' % html.escape(titre),
         '<meta property="og:description" content="%s">' % html.escape(description),
         '<meta property="og:image" content="%syopd/logo_yopd.png">' % SITE]
    s += ['<link rel="alternate" hreflang="%s" href="%s">' % (l, SITE + adresses[l]) for l in LANGUES]
    s += ['<link rel="icon" href="%s">' % relatif(ici, 'yopd/logo_yopd.png'),
          '<link rel="stylesheet" href="%sguides/guide.css">' % haut, '<style>', STYLE, '</style>', '</head>', '<body>']
    liens = []
    for guide, t in textes_guides(langue):
        cible = relatif(ici, page_guide(guide, langue))
        classe = ' class="ici" aria-current="page"' if guide == actuel else ''
        liens.append('<a href="%s"%s>%s</a>' % (cible, classe, html.escape(getattr(t, 'MENU', t.TITRE))))
    accueil_yop2d = haut + ('index.html' if langue == 'en' else langue + '/index.html')
    s += ['<nav class="yopd-barre" aria-label="YopD">',
          '<a class="marque" href="%s"><img src="%s" alt="YopD" width="90" height="30"></a>'
          % (relatif(ici, page_accueil(langue)), relatif(ici, 'yopd/logo_yopd.png')),
          '<details><summary>%s ▾</summary><div class="liste">' % html.escape(a['aides']), *liens, '</div></details>',
          '<a class="retour" href="%s">← %s</a>' % (accueil_yop2d, html.escape(a['retour'])), '</nav>']
    return s


def ligne_langues(langue, ici, adresses):
    return '<p class="langues">' + ' · '.join(
        '<strong>%s</strong>' % NOMS_LANGUES[l] if l == langue else
        '<a href="%s" hreflang="%s">%s</a>' % (relatif(ici, adresses[l]), l, NOMS_LANGUES[l]) for l in LANGUES) + '</p>'


def faire_accueil(langue, nb_projets):
    a = ACCUEIL[langue]
    ici = page_accueil(langue)
    adresses = {l: page_accueil(l) for l in LANGUES}
    haut = '../' if langue == 'fr' else '../../'
    f = lambda texte: forme(texte, langue, ici)
    s = debut(langue, ici, a['titre'], a['description'], adresses, haut, None)
    s += ['<header>', '<img class="logo-yopd" src="%s" alt="YopD" width="720" height="239">' % relatif(ici, 'yopd/logo_yopd.png'),
          '<p>%s</p>' % html.escape(a['accroche']), ligne_langues(langue, ici, adresses), '</header>', '<main>',
          '<p>%s</p>' % f(a['intro']),
          '<h2>%s</h2>' % html.escape(a['liste_titre']),
          '<div class="method"><ul>' + ''.join('<li>%s</li>' % f(x.replace('{n}', str(nb_projets))) for x in a['liste']) + '</ul></div>',
          '<p class="tip">🧪 %s</p>' % f(a['test']),
          '<h2 id="aides">%s</h2>' % html.escape(a['aides_titre']), '<div class="cartes">']
    for guide, t in textes_guides(langue):
        s.append('<a href="%s"><b>%s</b>%s</a>' % (relatif(ici, page_guide(guide, langue)), html.escape(t.TITRE), html.escape(t.DESCRIPTION)))
    s += ['</div>', '<p>%s</p>' % html.escape(a['aides_plus']), '</main>', '<footer>%s</footer>' % html.escape(a['pied']), '</body>', '</html>', '']
    return '\n'.join(s)


def faire_guide(guide, dossier, langue, noms, codes):
    t = charger(dossier, langue)
    ici = page_guide(guide, langue)
    adresses = {l: page_guide(guide, l) for l in LANGUES}
    haut = '../../' if langue == 'fr' else '../../../'
    f = lambda texte: forme(texte, langue, ici, noms)
    s = debut(langue, ici, '%s | YopD' % t.TITRE, t.DESCRIPTION, adresses, haut, guide)
    s += ['<header>', '<h1>%s</h1>' % html.escape(t.TITRE), '<p>%s</p>' % html.escape(t.SOUS_TITRE),
          ligne_langues(langue, ici, adresses), '</header>', '<main>', '<p class="depuis">%s</p>' % f(t.DEPUIS)]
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
            s.append('<p class="tip attention">⚠️ %s</p>' % f(bloc[1]))
        elif sorte == 'code':
            s.append('<pre><code>%s</code></pre>' % html.escape(codes.CODES[bloc[1]], quote=False))
        elif sorte == 'img':
            fichier = os.path.join(RACINE, 'yopd/guides/img', bloc[1])
            if not os.path.exists(fichier):
                sys.exit('Image manquante : yopd/guides/img/%s' % bloc[1])
            legende = f(bloc[2])
            s.append('<figure class="capture"><img src="%s" alt="%s" loading="lazy"><figcaption>%s</figcaption></figure>'
                     % (relatif(ici, 'yopd/guides/img/' + bloc[1]), html.escape(re.sub('<[^>]+>', '', legende)), legende))
        elif sorte == 'ordres':
            s.append('<table class="ordres"><tr><th>%s</th><th>%s</th></tr>' % tuple(html.escape(x) for x in t.TABLE))
            for ordre, cle in codes.ORDRES:
                if ordre == 't':
                    s.append('<tr class="titre"><td colspan="2">%s</td></tr>' % f(t.ORDRES[cle]))
                else:
                    s.append('<tr><td><code>%s</code></td><td>%s</td></tr>' % (html.escape(ordre, quote=False), f(t.ORDRES[cle])))
            s.append('</table>')
        else:
            sys.exit('%s/%s.py : bloc inconnu %r' % (dossier, langue, sorte))
    s += ['</main>', '<footer>%s</footer>' % html.escape(t.PIED), '</body>', '</html>', '']
    return '\n'.join(s)


def ecrire(chemin, texte):
    sortie = os.path.join(RACINE, chemin)
    os.makedirs(os.path.dirname(sortie), exist_ok=True)
    open(sortie, 'w', encoding='utf-8').write(texte)
    print(chemin)


def main():
    clone = sys.argv[1] if len(sys.argv) > 1 else None
    nb_projets = len(json.load(open(os.path.join(RACINE, 'yopd/projets.json'), encoding='utf-8'))['projets'])
    for guide, dossier in GUIDES:
        noms = lire_noms(dossier, clone)
        codes = charger(dossier, 'codes')
        formes = None
        for langue in LANGUES:
            t = charger(dossier, langue)
            f_blocs = [(b[0], len(b[1]) if b[0] in ('ol', 'ul') else (b[1] if b[0] in ('code', 'img') else b[2] if b[0] == 'h2' else 0))
                       for b in t.BLOCS]
            if formes is None:
                formes = f_blocs
            elif f_blocs != formes:
                sys.exit('%s/%s.py : les blocs ne sont pas les mêmes que dans fr.py' % (dossier, langue))
            if hasattr(codes, 'ORDRES'):
                manque = [c for o, c in codes.ORDRES if c not in t.ORDRES]
                if manque:
                    sys.exit('%s/%s.py : explications manquantes : %s' % (dossier, langue, ', '.join(manque)))
            ecrire(page_guide(guide, langue), faire_guide(guide, dossier, langue, noms, codes))
    for langue in LANGUES:
        ecrire(page_accueil(langue), faire_accueil(langue, nb_projets))


if __name__ == '__main__':
    main()
