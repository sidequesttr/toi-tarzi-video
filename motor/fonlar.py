"""Hazır fonlar: liste, resimli tablo ve yer ızgarası.
python3 toi.py fonlar          listeyi yazar, referans/fonlar.jpg tablosunu gösterir
python3 toi.py izgara AD fon   fonun üstüne metre ızgarası çizer: kişiyi hangi X, Y'ye koyacağını okursun"""
import sys, os, glob, math
if len(sys.argv) < 2: os.environ.setdefault("TOI_IS", ".")
import ortak; from ortak import *
from PIL import Image, ImageDraw, ImageFont
YAZI = os.path.join(ortak._M, "yazi", "Lato-Bold.ttf")
def oku(ad):
    for k in FON:
        for u in ("jpg", "png"):
            if os.path.exists(f"{k}/{ad}.{u}"): g = cv2.imread(f"{k}/{ad}.{u}")[..., ::-1]; return cv2.resize(g, (W, H)) if g.shape[:2] != (H, W) else g
    sys.exit(f"HATA: '{ad}' adlı fon yok")
def izgara(ad):
    im = Image.fromarray(oku(ad).copy()); d = ImageDraw.Draw(im); f = ImageFont.truetype(YAZI, 24)
    if kj(ad) is None: sys.exit(f"HATA: '{ad}' için kamera dosyası (.json) yok; düz resimde DuzKam kullan")
    K = Kam3(ad); m = K.m; on = lambda x, y, z: -(m @ [x, y, z, 1])[2] > .15; A = np.arange(-5, 5.01, .5); P = lambda x, y, z=0: tuple(float(q) for q in K(x, y, z)[:2])
    for x in A:
        for y0, y1 in zip(A, A[1:]):
            if on(x, y0, 0) and on(x, y1, 0): d.line([P(x, y0), P(x, y1)], fill=(44, 17, 102) if x % 1 == 0 else (150, 120, 200), width=4 if x == 0 else 2)
            if on(y0, x, 0) and on(y1, x, 0): d.line([P(y0, x), P(y1, x)], fill=(200, 40, 90) if x % 1 == 0 else (230, 150, 180), width=4 if x == 0 else 2)
    for x in range(-5, 6):
        for y in range(-5, 6):
            if on(x, y, 0):
                p = P(x, y)
                if 0 < p[0] < W - 80 and 0 < p[1] < H - 20: d.text(p, f"{x},{y}", font=f, fill=(255, 255, 255), stroke_width=4, stroke_fill=(44, 17, 102))
    return np.array(im)
if __name__ == "__main__":
    if len(sys.argv) > 1: y = os.environ["TOI_IS"] + f"/cikti/izgara-{sys.argv[1]}.jpg"; os.makedirs(os.path.dirname(y), exist_ok=True); cv2.imwrite(y, izgara(sys.argv[1])[..., ::-1]); print("Izgara (sayılar metre: X,Y; yükseklik 0 = yer):", y)
    else: print(open(os.path.join(os.path.dirname(ortak._M), "referans", "fonlar.md"), encoding="utf-8").read())
