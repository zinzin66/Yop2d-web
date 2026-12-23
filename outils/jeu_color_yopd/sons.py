#!/usr/bin/env python3
"""Sons et musique de « Color », entièrement calculés ici (aucun son pris ailleurs). python3 sons.py  (numpy et ffmpeg)"""
import os, subprocess, wave
import numpy as np
SR = 44100
R = np.random.default_rng(7)
ICI = os.path.dirname(os.path.abspath(__file__))
hz = lambda m: 440.0 * 2 ** ((m - 69) / 12)
T = lambda d: np.arange(int(d * SR)) / SR

def ecrire(nom, b, volume=0.8):
    if b.ndim == 1:
        b = np.stack([b, b], 1)
    b = b / np.abs(b).max() * volume
    w = '/tmp/%s.wav' % nom
    with wave.open(w, 'wb') as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes((b * 32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', w, '-c:a', 'libvorbis', '-q:a', '4', os.path.join(ICI, 'sons', nom + '.ogg')], check=True)
    os.remove(w)

def bulle(f0, f1, d):
    """Une goutte : une note qui monte très vite et s'éteint"""
    t = T(d); f = f0 + (f1 - f0) * (t / d) ** 1.7
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / d * 4.5) * np.minimum(t / 0.004, 1)

def pose(b, t, s, v=1.0, rond=False):
    i = int(t * SR) + np.arange(len(s))
    if rond:
        np.add.at(b, i % len(b), s * v)
    else:
        i = i[i < len(b)]; b[i] += s[:len(i)] * v

def marimba(m, d=0.9):
    t = T(d); f = hz(m)
    return (np.sin(2 * np.pi * f * t) * np.exp(-t * 5.5) + 0.28 * np.sin(2 * np.pi * f * 3.98 * t) * np.exp(-t * 17)) * np.minimum(t / 0.003, 1)

def nappe(m, d):
    t = T(d); f = hz(m); e = np.minimum(t / 0.7, 1) * np.minimum((d - t) / 0.9, 1)
    return sum(np.sin(2 * np.pi * f * k * h * t + h) / h ** 2 for h in (1, 2, 3) for k in (0.998, 1.002)) * e

# Verser la peinture : un « plouf » rond, puis des gouttes
b = np.zeros(int(0.75 * SR)); pose(b, 0, bulle(170, 520, 0.2))
for k in range(6): pose(b, 0.09 + 0.075 * k, bulle(420 + 90 * k, 980 + 150 * k, 0.1), 0.42 - 0.04 * k)
ecrire('pour', b, 0.75)
ecrire('tap', bulle(420, 900, 0.09), 0.5)
b = np.zeros(int(0.35 * SR)); pose(b, 0, bulle(300, 210, 0.13)); pose(b, 0.12, bulle(240, 160, 0.17)); ecrire('no', b, 0.5)
b = np.zeros(int(0.8 * SR))
for k, m in enumerate((84, 91)): pose(b, 0.06 * k, marimba(m, 0.7))
ecrire('star', b, 0.6)
b = np.zeros(int(2.4 * SR))
for k, m in enumerate((67, 72, 76, 79, 84)): pose(b, 0.11 * k, marimba(m, 1.2))
for m in (72, 76, 79, 88): pose(b, 0.66, marimba(m, 1.6), 0.6)
ecrire('win', b, 0.75)
b = np.zeros(int(1.6 * SR))
for k, m in enumerate((67, 64, 60)): pose(b, 0.24 * k, marimba(m, 1.0))
ecrire('lose', b, 0.6)

# La musique : 16 mesures à 92, douce (marimba, nappe, basse ronde), boucle sans coupure
tps = 60 / 92; mesure = 4 * tps; n = int(16 * mesure * SR); g = np.zeros(n); d = np.zeros(n)
ACCORDS = [(48, 64, 67, 71), (45, 60, 64, 67), (41, 60, 65, 69), (43, 59, 62, 67)] * 2 + [(41, 60, 64, 69), (43, 59, 62, 67), (40, 59, 64, 67), (45, 60, 64, 69), (41, 60, 65, 69), (43, 59, 62, 65), (48, 60, 64, 67), (43, 59, 62, 67)]
MELODIE = {0: [(0, 79), (1.5, 76), (2, 74), (3, 72)], 1: [(0.5, 76), (2, 79), (3, 81)], 2: [(0, 81), (1.5, 79), (2.5, 77)], 3: [(0, 74), (1, 76), (2, 79)],
           4: [(0, 84), (1.5, 83), (2, 79), (3, 76)], 5: [(0.5, 76), (1.5, 79), (3, 81)], 6: [(0, 79), (1, 77), (2.5, 72)], 7: [(0, 74), (2, 71)],
           8: [(0, 77), (1, 81), (2, 84)], 9: [(0, 83), (1.5, 79)], 10: [(0, 79), (1, 76), (2.5, 74)], 11: [(0, 72), (2, 76)],
           12: [(0, 77), (1.5, 76), (2.5, 74)], 13: [(0, 74), (1, 77), (2, 79)], 14: [(0, 76), (2, 72)], 15: [(2, 74), (3, 76)]}
for k, (basse, *notes) in enumerate(ACCORDS):
    t0 = k * mesure
    for m in notes:
        s = nappe(m, mesure + 0.9); pose(g, t0, s, 0.045, True); pose(d, t0 + 0.006, s, 0.045, True)
    for q, v in ((0, 0.34), (1.5, 0.2), (2.5, 0.24)):
        t = T(0.75); s = np.sin(2 * np.pi * hz(basse) * t) * np.exp(-t * 4) * np.minimum(t / 0.008, 1); pose(g, t0 + q * tps, s, v, True); pose(d, t0 + q * tps, s, v, True)
    for p in range(8):  # arpège
        s = marimba(notes[(0, 1, 2, 1)[p % 4]] + (12 if p in (3, 6) else 0)); droite = 0.5 + 0.3 * (-1) ** p
        pose(g, t0 + p * tps / 2, s, 0.13 * (1 - droite) * 2, True); pose(d, t0 + p * tps / 2, s, 0.13 * droite * 2, True)
    for q, m in MELODIE.get(k, ()):
        s = marimba(m, 1.4); pose(g, t0 + q * tps, s, 0.3, True); pose(d, t0 + q * tps, s, 0.3, True); pose(g, t0 + (q + 0.75) * tps, s, 0.08, True); pose(d, t0 + (q + 1.5) * tps, s, 0.05, True)
    for q in (1, 3):  # un petit frottement
        t = T(0.09); s = np.diff(R.standard_normal(len(t)), prepend=0) * np.exp(-t * 55); pose(g, t0 + q * tps, s, 0.035, True); pose(d, t0 + q * tps, s, 0.035, True)
ecrire('musique', np.stack([g, d], 1), 0.6)
