#!/usr/bin/env python3
"""MUSIQUES TOUTES FAITES (pour l'outil « Créer une musique » de Yop2D Next : à ouvrir et à modifier).

    python3 outils/creer_musiques.py

Écrit musiques/<id>.musique.json (même format que le Yop2D actuel : 4 pistes, des blocs de notes) et musiques/musiques.json
(liste : nom et description en 12 langues, style, tempo, durée, fichier, taille). Les 7 premières sont les musiques déjà composées
pour les jeux et la bibliothèque du Yop2D actuel (outils/modeles/composer_bibliotheque_sons.py, composer_musique.py,
composer_sons_donjon.py, composer_sons_pirate.py du moteur), retranscrites note par note ; les 3 dernières sont nouvelles.
Temps : 1 pas = 1/4 de temps, une mesure = 16 pas. Piste « melodie » / « accords » : piano ou cordes ; « basse » ; « batterie » :
36 grosse caisse, 38 caisse claire, 39 claquement, 42 / 46 charleston fermé / ouvert, 45 tom grave, 48 tom aigu, 49 cymbale.
"""
import json, os

M = 16
SORTIE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "musiques")


class Morceau:
    def __init__(self, ident, bpm, mesures, instruments=("piano", "cordes", "basse", "batterie"), volumes=(1.0, 0.8, 0.9, 0.7)):
        self.id, self.bpm, self.mesures = ident, bpm, mesures
        self.notes = {t: [] for t in ("melodie", "accords", "basse", "batterie")}
        self.instruments = dict(zip(("melodie", "accords", "basse", "batterie"), instruments))
        self.volumes = dict(zip(("melodie", "accords", "basse", "batterie"), volumes))

    def n(self, piste, t, d, h, v=100):
        if 0 <= t < self.mesures * M:
            self.notes[piste].append({"t": int(t), "d": int(max(1, min(d, self.mesures * M - t))), "h": int(h), "v": int(v)})

    def json(self, nom):
        """une seule grande « phrase » par piste (un bloc qui couvre tout le morceau) : on peut la modifier au piano-roll"""
        m = {"nom": nom, "dossier": "", "bpm": self.bpm, "mesures": self.mesures, "boucle": True, "pistes": [], "blocs": []}
        for t in ("melodie", "accords", "basse", "batterie"):
            p = {"type": t, "instrument": self.instruments[t], "volume": self.volumes[t], "placements": []}
            if self.notes[t]:
                bid = "%s_%s" % (self.id, t)
                m["blocs"].append({"id": bid, "nom": NOMS_PISTES[t] + " · " + nom.replace("_", " "), "piste": t,
                                   "mesures": self.mesures, "notes": sorted(self.notes[t], key=lambda x: (x["t"], x["h"]))})
                p["placements"].append({"bloc": bid, "mesure": 0, "volume": 1.0})
            m["pistes"].append(p)
        return m


NOMS_PISTES = {"melodie": "Mélodie", "accords": "Accords", "basse": "Basse", "batterie": "Batterie"}


def calme():
    m = Morceau("calme", 72, 8)
    acc = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]] * 2      # La m, Fa, Do, Sol
    mel = [76, 74, 72, 71, 72, 74, 76, 79, 77, 76, 74, 72, 71, 72, 74, 71]
    for k, a in enumerate(acc):
        o = k * M
        for h in a: m.n("accords", o, M, h, 80)
        m.n("basse", o, M, a[0] - 12)
        for j, h in enumerate([a[0] + 12, a[1] + 12, a[2] + 12, a[1] + 12] * 2): m.n("melodie", o + j * 2, 2, h, 45)
        m.n("melodie", o, 8, mel[(k * 2) % 16], 100)
        m.n("melodie", o + 8, 8, mel[(k * 2 + 1) % 16], 100)
    return m


def action():
    m = Morceau("action", 140, 8)
    basses = [40, 40, 36, 38] * 2                    # Mi m, Mi m, Do, Ré
    acc = {40: [52, 55, 59], 36: [48, 52, 55], 38: [50, 54, 57]}
    riff = [64, 67, 71, 67, 64, 69, 67, 66, 64, 67, 71, 74, 72, 71, 69, 67]
    for k, b in enumerate(basses):
        o = k * M
        for j in range(8):
            m.n("basse", o + j * 2, 2, b + (12 if j % 2 else 0))
            m.n("batterie", o + j * 2, 2, 42, 70 if j % 2 == 0 else 50)
        for t in (0, 8): m.n("batterie", o + t, 2, 36)
        m.n("batterie", o + 10, 2, 36, 60)
        for t in (4, 12): m.n("batterie", o + t, 2, 38, 90)
        for j in range(4): m.n("melodie", o + j * 4, 4, riff[(k * 4 + j) % 16], 95)
        for h in acc[b]: m.n("accords", o, M, h, 55)
    return m


def mystere():
    m = Morceau("mystere", 76, 8)
    acc = [[50, 53, 57], [50, 53, 56], [46, 50, 53], [49, 52, 55]] * 2   # Ré m, Ré dim, Si b, La
    for k, a in enumerate(acc):
        o = k * M
        m.n("basse", o, M, a[0] - 12, 90)
        for h in a: m.n("accords", o, M, h, 70)
        for j, h in enumerate([a[2] + 12, a[1] + 12, a[0] + 12, a[1] + 24]):
            if (k + j) % 3 != 2: m.n("melodie", o + j * 4 + 2, 4, h, 80)
        if k % 2 == 1: m.n("melodie", o + 14, 2, a[0] + 25, 60)
    return m


def menu():
    m = Morceau("menu", 100, 8)
    acc = [[60, 64, 67, 71], [53, 57, 60, 64], [57, 60, 64, 67], [55, 59, 62, 65]] * 2   # Do 7M, Fa 7M, La m7, Sol 7
    for k, a in enumerate(acc):
        o = k * M
        m.n("basse", o, 8, a[0] - 24)
        m.n("basse", o + 8, 8, a[0] - 17)
        for j in range(8): m.n("melodie", o + j * 2, 2, a[j % 4] + (12 if j >= 4 else 0), 80)
        for h in a: m.n("accords", o, M, h, 45)
        for t in (0, 8): m.n("batterie", o + t, 2, 36, 55)
        for j in range(4): m.n("batterie", o + j * 4 + 2, 2, 42, 40)
    return m


def joyeuse():
    m = Morceau("joyeuse", 120, 8, instruments=("piano", "piano", "basse", "batterie"))
    acc = [(48, [60, 64, 67]), (43, [59, 62, 67]), (45, [60, 64, 69]), (41, [60, 65, 69])] * 2   # Do, Sol, La m, Fa
    mel = [72, 76, 79, 76, 74, 71, 74, 79, 72, 76, 81, 76, 77, 74, 72, 74,
           72, 76, 79, 81, 79, 76, 74, 71, 72, 69, 72, 76, 77, 76, 74, 72]
    for k, (b, a) in enumerate(acc):
        o = k * M
        for j in range(4):
            m.n("basse", o + j * 4, 3, b)
            for h in a: m.n("accords", o + j * 4 + 2, 1, h, 60)
            m.n("melodie", o + j * 4, 4, mel[(k * 4 + j) % 32], 100)
            m.n("batterie", o + j * 4, 2, 36 if j % 2 == 0 else 38, 75)
            m.n("batterie", o + j * 4 + 2, 2, 42, 45)
    return m


def donjon():
    m = Morceau("donjon", 66, 8)
    acc = [(50, 57), (48, 55), (46, 53), (45, 52)] * 2     # ré, do, si b, la
    for k, (a, b) in enumerate(acc):
        m.n("accords", k * M, M, a, 90)
        m.n("accords", k * M, M, b, 70)
        m.n("basse", k * M, M, a - 12, 80)
    cloches = [74, 77, 76, 72, 74, 69, 70, 72, 74, 77, 81, 79, 77, 76, 74, 73]
    for j, h in enumerate(cloches): m.n("melodie", j * 8, 12, h, 85)
    return m


def pirate():
    # 6/8 dans des mesures de 4 temps : une croche = 2 pas ; les 8 mesures de 6 croches font 6 mesures de l'outil
    m = Morceau("pirate", 156, 6)
    mel = [(62, 2), (65, 1), (69, 2), (67, 1), (65, 2), (64, 1), (62, 3),
           (60, 2), (64, 1), (67, 2), (65, 1), (64, 2), (62, 1), (60, 3),
           (62, 2), (65, 1), (69, 2), (70, 1), (72, 2), (70, 1), (69, 3),
           (67, 2), (65, 1), (64, 2), (61, 1), (62, 6)]
    t = 0
    for h, l in mel:
        m.n("melodie", t * 2, l * 2, h + 12, 95)
        t += l
    for i, b in enumerate([38, 38, 36, 36, 38, 41, 43, 38]):
        for temps in (0, 3):
            p = (i * 6 + temps) * 2
            m.n("basse", p, 5, b)
            m.n("batterie", p, 2, 45 if temps == 0 else 48, 85)
        m.n("accords", i * 12, 12, b + 12, 50)
        m.n("accords", i * 12, 12, b + 19, 45)
    return m


def heroique():
    m = Morceau("heroique", 112, 8)
    acc = [[50, 54, 57], [47, 50, 54], [43, 47, 50], [45, 49, 52]] * 2    # Ré, Si m, Sol, La
    mel = [[74, 74, 76, 78], [81, 78, 76, 74], [79, 78, 76, 74], [76, 74, 73, 76],
           [74, 74, 76, 78], [81, 83, 81, 78], [79, 81, 83, 79], [81, 81, 81, 81]]
    for k, a in enumerate(acc):
        o = k * M
        for t in (0, 8):
            m.n("accords", o + t, 8, a[0], 85)
            m.n("accords", o + t, 8, a[0] + 7, 75)
            m.n("accords", o + t, 8, a[2], 60)
        for j in range(8): m.n("basse", o + j * 2, 2, a[0] - 12)
        for j, h in enumerate(mel[k]):
            m.n("melodie", o + j * 4, 16 if k == 7 and j == 0 else 4, h, 100)
            if k == 7: break
        for t in (0, 6, 8): m.n("batterie", o + t, 2, 36, 95)
        for t in (4, 12): m.n("batterie", o + t, 2, 38, 90)
        for j in range(8): m.n("batterie", o + j * 2, 2, 42, 60 if j % 2 == 0 else 40)
        if k % 4 == 0: m.n("batterie", o, 4, 49, 80)
    return m


def boss():
    m = Morceau("boss", 150, 8, instruments=("piano", "cordes", "basse", "batterie"), volumes=(1.0, 0.7, 1.0, 0.8))
    racines = [40, 40, 41, 39] * 2                    # Mi m, Mi m, Fa (tension), Ré dièse
    alerte = [[76, 75, 76, 79], [76, 75, 76, 71], [77, 76, 77, 81], [75, 78, 81, 83]]
    for k, r in enumerate(racines):
        o = k * M
        for j in range(8):
            m.n("basse", o + j * 2, 2, r if j % 4 != 3 else r + 12)
            for h in (r + 12, r + 19): m.n("accords", o + j * 2, 1, h, 55 if j % 2 else 75)
        for t in (0, 4, 8, 12): m.n("batterie", o + t, 2, 36, 100)
        for t in (4, 12): m.n("batterie", o + t, 2, 38, 95)
        for j in range(8): m.n("batterie", o + j * 2, 2, 42, 65)
        if k == 7:
            for j, t in enumerate((8, 10, 12, 14)): m.n("batterie", o + t, 2, 48 if j < 2 else 45, 100)
        for j, h in enumerate(alerte[k % 4]): m.n("melodie", o + j * 4, 3, h, 95)
    return m


def reverie():
    m = Morceau("reverie", 64, 8, volumes=(1.0, 0.7, 0.7, 0.5))
    acc = [[53, 57, 60, 64], [52, 55, 59, 62], [50, 53, 57, 60], [48, 52, 55, 59]] * 2   # Fa 7M, Mi m7, Ré m7, Do 7M
    tete = [[72, 76], [71, 74], [69, 72], [67, 71], [72, 79], [74, 71], [72, 69], [67]]
    for k, a in enumerate(acc):
        o = k * M
        for h in a: m.n("accords", o, M, h, 55)
        m.n("basse", o, M, a[0] - 12, 70)
        for j, h in enumerate([a[0] + 12, a[2] + 12, a[3] + 12, a[1] + 24]): m.n("melodie", o + j * 4 + 2, 2, h, 45)
        for j, h in enumerate(tete[k]): m.n("melodie", o + j * 8, 8 if len(tete[k]) > 1 else 16, h, 90)
    return m


# nom et description en 12 langues (fr, en, es, de, it, pt, ru, zh, ja, ar + persan fa, indonésien id : langues de Yop2D Next)
L = ["fr", "en", "es", "de", "it", "pt", "ru", "zh", "ja", "ar", "fa", "id"]
MUSIQUES = [
    (calme, "calme", ["Calme", "Calm", "Calma", "Ruhig", "Calma", "Calma", "Спокойствие", "平静", "おだやか", "هدوء", "آرام", "Tenang"],
     ["Douce et posée, pour un menu ou une balade", "Soft and relaxed, for a menu or a walk", "Suave y tranquila, para un menú o un paseo",
      "Sanft und ruhig, für ein Menü oder einen Spaziergang", "Dolce e tranquilla, per un menu o una passeggiata", "Suave e tranquila, para um menu ou um passeio",
      "Мягкая и спокойная, для меню или прогулки", "柔和平静，适合菜单或漫步", "やさしく落ち着いた曲。メニューや散歩に", "ناعمة وهادئة، لقائمة أو نزهة", "نرم و آرام، برای منو یا گردش", "Lembut dan santai, untuk menu atau jalan-jalan"]),
    (action, "action", ["Action", "Action", "Acción", "Action", "Azione", "Ação", "Экшен", "动作", "アクション", "حركة", "اکشن", "Aksi"],
     ["Rapide et énergique, pour courir et combattre", "Fast and energetic, for running and fighting", "Rápida y enérgica, para correr y luchar",
      "Schnell und energisch, zum Rennen und Kämpfen", "Veloce ed energica, per correre e combattere", "Rápida e enérgica, para correr e lutar",
      "Быстрая и бодрая, для бега и боя", "快速有力，适合奔跑和战斗", "速くて力強い。走る・戦う場面に", "سريعة ونشيطة، للجري والقتال", "تند و پرانرژی، برای دویدن و جنگیدن", "Cepat dan bersemangat, untuk berlari dan bertarung"]),
    (mystere, "mystere", ["Mystère", "Mystery", "Misterio", "Geheimnis", "Mistero", "Mistério", "Тайна", "神秘", "ミステリー", "غموض", "راز", "Misteri"],
     ["Lente et étrange, pour une grotte ou une énigme", "Slow and strange, for a cave or a puzzle", "Lenta y extraña, para una cueva o un enigma",
      "Langsam und seltsam, für eine Höhle oder ein Rätsel", "Lenta e strana, per una grotta o un enigma", "Lenta e estranha, para uma caverna ou um enigma",
      "Медленная и странная, для пещеры или загадки", "缓慢而奇异，适合洞穴或谜题", "ゆっくり不思議な曲。洞くつや謎解きに", "بطيئة وغريبة، لكهف أو لغز", "آهسته و عجیب، برای غار یا معما", "Lambat dan aneh, untuk gua atau teka-teki"]),
    (menu, "calme", ["Menu", "Menu", "Menú", "Menü", "Menu", "Menu", "Меню", "菜单", "メニュー", "قائمة", "منو", "Menu"],
     ["Accords jazzy et légers pour l'écran titre", "Light jazzy chords for the title screen", "Acordes jazzy y ligeros para la pantalla de título",
      "Leichte, jazzige Akkorde für den Titelbildschirm", "Accordi jazz leggeri per la schermata del titolo", "Acordes jazzy e leves para a tela de título",
      "Лёгкие джазовые аккорды для титульного экрана", "轻快的爵士和弦，适合标题画面", "タイトル画面にぴったりの軽いジャズ風コード", "أوتار جاز خفيفة لشاشة العنوان", "آکوردهای سبک و جَزی برای صفحهٔ عنوان", "Akor jazz yang ringan untuk layar judul"]),
    (joyeuse, "joyeux", ["Joyeuse", "Happy", "Alegre", "Fröhlich", "Allegra", "Alegre", "Весёлая", "欢快", "楽しい", "مرحة", "شاد", "Ceria"],
     ["Gaie et sautillante, pour un jeu de plateforme", "Cheerful and bouncy, for a platform game", "Alegre y saltarina, para un juego de plataformas",
      "Fröhlich und hüpfend, für ein Jump'n'Run", "Allegra e saltellante, per un platform", "Alegre e saltitante, para um jogo de plataforma",
      "Весёлая и прыгучая, для платформера", "欢快跳跃，适合平台游戏", "明るく弾む曲。アクションゲームに", "مرحة وقافزة، للعبة منصات", "شاد و پرجنب‌وجوش، برای بازی سکویی", "Ceria dan melompat-lompat, untuk game platform"]),
    (donjon, "donjon", ["Donjon", "Dungeon", "Mazmorra", "Verlies", "Dungeon", "Masmorra", "Подземелье", "地牢", "ダンジョン", "زنزانة", "سیاه‌چال", "Ruang bawah tanah"],
     ["Sombre, avec des cloches qui résonnent", "Dark, with ringing bells", "Oscura, con campanas que resuenan", "Düster, mit hallenden Glocken",
      "Cupa, con campane che risuonano", "Sombria, com sinos que ressoam", "Мрачная, со звонящими колоколами", "阴暗，伴有回响的钟声", "鐘の響く暗い曲", "مظلمة مع أجراس ترن", "تاریک، با زنگ‌هایی که طنین می‌اندازند", "Gelap, dengan lonceng yang bergema"]),
    (pirate, "pirate", ["Pirates", "Pirates", "Piratas", "Piraten", "Pirati", "Piratas", "Пираты", "海盗", "海賊", "قراصنة", "دزدان دریایی", "Bajak laut"],
     ["Un air de marin qui tangue (en 6/8)", "A rolling sea shanty (in 6/8)", "Una canción marinera que se balancea (en 6/8)",
      "Ein schaukelndes Seemannslied (im 6/8-Takt)", "Un'aria marinaresca che ondeggia (in 6/8)", "Uma canção de marinheiro que balança (em 6/8)",
      "Качающаяся морская песня (на 6/8)", "摇摆的水手小调（6/8 拍）", "ゆれる船乗りの歌（8分の6拍子）", "أغنية بحارة متمايلة (6/8)", "آواز ملوانی که تاب می‌خورد (در 6/8)", "Lagu pelaut yang berayun (dalam 6/8)"]),
    (heroique, "action", ["Héroïque", "Heroic", "Heroica", "Heldenhaft", "Eroica", "Heroica", "Героическая", "英雄", "勇ましい", "بطولية", "حماسی", "Heroik"],
     ["Grande et fière, pour un départ à l'aventure", "Grand and proud, to set off on an adventure", "Grande y orgullosa, para partir a la aventura",
      "Groß und stolz, für den Aufbruch ins Abenteuer", "Grande e fiera, per partire all'avventura", "Grande e orgulhosa, para partir em aventura",
      "Величественная, для начала приключения", "宏大而自豪，适合踏上冒险", "冒険の始まりにぴったりの堂々とした曲", "عظيمة وفخورة، للانطلاق في مغامرة", "باشکوه و پرغرور، برای آغاز یک ماجراجویی", "Megah dan gagah, untuk memulai petualangan"]),
    (boss, "action", ["Combat de boss", "Boss fight", "Combate contra el jefe", "Bosskampf", "Scontro col boss", "Luta contra o chefe", "Битва с боссом", "首领战", "ボス戦", "قتال الزعيم", "نبرد با غول آخر", "Melawan bos"],
     ["Tendue et rapide pour le grand combat final", "Tense and fast for the big final battle", "Tensa y rápida para el gran combate final",
      "Angespannt und schnell für den großen Endkampf", "Tesa e veloce per la grande battaglia finale", "Tensa e rápida para a grande batalha final",
      "Напряжённая и быстрая для финальной битвы", "紧张快速，适合最终大战", "最後の大決戦に。速くて緊張感のある曲", "متوترة وسريعة للمعركة النهائية الكبرى", "پرتنش و تند، برای نبرد بزرگ پایانی", "Tegang dan cepat untuk pertarungan akhir yang besar"]),
    (reverie, "calme", ["Rêverie", "Daydream", "Ensueño", "Träumerei", "Fantasticheria", "Devaneio", "Мечта", "遐想", "夢見ごこち", "حلم يقظة", "رؤیا", "Lamunan"],
     ["Lente et étoilée, pour la nuit ou une histoire", "Slow and starry, for the night or a story", "Lenta y estrellada, para la noche o una historia",
      "Langsam und sternenklar, für die Nacht oder eine Geschichte", "Lenta e stellata, per la notte o una storia", "Lenta e estrelada, para a noite ou uma história",
      "Медленная и звёздная, для ночи или истории", "缓慢如星空，适合夜晚或故事", "星空のようにゆっくり。夜や物語に", "بطيئة ومليئة بالنجوم، لليل أو قصة", "آهسته و پرستاره، برای شب یا یک داستان", "Lambat dan berbintang, untuk malam atau sebuah cerita"]),
]


def main():
    os.makedirs(SORTIE, exist_ok=True)
    liste = []
    for fabrique, style, noms, descr in MUSIQUES:
        m = fabrique()
        nom_fichier = noms[0].replace(" ", "_").replace("è", "e").replace("é", "e").replace("ï", "i").replace("ê", "e")
        donnees = m.json(nom_fichier)
        texte = json.dumps(donnees, ensure_ascii=False, separators=(",", ":"))
        chemin = os.path.join(SORTIE, m.id + ".musique.json")
        open(chemin, "w", encoding="utf-8").write(texte)
        secondes = m.mesures * M * 60.0 / m.bpm / 4.0
        liste.append({"id": m.id, "fichier": m.id + ".musique.json", "style": style, "bpm": m.bpm, "mesures": m.mesures,
                      "secondes": round(secondes, 1), "taille": len(texte.encode("utf-8")),
                      "nom": dict(zip(L, noms)), "description": dict(zip(L, descr))})
        notes = sum(len(b["notes"]) for b in donnees["blocs"])
        print("%-10s %3d bpm  %2d mesures  %5.1f s  %4d notes" % (m.id, m.bpm, m.mesures, secondes, notes))
    json.dump({"musiques": liste}, open(os.path.join(SORTIE, "musiques.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
