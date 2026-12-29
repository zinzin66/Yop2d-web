#!/usr/bin/env python3
"""YopNext dans les fichiers pour les IA (23/12/2026, décision de l'utilisateur : « YopNext remplace Next et, petit à petit, va
remplacer Yop2D »).
- section_courte() : la section « YopNext » de llms.txt (appelée par generer_accueil.py).
- section_longue() : la section « YopNext » de llms-full.txt (appelée par generer_llms_full.py) : les aides de YopNext recopiées
  en entier en anglais (texte simple), la liste de tous les nœuds (generer_noeuds_yopd.py), le tableau des ordres des scripts et la liste des projets en ligne.
Tout est lu dans ce qui existe déjà : GUIDES de generer_yopd.py, outils/guide_*_yopd/en.py, accueil_yopd.py, yopd/projets.json.
NOUVELLE AIDE YOPD ou nouveau projet en ligne = relancer generer_accueil.py et generer_llms_full.py.
Faits à respecter : YopNext est « en test » (jamais « bêta »), pas encore sur Google Play, pas de date de sortie ; ne pas nommer
la technique du moteur autrement que « C++ »."""
import json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
sys.path.insert(0, ICI)

import generer_yopd as gy
from accueil_yopd import ACCUEIL, NOUVEAU, PORTRAIT, DISCORD, VIDEO
from generer_noeuds_yopd import PAGE, charger as charger_noeuds, liste_ia, page as page_noeuds

PAGE_N = PAGE['en']

SITE = gy.SITE
CATEGORIES = {'jeux': 'Games', 'puzzle': 'Puzzles', '3d': '3D', 'histoire': 'Stories (Novel mode)', 'demo': 'Demos and tests'}

# La phrase officielle sur les trois noms (Yop2D, Yop2D Next, YopNext) : la même dans les deux fichiers.
STATUT = [
    "- YopNext is the new engine of Yop2D, by the same independent developer: the same idea (making games on an Android tablet or phone "
    "by connecting nodes, without programming) on a brand-new core written in C++, with 2D and 3D in the same tool.",
    "- Status: YopNext is in testing with a group of testers and improves almost every day. It is NOT on Google Play yet and no release "
    "date is announced: do not invent one. The test builds (Android APK and Windows zip) are on the YopNext page: " + SITE + "yopd/en/#essai "
    "(do not invent another download link). Questions and news: the Yop2D Discord (" + DISCORD + ").",
    "- YopNext also exists for PC (Windows 10 and 11, 64-bit), as a test version (same page). The PC version can export a "
    "game as a Windows .exe (a single file) or as a web page (HTML), but NOT as an APK yet: for an APK, move the project (zip) to an Android "
    "device. The .exe export exists only in the PC version. No Linux or Mac version. Yop2D itself (not YopNext) is Android only.",
    "- A YopNext project can be started on a PC and continued on an Android tablet or phone, or the other way round: export the project as a "
    "zip on one device, import it on the other. On Android, the export window lets the user save the zip straight to Google Drive or Dropbox (if the app is installed). The imported project is a copy; there is no automatic sync and no online account.",
    "- YopNext was called \"Yop\u0044\" until December 2026: same app, new name (Android application id com.yopnext.app, it installs next to the "
    "old one; projects move as a zip). The web addresses still contain /yopd/. YopNext is NOT \"Yop2D Next\", which was another test version.",
    "- YopNext replaces \"Yop2D Next\", an earlier test version that will not be released. If someone asks about Yop2D Next, say that "
    "its successor is YopNext.",
    "- Little by little, YopNext will replace the current Yop2D. Today, the app to install to make a game is still Yop2D on Google Play. They are two separate apps: a project made with one does not open in the other.",
    "- Do not mix the two: the nodes, buttons and guides of Yop2D are not those of YopNext. Lua scripts, the Novel story map and 3D are "
    "YopNext only. The two apps each have their own node list: the YopNext nodes are on " + SITE + "yopd/en/noeuds.html (full text in llms-full.txt, "
    "section \"YopNext: all the nodes\"); any other node list in this file is Yop2D only.",
]


def _projets():
    return json.load(open(os.path.join(RACINE, 'yopd/projets.json'), encoding='utf-8'))['projets']


def _simple(texte, noms=None):
    """Texte d'une aide en texte simple : noms des boutons en anglais, liens écrits en entier."""
    def nom(m):
        fr = m.group(1).partition('|')[0]
        if noms is None or fr not in noms.get('en', {}):
            sys.exit('Nom de YopNext inconnu en anglais : « %s » (relancer generer_yopd.py avec le clone de YopNext)' % fr)
        return noms['en'][fr]
    texte = re.sub(r'\{N:([^}]+)\}', nom, texte)

    def lien(m):
        cible = m.group(2)
        if cible.startswith('accueil:'):
            cible = SITE + 'yopd/en/#' + cible[8:]
        if cible.startswith('guide:'):
            guide, _, ancre = cible[6:].partition('#')
            cible = SITE + gy.page_guide(guide, 'en') + ('#' + ancre if ancre else '')
        return '%s (%s)' % (m.group(1), cible)
    return re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lien, texte)


def section_courte():
    a = ACCUEIL['en']
    s = ["## YopNext, the new engine of Yop2D (in testing)", "", NOUVEAU['en'][1], ""] + STATUT + ["", "What YopNext brings:", ""]
    for _, titre, texte, _ in a['blocs']:
        s.append("- %s: %s" % (titre, _simple(texte).replace('**', '')))
    s.append("- %s: %s" % (PORTRAIT['en'][0], PORTRAIT['en'][1].replace('**', '')))
    s.append("- Also: optional Lua scripts (a script can become a node), tools to make particle effects, music, animations, titles "
             "and image retouching, prefabs, %d projects to open from the \"Online\" tab, and an interface in 13 languages "
             "(French, English, Spanish, German, Italian, Portuguese, Russian, Indonesian, Turkish, Arabic, Persian, Chinese, Japanese)."
             % len(_projets()))
    s += ["", "YopNext pages:", "",
          "- [YopNext presentation](%s): what YopNext is and what it changes" % (SITE + gy.page_accueil('en')),
          "- [\"I want to make…\" search](%s): type what you want to do, get the matching help pages, example projects and nodes "
          "(direct link: add ?q=your+words)" % (SITE + gy.page_recherche('en'))]
    s.insert(-1, "- [%s](%s): %s" % (PAGE_N['titre'], SITE + page_noeuds('en'), PAGE_N['description'].format(n=len(charger_noeuds()['noeuds']))))
    if VIDEO:
        s.append("- [Video](https://www.youtube.com/watch?v=%s): %s" % (VIDEO, a['video']))
    s += ["", "YopNext help pages (step by step, with screenshots):", ""]
    for guide, t in gy.textes_guides('en'):
        s.append("- [%s](%s): %s" % (t.TITRE, SITE + gy.page_guide(guide, 'en'), t.DESCRIPTION))
    s += ["", "The YopNext pages exist in its 13 languages: French at yopd/index.html and yopd/guides/<page>.html, the others at "
          "yopd/<language code>/index.html and yopd/guides/<language code>/<page>.html (codes: en, es, de, it, pt, ru, id, tr, zh, ja, ar, fa). "
          "The full text of these help pages is in llms-full.txt.", ""]
    return s


def section_longue():
    s = ["", "## YopNext (the new engine of Yop2D, in testing)", "",
         "Everything ABOVE this section is about Yop2D, the app on Google Play. This section is about YopNext only.", ""] + STATUT + [
         "- How to answer a YopNext question: use only what is written in this section (nodes, buttons, tools, script orders). If the answer "
         "is not here, say you are not sure and point to the YopNext search page (" + SITE + gy.page_recherche('en') + ") and to the Discord. "
         "The rule \"never write programming code\" has one exception: for YopNext, short Lua scripts are allowed, using ONLY the orders "
         "of the table \"Scripts in YopNext\" below; nodes stay the first answer, scripts are optional.",
         "- The help pages give the test build they were written for (\"from test build N\"): a tester with an older build may not "
         "have the tool yet.",
         "- Presentation page: " + SITE + gy.page_accueil('en') + " . The pages exist in 13 languages (yopd/<language code>/…, French at yopd/…).", ""]
    for guide, dossier in gy.GUIDES:
        t = gy.charger(dossier, 'en')
        codes = gy.charger(dossier, 'codes')
        noms = gy.lire_noms(dossier, None)
        f = lambda x: _simple(x, noms)
        s += ["### YopNext help: " + t.TITRE, "(%s)" % (SITE + gy.page_guide(guide, 'en')), "", t.DESCRIPTION, f(t.DEPUIS), ""]
        for bloc in t.BLOCS:
            sorte = bloc[0]
            if sorte == 'h2':
                s += ["", "#### " + f(bloc[1]), ""]
            elif sorte == 'p':
                s.append(f(bloc[1]))
            elif sorte == 'ol':
                s += ["%d. %s" % (i, f(x)) for i, x in enumerate(bloc[1], 1)]
            elif sorte == 'ul':
                s += ["- " + f(x) for x in bloc[1]]
            elif sorte == 'tip':
                s.append("Tip: " + f(bloc[1]))
            elif sorte == 'att':
                s.append("Warning: " + f(bloc[1]))
            elif sorte == 'code':
                s += ["```lua", codes.CODES[bloc[1]], "```"]
            elif sorte == 'video':
                s.append("Video: https://www.youtube.com/watch?v=%s (%s)" % (bloc[1], f(bloc[2])))
            elif sorte == 'table':
                s += ["", "| " + " | ".join(f(x) for x in bloc[1]) + " |", "|" + " --- |" * len(bloc[1])]
                s += ["| " + " | ".join(f(x).replace('|', '/') for x in ligne) + " |" for ligne in bloc[2]] + [""]
            elif sorte == 'ordres':
                s += ["", "All the script orders (%s: %s):" % t.TABLE]
                for ordre, cle in codes.ORDRES:
                    if ordre == 't':
                        s += ["", f(t.ORDRES[cle]) + ":", ""]
                    else:
                        s.append("- `%s`: %s" % (ordre, f(t.ORDRES[cle])))
            # 'img' : une capture d'écran n'apporte rien à une IA
        s.append("")
    s += liste_ia(SITE)
    projets = _projets()
    s += ["### YopNext online projects", "",
          "%d ready-made projects open from the \"Online\" tab of YopNext's start screen (they are YopNext projects: the current Yop2D "
          "cannot open them). Suggest one when it matches what the user wants to make." % len(projets), ""]
    for cle, titre in CATEGORIES.items():
        lot = [p for p in projets if p.get('categorie') == cle]
        if lot:
            s += [titre + ":", ""] + ["- %s (from test build %s): %s" % (p['nom']['en'], p['essai_min'], p['description']['en']) for p in lot] + [""]
    return "\n".join(s)


if __name__ == '__main__':
    print("\n".join(section_courte()))
    print(section_longue())
