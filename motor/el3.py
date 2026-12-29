"""Toi el dili: tek siluet, kısa ve dolgun parmak. Parmaklar ayrı ayrı sosis değil: birleşik gövde (c.sekil liste) + aralarına YARIM çizgi.
Kurallar: parmak boyu en çok 3 x eni; kıvrım çizgisi az; tırnak yalnız öndeki parmakta; boğumlar dış çizgide küçük tümsek."""
import kisiler
from cizer import not_
from yeni import *
from yakin import _p
AY = "#6A4F92"  # parmak arası çizgi
def kitle(c, ps, g=(-9, -18, TEN_G, .95, .9), ink=None): c.sekil(ps, TEN, cr=EL, golge=g, ink=ink)
def aralik(c, p, en=6.5, al=.95): c.cizgi(p, en, EL, al, incel=.38)
def soluk(c, p, en=5, al=.55): c.cizgi(p, en, "#A794D3", al, incel=.45)
def tirnak(c, x, y, a, w=30, h=23, al=1.): c.it(x, y, 1, a); c.sekil(blob([(-w * .55, -h * .85), (w * .45, -h * .95), (w, -h * .4), (w, h * .4), (w * .45, h * .95), (-w * .55, h * .85), (-w * .8, 0)]), "#F8E3F0", cr="#A58FD0", ink=c.ink * .42); c.cik()
_k = lambda a, b, u: tuple(np.array(a, float) * (1 - u) + np.array(b, float) * u)

def dede_serce(c, u=1.):
    """Dedenin iri, dolgun yumruğu; yalnız serçe düz uzanır. Uç (676,665), bilek sağda."""
    pk = [(1420, 560), (1200, 676), _k((1080, 690), (920, 694), u), _k((1010, 684), (728, 668), u)]
    arka = blob([(1100, 360), (1190, 268), (1330, 232), (1480, 250), (1620, 292), (1760, 320), (1760, 716), (1620, 742), (1470, 782), (1300, 792), (1150, 764), (1085, 700), (1070, 520)])
    b = [uzuv([(1190, 372), (1052, 366)], [84, 73]), uzuv([(1180, 480), (1012, 474)], [86, 77]), uzuv([(1180, 588), (1030, 586)], [84, 73])]
    kitle(c, [arka] + b + [uzuv(pk, [170, 92, 66, 56])], (-10, -22, TEN_G, .95, .9))
    aralik(c, [(966, 424), (1040, 424), (1126, 436)]); aralik(c, [(950, 530), (1030, 536), (1122, 542)]); aralik(c, [(966, 634), (1060, 640), (1170, 650)])
    for x, y in ((1196, 384), (1180, 486), (1190, 586)): soluk(c, [(x, y - 34), (x + 20, y), (x + 2, y + 32)], 6, .7)
    for q in ([(1270, 400), (1380, 404), (1500, 424)], [(1262, 500), (1380, 504), (1490, 510)], [(1280, 610), (1380, 606), (1480, 596)]): soluk(c, q, 5, .5)
    for x, y in ((1010, 380), (972, 486), (992, 596)): pembelik(c, x, y, 60, .55)
    if u > .55:
        a = math.degrees(math.atan2(pk[3][1] - pk[2][1], pk[3][0] - pk[2][0])); tirnak(c, pk[3][0] - 8, pk[3][1] - 6, a, 34, 26); q = (np.array(pk[2]) + pk[3]) / 2; soluk(c, [(q[0] - 4, q[1] - 26), (q[0] + 6, q[1]), (q[0] - 2, q[1] + 24)], 5, .75)
    kolluk(c, (1700, 522), (2300, 640), 262, 320, BORDO, BORDO2, (KREM, KREM2), 226, 66)

def bebek_avuc(c, kavra=0., sik=0., t=0., on=True, arka=True, manset=("#FFB27C", "#E9824A")):
    """Bebeğin tombul eli. kavra 0 açık .. 1 yumruk. arka: kol+avuç(+açık parmak), on: kapanan parmaklar."""
    c.it(800, 700, .92, 0, 1, 800, 700); kk = kavra; oyn = lambda i: 7 * math.sin(t * 5 + i * 1.3) * (1 - kk); acik = kk < .3
    kok = [(690, 650), (764, 612), (842, 606), (916, 638)]; F = []
    for i, (x, y) in enumerate(kok):
        e = i - 1.5; p = [_k(a, b, kk) for a, b in zip([(x, y + 30), (x + e * 9 + oyn(i), y - 40), (x + e * 17 + oyn(i) * 1.8, y - 96 + abs(e) * 10)], [(x + 2, y + 2), (x - 1, y + 52 + sik * 3), (x + 2 - e * 3, y + 122 + sik * 5 - abs(e) * 6)])]; F.append(uzuv(p, [44, 46 + sik * 1.5, 41]))
    bp = [_k(a, b, kk) for a, b in zip([(890, 826), (988, 764), (1022, 694)], [(924, 826), (888, 836 + sik * 3), (812, 826 + sik * 4)])]; bas_ = uzuv([(820, 800)] + bp if acik else bp, [90, 62, 54, 46] if acik else [58, 52, 45])
    avuc = blob([(650, 716), (658, 626), (730, 578), (860, 570), (946, 612), (966, 716), (938, 838), (880, 910), (724, 910), (664, 828)]); kol_ = uzuv([(800, 1010), (800, 880), (800, 740)], [112, 112, 116])
    if arka:
        kitle(c, [kol_, avuc] + (F + [bas_] if acik else []), (-10, -17, TEN_G, .95, .9)); pembelik(c, 800, 740, 130, .6)
        if acik:
            for i in range(3): x = (kok[i][0] + kok[i + 1][0]) / 2; y = (kok[i][1] + kok[i + 1][1]) / 2; aralik(c, [(x + (i - 1) * 6, y - 34), (x + (i - 1) * 2, y - 8), (x, y + 14)], 6)
            aralik(c, [(946, 800), (900, 838), (884, 880)], 6, .8); soluk(c, [(700, 716), (780, 700), (878, 690)], 5, .7)
        soluk(c, [(716, 954), (800, 968), (884, 952)], 6, .9); kolluk(c, (800, 1000), (770, 1500), 156, 206, *manset)
    if on and not acik:
        kitle(c, [bas_], (-6, -13, TEN_G, .95, .9)); kitle(c, F, (-7, -14, TEN_G, .95, .9))
        for i in range(3): x = (kok[i][0] + kok[i + 1][0]) / 2; y = (kok[i][1] + kok[i + 1][1]) / 2; aralik(c, [(x, y + 142 + sik * 5), (x - 2, y + 80), (x, y + 14 + 20 * (1 - kk))], 6.5)
        if kk > .7: [soluk(c, [(x - 22, y + 58), (x, y + 64), (x + 20, y + 58)], 5, .8 * (kk - .7) / .3) for x, y in kok]
    c.cik()

def serce_kalk(c, x, y, o=1, a=0, u=1.):
    """Avuç içi bize dönük tombul yumruk, serçe havada (u)."""
    c.it(x, y, o, a); g = (-7, -11, TEN_G, .95, .9)
    kitle(c, [uzuv([(0, 130), (0, -40)], [48, 52]), blob([(-74, -58), (-72, -126), (-24, -160), (40, -156), (76, -118), (74, -50), (52, 0), (46, 60), (-46, 60), (-52, 0)]), uzuv([(20, -50), (48, -104), (60, -112 - 50 * u), (66, -112 - 100 * u)], [60, 33, 27, 23])], g)
    kitle(c, [uzuv([(xx, -138), (xx - 1, -112), (xx + 1, -88)], [22, 23, 20]) for xx in (-48, -12, 24)], (-3, -6, TEN_G, .95, .9)); [aralik(c, [(xx, -72), (xx - 1, -104), (xx, -140)], 4) for xx in (-30, 6)]
    kitle(c, [uzuv([(-66, -56), (-26, -68), (20, -68)], [25, 24, 20])], (-3, -7, TEN_G, .95, .9)); soluk(c, [(-14, -84), (-10, -68), (-14, -54)], 3, .8); soluk(c, [(50, -170 * (.4 + .6 * u)), (74, -172 * (.4 + .6 * u))], 3, .8); c.cik()

# ---------------- orta ve geniş plan elleri: poz kütüphanesi ----------------
def zincir(kok, acilar, boylar):
    """Kökten başlayan eklem zinciri; açılar derece ve birikimli değil (her boğumun kendi yönü)."""
    p = [np.array(kok, float)]
    for a, b in zip(acilar, boylar): p.append(p[-1] + b * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]))
    return [tuple(q) for q in p]
def boncuk(c, p, r, al=.8, n=2):
    """Parmak boğum çizgileri: gövdeye dik, kısa, iki uçta incelen."""
    p = np.array(p, float)
    for k in range(1, min(len(p) - 1, n + 1)):
        v = p[k + 1] - p[k - 1]; v /= np.linalg.norm(v) + 1e-6; m = np.array([-v[1], v[0]]); q = p[k]; c.cizgi([q - m * r * .62 - v * r * .12, q + v * r * .1, q + m * r * .62 - v * r * .12], max(1.7, r * .17), "#A794D3", al, incel=.45)
def parmak(c, p, r, g, n=2): c.sekil(uzuv(p, list(np.linspace(r, r * .86, len(p)))), TEN, cr=EL, golge=g); boncuk(c, p, r, n=n)
_AVUC = [None]
def ayir(c, x, y, r): r *= 1.3; x -= r * .28; c.kirp([_AVUC[0]]); c.dolgu(elips(x, y, r, r * .72), ("r", x, y, r, TEN, TEN, TEN, TEN, TEN + "00")); c.birak()  # parmak kökündeki iç çizgiyi sil
POZLAR = ("acik", "yumruk", "tut", "kavra", "sarkik", "isaret", "cimdik", "avuc")
def el(c, x, y, a=0, o=1, poz="yumruk", ayna=1, renk=TEN):
    """Bilek (0,0), parmaklar +x. Her parmak kendi kalın kapsülü, iki boğum çizgisi var. ayna -1: öteki el.
    acik: şaşkın/sevinç | yumruk | tut: kenarı saran | kavra: sap ya da oyuncak kavrayan | sarkik: koltuk kolundan sarkan, gevşek | isaret | cimdik: ince şey tutar, serçe havada | avuc: sunan, açık avuç"""
    not_("el", c, x, y, poz=poz, o=o)
    c.it(x, y, o * 1.12, a); c.c.scale(1, ayna); g = (-3, -5 * ayna, TEN_G, .95, .9); Z = zincir
    if poz == "acik":
        F = [Z((22, -17), (-50, -42, -34), (13, 15, 13)), Z((30, -8), (-16, -12, -8), (13, 17, 14)), Z((30, 5), (10, 12, 14), (13, 16, 13)), Z((24, 16), (34, 38, 42), (12, 13, 11))]
        _AVUC[0] = blob([(-10, -14), (10, -23), (30, -20), (38, 0), (31, 19), (12, 23), (-10, 13)]); _AVUC[0] = _AVUC[0] * .97; kitle(c, [blob([(-10, -14), (10, -23), (30, -20), (38, 0), (31, 19), (12, 23), (-10, 13)]), uzuv(Z((6, -14), (-84, -72, -60), (14, 14, 9)), [11, 10.6, 10, 9])] + [uzuv(p, [10.4, 10.8, 10.4, 9.2]) for p in F], g, c.ink); [boncuk(c, p, 10) for p in F]; pembelik(c, 14, 2, 20, .5); soluk(c, [(10, -10), (18, 0), (14, 12)], 2.2, .8)
    elif poz == "avuc":
        F = [Z((30, -13 + k * 9), (-26 + k * 13, -34 + k * 15, -48 + k * 17), (13, 13, 11)) for k in range(4)]
        _AVUC[0] = blob([(-10, -14), (12, -20), (32, -20), (40, 2), (32, 22), (10, 24), (-10, 14)]); _AVUC[0] = _AVUC[0] * .97; kitle(c, [blob([(-10, -14), (12, -20), (32, -20), (40, 2), (32, 22), (10, 24), (-10, 14)])] + [uzuv(p, [9.6, 10, 9.6, 8.8]) for p in F], g, c.ink); [boncuk(c, p, 9.6) for p in F]; [aralik(c, [(46 + k, -10 + k * 10), (38, -9 + k * 9.5), (30, -8 + k * 9)], 2.4, .85) for k in range(3)]
        parmak(c, Z((8, -14), (-58, -36, -18), (13, 12, 9)), 9.6, g); ayir(c, 6, -8, 11); pembelik(c, 18, 4, 22, .5)
    elif poz == "sarkik":
        _AVUC[0] = blob([(-10, -15), (10, -23), (30, -20), (41, -6), (36, 14), (12, 20), (-10, 14)]); _AVUC[0] = _AVUC[0] * .97; kitle(c, [blob([(-10, -15), (10, -23), (30, -20), (41, -6), (36, 14), (12, 20), (-10, 14)])], g, c.ink)
        for k in (0, 1, 2, 3): p = Z((33 - k * 7.2, -9 + k * 5.4), (30 + k * 10, 62 + k * 7, 86 + k * 4), (10, 15 - k * .8, 13 - k * 1.2)); parmak(c, p, 9.2 - k * .4, g); ayir(c, 29 - k * 6.6, -11 + k * 5, 9)
        [soluk(c, [(27 - k * 7, -15 + k * 5), (32 - k * 7, -11 + k * 5), (32 - k * 7, -5 + k * 5)], 2.2, .8) for k in range(3)]
    elif poz == "isaret":
        _AVUC[0] = blob([(-10, -15), (12, -24), (34, -22), (42, 0), (34, 21), (12, 23), (-10, 14)]); _AVUC[0] = _AVUC[0] * .97; kitle(c, [blob([(-10, -15), (12, -24), (34, -22), (42, 0), (34, 21), (12, 23), (-10, 14)]), uzuv(Z((26, -13), (-6, -3, 0), (16, 18, 14)), [10.6, 10.4, 10, 9.4])], g, c.ink); boncuk(c, Z((26, -13), (-6, -3, 0), (16, 18, 14)), 10)
        for k in range(3): p = [(22, -1 + k * 9.6), (34, 0 + k * 9.6), (46 - k * 2, 1 + k * 9.2)]; parmak(c, p, 8.2, g, 1); ayir(c, 19, -1 + k * 9.2, 8.4)
        parmak(c, Z((3, -6), (20, 12, 2), (12, 13, 9)), 8.8, g, 1); ayir(c, 1, -5, 10)
    elif poz == "cimdik":
        for k in (2, 1, 0): p = Z((28 - k * 2, 2 + k * 8.5), (18 + k * 16, 12 + k * 20, 4 + k * 24), (13, 13 + k, 11 + k)); parmak(c, p, 9 - k * .6, g); 
        _AVUC[0] = blob([(-10, -15), (10, -23), (28, -21), (38, -4), (32, 16), (12, 21), (-10, 14)]); _AVUC[0] = _AVUC[0] * .97; kitle(c, [blob([(-10, -15), (10, -23), (28, -21), (38, -4), (32, 16), (12, 21), (-10, 14)])], g, c.ink); [ayir(c, 31 - k * 3, 2 + k * 7.6, 8.5) for k in range(3)]
        parmak(c, Z((26, -13), (-24, 14, 46), (14, 14, 11)), 9.6, g); ayir(c, 23, -11, 9.5); parmak(c, Z((8, -8), (14, 6, 0), (15, 15, 12)), 9.4, g, 1); ayir(c, 5, -6, 10)
    elif poz == "kavra":  # sapın ya da oyuncağın üstünden dolanan dört dolgun parmak; başparmak karşıdan kapanır
        _AVUC[0] = blob([(-10, -16), (12, -27), (32, -24), (40, 0), (32, 24), (12, 26), (-10, 15)]); _AVUC[0] = _AVUC[0] * .97; kitle(c, [blob([(-10, -16), (12, -27), (32, -24), (40, 0), (32, 24), (12, 26), (-10, 15)])], g, c.ink)
        for k in (3, 0, 2, 1): d = abs(k - 1.2); p = [(17, -19 + k * 12.6), (34 - d, -20 + k * 12.8), (49 - d * 3.4, -14 + k * 11.6)]; parmak(c, p, 8.8, g, 1); ayir(c, 14, -18 + k * 12, 9)
        parmak(c, [(-2, 11), (12, 19), (27, 24), (38, 23)], 9, g, 1); ayir(c, -2, 10, 10)
    elif poz == "tut":
        _AVUC[0] = blob([(-10, -16), (12, -26), (30, -24), (36, 0), (30, 22), (12, 24), (-10, 15)]); _AVUC[0] = _AVUC[0] * .97; kitle(c, [blob([(-10, -16), (12, -26), (30, -24), (36, 0), (30, 22), (12, 24), (-10, 15)])], g, c.ink)
        for k in (0, 3, 1, 2): p = [(18, -18 + k * 12.2), (32 - abs(k - 1.4) * 1.6, -19 + k * 12.6), (45 - abs(k - 1.4) * 3.2, -18 + k * 12)]; parmak(c, p, 8, g, 1); ayir(c, 14, -17 + k * 11.6, 8.6)
    else:  # yumruk: kısa, birbirine değen dört parmak; başparmak üstlerinden çapraz geçer
        _AVUC[0] = blob([(-10, -16), (12, -27), (36, -25), (46, 0), (38, 21), (14, 25), (-10, 15)]); _AVUC[0] = _AVUC[0] * .97; kitle(c, [blob([(-10, -16), (12, -27), (36, -25), (46, 0), (38, 21), (14, 25), (-10, 15)])], g, c.ink)
        for k in (3, 0, 2, 1): d = abs(k - 1.2); p = [(24, -17 + k * 11.4), (36 - d, -17.5 + k * 11.5), (45 - d * 2.4, -16 + k * 11)]; parmak(c, p, 8.4, g, 1); ayir(c, 21, -16 + k * 10.8, 8.6)
        parmak(c, [(0, 9), (13, 15), (27, 12), (37, 3)], 8.8, g, 1); ayir(c, 0, 8, 10)
    c.cik()
kisiler.el = el
