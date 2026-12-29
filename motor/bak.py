"""Önizleme: bak, serit, kisi."""
import sys, os, cv2, numpy as np
from isyukle import S, C, CIKTI
from ortak import FPS
k, r = sys.argv[1], sys.argv[2:]
if k == "bak":
    y = f"{CIKTI}/bak.jpg"; C.bak(y, r[0] if r else ",".join(q[0] for q in C.CEKIM[:6]))
elif k == "serit":
    D = {q[0]: q[2] / FPS for q in C.CEKIM}
    if not r or r[0] not in D: sys.exit(f"HATA: çekim adı gerekli. Olanlar: {', '.join(D)}")
    y = f"{CIKTI}/serit-{r[0]}.jpg"; C.bak(y, ",".join(f"{r[0]}@{D[r[0]] * u:.3f}" for u in (.02, .2, .4, .6, .8, .98)))
else:
    from kisi import Kisi, sayfa
    K = {v.ad: v for v in vars(S).values() if isinstance(v, Kisi)}
    if not K: sys.exit("HATA: sahne.py içinde Kisi(...) ile kurulmuş karakter yok")
    if r and r[0] not in K: sys.exit(f"HATA: '{r[0]}' adlı karakter yok. Olanlar: {', '.join(K)}")
    for ad in r or K: y = f"{CIKTI}/kisi-{ad}.jpg"; C.yaz(y, sayfa(K[ad])); print("Karakter sayfası:", y)
    sys.exit()
print("Görüntü:", y)
