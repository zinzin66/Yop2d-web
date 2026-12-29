#!/usr/bin/env python3
"""Images de l'aide « Faire une voiture (3D) » (YopNext), prises par le robot de YopNext. Il faut YopNext compilé pour ordinateur (outils_essai/controle/compiler.sh du dépôt yopd).
    YOPD=<clone> YOPD_BIN=<fabrication>/bin SORTIE=<dossier> python3 photos.py   -> yopd/guides/img/voiture_1..4.jpg et la vignette du projet
    ... python3 photos.py projet   -> seulement le zip du projet en ligne"""
import json, os, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
ICI, YOPD, SORTIE = os.path.dirname(os.path.abspath(__file__)), os.environ['YOPD'], os.environ['SORTIE']
for d in ('controle', 'voiture'):
    sys.path.insert(0, os.path.join(YOPD, 'outils_essai', d))
import robot
import creer_essai_voiture as g
IMG = os.path.join(ICI, '../../yopd/guides/img')
# Le post-it de la scène HUD (question de l'utilisateur, 28/12/2026 : « où sont les nœuds ? »). YopNext ne montre pas les notes dans une scène 3D.
NOTE = {
    "fr": "La voiture roule sans nœud !\nDans la scène Terrain, touche-la\net regarde son Comportement.",
    "en": "The car drives without nodes!\nIn the Terrain scene, tap it\nand look at its Behaviour.",
    "es": "¡El coche circula sin nodos!\nEn la escena Terrain, tócalo\ny mira su Comportamiento.",
    "de": "Das Auto fährt ohne Knoten!\nTippe es in der Szene Terrain an\nund sieh dir sein Verhalten an.",
    "it": "L'auto va senza nodi!\nNella scena Terrain, toccala\ne guarda il suo Comportamento.",
    "pt": "O carro anda sem nós!\nNa cena Terrain, toque nele\ne veja o seu Comportamento.",
    "ru": "Машина едет без узлов!\nВ сцене Terrain нажмите на неё\nи откройте раздел «Поведение».",
    "id": "Mobil melaju tanpa node!\nDi adegan Terrain, sentuh mobilnya\ndan lihat bagian Perilaku.",
    "tr": "Araba düğümsüz gider!\nTerrain sahnesinde ona dokun\nve Davranış bölümüne bak.",
    "zh": "汽车不用节点就能开！\n在 Terrain 场景里点一下它，\n看看它的“行为”。",
    "ja": "車はノードなしで走ります！\nTerrain シーンで車をタップして\n「動作」を見てください。",
    "ar": "تسير السيارة دون عقد!\nفي المشهد Terrain المسها\nوانظر إلى «السلوك».",
    "fa": "ماشین بدون گره می‌رود!\nدر صحنهٔ Terrain آن را لمس کن\nو بخش «رفتار» را ببین."
}
RIEN = 'gestes=' + ';'.join('0' * 50)


def terrain(z=30.0, saut=False, tremplin=True):
    """Le projet d'essai, avec de l'herbe bien visible."""
    p = g.projet()
    o = p['scenes'][0]['objets']
    o[1] = g.forme('Sol', 'forme_cube', (0, 0.0, 0), (300, 0.01, 300), '#7FA06A', 0)
    o[2] = g.forme('Piste', 'forme_cube', (0, 0.006, -5), (7, 0.01, 90), '#6B7078', 0)
    o[0]['z'] = z
    p['scenes'][1]['objets'].append({'nom': 'Note', 'modele': 'note', 'x': -1.0, 'y': 1.5, 'z': 0.0, 'angle': 0.0, 'taille': 1.7, 'taille0': 1.0, 'ordre': 2, 'comportement': 0, 'texte': NOTE['fr']})
    if saut:
        p['scenes'][0]['noeuds'] = [robot.noeud(1, 'Au démarrage', 2), robot.noeud(2, 'Ouvrir le HUD', 3, choix=1), robot.noeud(3, 'Avancer', -1, objet=0, valeur=16.0)]
        o[0]['reglages'] = {'voiture_vitesse': 90, 'voiture_accel': 14}
    if not tremplin:
        p['scenes'][0]['objets'] = [x for x in o if x['nom'] != 'Tremplin']
    return json.dumps(p, ensure_ascii=False)


CAS = {'depart': (terrain(), ['photos', 'photo1=2', 'gestes=0']), 'derape': (terrain(26.0, tremplin=False), ['voiture', 'photos', RIEN]),
       'saut': (terrain(20.0, True), ['photos', 'photo1=2.42', 'gestes=0'])}


def jouer(t):
    i, nom = t
    projet, mots = CAS[nom]
    r = robot.lancer(os.environ['YOPD_BIN'], SORTIE, nom, mots, lambda b: robot.ecrire(b, projet, g.fichiers()), 90 + i)
    return nom, r[0]


def projet_en_ligne():
    """Le même terrain, avec l'herbe et le post-it dans les 13 langues (textes.json, lu par ExemplesLanguesYop.inl de YopNext). Changer le jeu = changer le numéro."""
    noms = next(q['nom'] for q in json.load(open(os.path.join(ICI, '../../yopd/projets.json'), encoding='utf-8'))['projets'] if q['id'] == 'essai_voiture')
    projet = json.loads(terrain())
    textes = {l: {'textes': {NOTE['fr']: t, projet['nom']: noms[l]}} for l, t in NOTE.items() if l != 'fr'}
    with zipfile.ZipFile(os.path.join(ICI, '../../yopd/essai_voiture-2.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('projet.json', json.dumps(projet, ensure_ascii=False, indent='\t'))
        for nom, octets in g.fichiers().items():
            z.writestr('assets/' + nom, octets)
        z.writestr('assets/Licence.txt', 'Camion : Starter Kit Racing, Kenney (kenney.nl), CC0.\n')
        z.writestr('textes.json', json.dumps(textes, ensure_ascii=False))


if __name__ == '__main__':
    if sys.argv[1:] == ['projet']:  # seulement le zip
        sys.exit(projet_en_ligne())
    with ThreadPoolExecutor(4) as e:
        for r in e.map(jouer, enumerate(CAS)):
            print(*r)
    vue = lambda nom, f: Image.open(os.path.join(SORTIE, 'cas', nom, f)).convert('RGB')
    for n, (nom, f, h) in enumerate((('depart', 'jeu1.png', 52), ('derape', 'voiture_3.png', 52), ('derape', 'fenetre.png', 0), ('saut', 'jeu1.png', 52)), 1):
        im = vue(nom, f).crop((0, h, 1280, 640 if f == 'fenetre.png' else 790))
        im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS).save(os.path.join(IMG, 'voiture_%d.jpg' % n), quality=86, optimize=True)
    vue('depart', 'jeu1.png').crop((0, 60, 1280, 780)).resize((640, 360), Image.LANCZOS).save(os.path.join(ICI, '../../yopd/essai_voiture-1-hd.png'), optimize=True)
    projet_en_ligne()
