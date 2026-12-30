"""Yeni karakter kurucu. Bir karakter = bir satır tarif:

    AYSE = Kisi("ayse", yas="yasli", sac="topuz", sac_renk="#D8D3E6", sapka="yazma", gozluk="#C98A3C", kiyafet="hirka", renk="#4F9A94")

Kafa, gövde, kol, el, ayakta duruş, yürüyüş ve oturuş aynı çizgi dilinde hazır gelir; aynı tarif her çekimde aynı kişiyi verir.
yas: cocuk | yetiskin | yasli        sac: kel | kisa | yandan | daginik | kivircik | kut | uzun | topuz | at
sapka: None | kasket | bere | yazma | hasir      gozluk, biyik, sakal: None ya da renk      kirpik, kupe: True/False
kiyafet: kazak | gomlek | hirka | elbise | kapusonlu   desen: duz | cizgili | puanli | ekose       onluk: None ya da renk
yapi: klasik (kulaklı, burunlu, 3,5 kafa boy) | daire (ölçülen Toi oranı: tam daire kafa, kulak ve burun yok, 2,6 kafa boy)
Karakter sayfası (kullanıcıya göster, onay al): python3 toi.py kisi IS AD"""
from ortak import *
from el3 import el, POZLAR
import kisiler
MOR = (44, 17, 102)
def koyu(h, k=.30):
    """Rengin gölgesi: siyaha değil mora kaçar (Toi'nin gölge dili)."""
    r = [int(h[i:i + 2], 16) for i in (1, 3, 5)]; m = (70, 24, 84); return "#%02X%02X%02X" % tuple(int(a * (1 - k) + b * k) for a, b in zip(r, m))
def acik(h, k=.35): r = [int(h[i:i + 2], 16) for i in (1, 3, 5)]; return "#%02X%02X%02X" % tuple(int(a * (1 - k) + b * k) for a, b in zip(r, (255, 240, 225)))
YUZ = dict(cocuk=[(0, -90), (62, -74), (96, -20), (96, 30), (74, 72), (36, 94), (0, 97), (-36, 94), (-74, 72), (-96, 30), (-96, -20), (-62, -74)],
    yetiskin=[(0, -86), (58, -70), (90, -20), (88, 26), (68, 66), (32, 90), (0, 95), (-32, 90), (-68, 66), (-88, 26), (-90, -20), (-58, -70)],
    yasli=[(0, -94), (62, -76), (95, -22), (94, 24), (76, 68), (38, 92), (0, 97), (-38, 92), (-76, 68), (-94, 24), (-95, -22), (-62, -76)])
def tel(c, ps, cr, en=3, al=.6): [c.cizgi(p, en, cr, al, incel=.35) for p in ps]
def agiz_ciz(c, mx, my, agiz, ac=0., k=1.):
    """gul: gülümser | duz | uzgun | ac: konuşur (ac=0..1 ile oynat) | genis: güler, dişli | o: şaşkın | sik: diş sıkar | kucuk"""
    AG = "#5B1A52"; DIL = "#F27A93"; i = c.ink * .8
    if agiz == "gul": c.cizgi([(mx - 18 * k, my - 2), (mx - 7 * k, my + 7), (mx + 7 * k, my + 7), (mx + 18 * k, my - 3)], 5.4)
    elif agiz == "duz": c.cizgi([(mx - 11 * k, my + 3), (mx + 11 * k, my + 2)], 5.4)
    elif agiz == "uzgun": c.cizgi([(mx - 15 * k, my + 9), (mx - 6 * k, my + 2), (mx + 6 * k, my + 2), (mx + 15 * k, my + 9)], 5.4)
    elif agiz == "kucuk": c.cizgi([(mx - 8 * k, my), (mx, my + 5), (mx + 8 * k, my)], 5.4)
    elif agiz == "ac": h = 8 + 22 * ac; c.sekil(blob([(mx - 15, my - 4), (mx, my - 8), (mx + 15, my - 4), (mx + 13, my + h * .7), (mx, my + h), (mx - 13, my + h * .7)]), AG, ink=i, ic=lambda: (c.dolgu(elips(mx, my + h, 13, 10), DIL), c.dolgu(elips(mx, my - 7, 12, 4.5), "#FFFFFF")))
    elif agiz == "genis": h = 14 + 20 * ac; c.sekil(egri([(mx - 28 * k, my - 6), (mx, my - 1), (mx + 28 * k, my - 6), (mx + 20 * k, my + h * .7), (mx, my + h), (mx - 20 * k, my + h * .7)], True), AG, ink=i, ic=lambda: (c.dolgu(elips(mx, my + h, 17, 12), DIL), c.dolgu(dort(mx, my - 2, 44, 11, 4), "#FFFFFF")))
    elif agiz == "o": c.sekil(elips(mx, my + 5, 9 + 3 * ac, 10 + 9 * ac), AG, ink=i, ic=lambda: c.dolgu(elips(mx, my + 17 + 6 * ac, 9, 8), DIL))
    elif agiz == "sik": c.sekil(dort(mx, my + 5, 40, 16, 7), "#FFFFFF", ink=i, ic=lambda: [c.cizgi([(mx + q * 10, my - 6), (mx + q * 10, my + 16)], 2.2, "#A894D6", .9) for q in (-1, 0, 1)])
    else: raise SystemExit(f"HATA: '{agiz}' adlı ağız yok. Olanlar: gul duz uzgun kucuk ac genis o sik")

class Kisi:
    SAC = ("kel", "kisa", "yandan", "daginik", "kivircik", "kut", "uzun", "topuz", "at"); KIYAFET = ("kazak", "gomlek", "hirka", "elbise", "kapusonlu"); YAPI = ("klasik", "daire"); SAPKA = (None, "kasket", "bere", "yazma", "hasir")
    def __init__(s, ad, yas="yetiskin", sac="kisa", sac_renk="#6B3F2A", sapka=None, sapka_renk="#C9506A", gozluk=None, biyik=None, sakal=None, kirpik=False, kupe=False, goz_renk="#33125F",
                 kiyafet="kazak", renk="#3F8FA8", desen="duz", desen_renk="#FFF1D8", ic_renk="#FBEBCB", onluk=None, alt="#54466E", ayakkabi="#5A3425", yapi="klasik"):
        for deger, liste, soz in ((yas, YUZ, "yas"), (sac, s.SAC, "sac"), (kiyafet, s.KIYAFET, "kiyafet"), (yapi, s.YAPI, "yapi"), (sapka, s.SAPKA, "sapka"), (desen, ("duz", "cizgili", "puanli", "ekose"), "desen")):
            if deger not in liste: raise SystemExit(f"HATA: {ad}: {soz}='{deger}' yok. Olanlar: {', '.join(map(str, liste))}")
        s.__dict__.update({k: v for k, v in locals().items() if k not in ("s", "deger", "liste", "soz")}); s.sg, s.si = koyu(sac_renk, .38), acik(sac_renk); s.rg = koyu(renk); s.manset = (ic_renk, koyu(ic_renk, .16)) if kiyafet in ("hirka", "gomlek") else None; s.dar = .72 if yapi == "daire" else 1.
    # ---------------- kafa ----------------
    def _arka_sac(s, c, dx, dy, sal):
        K, G, I = s.sac_renk, s.sg, s.si; g = (-10, -10, G, .85, .8)
        if s.sac == "topuz" and s.sapka is None:
            c.it(dx * -.25 + sal * 2, -124, 1, sal * 2); c.sekil(blob([(-52, 10), (-60, -26), (-32, -56), (12, -62), (52, -38), (58, 2), (32, 32), (-26, 34)]), K, golge=(-8, -10, G, .8, .9), ic=lambda: (tel(c, [[(-48, 6), (-18, -40), (40, -34)], [(-36, 22), (4, -18), (52, -10)], [(-8, 32), (22, 6), (50, 12)]], G, 4), c.cizgi([(-36, -24), (-10, -46), (20, -50)], 7, I, .7, incel=.4))); c.cik()
        if s.sac == "at" and s.sapka != "yazma":
            c.sekil(uzuv([(70, -70), (124, -58), (142 + sal * 6, 6), (126 + sal * 12, 70), (138 + sal * 14, 96)], [20, 28, 27, 17, 3]), K, golge=g, ic=lambda: tel(c, [[(80, -72), (128, -40), (138 + sal * 8, 60)], [(76, -60), (116, -30), (124 + sal * 8, 60)]], G)); c.sekil(elips(84, -72, 13, 17, 30), s.sapka_renk, golge=(-3, -4, koyu(s.sapka_renk), .9, .8), ink=c.ink * .8)
        if s.sac in ("uzun", "kut"):
            u = 178 if s.sac == "uzun" else 78; c.sekil(blob([(0, -112), (66, -100), (110, -44), (118, 20), (116 + sal * 3, u * .72), (88 + sal * 5, u), (36, u - 8), (-36, u - 8), (-88 + sal * 5, u), (-116 + sal * 3, u * .72), (-118, 20), (-110, -44), (-66, -100)]), K, golge=g, ic=lambda: tel(c, [[(q * 26, -108), (q * 84, -46), (q * (96 + 4 * sal * q), u - 14)] for q in (-1, 1)], G))
        if s.sac == "kivircik": c.sekil([elips(96 * math.cos(b), -26 + 88 * math.sin(b), 34) for b in np.radians(np.arange(150, 392, 22))], K, golge=g)
        if s.sac in ("topuz", "at", "kisa", "yandan", "daginik"): c.sekil(blob([(0, -108), (60, -94), (102, -46), (107, 6), (99, 46), (80, 70), (-80, 70), (-99, 46), (-107, 6), (-102, -46), (-60, -94)]), K, golge=g)
    def _on_sac(s, c, dx, dy, sal):
        K, G, I = s.sac_renk, s.sg, s.si; g = (-6, -9, G, .78, .85); x = dx * .4
        if s.sac == "kel":
            for q in (-1, 1): fx = q * 88 + (dx * .35 if q * dx > 0 else -dx * .3); c.sekil(blob([(fx + q * 6, -40), (fx + q * 13, -8), (fx + q * 5, 26), (fx - q * 8, 30), (fx - q * 9, 0), (fx - q * 8, -26)]), K, ink=c.ink * .8, golge=(-3 * q, -4, G, .8, .8))
            c.cizgi([(-30 + x, -68), (4 + x, -75), (38 + x, -64)], 6, "#FFFFFF", .8, incel=.4); return
        if s.sac in ("topuz", "at", "uzun"): p = [blob([(-24 + x, -99), (-62, -86), (-95, -42), (-99, 4), (-86, -8), (-74, -36), (-36, -58), (12 + x, -72), (8 + x, -99)]), blob([(-2 + x, -101), (46, -93), (86, -57), (99, 2), (88, -8), (70, -36), (30, -62), (4 + x, -74)])]
        elif s.sac == "kut": p = blob([(-100, 14), (-106, -40), (-66, -96), (0, -110), (66, -96), (106, -40), (100, 14), (88, -22), (58, -30), (0 + x, -34), (-58, -30), (-88, -22)])
        elif s.sac == "kisa": p = blob([(-99, 0), (-106, -44), (-74, -98), (-10, -118), (56, -108), (102, -58), (99, 0), (88, -34), (60, -58), (14 + x, -56), (-34 + x, -62), (-78, -42)])
        elif s.sac == "yandan": p = blob([(-99, 0), (-108, -46), (-80, -98), (-20, -124), (50, -114), (104, -66), (99, 0), (90, -36), (70, -66), (30 + x, -48), (-34 + x, -34), (-80, -46)])
        elif s.sac == "daginik": p = blob([(-97, 6), (-108, -36), (-90, -84), (-58, -92), (-44, -122), (-14, -108), (10, -134), (30, -110), (66, -112), (74, -84), (106, -48), (98, 4), (86, -30), (64, -52), (46, -30), (28, -56), (2, -36), (-16, -60), (-42, -32), (-62, -54), (-86, -28)])
        else: p = [elips(-84 + k * 28, -74 - 26 * math.sin(math.pi * k / 6), 31) for k in range(7)]
        ic = lambda: (tel(c, [[(-6 + x, -100), (-52, -74), (-90, -20)], [(2 + x, -98), (-34, -76), (-70, -40)], [(8 + x, -100), (52, -76), (90, -20)], [(8 + x, -94), (40, -72), (70, -40)]], G, 3.3), c.cizgi([(-68, -70), (-42, -88), (-14, -97)], 7, I, .7, incel=.4), c.cizgi([(36, -90), (60, -78), (76, -60)], 6, I, .5, incel=.4))
        if s.sac == "kivircik": ic = lambda: [c.cizgi([(q[0] + 13 * math.cos(b), q[1] + 13 * math.sin(b)) for b in np.linspace(.6, 4.6, 9)], 3.4, G, .8, incel=.3) for q in [(-84 + k * 28, -74 - 26 * math.sin(math.pi * k / 6)) for k in range(7)]]
        c.sekil(p, K, golge=g, ic=ic)
        if s.sac in ("topuz", "at"): [c.sekil(uzuv([(q * 90, -14), (q * 99, 26), (q * 91 + sal * 4, 56), (q * 98 + sal * 6, 76)], [8, 8, 6, 2]), K, ink=c.ink * .85, golge=(-3, -3, G, .8, .8)) for q in (-1, 1)]
    def _sapka(s, c, dx, dy):
        R, G = s.sapka_renk, koyu(s.sapka_renk)
        if s.sapka == "kasket": kisiler.kasket_ciz(c, dx, dy, 1., R, G)
        elif s.sapka == "bere": kisiler.bere_ciz(c, dx, dy, R, G)
        elif s.sapka == "yazma":  # başörtüsü: alın bandı, yanlardan çene altına iner, kenarı oyalı
            p = blob([(-86 + dx * .2, 60), (-112, 20), (-114, -44), (-76, -104), (0, -122), (76, -104), (114, -44), (112, 20), (86 + dx * .2, 60), (84 + dx * .4, 10), (72 + dx * .5, -34), (38 + dx * .5, -58), (0 + dx * .5, -64), (-38 + dx * .5, -58), (-72 + dx * .5, -34), (-84 + dx * .4, 10)])
            c.sekil(p, R, golge=(-9, -10, G, .8, .9), ic=lambda: ([s._cicek(c, x, y, 7.5) for x, y in ((-92, -20), (-84, -68), (-48, -94), (0, -100), (48, -94), (84, -68), (92, -20), (-98, 24), (98, 24), (-26, -78), (28, -78))], tel(c, [[(-60, -100), (-92, -50), (-96, 20)], [(60, -100), (92, -50), (96, 20)]], G, 3.2)))
            k = egri([(-84 + dx * .4, 10), (-72 + dx * .5, -34), (-38 + dx * .5, -58), (dx * .5, -64), (38 + dx * .5, -58), (72 + dx * .5, -34), (84 + dx * .4, 10)]); [c.sekil(elips(*k[i], 4.6), s.desen_renk, ink=c.ink * .4) for i in range(4, len(k) - 3, 6)]
        elif s.sapka == "hasir":
            c.sekil(blob([(-150, -44), (-96, -66), (0, -74), (96, -66), (150, -44), (118, -28), (50, -34), (0, -36), (-50, -34), (-118, -28)]), "#EBC98A", golge=(0, -9, "#B98A4E", .85, .8), ic=lambda: [c.cizgi([(-150, -50 + j * 7), (0, -70 + j * 8), (150, -50 + j * 7)], 2.2, "#B98A4E", .6) for j in range(5)])
            c.sekil(blob([(-82, -58), (-80, -104), (-48, -136), (0, -142), (48, -136), (80, -104), (82, -58), (0, -66)]), "#EBC98A", golge=(-9, -9, "#B98A4E", .8, .9), ic=lambda: ([c.cizgi([(-90, -78 - j * 11), (0, -86 - j * 11), (90, -78 - j * 11)], 2.2, "#B98A4E", .55) for j in range(6)], c.sekil(blob([(-90, -56), (0, -64), (90, -56), (90, -80), (0, -88), (-90, -80)]), R, ink=c.ink * .7, golge=(-4, -5, G, .8, .8))))
    def _cicek(s, c, x, y, r): [c.dolgu(elips(x + r * .7 * math.cos(b), y + r * .7 * math.sin(b), r * .5, n=12), s.desen_renk, .95) for b in np.arange(5) * 1.257]; c.dolgu(elips(x, y, r * .4, n=12), "#F2B63C")
    def kafa(s, c, x, y, o=1, a=0, yaw=0, pitch=0, kapak=.32, kirp=0, kas=0, kasR=None, bak=(0, 0), agiz="gul", ac=0., sal=0., ayik=0., arka=0):
        """x,y kafa merkezi, yarıçap 100*o. yaw/pitch -1..1: sağa/aşağı dönüş. kapak 0 açık, .5 yarı inik. bak: göz yönü. ayik=1 yalnız gerçek şaşkınlıkta. arka=1 ense."""
        kapak = min(kapak + .15 * (1 - ayik), .72) if not ayik else kapak; not_("kafa", c, x, y, kim=s.ad, o=o, kapak=kapak, bak=tuple(bak), ayik=ayik, arka=arka); kasR = kas if kasR is None else kasR
        if s.yapi == "daire": return s._daire_kafa(c, x, y, o, a, yaw, pitch, kapak, kirp, kas, kasR, bak, agiz, ac, sal, arka)
        c.it(x, y, o, a); dx, dy = yaw * 35, pitch * 24; s._arka_sac(c, dx, dy, sal)
        for q in (-1, 1):
            if s.sac in ("uzun", "kut") or s.sapka == "yazma": break
            ex = q * 94 - dx * .4; c.sekil(elips(ex, 14 - dy * .3, 15, 20), TEN, golge=(-3 * q, -3, TEN_G if s.yas == "yasli" else PEMBE, .9, 1))
            if s.kupe: c.sekil(elips(ex + q * 2, 40, 5.5), "#FFD76A", ink=c.ink * .6)
        yuz = blob(YUZ[s.yas])
        if arka:
            if s.sapka == "yazma": G_ = koyu(s.sapka_renk); c.sekil(blob([(0, -122), (76, -104), (114, -44), (108, 24), (70, 78), (26, 104), (0, 150), (-26, 104), (-70, 78), (-108, 24), (-114, -44), (-76, -104)]), s.sapka_renk, golge=(-9, -10, G_, .8, .9), ic=lambda: ([s._cicek(c, -84 + i * 42 + (j % 2) * 21, -92 + j * 34, 7.5) for i in range(5) for j in range(6)], tel(c, [[(q * 60, 84), (q * 20, 60), (0, 66)] for q in (-1, 1)], G_, 3.4)))
            else:
                kel = s.sac == "kel"; c.sekil(yuz, TEN if kel else s.sac_renk, golge=(-9, -10, TEN_G if kel else s.sg, .85, .9), ic=(lambda: c.sekil(blob([(-110, -30), (-60, 26), (0, 34), (60, 26), (110, -30), (110, 70), (40, 82), (-40, 82), (-110, 70)]), s.sac_renk, ink=c.ink * .7, golge=(-5, -8, s.sg, .8, .8))) if kel else (lambda: tel(c, [[(q * 8 + d, -86), (q * 40 + d, -20), (q * 34 + d, 90)] for q in (-1, 1) for d in (0, q * 26)], s.sg)))
                if s.sac in ("kivircik",): s._on_sac(c, 0, 0, sal)
                s._sapka(c, 0, 0)
            c.cik(); return
        c.sekil(yuz, TEN, golge=(-9, -10, TEN_G, .95, .9), isik=(9, 7, "#FFE3EE", .7, .6), hacim=.6)
        if s.sakal:
            c.sekil(blob([(-94, 4), (-78, 12), (-62, 38 + dy), (-34 + dx, 44 + dy), (0 + dx, 40 + dy), (34 + dx, 44 + dy), (62, 38 + dy), (78, 12), (94, 4), (97, 48), (76, 92), (36, 116), (0, 121), (-36, 116), (-76, 92), (-97, 48)]), s.sakal, golge=(-8, -10, koyu(s.sakal, .3), .8, .9), ic=lambda: tel(c, [[(q * 14 + dx * .8, 84), (q * 16 + dx * .6, 104), (q * 11, 126)] for q in range(-5, 6)], koyu(s.sakal, .45), 2.6))
        c.kirp([yuz])
        for q in (-1, 1):
            c.dolgu(elips(dx + q * 56, 36 + dy, 21, 13), ("r", dx + q * 56, 36 + dy, 21, "#FF8FB3", "#FF8FB300"), .5)
            if s.yas == "yasli": [c.cizgi([(dx * .9 + q * 73, 8 + k * 11 + dy), (dx * .9 + q * 83, 4 + k * 14 + dy)], 1.9, "#9C84C9", .5, incel=.4) for k in range(2)]
        c.birak(); w, h = {"cocuk": (21, 23), "yetiskin": (19, 20), "yasli": (20, 19)}[s.yas]; ey = 9 + dy; G = []
        for q, ks in ((-1, kas), (1, kasR)):
            e = 1 - .14 * max(0, q * yaw); gx = dx + q * 37 * e; G.append((q, gx, e, ks)); goz(c, gx, ey, w * e, h, max(kapak - .10 * max(ks, 0), .04), bak, kirp, q, s.goz_renk, kirpik=int(s.kirpik), egim=.05)
        if s.gozluk:
            KG = koyu(s.gozluk, .55)
            for q, gx, e, _ in G:
                p = elips(gx, ey - 2, 33 * e, 31); c.kirp([p]); c.dolgu(p, "#FFF2D8", .10); c.birak()
                for en, cr in ((7.5, KG), (3.6, s.gozluk)): c.cizgi(np.vstack([p, p[:1]]), en, cr, egrisel=False); c.cizgi([(gx + q * 33 * e, ey - 6), (q * 95 - dx * .4, 0)], en * .66, cr)
            for en, cr in ((6, KG), (2.6, s.gozluk)): c.cizgi([(dx - 5, ey - 4), (dx, ey - 9), (dx + 5, ey - 4)], en, cr)
        if s.yas == "yasli": [c.cizgi([(dx + q * 46, 52 + dy), (dx + q * 57, 65 + dy), (dx + q * 55, 77 + dy)], 2.6, "#A890D0", .6, incel=.45) for q in (-1, 1)]
        mx, my = dx * 1.12, (52 if s.yas != "cocuk" else 48) + dy + (9 if s.biyik else 0); by = my - (11 if s.biyik else 0)
        agiz_ciz(c, mx, my, agiz, ac, .9 if s.yas == "cocuk" else 1.)
        if s.biyik:
            for q in (-1, 1):
                e = 1 - .2 * max(0, q * yaw); c.sekil(blob([(mx - q * 3, by - 8), (mx + q * 20 * e, by - 9), (mx + q * 42 * e, by + 2), (mx + q * 53 * e, by - 2), (mx + q * 44 * e, by + 11), (mx + q * 24 * e, by + 11), (mx - q * 3, by + 4)]), s.biyik, ink=c.ink * .8, golge=(-3, -4, koyu(s.biyik, .25), .85, .8), ic=lambda q=q, e=e: tel(c, [[(mx + q * (6 + 9 * k), by - 5 + k), (mx + q * (18 + 10 * k) * e, by + 5)] for k in range(3)], koyu(s.biyik, .45), 1.9))
        if s.biyik or s.yas == "yasli": c.sekil(blob([(mx - 12, by - 12), (mx - 7, by - 22), (mx, by - 25), (mx + 7, by - 22), (mx + 12, by - 12), (mx, by - 6)]), TEN, ink=c.ink * .8, golge=(-3, -4, PEMBE, .9, .8))
        else: c.cizgi([(mx - 5, by - 17), (mx + 1, by - 13), (mx + 5, by - 16)], 3.2, "#C78FB4", .9, incel=.4)
        if s.sapka in (None, "hasir"): s._on_sac(c, dx, dy, sal)
        s._sapka(c, dx, dy)
        for q, gx, e, ks in G:  # kaş en üstte: kalkınca saçın altında kaybolmaz
            ky = (-33 if s.gozluk else -29) + dy - ks * 11; kr = koyu(s.sac_renk, .15) if s.yas == "yasli" else koyu(s.sac_renk, .5)
            if s.yas == "yasli": c.sekil(uzuv([(gx - q * 20, ky + 5 + 2 * ks), (gx - q * 3, ky - 3 - 2 * ks), (gx + q * 20, ky + 4)], [4, 6, 3]), acik(s.sac_renk, .3), ink=c.ink * .65)
            else: c.cizgi([(gx - q * 16, ky + 3 - 3 * ks), (gx, ky - 5 - 1.5 * ks), (gx + q * 16, ky + 3)], 6 if not s.kirpik else 5.2, kr)
        c.cik()
    def _daire_kafa(s, c, x, y, o, a, yaw, pitch, kapak, kirp, kas, kasR, bak, agiz, ac, sal, arka):
        """Ölçülen oran (referans/olculer.md): kafa yarıçapı 100; gözler merkezden .32 yana, kaş .16 yukarıda, ağız .46 aşağıda; dönünce yüz bütünüyle kayar."""
        c.it(x, y, o, a); dx, dy = yaw * 62, pitch * 26; yuz = elips(0, 0, 100, 100, n=72); s._arka_sac(c, dx * .5, dy, sal)
        if arka:
            kel = s.sac == "kel"; c.sekil(yuz, TEN if kel else s.sac_renk, golge=(-9, -10, TEN_G if kel else s.sg, .85, .9), ic=None if kel else (lambda: tel(c, [[(q * 8 + d, -92), (q * 40 + d, -20), (q * 34 + d, 92)] for q in (-1, 1) for d in (0, q * 26)], s.sg))); s._sapka(c, 0, 0); c.cik(); return
        c.sekil(yuz, TEN, golge=(-11 if yaw >= 0 else 11, -9, TEN_G, .95, .9), hacim=.6)
        if s.sakal: c.sekil(blob([(-97, 10), (-70, 26 + dy), (-34 + dx * .7, 34 + dy), (dx * .8, 30 + dy), (34 + dx * .7, 34 + dy), (70, 26 + dy), (97, 10), (92, 58), (58, 100), (0, 116), (-58, 100), (-92, 58)]), s.sakal, golge=(-8, -10, koyu(s.sakal, .3), .8, .9))
        c.kirp([yuz]); G = []
        for q in (-1, 1):
            u = 1 - .26 * max(0, q * yaw); gx = dx + q * 33 * u; G.append((q, gx, u, kas if q < 0 else kasR))
            if s.yas != "yetiskin": c.dolgu(elips(gx + q * 13 * u, 38 + dy, 17 * u, 10), ("r", gx + q * 13 * u, 38 + dy, 17, "#FF8FB3", "#FF8FB300"), .5)
            if s.yas == "yasli": [c.cizgi([(gx + q * (26 + 3 * k) * u, 6 + k * 11 + dy), (gx + q * (39 + 3 * k) * u, 1 + k * 14 + dy)], 2.2, "#9C84C9", .6, incel=.4) for k in range(3)]
        w, h = {"cocuk": (20, 30), "yetiskin": (19, 28), "yasli": (18, 25)}[s.yas]; ey = 10 + dy; kr = MUR if s.sac == "kel" else koyu(s.sac_renk, .62)
        for q, gx, u, ks in G: goz(c, gx, ey, w * u, h, max(kapak - .10 * max(ks, 0), .02), (bak[0] * .6, bak[1]), kirp, q, s.goz_renk, kirpik=int(s.kirpik), egim=.02)
        if s.gozluk:
            KG = koyu(s.gozluk, .55)
            for q, gx, u, _ in G:
                p = elips(gx, ey, 29 * u, 29)
                for en, cr in ((7.5, KG), (3.6, s.gozluk)): c.cizgi(np.vstack([p, p[:1]]), en, cr, egrisel=False); c.cizgi([(gx + q * 29 * u, ey - 4), (q * 100, -4)], en * .66, cr)
            c.cizgi([(G[0][1] + 29 * G[0][2], ey - 3), (G[1][1] - 29 * G[1][2], ey - 3)], 5, KG)
        mx, my = dx * 1.05, 46 + dy + (8 if s.biyik else 0); agiz_ciz(c, mx, my, agiz, ac, .82)
        if s.biyik: [c.sekil(blob([(mx - q * 3, my - 19), (mx + q * 22, my - 20), (mx + q * 44, my - 6), (mx + q * 24, my - 1), (mx - q * 3, my - 8)]), s.biyik, ink=c.ink * .8, golge=(-3, -4, koyu(s.biyik, .25), .85, .8)) for q in (-1, 1)]
        c.birak()
        if s.sac != "kel" and s.sapka in (None, "hasir"): s._on_sac(c, dx * .8, dy, sal)
        s._sapka(c, dx * .6, dy); c.kirp([yuz])
        for q, gx, u, ks in G: ky = -26 + dy - ks * 13 - (6 if s.gozluk else 0); c.cizgi([(gx - q * 17 * u, ky + 5 - 5 * max(-ks, -.4) * -1), (gx, ky - 2 - 2 * max(ks, 0)), (gx + q * 17 * u, ky + 1)], 10.5, kr)
        c.birak(); c.cik()
    # ---------------- gövde ----------------
    def _desen(s, c, boy):
        D = s.desen_renk
        if s.desen == "cizgili": [c.cizgi([(-150, 44 + j * 34), (0, 52 + j * 34), (150, 44 + j * 34)], 11, D, .9) for j in range(int(boy / 34) + 1)]
        elif s.desen == "puanli": [c.dolgu(elips(-120 + i * 34 + (j % 2) * 17, 34 + j * 28, 5.5, n=16), D, .95) for i in range(8) for j in range(int(boy / 28) + 1)]
        elif s.desen == "ekose": [c.cizgi([(-125 + i * 36, 0), (-125 + i * 36, boy + 30)], 8, D, .35) for i in range(8)]; [c.cizgi([(-150, 30 + j * 36), (150, 30 + j * 36)], 8, D, .35) for j in range(int(boy / 36) + 1)]
    def govde(s, c, boy=300, nef=0.):
        """Orijin boyun dibi (kafa merkezinin 112 altı). Omuz y=10, etek boy kadar aşağıda."""
        n = nef * 2; R, G = s.renk, s.rg; k = {"cocuk": .80, "yetiskin": .92, "yasli": 1.04}[s.yas] * s.dar; g = (-8, -8, G, .8, .85); IG = koyu(s.ic_renk, .16)
        if s.kiyafet == "kapusonlu": c.sekil(blob([(-74 * k, 26), (-88 * k, -14), (-58 * k, -46), (0, -54), (58 * k, -46), (88 * k, -14), (74 * k, 26), (0, 34)]), R, golge=(-6, -8, G, .8, .9))  # sırttaki kapüşon
        c.sekil(blob([(-21, -24), (21, -24), (23, 14), (-23, 14)]), TEN, golge=(0, 14, TEN_G, .95, .6)); et = 1.45 if s.kiyafet == "elbise" else 1.08
        def F(x0=0): return blob([(-32 * k, -4), (0, 8), (32 * k, -4), (76 * k, 8), ((100 + n) * k, 48), (98 * k, 120), (94 * k, boy * .62), (100 * k * et, boy), (0, boy + 9), (-100 * k * et, boy), (-94 * k, boy * .62), (-98 * k, 120), (-(100 + n) * k, 48), (-76 * k, 8)])
        kivrim = lambda: [c.cizgi([(q * 84 * k, 56), (q * 74 * k, 104), (q * 80 * k, 150)], 3, G, .8, incel=.4) for q in (-1, 1)]
        if s.kiyafet == "hirka":
            c.sekil(blob([(-52 * k, 4), (0, -2), (52 * k, 4), (58 * k, 90), (56 * k, boy + 6), (-56 * k, boy + 6), (-58 * k, 90)]), s.ic_renk, golge=(-8, -4, IG, .7, .8), ic=lambda: [c.cizgi([(-60, 30 + j * 26), (0, 36 + j * 26), (60, 30 + j * 26)], 2.2, IG, .7) for j in range(int(boy / 26) + 1)])
            for q in (-1, 1):
                p = blob([(q * 30 * k, -8), (q * 74 * k, 2), (q * (104 + n) * k, 34), (q * 108 * k, 120), (q * 106 * k, boy * .75), (q * 110 * k, boy + 8), (q * 56 * k, boy + 12), (q * 30 * k, boy + 4), (q * 34 * k, boy * .55), (q * 42 * k, 90), (q * 34 * k, 34)])
                c.sekil(p, R, golge=g, ic=lambda q=q: (s._desen(c, boy), c.cizgi([(q * 46 * k, 0), (q * 53 * k, 90), (q * 43 * k, boy * .6), (q * 42 * k, boy)], 3.4, G, .85, incel=.15), c.cizgi([(q * 90 * k, 60), (q * 84 * k, 120), (q * 94 * k, 170)], 3, G, .7, incel=.4), [c.cizgi([(q * (34 + i * 9) * k, boy - 12), (q * (34 + i * 9) * k, boy + 14)], 2.4, G, .7) for i in range(9)]))
            [c.sekil(elips(-36 * k, boy * (.34 + .2 * i), 6.5), acik(s.renk, .6), ink=c.ink * .55) for i in range(3)]
        else:
            def ic():
                s._desen(c, boy); kivrim()
                if s.kiyafet == "kapusonlu": c.cizgi([(-52 * k, boy * .92), (-44 * k, boy * .62), (44 * k, boy * .62), (52 * k, boy * .92)], 3.2, G, .85, egrisel=False)
                if s.kiyafet in ("kazak", "kapusonlu"): [c.cizgi([(i * 11 * k, boy - 16), (i * 11.5 * k, boy + 12)], 2.4, G, .8) for i in range(-9, 10)]; c.cizgi([(-110, boy - 19), (0, boy - 12), (110, boy - 19)], 2.8, G, .9)
                if s.kiyafet == "gomlek": c.cizgi([(3, 14), (5, 120), (3, boy + 8)], 3, G, .95); [c.sekil(elips(-6, 48 + i * 46, 5), acik(s.renk, .75), ink=c.ink * .5) for i in range(int(boy / 46))]
                if s.kiyafet == "elbise": [c.cizgi([(i * 30, boy * .56), (i * 44, boy + 10)], 3.4, G, .8, incel=.3) for i in range(-3, 4)]; c.cizgi([(-100, boy * .5), (0, boy * .53), (100, boy * .5)], 5, G, .8)
            c.sekil(F(), R, golge=g, ic=ic)
            if s.kiyafet == "kazak": c.sekil(blob([(-36, -15), (0, -9), (36, -15), (39, 3), (0, 13), (-39, 3)]), R, golge=(0, -5, G, .8, .8), ink=c.ink * .85, ic=lambda: [c.cizgi([(i * 7, -18), (i * 7.6, 14)], 2, G, .6) for i in range(-5, 6)])
            elif s.kiyafet == "kapusonlu":
                c.sekil(blob([(-54 * k, -12), (0, 2), (54 * k, -12), (44 * k, 16), (0, 30), (-44 * k, 16)]), R, golge=(0, -6, G, .8, .8), ink=c.ink * .85)
                for q in (-1, 1): c.cizgi([(q * 17, 22), (q * 20, 50), (q * 18, 72)], 9, MUR); c.cizgi([(q * 17, 22), (q * 20, 50), (q * 18, 72)], 4.5, acik(s.renk, .55))
            elif s.kiyafet == "gomlek": [c.sekil(blob([(q * 3, 10), (q * 26, -16), (q * 44, -2), (q * 34, 30), (q * 20, 34)]), acik(s.renk, .25), golge=(-3, -4, G, .8, .8), ink=c.ink * .85) for q in (-1, 1)]
            else: c.sekil(blob([(-42, -10), (-28, -14), (0, 14), (28, -14), (42, -10), (36, 14), (0, 36), (-36, 14)]), s.ic_renk, golge=(0, -5, IG, .8, .8), ink=c.ink * .85)
        if s.onluk:
            O, OG = s.onluk, koyu(s.onluk, .22); [c.cizgi([(q * 42 * k, 62), (q * 50 * k, 4)], 10, O) for q in (-1, 1)]; c.sekil(blob([(-48 * k, 58), (0, 64), (48 * k, 58), (56 * k, 130), (84 * k, 150), (90 * k, boy * .9), (0, boy * .95), (-90 * k, boy * .9), (-84 * k, 150), (-56 * k, 130)]), O, golge=(-7, -8, OG, .8, .85), ic=lambda: c.cizgi([(-44 * k, boy * .55), (-40 * k, boy * .72), (0, boy * .76), (40 * k, boy * .72), (44 * k, boy * .55)], 3, OG, .9))
    def omuz(s, q): """Omuz noktası (gövde orijinine göre). q: -1 sol, 1 sağ."""; k = {"cocuk": .80, "yetiskin": .92, "yasli": 1.02}[s.yas] * s.dar; return (q * 82 * k, 42)
    def kol(s, c, p, poz="tut", ayna=1, ela=0, elo=1., omuz=True):
        """p: [omuz, dirsek, bilek] ya da kısaca bilek (x, y): dirsek kendiliğinden doğru yere gelir. Gövde orijininde çağır. poz=None: el çizilmez."""
        r = {"cocuk": (25, 23, 20), "yetiskin": (26, 24, 20), "yasli": (30, 27, 22)}[s.yas]; r = tuple(v * .88 for v in r) if s.yapi == "daire" else r
        if np.ndim(p) == 1: q = 1 if ayna > 0 else -1; A = [kol_ik(s.omuz(q), p, h, *((73, 68) if s.yapi == "daire" else (108, 100))) for h in (-1, 1)]; p = max(A, key=lambda k: k[1][1] + 1.2 * q * k[1][0])
        if s.yapi == "daire" and len(p) == 3 and math.dist(p[0], p[2]) > 150: not_("kol", c, *p[1], bilx=0, bily=0, ust=200, on=200, aci=90)  # daire yapıda kol 141 birim; denetim 'kol uzun' desin  # dirsek aşağı ve dışarı bakar
        kisiler.kol(c, p, r, s.renk, s.rg, s.manset, poz, ela=ela, elo=elo * (.80 if s.yapi == "daire" else .86 if s.yas == "cocuk" else 1), ayna=ayna, omuz=omuz)
    def bel_ustu(s, c, x, y, o, a=0, boy=300, sol=None, sag=None, sol_poz="tut", sag_poz="tut", sol_ela=0, sag_ela=0, onde=None, nefes=0., **kf):
        """Yüz ve bel üstü planı. x,y kafa merkezi. sol, sag: bilek noktaları (gövde orijininde, x sola eksi, aşağı artı; kolun boyu en çok 208). onde: kollardan önce çizilecek şey (tutulan eşya)."""
        c.it(x, y + nefes * 3, o, a); c.it(0, 112); s.govde(c, boy, nefes); c.cik(); s.kafa(c, 0, 0, **kf); c.it(0, 112)
        if onde: onde()
        for q, p, poz, e in ((-1, sol, sol_poz, sol_ela), (1, sag, sag_poz, sag_ela)):
            if p is not None: s.kol(c, p, poz, q, e)
        c.cik(); c.cik()
    def ayakta(s, c, K, X, Y, faz=None, r=.22, sol="yan", sag="yan", sol_poz="yumruk", sag_poz="yumruk", onde=None, nefes=0., yon=1, yer=0., **kf):
        """Odada ayakta. X,Y: tabanın 3D yeri; yer: bastığı basamağın yüksekliği (metre); ayak yere basar. sol, sag: "yan" (kol serbest), bilek noktası ya da None (çizme). faz: yürürken artan açı (faz = t * 9). r: kafa yarıçapı metre (çocuk .19). Kafanın ekran yerini ve ölçeğini döndürür."""
        r = ({"cocuk": .24, "yetiskin": .31, "yasli": .29}[s.yas] if s.yapi == "daire" else .185 if s.yas == "cocuk" else r) if r == .22 else r; boy, bac = (148, 140) if s.yapi == "daire" else (170, 150) if s.yas == "cocuk" else (270, 258); kalca = boy - 8; fx, fy, m = K(X, Y, yer); o = r * m / 100; y = fy - (112 + kalca + bac + 9) * o
        u = 0 if faz is None else math.sin(faz); c.dolgu(elips(fx, fy, 120 * o, 24 * o), ("r", fx, fy, 120 * o, "#3A1A2899", "#3A1A2800"), .9); y += nefes * 2 - (0 if faz is None else abs(math.cos(faz)) * 8 * o); c.it(fx, y, o); c.it(0, 112)
        for q in (-1, 1):
            ad = u * q; kal = 0 if faz is None else max(0, math.cos(faz) * q) * 24; c.it(0, -kal); kisiler.bacak(c, q * (28 if s.yapi == "daire" else 34), kalca, bac, 27 if s.yapi == "daire" else 36 if s.yas != "cocuk" else 30, s.alt, koyu(s.alt), s.ayakkabi, yon if faz is not None else q, ad * .7); c.cik()
        s.govde(c, boy, nefes); c.cik(); s.kafa(c, 0, 0, **kf); c.it(0, 112)
        if onde: onde()
        for q, p, poz in ((-1, sol, sol_poz), (1, sag, sag_poz)):
            if isinstance(p, str): p = (q * (70 + 24 * u), 178 - 8 * abs(u)) if s.yapi == "daire" else (q * (100 + 26 * u), 200 if s.yas == "cocuk" else 232 - 14 * abs(u))
            if p is not None: s.kol(c, p, poz, q)
        c.cik(); c.cik(); return fx, y, o
    def otur(s, c, K, X, Y, oturak=.46, sol=(-60, 168), sag=(60, 168), sol_poz="sarkik", sag_poz="sarkik", onde=None, t=0., bacak_ustune=0, nefes=0., en=.40, **kf):
        """Odada oturan kişi: kalça (X,Y) noktasında, oturak yüksekliği metre. Çekimin adını sahne.py'deki OTURAN kümesine yaz."""
        x, y, o = dede_koltukta(c, K, X, Y, oturak, t=t, cap=bacak_ustune, nefes=nefes, en=en, kisi=s, **kf); c.it(x, y, o); c.it(0, 112)
        if onde: onde()
        for q, p, poz in ((-1, sol, sol_poz), (1, sag, sag_poz)):
            if p is not None: s.kol(c, p, poz, q)
        c.cik(); c.cik(); return x, y, o
    def yakin_el(s, c, x, y, o=5., a=0, poz="tut", ayna=1, kol=900):
        """El yakın planı: bilek (x,y), parmaklar +x yönünde, a ile döner; kol kumaşı kadraj dışına uzar. tuval(7.2) ile kullan."""
        c.it(x, y, 1, a); el(c, 0, 0, 0, o, poz, ayna); kolluk(c, (-4 * o, 0), (-kol, 0), 25 * o, 38 * o, s.renk, s.rg, s.manset, 22 * o if s.manset else None, 8 * o); c.cik()
KISILER = {}
def kaydet(*k): KISILER.update({q.ad: q for q in k})
def sayfa(k):
    """Karakter sayfası: altı ifade, üç yön, ayakta, bel üstü ve eller. Aynı tarif her yerde aynı kişiyi verir."""
    g = np.ones((H, W, 3), np.float32) * np.array([.96, .90, .86], np.float32); c = Tuval(W, H, 7)
    IF = [dict(bak=(-.6, .2)), dict(bak=(.6, 0), kasR=1.2, agiz="duz"), dict(ayik=1, kapak=.02, kas=1, agiz="o", ac=.6, bak=(.2, -.3)), dict(agiz="genis", ac=.7, kas=.4, bak=(-.3, .1)), dict(agiz="uzgun", kas=-.6, kapak=.4, bak=(-.2, .6)), dict(kirp=1, agiz="gul"), dict(yaw=-.8, bak=(-.7, 0)), dict(yaw=.8, pitch=.3, bak=(.6, .5)), dict(arka=1)]
    for i, f in enumerate(IF): k.kafa(c, 170 + (i % 5) * 235, 200 + (i // 5) * 300, .88, **f)
    class D: __call__ = lambda s, X, Y, Z: (1600 + X * 420, 1040 - Z * 420, 420)
    k.ayakta(c, D(), -.42, 0, bak=(-.4, .2)); k.ayakta(c, D(), .42, 0, faz=1.2, yaw=.5, bak=(.5, .1)); k.bel_ustu(c, 250, 800, 1.05, boy=300, sol=(-50, 150), sag=(128, 60), sag_poz="isaret", bak=(.6, 0))
    for i, p in enumerate(POZLAR): k.yakin_el(c, 590 + (i % 4) * 185, 850 + (i // 4) * 150, 1.2, -20, p, kol=70)
    return bas(g, c.dizi())
