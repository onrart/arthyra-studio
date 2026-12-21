"""Marka logosundan (logo-seffaf.png) A ve halka darbelerinin iki kenarını çıkarır, docs/assets/3d/logo-path.js yazar.

Yalnız logo değişirse gerekir: python tools/trace_logo.py  (numpy, scipy, Pillow, contourpy)
"""
from pathlib import Path
import json
import numpy as np
from PIL import Image
from contourpy import contour_generator
from scipy.ndimage import gaussian_filter, gaussian_filter1d

ROOT = Path(__file__).resolve().parents[1]
a = np.asarray(Image.open(ROOT.parent / 'marka/arthyra-studio/logo-seffaf.png').convert('RGBA')).astype(float)
copper = np.clip((a[..., 0] - a[..., 2] - 45) / 60, 0, 1) * a[..., 3] / 255
copper[765:] = 0
line = max(contour_generator(z=gaussian_filter(copper, .7)).lines(.5), key=len)[:-1]

def at(x, y):
    return int(np.argmin(np.hypot(line[:, 0] - x, line[:, 1] - y)))

def run(start, stop):
    """Kontur üzerinde start→stop arası, kısa yön."""
    i, j, n = at(*start), at(*stop), len(line)
    f = [(i + k) % n for k in range((j - i) % n + 1)]
    b = [(i - k) % n for k in range((i - j) % n + 1)]
    return line[f if len(f) <= len(b) else b]

def resample(p, n):
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    t = np.linspace(0, s[-1], n)
    return np.c_[np.interp(t, s, p[:, 0]), np.interp(t, s, p[:, 1])]

# Kesişimin dört köşesi ve darbelerin uçları (logo pikselleri)
P1, P2, P3, P4 = (787, 405), (863, 390), (881, 446), (815, 461)
A0, A1, R0, R1 = (403, 471), (975, 752), (820, 238), (513, 736)
STROKES = {
    'a': [([A0, (689, 96)], [A0, (664, 214)], 70), ([(689, 96), P2], [(664, 214), P1], 50),
          ([P2, P3], [P1, P4], 10), ([P3, A1], [P4, A1], 50)],
    'ring': [([R0, (1011, 351)], [R0, (944, 325)], 45), ([(1011, 351), P3], [(944, 325), P2], 30),
             ([P3, P4], [P2, P1], 12), ([P4, (366, 645)], [P1, (283, 617)], 75), ([(366, 645), R1], [(283, 617), R1], 45)],
}
BRIDGES = [{P2, P3}, {P1, P4}, {P3, P4}, {P1, P2}]
out = {}
for name, parts in STROKES.items():
    edges = []
    for side in (0, 1):
        pts = []
        for part in parts:
            (p, q), n = part[side], part[2]
            seg = np.array([line[at(*p)], line[at(*q)]]) if {p, q} in BRIDGES else run(p, q)
            pts.append(resample(seg, n)[(1 if pts else 0):])
        e = np.vstack(pts)
        s = gaussian_filter1d(e, 2.2, axis=0, mode='nearest')
        s[0], s[-1] = e[0], e[-1]
        edges.append(s)
    # Merkez (647, 424); birim = 330 px; y yukarı
    out[name] = [[round(float(v), 4) for x, y in e for v in ((x - 647) / 330, (424 - y) / 330)] for e in edges]
(ROOT / 'docs/assets/3d/logo-path.js').write_text(
    '// tools/trace_logo.py üretir; elle düzenleme. Her darbe: [kenar1, kenar2], düz x,y dizisi.\nexport default ' + json.dumps(out, separators=(',', ':')) + ';\n', encoding='utf-8')
print({k: len(v[0]) // 2 for k, v in out.items()}, 'contour', len(line))
