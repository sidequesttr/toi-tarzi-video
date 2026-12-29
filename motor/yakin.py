"""Yakın plan eller ve kol saati. Tuval 1920x1080 tasarım birimi. Çizgi: c.ink piksel."""
from kisiler import *
EL = "#43275C"  # el çizgisi yüz çizgisinden biraz açık
G1 = (-7, -13, TEN_G, .95, .9)
def yama(c, x, y, r): c.dolgu(elips(x, y, r), ("r", x, y, r, "#FFFFFFFF", "#FFFFFFFF", "#FFFFFFFF", "#FFFFFF00"))
def pembelik(c, x, y, r, al=.5): c.dolgu(elips(x, y, r), ("r", x, y, r, "#FBC9DA99", "#FBC9DA44", "#FBC9DA00"), al)
def _p(c, p, r, g=(-5, -11, TEN_G, .95, .9), tirnak=0, k=1.): 
    """Tek parmak: kendi çizgisi ve gölgesi olan uzuv. tirnak: 1 uçta tırnak."""
    c.sekil(uzuv(p, r), TEN, cr=EL, golge=g, ink=c.ink * k)
    if tirnak:
        (x1, y1), (x2, y2) = p[-2:]; b = math.degrees(math.atan2(y2 - y1, x2 - x1)); R = r[-1]
        c.sekil(elips(x2 + math.cos(math.radians(b)) * R * .18, y2 + math.sin(math.radians(b)) * R * .18, R * .62, R * .5, b), "#F6D9EE", cr="#8C74BE", ink=c.ink * .5, golge=(-2, -3, "#E2C2E6", .8, .8)); 
def kirisik(c, x, y, a, b, n=2, ar=13, en=5):
    for k in range(n):
        q = [don(v, a) for v in ((-b, (k - (n - 1) / 2) * ar), (0, (k - (n - 1) / 2) * ar - 5), (b, (k - (n - 1) / 2) * ar))]; c.cizgi([(x + u, y + v) for u, v in q], en, "#8F7AC4", .85, incel=.45)
def kayis(c, x, y, a, eny, enx, kuka=True):
    """Bileği dolanan kahverengi kayış: x,y merkez, a bilek yönü, eny bilek yarıçapı, enx yarı eni."""
    c.it(x, y, 1, a); g = blob([(-enx, -eny - 5), (enx, -eny - 5), (enx * 1.12, 0), (enx, eny + 5), (-enx, eny + 5), (-enx * .9, 0)])
    def dikis():
        for s in (-1, 1): 
            for k in range(-9, 10): c.cizgi([(s * enx * .72 + 4 * (1 - (k / 9) ** 2), k * eny / 9 - 5), (s * enx * .72 + 4 * (1 - (k / 9) ** 2), k * eny / 9 + 5)], 4, "#D99A63", .9)
    c.sekil(g, "#8A4B2A", golge=[(0, -eny * .28, "#4F2517", .75, .9), (-9, 0, "#5E2D1B", .6, .9)], ic=dikis); c.cik()
def kolsaati(c, x, y, R, a=0, basma=0., kapak=0., akrep=300, yelk=60, san=0., foto=None, tus=-52):
    """Kapaklı altın kol saati. kapak 0 kapalı (kadran görünür) .. 1 açık (altında fotoğraf). foto(c): yarıçap 84 dairenin içine çizer."""
    c.it(x, y, R / 100, a)
    c.it(0, 0, 1, tus); c.sekil(dort(118 - basma * 9, 0, 26, 40, 8), ALTIN, golge=(-4, -8, ALTIN2, .95, .8), ic=lambda: [c.cizgi([(107, k * 8), (133, k * 8)], 2.4, ALTIN2) for k in (-1, 0, 1)]); c.sekil(dort(102, 0, 14, 24, 3), ALTIN2); c.cik()
    c.sekil(elips(0, 0, 104, n=72), ("d", -80, -80, 80, 90, "#FFE7A6", "#F2B23E", "#C97F22"), golge=(-6, -8, ALTIN2, .85, .9), ic=lambda: (c.cizgi([(-93, -20), (-77, -58), (-38, -87)], 7, "#FFF8DC", .95, incel=.4), c.cizgi([(60, 74), (80, 52), (92, 22)], 5, "#FFD98A", .8, incel=.4)))
    if kapak > .01 and foto:
        c.sekil(elips(0, 0, 84, n=64), "#E9D3A8", ink=c.ink * .8); c.kirp([elips(0, 0, 82, n=64)]); foto(c); c.birak(); c.kirp([elips(0, 0, 84, n=64)]); c.yarimay([elips(0, 0, 84, n=64)], 9, 10, "#5E3B22", .55, .9); c.birak()
        s = math.cos(kapak * math.radians(160)); c.c.save(); c.c.translate(-92, 0); c.c.rotate(-.12 * kapak); c.c.scale(s if abs(s) > .02 else .02, 1 + .08 * math.sin(kapak * math.pi)); c.c.translate(92, 0)
        if s > 0: kadran(c, 0, 0, 100, 0, akrep, yelk, san)
        else: c.sekil(elips(0, 0, 90, n=64), ("d", 80, -60, -80, 70, "#F7C55A", "#D9922C"), golge=(8, -8, "#B06F1C", .8, .9)); c.sekil(elips(0, 0, 70, n=64), "#F2BA4C", ink=c.ink * .4, cr="#B06F1C")
        c.c.restore(); c.sekil(dort(-96, 0, 14, 46, 5), ALTIN, ink=c.ink * .8, golge=(-3, -5, ALTIN2, .9))
    else: kadran(c, 0, 0, 100, 0, akrep, yelk, san)
    c.cik()
def kolluk(c, p0, p1, r0, r1, renk, golge, man=None, manr=None, manL=70):
    """Bilekten (p0) dirseğe (p1) giden kol kumaşı; man: iç gömlek ucu."""
    d = np.array(p1, float) - p0; L = np.hypot(*d); d /= L; n = np.array([-d[1], d[0]]); p0 = np.array(p0, float); f = lambda u, v: tuple(p0 + d * u + n * v)
    if man:
        g = blob([f(-manL, -manr), f(-manL - 14, 0), f(-manL, manr), f(30, manr * 1.03), f(30, -manr * 1.03)]); c.sekil(g, man[0], golge=(-6, -18, man[1], .9, .9), ic=lambda: (c.cizgi([f(-manL + 18, -manr), f(-manL + 6, 0), f(-manL + 18, manr)], 4, man[1], .95), c.sekil(elips(*f(-manL * .4, manr * .45), 13), "#C79A5A", ink=c.ink * .5)))
    ar = np.linspace(-1, 1, 9); on = [f(-10 - 16 * (1 - v * v), v * r0) for v in ar]; ark = [f(L, v * r1) for v in ar[::-1]]; g = np.vstack([egri(on), egri(ark)])
    def ic():
        x0, y0 = f(0, -r0 * 1.25); x1, y1 = f(0, r0 * 1.25)
        c.dolgu(np.array([f(-60, -r1 * 2), f(L + 60, -r1 * 2), f(L + 60, r1 * 2), f(-60, r1 * 2)]), ("d", x0, y0, x1, y1, golge + "88", "#FFD9E400", "#FFD9E44C", "#FFD9E410", golge + "00", golge + "66", golge + "CC"))
        c.cizgi([f(26, -r0), f(8, 0), f(26, r0)], 5, golge, .95); c.cizgi([f(34, -r0), f(16, 0), f(34, r0)], 3, golge, .7)
        for u, v, w, h in ((.28, -.75, -.1, 40), (.4, .8, .2, -34), (.62, -.8, -.25, 46), (.8, .7, .1, -40)): c.cizgi([f(L * u, r0 * v), f(L * u + h, r0 * (v + w) / 2), f(L * u + h * .4, r0 * w)], 8, golge, .8, incel=.45)
    c.sekil(g, renk, golge=(-10, -26, golge, .85, .95), ic=ic)

def serce(c, uza=1., kavra=1., yakl=1., sik=0., sal=0., saat_=(300, 60, 0.)):
    """Kalite kapısı: dedenin el sırtı bize dönük, serçe uzanmış; bebek yumruğu serçeyi sarmış.
    uza: serçe açılması, kavra: bebek parmaklarının kapanması, yakl: bebek elinin yerine gelişi, sik: sıkma, sal: nefes (px)."""
    dy = sal; bx, by = (1 - yakl) * -330 + sik * 5, (1 - yakl) * 260 + sal * .8
    # 1) bebek kolu + avuç (serçenin arkasında)
    c.it(bx, by)
    c.sekil([uzuv([(590, 880), (690, 800)], [104, 112]), uzuv([(690, 800), (800, 735)], [118, 140]), uzuv([(800, 745), (850, 700)], [138, 118])], TEN, cr=EL, golge=(-10, -16, TEN_G, .95, .9))
    c.cik()
    # 2) dede: başparmak arkada, kol, el
    c.it(0, dy)
    _p(c, [(1480, 420), (1370, 336), (1250, 338)], [66, 58, 48], tirnak=1)
    govde = [uzuv([(1700, 566), (1480, 538), (1400, 528)], [122, 134, 152]), uzuv([(1410, 530), (1350, 524), (1310, 520)], [158, 168, 160])]
    u = uza; s = lambda a, b: tuple(np.array(a) * (1 - u) + np.array(b) * u)
    pr = [54, 53, 50, 46, 40]; pk = [(1270, 648), s((1190, 660), (1110, 684)), s((1120, 668), (960, 700)), s((1090, 668), (800, 692)), s((1085, 668), (640, 652))]
    c.sekil(govde, TEN, cr=EL, golge=(-10, -20, TEN_G, .95, .9)); 
    # serçe
    c.sekil(uzuv(pk, pr), TEN, cr=EL, golge=(-4, -14, TEN_G, .95, .9))
    if u > .6:
        x, y = pk[-1]; b = math.degrees(math.atan2(pk[-1][1] - pk[-2][1], pk[-1][0] - pk[-2][0])); c.it(x, y, 1, b); c.sekil(blob([(-10, -26), (18, -25), (31, -8), (24, 8), (-8, 8), (-16, -8)]), "#F6D9EE", cr="#8C74BE", ink=c.ink * .5, golge=(-3, 4, "#E2C2E6", .8, .8)); c.cik()
        for k, (i, f) in enumerate(((1, .55), (2, .9))):
            p = np.array(pk[i]) * (1 - f) + np.array(pk[i + 1]) * f; kirisik(c, *p, 88, 17, 2, 12, 5)
    # kapalı üç parmak: yüzükten işarete, üst üste
    for p, r in (([(1290, 592), (1220, 588), (1160, 594)], [60, 60, 56]), ([(1290, 505), (1200, 498), (1126, 502)], [64, 64, 59]), ([(1300, 414), (1220, 404), (1146, 410)], [62, 61, 55])):
        c.sekil(uzuv(p, r), TEN, cr=EL, golge=(-6, -17, TEN_G, .95, .9)); kirisik(c, p[2][0] + 6, p[2][1], 90, 24, 2, 13, 5)
    # parmak köklerini el sırtına bağla: çizgiyi örten yumuşak yama + boğum çizgisi
    c.kirp(govde); yama(c, 1400, 520, 178); yama(c, 1390, 400, 100); yama(c, 1340, 590, 100); c.birak()
    for x, y in ((1172, 410), (1152, 502), (1186, 594)): pembelik(c, x, y, 52)
    for x, y, h in ((1286, 414, 30), (1272, 508, 32), (1282, 594, 28)): c.cizgi([(x + 10, y - h), (x - 8, y - 4), (x + 8, y + h * .85)], 5, "#8F7AC4", .8, incel=.45)
    for q in ([(1300, 455), (1360, 462), (1424, 474)], [(1296, 550), (1350, 548), (1414, 546)]): c.cizgi(q, 5, "#B7A5E0", .75, incel=.45)
    c.dolgu(elips(1350, 640, 16, 11, 20), "#E6D3EE", .8); c.dolgu(elips(1392, 612, 10, 7, 20), "#E6D3EE", .8)
    kayis(c, 1492, 540, 6, 139, 62)
    kolluk(c, (1668, 566), (2080, 670), 200, 250, BORDO, BORDO2, (KREM, KREM2), 170, 52)
    kolsaati(c, 1492, 538, 112, 6, 0, 0, *saat_, tus=180 + 40)
    c.cik()
    # 3) bebek parmakları önde
    c.it(bx, by); k = kavra
    for i, x in enumerate((925, 853, 781, 709)):
        y0 = 612 - 6 * math.sin(i / 3 * math.pi) + i * -5; acik = [(x + 4, y0 + 60), (x - 6 - i * 10, y0 - 40), (x - 14 - i * 20, y0 - 112)]; kapa = [(x + 6, y0 + 6), (x - 7, y0 + 50 + sik * 3), (x + 3, y0 + 140 + sik * 6)]
        p = [tuple(np.array(a) * (1 - k) + np.array(b) * k) for a, b in zip(acik, kapa)]; c.sekil(uzuv(p, [41, 43 + sik * 1.5, 37]), TEN, cr=EL, golge=(-5, -12, TEN_G, .95, .9)); 
        if k > .7: c.cizgi([(x - 40, y0 + 74), (x - 22, y0 + 80), (x - 4, y0 + 76)], 4.5, "#8F7AC4", .8, incel=.45); c.sekil(elips(x + 2, y0 + 151 + sik * 6, 20, 15), "#F8DFF0", cr="#A58FD0", ink=c.ink * .42)
    t = [(888, 822), (826, 818), (784 - 22 * k, 803)] if k > .5 else [(800, 900), (900, 860), (960, 800)]
    c.sekil(uzuv(t, [52, 48, 40]), TEN, cr=EL, golge=(-6, -12, TEN_G, .95, .9))
    c.sekil(elips(t[-1][0] - 10, t[-1][1] - 4, 20, 15, 28), "#F8DFF0", cr="#A58FD0", ink=c.ink * .42) if k > .5 else None
    c.cizgi([(622, 772), (660, 812), (700, 834)], 6, "#8F7AC4", .8, incel=.4)
    kolluk(c, (596, 878), (270, 1230), 136, 190, TURUNCU, TURUNCU2)
    c.cik()

def saatli_kol(c, basma=0., parmak=1., kapak=0., foto=None, akrep=300, yelk=60, san=0., sal=0.):
    """Dedenin gözünden kol saati: sol kol sol alttan girer, sağ elin işaret parmağı sağ üstten düğmeye basar. parmak: 0 kadraj dışı 1 yerinde."""
    c.it(0, sal)
    # el sırtı ve parmak kökleri sağda
    for p, r in (([(1390, 560), (1540, 640), (1640, 740)], [92, 80, 66]), ([(1400, 460), (1600, 505), (1740, 590)], [94, 84, 70]), ([(1390, 370), (1590, 372), (1760, 430)], [90, 82, 68]), ([(1360, 290), (1540, 262), (1700, 290)], [84, 76, 62])):
        c.sekil(uzuv(p, r), TEN, cr=EL, golge=(-8, -20, TEN_G, .95, .9)); kirisik(c, *p[1], 80, 30, 2, 15, 6)
    c.sekil([uzuv([(560, 640), (900, 560), (1130, 480)], [232, 218, 222]), uzuv([(1130, 480), (1300, 440), (1400, 425)], [226, 238, 205])], TEN, cr=EL, golge=(-10, -30, TEN_G, .95, .9))
    for x, y in ((1470, 300), (1500, 388), (1490, 480), (1450, 560)): c.cizgi([(x - 6, y - 32), (x + 12, y), (x - 6, y + 30)], 6, "#8F7AC4", .8, incel=.45)
    for q in ([(1250, 350), (1330, 330), (1420, 318)], [(1260, 440), (1350, 425), (1440, 412)], [(1250, 530), (1340, 520), (1420, 508)]): c.cizgi(q, 6, "#B7A5E0", .75, incel=.45)
    kolluk(c, (560, 652), (-90, 860), 300, 350, BORDO, BORDO2, (KREM, KREM2), 262, 70)
    kayis(c, 905, 560, -14, 226, 112); kolsaati(c, 905, 556, 212, -14, basma, kapak, akrep, yelk, san, foto)
    c.cik()
    if parmak > 0:
        q = 1 - parmak; c.it(q * 700, -q * 620 + sal + basma * 9)
        a = math.radians(-14 - 52); tx, ty = 905 + math.cos(a) * 212 * 1.36, 556 + math.sin(a) * 212 * 1.36
        ux, uy = tx, ty - 26
        for p, r in (([(ux + 400, uy - 60), (ux + 330, uy + 40), (ux + 240, uy + 70)], [80, 72, 58]), ([(ux + 420, uy - 150), (ux + 300, uy - 10), (ux + 200, uy + 10)], [82, 74, 60])): c.sekil(uzuv(p, r), TEN, cr=EL, golge=(-8, -16, TEN_G, .95, .9)); kirisik(c, *p[1], 40, 26, 2, 14, 6)
        c.sekil([uzuv([(ux + 640, uy - 300), (ux + 520, uy - 220), (ux + 420, uy - 170)], [160, 168, 150]), uzuv([(ux + 400, uy - 210), (ux + 190, uy - 170), (ux + 60, uy - 70), (ux + 8, uy)], [92, 74, 62, 47])], TEN, cr=EL, golge=(-8, -22, TEN_G, .95, .9))
        kolluk(c, (ux + 640, uy - 300), (ux + 1000, uy - 560), 235, 270, BORDO, BORDO2, (KREM, KREM2), 200, 60)
        kirisik(c, ux + 196, uy - 168, 62, 30, 2, 15, 6); kirisik(c, ux + 78, uy - 86, 42, 24, 2, 13, 5)
        c.sekil(blob([(ux + 14, uy - 46), (ux + 34, uy - 22), (ux + 22, uy + 18), (ux - 4, uy + 26), (ux - 14, uy + 2)]), "#F6D9EE", cr="#8C74BE", ink=c.ink * .5, golge=(-3, -4, "#E2C2E6", .8, .8)) if False else None
        c.it(ux - 2, uy + 2, 1, 128); c.sekil(blob([(-26, -20), (6, -25), (27, -12), (27, 8), (4, 18), (-24, 12)]), "#F6D9EE", cr="#8C74BE", ink=c.ink * .5, golge=(-3, -4, "#E2C2E6", .8, .8)); c.cik()
        c.cik()

def kaseli_el(c, x, y, o=1, a=0, corba=1., egim=.25, tut=1., kay=0., kase_=True, kola=0.):
    """Dedenin eli kâseyi sağdan tutar: başparmak kenarda, dört parmak altta. kay: elin sağa uzaklığı, tut: parmakların kapanması, kola: kol açısı."""
    c.it(x, y, o, a); c.it(kay + 230, 60, 1, kola); c.it(0, 0, 1, 0, 1, 230, 60)
    c.sekil([uzuv([(380, 60), (250, 62), (170, 66)], [76, 82, 84])], TEN, cr=EL, golge=(-6, -12, TEN_G, .95, .9))
    kolluk(c, (350, 60), (1400, 28), 118, 193, BORDO, BORDO2, (KREM, KREM2), 98, 40); c.cik(); c.cik()
    if kase_: kase(c, 0, 0, 1.6, 0, corba, egim)
    c.it(kay, 0); ac = 1 - tut
    for i, (x0, y0, x1, y1, x2, y2) in enumerate(((190, 118, 110, 152, 30, 150), (196, 96, 128, 122, 58, 118), (198, 74, 142, 92, 86, 88), (196, 54, 156, 62, 112, 60))):
        c.sekil(uzuv([(x0, y0), (x1 - ac * 10, y1 + ac * (26 - i * 8)), (x2 - ac * 8, y2 + ac * (60 - i * 18))], [25, 23, 19]), TEN, cr=EL, golge=(-4, -8, TEN_G, .95, .9))
    c.sekil(uzuv([(230, 40), (190 + ac * 8, -6 - ac * 26), (128 - ac * 4, -22 - ac * 52)], [36, 29, 23]), TEN, cr=EL, golge=(-4, -9, TEN_G, .95, .9)); c.sekil(elips(122 - ac * 4, -24 - ac * 54, 15, 11, 10 + ac * 20), "#F6D9EE", cr="#8C74BE", ink=c.ink * .45); yama(c, 246, 62, 58); c.cik()
    c.cik()
