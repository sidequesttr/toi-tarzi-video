"""Çekim listesini sahne.py'deki işlevlere bağlar. cekim-listesi.json'daki 'c03' çekimini sahne.py'deki `def s_c03(t, T):` çizer; işlev henüz yoksa yerine yazılı bir taslak kare konur, böylece film ilk andan sona kadar oynar."""
import os, json
from ortak import *
from PIL import Image, ImageDraw, ImageFont
RENK = dict(genis=("#F3D9B8", "#D9A98C"), yuz=("#F6CFC8", "#C98AA0"), el=("#CFE3DC", "#7FA9A4"), esya=("#E4DAF2", "#9C8AC4"))
def taslak(ad, metin="", plan="genis", gorunen=""):
    a, b = [np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255 for h in RENK.get(plan, RENK["genis"])]; g = a + (b - a) * (YY / H)[..., None]
    im = Image.new("L", (W, H), 0); d = ImageDraw.Draw(im); y = 300
    for s, boy in ((f"{ad}  ({plan})", 90), (metin, 58), (gorunen, 46), ("taslak: bu çekim daha çizilmedi", 40)):
        f = ImageFont.truetype(_M_YAZI, boy); satir = ""
        for k in s.split() + [None]:
            if k is None or d.textlength(satir + " " + k, font=f) > 1500: d.text(((W - d.textlength(satir, font=f)) / 2, y), satir, font=f, fill=255); y += boy * 1.3; satir = k or ""
            else: satir = (satir + " " + k).strip()
        y += 40
    m = np.asarray(im, np.float32)[..., None] / 255; g = (g * (1 - m) + m * np.array([.17, .07, .40], np.float32)).astype(np.float32)
    def cek(t, T): return cek_fon(g, 1 + .03 * t / T)
    cek.taslak = True; return cek
_M_YAZI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "yazi", "Lato-Bold.ttf")
def listeden(D):
    """sahne.py'nin son satırı: CEKIM = listeden(globals())"""
    IS = os.path.dirname(os.path.abspath(D["__file__"])); L = json.load(open(IS + "/cekim-listesi.json", encoding="utf-8"))["cekimler"]
    fazla = [k for k in D if k.startswith("s_c") and callable(D[k]) and k[2:] not in {q["ad"] for q in L}]
    if fazla: print("UYARI: listede karşılığı olmayan işlev:", ", ".join(fazla))
    return [(q["ad"], D.get("s_" + q["ad"]) or taslak(q["ad"], q["metin"], q["plan"], q.get("gorunen", "")), int(q["kare"])) for q in L]
