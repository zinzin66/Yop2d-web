#!/usr/bin/env python3
"""Écrit yopd/modules.json : la liste des MODULES de YopD (page d'accueil de YopD, onglet « Modules »), à partir des packs du site.

Un module = un pack de packs/ (le même zip) + ses textes dans les 13 langues de YopD. Le zip n'est PAS recopié.
MODULES ci-dessous : quels packs sont des modules, leur catégorie (sons, images, 3d, outils), l'essai minimal de YopD.
Les textes en 9 langues viennent de packs/packs.json et du zip (index.json) ; ceux qui manquent (id, tr, ar, fa) sont ici.
Vignettes : yopd/module_<id>.png (640 x 360), dessinées ici à partir des images du pack.
Relancé tout seul par le robot des packs (.github/workflows/packs.yml) : un pack modifié = « Mettre à jour » dans YopD.

Nouveau module : une entrée dans MODULES (avec tous ses textes), puis : python3 outils/generer_modules_yopd.py
"""
import io, json, os, zipfile
from PIL import Image, ImageDraw

RACINE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
LANGUES = 'fr en es de it pt ru zh ja id tr ar fa'.split()
RESTE = ['id', 'tr', 'ar', 'fa']  # les langues de YopD que les packs n'ont pas (traduites par Claude, PAS RELUES)

POUR_JEUX = dict(zip(LANGUES, ['Pour vos jeux', 'For your games', 'Para tus juegos', 'Für deine Spiele', 'Per i tuoi giochi', 'Para seus jogos',
    'Для ваших игр', '用于你的游戏', 'ゲーム用', 'Untuk game Anda', 'Oyunlarınız için', 'لألعابك', 'برای بازی‌های شما']))

MODULES = [
    {'id': 'bruitages', 'categorie': 'sons', 'essai_min': 239, 'libre': True,
     'nom': ['Efek suara', 'Ses efektleri', 'مؤثرات صوتية', 'جلوه‌های صوتی'],
     'description': [
         '435 efek suara gratis: suara retro, klik antarmuka, benturan, langkah kaki, pintu dan benda, suara “Game over”, “Level up”… (Kenney, CC0).',
         '435 ücretsiz ses efekti: retro sesler, arayüz tıklamaları, çarpmalar, ayak sesleri, kapılar ve nesneler, “Game over”, “Level up” sesleri… (Kenney, CC0).',
         '435 مؤثرًا صوتيًا مجانيًا: أصوات قديمة الطراز، نقرات الواجهة، ارتطامات، خطوات، أبواب وأشياء، أصوات «Game over» و«Level up»… (Kenney, CC0).',
         '۴۳۵ جلوهٔ صوتی رایگان: صداهای رترو، کلیک‌های رابط، ضربه‌ها، قدم‌ها، درها و اشیا، صدای «Game over» و «Level up»… (Kenney, CC0).'],
     'themes': {
         'Impacts': ['Benturan dan pukulan', 'Çarpma ve darbeler', 'ارتطامات وضربات', 'برخوردها و ضربه‌ها'],
         'Interface': ['Antarmuka (klik, menu)', 'Arayüz (tıklamalar, menüler)', 'الواجهة (نقرات، قوائم)', 'رابط (کلیک‌ها، منوها)'],
         'Objets': ['Benda dan dekor (pintu, buku, koin)', 'Nesneler ve dekor (kapı, kitap, para)', 'أشياء وديكور (أبواب، كتب، نقود)', 'اشیا و دکور (در، کتاب، سکه)'],
         'Pas': ['Langkah kaki (berbagai lantai)', 'Ayak sesleri (çeşitli zeminler)', 'خطوات (أرضيات مختلفة)', 'قدم‌ها (کف‌های گوناگون)'],
         'Retro': ['Retro (laser, bonus, lompat)', 'Retro (lazer, bonus, zıplama)', 'ريترو (ليزر، مكافآت، قفزات)', 'رترو (لیزر، جایزه، پرش)'],
         'Voix_femme': ['Suara wanita (Inggris)', 'Kadın sesi (İngilizce)', 'صوت امرأة (إنجليزي)', 'صدای زن (انگلیسی)'],
         'Voix_homme': ['Suara pria (Inggris)', 'Erkek sesi (İngilizce)', 'صوت رجل (إنجليزي)', 'صدای مرد (انگلیسی)']}},
    {'id': 'effets', 'categorie': 'images', 'essai_min': 239, 'libre': True,
     'nom': ['Efek khusus', 'Özel efektler', 'مؤثرات خاصة', 'جلوه‌های ویژه'],
     'description': [
         'Ledakan, benturan, pusaran, cincin, api beranimasi + gambar partikel (Brackeys, Sinestesia, CC0).',
         'Hareketli patlamalar, darbeler, girdap, halkalar, ateş + parçacık resimleri (Brackeys, Sinestesia, CC0).',
         'انفجارات وضربات ودوامة وحلقات ونار متحركة + صور للجسيمات (Brackeys, Sinestesia, CC0).',
         'انفجار، ضربه، گرداب، حلقه و آتش متحرک + تصویرهای ذرات (Brackeys, Sinestesia, CC0).'],
     'themes': {'Animations': ['Animasi', 'Animasyonlar', 'رسوم متحركة', 'انیمیشن‌ها'], 'Particules': ['Partikel', 'Parçacıklar', 'جسيمات', 'ذرات']}},
    {'id': 'emojis', 'categorie': 'images', 'essai_min': 239, 'libre': False,  # Apache 2.0 : la licence suit dans le projet
     'nom': ['Emoji', 'Emojiler', 'رموز تعبيرية', 'ایموجی‌ها'],
     'description': [
         '1056 emoji berupa gambar (128 px, latar transparan): wajah, hati, tangan, hewan, makanan, benda, simbol… Noto Emoji dari Google, lisensi Apache 2.0.',
         'Resim olarak 1056 emoji (128 px, saydam arka plan): yüzler, kalpler, eller, hayvanlar, yiyecekler, nesneler, simgeler… Google Noto Emoji, Apache 2.0 lisansı.',
         '1056 رمزًا تعبيريًا كصور (128 بكسل، خلفية شفافة): وجوه، قلوب، أيدٍ، حيوانات، طعام، أشياء، رموز… Noto Emoji من Google، رخصة Apache 2.0.',
         '۱۰۵۶ ایموجی به‌صورت تصویر (۱۲۸ پیکسل، پس‌زمینهٔ شفاف): چهره، قلب، دست، حیوان، خوراکی، اشیا، نماد… Noto Emoji از Google، مجوز Apache 2.0.'],
     'themes': {
         'Activites': ['Olahraga, permainan, dan musik', 'Spor, oyun ve müzik', 'رياضة وألعاب وموسيقى', 'ورزش، بازی و موسیقی'],
         'Animaux': ['Hewan', 'Hayvanlar', 'حيوانات', 'حیوانات'],
         'Coeurs': ['Hati, bintang, dan pesta', 'Kalpler, yıldızlar ve kutlama', 'قلوب ونجوم واحتفالات', 'قلب، ستاره و جشن'],
         'Mains': ['Tangan dan tubuh', 'Eller ve vücut', 'أيدٍ وجسم', 'دست و بدن'],
         'Nature': ['Alam, cuaca, dan langit', 'Doğa, hava ve gökyüzü', 'طبيعة وطقس وسماء', 'طبیعت، هوا و آسمان'],
         'Nourriture': ['Makanan dan minuman', 'Yiyecek ve içecek', 'طعام ومشروبات', 'خوراکی و نوشیدنی'],
         'Objets': ['Benda, alat, dan pakaian', 'Nesneler, aletler ve giysiler', 'أشياء وأدوات وملابس', 'اشیا، ابزار و لباس'],
         'Personnes': ['Orang dan fantasi', 'İnsanlar ve fantastik', 'أشخاص وخيال', 'آدم‌ها و فانتزی'],
         'Symboles': ['Simbol, panah, dan tanda', 'Simgeler, oklar ve işaretler', 'رموز وأسهم وعلامات', 'نماد، پیکان و نشانه'],
         'Visages': ['Wajah dan emosi', 'Yüzler ve duygular', 'وجوه ومشاعر', 'چهره و احساس'],
         'Voyage': ['Kendaraan dan tempat', 'Ulaşım ve yerler', 'مواصلات وأماكن', 'وسیله و مکان']}},
]


def textes(base, reste):
    r = dict(base, **dict(zip(RESTE, reste)))
    assert len(reste) == len(RESTE) and all(r.get(l) for l in LANGUES), base
    return {l: r[l] for l in LANGUES}


def vignette(m, z, noms):
    """640 x 360 : des images du pack sur fond sombre ; pour des sons, une onde."""
    im = Image.new('RGBA', (640, 360), (22, 26, 32, 255))
    if m['categorie'] == 'sons':
        d = ImageDraw.Draw(im)
        hauteurs = [30, 70, 120, 190, 240, 150, 90, 170, 260, 220, 130, 80, 140, 200, 110, 60, 100, 160, 120, 70, 40]
        for i, h in enumerate(hauteurs):
            x = 320 + (i - len(hauteurs) // 2) * 24
            d.rounded_rectangle((x - 7, 180 - h // 2, x + 7, 180 + h // 2), 7, fill=(86, 200, 232, 255))
    else:
        choix = m.get('choix') or noms
        for i in range(8):
            v = Image.open(io.BytesIO(z.read(choix[i * len(choix) // 8]))).convert('RGBA')
            v.thumbnail((136, 136), Image.LANCZOS)
            x, y = 80 + (i % 4) * 160, 95 + (i // 4) * 170
            im.alpha_composite(v, (x - v.width // 2, y - v.height // 2))
    sortie = io.BytesIO()
    im.convert('RGB').quantize(128).save(sortie, 'PNG', optimize=True)
    return sortie.getvalue()


def ecrire(chemin, octets):
    if not os.path.exists(chemin) or open(chemin, 'rb').read() != octets:
        open(chemin, 'wb').write(octets)


packs = {p['id']: p for p in json.load(open(os.path.join(RACINE, 'packs', 'packs.json'), encoding='utf-8'))['packs']}
liste = []
for m in MODULES:
    p = packs[m['id']]
    with zipfile.ZipFile(os.path.join(RACINE, 'packs', p['fichier'])) as z:
        index = json.loads(z.read('index.json'))
        place = sum(i.file_size for i in z.infolist())
        noms = []
        themes = {}
        for t in index['themes']:
            court = t['id'].split('/')[-1]
            assert court in m['themes'], 'Thème sans traduction : ' + t['id']
            themes[t['id']] = textes(t['nom'], m['themes'][court])
            if t['type'] == 'image':
                # Pour une animation : une image du milieu (la première est souvent vide)
                noms += [e['ap'][len(e['ap']) // 3] if e['t'] == 'anim' else e['c'] for e in t['e'] if e['t'] == 'anim' or m['id'] != 'effets']
        ecrire(os.path.join(RACINE, 'yopd', 'module_%s.png' % m['id']), vignette(m, z, noms))
    liste.append({'id': m['id'], 'version': p['version'], 'fichier': 'packs/' + p['fichier'], 'taille': p['taille'], 'place': place,
                  'vignette': 'module_%s.png' % m['id'], 'categorie': m['categorie'], 'essai_min': m['essai_min'], 'libre': m['libre'],
                  'nom': textes(p['nom'], m['nom']), 'pour': POUR_JEUX, 'description': textes(p['description'], m['description']), 'themes': themes})
ecrire(os.path.join(RACINE, 'yopd', 'modules.json'),
       (json.dumps({'version': 1, 'modules': liste}, ensure_ascii=False, indent=1) + '\n').encode('utf-8'))
print(len(liste), 'module(s) :', ', '.join('%s (%.1f Mo)' % (m['id'], m['taille'] / 1048576) for m in liste))
