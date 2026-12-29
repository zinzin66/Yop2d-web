#!/usr/bin/env python3
"""Fabrique la partie YopNext du site : la page d'accueil de YopNext (yopd/index.html en français, yopd/<langue>/index.html) et ses guides
(yopd/guides/<guide>.html en français, yopd/guides/<langue>/<guide>.html), dans les 13 langues de YopNext (6 jusqu'au 22/12/2026 ; + es, de, it, id, tr, ar, fa).

    python3 outils/generer_yopd.py [clone de YopNext]

Chaque page a la même barre en haut : « YopNext » (retour à l'accueil de YopNext), le menu déroulant « Aides » (la liste GUIDES ci-dessous,
dans cet ordre) et « Yop2D » (accueil du site).
NOUVEAU GUIDE = un dossier outils/<dossier>/ avec un fichier par langue de LANGUES (fr.py, en.py... : TITRE, MENU, SOUS_TITRE, DESCRIPTION, DEPUIS, PIED, BLOCS :
mêmes blocs dans toutes les langues) et codes.py (CODES), une ligne dans GUIDES, une page dans sitemap.xml ; images dans yopd/guides/img/.
Blocs : ('h2', titre, ancre), ('p', texte), ('video', id YouTube, légende), ('ol' | 'ul', [textes]), ('tip', texte), ('att', texte), ('code', clé de CODES),
('img', fichier de yopd/guides/img/, légende ; {langue} dans le nom = une image par langue), ('table', [entêtes], [[cellules], ...]) (première colonne en gras),
et ('ordres',) pour la table des ordres du guide des scripts.
Mise en forme des textes : **gras**, `code`, [texte](guide:autre_guide) ou [texte](https://...), {N:nom français} (ou {N:clé|texte montré en français}) = le nom exact d'un
bouton de YopNext, lu dans <dossier>/noms.json, que le script refait depuis bin/Data/Yop/langues/ quand on lui donne le clone de YopNext
(un nom inconnu arrête le script).
Page « Tous les nœuds » : outils/generer_noeuds_yopd.py (lancé à la fin aussi).
Page de recherche « Je veux faire… » : outils/generer_recherche_yopd.py (lancé à la fin).
Textes de l'accueil de YopNext : outils/accueil_yopd.py. Le nombre de projets en ligne est lu dans yopd/projets.json.
"""
import html, importlib.util, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
SITE = 'https://zinzin66.github.io/Yop2d-web/'
LANGUES = ['fr', 'en', 'es', 'de', 'it', 'pt', 'ru', 'id', 'tr', 'zh', 'ja', 'ar', 'fa']   # langues des guides = celles de YopNext
# la page d'accueil de YopNext : les 12 langues du site (21/12/2026, décision de l'utilisateur) + le turc (22/12/2026)
LANGUES_ACCUEIL = LANGUES
SANS_YOP2D = ('tr',)   # langues que l'accueil de Yop2D n'a pas : « ← Yop2D » va vers l'anglais
RTL = ('ar', 'fa')
LANGUES_RECHERCHE = LANGUES   # la page « Je veux faire… » (generer_recherche_yopd.py)
NOMS_LANGUES = {'fr': 'Français', 'en': 'English', 'es': 'Español', 'de': 'Deutsch', 'it': 'Italiano', 'pt': 'Português',
                'ru': 'Русский', 'zh': '中文', 'ja': '日本語', 'ar': 'العربية', 'fa': 'فارسی', 'id': 'Bahasa Indonesia', 'tr': 'Türkçe'}

# (nom de la page, dossier des textes) : l'ordre du menu « Aides »
GUIDES = [
    ('accueil', 'guide_accueil_yopd'),
    ('bases', 'guide_bases_yopd'),
    ('essentiel', 'guide_essentiel_yopd'),
    ('scripts', 'guide_scripts_yopd'),
    ('noeud-script', 'guide_noeud_script_yopd'),
    ('novel', 'guide_novel_yopd'),
    ('portrait', 'guide_portrait_yopd'),
    ('musique', 'guide_musique_yopd'),
    ('bruitages', 'guide_bruitages_yopd'),
    ('langue', 'guide_langue_yopd'),
    ('particules', 'guide_particules_yopd'),
    ('animation', 'guide_animation_yopd'),
    ('animation-3d', 'guide_animation3d_yopd'),
    ('texte', 'guide_texte_yopd'),
    ('titres', 'guide_titres_yopd'),
    ('retouche', 'guide_retouche_yopd'),
    ('prefab', 'guide_prefab_yopd'),
    ('objet', 'guide_objet_yopd'),
    ('comportement', 'guide_comportement_yopd'),
    ('zone', 'guide_zone_yopd'),
    ('variables', 'guide_variables_yopd'),
    ('scene', 'guide_scene_yopd'),
    ('camera-3d', 'guide_camera3d_yopd'),
    ('bandeau', 'guide_bandeau_yopd'),
    ('voiture', 'guide_voiture_yopd'),
    ('grille', 'guide_grille_yopd'),
    ('lumieres', 'guide_lumieres_yopd'),
    ('prendre', 'guide_prendre_yopd'),
    ('interface', 'guide_interface_yopd'),
    ('projet', 'guide_projet_yopd'),
    ('pc', 'guide_pc_yopd'),
]

from accueil_yopd import ACCUEIL, VIDEO, NOUVEAU, PORTRAIT, TELECHARGER, PC, CONTINUER, EVOLUE, REMPLACE, RENOMME   # textes de la page d'accueil de YopNext
from themes_yopd import AIDES, FICHES, THEMES, verifier   # menus déroulants par thème

# Boutons « Télécharger l'essai » (24/12/2026 ; Windows et compteurs le 25/12). Les fichiers sont dans les « Releases » de CE dépôt (Yop2d-web), jamais
# dans celles de zinzin66/yop2d (Yop2D y cherche ses mises à jour). Android : FICHIER_APK dans la version « latest » ; Windows : FICHIER_PC dans une
# version « pre-release » (sinon le lien « latest » d'Android casse). Le petit programme de la page demande à GitHub, pour chaque fichier, le numéro
# de l'essai (le plus grand des numéros lus dans le NOM et dans l'étiquette de la version : « yopd-259 », « essai 11 »), la bonne adresse et le nombre de
# téléchargements (toutes les versions additionnées). Fichier absent = bouton caché. ATTENTION : remplacer le fichier d'une version remet SON
# compteur à zéro chez GitHub ; faire une NOUVELLE version à chaque essai garde le total.
DEPOT_APK = 'zinzin66/Yop2d-web'
FICHIER_APK = 'YopNext.apk'
FICHIER_PC = 'YopNext-Windows.zip'
# Anciens noms (jusqu'à l'essai 287, l'appli s'appelait Yop\u0044) : leurs téléchargements comptent encore, et le bouton marche tant que la version au nouveau nom n'est pas publiée.
ANCIENS = {FICHIER_APK: 'Yop\u0044.apk', FICHIER_PC: 'Yop\u0044-Windows.zip'}
TELECHARGEMENT = 'https://github.com/%s/releases/latest/download/%s' % (DEPOT_APK, FICHIER_APK)
TELECHARGEMENT_PC = 'https://github.com/%s/releases/download/yopnext-windows/%s' % (DEPOT_APK, FICHIER_PC)
SCRIPT_APK = '''<script>
fetch('https://api.github.com/repos/%s/releases?per_page=100').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (liste) {
  function numero(texte) { var m = (texte || '').match(/(?:yopnext|yopd|essai|version|windows)[ -]*(\\d+)/i); return m ? +m[1] : 0; }
  document.querySelectorAll('#essai [data-fichier]').forEach(function (bloc) {
    var total = 0, dernier = null;
    liste.forEach(function (v) {
      if (v.draft) return;
      v.assets.forEach(function (a) {
        if (a.name !== bloc.dataset.fichier && a.name !== bloc.dataset.ancien) return;
        total += a.download_count;
        var n = Math.max(numero(v.name), numero(v.tag_name));
        if (!dernier || n > dernier.n) dernier = { n: n, lien: a.browser_download_url };
      });
    });
    if (!dernier) { bloc.hidden = true; return; }
    bloc.querySelector('.bouton').href = dernier.lien;
    bloc.querySelector('.numero').textContent = dernier.n ? bloc.dataset.nom + ' ' + dernier.n : '';
    bloc.querySelector('.point').hidden = !dernier.n;
    bloc.querySelector('.total').textContent = total.toLocaleString(document.documentElement.lang);
    bloc.querySelector('.infos').hidden = false;
  });
}).catch(function () {});
</script>''' % DEPOT_APK


def bouton_essai(nom, adresse, fichier, compteur):
    return ('<div class="choix" data-fichier="%s" data-ancien="%s" data-nom="%s"><a class="bouton" href="%s">%s</a><p class="infos" hidden><bdi class="numero"></bdi>'
            '<span class="point"> · </span>%s : <bdi class="total"></bdi></p></div>' % (fichier, ANCIENS[fichier], 'YopNext PC' if fichier == FICHIER_PC else 'YopNext', adresse, nom, html.escape(compteur)))


STYLE = '''.essai { text-align: center; margin: 1.4rem 0; scroll-margin-top: 7rem; }
.essai .titre { margin: 0 0 0.7rem; font-size: 1.15rem; font-weight: 700; color: var(--text); }
.essai .boutons { display: flex; flex-wrap: wrap; justify-content: center; gap: 1rem 1.4rem; }
.essai .bouton { display: inline-block; padding: 0.8rem 1.6rem; border-radius: 999px; background: var(--teal); color: #10141a; font-weight: 700;
 font-size: 1.1rem; text-decoration: none; }
.essai .bouton:hover { filter: brightness(1.1); }
.essai .infos { margin: 0.6rem 0 0; font-weight: 600; color: var(--text); }
.essai .note { margin: 0.4rem 0 0; font-size: 0.9rem; color: var(--text-dim); }
.yopd-barre { position: sticky; top: 0; z-index: 10; display: flex; align-items: center; gap: 0.8rem; flex-wrap: wrap;
 padding: 0.5rem 1rem; background: #11151b; border-bottom: 1px solid var(--bordure); }
.yopd-barre .marque { display: flex; align-items: center; text-decoration: none; }
.yopd-barre .marque img { height: 36px; width: auto; }
.yopd-barre .retour { margin-left: auto; font-size: 0.9rem; }
.yopd-barre details { position: relative; }
.yopd-barre summary { list-style: none; cursor: pointer; padding: 0.3rem 0.9rem; border: 1px solid var(--bordure); border-radius: 999px;
 font-weight: 600; color: var(--text); }
.yopd-barre .liste details summary, .yopd-barre details[open] .liste details summary { border: 0; border-radius: 6px; padding: 0.6rem 0.7rem; color: var(--text); }
.yopd-barre .liste details[open] summary { color: var(--ambre) !important; }
.yopd-barre .liste details a { margin-inline-start: 1.2rem; }
.yopd-barre .liste summary::after, .themes summary::after { content: '▾'; float: inline-end; color: var(--teal); }
.yopd-barre .liste details[open] summary::after, .themes details[open] summary::after { content: '▴'; }
.themes { margin: 1rem 0 1.6rem; scroll-margin-top: 5rem; }
.themes details { background: var(--card); border: 1px solid var(--bordure); border-radius: 10px; margin-bottom: 0.6rem; }
.themes summary { list-style: none; cursor: pointer; padding: 0.9rem 1rem; font-size: 1.1rem; font-weight: 700; color: var(--text); }
.themes summary::-webkit-details-marker { display: none; }
.themes details[open] { border-color: var(--teal); }
.themes details[open] summary { color: var(--ambre); border-bottom: 1px solid var(--bordure); }
.themes a { display: block; padding: 0.75rem 1rem; text-decoration: none; color: var(--teal); border-bottom: 1px solid var(--bordure); }
.themes a:last-child { border-bottom: 0; }
.themes a:hover { background: var(--survol); }
.themes a b { display: block; }
.themes a span { color: var(--text-dim); font-size: 0.93rem; }
.theme-titre { font-size: 1.5rem; font-weight: 700; color: var(--text) !important; margin: 3rem 0 0; }
.remonter { position: fixed; bottom: 1rem; inset-inline-end: 1rem; z-index: 9; width: 3rem; height: 3rem; line-height: 3rem; text-align: center;
 border-radius: 50%; background: var(--teal); color: #10141a !important; font-size: 1.4rem; font-weight: 700; text-decoration: none; }
.yopd-barre summary::-webkit-details-marker { display: none; }
.yopd-barre details[open] summary { border-color: var(--teal); color: var(--teal); }
.yopd-barre .chercher { padding: 0.3rem 0.9rem; border: 1px solid var(--bordure); border-radius: 999px; text-decoration: none; color: var(--text); font-weight: 600; }
.yopd-barre .chercher[aria-current] { border-color: var(--teal); color: var(--teal); }
.yopd-barre .liste { position: absolute; left: 0; top: calc(100% + 6px); min-width: 260px; max-width: 86vw; background: var(--card);
 max-height: 75vh; overflow-y: auto; width: 340px;
 border: 1px solid var(--bordure); border-radius: 10px; padding: 0.4rem; box-shadow: 0 8px 24px rgba(0,0,0,0.5); }
.yopd-barre .liste a { display: block; padding: 0.5rem 0.7rem; border-radius: 6px; text-decoration: none; color: var(--text); }
.yopd-barre .liste a:hover, .yopd-barre .liste a.ici { background: var(--survol); color: var(--teal); }
.accroche { font-size: 1.15rem; color: var(--text) !important; }
.bloc-yopd { background: linear-gradient(160deg, #262d38, #1c2129); border: 1px solid var(--bordure); border-radius: 14px;
 padding: 1.2rem 1.4rem; margin-top: 1.6rem; }
.bloc-yopd h2 { margin-top: 0; border: 0; font-size: 1.35rem; }
.bloc-yopd .icone { font-size: 1.6rem; margin-right: 0.4rem; }
.bloc-yopd ul { padding-left: 1.2rem; margin-bottom: 0; }
.bloc-yopd li { margin-bottom: 0.45rem; }
.renpy { font-style: italic; color: var(--text-dim); border-left: 3px solid var(--teal); padding-left: 0.9rem; margin-top: 1rem; }
.titre-yopd { font-size: 1.35rem; margin: 0 0 0.5rem; }
.presente { font-size: 1.08rem; }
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
table.fiche td:first-child { font-weight: bold; white-space: normal; }
table.ordres tr.titre td { font-weight: bold; padding-top: 16px; border-bottom: 2px solid #2c3a5e; }
html[dir="rtl"] .bloc-yopd ul { padding-left: 0; padding-right: 1.2rem; }
html[dir="rtl"] .bloc-yopd .icone { margin-right: 0; margin-left: 0.4rem; }
html[dir="rtl"] .renpy { border-left: 0; border-right: 3px solid var(--teal); padding-left: 0; padding-right: 0.9rem; }
html[dir="rtl"] .yopd-barre .retour { margin-left: 0; margin-right: auto; }
html[dir="rtl"] .yopd-barre .liste { left: auto; right: 0; }
html[dir="rtl"] code { direction: ltr; unicode-bidi: isolate; display: inline-block; }
html[dir="rtl"] table.ordres th { text-align: right; }
html[dir="rtl"] code { direction: ltr; unicode-bidi: isolate; }
html[dir="rtl"] .tip { border-left: 0; border-right: 4px solid var(--ambre); }
main [id] { scroll-margin-top: 5rem; }
@media (max-width: 640px) { .yopd-barre > details { position: static; } .yopd-barre .liste, html[dir="rtl"] .yopd-barre .liste { left: 0.5rem; right: 0.5rem; width: auto; max-width: none; }
  main [id], .themes, .essai { scroll-margin-top: 7rem; }
  table.ordres td:first-child { white-space: normal; }
  table.fiche { font-size: 0.86em; } table.fiche td, table.fiche th { padding: 6px 5px; overflow-wrap: anywhere; hyphens: auto; } }'''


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


def page_recherche(langue):
    return 'yopd/recherche.html' if langue == 'fr' else 'yopd/%s/recherche.html' % langue


def relatif(depuis, vers):
    return os.path.relpath(os.path.join(RACINE, vers), os.path.dirname(os.path.join(RACINE, depuis)))


def lire_noms(dossier, clone):
    fichier = os.path.join(ICI, dossier, 'noms.json')
    noms = json.load(open(fichier, encoding='utf-8')) if os.path.exists(fichier) else {}
    if clone:
        voulus = set()
        for langue in LANGUES:
            texte = open(os.path.join(ICI, dossier, langue + '.py'), encoding='utf-8').read()
            voulus.update(n.split('|')[0] for n in re.findall(r'\{N:([^}]+)\}', texte))
        for langue in LANGUES[1:]:
            table = json.load(open(os.path.join(clone, 'bin/Data/Yop/langues/%s.json' % langue), encoding='utf-8'))
            noms[langue] = {n: table[n] for n in sorted(voulus) if n in table}
        open(fichier, 'w', encoding='utf-8').write(json.dumps(noms, ensure_ascii=False, indent=1, sort_keys=True) + '\n')
    return noms


def forme(texte, langue, ici, noms=None):
    """Mise en forme d'un texte ; `ici` = chemin de la page, pour les liens (guide:x)."""
    def nom(m):
        fr, _, montre_fr = m.group(1).partition('|')   # {N:clé|texte} : le français montre « texte » (ex. {N:Suite de la scène|Suite})
        if langue == 'fr':
            return montre_fr or fr
        if noms is None or fr not in noms.get(langue, {}):
            sys.exit('Nom de YopNext inconnu en %s : « %s » (relancer avec le clone de YopNext)' % (langue, fr))
        return noms[langue][fr]
    texte = html.escape(re.sub(r'\{N:([^}]+)\}', nom, texte), quote=False)

    def lien(m):
        cible = m.group(2)
        if cible.startswith('guide:'):
            guide, _, ancre = cible[6:].partition('#')   # (guide:autre#partie) : droit à une partie de l'aide
            if guide not in dict(GUIDES):
                sys.exit('Lien vers un guide inconnu : %s' % guide)
            if ancre and ancre not in [b[2] for b in charger(dict(GUIDES)[guide], langue_guides(langue)).BLOCS if b[0] == 'h2']:
                sys.exit("Lien vers une partie inconnue de l'aide %s : %s" % (guide, ancre))
            cible = relatif(ici, page_guide(guide, langue_guides(langue))) + ('#' + ancre if ancre else '')   # pas de guide dans la langue : l'anglais
        elif cible.startswith('accueil:'):   # l'accueil de YopNext dans la même langue, ex. (accueil:essai) = les boutons de téléchargement
            cible = '%s#%s' % (relatif(ici, page_accueil(langue)), cible[8:])
        return '<a href="%s">%s</a>' % (cible, m.group(1))
    texte = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lien, texte)
    texte = re.sub(r'`([^`]+)`', r'<code>\1</code>', texte)
    return re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', texte)


def langue_guides(langue):
    return langue if langue in LANGUES else 'en'


def textes_guides(langue):
    return [(guide, charger(dossier, langue_guides(langue))) for guide, dossier in GUIDES]


def debut(langue, ici, titre, description, adresses, haut, actuel):
    """En-tête HTML + barre YopNext (logo, menu « Aides », retour à Yop2D). adresses = {langue: page} ; actuel = guide ouvert ou None."""
    a = ACCUEIL[langue]
    s = ['<!DOCTYPE html>', '<html lang="%s"%s>' % (langue, ' dir="rtl"' if langue in RTL else ''), '<head>', '<meta charset="UTF-8">',
         '<meta name="viewport" content="width=device-width, initial-scale=1.0">',
         '<title>%s</title>' % html.escape(titre),
         '<meta name="description" content="%s">' % html.escape(description),
         '<link rel="canonical" href="%s">' % (SITE + adresses[langue]),
         '<meta property="og:title" content="%s">' % html.escape(titre),
         '<meta property="og:description" content="%s">' % html.escape(description),
         '<meta property="og:image" content="%syopd/logo_yopnext.png">' % SITE]
    s += ['<link rel="alternate" hreflang="%s" href="%s">' % (l, SITE + adresses[l]) for l in adresses]
    s += ['<link rel="alternate" hreflang="x-default" href="%s">' % (SITE + adresses['en'])]
    s += ['<link rel="icon" href="%s">' % relatif(ici, 'yopd/icone_yopnext.png'),
          '<link rel="stylesheet" href="%sguides/guide.css">' % haut, '<style>', STYLE, '</style>', '</head>', '<body>']
    liens = {'noeuds': ''.join(lien_noeuds(langue, ici, actuel))}
    for guide, t in textes_guides(langue):
        cible = relatif(ici, page_guide(guide, langue_guides(langue)))
        classe = ' class="ici" aria-current="page"' if guide == actuel else ''
        liens[guide] = ('<a href="%s"%s>%s</a>' % (cible, classe, html.escape(getattr(t, 'MENU', t.TITRE))))
    accueil_yop2d = haut + ('index.html' if langue == 'en' or langue in SANS_YOP2D else langue + '/index.html')
    s += ['<nav class="yopd-barre" aria-label="YopNext">',
          '<a class="marque" href="%s"><img src="%s" alt="YopNext" width="67" height="36"></a>'
          % (relatif(ici, page_accueil(langue)), relatif(ici, 'yopd/logo_yopnext_petit.png')),
          '<details><summary>%s ▾</summary><div class="liste">' % html.escape(a['aides']), *menus(langue, AIDES, liens, lambda noms: actuel in noms), '</div></details>',
          *lien_recherche(langue, ici, actuel),
          '<a class="retour" href="%s">← %s</a>' % (accueil_yop2d, html.escape(a['retour'])), '</nav>']
    return s


def menus(langue, liste, liens, ouvert):
    """Un menu déroulant par thème ; liens = {aide ou fiche: '<a…>'} ; ouvert(noms) dit si le thème est déjà déplié."""
    return ['<details%s><summary>%s %s</summary>%s</details>' % (' open' if ouvert(noms) else '', icone, html.escape(THEMES[langue][cle]),
                                                                ''.join(liens[n] for n in noms)) for icone, cle, noms in liste]


def lien_recherche(langue, ici, actuel):
    if langue not in LANGUES_RECHERCHE:
        return []
    from generer_recherche_yopd import TEXTES
    return ['<a class="chercher"%s href="%s">🔍 %s</a>' % (' aria-current="page"' if actuel == 'recherche' else '', relatif(ici, page_recherche(langue)),
                                                          html.escape(TEXTES[langue]['menu']))]


def lien_noeuds(langue, ici, actuel):
    """« Tous les nœuds », 1re ligne du menu « Aides » (generer_noeuds_yopd.py ; page en anglais pour les langues qui ne l'ont pas encore)."""
    from generer_noeuds_yopd import PAGE, langue_noeuds, page
    l = langue_noeuds(langue)
    return ['<a%s href="%s"%s>🧩 %s</a>' % (' class="ici" aria-current="page"' if actuel == 'noeuds' else '', relatif(ici, page(l)),
                                            '' if l == langue else ' lang="en" dir="ltr"', html.escape(PAGE[l]['menu']))]


def carte_noeuds(langue, ici):
    from generer_noeuds_yopd import PAGE, langue_noeuds, page, charger as charger_noeuds
    l = langue_noeuds(langue)
    return ['<a href="%s"%s><b>%s</b><span>%s</span></a>' % (relatif(ici, page(l)), '' if l == langue else ' lang="en" dir="ltr"', html.escape(PAGE[l]['titre']),
                                                  html.escape(PAGE[l]['description'].format(n=len(charger_noeuds()['noeuds']))))]


def carte_recherche(langue, ici):
    """Le grand lien vers « Je veux faire… » sur l'accueil de YopNext."""
    if langue not in LANGUES_RECHERCHE:
        return []
    from generer_recherche_yopd import TEXTES
    t = TEXTES[langue]
    return ['<div class="cartes" style="grid-template-columns:1fr"><a href="%s"><b>🔍 %s</b>%s</a></div>' % (relatif(ici, page_recherche(langue)), html.escape(t['titre']), html.escape(t['sous']))]


def ligne_langues(langue, ici, adresses):
    return '<p class="langues" dir="ltr">' + ' · '.join(
        '<strong>%s</strong>' % NOMS_LANGUES[l] if l == langue else
        '<a href="%s" hreflang="%s">%s</a>' % (relatif(ici, adresses[l]), l, NOMS_LANGUES[l]) for l in adresses) + '</p>'


def isoler(texte, langue):
    """Arabe, persan : « C++ » s'afficherait « ++C » au milieu du texte de droite à gauche : on l'isole (U+2066 … U+2069)."""
    return texte.replace('C++', '\u2066C++\u2069') if langue in RTL else texte


def faire_accueil(langue, nb_projets):
    a = {k: (isoler(v, langue) if isinstance(v, str) else v) for k, v in ACCUEIL[langue].items()}
    a['blocs'] = [(i, isoler(t, langue), isoler(x, langue), [isoler(p, langue) for p in pu]) for i, t, x, pu in a['blocs']]
    ici = page_accueil(langue)
    adresses = {l: page_accueil(l) for l in LANGUES_ACCUEIL}
    haut = '../' if langue == 'fr' else '../../'
    f = lambda texte: forme(texte, langue, ici)
    # Référencement (22/12/2026) : YopNext est un nom neuf ; le titre, la 1re phrase et les données pour les moteurs de recherche disent
    # clairement « YopNext = le nouveau moteur de Yop2D ». La description garde la suite de l'ancienne (après « : »).
    h1, phrase, debut_desc = (isoler(x, langue) for x in NOUVEAU[langue])
    reste = re.split(r'[:：]', a['description'], maxsplit=1)[1]
    description = debut_desc + ('：' if langue in ('zh', 'ja') else ' :' if langue == 'fr' else ':') + reste
    s = debut(langue, ici, h1, description, adresses, haut, None)
    donnees = {'@context': 'https://schema.org', '@type': 'SoftwareApplication', 'name': 'YopNext', 'alternateName': 'Yop\u0044', 'url': SITE + ici,
               'description': NOUVEAU[langue][1], 'inLanguage': langue, 'applicationCategory': 'DeveloperApplication',
               'operatingSystem': 'Android, Windows 10, Windows 11', 'image': SITE + 'yopd/logo_yopnext.png',
               'isBasedOn': {'@type': 'SoftwareApplication', 'name': 'Yop2D', 'url': SITE}}
    s.insert(s.index('</head>'), '<script type="application/ld+json">%s</script>'
             % json.dumps(donnees, ensure_ascii=False).replace('</', '<\\/'))
    s += ['<header>', '<img class="logo-yopd" src="%s" alt="YopNext" width="840" height="451">' % relatif(ici, 'yopd/logo_yopnext.png'),
          '<h1 class="titre-yopd">%s</h1>' % html.escape(h1),
          '<p class="accroche">%s</p>' % html.escape(a['accroche']), ligne_langues(langue, ici, adresses), '</header>', '<main>',
          '<p class="presente"><strong>%s</strong></p>' % html.escape(phrase), '<p>%s</p>' % f(a['intro'])]
    bouton, compteur, note = TELECHARGER[langue]
    s += ['<div class="essai" id="essai">', '<p class="titre">⬇ %s</p>' % html.escape(bouton), '<div class="boutons">',
          bouton_essai('🤖 Android', TELECHARGEMENT, FICHIER_APK, compteur),
          bouton_essai('💻 Windows', TELECHARGEMENT_PC, FICHIER_PC, compteur), '</div>',
          '<p class="note">%s</p>' % f(note), '</div>', SCRIPT_APK, '<p class="tip">%s</p>' % f(PC[langue]),
          '<p class="tip" id="yopd">🏷️ <strong>%s</strong> %s</p>' % tuple(html.escape(x) for x in RENOMME[langue]),
          '<p class="tip">🔄 <strong>%s</strong> %s</p>' % tuple(html.escape(x) for x in REMPLACE[langue])]
    # Commencer sur PC, continuer sur tablette (textes CONTINUER de accueil_yopd.py) : 2e bloc, après « ⚡ ».
    titre_c, texte_c, puces_c, lien_c = CONTINUER[langue]
    continuer = ['<section class="bloc-yopd" id="continuer">', '<h2><span class="icone" aria-hidden="true">🔁</span>%s</h2>' % html.escape(titre_c),
                 '<p>%s</p>' % f(texte_c), '<ul>' + ''.join('<li>%s</li>' % f(x) for x in puces_c) + '</ul>',
                 '<p><a href="%s#passer">👉 %s</a></p>' % (relatif(ici, page_guide('pc', langue_guides(langue))), html.escape(lien_c)), '</section>']
    for icone, titre_bloc, texte, puces in a['blocs']:
        s += ['<section class="bloc-yopd">', '<h2><span class="icone" aria-hidden="true">%s</span>%s</h2>' % (icone, html.escape(titre_bloc)),
              '<p>%s</p>' % f(texte), '<ul>' + ''.join('<li>%s</li>' % f(x) for x in puces) + '</ul>']
        if icone == '⚡' and VIDEO:
            s.append('<figure class="video"><div class="video-cadre"><iframe src="https://www.youtube-nocookie.com/embed/%s" title="%s" '
                     'loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen>'
                     '</iframe></div><figcaption>%s</figcaption></figure>' % (VIDEO, html.escape(a['video']), html.escape(a['video'])))
        if icone == '📖':
            s.append('<p class="renpy">%s</p>' % f(a['renpy']))
        s.append('</section>')
        if icone == '⚡':
            s += continuer
    # 3e bloc : le portrait animé (capture + lien vers l'aide), textes PORTRAIT de accueil_yopd.py.
    titre_p, texte_p, puces_p, legende_p, lien_p = PORTRAIT[langue]
    s += ['<section class="bloc-yopd">', '<h2><span class="icone" aria-hidden="true">🎭</span>%s</h2>' % html.escape(isoler(titre_p, langue)),
          '<p>%s</p>' % f(texte_p), '<ul>' + ''.join('<li>%s</li>' % f(x) for x in puces_p) + '</ul>',
          '<figure class="capture"><img src="%s" alt="%s" loading="lazy"><figcaption>%s</figcaption></figure>'
          % (relatif(ici, 'yopd/guides/img/portrait_5.jpg'), html.escape(legende_p), html.escape(legende_p)),
          '<p><a href="%s">👉 %s</a></p>' % (relatif(ici, page_guide('portrait', langue_guides(langue))), html.escape(lien_p)), '</section>']
    s += ['<h2>%s</h2>' % html.escape(a['toujours_titre']),
          '<div class="method"><ul>' + ''.join('<li>%s</li>' % f(x.replace('{n}', str(nb_projets))) for x in a['toujours']) + '</ul></div>',
          '<p class="tip">🧪 %s</p>' % f(a['test']),
          '<h2 id="aides">%s</h2>' % html.escape(a['aides_titre']), *carte_recherche(langue, ici)]
    liens = {'noeuds': ''.join(carte_noeuds(langue, ici))}
    for guide, t in textes_guides(langue):
        liens[guide] = ('<a href="%s"><b>%s</b><span>%s</span></a>' % (relatif(ici, page_guide(guide, langue_guides(langue))), html.escape(t.TITRE), html.escape(t.DESCRIPTION)))
    s += ['<div class="themes">', *menus(langue, AIDES, liens, lambda noms: 'accueil' in noms), '</div>', '<p>%s</p>' % html.escape(a['aides_plus']), '</main>', '<footer>%s</footer>' % html.escape(a['pied']), '</body>', '</html>', '']
    return '\n'.join(s)


def faire_guide(guide, dossier, langue, noms, codes):
    t = charger(dossier, langue)
    ici = page_guide(guide, langue)
    adresses = {l: page_guide(guide, l) for l in LANGUES}
    haut = '../../' if langue == 'fr' else '../../../'
    f = lambda texte: forme(texte, langue, ici, noms)
    s = debut(langue, ici, '%s | YopNext' % t.TITRE, t.DESCRIPTION, adresses, haut, guide)
    s += ['<header>', '<h1>%s</h1>' % html.escape(t.TITRE), '<p>%s</p>' % html.escape(t.SOUS_TITRE),
          ligne_langues(langue, ici, adresses), '</header>', '<main>', '<p class="depuis">%s</p>' % f(t.DEPUIS)]
    blocs = t.BLOCS
    if guide == 'bases':   # les mini fiches sont rangées par thème (themes_yopd.py), le sommaire est fabriqué ici
        debuts = [i for i, b in enumerate(blocs) if b[0] == 'h2'] + [len(blocs)]
        fiches = {blocs[i][2]: blocs[i:j] for i, j in zip(debuts, debuts[1:])}
        verifier(FICHES, fiches, 'FICHES')
        s += ['<div class="themes" id="themes">',
              *menus(langue, FICHES, {n: '<a href="#%s">%s</a>' % (n, f(b[0][1])) for n, b in fiches.items()}, lambda noms: 'deplacer-bouton' in noms), '</div>',
              '<a class="remonter" href="#themes" aria-label="%s">↑</a>' % html.escape(t.TITRE)]
        blocs = blocs[:debuts[0]]
        for icone, cle, noms_fiches in FICHES:
            blocs = blocs + [('theme', icone, cle)] + [b for n in noms_fiches for b in fiches[n]]
    for bloc in blocs:
        sorte = bloc[0]
        if sorte == 'theme':
            s.append('<p class="theme-titre">%s %s</p>' % (bloc[1], html.escape(THEMES[langue][bloc[2]])))
            continue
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
            image = bloc[1].replace('{langue}', langue)   # une photo par langue (guide « bases »)
            fichier = os.path.join(RACINE, 'yopd/guides/img', image)
            if not os.path.exists(fichier):
                sys.exit('Image manquante : yopd/guides/img/%s' % image)
            legende = f(bloc[2])
            # Une capture « debout » (plus haute que large) ne prend pas toute la largeur : elle serait immense sur ordinateur.
            debout = ''
            try:
                from PIL import Image
                with Image.open(fichier) as im:
                    if im.height > im.width:
                        debout = ' style="max-width:360px"'
            except ImportError:
                pass
            s.append('<figure class="capture"%s><img src="%s" alt="%s" loading="lazy"><figcaption>%s</figcaption></figure>'
                     % (debout, relatif(ici, 'yopd/guides/img/' + image), html.escape(re.sub('<[^>]+>', '', legende)), legende))
        elif sorte == 'video':   # ('video', identifiant YouTube, légende)
            s.append('<figure class="video"><div class="video-cadre"><iframe src="https://www.youtube-nocookie.com/embed/%s" title="%s" '
                     'loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen>'
                     '</iframe></div><figcaption>%s</figcaption></figure>' % (bloc[1], html.escape(re.sub('<[^>]+>', '', f(bloc[2]))), f(bloc[2])))
        elif sorte == 'table':   # ('table', [entêtes], [[cellules], ...]) : la fiche « L'essentiel à savoir »
            s.append('<table class="ordres fiche"><tr>%s</tr>' % ''.join('<th>%s</th>' % f(x) for x in bloc[1]))
            for ligne in bloc[2]:
                s.append('<tr>%s</tr>' % ''.join('<td>%s</td>' % f(x) for x in ligne))
            s.append('</table>')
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
    s.append('<p class="tip">🚀 %s</p>' % f(EVOLUE[langue]))
    s += ['</main>', '<footer>%s</footer>' % html.escape(t.PIED), '</body>', '</html>', '']
    return '\n'.join(s)


def ecrire(chemin, texte):
    sortie = os.path.join(RACINE, chemin)
    os.makedirs(os.path.dirname(sortie), exist_ok=True)
    open(sortie, 'w', encoding='utf-8').write(texte)
    print(chemin)


def main():
    verifier(AIDES, ['noeuds'] + [g for g, _ in GUIDES], 'AIDES')
    clone = sys.argv[1] if len(sys.argv) > 1 else None
    nb_projets = len(json.load(open(os.path.join(RACINE, 'yopd/projets.json'), encoding='utf-8'))['projets'])
    for guide, dossier in GUIDES:
        noms = lire_noms(dossier, clone)
        codes = charger(dossier, 'codes')
        formes = None
        for langue in LANGUES:
            t = charger(dossier, langue)
            f_blocs = [(b[0], len(b[1]) if b[0] in ('ol', 'ul') else [len(b[1])] + [len(x) for x in b[2]] if b[0] == 'table' else (b[1] if b[0] in ('code', 'img') else b[2] if b[0] == 'h2' else 0))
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
    for langue in LANGUES_ACCUEIL:
        ecrire(page_accueil(langue), faire_accueil(langue, nb_projets))
    from generer_noeuds_yopd import faire_noeuds   # la page « Tous les nœuds »
    faire_noeuds(clone)
    from generer_recherche_yopd import faire_recherche   # la page « Je veux faire… »
    faire_recherche(clone)


if __name__ == '__main__':
    main()
