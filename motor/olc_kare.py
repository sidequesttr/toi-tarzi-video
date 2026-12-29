"""Seçilen kareleri Toi'nin ölçülen değerleriyle karşılaştırır (kare_kontrol.py). python3 toi.py olc IS [el|yuz|genis]
Ölçülecek kareler sahne.py'deki OLC sözlüğünde. Maske: aynı kare siyah ve beyaz fonla çizilir, değişmeyen yer karakterdir."""
import sys, os, subprocess, numpy as np, cv2
from isyukle import S, C, CIKTI, MOTOR; from ortak import FPS
K = getattr(S, "OLC", {}); C.HIZLI = False; D = CIKTI + "/olcum"; os.makedirs(D, exist_ok=True); ger = S.fon; ad = {c[0]: (c, b) for c, b in zip(C.CEKIM, C.BAS)}
if not K: sys.exit('HATA: sahne.py içine ölçülecek kareleri yaz, örnek: OLC = {"el": ["cekim@.9"], "yuz": ["cekim@1"], "genis": ["cekim@1"]}')
if len(sys.argv) > 1: K = {sys.argv[1]: K[sys.argv[1]]}
for tip, l in K.items():
    for x in l:
        n, t = x.split("@"); i = ad[n][1] + int(float(t) * FPS); S.fon = ger; g = C.kare(i); q = []
        for v in (0., .5): S.fon = lambda a, tur=None, v=v: ger(a) * 0 + v if not str(a).endswith("_on") else ger(a); q.append(C.kare(i))
        m = np.abs(q[0] - q[1]).max(2) < .04; f0 = S.flu; S.flu = lambda a, s: a * 0; r_ = []
        for v in (0., .5): S.fon = lambda a, tur=None, v=v: ger(a) * 0 + v if not str(a).endswith("_on") else ger(a); r_.append(C.kare(i))
        S.flu = f0; h = (np.abs(r_[0] - r_[1]).max(2) >= .04) & (np.abs(q[0] - q[1]).max(2) < .97 * np.abs(r_[0] - r_[1]).max(2) - .02); m &= ~h  # öndeki ve arkadaki flu katman ölçülmez
        S.fon = ger; p = f"{D}/{n}_{tip}.png"; C.yaz(p, g); cv2.imwrite(p[:-4] + "_haric.png", h.astype(np.uint8) * 255); cv2.imwrite(p[:-4] + "_maske.png", m.astype(np.uint8) * 255)
        r = subprocess.run([sys.executable, MOTOR + "/kare_kontrol.py", p, "--maske", p[:-4] + "_maske.png", "--haric", p[:-4] + "_haric.png", "--tip", tip], capture_output=True, text=True); print("==", x, tip); print((r.stdout + r.stderr[-300:]).strip())
