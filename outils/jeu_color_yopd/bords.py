"""Évite le fin liseré noir autour des dessins : les points transparents prennent la couleur du bord le plus proche. (lancé après images.js)"""
import glob, os
import numpy as np
from PIL import Image
for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'images', '*.png')):
    a = np.array(Image.open(f).convert('RGBA')).astype(float)
    if a[..., 3].min() == 255:
        continue
    c, plein = a[..., :3].copy(), a[..., 3] >= 128 if (a[..., 3] >= 128).any() else a[..., 3] > 0
    for _ in range(12):
        s, n = np.zeros_like(c), np.zeros(plein.shape)
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            p = np.roll(plein, (dy, dx), (0, 1)); s += np.roll(c, (dy, dx), (0, 1)) * p[..., None]; n += p
        neuf = ~plein & (n > 0)
        k = neuf & (a[..., 3] < 8)
        c[k] = (s / np.maximum(n, 1)[..., None])[k]
        plein |= neuf
    Image.fromarray(np.dstack([c, a[..., 3]]).round().astype('uint8')).save(f, optimize=True)
