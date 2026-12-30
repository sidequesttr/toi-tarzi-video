"""uc-saniye: her çekim bir işlev. c01 çekimini `def s_c01(t, T):` çizer; yazılmayan çekim taslak kare olarak görünür.
t: çekimin başından geçen saniye, T: çekimin süresi. Süreler cekim-listesi.json'dan gelir, burada kare sayısı yazılmaz.
Her çekim için hazır örnekler: referans/cekim-tarifi.md   Önizleme: python3 toi.py bak uc-saniye c01@0.5"""
from planlar import *
from taslak import listeden

# 1) KARAKTERLER: her kişi bir satır (referans/karakter-tarifi.md). Bak: python3 toi.py kisi uc-saniye
DEDE = Kisi("dede", yas="yasli", sac="kel", sac_renk="#D8D3E6", biyik="#E6E1F0", gozluk="#6B3F2A", kiyafet="hirka", renk="#A63A50", ic_renk="#FBEBCB", alt="#54466E", yapi="daire")
DENIZ = Kisi("deniz", yas="cocuk", sac="kivircik", sac_renk="#4A2A3A", kiyafet="kapusonlu", renk="#7C5CCB", alt="#2F3A6E", ayakkabi="#F2F0FA", yapi="daire")
ANNE = Kisi("anne", yas="yetiskin", sac="uzun", sac_renk="#A8482F", kirpik=True, kiyafet="elbise", renk="#2E6FB0", yapi="daire")

OTURAN = {"c22"}   # oturan kişi olan çekimlerin adları, örnek: {"c04"}
COKLU = set()    # aynı karede bilerek iki tane olan eşya, örnek: {"ekmek"}

# 2) EŞYALAR
FIL = "#9FA9C6"
def fil(c, x, y, o=1, t=0., kal=0., elde=None):
    """Önden, hafif yana dönük fil: baş, kulaklar, sırt. kal 0: hortum meyvede, 1: hortum ağızda."""
    not_("nesne", c, x, y, ad="fil", o=o, ust=230, alt=260); c.it(x, y, o); g = (-22, -20, koyu(FIL, .28), .85, .8); k = 7 * math.sin(t * 5)
    c.sekil(blob([(60, -150), (250, -190), (420, -110), (470, 90), (460, 330), (-40, 330), (-40, 40)]), FIL, golge=g)
    for q in (-1, 1): c.sekil(blob([(q * 90, -120), (q * (190 + k), -190), (q * (262 + k), -90), (q * (236 + k), 50), (q * 150, 100), (q * 92, 40)]), FIL, golge=g); c.dolgu(blob([(q * 120, -90), (q * (188 + k), -140), (q * (224 + k), -70), (q * (204 + k), 26), (q * 146, 58)]), "#E9A9B8", .75)
    c.sekil(blob([(0, -196), (104, -160), (140, -50), (116, 70), (50, 130), (-50, 130), (-116, 70), (-140, -50), (-104, -160)]), FIL, golge=g)
    for q in (-1, 1): c.sekil(elips(q * 62, -40, 25, 32), "#FFFFFF"); c.dolgu(elips(q * 62 - 9, -32, 14, 20), MUR); c.dolgu(elips(q * 62 - 13, -40, 5, 6), "#FFFFFF"); c.dolgu(blob([(q * 62 - 34, -44), (q * 62 - 24, -76), (q * 62 + 24, -76), (q * 62 + 34, -44), (q * 62, -50)]), FIL); c.cizgi([(q * 62 - 30, -46), (q * 62, -52), (q * 62 + 30, -46)], 8, MUR)
    c.cizgi([(-88, -104), (-62, -114), (-36, -108)], 9, MUR); c.cizgi([(36, -108), (62, -114), (88, -104)], 9, MUR)
    c.dolgu(blob([(-10, 104), (44, 92), (70, 112), (40, 150), (0, 146)]), "#7A2A48")
    e = lambda a, b: a + (b - a) * kal
    b = 70 * math.sin(math.pi * kal)  # yolun ortasında dışa açıl: hortum kendi üstüne binmesin
    p = [(0, 30), (e(-34, -96), e(110, 56)), (e(-120, -172) - .4 * b, e(172, 112)), (e(-214, -112) - .5 * b, e(130, 180) + .9 * b), (e(-250, 4) + .5 * b, e(104, 134) + 1.1 * b)]
    (elde or (lambda c, x, y: elma(c, x + e(-6, 8), y + e(26, -26), .5)))(c, *p[-1])
    c.sekil(uzuv(p, [50, 42, 35, 30, 25]), FIL, golge=(-10, -14, koyu(FIL, .28), .85, .8))
    for i in range(1, 4): u = np.array(p[i]); v = np.array(p[i + 1]) - np.array(p[i - 1]); n = np.array([-v[1], v[0]]) / np.hypot(*v); w = 20; c.cizgi([tuple(u - n * w), tuple(u + n * w * .2)], 5, koyu(FIL, .45), .8)
    c.cik()
def elma(c, x, y, o=1, renk="#E8505B"):
    c.it(x, y, o); c.sekil(blob([(0, -52), (46, -66), (76, -20), (56, 50), (0, 62), (-56, 50), (-76, -20), (-46, -66)]), renk, golge=(-13, -12, koyu(renk), .85, .8)); c.cizgi([(0, -50), (10, -92)], 11, "#6E3B2A"); parlak(c, [(-46, -26), (-36, -42)]); c.cik()
SATIR = ["7 x 8 = 56", "12 + 9 = 21", "81 : 9 = 9", "6 x 6 = 36", "100 - 1 = 99"]
def defter(c, x, y, o=1, a=0, dolu=1.):
    """Açık defter; dolu 0-1: satırlar soldan sağa, sırayla yazılır. Yazının ucundaki noktayı döndürür."""
    not_("nesne", c, x, y, ad="defter", o=o, ust=220, alt=220); c.it(x, y, o, a); uc = (-300, -150)
    c.sekil(dort(0, 12, 760, 452, 26), "#E8694F", golge=(-12, -14, koyu("#E8694F"), .85, .8))
    for q in (-1, 1): c.sekil(blob([(q * 4, -196), (q * 120, -212), (q * 352, -202), (q * 356, 0), (q * 352, 204), (q * 120, 194), (q * 4, 208)]) if 0 else dort(q * 178, 0, 352, 408, 16), "#FFFDF4", golge=(q * 14, -8, "#E3D8EC", .9, .8), ink=6)
    n = 10; k = dolu * n
    for i in range(n):
        q, s = (-1 if i < 5 else 1), i % 5; yy = -140 + s * 72; x0 = q * 178 - 146; c.cizgi([(x0, yy + 28), (x0 + 292, yy + 28)], 3, "#9CC3E6", .8, incel=0); u = min(max(k - i, 0), 1)
        if u > 0:
            m = SATIR[(s + (i // 5) * 2) % 5]; m = m[:max(1, int(round(len(m) * u)))]; harf(c, m, x0 + 13 * len(m), yy, 52, "#3B3F9A" if i != 6 else "#E8505B")
            if u < 1 or i == n - 1: uc = (x0 + 26 * len(m), yy + 20)
    c.cizgi([(0, -204), (0, 208)], 6, "#B7A8CC", 1, incel=0); c.cik(); r = math.radians(a); return x + o * (uc[0] * math.cos(r) - uc[1] * math.sin(r)), y + o * (uc[0] * math.sin(r) + uc[1] * math.cos(r))
def kalem(c, x, y, o=1, a=0):
    """Ucu (x, y) noktasında duran kurşun kalem."""
    c.it(x, y, o, a); c.sekil(dort(0, -190, 44, 250, 4), "#F4C95D", golge=(-12, 0, koyu("#F4C95D"), .85, .8)); c.sekil(dort(0, -330, 46, 42, 14), "#E98AA0"); c.sekil(np.array([(-22, -66), (22, -66), (0, 0)], float), "#FBE3C0"); c.dolgu(np.array([(-8, -24), (8, -24), (0, 0)], float), MUR); c.cik()

def pasta(c, x, y, o=1):
    not_("nesne", c, x, y, ad="pasta", o=o, ust=170, alt=130); c.it(x, y, o); c.sekil(elips(0, 104, 190, 34), "#FFFFFF", golge=(-10, -8, "#CFC3E6", .9, .8))
    c.sekil(dort(0, 40, 290, 130, 26), "#F6D79B", golge=(-20, -10, koyu("#F6D79B"), .85, .8)); c.dolgu(dort(0, 52, 286, 26, 6), "#E8505B", .9)
    c.sekil(blob([(-150, -30), (-90, -62), (0, -70), (90, -62), (150, -30), (146, 22), (112, 44), (84, 14), (44, 40), (8, 12), (-34, 42), (-74, 12), (-110, 36), (-146, 18)]), "#FFF6FA", golge=(-14, -10, "#DCCBEA", .85, .8))
    for q in (-84, 0, 84): c.sekil(blob([(q - 30, -92), (q, -100), (q + 30, -92), (q + 20, -56), (q, -40), (q - 20, -56)]), "#E8505B", golge=(-7, -6, koyu("#E8505B"), .85, .8)); c.dolgu(blob([(q - 22, -96), (q, -112), (q + 22, -96), (q, -88)]), "#4E9A62")
    parlak(c, [(-118, -26), (-84, -42)]); c.cik()
def parilti(c, x, y, r, u, renk="#FFF3B8"):
    """u 0-1: açılıp sönen küçük ışıltılar."""
    if 0 < u < 1:
        for i in range(8): b = i * math.pi / 4 + .3; k = r * (.8 + .4 * u); q = 26 * math.sin(math.pi * u) * (1 if i % 2 else .65); X, Y = x + k * math.cos(b), y + k * math.sin(b); c.dolgu(np.array([(X, Y - q), (X + q * .28, Y - q * .28), (X + q, Y), (X + q * .28, Y + q * .28), (X, Y + q), (X - q * .28, Y + q * .28), (X - q, Y), (X - q * .28, Y - q * .28)]), renk)
KR = ["#E8694F", "#4F8FB8", "#F2B63C", "#5DAE82", "#A65B9E", "#F6E3C0"]
def yigin(c, x, y, n, en=250, kal=44, t=9., tohum=1, hiz=26.):
    """Üst üste kitaplar; y en alttaki kitabın tabanı. t ilerledikçe yukarıdan tek tek düşer."""
    q = np.random.RandomState(tohum); K = [(q.uniform(-26, 26), q.uniform(.82, 1.1), q.uniform(-2, 2), q.randint(6)) for _ in range(n)]
    for i, (dx, b, a, k) in enumerate(K):
        u = ara(t, i / hiz, i / hiz + .16)
        if u <= 0: continue
        w = en * b; c.it(x + dx, y - kal * (i + .5) - (1 - u * u) * 500, 1, a); c.sekil(dort(0, 0, w, kal, 7), KR[k], golge=(-8, -7, koyu(KR[k]), .85, .8), ink=5); c.dolgu(dort(w * .32, 0, w * .09, kal * .8, 2), acik(KR[k]), .9); c.cik()
def cep(c, x, y, o=1, a=0): c.it(x, y, o, a); c.sekil(dort(0, 0, 58, 118, 14), "#4B4180", golge=(-6, -6, "#2B2350", .85, .8), ink=5); c.dolgu(elips(-12, -38, 8), "#A79BE0"); c.cik()
def tabak(c, x, y, t):
    c.sekil(elips(x - 40, y + 4, 88, 84), "#FFFFFF", golge=(-12, -10, "#CFC3E6", .9, .8)); c.cizgi([(x - 40 + 54 * math.cos(b), y + 4 + 51 * math.sin(b)) for b in np.linspace(0, 6.28, 24)], 5, "#4F8FB8", .8, incel=0)
    kopuk(c, x - 70, y + 66, t, 7, 60)
def kopuk(c, x, y, t, n=8, r=70):
    q = np.random.RandomState(4)
    for i in range(n): a, b, k = q.uniform(-1, 1), q.uniform(-.6, .5), q.uniform(16, 36); c.sekil(elips(x + a * r, y + b * r + 4 * math.sin(t * 5 + i), k), "#F4FBFF", golge=(-5, -5, "#C6D8F2", .8, .8), ink=4)
def telefonda(k, t, T, ad, **kf):
    """Bel üstü, kulağında telefon."""
    return yuz(t, T, k, ad, o=2.5, y=.47, sag=(104, -46), sag_poz="kavra", onde=lambda c: cep(c, 98, -98, 1, 12), **kf)

# 3) ÇEKİMLER
def s_c01(t, T):
    e = git(t, 0, 1, .1, .4); z = (1.16, 1.22); g = genis(t, T, "mutfak_genis2", lambda *a: None, z=z); c = tuval(6, z[0] + (z[1] - z[0]) * yum(t / T))  # kişi masanın önünde
    DENIZ.ayakta(c, kamera("mutfak_genis2"), -.12, .55, yaw=.35, bak=(.7 * e, .2), kasR=.9 * e, agiz="genis", ac=.35 + .3 * abs(math.sin(t * 13)), sag=(92 + 40 * e, 130 - 90 * e), sag_poz="avuc", sol=(-92, 118), nefes=nef(t), kirp=goz_kirp(t, .75))
    return onde(topla(g, c), lambda f, t: on_bitki(f, -1), t)
def s_c02(t, T):
    u = .5 + .5 * yay(ara(t, .5, .74)); w = 40 * math.exp(-5 * max(t - .5, 0)) * (t > .5)
    return el_plani(t, T, DENIZ, "mutfak_serce", poz="avuc", x=760, y=850 + w, o=3.4, a=-12, ayna=1, ustte=lambda c, q: (pasta(c, 1000, 510 + w, 2.0 * max(u, .01)) if t > .5 else None, parilti(c, 1000, 480, 440, ara(t, .5, 1.1))))
def s_c03(t, T):
    e = git(t, 0, 1, .3, .65)
    def ciz(c, K, t, T): DEDE.ayakta(c, K, .28, 1.5, yaw=-.45, bak=(-.7, .3), kas=.5, agiz="genis", ac=.3 + .3 * abs(math.sin(t * 11)), sol=(-104 - 26 * e, 130 - 74 * e), sol_poz="avuc", nefes=nef(t), kirp=goz_kirp(t, 1.5)); DENIZ.ayakta(c, K, -.48, 1.2, yaw=.15 + .2 * e, bak=(.3, -.3), kapak=.32 + .25 * e, kas=.6 * e, agiz="gul", sol=(-88, 118), sag=(88, 118), nefes=nef(t + 1), kirp=goz_kirp(t, .9))
    return genis(t, T, "genis", ciz, z=(1.12, 1.19), on=lambda f, t: on_bitki(f, -1))
def s_c04(t, T): return yuz(t, T, ANNE, "mutfak_yuz2", x=.54, y=.48, o=2.7, z=(1.0, 1.0), yaw=-.3, bak=(-.55, .25), kasR=git(t, .1, 1.2, .15, .35), agiz="ac", ac=.2 + .4 * abs(math.sin(t * 12)), kirp=goz_kirp(t, .55))
def s_c05(t, T): return esya(t, T, "mutfak_masa", lambda c, t, T: (defter(c, 940, 560, 1.75, -4, 0.), kalem(c, 1650, 900, 1.2, 62)), z=(1.0, 1.06))
def s_c06(t, T): return yuz(t, T, DENIZ, "mutfak_dede", x=.46, y=.52, o=3.0, z=(1.0, 1.0), yaw=.2, bak=(git(t, 0, .9, .5, .65), git(t, 0, .7, .5, .65)), kapak=.4, kas=.3, agiz="genis" if t < .45 else "gul", ac=.4 * abs(math.sin(t * 13)), kirp=goz_kirp(t, .48), on=lambda f, t: on_bitki(f, 1))
def s_c07(t, T):
    n = 0 if t < .5 else 1 if t < 1.02 else 2; b = [0., .5, 1.02][n]; v = math.exp(-9 * (t - b)); return yuz(t, T, DENIZ, "mutfak_dede", x=.44, y=.49, o=2.5, a=[-5, 0, 6][n] - 3 * v, z=(1.0, 1.0), yaw=.15, bak=(.2 + .2 * n, -.6), kasR=.4 + .4 * n, agiz="kucuk", ac=.3, sag=(112, 20 - 10 * v), sag_poz=("isaret", "cimdik", "acik")[n], kirp=goz_kirp(t, .5))
def s_c08(t, T):
    u = ara(t, .25, T - .35)
    def ciz(c, t, T): ux, uy = defter(c, 940, 560, 1.75, -4, u); kalem(c, ux + 6, uy - (0 if u < 1 else 40 * ara(t, T - .35, T - .1)) - (70 * (1 - ara(t, 0, .22))), 1.35, 28 + 7 * math.sin(t * 34) * (0 < u < 1))
    return esya(t, T, "mutfak_masa", ciz, z=(1.0, 1.05))
def konus(c, x, y, o, ic):
    c.it(x, y, o); c.sekil([np.array([(-70, 120), (-150, 250), (30, 130)], float)], "#FFFFFF", ink=8); c.sekil(dort(0, 0, 420, 300, 90), "#FFFFFF", ink=8); c.dolgu(np.array([(-62, 116), (-60, 142), (22, 142), (24, 116)], float), "#FFFFFF"); ic(c); c.cik()
def s_c09(t, T):
    u, v = ara(t, .45, .95), yay(ara(t, .95, 1.15))
    def ciz(c, t, T):
        konus(c, 470, 500, 1.2 * max(yay(ara(t, 0, .2)), .02), lambda c: elma(c, 0, 14, 1.15, "#D9CFE6")); ok(c, (790, 560), (1160, 560), u); harf(c, "3 sn", 965, 450, 120, MUR, ara(t, .4, .6))
        if t > .95: elma(c, 1450, 580, 2.5 * max(v, .02)); parilti(c, 1450, 560, 270, ara(t, .95, 1.5), "#F2A93C")
    return sema(t, T, ciz)
def s_c10(t, T):
    u, v = ara(t, .05, .3), yay(ara(t, .38, .52))
    def ciz(c, t, T):
        konus(c, 470, 500, 1.2, lambda c: None); elma(c, 1450, 580, 2.5); ok(c, (1160, 560), (790, 560), u, renk="#8E86B8")
        if t > .38: c.it(975, 560, max(v, .02)); [c.cizgi([(-120 * q, -120), (120 * q, 120)], w, k, egrisel=False) for w, k in ((58, MUR), (38, "#E8505B")) for q in (-1, 1)]; c.cik()
    return sema(t, T, ciz, z=(1.05, 1.05), x=6 * math.sin(t * 60) * (.4 < t < .6))
def s_c11(t, T):
    a = t > .6; return yuz(t, T, DENIZ, "mutfak_yuz2", x=.54, y=.50, o=2.7, z=(1.0, 1.06), yaw=-.2, bak=(-.5, git(t, .3, -.05, .5, .7)), kapak=.52 if not a else .36, kasR=git(t, 0, 1, .6, .8), agiz="genis" if .65 < t < 1.6 else "duz", ac=.2 + .4 * abs(math.sin(t * 12)), kirp=max(goz_kirp(t, .5), goz_kirp(t, 1.7)), on=lambda f, t: on_bitki(f, -1))
def s_c12(t, T):
    u = git(t, 0, 1, .1, 1.1); g = arka("mutfak_ucus", "yuz", 1.04); c = tuval(0); fil(c, 1300, 1420 - 900 * u, 1.75, t, 0.); a = flu(c.dizi()[..., 3], 9)[..., None] * .62; g = g * (1 - a) + a * np.array([.26, .12, .30], np.float32)
    c = tuval(9.5); DENIZ.bel_ustu(c, 430, 640, 2.4, .6 * math.sin(t * 1.7), 300, nefes=nef(t), yaw=.1, bak=(git(t, 0, .8, .8, 1.0), git(t, 0, -.5, .8, 1.0)), kapak=.4, kasR=git(t, 0, 1, .85, 1.05), agiz="duz", kirp=goz_kirp(t, .75)); return topla(g, c)
def s_c13(t, T):
    k = git(t, 0, 1, .35, .8)
    def ciz(c, K, t, T): fil(c, 1330, 420, 1.35, t, k); DENIZ.ayakta(c, K, -1.62, 1.75, yaw=.5, bak=(.8, -.4), kasR=.8, agiz="duz", nefes=nef(t), kirp=goz_kirp(t, .9), sol_poz="sarkik", sag_poz="sarkik")
    return genis(t, T, "mutfak_genis2", ciz, z=(1.04, 1.04), on=lambda f, t: on_bitki(f, 1))
def s_c14(t, T): return yuz(t, T, ANNE, "mutfak_anne", x=.5, y=.48, o=3.0, z=(1.0, 1.05), yaw=.25, bak=(.6, -.45), kapak=.46, agiz="duz", kirp=goz_kirp(t, .55), on=lambda f, t: on_bitki(f, 1))
def s_c15(t, T):
    def ciz(c, K, t, T): fil(c, 1330, 420, 1.35, t, .0, elde=lambda c, x, y: tabak(c, x + 5 * math.sin(t * 12), y + 8 * math.cos(t * 12), t)); kopuk(c, 1330, 160, t, 9, 90); ANNE.ayakta(c, K, -1.62, 1.75, yaw=.45, bak=(.7, -.2), agiz="gul", sag=(118, 70), sag_poz="isaret", nefes=nef(t), kirp=goz_kirp(t, .6))
    return genis(t, T, "mutfak_genis2", ciz, z=(1.04, 1.04), on=lambda f, t: on_bitki(f, 1))
def s_c16(t, T):
    def ic(c, e, h, t):
        c.dolgu(dort(e / 2, h / 2, e, h, 0), ("d", 0, 0, 0, h, "#F2B48C", "#B8577A")); c.dolgu(elips(e / 2, h * .36, 165 + 8 * math.sin(t * 12)), "#FFFFFF", .35); DEDE.kafa(c, e / 2, h * .36, 1.25, bak=(git(t, -.5, .5, .3, .5), .1), agiz="gul"); harf(c, "DEDE", e / 2, h * .62, 84, "#FFFFFF")
        for q, k in ((.27, "#E8505B"), (.73, "#4FB37A")): c.sekil(elips(e * q, h * .84, 56), k, ink=6, golge=(-7, -7, koyu(k), .85, .8))
    return ekran_plani(t, T, "mutfak_masa", ic, a=-4 + 3 * math.sin(t * 46) * (t % .5 < .32))
def s_c17(t, T): return telefonda(DEDE, t, T, "dede", x=.46, z=(1.0, 1.06), yaw=-.2, bak=(-.4, git(t, 0, -.3, .3, .6)), kas=git(t, 0, .9, .3, .6), agiz="ac", ac=.15 + .4 * abs(math.sin(t * 11)), kirp=goz_kirp(t, .9))
def s_c18(t, T): return telefonda(DENIZ, t, T, "mutfak_dede", x=.5, z=(1.0, 1.06), yaw=-.15, bak=(git(t, 0, -.8, .15, .4), git(t, 0, .4, .15, .4)), kas=git(t, .2, -.4, .8, 1.1), agiz="ac" if t < 1.1 else "duz", ac=.15 + .35 * abs(math.sin(t * 12)), kirp=goz_kirp(t, .85))
def s_c19(t, T):
    g = yuz(t, T, DENIZ, "mutfak_dede", x=.5, y=.52, o=2.9, z=(1.0, 1.08), bak=(0, git(t, .1, -.9, .55, .8)), ayik=git(t, 0, 1, .6, .8), kapak=git(t, .32, .04, .6, .8), kas=git(t, 0, 1, .7, .9), agiz="duz" if t < .8 else "o", ac=.35, kirp=goz_kirp(t, .5)); u = git(t, 0, 1, .15, 1.1); y = np.arange(H, dtype=np.float32)[:, None, None]; m = np.clip((H * 1.25 * u - y) / 160, 0, 1) * .5; return g[..., :3] * (1 - m) + m * np.array([.16, .07, .24], np.float32)
def s_c20(t, T):
    g = genis(t, T, "mutfak_genis2", lambda c, K, t, T: DENIZ.ayakta(c, K, .02, .75, bak=(.8 * math.sin(t * 7), -.2), ayik=1, kapak=.06, kas=.8, agiz="duz", nefes=nef(t)), z=(1.1, 1.1))
    c = tuval(6); yigin(c, 640, 1060, 19, 300, 50, t, 1); yigin(c, 1310, 1060, 20, 310, 50, t - .05, 2); yigin(c, 850, 1100, 6, 270, 50, t - .1, 3); yigin(c, 1110, 1105, 7, 270, 50, t - .15, 5); return topla(g, c)
def s_c21(t, T):
    def ciz(c, t, T): yigin(c, 330, 1130, 19, 380, 58, t + .2, 6, 13); yigin(c, 1600, 1130, 19, 380, 58, t + .1, 7, 13); saat(c, 960, 560, 2.5, 2 * math.sin(t * 20), sa=9 + 12 * t / T * 3, dk=720 * 3 * t / T)
    return esya(t, T, "mutfak_masa", ciz, z=(1.0, 1.06))
def s_c22(t, T):
    e = ara(t, 0, 1.1); d = 1 if e < 1 else 0
    def ciz(c, K, t, T): DEDE.otur(c, K, .55, 1.9, .46, t=t, yaw=-.3, bak=(-.7, 0), agiz="duz", kasR=git(t, 0, .8, .5, .7), kirp=goz_kirp(t, .5)); DENIZ.ayakta(c, K, -1.9 + 1.35 * e, 1.2, faz=t * 15 if d else None, yaw=.55, bak=(.8, 0), kas=.7, agiz="ac", ac=.5, nefes=nef(t))
    return genis(t, T, "genis", ciz, z=(1.06, 1.06), on=lambda f, t: on_bitki(f, 1))
def s_c23(t, T): return yuz(t, T, DENIZ, "dede", x=.47, y=.52 + .006 * math.sin(t * 16), o=2.9, z=(1.0, 1.05), yaw=.3, bak=(.5, -.2), kas=-.5, ayik=.4, kapak=.2, agiz="ac", ac=.15 + .35 * abs(math.sin(t * 11)), kirp=goz_kirp(t, .7))
def s_c24(t, T): return yuz(t, T, DEDE, "ucus", x=.52, y=.52, o=2.9, z=(1.0, 1.0), yaw=-.25, bak=(git(t, -.55, .5, .55, .75), git(t, .1, -.1, .55, .75)), kas=-.2, agiz="ac" if t < .85 else "duz", ac=.1 + .3 * abs(math.sin(t * 11)), kirp=goz_kirp(t, .52), on=lambda f, t: on_bitki(f, 1))
def s_c25(t, T): return yuz(t, T, DENIZ, "dede", x=.48, y=.52, o=2.9, a=git(t, 0, -6, .3, .8), z=(1.0, 1.12), yaw=.25, bak=(.5, .0), kapak=git(t, .3, .56, .3, .7), kas=git(t, 0, -.5, .3, .6), kasR=git(t, 0, .9, .75, .95), agiz="kucuk", kirp=goz_kirp(t, .25), on=lambda f, t: on_bitki(f, 1))
def s_c26(t, T):
    e = git(t, 0, 1, .55, .72); return yuz(t, T, DEDE, "ucus", x=.5, y=.52, o=3.0, a=-5 * e, z=(1.0, 1.07), yaw=-.25 + .1 * e, bak=(-.55, .1), kas=-.2 + 1.1 * e, kasR=.9 * e, agiz="genis" if e > .4 else "duz", ac=.75 * e, kirp=goz_kirp(t, .42), on=lambda f, t: on_bitki(f, 1))
def s_c27(t, T):
    a = git(t, 0, 1, .08, .22); return yuz(t, T, DENIZ, "dede", x=.47, y=.53 - .02 * a, o=2.8, z=(1.0, 1.0), yaw=.25, bak=(.4, 0), ayik=a, kapak=.32 - .3 * a, kas=a, agiz="o", ac=.2 + .5 * abs(math.sin(t * 9)), sag=(116, 30), sag_poz="isaret")
def s_c28(t, T): return yuz(t, T, DEDE, "ucus", x=.5, y=.47, o=2.5, a=3 * math.sin(t * 5), z=(1.0, 1.06), yaw=-.2, bak=(-.5, .1), kapak=.44, kasR=git(t, 0, 1.2, .3, .5), agiz="genis", ac=.15 + .35 * abs(math.sin(t * 12)), sag=(118, 44), sag_poz="avuc", sol=(-100, 120), sol_poz="yumruk", kirp=goz_kirp(t, 1.1))
def s_c29(t, T): return yuz(t, T, DENIZ, "dede", x=.47, y=.52, o=3.0, z=(1.0, 1.08), yaw=.25, bak=(.5, -.25), kapak=.24, kas=.5, kasR=git(t, .3, 1.1, .6, .9), agiz="ac" if t < 1.25 else "gul", ac=.12 + .35 * abs(math.sin(t * 11)), kirp=goz_kirp(t, .8))
def s_c30(t, T):
    y = 640 - 190 * git(t, 0, 1, .15, .9); return el_plani(t, T, DEDE, "dede", poz="kavra", x=640, y=y + 60, o=3.9, a=-8, esya=lambda c, u: kupa(c, 1060, y, 2.6, -6 * git(t, 0, 1, .4, 1.0), renk="#4F8FB8", buhar=t))
def s_c31(t, T):
    w = yum(ara(t, .82, .92)); o, y0 = 3.1, .52
    def goz(c):  # tek göz kırpma: sağ camın içi ten rengiyle kapanır, üstüne gülen kapak çizgisi
        if w > .3: c.it(960, H * y0 + 3 * nef(t), o, -3 + .6 * math.sin(t * 1.7)); c.dolgu(elips(23.7, 10, 24.5, 24.5 * w), TEN); c.cizgi([(6, 14), (15, 7), (24, 5), (33, 7), (42, 14)], 7.5, MUR); c.cik()
    return yuz(t, T, DEDE, "ucus", x=.5, y=y0, o=o, a=-3, z=(1.0, 1.06), yaw=-.15, bak=(-.4, .05), kapak=.42, kasR=git(t, .3, 1.1, .7, .85), agiz="genis" if t < .8 else "gul", ac=.15 + .35 * abs(math.sin(t * 12)), ek=goz, on=lambda f, t: on_bitki(f, 1))

OLC = {"yuz": ["c26@1.1"], "genis": ["c13@1"], "el": ["c08@1"]}
CEKIM = listeden(globals())   # SON SATIR OLARAK KALSIN
