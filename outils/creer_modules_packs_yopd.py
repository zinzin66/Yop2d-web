#!/usr/bin/env python3
"""Fabrique les modules de YopNext faits à partir des packs du Yop2D actuel, mais RANGÉS POUR YOPD (zips dans yopd/modules/, 23/12/2026) :
personnages (pack personnages_vn), heros (pack duelyst), donjon (pack donjon). Les packs d'origine ne changent pas.

Pourquoi pas le zip du pack, comme les bruitages ? YopNext (essais 240 et suivants) ne montre que des images .png, ne copie que les images de la liste
« ap » d'une animation, et range une animation dans Animations/<nom du dossier de l'image>/ :
- les personnages passent de .webp à .png, avec leur nom dans le nom du fichier (angie_fachee.png) ;
- une animation = UN dossier par personnage, et « ap » contient TOUTES ses animations (l'aperçu les joue à la suite) ;
- une animation commence par son action (marche_1.png, attaque_1.png) : YopNext reconnaît la marche, l'attaque, « touché » et la mort au DÉBUT du nom ;
- l'animation « repos » s'appelle « arret » : elle arrive la première dans l'ordre alphabétique, donc un personnage posé est au repos.

Lancer : python3 outils/creer_modules_packs_yopd.py  puis  python3 outils/generer_modules_yopd.py (textes et liste)
"""
import glob, hashlib, io, json, os, zipfile
from PIL import Image

RACINE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
HEROS = ['anubis', 'archere_de_feu', 'chevalier_dore', 'faucheuse', 'gardien_des_ages', 'mage_etoile', 'ninja_rouge', 'paladine_solaire',
         'reine_des_neiges', 'samourai_mecanique', 'sorciere_lunaire']


def ouvrir(pack):
    chemin, = [c for c in glob.glob(os.path.join(RACINE, 'packs', pack + '-*.zip')) if os.path.basename(c)[len(pack) + 1:-4].isalnum()]
    z = zipfile.ZipFile(chemin)
    return z, json.loads(z.read('index.json'))['themes'], z.read('Images/Packs/%s/Licence.txt' % pack)


def png(image, couleurs=0):
    s = io.BytesIO()
    if couleurs:
        image = image.quantize(couleurs, method=Image.Quantize.FASTOCTREE)
    image.save(s, 'PNG', optimize=True)
    return s.getvalue()


def ecrire(id, themes, fichiers, licence, photos):
    themes = [{'id': id + '/' + t, 'nom': {'fr': t}, 'type': 'image', 'e': e} for t, e in themes]
    vus = [e['c'].split('/')[-1] if e['t'] == 'img' else e['n'] for t in themes for e in t['e']]
    assert len(vus) == len(set(vus)), 'Deux images du même nom'
    assert all(len(e.get('ap', [])) <= 120 and all(c in fichiers for c in e.get('ap', [e['c']])) for t in themes for e in t['e'])
    base = 'Images/Packs/%s/' % id
    fichiers[base + 'Licence.txt'] = licence
    fichiers['index.json'] = json.dumps({'format': 1, 'id': id, 'nom': {'fr': id}, 'licence': base + 'Licence.txt', 'themes': themes},
                                        ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    s = io.BytesIO()  # Dates fixes : l'empreinte ne change que si le contenu change
    with zipfile.ZipFile(s, 'w', zipfile.ZIP_DEFLATED) as z:
        for nom in sorted(fichiers):
            z.writestr(zipfile.ZipInfo(nom, (2026, 12, 23, 0, 0, 0)), fichiers[nom], zipfile.ZIP_DEFLATED)
    dossier = os.path.join(RACINE, 'yopd', 'modules')
    nom = '%s-%s.zip' % (id, hashlib.sha256(s.getvalue()).hexdigest()[:8])
    for ancien in glob.glob(os.path.join(dossier, id + '-*.zip')):
        os.remove(ancien)
    open(os.path.join(dossier, nom), 'wb').write(s.getvalue())
    # La vignette de l'onglet « Modules »
    v = Image.new('RGBA', (640, 360), (22, 26, 32, 255))
    colonnes, haut = (4, 1) if id == 'personnages' else (4, 2)
    for i, c in enumerate(photos):
        im = Image.open(io.BytesIO(fichiers[c])).convert('RGBA')
        im = im.crop(im.getbbox())
        l, h = 640 // colonnes - 12, 360 // haut - 24
        if id == 'heros':  # Des petits dessins en pixels : agrandis sans flou
            f = max(1, min(l // im.width, h // im.height))
            im = im.resize((im.width * f, im.height * f), Image.NEAREST)
        im.thumbnail((l, h), Image.LANCZOS)
        v.alpha_composite(im, ((2 * (i % colonnes) + 1) * 320 // colonnes - im.width // 2, (2 * (i // colonnes) + 1) * 180 // haut - im.height // 2))
    open(os.path.join(RACINE, 'yopd', 'module_%s.png' % id), 'wb').write(png(v.convert('RGB').quantize(200)))
    print('%s : %d pièces, %.1f Mo' % (nom, len(vus), len(s.getvalue()) / 1048576))


def animation(z, e, id, nom, fichiers):
    """Toutes les animations d'un personnage du pack, dans un seul dossier ; l'arrêt d'abord."""
    ancien = e['n'].replace(' ', '_')
    suite = []
    for cle, images in sorted(e['a'].items(), key=lambda a: a[0].replace('repos', 'arret')):
        assert cle.startswith(ancien + '_')
        action = cle[len(ancien) + 1:].replace('repos', 'arret')
        for i, c in enumerate(images):
            arrivee = 'Images/Packs/%s/Animations/%s/%s_%d.png' % (id, nom, action, i + 1)
            fichiers[arrivee] = z.read(c)
            suite.append(arrivee)
    return {'t': 'anim', 'n': nom.replace('_', ' '), 'c': suite[0], 'ap': suite}


def personnages():
    z, themes, licence = ouvrir('personnages_vn')
    fichiers, sortie = {}, {}
    for e in themes[0]['e']:
        qui = e['c'].split('/')[-2]
        nom = qui.lower() + '_' + os.path.splitext(e['c'].split('/')[-1])[0]
        c = 'Images/Packs/personnages/%s/%s.png' % (qui, nom)
        fichiers[c] = png(Image.open(io.BytesIO(z.read(e['c']))).convert('RGBA'), 256)
        sortie.setdefault(qui, []).append({'t': 'img', 'c': c, 'n': nom.replace('_', ' ')})
    ecrire('personnages', sorted(sortie.items()), fichiers, licence,
           ['Images/Packs/personnages/' + n for n in ('Angie/angie_normale.png', 'Iris/iris_contente.png', 'Lucy/lucy_contente.png', 'Pen/pen_normale.png')])


def heros():
    z, themes, licence = ouvrir('duelyst')
    fichiers, sortie = {}, {'Heros': [], 'Creatures': []}
    for e in themes[0]['e']:
        nom = e['n'].replace(' ', '_')
        sortie['Heros' if nom in HEROS else 'Creatures'].append(animation(z, e, 'heros', nom, fichiers))
    assert len(sortie['Heros']) == len(HEROS)
    photos = ['chevalier_dore', 'dragon_blanc', 'archere_de_feu', 'golem_de_glace', 'phenix', 'ninja_rouge', 'demon_jade', 'reine_des_neiges']
    ecrire('heros', list(sortie.items()), fichiers, licence, ['Images/Packs/heros/Animations/%s/arret_1.png' % n for n in photos])


def donjon():
    z, themes, licence = ouvrir('donjon')
    fichiers, sortie = {}, []
    for t in sorted(themes, key=lambda t: ['Sols', 'Murs', 'Objets', 'Animations'].index(t['id'].split('/')[-1])):
        court, elements = t['id'].split('/')[-1], []
        for e in t['e']:
            if e['t'] == 'anim':
                elements.append(animation(z, e, 'donjon', 'squelette_' + e['n'], fichiers))
            else:
                fichiers[e['c']] = z.read(e['c'])
                elements.append(e)
        sortie.append(('Squelettes' if court == 'Animations' else court, elements))
    b = 'Images/Packs/donjon/'
    ecrire('donjon', sortie, fichiers, licence, [b + n for n in (
        'Animations/squelette_guerrier/marche_bas_2.png', 'Murs/mur_arche_nord.png', 'Objets/coffre_or.png', 'Sols/piege_pics.png',
        'Objets/torche_murale.png', 'Murs/mur_porte_bois_nord.png', 'Objets/trousseau_de_cles.png', 'Animations/squelette_mage/marche_bas_2.png')])


if __name__ == '__main__':
    personnages()
    heros()
    donjon()
