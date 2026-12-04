"""Packs 3D de Yop2D Next faits avec les MegaKits gratuits de Quaternius (CC0, licence lue le 04/12/2026).
Usage : python3 outils/creer_packs_quaternius.py <dossier> <sortie> [--site]
  <dossier> contient les 3 zips de la boutique Godot (version gratuite « Standard ») DÉZIPPÉS :
  x_mv (Medieval Village MegaKit), x_nat (Stylized Nature MegaKit), x_props (Fantasy Props MegaKit).
Écrit <sortie>/<id>/ (pack_yop2d.json, Licence.txt, un dossier par famille, modèles .glb autonomes : couleur seule, 512 px)
et <sortie>/<id>.png (vignette 480 x 270 tirée des images d'aperçu de Quaternius).
--site : range aussi chaque pack dans packs_itch/ du site : <id>-<empreinte>.zip (les anciens zips du pack sont effacés),
<id>.png et sa carte dans packs_itch/catalogue.json (« zip » = Yop2D Next le télécharge et l'installe tout seul, bouton
« Télécharger » ; « id_pack » = dossier de Mes packs ; « version » à augmenter si le pack change)."""
import zipfile, hashlib
import sys, os, glob, json, re
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vers_glb

PACKS = [
    {"id": "village_medieval", "src": "x_mv", "nom": "Village médiéval", "lien": "https://quaternius.com/packs/medievalvillagemegakit.html",
     "kit": "Medieval Village MegaKit", "apercu": "Preview.jpg",
     "familles": [("Portes et fenêtres", r"^(Door|DoorFrame|Window|WindowShutters)"), ("Murs", r"^(Wall|Corner)"),
                  ("Toits", r"^(Roof|Overhang)"), ("Escaliers et balcons", r"^(Stair|Balcony|HoleCover)"), ("Sols", r"^Floor"),
                  ("Objets", r"^Prop")]},
    {"id": "nature_stylisee", "src": "x_nat", "nom": "Nature stylisée", "lien": "https://quaternius.com/packs/stylizednaturemegakit.html",
     "kit": "Stylized Nature MegaKit", "apercu": "Preview_1.jpg",
     "familles": [("Arbres", r"(Tree|^Pine)"), ("Rochers et chemins", r"^(Rock|Pebble)"),
                  ("Fleurs et champignons", r"^(Flower|Mushroom|Petal|Clover)"), ("Herbes et buissons", r"^(Grass|Bush|Plant|Fern)")]},
    {"id": "objets_medievaux", "src": "x_props", "nom": "Objets médiévaux", "lien": "https://quaternius.com/packs/fantasypropsmegakit.html",
     "kit": "Fantasy Props MegaKit", "apercu": "Preview_1.jpg",
     "familles": [("Trésors et armes", r"^(Coin|Chest|Key|Chalice|Sword|Shield|Axe|Pickaxe|WeaponStand|Whetstone|Anvil|Dummy)"),
                  ("Livres, potions et parchemins", r"^(Book|Potion|Scroll|SmallBottle|Bottle|Cauldron|Shelf_Small_Bottles)"),
                  ("Lumières", r"^(Candle|Chandelier|Lantern|Torch)"),
                  ("Ferme et marché", r"^(FarmCrate|Carrot|Barrel|Crate|Stall|Bag|Pouch|Bucket|Cage|Rope|Chain)"),
                  ("Meubles", r"^(Bed|Bench|Bookcase|Cabinet|Chair|Nightstand|Shelf|Stool|Table|Workbench|Peg_Rack|BookStand)"),
                  ("Cuisine et décor", r".")]},
]

VERSION = 1          # augmenter si les packs changent (Yop2D Next propose alors « Mettre à jour »)

# textes des cartes (12 langues de Yop2D Next)
TEXTES = {
 "village_medieval": ({"fr": "Village médiéval", "en": "Medieval village", "es": "Aldea medieval", "de": "Mittelalterliches Dorf",
   "it": "Villaggio medievale", "pt": "Vila medieval", "ru": "Средневековая деревня", "zh": "中世纪村庄", "ja": "中世の村",
   "ar": "قرية من العصور الوسطى", "fa": "روستای قرون وسطایی", "id": "Desa abad pertengahan"},
  {"fr": "176 pièces 3D à assembler : murs, toits, portes, fenêtres, escaliers, sols et objets.",
   "en": "176 3D pieces to assemble: walls, roofs, doors, windows, stairs, floors and props.",
   "es": "176 piezas 3D para montar: muros, tejados, puertas, ventanas, escaleras, suelos y objetos.",
   "de": "176 3D-Teile zum Zusammenbauen: Mauern, Dächer, Türen, Fenster, Treppen, Böden und Gegenstände.",
   "it": "176 pezzi 3D da montare: muri, tetti, porte, finestre, scale, pavimenti e oggetti.",
   "pt": "176 peças 3D para montar: paredes, telhados, portas, janelas, escadas, pisos e objetos.",
   "ru": "176 3D-деталей для сборки: стены, крыши, двери, окна, лестницы, полы и предметы.",
   "zh": "176 个可拼装的 3D 部件：墙、屋顶、门、窗、楼梯、地板和物品。",
   "ja": "組み立てられる3Dパーツ176個：壁、屋根、ドア、窓、階段、床、小物。",
   "ar": "176 قطعة ثلاثية الأبعاد للتركيب: جدران وأسقف وأبواب ونوافذ وسلالم وأرضيات وأغراض.",
   "fa": "۱۷۶ قطعهٔ سه‌بعدی برای سرهم کردن: دیوار، بام، در، پنجره، پله، کف و اشیا.",
   "id": "176 potongan 3D untuk dirakit: dinding, atap, pintu, jendela, tangga, lantai, dan benda."}),
 "nature_stylisee": ({"fr": "Nature stylisée", "en": "Stylized nature", "es": "Naturaleza estilizada", "de": "Stilisierte Natur",
   "it": "Natura stilizzata", "pt": "Natureza estilizada", "ru": "Стилизованная природа", "zh": "风格化自然", "ja": "かわいい自然",
   "ar": "طبيعة بأسلوب فني", "fa": "طبیعت سبک‌دار", "id": "Alam bergaya"},
  {"fr": "68 modèles 3D : arbres, sapins, rochers, chemins de pierres, fleurs, champignons et herbes.",
   "en": "68 3D models: trees, pines, rocks, stone paths, flowers, mushrooms and grass.",
   "es": "68 modelos 3D: árboles, pinos, rocas, caminos de piedra, flores, setas y hierba.",
   "de": "68 3D-Modelle: Bäume, Tannen, Felsen, Steinwege, Blumen, Pilze und Gras.",
   "it": "68 modelli 3D: alberi, pini, rocce, sentieri di pietra, fiori, funghi ed erba.",
   "pt": "68 modelos 3D: árvores, pinheiros, rochas, caminhos de pedra, flores, cogumelos e grama.",
   "ru": "68 3D-моделей: деревья, ели, камни, каменные дорожки, цветы, грибы и трава.",
   "zh": "68 个 3D 模型：树、松树、岩石、石板路、花、蘑菇和草。",
   "ja": "3Dモデル68個：木、松、岩、石の小道、花、きのこ、草。",
   "ar": "68 نموذجًا ثلاثي الأبعاد: أشجار وصنوبر وصخور وممرات حجرية وزهور وفطر وعشب.",
   "fa": "۶۸ مدل سه‌بعدی: درخت، کاج، صخره، راه سنگی، گل، قارچ و علف.",
   "id": "68 model 3D: pohon, pinus, batu, jalan setapak batu, bunga, jamur, dan rumput."}),
 "objets_medievaux": ({"fr": "Objets médiévaux", "en": "Medieval props", "es": "Objetos medievales", "de": "Mittelalterliche Gegenstände",
   "it": "Oggetti medievali", "pt": "Objetos medievais", "ru": "Средневековые предметы", "zh": "中世纪物品", "ja": "中世の小物",
   "ar": "أغراض من العصور الوسطى", "fa": "اشیای قرون وسطایی", "id": "Benda abad pertengahan"},
  {"fr": "94 objets 3D : coffre, pièces, clés, épée, bouclier, tonneaux, meubles, livres, potions, bougies.",
   "en": "94 3D props: chest, coins, keys, sword, shield, barrels, furniture, books, potions, candles.",
   "es": "94 objetos 3D: cofre, monedas, llaves, espada, escudo, barriles, muebles, libros, pociones, velas.",
   "de": "94 3D-Gegenstände: Truhe, Münzen, Schlüssel, Schwert, Schild, Fässer, Möbel, Bücher, Tränke, Kerzen.",
   "it": "94 oggetti 3D: forziere, monete, chiavi, spada, scudo, barili, mobili, libri, pozioni, candele.",
   "pt": "94 objetos 3D: baú, moedas, chaves, espada, escudo, barris, móveis, livros, poções, velas.",
   "ru": "94 3D-предмета: сундук, монеты, ключи, меч, щит, бочки, мебель, книги, зелья, свечи.",
   "zh": "94 个 3D 物品：宝箱、金币、钥匙、剑、盾、木桶、家具、书、药水、蜡烛。",
   "ja": "3D小物94個：宝箱、コイン、カギ、剣、盾、たる、家具、本、ポーション、ろうそく。",
   "ar": "94 غرضًا ثلاثي الأبعاد: صندوق كنز وعملات ومفاتيح وسيف ودرع وبراميل وأثاث وكتب وجرعات وشموع.",
   "fa": "۹۴ شیء سه‌بعدی: صندوق، سکه، کلید، شمشیر، سپر، بشکه، اثاثیه، کتاب، معجون، شمع.",
   "id": "94 benda 3D: peti, koin, kunci, pedang, perisai, tong, perabot, buku, ramuan, lilin."}),
}

def zipper(dossier, dst):
    """zip toujours identique pour les mêmes fichiers (dates fixes, ordre trié) : l'empreinte ne change que si le pack change"""
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for racine, _, fichiers in sorted(os.walk(dossier)):
            for f in sorted(fichiers):
                ab = os.path.join(racine, f)
                zi = zipfile.ZipInfo(os.path.relpath(ab, dossier), (2026, 12, 4, 0, 0, 0))
                zi.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(zi, open(ab, "rb").read(), compresslevel=9)

def ranger_sur_le_site(sortie):
    site = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "packs_itch")
    cat_f = os.path.join(site, "catalogue.json")
    cat = json.load(open(cat_f))
    for p in PACKS:
        tmp = os.path.join(sortie, p["id"] + ".zip")
        zipper(os.path.join(sortie, p["id"]), tmp)
        emp = hashlib.md5(open(tmp, "rb").read()).hexdigest()[:8]
        for ancien in glob.glob(os.path.join(site, p["id"] + "-*.zip")): os.remove(ancien)
        nom_zip = p["id"] + "-" + emp + ".zip"
        os.replace(tmp, os.path.join(site, nom_zip))
        with open(os.path.join(sortie, p["id"] + ".png"), "rb") as f: open(os.path.join(site, p["id"] + ".png"), "wb").write(f.read())
        nom, desc = TEXTES[p["id"]]
        carte = {"id": p["id"], "sorte": "3d", "gratuit": True, "nom": nom, "description": desc, "vignette": p["id"] + ".png",
                 "zip": nom_zip, "taille": os.path.getsize(os.path.join(site, nom_zip)), "id_pack": p["id"], "version": VERSION,
                 "lien": "https://zinzin66.github.io/Yop2d-web/packs_itch/" + nom_zip}
        cat["packs"] = [c for c in cat["packs"] if c.get("id") != p["id"]] + [carte]
        print(nom_zip, round(carte["taille"] / 1e6, 1), "Mo")
    json.dump(cat, open(cat_f, "w"), ensure_ascii=False, indent=1)

LICENCE = """{nom} : pack 3D pour Yop2D Next

Modèles : « {kit} » (version gratuite) par Quaternius
{lien}
Licence : CC0 1.0 Universel (domaine public) : https://creativecommons.org/publicdomain/zero/1.0/
Vous pouvez les utiliser dans tous vos jeux, gratuits ou payants, sans rien citer.
Merci à Quaternius ! Soutenir l'auteur : https://www.patreon.com/quaternius

Préparation pour Yop2D : chaque modèle est un fichier .glb autonome ; seules les couleurs (textures réduites à 512 px)
sont gardées, pour rester léger sur tablette.
"""

def vignette(src, dst):
    im = Image.open(src).convert("RGB")
    r = max(480 / im.width, 270 / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x, y = (im.width - 480) // 2, (im.height - 270) // 2
    im.crop((x, y, x + 480, y + 270)).save(dst, optimize=True)

def main(dossier, sortie):
    for p in PACKS:
        base = os.path.join(dossier, p["src"])
        modeles = sorted(glob.glob(base + "/**/glTF/*.gltf", recursive=True))
        racine = os.path.dirname(os.path.dirname(modeles[0]))
        out = os.path.join(sortie, p["id"])
        os.makedirs(out, exist_ok=True)
        nb = {}
        for m in modeles:
            nom = os.path.basename(m)[:-5]
            fam = next(f for f, motif in p["familles"] if re.search(motif, nom))
            d = os.path.join(out, fam)
            os.makedirs(d, exist_ok=True)
            vers_glb.convertir(m, os.path.join(d, nom + ".glb"), 512, os.path.join(racine, "Textures"))
            nb[fam] = nb.get(fam, 0) + 1
        json.dump({"nom": p["nom"], "sorte": "3d", "version": VERSION, "auteur": "Quaternius", "licence": "CC0", "lien": p["lien"]},
                  open(os.path.join(out, "pack_yop2d.json"), "w"), ensure_ascii=False, indent=1)
        open(os.path.join(out, "Licence.txt"), "w").write(LICENCE.format(**p))
        ap = glob.glob(base + "/**/" + p["apercu"], recursive=True)[0]
        vignette(ap, os.path.join(sortie, p["id"] + ".png"))
        print(p["id"], len(modeles), "modèles", nb)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
    if "--site" in sys.argv: ranger_sur_le_site(sys.argv[2])
