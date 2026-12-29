"""Gizli eğitim videosunun yeni parçaları: kundak, kronometre, telefon, peluş ayı, çaydanlık, ince belli, annenin yeni saçı."""
from yakin import *
from yakin import _p
BAT, BAT2 = "#FFF4DF", "#EBCFA6"; YIL = "#F6A15F"; GECE, GECE2 = "#BFE0F2", "#93BEDB"
def yildizcik(c, x, y, r, a=0, renk=YIL, al=1.):
    c.dolgu(np.array([don((x + (r if q % 2 == 0 else r * .5) * math.cos(q * math.pi / 5 - 1.57), y + (r if q % 2 == 0 else r * .5) * math.sin(q * math.pi / 5 - 1.57)), a, (x, y)) for q in range(10)]), renk, al)

def kundak(c, x, y, o=1, a=0, govde=1, kol_=None, **kf):
    """Kundaklı yenidoğan: baş (0,0), gövde +x yönünde. kol_: (bx,by,poz,açı) battaniyeden çıkan el."""
    c.it(x, y, o, a)
    c.sekil(blob([(-40, -128), (40, -132), (106, -92), (132, -10), (112, 84), (40, 128), (-40, 128), (-104, 88), (-130, 0), (-106, -88)]), BAT, golge=(-10, -12, BAT2, .9, .9))
    c.it(0, 0, 1, -a * .75); kf.setdefault("bere", 1); bebek_kafa(c, 0, 0, .98, **kf); c.cik()
    if govde:
        g = blob([(52, -112), (120, -118), (236, -104), (344, -70), (410, -8), (398, 60), (320, 104), (200, 128), (90, 138), (6, 126), (40, 92), (84, 40), (92, -20), (76, -76)])
        def desen():
            for i in range(9):
                for j in range(6): yildizcik(c, 60 + i * 46 + (j % 2) * 23, -110 + j * 48, 8.5, i * 31 + j * 17)
            c.cizgi([(70, 120), (190, 60), (330, -76)], 5, BAT2, .95, incel=.3); c.cizgi([(110, 132), (240, 78), (380, -30)], 4, BAT2, .8, incel=.4)
            c.cizgi([(96, -70), (170, -40), (250, 10)], 4, BAT2, .8, incel=.45); c.cizgi([(330, 20), (370, 24), (404, 10)], 4, BAT2, .8, incel=.45); c.cizgi([(150, -112), (196, -80), (270, -66)], 4, BAT2, .7, incel=.45)
        c.sekil(g, BAT, golge=(-12, -16, BAT2, .9, .95), ic=desen)
        k = blob([(52, -112), (76, -76), (92, -20), (84, 40), (40, 92), (6, 126), (30, 136), (78, 104), (116, 44), (124, -22), (106, -84), (84, -116)]); c.sekil(k, "#FFB27C", ink=c.ink * .85, golge=(-4, -8, "#E9824A", .8, .9), ic=lambda: [c.cizgi([(150 * math.cos(q), 150 * math.sin(q)), (70 * math.cos(q), 70 * math.sin(q))], 3, "#E9824A", .5) for q in np.linspace(-1.2, 1.5, 26)])
    if kol_: bx, by, poz, ka = kol_; kol(c, [(170, 10), (bx, by)], (34, 25), "#FFB27C", "#E9824A", None, poz, ela=ka, elo=.95, ayna=-1, omuz=False)
    c.cik()

def kronometre(c, x, y, R, a=0, san=0., bas_=0., bag=1):
    """Cep kronometresi: 10 saniyelik iri kadran. san: ibre (saniye)."""
    c.it(x, y, R / 100, a)
    if bag: c.cizgi([(0, -150), (-46, -196), (-20, -262), (60, -290)], 13, MUR); c.cizgi([(0, -150), (-46, -196), (-20, -262), (60, -290)], 7, "#E5533D")
    p = elips(0, -146, 25, 22); c.cizgi(np.vstack([p, p[:1]]), 16, MUR, egrisel=False); c.cizgi(np.vstack([p, p[:1]]), 9, "#D7DCE8", egrisel=False)
    c.sekil(dort(0, -118 + bas_ * 9, 40, 32, 7), "#E9EDF5", golge=(-6, -4, "#9AA3BC", .95, .8), ic=lambda: [c.cizgi([(q * 7, -140), (q * 7, -96)], 2.4, "#7D87A6") for q in range(-2, 3)]); c.sekil(dort(0, -101, 26, 14, 3), "#AEB6CB")
    c.it(0, 0, 1, 42); c.sekil(dort(0, -114, 26, 22, 6), "#E5533D", golge=(-4, -3, "#A8322A", .9, .8)); c.cik()
    c.sekil(elips(0, 0, 105, n=72), ("d", -80, -80, 80, 90, "#FFFFFF", "#C9D0DF", "#8993AE"), golge=(-6, -8, "#7E88A5", .8, .9), ic=lambda: c.cizgi([(-94, -20), (-78, -60), (-38, -90)], 7, "#FFFFFF", .95, incel=.4))
    c.sekil(elips(0, 0, 87, n=64), "#FFF9EA", golge=(9, 10, "#DCC49A", .8, .9), ink=c.ink * .8)
    q0 = [(0, 0)] + [(80 * math.sin(v), -80 * math.cos(v)) for v in np.linspace(0, math.radians(3.5 * 36), 20)]; c.dolgu(q0, "#FFD27A", .55)
    for q in range(50):
        b = math.radians(q * 7.2 - 90); u = 81; v = 62 if q % 5 == 0 else 73; c.cizgi([(u * math.cos(b), u * math.sin(b)), (v * math.cos(b), v * math.sin(b))], 4.2 if q % 5 == 0 else 1.7, MUR, 1 if q % 5 == 0 else .75)
    for q in range(10): b = math.radians(q * 36 - 90); harf(c, str(q), 48 * math.cos(b), 48 * math.sin(b), 19, MUR)
    b = math.radians(san * 36 - 90); u = (math.cos(b), math.sin(b)); n = (-u[1], u[0])
    c.dolgu([(4 - u[0] * 24 + n[0] * 5, 5 - u[1] * 24 + n[1] * 5), (4 + u[0] * 74, 5 + u[1] * 74), (4 - u[0] * 24 - n[0] * 5, 5 - u[1] * 24 - n[1] * 5)], "#B9956A", .45)
    c.dolgu([(-u[0] * 24 + n[0] * 5, -u[1] * 24 + n[1] * 5), (u[0] * 75 + n[0] * 1.2, u[1] * 75 + n[1] * 1.2), (u[0] * 75 - n[0] * 1.2, u[1] * 75 - n[1] * 1.2), (-u[0] * 24 - n[0] * 5, -u[1] * 24 - n[1] * 5)], "#E5533D"); c.sekil(elips(0, 0, 8), "#E5533D", ink=c.ink * .5); c.dolgu(elips(-1, -1, 3), "#FFF9EA")
    c.kirp([elips(0, 0, 86)]); c.dolgu([(-90, -46), (-34, -100), (6, -100), (-90, 6)], "#FFFFFF", .42); c.dolgu([(-90, 22), (24, -100), (36, -100), (-90, 38)], "#FFFFFF", .32); c.birak(); c.cik()

def kron_el(c, x, y, R, a=0, san=0., bas_=0., renk=(BORDO, BORDO2), kolu=1):
    """Kronometreyi avucunda tutan sağ el, kol sağ alttan gelir. bas_: başparmak düğmeye basar."""
    c.it(x, y, R / 200, a)
    c.sekil([uzuv([(480, 318), (330, 220), (200, 130)], [142, 172, 178]), blob([(-190, -30), (-120, -190), (60, -230), (270, -170), (374, 0), (320, 230), (60, 262), (-130, 200)])], TEN, cr=EL, golge=(-10, -20, TEN_G, .95, .9)); kirisik(c, 402, 268, 35, 90, 2, 20, 6)
    if kolu: kolluk(c, (470, 312), (1500, 930), 205, 290, renk[0], renk[1], (KREM, KREM2), 176, 60)
    kronometre(c, 0, 0, 200, -6, san, bas_)
    for i, (y0, l) in enumerate(((-128, 74), (-42, 96), (48, 96), (134, 74))):  # önde kıvrılan parmak uçları
        c.sekil(uzuv([(-268 + abs(i - 1.5) * 26, y0 * 1.06), (-226 + abs(i - 1.5) * 24, y0), (-222 + l + abs(i - 1.5) * 20, y0 * .94)], [44, 45, 36]), TEN, cr=EL, golge=(-5, -12, TEN_G, .95, .9)); kirisik(c, -240 + abs(i - 1.5) * 24, y0, 90, 20, 2, 12, 5); c.sekil(elips(-208 + l + abs(i - 1.5) * 20, y0 * .94 - 2, 22, 18, 0), "#F6D9EE", cr="#8C74BE", ink=c.ink * .5, golge=(-2, -3, "#E2C2E6", .8, .8))
    ty = -262 + bas_ * 17; c.sekil(uzuv([(286, 20), (288, -158), (190, ty - 4), (22, ty)], [84, 72, 58, 44]), TEN, cr=EL, golge=(-8, -18, TEN_G, .95, .9)); kirisik(c, 200, ty - 6, 96, 30, 2, 14, 6); c.sekil(blob([(26, ty - 32), (-4, ty - 34), (-24, ty - 12), (-18, ty + 8), (10, ty + 6), (28, ty - 6)]), "#F6D9EE", cr="#8C74BE", ink=c.ink * .5, golge=(-2, -3, "#E2C2E6", .8, .8)); c.kirp([blob([(-190, -30), (-120, -190), (60, -230), (270, -170), (366, 0), (312, 230), (60, 262), (-130, 200)])]); yama(c, 290, 90, 112); yama(c, 330, 170, 120); c.birak()
    c.cik()

def dede_serce(c, u=1.):
    """yakin.serce içindeki dede eli, saatsiz. u: serçenin açılması. Uç (640,652)."""
    _p(c, [(1480, 420), (1370, 336), (1250, 338)], [66, 58, 48], tirnak=1)
    govde = [uzuv([(1700, 566), (1480, 538), (1400, 528)], [128, 142, 154]), uzuv([(1410, 530), (1350, 524), (1310, 520)], [158, 168, 160])]
    s = lambda a, b: tuple(np.array(a) * (1 - u) + np.array(b) * u); pr = [54, 53, 50, 46, 40]; pk = [(1270, 648), s((1190, 660), (1110, 684)), s((1120, 668), (960, 700)), s((1090, 668), (800, 692)), s((1085, 668), (640, 652))]
    c.sekil(govde, TEN, cr=EL, golge=(-10, -20, TEN_G, .95, .9)); c.sekil(uzuv(pk, pr), TEN, cr=EL, golge=(-4, -14, TEN_G, .95, .9))
    if u > .6:
        x, y = pk[-1]; b = math.degrees(math.atan2(pk[-1][1] - pk[-2][1], pk[-1][0] - pk[-2][0])); c.it(x, y, 1, b); c.sekil(blob([(-10, -26), (18, -25), (31, -8), (24, 8), (-8, 8), (-16, -8)]), "#F6D9EE", cr="#8C74BE", ink=c.ink * .5, golge=(-3, 4, "#E2C2E6", .8, .8)); c.cik()
        for i, f in ((1, .55), (2, .9)): p = np.array(pk[i]) * (1 - f) + np.array(pk[i + 1]) * f; kirisik(c, *p, 88, 17, 2, 12, 5)
    for p, r in (([(1290, 592), (1220, 588), (1160, 594)], [60, 60, 56]), ([(1290, 505), (1200, 498), (1126, 502)], [64, 64, 59]), ([(1300, 414), (1220, 404), (1146, 410)], [62, 61, 55])): c.sekil(uzuv(p, r), TEN, cr=EL, golge=(-6, -17, TEN_G, .95, .9)); kirisik(c, p[2][0] + 6, p[2][1], 90, 24, 2, 13, 5)
    c.kirp(govde); yama(c, 1400, 520, 178); yama(c, 1390, 400, 100); yama(c, 1340, 590, 100); c.birak()
    for x, y in ((1172, 410), (1152, 502), (1186, 594)): pembelik(c, x, y, 52)
    for x, y, h in ((1286, 414, 30), (1272, 508, 32), (1282, 594, 28)): c.cizgi([(x + 10, y - h), (x - 8, y - 4), (x + 8, y + h * .85)], 5, "#8F7AC4", .8, incel=.45)
    for q in ([(1300, 455), (1380, 462), (1470, 480)], [(1296, 550), (1370, 548), (1460, 546)], [(1330, 620), (1410, 612), (1500, 600)]): c.cizgi(q, 5, "#B7A5E0", .75, incel=.45)
    for x, y, r in ((1390, 640, 15), (1432, 614, 9), (1450, 460, 11)): c.dolgu(elips(x, y, r, r * .7, 20), "#E3CBE8", .85)
    kirisik(c, 1560, 545, 96, 70, 2, 18, 5); kolluk(c, (1640, 560), (2160, 700), 200, 262, BORDO, BORDO2, (KREM, KREM2), 172, 58)

def bebek_avuc(c, kavra=0., sik=0., t=0., on=True, arka=True, manset=("#FFB27C", "#E9824A")):
    """Bebeğin bize dönük avucu, kol alttan. kavra 0 açık .. 1 serçeyi sarmış. arka: avuç ve kol, on: parmaklar (dede parmağı ikisinin arasına çizilir)."""
    kk = kavra; oyn = lambda i: 9 * math.sin(t * 5 + i * 1.3) * (1 - kk)
    kok = [(676, 640), (752, 602), (836, 594), (914, 622)]
    if arka:
        c.sekil([uzuv([(798, 990), (800, 900)], [108, 112]), blob([(652, 700), (664, 616), (740, 574), (850, 566), (944, 612), (966, 720), (938, 850), (872, 924), (740, 926), (672, 840)])], TEN, cr=EL, golge=(-10, -16, TEN_G, .95, .9))
        pembelik(c, 800, 740, 130, .8)
        for q in ([(690, 740), (770, 716), (880, 700)], [(706, 806), (790, 790), (872, 742)], [(930, 716), (872, 780), (862, 880)]): c.cizgi(q, 5, "#C5A7DC", .8, incel=.45)
        c.cizgi([(716, 952), (800, 966), (884, 950)], 5, "#8F7AC4", .8, incel=.4); kolluk(c, (800, 1000), (770, 1500), 150, 200, *manset)
    acikken = kk < .3
    if (acikken and arka) or (not acikken and on):
        for i, (x, y) in enumerate(kok):
            e = (i - 1.5); acik = [(x, y + 26), (x + e * 14 + oyn(i), y - 62), (x + e * 30 + oyn(i) * 2.2, y - 140 + abs(e) * 16)]; kapa = [(x + 4, y + 6), (x - 2, y + 62 + sik * 3), (x + 4, y + 150 + sik * 6)]
            p = [tuple(np.array(a_) * (1 - kk) + np.array(b_) * kk) for a_, b_ in zip(acik, kapa)]; R = [42, 44 + sik * 1.5, 37]
            c.sekil(uzuv(p, R), TEN, cr=EL, golge=(-5, -12, TEN_G, .95, .9))
            if acikken: pembelik(c, *p[2], 34, .9); [c.cizgi([(p[0][0] * (1 - f) + p[2][0] * f - 20, p[0][1] * (1 - f) + p[2][1] * f), (p[0][0] * (1 - f) + p[2][0] * f + 18, p[0][1] * (1 - f) + p[2][1] * f - 2)], 4, "#C5A7DC", .9, incel=.45) for f in (.42, .74)]
            else: (c.cizgi([(x - 26, y + 74), (x - 6, y + 82), (x + 16, y + 76)], 4.5, "#8F7AC4", .8 * (kk - .7) / .3, incel=.45) if kk > .7 else None); c.sekil(elips(p[2][0] - 1, p[2][1] + 10, 20, 15), "#F8DFF0", cr="#A58FD0", ink=c.ink * .42)
    bas_ = [tuple(np.array(u) * (1 - kk) + np.array(v) * kk) for u, v in zip([(906, 826), (1006, 756), (1050, 668)], [(916, 842), (880, 812 + sik * 3), (800, 806 + sik * 4)])]; ic_ = blob([(658, 700), (670, 618), (744, 580), (850, 572), (938, 616), (960, 720), (932, 848), (868, 918), (744, 920), (678, 838)])
    if (acikken and arka) or (not acikken and on):
        c.sekil(uzuv(bas_, [56, 50, 40]), TEN, cr=EL, golge=(-6, -12, TEN_G, .95, .9)); c.kirp([ic_])
        if acikken: [yama(c, x, y + 58, 62) for x, y in kok]
        yama(c, 880, 868, 78); c.birak()
        if acikken: [c.cizgi([(kok[i][0] + 38, kok[i][1] + 2), (kok[i][0] + 38, kok[i][1] + 26)], 5, EL, .9, incel=.45) for i in range(3)]
        if kk > .5: c.sekil(elips(bas_[2][0] - 8, bas_[2][1] - 3, 20, 15, 10), "#F8DFF0", cr="#A58FD0", ink=c.ink * .42)

def serce_kalk(c, x, y, o=1, a=0, u=1.):
    """Avuç içi bize dönük yumruk, yalnız serçe havada (u). Bilek (0,0), yukarı bakar."""
    c.it(x, y, o, a); c.sekil([uzuv([(0, 60), (0, -40)], [40, 46]), blob([(-66, -60), (-62, -128), (-20, -158), (40, -154), (70, -120), (68, -50), (36, -18), (-36, -18)])], TEN, golge=(-7, -10, TEN_G, .95, .9))
    c.sekil(uzuv([(50, -120), (62, -120 - 62 * u), (70, -120 - 128 * u)], [22, 21, 17]), TEN, golge=(-4, -6, TEN_G, .95, .9)); c.kirp([elips(4, -92, 62, 60)]); yama(c, 48, -108, 32); c.birak(); c.cizgi([(54, -176 * u), (68, -178 * u)], 3, "#9A86CC", .8, incel=.4)
    for i, xx in enumerate((-44, -14, 16)): c.sekil(uzuv([(xx, -142), (xx - 2, -116), (xx + 2, -88)], [18, 19, 16]), TEN, golge=(-3, -6, TEN_G, .95, .9)); c.cizgi([(xx - 9, -110), (xx + 8, -110)], 2.6, "#9A86CC", .7, incel=.4)
    c.sekil(uzuv([(-62, -62), (-24, -76), (22, -76)], [21, 20, 16]), TEN, golge=(-3, -7, TEN_G, .95, .9)); c.sekil(elips(26, -78, 10, 8), "#F8DFF0", cr="#A58FD0", ink=c.ink * .45); c.cik()

def anne2(c, x, y, o=1, a=0, yaw=0, pitch=0, kapak=.24, kirp=0, kas=0, bak=(0, 0), agiz="gul", ac=0., sal=0.):
    """Annenin yeni saçı: tepede dağınık topuz, yana ayrılmış perçem, iki yanda bukle. Yüz planı için."""
    not_("kafa", c, x, y, kim="anne", o=o, kapak=kapak, bak=tuple(bak), ayik=0)
    c.it(x, y, o, a); dx, dy = yaw * 36, pitch * 24; SK, SG, SI = "#A5623A", "#74402A", "#D79663"
    def tel(ps, cr=SG, al=.65, en=3): [c.cizgi(p, en, cr, al, incel=.35) for p in ps]
    c.it(dx * -.25 + sal * 2, -128, 1, sal * 2); g = blob([(-58, 10), (-66, -28), (-34, -62), (14, -68), (56, -42), (64, 2), (34, 34), (-28, 36)])
    c.sekil(uzuv([(38, -48), (60, -72), (54, -92)], [9, 7, 2]), SK, ink=c.ink * .85); c.sekil(uzuv([(-44, -44), (-72, -58), (-78, -44)], [9, 6, 2]), SK, ink=c.ink * .85)
    c.sekil(g, SK, golge=(-8, -10, SG, .8, .9), ic=lambda: (tel([[(-52, 8), (-20, -44), (44, -38)], [(-40, 24), (4, -20), (58, -12)], [(-8, 34), (24, 6), (56, 14)], [(-60, -20), (-30, -52), (10, -62)]], en=4), c.cizgi([(-40, -26), (-12, -50), (22, -54)], 7, SI, .75, incel=.4))); c.cik()
    c.sekil(blob([(-26, -92), (0, -104), (26, -92), (24, -82), (0, -90), (-24, -82)]), "#FF9DB6", ink=c.ink * .85, golge=(-3, -4, "#E46E96", .9, .8))
    ark = blob([(0, -106), (60, -92), (101, -44), (108, 12), (100, 58), (84, 84), (-84, 84), (-100, 58), (-108, 12), (-101, -44), (-60, -92)]); c.sekil(ark, SK, golge=(-10, -10, SG, .85, .8))
    for s in (-1, 1): ex = s * 92 - dx * .4; c.sekil(elips(ex, 16, 13, 18), TEN, golge=(-3 * s, -3, PEMBE, .9, 1)); c.sekil(elips(ex + s * 2, 40, 5.5), "#FFD76A", ink=c.ink * .6)
    yuz = blob([(0, -84), (58, -68), (89, -20), (88, 26), (68, 66), (32, 90), (0, 95), (-32, 90), (-68, 66), (-88, 26), (-89, -20), (-58, -68)]); c.sekil(yuz, TEN, golge=(-8, -9, TEN_G, .95, .9), isik=(9, 7, "#FFE3EE", .7, .6))
    c.kirp([yuz])
    for s in (-1, 1): c.dolgu(elips(dx + s * 54, 36 + dy, 21, 13), ("r", dx + s * 54, 36 + dy, 21, "#FF8FB3", "#FF8FB300"), .55)
    c.birak(); kasl = []
    for s in (-1, 1): q = 1 - .12 * max(0, s * yaw); gx = dx + s * 36 * q; goz(c, gx, 8 + dy, 20 * q, 21, min(kapak + .16, .7), bak, kirp, s, "#5A2A52", kirpik=1); ky = -29 + dy - kas * 12; kasl.append([(gx - s * 15, ky + 2 - 3 * kas), (gx, ky - 5), (gx + s * 15, ky + 3)])
    mx, my = dx * 1.12, 50 + dy; c.cizgi([(mx - 5, my - 15), (mx + 1, my - 11), (mx + 5, my - 14)], 3, "#C78FB4", .9, incel=.4)
    if agiz == "gul": c.cizgi([(mx - 17, my), (mx - 6, my + 9), (mx + 7, my + 9), (mx + 18, my - 1)], 5.4)
    elif agiz == "duz": c.cizgi([(mx - 10, my + 4), (mx + 11, my + 3)], 5)
    elif agiz == "genis": h = 12 + 22 * ac; c.sekil(egri([(mx - 28, my - 6), (mx, my - 1), (mx + 28, my - 6), (mx + 20, my + h * .7), (mx, my + h), (mx - 20, my + h * .7)], True), "#5B1A52", ink=c.ink * .8, ic=lambda: (c.dolgu(elips(mx, my + h, 17, 12), "#F27A93"), c.dolgu(dort(mx, my - 2, 44, 11, 4), "#FFFFFF")))
    elif agiz == "o": c.sekil(elips(mx, my + 5, 9 + 3 * ac, 10 + 9 * ac), "#5B1A52", ink=c.ink * .8, ic=lambda: c.dolgu(elips(mx, my + 17 + 6 * ac, 9, 8), "#F27A93"))
    per = [blob([(-26, -98), (-62, -84), (-95, -40), (-99, 4), (-86, -8), (-74, -36), (-36, -58), (14, -72), (8, -98)]), blob([(-2, -100), (46, -92), (86, -56), (99, 2), (88, -8), (70, -36), (30, -62), (4, -74)])]
    c.sekil(per, SK, golge=(-5, -8, SG, .75, .8), ic=lambda: (tel([[(-4, -98), (-52, -72), (-92, -14)], [(0, -96), (-40, -70), (-78, -30)], [(6, -98), (52, -72), (92, -14)], [(6, -90), (44, -64), (76, -30)]], en=3.4), c.cizgi([(-70, -66), (-44, -84), (-18, -92)], 7, SI, .75, incel=.4), c.cizgi([(34, -86), (58, -74), (74, -56)], 6, SI, .6, incel=.4)))
    for s in (-1, 1): c.sekil(uzuv([(s * 90, -14), (s * 100, 28), (s * 90 + sal * 4, 62), (s * 98 + sal * 6, 84)], [8, 9, 7, 2]), SK, ink=c.ink * .85, golge=(-3, -3, SG, .8, .8))
    for q in kasl: c.cizgi(q, 5.4, "#5B2F33")
    c.cik()
def anne_gecelik(c, boy=300, nef=0.):
    n = nef * 2; c.sekil(blob([(-19, -24), (19, -24), (22, 16), (-22, 16)]), TEN, golge=(0, 14, TEN_G, .95, .6))
    g = blob([(-34, -2), (0, 26), (34, -2), (76, 12), (92 + n, 60), (84, 130), (88, 200), (98, boy), (-98, boy), (-88, 200), (-84, 130), (-92 - n, 60), (-76, 12)])
    c.sekil(g, GECE, golge=(-8, -8, GECE2, .75, .9), ic=lambda: ([c.dolgu(elips(-90 + i * 26 + (j % 2) * 13, 10 + j * 24, 4.2), "#FFFFFF", .9) for i in range(8) for j in range(int(boy / 24) + 1)], [c.cizgi([(s * 74, 50), (s * 64, 90), (s * 68, 140)], 3, GECE2, .9, incel=.4) for s in (-1, 1)]))
    c.sekil(blob([(-40, -12), (-30, -14), (0, 22), (30, -14), (40, -12), (34, 14), (0, 40), (-34, 14)]), "#FFFFFF", ink=c.ink * .85, golge=(0, -5, GECE2, .8, .8))

def ayi(c, x, y, o=1, a=0, sal=0.):
    """Peluş ayı: dikişli göbek, düğme göz, turkuaz atkı. Gövde merkezi (0,0)."""
    not_("ayi", c, x, y, o=o, a=a)
    c.it(x, y, o, a); K, K2 = "#D99A5B", "#A9683A"; g = (-6, -9, K2, .75, .9)
    def tuy(X, Y, R, n=9): [c.cizgi([(X + R * math.cos(q) * .72, Y + R * math.sin(q) * .72), (X + R * math.cos(q + .12) * .88, Y + R * math.sin(q + .12) * .88)], 3, K2, .55, incel=.4) for q in np.linspace(0, 6.28, n, endpoint=False)]
    for s in (-1, 1): c.sekil(uzuv([(s * 34, 52), (s * 62, 92 + sal * s * 8)], [30, 34]), K, golge=g); c.sekil(elips(s * 68, 100 + sal * s * 8, 20, 22, s * 20), "#F6D9AE", ink=c.ink * .7)
    for s in (-1, 1): c.sekil(uzuv([(s * 48, -18), (s * 92, -44 + sal * 22)], [23, 27]), K, golge=g)
    c.sekil(blob([(0, -46), (46, -28), (66, 22), (50, 72), (0, 88), (-50, 72), (-66, 22), (-46, -28)]), K, golge=g, ic=lambda: tuy(0, 20, 62)); c.sekil(elips(0, 30, 38, 42), "#F6D9AE", ink=c.ink * .7, golge=(-4, -6, "#DDB27C", .8, .9), ic=lambda: c.cizgi([(0, -14), (0, 74)], 2.6, "#B9854E")); [c.cizgi([(-6, 4 + q * 13), (6, 4 + q * 13)], 3, "#B9854E") for q in range(5)]
    for s in (-1, 1): c.sekil(elips(s * 56, -142, 27, 27), K, golge=g); c.sekil(elips(s * 55, -139, 14, 14), "#F2B79C", ink=c.ink * .6)
    c.sekil(blob([(0, -162), (54, -146), (78, -96), (62, -50), (0, -34), (-62, -50), (-78, -96), (-54, -146)]), K, golge=g, ic=lambda: tuy(0, -98, 72, 12)); c.sekil(elips(0, -76, 34, 26), "#F6D9AE", ink=c.ink * .7, golge=(-3, -4, "#DDB27C", .8, .9))
    c.sekil(blob([(-13, -94), (13, -94), (7, -80), (-7, -80)]), "#5A2E2A", ink=0); c.cizgi([(0, -80), (0, -70), (-11, -63)], 3.6, "#5A2E2A"); c.cizgi([(0, -70), (11, -63)], 3.6, "#5A2E2A")
    c.dolgu(elips(-30, -108, 9.5, 11), MUR); c.dolgu(elips(-33, -112, 3.4, 4), "#FFFFFF"); c.sekil(elips(30, -108, 11), "#5FB3AE", ink=c.ink * .6); [c.dolgu(elips(30 + u, -108 + v, 2.2), MUR) for u in (-3.4, 3.4) for v in (-3.4, 3.4)]
    c.sekil(blob([(-58, -50), (0, -34), (58, -50), (60, -30), (0, -12), (-60, -30)]), "#4FA9A3", golge=(-3, -6, "#2F7F7B", .8, .8)); c.sekil(uzuv([(34, -26), (50, 12 + sal * 10), (44, 44 + sal * 16)], [13, 14, 15], uc=(True, False)), "#4FA9A3", golge=(-4, -4, "#2F7F7B", .8, .8)); c.cik()

def caydanlik(c, x, y, o=1, a=0):
    """Kırmızı emaye çaydanlık, ağız solda: uç (-196,-52). Sap sağda, tutma yeri (150,-8)."""
    c.it(x, y, o, a); K, K2 = "#E5533D", "#A8322A"
    p = [(92, -62), (150, -70), (178, -14), (150, 44), (92, 46)]; c.cizgi(p, 30, MUR); c.cizgi(p, 20, "#7A4A2C"); c.cizgi([(110, -62), (146, -62), (166, -20)], 5, "#B97F52", .8, incel=.4)
    c.sekil(uzuv([(-84, 34), (-138, 6), (-162, -40), (-194, -58)], [30, 21, 16, 13]), K, golge=(-5, -8, K2, .8, .9)); c.sekil(elips(-197, -60, 7, 13, 30), "#6D1E22", ink=c.ink * .6)
    c.sekil(blob([(-60, -78), (60, -78), (104, -20), (102, 48), (64, 84), (-64, 84), (-102, 48), (-104, -20)]), K, golge=(-13, -12, K2, .85, .95), ic=lambda: ([c.dolgu(elips(-96 + i * 32 + (j % 2) * 16, -42 + j * 26, 6.5), "#FFE9D2", .92) for i in range(7) for j in range(5)], c.cizgi([(-84, -10), (-76, -40), (-50, -62)], 11, "#FFB6A0", .8, incel=.4)))
    c.sekil(blob([(-66, -80), (0, -72), (66, -80), (56, -100), (0, -112), (-56, -100)]), K, golge=(-5, -6, K2, .8, .8)); c.sekil(elips(0, -118, 14, 12), "#FFE9D2", golge=(-3, -4, "#D9A97C", .8, .8)); c.sekil(blob([(-62, 80), (62, 80), (56, 94), (-56, 94)]), "#8C2A28", ink=c.ink * .8); c.cik()

def ince_belli(c, x, y, o=1, dolu=.8, t=0., tabak=1):
    """Yandan ince belli bardak; ağız (0,-150), dip (0,0)."""
    c.it(x, y, o); pr = [(0, 40), (.16, 45), (.34, 40), (.56, 31), (.78, 41), (1, 52)]; H_ = 150; gen = lambda v: float(np.interp(v, [q[0] for q in pr], [q[1] for q in pr]))
    if tabak: c.sekil(elips(0, 4, 100, 20), "#FFF6EA", golge=(-6, -8, "#E0C6B4", .9, .8), ic=lambda: [c.dolgu(elips(86 * math.cos(q), 4 + 15 * math.sin(q), 8, 3), "#E5533D") for q in np.linspace(0, 6.28, 22)]); c.sekil(elips(0, 1, 56, 10), "#F0DCCB", ink=c.ink * .5)
    v = np.linspace(0, 1, 24); sol = [(-gen(q), -q * H_) for q in v]; sag = [(gen(q), -q * H_) for q in v[::-1]]; govde = np.array(sol + sag)
    c.dolgu(govde, "#EAF6FA", .5)
    if dolu > .02:
        w = np.linspace(.05, .05 + .85 * dolu, 20); g = np.array([(-gen(q) + 5, -q * H_) for q in w] + [(gen(q) - 5, -q * H_) for q in w[::-1]]); c.dolgu(g, ("d", 0, 0, 0, -H_, "#7E1F12", "#C2461A", "#E98A2E")); yy = -w[-1] * H_; c.dolgu(elips(0, yy, gen(w[-1]) - 5, 7), "#F0A347"); c.cizgi([(-gen(.3) + 13, -.12 * H_), (-gen(.5) + 11, -.4 * H_), (-gen(.7) + 13, min(-.62 * H_, yy + 8))], 6, "#FFD28A", .75, incel=.4)
    q = np.vstack([govde, govde[:1]]); c.cizgi(q, c.ink * .9 / c._px() if False else 5.2, MUR, egrisel=False); c.cizgi([(gen(.9) - 9, -.92 * H_), (gen(.7) - 8, -.68 * H_)], 5, "#FFFFFF", .95, incel=.4); c.cizgi([(-gen(.95) + 9, -.97 * H_), (-gen(.8) + 8, -.8 * H_)], 6, "#FFFFFF", .9, incel=.4)
    r = elips(0, -H_, 52, 9); c.cizgi(np.vstack([r, r[:1]]), 7, MUR, egrisel=False); c.cizgi(np.vstack([r, r[:1]]), 3.4, "#F4D27A", egrisel=False); c.cik()

def telefon(c, x, y, w, h, a=0):
    """Telefon çerçevesi: ekran şeffaf kalır (içerik önce basılır). Telefon DİK tutulur: h > w; yatay çağrı denetimden geçmez."""
    not_("telefon", c, x, y, w=w, h=h)
    c.it(x, y, 1, a); d = dort(0, 0, w + 74, h + 62, 58); i = dort(0, 0, w, h, 30)
    c.c.push_group(); c.sekil(d, "#3A3157", golge=(-9, -12, "#201A3A", .9, .8), ic=lambda: c.cizgi([(-w / 2, -h / 2 - 22), (w / 2, -h / 2 - 22)], 5, "#8578B8", .8, incel=.2)); c.c.set_operator(cairo.OPERATOR_CLEAR); c.c.new_path(); c._yol(i); c.c.fill(); c.c.set_operator(cairo.OPERATOR_OVER); c.c.pop_group_to_source(); c.c.paint()
    c._renk(MUR); c.c.set_line_width(5); c.c.new_path(); c._yol(i); c.c.stroke(); c.dolgu(dort(0, -h / 2 - 16, 84, 9, 5), "#15102B"); c.sekil(dort(w / 2 + 38, -h * .16, 12, 110, 5), "#5A4E86", ink=3); c.cik()
def tel_arka(c, x, y, o, a=0):
    """Dik tutulan telefonun arkası, 96x176."""
    not_("telefon", c, x, y, w=96, h=176); c.it(x, y, o, a); c.sekil(dort(0, 0, 96, 176, 17), "#5C4F96", golge=(-6, -8, "#372C68", .9, .8), ic=lambda: c.cizgi([(38, -70), (41, 0), (38, 66)], 5, "#9B8ED0", .8, incel=.4)); c.sekil(dort(-20, -59, 40, 40, 11), "#3A3157", ink=c.ink * .6); [c.sekil(elips(-20 + dx, -59 + dy, 7.4), "#8FD0E8", ink=c.ink * .4) for dx, dy in ((-8.5, -8.5), (8.5, 8.5))]; c.dolgu(elips(-11.5, -67.5, 3.6), "#FFF3C4"); c.cik()
