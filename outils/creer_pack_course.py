"""Pack 3D « Course » de Yop2D Next (04/12/2026) : les modèles du « Starter Kit Racing » de Kenney (modèles CC0, README du kit ;
le code du kit, MIT, n'est pas repris). Mêmes règles que outils/creer_packs_quaternius.py (zip toujours identique, carte du catalogue).
Usage : python3 -I outils/creer_pack_course.py <kit dézippé (dossier Starter-Kit-Racing-main)> <sortie> [--site]
Écrit <sortie>/course/ (pack_yop2d.json, Licence.txt, Piste/, Véhicules/, Décors/ ; .glb rendus autonomes : la texture colormap.png
du kit est mise DANS chaque .glb) et <sortie>/course.png (vignette 480 x 270 tirée de la capture du kit).
--site : range le pack dans packs_itch/ : course-<empreinte>.zip, course.png, carte dans packs_itch/catalogue.json."""
import glob, hashlib, json, os, struct, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from creer_packs_quaternius import zipper

ID = "course"
VERSION = 1
FAMILLES = [("Piste", "track-"), ("Véhicules", "vehicle-"), ("Décors", "decoration-")]
NOM = {"fr": "Course", "en": "Racing", "es": "Carreras", "de": "Rennen", "it": "Corse", "pt": "Corrida", "ru": "Гонки", "zh": "赛车",
       "ja": "レース", "ar": "سباق", "fa": "مسابقه", "id": "Balapan"}
DESC = {"fr": "13 modèles 3D : morceaux de piste (ligne droite, virage, arrivée, bosse), 4 voitures, 1 moto, forêt et stands.",
        "en": "13 3D models: track pieces (straight, corner, finish, bump), 4 cars, 1 motorbike, forest and pit stands.",
        "es": "13 modelos 3D: piezas de pista (recta, curva, meta, bache), 4 coches, 1 moto, bosque y boxes.",
        "de": "13 3D-Modelle: Streckenteile (Gerade, Kurve, Ziel, Bodenwelle), 4 Autos, 1 Motorrad, Wald und Boxen.",
        "it": "13 modelli 3D: pezzi di pista (rettilineo, curva, traguardo, dosso), 4 auto, 1 moto, bosco e box.",
        "pt": "13 modelos 3D: peças de pista (reta, curva, chegada, lombada), 4 carros, 1 moto, floresta e boxes.",
        "ru": "13 3D-моделей: части трассы (прямая, поворот, финиш, кочка), 4 машины, 1 мотоцикл, лес и боксы.",
        "zh": "13 个 3D 模型：赛道部件（直道、弯道、终点、减速带）、4 辆汽车、1 辆摩托车、森林和维修站。",
        "ja": "3Dモデル13個：コースのパーツ（直線、カーブ、ゴール、こぶ）、車4台、バイク1台、森、ピット。",
        "ar": "13 نموذجًا ثلاثي الأبعاد: قطع مضمار (مستقيم، منعطف، خط النهاية، مطب)، 4 سيارات، دراجة نارية، غابة ومنطقة صيانة.",
        "fa": "۱۳ مدل سه‌بعدی: قطعه‌های پیست (مستقیم، پیچ، خط پایان، دست‌انداز)، ۴ ماشین، ۱ موتورسیکلت، جنگل و پیت‌استاپ.",
        "id": "13 model 3D: potongan lintasan (lurus, tikungan, garis finis, gundukan), 4 mobil, 1 motor, hutan, dan pit."}
LICENCE = """Course : pack 3D pour Yop2D Next

Modèles : « Starter Kit Racing » par Kenney (www.kenney.nl)
https://github.com/KenneyNL/Starter-Kit-Racing
Licence des modèles : CC0 1.0 Universel (domaine public) : https://creativecommons.org/publicdomain/zero/1.0/
Vous pouvez les utiliser dans tous vos jeux, gratuits ou payants, sans rien citer.
Merci à Kenney ! Soutenir l'auteur : https://kenney.nl/support

Préparation pour Yop2D : chaque modèle est un fichier .glb autonome (la texture de couleurs est rangée dedans).
Une case de piste mesure 10 m sur 10 m. Exemple de Yop2D Next qui s'en sert : « Grand Prix du village ».
"""


def autonome(src, dst):
    """.glb dont l'image (uri externe) est rangée dans le .glb lui-même"""
    b = open(src, "rb").read()
    n = struct.unpack("<I", b[12:16])[0]
    j = json.loads(b[20:20 + n])
    off = 20 + n
    bl = struct.unpack("<I", b[off:off + 4])[0]
    binc = bytearray(b[off + 8:off + 8 + bl])
    for im in j.get("images", []):
        if "uri" in im:
            data = open(os.path.join(os.path.dirname(src), im["uri"]), "rb").read()
            while len(binc) % 4: binc.append(0)
            j["bufferViews"].append({"buffer": 0, "byteOffset": len(binc), "byteLength": len(data)})
            binc += data
            im.pop("uri")
            im["bufferView"] = len(j["bufferViews"]) - 1
            im["mimeType"] = "image/png"
    while len(binc) % 4: binc.append(0)
    j["buffers"][0]["byteLength"] = len(binc)
    js = json.dumps(j, separators=(",", ":")).encode()
    while len(js) % 4: js += b" "
    tot = 12 + 8 + len(js) + 8 + len(binc)
    open(dst, "wb").write(struct.pack("<III", 0x46546C67, 2, tot) + struct.pack("<II", len(js), 0x4E4F534A) + js
                          + struct.pack("<II", len(binc), 0x004E4942) + bytes(binc))


def main(kit, sortie):
    out = os.path.join(sortie, ID)
    nb = 0
    for m in sorted(glob.glob(os.path.join(kit, "models", "*.glb"))):
        nom = os.path.basename(m)
        fam = next((f for f, debut in FAMILLES if nom.startswith(debut)), None)
        if fam is None: continue
        os.makedirs(os.path.join(out, fam), exist_ok=True)
        autonome(m, os.path.join(out, fam, nom))
        nb += 1
    json.dump({"nom": NOM["fr"], "sorte": "3d", "version": VERSION, "auteur": "Kenney", "licence": "CC0",
               "lien": "https://github.com/KenneyNL/Starter-Kit-Racing"}, open(os.path.join(out, "pack_yop2d.json"), "w"),
              ensure_ascii=False, indent=1)
    open(os.path.join(out, "Licence.txt"), "w").write(LICENCE)
    # vignette : le milieu de la capture du kit (sans le bandeau du bas)
    im = Image.open(os.path.join(kit, "screenshots", "screenshot.png")).convert("RGB")
    im = im.crop((150, 40, 150 + 640, 40 + 360)).resize((480, 270), Image.LANCZOS)
    im.save(os.path.join(sortie, ID + ".png"), optimize=True)
    print(ID, nb, "modèles")
    return nb


def ranger_sur_le_site(sortie):
    site = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "packs_itch")
    cat_f = os.path.join(site, "catalogue.json")
    cat = json.load(open(cat_f))
    tmp = os.path.join(sortie, ID + ".zip")
    zipper(os.path.join(sortie, ID), tmp)
    emp = hashlib.md5(open(tmp, "rb").read()).hexdigest()[:8]
    for ancien in glob.glob(os.path.join(site, ID + "-*.zip")): os.remove(ancien)
    nom_zip = ID + "-" + emp + ".zip"
    os.replace(tmp, os.path.join(site, nom_zip))
    open(os.path.join(site, ID + ".png"), "wb").write(open(os.path.join(sortie, ID + ".png"), "rb").read())
    carte = {"id": ID, "sorte": "3d", "gratuit": True, "nom": NOM, "description": DESC, "vignette": ID + ".png", "zip": nom_zip,
             "taille": os.path.getsize(os.path.join(site, nom_zip)), "id_pack": ID, "version": VERSION,
             "lien": "https://zinzin66.github.io/Yop2d-web/packs_itch/" + nom_zip}
    cat["packs"] = [c for c in cat["packs"] if c.get("id") != ID] + [carte]
    json.dump(cat, open(cat_f, "w"), ensure_ascii=False, indent=1)
    print(nom_zip, round(carte["taille"] / 1e6, 1), "Mo")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
    if "--site" in sys.argv: ranger_sur_le_site(sys.argv[2])
