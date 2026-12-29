#!/usr/bin/env python3
"""Construit les pages des guides (guides/*.html) dans les 9 langues.

Sources : guides/source/<guide>/<langue>.json (un fichier par guide et par langue).
Les noms de nœuds, de réglages et de boutons viennent du moteur (comme pour l'onglet Nœuds) :
  {{id}}        nom exact du nœud (clé du catalogue ou classe d'événement), sans guillemets
  {{lang:cle}}  texte exact d'une clé des fichiers de langue du moteur, sans guillemets
  [[id]] / [[lang:cle]]  pareil, entre les guillemets de la langue
Mise en forme dans les textes : **gras**, `code`, [texte](lien) ; un lien (guide:sauter) vise un autre guide.

Résultat :
  - français : guides/<guide>.html ; autres langues : guides/<langue>/<guide>.html
  - aide/guides/<langue>/NN-<guide>.json (fiches de l'onglet Guides de aide.html)
  - guides/index.html (français) et guides/<langue>/index.html : page « Tous les guides »
  - guides/move-character.html : redirection vers guides/en/deplacer-personnage.html

Utilisation :
  python3 outils/generer_guides.py /chemin/vers/yop2d
"""
import html
import importlib.util
import json
import os
import re
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://zinzin66.github.io/Yop2d-web/"
# pages de questions de Yop2D Next (04/12/2026, outils/fiches_next/construire9.py), en fin de liste
PAGES_QUESTIONS = ["questions-interface", "questions-blueprint", "questions-objets", "questions-comportement", "questions-personnage", "questions-ennemis", "questions-variables", "questions-scenes", "questions-sons", "questions-images", "questions-effets", "questions-physique", "questions-3d", "questions-histoires", "questions-puzzles", "questions-export"]
GUIDES = ["plateforme", "deplacer-personnage", "sauter", "comportements", "pieces-score", "vie-game-over", "casse-briques", "pong", "tower-defense", "jeu-tactique", "niveau-suivant", "particules-effets", "lumieres", "histoire-choix", "prefabs", "musique", "atelier-personnage", "capteurs", "deux-joueurs", "jeu-web", "interface-demarrage", "interface-editeur", "interface-assets", "interface-bibliotheque", "interface-comportement", "interface-mouvement", "interface-blueprint", "aide-ia", "glossaire", "depannage", "faire-curseur", "faire-score", "faire-changer-scene", "faire-interrupteur", "faire-pause", "faire-barre-vie", "faire-minuteur", "faire-camera", "faire-animations", "faire-sauter-bouton", "faire-patrouille", "faire-poursuite", "faire-tirer", "faire-bruitage", "faire-musique", "faire-sauvegarde", "faire-gagner", "faire-perdre", "faire-vies", "faire-niveau-suivant", "faire-apparitions", "faire-fleches", "faire-garder-ecran", "faire-vue-dessus", "faire-cle-porte", "faire-glisser", "faire-plateforme-mobile", "faire-chute", "faire-cacher-montrer", "faire-parler", "faire-question", "faire-langues", "faire-ecran-titre", "faire-transition", "faire-reglages", "faire-explosion", "faire-trembler", "faire-nuit-lampe", "faire-apk", "faire-jeu-web", "faire-icone", "faire-hauteur-saut", "faire-tableau-produits", "ou-trouver", "differences", "faire-plusieurs-objets", "faire-variable", "faire-sur-quoi", "faire-choisir-comportement"] + PAGES_QUESTIONS + ["faire-bord-a-bord"]   # nouvelle fiche : TOUJOURS à la fin (sinon aide/guides est renuméroté)

spec = importlib.util.spec_from_file_location("gen", os.path.join(RACINE, "outils", "generer_aide_noeuds.py"))
gen = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gen)
# Arabe (bêta, 08/11/2026) : ajouté ici seulement, les pages des nœuds restent en anglais pour l'arabe.
if "ar" not in gen.LANGUES: gen.LANGUES.append("ar")
gen.GUILLEMETS["ar"] = ("«", "»")
LANGUES = gen.LANGUES
RTL = ["ar"]

NOMS_LANGUES = {"fr": "Français", "en": "English", "es": "Español", "de": "Deutsch", "it": "Italiano",
                "pt": "Português", "ru": "Русский", "zh": "中文", "ja": "日本語", "ar": "العربية"}
UI = {
    "fr": dict(noeuds="Référence des nœuds", sous_titre="Guide débutant · sans code", besoin="Il te faut :", precedent="←", suivant="Guide suivant :",
               tous="Tous les guides", pied="Yop2D, moteur de jeu 2D gratuit et sans code pour Android", site="Site officiel",
               outil="Yop2D (moteur de jeu 2D sans code pour Android)"),
    "en": dict(noeuds="Node reference", sous_titre="Beginner guide · no code", besoin="You need:", precedent="←", suivant="Next guide:",
               tous="All guides", pied="Yop2D, free no-code 2D game engine for Android", site="Official website",
               outil="Yop2D (no-code 2D game engine for Android)"),
    "es": dict(noeuds="Referencia de nodos", sous_titre="Guía para principiantes · sin código", besoin="Necesitas:", precedent="←", suivant="Siguiente guía:",
               tous="Todas las guías", pied="Yop2D, motor de juegos 2D gratuito y sin código para Android", site="Sitio oficial",
               outil="Yop2D (motor de juegos 2D sin código para Android)"),
    "de": dict(noeuds="Knotenreferenz", sous_titre="Anleitung für Einsteiger · ohne Code", besoin="Du brauchst:", precedent="←", suivant="Nächste Anleitung:",
               tous="Alle Anleitungen", pied="Yop2D, kostenlose 2D-Spiel-Engine ohne Code für Android", site="Offizielle Website",
               outil="Yop2D (2D-Spiel-Engine ohne Code für Android)"),
    "it": dict(noeuds="Riferimento dei nodi", sous_titre="Guida per principianti · senza codice", besoin="Ti serve:", precedent="←", suivant="Guida successiva:",
               tous="Tutte le guide", pied="Yop2D, motore di gioco 2D gratuito e senza codice per Android", site="Sito ufficiale",
               outil="Yop2D (motore di gioco 2D senza codice per Android)"),
    "pt": dict(noeuds="Referência de nós", sous_titre="Guia para iniciantes · sem código", besoin="Você precisa de:", precedent="←", suivant="Próximo guia:",
               tous="Todos os guias", pied="Yop2D, motor de jogos 2D gratuito e sem código para Android", site="Site oficial",
               outil="Yop2D (motor de jogos 2D sem código para Android)"),
    "ru": dict(noeuds="Справочник узлов", sous_titre="Руководство для новичков · без кода", besoin="Тебе понадобится:", precedent="←", suivant="Следующее руководство:",
               tous="Все руководства", pied="Yop2D — бесплатный 2D-движок без кода для Android", site="Официальный сайт",
               outil="Yop2D (2D-движок без кода для Android)"),
    "zh": dict(noeuds="节点参考", sous_titre="新手教程 · 无需代码", besoin="你需要：", precedent="←", suivant="下一篇：",
               tous="全部教程", pied="Yop2D，免费、无需代码的 Android 2D 游戏引擎", site="官方网站",
               outil="Yop2D（无需代码的 Android 2D 游戏引擎）"),
    "ja": dict(noeuds="ノードリファレンス", sous_titre="初心者ガイド · コード不要", besoin="用意するもの：", precedent="←", suivant="次のガイド：",
               tous="すべてのガイド", pied="Yop2D、Android 向けの無料・コード不要の 2D ゲームエンジン", site="公式サイト",
               outil="Yop2D（Android 向けのコード不要 2D ゲームエンジン）"),
    "ar": dict(noeuds="مرجع العقد", sous_titre="دليل للمبتدئين · بلا برمجة", besoin="ما تحتاجه:", precedent="→", suivant="الدليل التالي:",
               tous="كل الأدلة", pied="Yop2D، محرك ألعاب ثنائية الأبعاد مجاني وبلا برمجة لأندرويد", site="الموقع الرسمي",
               outil="Yop2D (محرك ألعاب ثنائية الأبعاد بلا برمجة لأندرويد)"),
}

# Page « Tous les guides » : titre (balise title), introduction, bouton de lecture, téléchargement
TOUS = {
    "fr": ("Tous les guides Yop2D pour débuter | Créer un jeu sans code sur Android",
           "Guides pas à pas pour créer ton premier jeu 2D avec Yop2D, sans code, sur tablette ou téléphone Android : déplacer un personnage, sauter, score, vies, niveaux.",
           "Des guides pas à pas pour créer ton premier jeu avec Yop2D, sans écrire de code. Suis-les dans l'ordre : chaque guide réutilise ce que tu as appris dans le précédent.",
           "Lire le guide", "Télécharger Yop2D"),
    "en": ("All Yop2D beginner guides | Make a game without code on Android",
           "Step-by-step guides to make your first 2D game with Yop2D, without code, on an Android tablet or phone: move a character, jump, score, health, levels.",
           "Step-by-step guides to make your first game with Yop2D, without writing code. Follow them in order: each guide builds on what you learned in the previous one.",
           "Read the guide", "Download Yop2D"),
    "es": ("Todas las guías de Yop2D para principiantes | Crea un juego sin código en Android",
           "Guías paso a paso para crear tu primer juego 2D con Yop2D, sin código, en una tableta o un móvil Android: mover un personaje, saltar, puntuación, vidas, niveles.",
           "Guías paso a paso para crear tu primer juego con Yop2D, sin escribir código. Síguelas en orden: cada guía aprovecha lo que aprendiste en la anterior.",
           "Leer la guía", "Descargar Yop2D"),
    "de": ("Alle Yop2D-Anleitungen für Einsteiger | Ein Spiel ohne Code auf Android erstellen",
           "Schritt-für-Schritt-Anleitungen für dein erstes 2D-Spiel mit Yop2D, ohne Code, auf einem Android-Tablet oder -Handy: Figur bewegen, springen, Punkte, Leben, Levels.",
           "Schritt-für-Schritt-Anleitungen für dein erstes Spiel mit Yop2D, ganz ohne Code. Folge ihnen der Reihe nach: Jede Anleitung baut auf der vorherigen auf.",
           "Anleitung lesen", "Yop2D herunterladen"),
    "it": ("Tutte le guide Yop2D per principianti | Creare un gioco senza codice su Android",
           "Guide passo passo per creare il tuo primo gioco 2D con Yop2D, senza codice, su tablet o telefono Android: muovere un personaggio, saltare, punteggio, vite, livelli.",
           "Guide passo passo per creare il tuo primo gioco con Yop2D, senza scrivere codice. Seguile in ordine: ogni guida riprende quello che hai imparato nella precedente.",
           "Leggi la guida", "Scarica Yop2D"),
    "pt": ("Todos os guias do Yop2D para iniciantes | Crie um jogo sem código no Android",
           "Guias passo a passo para criar seu primeiro jogo 2D com o Yop2D, sem código, no tablet ou celular Android: mover um personagem, pular, pontuação, vidas, fases.",
           "Guias passo a passo para criar seu primeiro jogo com o Yop2D, sem escrever código. Siga-os em ordem: cada guia aproveita o que você aprendeu no anterior.",
           "Ler o guia", "Baixar o Yop2D"),
    "ru": ("Все руководства Yop2D для начинающих | Игра без кода на Android",
           "Пошаговые руководства: первая 2D-игра в Yop2D без кода на Android-планшете или телефоне — движение персонажа, прыжок, очки, здоровье, уровни.",
           "Пошаговые руководства, чтобы сделать первую игру в Yop2D, не написав ни строчки кода. Проходите их по порядку: каждое опирается на предыдущее.",
           "Читать руководство", "Скачать Yop2D"),
    "zh": ("Yop2D 全部新手教程 | 在安卓上无需代码制作游戏",
           "分步教程：用 Yop2D 在安卓平板或手机上无需代码制作你的第一个 2D 游戏——移动角色、跳跃、得分、生命值、关卡。",
           "分步教程，教你用 Yop2D 制作第一个游戏，完全不用写代码。建议按顺序学习：每篇教程都会用到上一篇学过的内容。",
           "阅读教程", "下载 Yop2D"),
    "ja": ("Yop2D 初心者ガイド一覧 | Android でコードなしのゲーム作り",
           "Yop2D で、Android のタブレットやスマホを使ってコードなしで初めての 2D ゲームを作るためのステップごとのガイド：キャラクターの移動、ジャンプ、スコア、ライフ、レベル。",
           "コードを書かずに Yop2D で初めてのゲームを作るための、ステップごとのガイドです。順番に進めてください。どのガイドも前のガイドで学んだことを使います。",
           "ガイドを読む", "Yop2D をダウンロード"),
    "ar": ("كل أدلة Yop2D للمبتدئين | اصنع لعبة بلا برمجة على أندرويد",
           "أدلة خطوة بخطوة لصنع لعبتك ثنائية الأبعاد الأولى بـ Yop2D، بلا برمجة، على جهاز أندرويد لوحي أو هاتف: تحريك شخصية، قفز، نقاط، صحة، مستويات.",
           "أدلة خطوة بخطوة لصنع لعبتك الأولى بـ Yop2D دون كتابة شيفرة. اتبعها بالترتيب: يبني كل دليل على ما تعلمته في السابق.",
           "اقرأ الدليل", "نزّل Yop2D"),
}


# Fiches « Comment faire » écrites pour Yop2D Next (01/12/2026) : "next": true dans la source
FICHE_NEXT = {
    "fr": "Fiche écrite pour Yop2D Next, une ancienne version de test remplacée par YopNext, le successeur de Yop2D. L'idée reste la même dans Yop2D, mais certains boutons ou nœuds peuvent être différents ou absents.",
    "en": "Written for Yop2D Next, an earlier test version replaced by YopNext, the successor to Yop2D. The idea is the same in Yop2D, but some buttons or nodes may be different or missing.",
    "es": "Ficha escrita para Yop2D Next, una antigua versión de prueba reemplazada por YopNext, el sucesor de Yop2D. La idea es la misma en Yop2D, pero algunos botones o nodos pueden ser diferentes o no estar.",
    "de": "Geschrieben für Yop2D Next, eine frühere Testversion, die durch YopNext, den Nachfolger von Yop2D, ersetzt wurde. In Yop2D ist die Idee dieselbe, aber manche Schaltflächen oder Knoten können anders sein oder fehlen.",
    "it": "Scheda scritta per Yop2D Next, una vecchia versione di prova sostituita da YopNext, il successore di Yop2D. In Yop2D l'idea è la stessa, ma alcuni pulsanti o nodi possono essere diversi o mancare.",
    "pt": "Ficha escrita para o Yop2D Next, uma antiga versão de teste substituída pelo YopNext, o sucessor do Yop2D. No Yop2D a ideia é a mesma, mas alguns botões ou nós podem ser diferentes ou não existir.",
    "ru": "Написано для Yop2D Next, прежней тестовой версии, которую заменил YopNext, преемник Yop2D. В Yop2D идея та же, но некоторые кнопки или узлы могут отличаться или отсутствовать.",
    "zh": "本教程为 Yop2D Next 编写，这是已被 YopNext（Yop2D 的继任者）取代的旧测试版。在 Yop2D 中思路相同，但有些按钮或节点可能不同或没有。",
    "ja": "Yop2D Next（Yop2D の後継である YopNext に置き換えられた以前のテスト版）向けに書かれたものです。Yop2D でも考え方は同じですが、一部のボタンやノードは違っていたり、なかったりします。",
    "ar": "كُتبت هذه البطاقة لـ Yop2D Next، وهو إصدار تجريبي سابق حلّ محلّه YopNext، خليفة Yop2D. الفكرة نفسها في Yop2D، لكن بعض الأزرار أو العقد قد تكون مختلفة أو غير موجودة.",
}


def lien_yopnext(texte, langue):
    from yopnext import adresse
    return texte.replace("YopNext", '<a href="%s">YopNext</a>' % adresse(langue), 1)


# lien vers la page « Comment faire ? » (outils/generer_comment_faire.py) : en tête de « Tous les guides » et sur chaque fiche
COMMENT_FAIRE = {"fr": "Comment faire ? Toutes les fiches courtes, avec une recherche", "en": "How do I…? All short recipes, with a search",
                 "es": "¿Cómo se hace? Todas las fichas cortas, con buscador", "de": "Wie geht das? Alle kurzen Anleitungen, mit Suche",
                 "it": "Come si fa? Tutte le schede brevi, con ricerca", "pt": "Como fazer? Todas as fichas curtas, com busca",
                 "ru": "Как сделать? Все короткие инструкции, с поиском", "zh": "怎么做？所有简短教程，可搜索",
                 "ja": "どうやるの？かんたんレシピ全部（検索つき）", "ar": "كيف أفعل؟ كل البطاقات القصيرة، مع بحث"}


def bandeau_version(src, langue):
    """Bandeau « Demande la version N ou plus récente » si le guide porte "depuis": N (build du premier build qui contient la fonction)."""
    if src.get("next"):
        return (f'<p class="depuis">ℹ️ {lien_yopnext(html.escape(FICHE_NEXT[langue]), langue)}</p>\n'
                f'<p>🔍 <a href="comment-faire.html">{html.escape(COMMENT_FAIRE[langue])}</a></p>\n')
    depuis = src.get("depuis")
    if not depuis:
        return ""
    return f'<p class="depuis">ℹ️ {html.escape(gen.NOTICE[langue].format(v=depuis))}</p>\n'


def chemin_tous(langue):
    return "guides/index.html" if langue == "fr" else f"guides/{langue}/index.html"


def chemin_page(guide, langue):
    return f"guides/{guide}.html" if langue == "fr" else f"guides/{langue}/{guide}.html"


def lien_relatif(depuis_langue, guide, langue):
    """Lien d'une page de guide (dans la langue depuis_langue) vers un autre guide."""
    cible = chemin_page(guide, langue)[len("guides/"):]
    return cible if depuis_langue == "fr" else "../" + cible


class Rendu:
    def __init__(self, langue, tr, noms_noeuds, sources=None):
        self.l, self.tr, self.noms, self.sources = langue, tr, noms_noeuds, sources

    def nom(self, cle):
        v = self.tr.get(cle[5:], self.l) if cle.startswith("lang:") else self.noms.get(cle, {}).get(self.l)
        if not v:
            raise SystemExit(f"Repère inconnu {cle} ({self.l})")
        return v.strip().strip("[] ")

    def texte(self, t):
        """Texte d'un guide → HTML."""
        o, f = gen.GUILLEMETS[self.l]
        t = re.sub(r"\[\[([^\]]+)\]\]", lambda m: "\x01" + o + self.nom(m.group(1)) + f + "\x02", t)
        t = re.sub(r"\{\{([^}]+)\}\}", lambda m: "\x01" + self.nom(m.group(1)) + "\x02", t)
        t = re.sub(r"«\s*([^»]+?)\s*»", lambda m: o + m.group(1) + f, t)
        # Les noms venus du moteur sont échappés ; le reste aussi, puis on applique la mise en forme.
        morceaux = re.split(r"(\x01[^\x02]*\x02)", t)
        t = "".join(html.escape(m[1:-1], quote=False) if m.startswith("\x01") else html.escape(m, quote=False) for m in morceaux)
        t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
        t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)

        def lien(m):
            cible = m.group(2)
            if cible.startswith("guide:"):
                guide = cible[6:]
                # guide pas encore traduit dans cette langue (arabe) : on renvoie vers la version anglaise
                cible = lien_relatif(self.l, guide, self.l if self.sources is None or (guide, self.l) in self.sources else "en")
            return f'<a href="{cible}">{m.group(1)}</a>'
        return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lien, t)

    def brut(self, t):
        """Texte sans balises (titre, description, données structurées)."""
        return re.sub(r"<[^>]+>", "", self.texte(t)).replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")

    def chaine(self, elements):
        h = ['<div class="chaine">']
        for e in elements:
            if e[0] == "→":
                sortie = f"<em>{self.texte(e[1])}</em> " if len(e) > 1 else ""
                h.append(f'<div class="fleche">{sortie}→</div>')
            else:
                classe = {"ev": " evenement", "cond": " condition", "n": ""}[e[0]]
                sous = f"<span>{self.texte(e[2])}</span>" if len(e) > 2 and e[2] else ""
                h.append(f'<div class="noeud{classe}"><b>{self.texte(e[1])}</b>{sous}</div>')
        h.append("</div>")
        return "\n".join(h)

    def blocs(self, liste):
        h = []
        for b in liste:
            t = b[0]
            if t == "p":
                h.append(f"<p>{self.texte(b[1])}</p>")
            elif t == "h2":
                # ["h2", "titre", "identifiant"] : l'identifiant (facultatif) permet un lien direct page.html#identifiant
                ancre = f' id="{b[2]}"' if len(b) > 2 else ""
                h.append(f"<h2{ancre}>{self.texte(b[1])}</h2>")
            elif t in ("ol", "ul"):
                h.append(f"<{t}>" + "".join(f"<li>{self.texte(x)}</li>" for x in b[1]) + f"</{t}>")
            elif t == "tip":
                h.append(f'<div class="tip">👉 {self.texte(b[1])}</div>')
            elif t == "video":
                # ["video", "identifiant YouTube", "légende"]
                h.append(f'<figure class="video"><div class="video-cadre"><iframe src="https://www.youtube-nocookie.com/embed/{b[1]}" '
                         f'title="{html.escape(self.brut(b[2]))}" loading="lazy" allowfullscreen '
                         f'allow="accelerometer; encrypted-media; gyroscope; picture-in-picture"></iframe></div>'
                         f'<figcaption>{self.texte(b[2])}</figcaption></figure>')
            elif t == "icones":
                # ["icones", [["icone", "Nom", "Explication"], ...]] : images guides/img/<icone>.png
                base = "" if self.l == "fr" else "../"
                h.append('<ul class="btns">' + "".join(
                    f'<li><img src="{base}img/{x[0]}.png" alt="{html.escape(self.brut(x[1]))}" width="52" height="52" loading="lazy">'
                    f'<div><b>{self.texte(x[1])}</b><br>{self.texte(x[2])}</div></li>' for x in b[1]) + "</ul>")
            elif t == "image":
                # ["image", "fichier.png", "texte alternatif", "légende"]
                base = "" if self.l == "fr" else "../"
                h.append(f'<figure class="capture"><a href="{base}img/{b[1]}"><img src="{base}img/{b[1]}" alt="{html.escape(self.brut(b[2]))}" loading="lazy"></a>'
                         f'<figcaption>{self.texte(b[3])}</figcaption></figure>')
            elif t == "legende":
                # ["legende", [["1", "texte"], ...]] : liste de repères numérotés (numéros de la capture)
                h.append('<ol class="legende">' + "".join(
                    f'<li><span class="repere">{x[0]}</span><div>{self.texte(x[1])}</div></li>' for x in b[1]) + "</ol>")
            elif t == "attention":
                h.append(f'<div class="tip attention">⚠️ {self.texte(b[1])}</div>')
            elif t == "chaine":
                h.append(self.chaine(b[1]))
            elif t == "besoin":
                h.append(f'<div class="besoin">\n<b>{UI[self.l]["besoin"]}</b>\n<ul>'
                         + "".join(f"<li>{self.texte(x)}</li>" for x in b[1]) + "</ul>\n</div>")
            elif t == "bloc":
                h.append('<div class="method">\n' + self.blocs(b[1]) + "\n</div>")
            else:
                raise SystemExit(f"Bloc inconnu : {t}")
        return "\n".join(h)


def page(guide, langue, src, sources, r):
    ui = UI[langue]
    base = "" if langue == "fr" else "../"
    # Page d'accueil dans la même langue (anglais : racine du site)
    accueil = base + "../" + ("index.html" if langue == "en" else f"{langue}/index.html")
    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{l}" href="{SITE}{chemin_page(guide, l)}">' for l in LANGUES if (guide, l) in sources)
    langues_liens = " · ".join(
        (f"<strong>{NOMS_LANGUES[l]}</strong>" if l == langue else
         f'<a href="{lien_relatif(langue, guide, l)}" hreflang="{l}">{NOMS_LANGUES[l]}</a>')
        for l in LANGUES if (guide, l) in sources)
    if src.get("etapes"):
        howto = {
            "@context": "https://schema.org", "@type": "HowTo", "name": r.brut(src["h1"]),
            "description": r.brut(src["description"]), "inLanguage": langue,
            "tool": [{"@type": "HowToTool", "name": ui["outil"]}],
            "step": [{"@type": "HowToStep", "name": r.brut(n), "text": r.brut(t)} for n, t in src["etapes"]],
        }
    else:   # page de référence (sans étapes) : article technique
        howto = {
            "@context": "https://schema.org", "@type": "TechArticle", "headline": r.brut(src["h1"]),
            "description": r.brut(src["description"]), "inLanguage": langue,
            "about": {"@type": "SoftwareApplication", "name": "Yop2D"},
        }
    i = GUIDES.index(guide)
    nav = []
    avant = [x for x in GUIDES[:i] if (x, langue) in sources]   # guide pas encore traduit : on saute
    if avant:
        p = avant[-1]
        nav.append(f'<a href="{lien_relatif(langue, p, langue)}">{ui["precedent"]} {html.escape(r.brut(sources[(p, langue)]["carte"][0]))}</a>')
    else:
        nav.append(f'<a href="index.html">{ui["precedent"]} {ui["tous"]}</a>')
    apres = [x for x in GUIDES[i + 1:] if (x, langue) in sources]
    if apres:
        s = apres[0]
        nav.append(f'<a href="{lien_relatif(langue, s, langue)}">{ui["suivant"]} {html.escape(r.brut(sources[(s, langue)]["carte"][0]))} →</a>')
    else:
        nav.append(f'<a href="index.html">{ui["tous"]} →</a>')
    return f"""<!DOCTYPE html>
<html lang="{langue}"{' dir="rtl"' if langue in RTL else ""}>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(r.brut(src["titre_page"]))}</title>
<meta name="description" content="{html.escape(r.brut(src["description"]))}">
<link rel="canonical" href="{SITE}{chemin_page(guide, langue)}">
{alternates}
<link rel="stylesheet" href="{base}guide.css">
<script type="application/ld+json">
{json.dumps(howto, ensure_ascii=False, indent=1)}
</script>
</head>
<body>
<header>
<a href="{accueil}">← Yop2D</a>
<h1>{r.texte(src["h1"])}</h1>
<p>{ui["sous_titre"]}</p>
<p class="langues">{langues_liens}</p>
</header>
<main>
{bandeau_version(src, langue)}{r.blocs(src["blocs"])}

<div class="nav">
{chr(10).join(nav)}
</div>
</main>
<footer>
<p>{ui["pied"]} · <a href="{accueil}">{ui["site"]}</a> · <a href="{base}../noeuds/{langue}.html">{ui["noeuds"]}</a></p>
</footer>
</body>
</html>
"""


def page_tous(langue, sources):
    """Page « Tous les guides » d'une langue (liste des guides dans l'ordre de GUIDES)."""
    ui = UI[langue]
    titre, description, intro, lire, telecharger = TOUS[langue]
    base = "" if langue == "fr" else "../"
    accueil = base + "../" + ("index.html" if langue == "en" else f"{langue}/index.html")
    alternates = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{chemin_tous(l)}">' for l in LANGUES)
    alternates += f'\n<link rel="alternate" hreflang="x-default" href="{SITE}{chemin_tous("en")}">'
    langues_liens = " · ".join(
        f"<strong>{NOMS_LANGUES[l]}</strong>" if l == langue
        else f'<a href="{base}{chemin_tous(l)[len("guides/"):]}" hreflang="{l}">{NOMS_LANGUES[l]}</a>'
        for l in LANGUES)
    cartes, elements = [], []
    for i, g in enumerate([g for g in GUIDES if (g, langue) in sources], 1):
        carte = json.load(open(os.path.join(RACINE, "aide", "guides", langue, f"{GUIDES.index(g) + 1:02d}-{g}.json"), encoding="utf-8"))
        lien = lien_relatif(langue, g, langue)
        etapes = sources[(g, langue)].get("etapes", [])
        liste = ("<ol>" + "".join(f"<li>{html.escape(re.sub(r'<[^>]+>', '', n))}</li>" for n, _ in etapes) + "</ol>") if etapes else ""
        cartes.append(f'''<div class="method carte-guide">
<h2><span class="num">{i}</span> <a href="{lien}">{html.escape(carte["titre"])}</a></h2>
<p>{html.escape(carte["description"])}</p>
{liste}
<p><a href="{lien}"><strong>{lire} →</strong></a></p>
</div>''')
        elements.append({"@type": "ListItem", "position": i, "name": carte["titre"], "url": SITE + chemin_page(g, langue)})
    donnees = {"@context": "https://schema.org", "@type": "ItemList", "name": ui["tous"], "inLanguage": langue,
               "itemListElement": elements}
    return f"""<!DOCTYPE html>
<html lang="{langue}"{' dir="rtl"' if langue in RTL else ""}>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(titre)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{SITE}{chemin_tous(langue)}">
{alternates}
<link rel="stylesheet" href="{base}guide.css">
<style>
.carte-guide {{ margin-top: 1.25rem; }}
.carte-guide h2 {{ margin-top: 0; border: 0; padding: 0; font-size: 1.25rem; }}
.carte-guide h2 a {{ color: var(--ambre); text-decoration: none; }}
.carte-guide ol {{ color: var(--text-dim); margin: 0.5rem 0; }}
.num {{ display: inline-block; min-width: 1.8rem; height: 1.8rem; line-height: 1.8rem; text-align: center; border-radius: 50%; background: var(--teal); color: var(--background); font-size: 1rem; margin-right: 0.3rem; }}
</style>
<script type="application/ld+json">
{json.dumps(donnees, ensure_ascii=False, indent=1)}
</script>
</head>
<body>
<header>
<a href="{accueil}">← Yop2D</a>
<h1>{html.escape(ui["tous"])}</h1>
<p>{ui["sous_titre"]}</p>
<p class="langues">{langues_liens}</p>
</header>
<main>
<p class="depuis">🔍 <a href="comment-faire.html"><b>{html.escape(COMMENT_FAIRE[langue])}</b></a></p>
<p>{html.escape(intro)}</p>
{chr(10).join(cartes)}
<div class="nav">
<a href="{base}../noeuds/{langue}.html">{ui["noeuds"]} →</a>
<a href="https://github.com/zinzin66/yop2d/releases/latest/download/Yop2D.apk">⬇️ {telecharger}</a>
</div>
</main>
<footer>
<p>{ui["pied"]} · <a href="{accueil}">{ui["site"]}</a> · <a href="{base}../noeuds/{langue}.html">{ui["noeuds"]}</a></p>
</footer>
</body>
</html>
"""


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    assets = os.path.join(sys.argv[1], "app", "src", "main", "assets")
    catalogue = gen.lire_json(os.path.join(assets, "catalogue_noeuds.json"))
    tr = gen.Traductions(assets, catalogue)
    noms = {classe: {l: tr.get(cle, l) for l in LANGUES} for cle, classe in gen.EVENEMENTS}
    for n in catalogue["noeuds"]:
        noms[n["cle"]] = {l: tr.get(n.get("nomCle") or "noeud_" + n["cle"], l) for l in LANGUES}

    sources = {}
    for g in GUIDES:
        for l in LANGUES:
            p = os.path.join(RACINE, "guides", "source", g, f"{l}.json")
            if os.path.exists(p):
                sources[(g, l)] = json.load(open(p, encoding="utf-8"))

    for l in LANGUES:
        dossier = os.path.join(RACINE, "aide", "guides", l)
        os.makedirs(dossier, exist_ok=True)
        for f in os.listdir(dossier):
            if f.endswith(".json"):
                os.remove(os.path.join(dossier, f))
    for (g, l), src in sources.items():
        r = Rendu(l, tr, noms, sources)
        sortie = os.path.join(RACINE, chemin_page(g, l))
        os.makedirs(os.path.dirname(sortie), exist_ok=True)
        open(sortie, "w", encoding="utf-8").write(page(g, l, src, sources, r))
        carte = {"titre": r.brut(src["carte"][0]), "description": r.brut(src["carte"][1]), "lien": chemin_page(g, l)}
        with open(os.path.join(RACINE, "aide", "guides", l, f"{GUIDES.index(g) + 1:02d}-{g}.json"), "w", encoding="utf-8") as f:
            json.dump(carte, f, ensure_ascii=False, indent=2)
            f.write("\n")

    for l in LANGUES:
        with open(os.path.join(RACINE, chemin_tous(l)), "w", encoding="utf-8") as f:
            f.write(page_tous(l, sources))

    # Ancienne adresse anglaise du premier guide : redirection.
    open(os.path.join(RACINE, "guides", "move-character.html"), "w", encoding="utf-8").write(
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="UTF-8">\n'
        '<meta http-equiv="refresh" content="0; url=en/deplacer-personnage.html">\n'
        f'<link rel="canonical" href="{SITE}guides/en/deplacer-personnage.html">\n<title>Yop2D</title>\n</head>\n'
        '<body><p><a href="en/deplacer-personnage.html">How to move a character in Yop2D</a></p></body>\n</html>\n')

    manque = [(g, l) for g in GUIDES for l in LANGUES if (g, l) not in sources]
    print(f"{len(sources)} pages générées." + (f" Manquantes : {manque}" if manque else ""))


if __name__ == "__main__":
    main()
