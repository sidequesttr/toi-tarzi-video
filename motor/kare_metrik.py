"""Bir karenin stil ölçümleri. Her kare önce 458 px genişliğe indirilir; hedefler de bu ölçekte alındı.
Ölçek sabit kalmazsa keskinlik ve çizgi değerleri karşılaştırılamaz."""
import cv2
import numpy as np

W = 458

def kucult(img, nearest=False):
    h = int(round(img.shape[0] * W / img.shape[1]))
    if img.shape[1] == W:
        return img
    return cv2.resize(img, (W, h), interpolation=cv2.INTER_NEAREST if nearest else cv2.INTER_AREA)

def _lab(bgr):
    lab = cv2.cvtColor(bgr.astype(np.float32) / 255, cv2.COLOR_BGR2LAB)
    return lab[..., 0], lab[..., 1], lab[..., 2]

def _std(L, w):
    return np.sqrt(np.maximum(cv2.blur(L * L, (w, w)) - cv2.blur(L, (w, w)) ** 2, 0))

def _keskinlik(L, G, m):
    """Kenar keskinliği: gradyan / yerel aralık. Sert kenar ~0.42, belirgin flu kenar ~0.13. Kenar yoksa nan."""
    k = np.ones((11, 11))
    r = cv2.dilate(np.where(m, L, -1e3).astype(np.float32), k) - cv2.erode(np.where(m, L, 1e3).astype(np.float32), k)
    e = m & (r > 8)
    if e.sum() < 0.03 * m.sum() or e.sum() < 150:
        return float("nan")
    return float(np.percentile((G / np.maximum(r, 1))[e], 95))

def _cizgi(bgr, m, sc=4):
    """Karakter çizgisi: genişlik (kare genişliğinin %'si), renk (Lab a,b) ve L."""
    big = cv2.resize(bgr, None, fx=sc, fy=sc, interpolation=cv2.INTER_CUBIC)
    L, a, b = _lab(big)
    mm = cv2.resize(cv2.dilate(m.astype(np.uint8), np.ones((5, 5), np.uint8)), (big.shape[1], big.shape[0]), interpolation=cv2.INTER_NEAREST) > 0
    q = (9 * sc) | 1
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (q, q))
    hi, lo = cv2.morphologyEx(L, cv2.MORPH_CLOSE, ker), cv2.erode(L, ker)
    ink = ((hi - L > 18) & (L < (hi + lo) / 2) & (lo < 50) & mm).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(ink, connectivity=8)
    ok = np.zeros(n, bool); ok[1:] = st[1:, cv2.CC_STAT_AREA] > 60 * sc
    ink = ok[lab].astype(np.uint8)
    if ink.sum() < 800:
        return None
    dt = cv2.distanceTransform(ink, cv2.DIST_L2, 5)
    rid = (ink > 0) & (dt >= cv2.dilate(dt, np.ones((3, 3))) - 1e-6) & (dt > 1)
    if rid.sum() < 150:
        return None
    w = 2 * dt[rid] / sc / W * 100
    core = rid & (dt >= np.median(dt[rid]))
    return dict(cizgi_en=float(np.median(w)), cizgi_L=float(np.median(L[core])),
                cizgi_a=float(np.median(a[core])), cizgi_b=float(np.median(b[core])))

def _ten(L, a, b, m):
    s = m & (L > 78) & (np.hypot(a, b) < 16)
    if s.sum() < 0.05 * m.sum() or s.sum() < 200:
        return float("nan")
    return float(np.percentile(L[s], 75))

def olc(bgr, maske=None, haric=None):
    """bgr: kare; maske: karakter/özne alanı; haric: ölçülmeyecek alan (etiket, arayüz, öndeki flu nesne)."""
    c = kucult(bgr)
    h, w = c.shape[:2]
    al = np.ones((h, w), bool)
    al[:3] = al[-3:] = al[:, :3] = al[:, -3:] = False
    if haric is not None:
        al &= kucult(haric.astype(np.uint8), True) == 0
    L, a, b = _lab(c)
    G = np.hypot(cv2.Sobel(L, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(L, cv2.CV_32F, 0, 1, ksize=3)) / 8
    ch = np.hypot(a, b)
    r = dict(parlaklik=float(L[al].mean()), kontrast=float(L[al].std()), doygunluk=float(ch[al].mean()),
             olu_alan=float((_std(L, 9)[al] < .25).mean() * 100))
    if maske is not None:
        m = kucult(maske.astype(np.uint8), True) > 0
        r["ozne_alani"] = float(m.mean() * 100)
        bg = (cv2.dilate(m.astype(np.uint8), np.ones((17, 17), np.uint8)) == 0) & al
        bg = cv2.erode(bg.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        s = m & al
        r["ozne_kesk"] = _keskinlik(L, G, s)
        r["ten_L"] = _ten(L, a, b, s)
        if bg.mean() > .05:
            r["fon_kesk"] = _keskinlik(L, G, bg)
            r["fon_olu"] = float((_std(L, 9)[bg] < .25).mean() * 100)
            r["fon_L"] = float(L[bg].mean()); r["fon_C"] = float(ch[bg].mean())
            r["fon_a"] = float(a[bg].mean()); r["fon_b"] = float(b[bg].mean())
        z = _cizgi(c, s)
        if z:
            r.update(z)
    return r
