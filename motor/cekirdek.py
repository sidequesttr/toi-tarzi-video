"""Çekimleri film karesine çeviren ortak bölüm: hareket bulanıklığı, köşe karartma, gren, kaydetme. isyukle.py işin CEKIM listesini buraya verir."""
import math, os, cv2, numpy as np
from ortak import W, H, FPS, VIN
CEKIM, BAS = [], np.array([0])
HIZLI = True; TEK_HIZLI = bool(os.environ.get("TEK_HIZLI"))
def kur(cekim):
    """cekim: [(ad, işlev(t, T), kare sayısı, ara kare)]"""
    global CEKIM, BAS; CEKIM = [tuple(q) if len(q) == 4 else (*q, 3) for q in cekim]; BAS = np.cumsum([0] + [int(q[2]) for q in CEKIM])
def kare(i):
    """i. film karesi: çekimi bul, alt karelerin ortalaması (hareket bulanıklığı), vinyet, gren."""
    k = int(np.searchsorted(BAS, i, "right") - 1); ad, f, n, alt = CEKIM[k]; j = i - BAS[k]; T = n / FPS
    F = lambda u: f(max(0, (j + (u - .5) * .5) / FPS), T); u0, u1 = F(.5 / alt), F(1 - .5 / alt) if alt > 1 else None
    if alt == 1: return bitis(u0, i)
    if HIZLI and (np.abs(u0 - u1).max(2)[::4, ::4] > .2).mean() > .003:  # hızlı hareket: az ara kare hayalet iz yapar
        n_ = ara_say(u0, u1, alt)
        if n_ > alt: return bitis(sum(F((q + .5) / n_) for q in range(n_)) / n_, i)
    if TEK_HIZLI: return None
    return bitis((u0 + u1 + sum(F((q + .5) / alt) for q in range(1, alt - 1))) / alt, i)
def ara_say(a, b, en_az):
    """Karede en hızlı parça kaç piksel gidiyor? 2,5 pikselde bir ara kare. Akış tutmuyorsa (çok hızlı, küçük nesne) 20."""
    p, q = [cv2.resize((np.clip(x, 0, 1) * 255).astype(np.uint8), (960, 540), interpolation=cv2.INTER_AREA) for x in (a, b)]; f = cv2.DISOpticalFlow_create(1).calc(cv2.cvtColor(p, 6), cv2.cvtColor(q, 6), None)
    y, x = np.mgrid[0:540, 0:960].astype(np.float32); w = cv2.remap(q, x + f[..., 0], y + f[..., 1], cv2.INTER_LINEAR, borderMode=1); kalan = (np.abs(w.astype(int) - p).max(2) > 60).mean()
    if kalan > .0012: return 20
    d = np.percentile(np.hypot(f[..., 0], f[..., 1]), 99.7) * 2; return int(np.clip(math.ceil(d / 2.5), en_az, 20))
def bitis(g, i): return np.clip(np.clip(g, 0, 1) * VIN + np.random.RandomState(i).normal(0, .006, (H, W, 1)).astype(np.float32), 0, 1)
def yaz(yol, g): cv2.imwrite(yol, (g[..., ::-1] * 255 + .5).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 1] if yol.endswith("png") else [cv2.IMWRITE_JPEG_QUALITY, 93])
def bak(yol, istek):
    """istek: 'cekim@saniye,cekim@saniye'. Tek kare tam boy, birden çoğu ikişerli tablo."""
    D = {q[0]: q for q in CEKIM}; R = []
    for a in istek.split(","):
        ad, _, t = a.partition("@")
        if ad not in D: raise SystemExit(f"HATA: '{ad}' adlı çekim yok. Olanlar: {', '.join(D)}")
        q = D[ad]; T = q[2] / FPS; t = float(t) if t else T * .5; R.append(bitis(q[1](min(t, T), T), 0))
    if len(R) > 1:
        R = [cv2.resize(r, (960, 540), interpolation=cv2.INTER_AREA) for r in R]; R += [R[-1] * 0] if len(R) % 2 else []
    yaz(yol, np.vstack([np.hstack(R[k:k + 2]) for k in range(0, len(R), 2)]) if len(R) > 1 else R[0])
