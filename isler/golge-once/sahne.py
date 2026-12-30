"""golge-once: beş videonun ölçülerine göre kurulmuş deneme. Daire yapı, şema, ekran, bölünmüş kare, balon, zaman ve düşünce örneği burada."""
from planlar import *
from taslak import listeden

ALI = Kisi("ali", yas="yetiskin", sac="kisa", sac_renk="#7A3B22", kiyafet="kapusonlu", renk="#3F9A6B", alt="#2F3A6E", ayakkabi="#F2F0FA", yapi="daire")
NINE = Kisi("nine", yas="yasli", sac="topuz", sac_renk="#C9C2D8", gozluk="#6B3F2A", kiyafet="hirka", renk="#B8476B", ic_renk="#FBEBCB", alt="#54466E", yapi="daire")
OTURAN = set(); COKLU = set()

def golge(g, ciz, dx=250, dy=-70, al=.46):
    """Kişinin duvardaki gölgesi: aynı çizimin silueti, kaydırılmış ve flu."""
    c = tuval(0); ciz(c); a = flu(cv2.warpAffine(c.dizi()[..., 3], np.float32([[1.08, 0, dx - 60], [0, 1.08, dy - 40]]), (W, H)), 5)[..., None] * al; return g * (1 - a) + a * np.array([.20, .09, .30], np.float32)
def golgeli(t, T, ad, kisi_, golge_, z=(1.02, 1.08), on=None):
    """Geniş plan, ama gölge ile kişi ayrı poz alır."""
    u = yum(t / T); q = z[0] + (z[1] - z[0]) * u; K = kamera(ad); g = golge(arka(ad, "genis", q), lambda c: (c.it(W / 2, H / 2, q, 0, 1, W / 2, H / 2), golge_(c, K), c.cik())); c = tuval(6, q); kisi_(c, K); return onde(topla(g, c), on, t)

def s_c01(t, T):
    e = git(t, 0, 1, .5, 1.0)
    return golgeli(t, T, "genis", lambda c, K: ALI.ayakta(c, K, -.35, 1.4, yaw=.55, bak=(.5, .1), sol_poz="sarkik", sag_poz="sarkik", nefes=nef(t), kirp=goz_kirp(t, .3)), lambda c, K: ALI.ayakta(c, K, -.35 + .25 * e, 1.4, a=22 * e, sag=(118 * 1., 120 - 90 * e), sag_poz="acik", bak=(1, 0)), on=lambda f, t: on_bitki(f, -1))
def s_c02(t, T):
    return yuz(t, T, ALI, "dede", x=.47, y=.52, o=3.1, z=(1.0, 1.09), yaw=git(t, .1, .75, .3, .6), bak=(git(t, 0, .8, .2, .4), .05), kasR=git(t, 0, 1, .7, .9), kas=git(t, 0, .4, .7, .9), agiz="duz", kirp=goz_kirp(t, .3))
def s_c03(t, T):
    e = git(t, 0, 1, .4, .8)
    return golgeli(t, T, "genis", lambda c, K: ALI.ayakta(c, K, -.35, 1.2, yaw=.6, bak=(.7, .4 * e), kas=.6 * e, nefes=nef(t), kirp=goz_kirp(t, 1.5)), lambda c, K: ALI.ayakta(c, K, -.35, 1.2, yer=-.75 * e, bak=(1, 0)), z=(1.10, 1.22), on=lambda f, t: on_bitki(f, -1))
def saksi(c, x, y, o=1, a=0):
    not_("nesne", c, x, y, ad="saksi", o=o, ust=150, alt=90); c.it(x, y, o, a)
    for q, h in ((-34, 120), (30, 128), (0, 160), (-62, 80), (60, 84)): c.sekil(don_yap(0, -56, q, -h), "#5DAE62", golge=(-6, -6, "#2F7A55", .8, .8))
    c.sekil(blob([(-72, -40), (72, -40), (54, 78), (0, 86), (-54, 78)]), "#E8694F", golge=(-14, -12, koyu("#E8694F"), .85, .8)); c.sekil(dort(0, -48, 170, 40, 14), "#F08A66", golge=(-6, -7, koyu("#E8694F"), .8, .8)); c.cik()
def s_c04(t, T):
    u = ara(t, .5, 1.1)
    def ciz(c, t, T): c.sekil(dort(700, 700, 1100, 60, 10), "#A9683C", golge=(0, -14, "#6E3B2A", .8, .8)); saksi(c, 980 + 320 * u, 550 + 520 * u * u - 60 * math.sin(math.pi * min(u * 1.6, 1)), 2.0, 5 * math.sin(t * 30) * (t < .5) + 75 * u)
    return esya(t, T, "ucus", ciz, z=(1.0, 1.05))
def s_c05(t, T):
    a = git(t, 0, 1, .25, .4)
    return yuz(t, T, ALI, "dede", x=.46, y=.56, o=2.7, z=(1.0, 1.0), yaw=.3, bak=(.3, -.7 + 1.4 * a), ayik=1, kapak=.02, kas=1, kasR=1, agiz="o", ac=a, kirp=goz_kirp(t, .9), on=lambda f, t: on_bitki(f, 1))
def figur(c, x, y, o, dolu, egik=0.):
    """Şemadaki basit kişi: tek renk siluet ya da çizgili."""
    c.it(x, y, o); r = "#5B4A8C" if dolu else "#FFFFFF"; h = 74 * egik; c.sekil([uzuv([(-28, 210), (-24 - 34 * egik, 138 + h * .45), (-12, 70 + h)], [15, 15, 15]), uzuv([(28, 210), (24 + 34 * egik, 138 + h * .45), (12, 70 + h)], [15, 15, 15]), uzuv([(0, 60 + h), (10 * egik, -20 + h)], [34, 36])], r if dolu else "#3F9A6B"); c.sekil(elips(14 * egik, -84 + h, 62, 62), r)
    if not dolu: [c.dolgu(elips(14 * egik + k * 20 + 12, -80 + h, 7, 12), MUR) for k in (-1, 1)]
    c.cik()
def s_c06(t, T):
    return sema(t, T, lambda c, t, T: (harf(c, "KURAL", W / 2, 250, 170 * yay(min(t / .2 + .01, 1)), "#E8505B"), figur(c, 700, 640, 1.5, True), figur(c, 1220, 640, 1.5, False)))
def s_c07(t, T):
    a, b = git(t, 0, 1, .15, .4), git(t, 0, 1, 1.3, 1.55)
    return sema(t, T, lambda c, t, T: (figur(c, 520, 560, 1.7, True, a), figur(c, 1400, 560, 1.7, False, b), ok(c, (740, 620), (1190, 620), ara(t, .6, 1.2)), harf(c, "5 sn", 960, 520, 110, MUR, ara(t, .6, .8))), z=(1.05, 1.12))
def s_c08(t, T):
    e = git(t, 0, 1, .35, .65); x = -200 + 2500 * ara(t, .3, 1.2)
    def ciz(c, K, t, T): ALI.ayakta(c, K, .1, 1.3, a=-9 * e, yaw=-.5, kapak=.32 + .2 * e, bak=(-.6, .2), kirp=0, sol=(-104, 110), sag=(110, 90), sol_poz="acik", sag_poz="acik"); top(c, x, 190 - 60 * (1 - u_(t)), .55, t * 400)
    return zaman(genis(t, T, "genis", ciz, z=(1.12, 1.12), on=lambda f, t: on_bitki(f, 1)), "Üç gün sonra", t)
def u_(t): return (2 * ara(t, .3, 1.2) - 1) ** 2
def s_c09(t, T):
    def k(ad, yw, a, ag, p): return yuz(t, T, ALI, ad, x=.5, y=.5, o=2.3, a=a, z=(1.0, 1.04), yaw=yw, bak=(yw, .2), kasR=.8, agiz=ag, sag=(112, 56), sag_poz=p)
    return bolunmus([(k("dede", -.6, -14, "gul", "avuc"), -620), (k("mutfak_dede", .1, git(t, 0, 12, .2, .4), "duz", "isaret"), 0), (k("giris", .6, 14, "genis", "cimdik"), 620)])
def s_c10(t, T):
    s = 26 * math.sin(t * 11)
    return golgeli(t, T, "genis", lambda c, K: ALI.ayakta(c, K, -.45, 1.4, yaw=.6, bak=(.7, 0), sol_poz="sarkik", sag_poz="sarkik", nefes=nef(t), kirp=goz_kirp(t, .5)), lambda c, K: ALI.ayakta(c, K, -.45, 1.4, sag=(130 + s, -30), sag_poz="acik", bak=(1, 0)), z=(1.05, 1.05), on=lambda f, t: on_bitki(f, 1))
def s_c11(t, T):
    return yuz(t, T, ALI, "mutfak_dede", x=.36, y=.60, o=2.5, z=(1.0, 1.05), yaw=.35, bak=(git(t, .2, .8, .1, .3), -.4), kas=.5, kasR=1, agiz="kucuk", kirp=goz_kirp(t, .15), ek=lambda c: dusunce(c, 1400, 330, 620, 420, (960, 560), lambda c: harf(c, "?", 0, 0, 260 + 16 * math.sin(t * 6), "#E8505B"), t - .35))
def s_c12(t, T):
    def ic(c, e, h, t): c.dolgu(dort(e / 2, h / 2, e, h, 0), ("d", 0, 0, 0, h, "#8FB6D8", "#4F6A96")); c.dolgu(dort(e / 2, h * .92, e, h * .3, 0), "#5B4A6C"); [c.dolgu(p, "#231546") for p in (elips(e * .5, h * .46, 105, 105), dort(e * .5, h * .78, 240, 330, 90), elips(e * .5, h * .315, 52, 46))]; c.sekil(dort(e / 2, 110, e * .7, 84, 42), "#FFFFFF", ink=5); harf(c, "KAPI", e / 2 + 14, 110, 52, MUR); c.dolgu(elips(e * .27, 110, 14), "#E8505B", 1 if int(t * 4) % 2 == 0 else .2)
    return ekran_plani(t, T, "mutfak_masa", ic, a=-4 + 3 * math.sin(t * 40) * (t < .4))
def s_c13(t, T):
    s = 12 * math.sin(t * 10)
    def ciz(c, K, t, T): NINE.ayakta(c, K, .15, 1.5, yaw=-.4, bak=(-.6, .1), agiz="genis", ac=.4 + .3 * math.sin(t * 14), sol=(-146 + s, -12), sol_poz="acik", nefes=nef(t)); balon(c, 1390, 250, ["5 saniyedir", "bekliyorum!"], (1125, 475), t - .3)
    return genis(t, T, "mutfak_genis2", ciz, z=(1.12, 1.18), on=lambda f, t: on_bitki(f, -1))

OLC = {"yuz": ["c02@1", "c05@.8"], "genis": ["c01@1", "c13@1"]}
CEKIM = listeden(globals())   # SON SATIR OLARAK KALSIN
