"""Maquette « Zone de contact » de YopNext : met les images (packs CC0 du site) dans modele.html -> index.html."""
import base64, json, pathlib
ici = pathlib.Path(__file__).parent
packs = ici.parent.parent / 'packs'
L = [('garcon', 'Garçon', 'cartoon/Animations/garcon/repos/garcon_repos_1.webp', 378, 420, 0),
     ('vaisseau', 'Vaisseau', 'tir_spatial/Vaisseaux/vaisseau_7.png', 270, 222, 1),
     ('arbre', 'Arbre', 'ruines/Decors/arbre_1.png', 184, 256, 0)]
d = {i: dict(nom=n, w=w, h=h, px=p, src='data:image/%s;base64,%s' % (f.rsplit('.')[-1], base64.b64encode((packs / f).read_bytes()).decode())) for i, n, f, w, h, p in L}
(ici / 'index.html').write_text((ici / 'modele.html').read_text().replace('/*IMAGES*/', json.dumps(d, ensure_ascii=False)))
