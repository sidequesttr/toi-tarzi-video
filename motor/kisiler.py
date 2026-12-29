"""Dede, bebek, anne: kafa, gövde, kol, el. Kafa yarıçapı 100 birim. Bütün ifadeler parametreyle değişir."""
from cizer import *
KASKET, KASKET2 = "#7C8794", "#5E6875"; BORDO, BORDO2 = "#8E2C55", "#64194A"; KREM, KREM2 = "#FBEBCB", "#E7C99F"
TURUNCU, TURUNCU2 = "#FF7A3D", "#D94E2B"; MORSAC, MORSAC2 = "#8B4FD0", "#6432A8"; KAHVE, KAHVE2 = "#9A5A34", "#6E3A26"; PEMBEK, PEMBEK2 = "#FF9DB6", "#E46E96"
ALTIN, ALTIN2 = "#F2B63C", "#B9741F"; KOT, KOT2 = "#4B73B8", "#33508E"

def goz(c, x, y, w, h, kapak=.35, bak=(0, 0), kirp=0, dis=1, renk="#33125F", kas=None, kirpik=0, egim=0.):
    """Toi göz dili: üst kapak tek, kalın, neredeyse düz çizgi; altında koyu iris, altı mürdüm. Parıltı bir nokta.
    kapak 0 tam açık, .5 yarı inik, .7 mahmur. bak: bakış (-1..1). egim: dış köşe aşağı (+)."""
    if kirp > .92:  # kapalı: hafif aşağı kavis
        c.cizgi([(x - w, y + h * .22), (x - w * .4, y + h * .42), (x + w * .4, y + h * .42), (x + w, y + h * .22)], h * .2); return
    k = kapak + (1 - kapak) * kirp; ust = y - h + 2 * h * k * .82; e = max(h * .24, 3.4) * (1 + .25 * min(k / .5, 1)); L = lambda u: ust + egim * h * u * dis + h * .10 * (abs(u) ** 2.2)
    ix, iy, rw, rh = x + bak[0] * w * .42, y + bak[1] * h * .22, w * .80, h * .98
    al_ = np.array([(x - w * 1.6, L(-1.6))] + [(x + w * u, L(u)) for u in np.linspace(-1.2, 1.2, 13)] + [(x + w * 1.6, L(1.6)), (x + w * 1.6, y + h * 3), (x - w * 1.6, y + h * 3)])
    c.kirp([al_]); p = elips(ix, iy, rw, rh); c.dolgu(p, renk); c.kirp([p])
    c.dolgu(elips(ix, iy + rh * .95, rw * 1.05, rh * .62), "#7C3F86", .75); c.dolgu(elips(ix, iy + rh * 1.02, rw * .8, rh * .30), "#C58BB4", .55); c.dolgu(elips(ix, iy + rh * .12, rw * .46, rh * .46), "#1B0838", .85); c.birak()
    hy = max(iy - rh * .30, ust + h * .26 + e * .3); c.dolgu(elips(ix - rw * .26, hy, rw * .19, rh * .14), "#FFFFFF", .95)
    c.birak()
    c.cizgi([(x - w * .45, y + h * 1.13), (x, y + h * 1.19), (x + w * .45, y + h * 1.12)], h * .055, "#B79CDD", .55, incel=.45)
    uc = 1.06; c.cizgi([(x + w * u, L(u)) for u in (-uc, -.5, 0, .5, uc)], e)
    if kirpik:
        for i in range(2): u = .78 + i * .24; c.cizgi([(x + dis * w * u, L(u * dis)), (x + dis * w * (u + .30), L(u * dis) - h * (.20 - i * .10))], e * .6)

def bebek_kafa(c, x, y, o=1, a=0, yaw=0, pitch=0, kapak=.12, kirpL=0, kirpR=0, kas=0, bak=(0, 0), agiz="kucuk", ac=0., kasket=0, emzik=0, sal=0., bere=0, sac=0, ayik=0.):
    kapak = min(kapak + .44 * (1 - ayik), .74); not_("kafa", c, x, y, kim="bebek", o=o, kapak=kapak, bak=tuple(bak), ayik=ayik)  # varsayılan bakış mahmur ve sakin; ayik=1 yalnız şaşkın an
    c.it(x, y, o, a); dx, dy = yaw * 34, pitch * 26
    for s in (-1, 1):  # kulak
        c.sekil(elips(s * 97 - dx * .35, 14 + dy * -.3, 15, 19), TEN, golge=(-3 * s, -3, PEMBE, .8, 1))
    if not kasket and not bere and not sac:
        for p, r in (([(2, -88), (-5, -103), (-16, -110), (-25, -105)], [6, 6.5, 5, 2]), ([(8, -88), (15, -103), (27, -108), (34, -101)], [6, 6.5, 5, 2]), ([(4, -86), (2, -106), (8, -121), (19, -122), (20, -113)], [8, 8.5, 7, 5, 2])):
            c.sekil(uzuv([(u + dx * .3 + sal * (-90 - v) * .12, v) for u, v in p], r), MORSAC, golge=(-2.5, -3, MORSAC2, .9, .8), ink=c.ink * .8)
    kafa = elips(0, 0, 100, 97, n=80); c.sekil(kafa, TEN, golge=(-9, -10, TEN_G, .95, .9), isik=(9, 7, "#FFE3EE", .8, .6))
    for s in (-1, 1): c.kirp([kafa]); c.dolgu(("e", 0) and elips(dx + s * 58, 34 + dy, 19, 12), ("r", dx + s * 58, 34 + dy, 19, "#FF9DBD", "#FF9DBD00"), .5); c.birak()
    for s, kr in ((-1, kirpL), (1, kirpR)):
        gx = dx + s * (38 - abs(yaw) * 4 * (1 if s * yaw > 0 else 0)); w = 20 * (1 - .18 * max(0, s * yaw)); goz(c, gx, 9 + dy, w, 22, kapak, bak, kr, s, egim=.14 * (1 - ayik))
        ky = -31 + dy - kas * 13; c.cizgi([(gx - 13, ky + (3 if s < 0 else 0) + (0 if s < 0 else -2)), (gx, ky - 5), (gx + 13, ky + (3 if s > 0 else 0) + (0 if s > 0 else -2))], 6.5)
    mx, my = dx * 1.12, 47 + dy
    if emzik: pass
    elif agiz == "esne": p = elips(mx, my + 8, 15 + 7 * ac, 6 + 24 * ac); c.sekil(p, "#5B1A52", ink=c.ink * .8, ic=lambda: (c.dolgu(elips(mx, my + 14 + 30 * ac, 15, 13), "#F27A93"), c.dolgu(elips(mx, my - 18 * ac, 13, 6), "#F6B3C2")))
    elif agiz == "sik": c.sekil(dort(mx, my + 5, 40, 17, 8), "#FFFFFF", ink=c.ink * .8, ic=lambda: [c.cizgi([(mx + q * 10, my - 6), (mx + q * 10, my + 16)], 2.2, "#A894D6", .9) for q in (-1, 0, 1)] + [c.cizgi([(mx - 22, my + 5), (mx + 22, my + 5)], 2, "#A894D6", .7)])
    elif agiz == "genis": p = egri([(mx - 30, my - 10), (mx, my - 3), (mx + 30, my - 10), (mx + 20, my + 14), (mx, my + 23), (mx - 20, my + 14)], True); c.sekil(p, "#5B1A52", ink=c.ink * .8, ic=lambda: (c.dolgu(elips(mx, my + 24, 18, 12), "#F27A93"), c.sekil(dort(mx + 3, my - 2, 12, 10, 3), "#FFFFFF", ink=0)))
    elif agiz == "kucuk": c.cizgi([(mx - 9, my), (mx, my + 5), (mx + 9, my)], 5.5)
    elif agiz == "gul": c.cizgi([(mx - 20, my - 5), (mx - 9, my + 5), (mx + 9, my + 5), (mx + 20, my - 5)], 5.5)
    elif agiz == "o": c.sekil(elips(mx, my + 3, 8 + 3 * ac, 9 + 9 * ac), "#5B1A52", ink=c.ink * .8, ic=lambda: c.dolgu(elips(mx, my + 14 + 6 * ac, 8, 7), "#F27A93"))
    elif agiz == "ac":
        p = egri([(mx - 24, my - 8), (mx, my - 4), (mx + 24, my - 8), (mx + 16, my + 12 + 8 * ac), (mx, my + 20 + 10 * ac), (mx - 16, my + 12 + 8 * ac)], True); c.sekil(p, "#5B1A52", ink=c.ink * .8, ic=lambda: c.dolgu(elips(mx, my + 22 + 8 * ac, 15, 11), "#F27A93"))
    if kasket: kasket_ciz(c, dx, dy, .86)
    if bere: bere_ciz(c, dx, dy)
    if sac:
        S = blob([(-97, 6), (-108, -36), (-86, -84), (-34, -112), (6, -122), (22, -138), (26, -112), (66, -98), (102, -50), (98, 4), (86, -28), (64, -50), (48, -28), (30, -54), (4, -34), (-14, -58), (-40, -30), (-62, -52), (-86, -26)]); c.sekil(S, "#6B3F8F", golge=(-7, -9, "#43246A", .8, .85), ic=lambda: [c.cizgi(p, 4, "#43246A", .7, incel=.35) for p in ([(0, -118), (-40, -84), (-66, -52)], [(10, -116), (6, -76), (0, -44)], [(18, -114), (46, -78), (54, -44)], [(-24, -112), (-72, -76), (-94, -28)], [(40, -106), (80, -66), (92, -24)])] + [c.cizgi([(-70, -78), (-44, -98), (-12, -106)], 8, "#A878C8", .7, incel=.4)])
    c.cik()

def bere_ciz(c, dx=0, dy=0, renk="#FF8E4F", renk2="#E2632F"):
    """Örgü yenidoğan beresi: ponpon, fitil, katlı kenar."""
    g = blob([(-99, -18), (-104, -62), (-78, -104), (-30, -124), (30, -124), (78, -104), (104, -62), (99, -18), (52, -36), (0, -42), (-52, -36)])
    def org():
        for i in range(-8, 9): c.cizgi([(i * 5 + dx * .3, -128), (i * 12.5 + dx * .2, -82), (i * 13, -20)], 3.4, renk2, .55); c.cizgi([(i * 5 + 3 + dx * .3, -128), (i * 12.5 + 6 + dx * .2, -82), (i * 13 + 6, -20)], 2.4, "#FFC79C", .55)
        for j in range(5): c.cizgi([(-120, -46 - j * 17), (0, -66 - j * 17), (120, -46 - j * 17)], 2.2, renk2, .4)
    for q in range(11): b = q * 2 * math.pi / 11; c.sekil(elips(dx * .3 + 17 * math.cos(b), -139 + 15 * math.sin(b), 10, 10), "#FFF3DE", ink=c.ink * .8)
    c.sekil(elips(dx * .3, -139, 21, 19), "#FFF3DE", ink=0, golge=(-4, -5, "#E9CFA8", .9, .9), ic=lambda: [c.cizgi([(dx * .3 + 6 * math.cos(q), -139 + 6 * math.sin(q)), (dx * .3 + 15 * math.cos(q + .3), -139 + 15 * math.sin(q + .3))], 2, "#D9B98C", .8) for q in np.linspace(0, 6, 9)])
    c.sekil(g, renk, golge=(-9, -11, renk2, .7, .9), ic=org)
    s = blob([(-104, -30), (-60, -52), (0, -60), (60, -52), (104, -30), (101, -8), (58, -26), (0, -33), (-58, -26), (-101, -8)])
    c.sekil(s, "#FFA66B", golge=(-3, -7, renk2, .7, .8), ic=lambda: [c.cizgi([(i * 11.5, -64 + abs(i) * 2.2), (i * 11.8, -4)], 3.2, renk2, .55) for i in range(-9, 10)])

def kasket_ciz(c, dx=0, dy=0, o=1., renk=KASKET, renk2=KASKET2):
    c.it(0, -22 - 6 * (1 - o) * 10, .95 * (o if o < 1 else 1))
    g = blob([(-101, -34), (-108, -70), (-84, -112), (-34, -133), (28, -136), (82, -116), (110, -74), (102, -34), (60, -47), (0, -52), (-60, -47)])
    def doku():
        for i in range(-9, 10): c.cizgi([(i * 14 + dx * .4, -150), (i * 17 + dx * .2, -80), (i * 15, -20)], 1.6, renk2, .35)
        for j in range(7): c.cizgi([(-120, -40 - j * 15), (0, -58 - j * 15), (120, -40 - j * 15)], 1.4, "#AEB9C4", .3)
        c.cizgi([(-88, -98), (-30, -118), (34, -120)], 7, "#B7C2CC", .45, incel=.4)
        c.cizgi([(-60, -46), (-66, -84), (-34, -128)], 2.6, renk2, .8, incel=.4); c.cizgi([(64, -46), (72, -84), (40, -130)], 2.6, renk2, .8, incel=.4)
    c.sekil(g, renk, ic=doku, golge=(-10, -11, renk2, .75, .9))
    c.sekil(elips(4 + dx * .2, -136, 11, 6), renk2)
    sx = dx * .55; s = blob([(-84 + sx, -47), (-44 + sx, -60), (0 + sx, -64), (44 + sx, -60), (84 + sx, -47), (74 + sx, -31 + dy * .3), (38 + sx, -23 + dy * .4), (0 + sx, -20 + dy * .4), (-38 + sx, -23 + dy * .4), (-74 + sx, -31 + dy * .3)])
    c.sekil(s, renk, golge=(0, -10, "#465060", .85, .8), ic=lambda: c.cizgi([(-66 + sx, -47), (0 + sx, -57), (66 + sx, -47)], 3, "#B7C2CC", .7, incel=.3))
    c.cik()

def dede_kafa(c, x, y, o=1, a=0, yaw=0, pitch=0, kapak=.4, kirpL=0, kirpR=0, kas=0, kasR=None, bak=(0, .2), agiz="gul", ac=0., ayik=0.):
    not_("kafa", c, x, y, kim="dede", o=o, kapak=min(kapak + .17 * (1 - ayik), .72), bak=tuple(bak), ayik=ayik)
    c.it(x, y, o, a); dx, dy = yaw * 34, pitch * 24; kasR = kas if kasR is None else kasR; kapak = min(kapak + .17 * (1 - ayik), .72)
    for s in (-1, 1):  # kulak + favori
        ex = s * 98 - dx * .45; c.sekil(elips(ex, 10 - dy * .4, 17, 23), TEN, golge=(-4 * s, -4, TEN_G, .9, 1)); c.cizgi([(ex + s * 4, -2), (ex + s * 9, 8), (ex + s * 2, 18)], 3, "#8D77BE", .8, incel=.3)
    kafa = blob([(0, -98), (62, -78), (97, -22), (95, 24), (74, 68), (36, 92), (0, 97), (-36, 92), (-74, 68), (-95, 24), (-97, -22), (-62, -78)])
    c.sekil(kafa, TEN, golge=(-9, -10, TEN_G, .95, .9), isik=(9, 7, "#FFE3EE", .7, .6), hacim=.6)
    for s in (-1, 1):
        fx = s * 88 - dx * .3; c.sekil(blob([(fx - s * -8, -42), (fx + s * 9, -8), (fx + s * 3, 22), (fx - s * 7, 34), (fx - s * 9, 6), (fx - s * 14, -20)]), "#EFEAF8", ink=c.ink * .8, golge=(-3 * s, -4, "#C9BFE0", .9, .8))
    c.kirp([kafa])
    for s in (-1, 1):
        c.dolgu(elips(dx + s * 58, 38 + dy, 21, 13), ("r", dx + s * 58, 38 + dy, 21, "#FF9DBD", "#FF9DBD00"), .4)
        for k in range(2): c.cizgi([(dx * .9 + s * 74, 8 + k * 11 + dy), (dx * .9 + s * 84, 4 + k * 14 + dy)], 1.8, "#9C84C9", .5, incel=.4)
    c.birak()
    for s, kr, ks in ((-1, kirpL, kas), (1, kirpR, kasR)):
        q = 1 - .15 * max(0, s * yaw); gx = dx + s * 36 * q; goz(c, gx, 7 + dy, 23 * q, 20, max(kapak - .13 * max(ks, 0), .1), bak, kr, s, egim=.06)
    # gözlük
    for s in (-1, 1):
        q = 1 - .15 * max(0, s * yaw); gx = dx + s * 36 * q; p = elips(gx, 5 + dy, 34 * q, 32)
        c.kirp([p]); c.dolgu(p, "#FFF2D8", .10); c.birak()
        for en, cr in ((7.5, "#5A2A1E"), (3.6, "#C98A3C")): c.cizgi(np.vstack([p, p[:1]]), en, cr, egrisel=False)
        c.cizgi([(gx + s * 34 * q, 1 + dy), (s * 97 - dx * .4, -6)], 5, "#5A2A1E"); c.cizgi([(gx + s * 34 * q, 1 + dy), (s * 97 - dx * .4, -6)], 2, "#C98A3C")
    c.cizgi([(dx - 4, 3 + dy), (dx, -1 + dy), (dx + 4, 3 + dy)], 6, "#5A2A1E"); c.cizgi([(dx - 6, 3 + dy), (dx, -2 + dy), (dx + 6, 3 + dy)], 2.6, "#C98A3C")
    for s in (-1, 1): c.cizgi([(dx + s * 48, 52 + dy), (dx + s * 60, 66 + dy), (dx + s * 58, 78 + dy)], 2.6, "#A890D0", .65, incel=.45)
    c.cizgi([(dx - 12, 88 + dy * .6), (dx, 91 + dy * .6), (dx + 12, 88 + dy * .6)], 2.4, "#A890D0", .6, incel=.45)
    # ağız ve bıyık
    mx, my = dx * 1.12, 58 + dy
    if agiz == "gul": c.cizgi([(mx - 17, my + 11), (mx - 6, my + 19), (mx + 8, my + 19), (mx + 20, my + 9)], 5.5)
    elif agiz == "duz": c.cizgi([(mx - 11, my + 15), (mx + 11, my + 15)], 5.5)
    elif agiz == "ac": c.sekil(egri([(mx - 17, my + 6), (mx + 17, my + 6), (mx + 11, my + 20 + 9 * ac), (mx - 11, my + 20 + 9 * ac)], True), "#5B1A52", ink=c.ink * .8, ic=lambda: c.dolgu(elips(mx, my + 27 + 6 * ac, 11, 9), "#F27A93"))
    for s in (-1, 1):
        q = 1 - .2 * max(0, s * yaw); b = blob([(mx - s * 3, my - 13), (mx + s * 22 * q, my - 14), (mx + s * 46 * q, my - 1), (mx + s * 60 * q, my - 8), (mx + s * 55 * q, my + 9), (mx + s * 34 * q, my + 15), (mx + s * 10, my + 10), (mx - s * 3, my + 3)])
        def kil(s=s, q=q):
            for k in (1, 3): c.cizgi([(mx + s * (4 + 5 * k), my - 9 + k), (mx + s * (18 + 8 * k) * q, my - 3 + 2 * k), (mx + s * (36 + 7 * k) * q, my + 4 + k)], 1.8, "#B3A5D6", .9, incel=.4)
        c.sekil(b, "#F1ECFA", ink=c.ink * .85, golge=(-3, -5, "#CFC4E8", .9, .8), ic=kil)
    c.sekil(blob([(mx - 13, my - 15), (mx - 8, my - 25), (mx, my - 28), (mx + 8, my - 25), (mx + 13, my - 15), (mx, my - 8)]), TEN, ink=c.ink * .85, golge=(-3, -4, PEMBE, .9, .8), ic=lambda: c.dolgu(elips(mx, my - 14, 11, 9), ("r", mx, my - 14, 11, "#FF9DBD", "#FF9DBD00"), .8)); c.cizgi([(mx - 5, my - 22), (mx + 1, my - 24)], 3, "#FFFFFF", .95)
    kasket_ciz(c, dx, dy)
    # kaş: beyaz gür
    for s, ks in ((-1, kas), (1, kasR)):
        q = 1 - .15 * max(0, s * yaw); gx = dx * 1.02 + s * 37 * q; ky = -33 + dy - ks * 11
        c.sekil(uzuv([(gx - s * 22, ky + 5 + 2 * ks), (gx - s * 4, ky - 4 - 2 * ks), (gx + s * 22, ky + 4)], [4.5, 7, 3.5]), "#E7E0F4", ink=c.ink * .75, golge=(0, -3, "#BFB2DC", .9, .8))
    c.cik()

def anne_kafa(c, x, y, o=1, a=0, yaw=0, pitch=0, kapak=.3, kirp=0, kas=0, bak=(0, 0), agiz="gul", ac=0., arka=0):
    c.it(x, y, o, a); dx, dy = yaw * 36, pitch * 24
    def tel(ps, cr=KAHVE2, al=.6, en=3): [c.cizgi(p, en, cr, al, incel=.35) for p in ps]
    sac = blob([(0, -116), (66, -102), (110, -46), (120, 18), (116, 74), (84, 96), (40, 92), (-40, 92), (-84, 96), (-116, 74), (-120, 18), (-110, -46), (-66, -102)])
    c.sekil(sac, KAHVE, golge=(-10, -10, KAHVE2, .85, .8), ic=lambda: (tel([[(s * 20, -110), (s * 80, -50), (s * 100, 80)] for s in (-1, 1)] + [[(s * 6, -112), (s * 50, -60), (s * 66, 90)] for s in (-1, 1)]), c.cizgi([(-84, -72), (-50, -98), (0, -106)], 8, "#C98A58", .6, incel=.4)))
    if arka: c.cik(); return
    kasl = []
    yuz = elips(dx * .25, 6, 90, 88, n=70); c.sekil(yuz, TEN, golge=(-8, -9, TEN_G, .95, .9), isik=(9, 7, "#FFE3EE", .7, .6))
    for s in (-1, 1): c.kirp([yuz]); c.dolgu(elips(dx + s * 54, 36 + dy, 19, 12), ("r", dx + s * 54, 36 + dy, 19, "#FF8FB3", "#FF8FB300"), .9); c.birak()
    for s in (-1, 1):
        gx = dx + s * 36 * (1 - .12 * max(0, s * yaw)); goz(c, gx, 10 + dy, 17, 20, kapak, bak, kirp, s, "#4A1F66", kirpik=1); ky = -25 + dy - kas * 12; kasl.append([(gx - s * 14, ky + 1 - 3 * kas), (gx, ky - 5), (gx + s * 14, ky + 2)])
    mx, my = dx * 1.12, 50 + dy
    if agiz == "gul": c.cizgi([(mx - 13, my), (mx - 4, my + 7), (mx + 6, my + 7), (mx + 15, my - 2)], 5)
    elif agiz == "duz": c.cizgi([(mx - 10, my + 3), (mx - 2, my), (mx + 5, my + 4), (mx + 12, my + 1)], 5)
    elif agiz == "ac":
        h = 6 + 26 * ac; c.sekil(blob([(mx - 14 - 4 * ac, my - 4), (mx, my - 8), (mx + 14 + 4 * ac, my - 4), (mx + 13 + 3 * ac, my + h * .7), (mx, my + h), (mx - 13 - 3 * ac, my + h * .7)]), "#5B1A52", ink=c.ink * .8, ic=lambda: (c.dolgu(elips(mx, my + h, 13, 11), "#F27A93"), c.dolgu(elips(mx, my - 7, 12, 5), "#FFFFFF")))
    per = blob([(-92, -8), (-96, -52), (-62, -92), (0, -106), (62, -92), (96, -52), (92, -8), (80, -34), (52, -52), (18 + dx * .4, -62), (-22 + dx * .4, -44), (-62, -28)])
    c.sekil(per, KAHVE, golge=(-6, -9, KAHVE2, .8, .8), ic=lambda: (tel([[(30, -104), (-10, -80), (-60, -40)], [(34, -104), (50, -80), (84, -36)], [(20, -106), (-40, -84), (-86, -30)]]), c.cizgi([(-66, -70), (-30, -92), (10, -98)], 7, "#C98A58", .7, incel=.4)))
    for q in kasl: c.cizgi(q, 5, "#43203A")
    c.cik()

# ---------------- gövde, kol, el ----------------
def el(c, x, y, a=0, o=1, poz="yumruk", ayna=1, renk=TEN):
    """Orta plan eli. Bilek (0,0), parmaklar +x yönünde. ayna -1: öteki el."""
    c.it(x, y, o, a); c.c.scale(1, ayna); g = (-3, -5 * ayna, TEN_G, .95, .9)
    if poz == "acik":
        ps = [blob([(-6, -14), (14, -21), (34, -20), (42, 0), (34, 20), (14, 20), (-6, 13)])]
        ps += [uzuv([(30, y0), (52, y1), (70, y2)], [8.6, 8, 7]) for y0, y1, y2 in ((-14, -23, -31), (-5, -9, -12), (5, 6, 7), (13, 19, 24))] + [uzuv([(8, -14), (20, -32), (34, -41)], [9, 8.5, 7.5])]
        c.sekil(ps, renk, golge=g); c.cizgi([(26, -10), (30, 0), (27, 9)], 2, "#A894D6", .7, incel=.4)
    elif poz == "yumruk":
        c.sekil([blob([(-8, -14), (12, -23), (36, -21), (46, -4), (42, 16), (22, 22), (-8, 14)])], renk, golge=g)
        for k in range(3): c.cizgi([(43 - k * 1.5, -10 + k * 10), (30, -9 + k * 9.5), (22, -8 + k * 9)], 3, MUR, .9, incel=.3)
        c.sekil(uzuv([(8, -13), (22, -17), (34, -9)], [8, 8, 7]), renk, golge=(-2, -3 * ayna, TEN_G, .9, .9))
    elif poz == "tut":  # bir kenarı tutar: dört parmak ucu önde
        c.sekil([blob([(-8, -14), (12, -24), (30, -22), (34, 0), (28, 20), (12, 22), (-8, 14)])], renk, golge=g)
        for k in range(4): c.sekil(uzuv([(20, -17 + k * 11), (36, -18 + k * 11.5), (44, -16 + k * 11)], [6.5, 6.5, 5.6]), renk, golge=(-1.5, -2.5 * ayna, TEN_G, .9, .9), ink=c.ink * .85)
    c.cik()

def kol_ik(om, bil, yon=1, u=108, f=100):
    """Doğal dirsek: üst kol u, ön kol f (kafa yarıçapı 100 iken). yon: dirseğin omuz-bilek çizgisinin hangi yanına kırılacağı (+1 sağa inen kolda aşağı).
    Bilek uzaksa kol esnemez, (omuz, dirsek, bilek) düz döner ve denetim.py 'kol uzun' der: o zaman nesneyi ya da kişiyi yaklaştır."""
    a, b = np.array(om, float), np.array(bil, float); d = b - a; L = max(np.hypot(*d), 1e-6); e = d / L; k = np.clip((L * L + u * u - f * f) / (2 * L), -u, u); h = math.sqrt(max(u * u - k * k, 0)) if L < u + f else 0
    if L >= u + f: k = L * u / (u + f)
    return [tuple(a), tuple(a + e * k + np.array([-e[1], e[0]]) * h * yon), tuple(b)]
def kol(c, p, r, renk, golge, manset=None, el_=None, ela=0, elo=1., ayna=1, bant=None, omuz=True):
    """p: omuz, dirsek, bilek. manset: (renk,golge) iç kol ucu. el_: poz adı. Önce el, sonra manşet, sonra kol."""
    if len(p) == 3: q = np.array(p, float); a_, b_ = q[0] - q[1], q[2] - q[1]; na, nb = np.hypot(*a_), np.hypot(*b_); bl_ = c.c.user_to_device(*p[2]); not_("kol", c, *p[1], bilx=bl_[0], bily=bl_[1], ust=na, on=nb, aci=math.degrees(math.acos(np.clip(a_ @ b_ / max(na * nb, 1e-6), -1, 1))))
    if len(p) == 2: bl_ = c.c.user_to_device(*p[1]); not_("onkol", c, *p[0], bilx=bl_[0], bily=bl_[1])
    (x1, y1), (x2, y2) = p[-2:]; b = math.degrees(math.atan2(y2 - y1, x2 - x1)); L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    if el_: el(c, x2 + ux * 5, y2 + uy * 5, b + ela, elo, el_, ayna)
    if manset: c.sekil(uzuv([(x2 - ux * 8, y2 - uy * 8), (x2 + ux * 4, y2 + uy * 4)], [r[-1] * .9] * 2, uc=(False, False)), manset[0], golge=(-3, -4, manset[1], .9, .8))
    if len(p) == 3: g = [uzuv([p[0], tuple(np.array(p[0]) * .5 + np.array(p[1]) * .5), p[1]], [r[0], (r[0] + r[1]) / 2, r[1]]), uzuv([p[1], tuple(np.array(p[1]) * .5 + np.array(p[2]) * .5), (x2, y2)], [r[1], (r[1] + r[2]) / 2, r[2]], uc=(True, False))]
    else: g = uzuv(p, r, uc=(True, False))
    def kiv():
        if len(p) == 3:
            dx, dy = p[1]; n = (-uy, ux)
            for k in (-1, 0, 1): c.cizgi([(dx + ux * (k * 9 + 6) + n[0] * r[1] * .85, dy + uy * (k * 9 + 6) + n[1] * r[1] * .85), (dx + ux * (k * 9 + 9), dy + uy * (k * 9 + 9)), (dx + ux * (k * 9 + 4) - n[0] * r[1] * .3, dy + uy * (k * 9 + 4) - n[1] * r[1] * .3)], 2.6, golge, .9, incel=.4)
        c.cizgi([(x2 - ux * 13 - uy * r[-1], y2 - uy * 13 + ux * r[-1]), (x2 - ux * 13 + uy * r[-1], y2 - uy * 13 - ux * r[-1])], 2.6, golge, .95)
    c.sekil(g, renk, golge=(-5, -8, golge, .85, .8), ic=kiv)
    if omuz:  # omuz yuvarlağının gövde üstündeki iç çizgisini kapat: kol gövdeye diksin, sosis gibi durmasın
        ix = -1 if p[0][0] > 0 else 1; R = r[0]; q = np.array(p[0], float); d = np.array(p[1], float) - q; d /= np.linalg.norm(d)
        m = q + (ix * R * .66, R * .34); c.dolgu(elips(m[0], m[1], R * .8, R * .8), ("r", m[0], m[1], R * .8, renk, renk, renk, renk + "00"))
        c.kirp([uzuv([tuple(q), tuple(np.array(p[1], float))], [R - 3, R - 3])]); c.dolgu(elips(m[0], m[1], R * 2.2, R * 2.2), ("r", m[0], m[1], R * 2.2, renk, renk + "00")); c.birak()
        kx, ky = q[0] + ix * R * .55, q[1] + R * 1.15; c.cizgi([(kx, ky), (kx - ix * R * .22, ky + R * .5), (kx - ix * R * .2, ky + R * 1.0)], 3.2, golge, .95, incel=.35)

def dede_govde(c, boy=300, nef=0., dugme=True):
    """Orijin boyun dibi. Omuzlar y=10, aşağı boy kadar."""
    n = nef * 3
    c.sekil(blob([(-24, -22), (24, -22), (26, 14), (-26, 14)]), TEN, golge=(0, 14, TEN_G, .95, .6))
    c.sekil(blob([(-52, 6), (0, -4), (52, 6), (66, 90), (62, boy + 20), (-62, boy + 20), (-66, 90)]), KREM, golge=(-8, -4, KREM2, .7, .8), ic=lambda: ([c.cizgi([(0, 22), (2, 120), (0, boy)], 2.4, KREM2, .95)] + [c.sekil(elips(1, 46 + k * 44, 4.5), "#B9803F", ink=c.ink * .5) for k in range(int(boy / 44))]))
    for s in (-1, 1):
        c.sekil(blob([(s * 4, 0), (s * 28, -14), (s * 44, 2), (s * 30, 26), (s * 12, 24)]), KREM, golge=(-3, -4, KREM2, .9, .8), ink=c.ink * .85)
        y = blob([(s * 34, -8), (s * 74, 2), (s * (106 + n), 34), (s * (112 + n), 120), (s * 112, boy * .75), (s * 116, boy + 10), (s * 60, boy + 16), (s * 30, boy + 6), (s * 34, boy * .55), (s * 44, 90), (s * 36, 34)])
        def ici(s=s):
            c.cizgi([(s * 50, 30), (s * 60, 100), (s * 50, boy * .6), (s * 47, boy)], 3, BORDO2, .8, incel=.2); c.cizgi([(s * 92, 60), (s * 86, 120), (s * 96, 170)], 3, BORDO2, .7, incel=.4)
            c.cizgi([(s * 70, boy * .64), (s * 100, boy * .62)], 4, BORDO2, .95); c.cizgi([(s * 60, 16), (s * 82, 24), (s * 94, 44)], 5, "#B65A83", .55, incel=.4)
        c.sekil(y, BORDO, golge=(-8, -7, BORDO2, .85, .8), ic=ici)
        c.sekil(blob([(s * 30, -12), (s * 56, -6), (s * 66, 28), (s * 52, 40), (s * 60, 52), (s * 40, 92), (s * 34, 40)]), "#7C2249", golge=(-4, -5, BORDO2, .9, .8), ink=c.ink * .85)
    if dugme: c.sekil(elips(42, boy * .5, 6), ALTIN, golge=(-2, -2, ALTIN2, .9), ink=c.ink * .6); c.sekil(elips(41, boy * .72, 6), ALTIN, golge=(-2, -2, ALTIN2, .9), ink=c.ink * .6)

def bebek_govde(c, boy=170, nef=0.):
    n = nef * 2; g = blob([(-30, -8), (0, -12), (30, -8), (66 + n, 18), (80 + n, 80), (76, boy), (0, boy + 8), (-76, boy), (-80 - n, 80), (-66 - n, 18)])
    def ic():
        for s in (-1, 1): c.cizgi([(s * 62, 40), (s * 54, 80), (s * 60, 120)], 3, TURUNCU2, .8, incel=.4)
        c.cizgi([(-50, 14), (-20, 22), (6, 22)], 5, "#FFB184", .7, incel=.4)
        for k in range(-7, 8): c.cizgi([(k * 11, boy - 14), (k * 11.5, boy + 4)], 2.4, TURUNCU2, .8)
        c.cizgi([(-84, boy - 17), (0, boy - 12), (84, boy - 17)], 2.6, TURUNCU2, .9)
    c.sekil(g, TURUNCU, golge=(-8, -8, TURUNCU2, .75, .8), ic=ic)
    c.sekil(blob([(-34, -14), (0, -8), (34, -14), (36, 2), (0, 11), (-36, 2)]), TURUNCU, golge=(0, -5, TURUNCU2, .8, .8), ink=c.ink * .85)

def anne_govde(c, boy=300, nef=0., onluk=True):
    n = nef * 2
    c.sekil(blob([(-19, -24), (19, -24), (21, 12), (-21, 12)]), TEN, golge=(0, 14, TEN_G, .95, .6))
    g = blob([(-30, -4), (0, 8), (30, -4), (74, 12), (90 + n, 60), (80, 130), (78, 200), (88, boy), (-88, boy), (-78, 200), (-80, 130), (-90 - n, 60), (-74, 12)])
    def ic():
        for s in (-1, 1): c.cizgi([(s * 74, 50), (s * 64, 90), (s * 68, 140)], 3, PEMBEK2, .7, incel=.4)
        c.cizgi([(-60, 22), (-34, 26), (-14, 34)], 5, "#FFC9D6", .8, incel=.4)
        for k in range(-7, 8): c.cizgi([(k * 12, boy - 15), (k * 12.4, boy + 4)], 2.4, PEMBEK2, .7)
        c.cizgi([(-92, boy - 18), (0, boy - 14), (92, boy - 18)], 2.4, PEMBEK2, .8)
    c.sekil(g, PEMBEK, golge=(-8, -8, PEMBEK2, .7, .8), ic=ic)
    c.sekil(blob([(-32, -10), (0, 4), (32, -10), (35, 3), (0, 20), (-35, 3)]), "#FFB3C6", golge=(0, -5, PEMBEK2, .8, .8), ink=c.ink * .85)

def bacak(c, x, y, boy, r, renk, golge, ayak="#5A3425", yon=1, adim=0.):
    """Kalçadan yere tek bacak + ayakkabı."""
    dx = adim * boy * .45; c.sekil(uzuv([(x, y), (x + dx * .6 + yon * abs(adim) * 8, y + boy * .5), (x + dx, y + boy - 12)], [r, r * .92, r * .85], uc=(True, False)), renk, golge=(-6, -4, golge, .8, .8))
    q = max(r * .8, 25); X = x + dx
    c.sekil(blob([(X - yon * q * .9, y + boy - 20), (X + yon * q * .5, y + boy - 24), (X + yon * q * 1.5, y + boy - 12), (X + yon * q * 1.8, y + boy + 4), (X + yon * q * 1.2, y + boy + 10), (X - yon * q * .9, y + boy + 10)]), ayak, golge=(0, -6, "#2F1A2A", .5, .8))

# ---------------- eşya ----------------
def kase(c, x, y, o=1, a=0, corba=1., egim=0., dolu=True):
    """Kâse: ağız elipsi yarı eni 100. egim: ağzın açıklığı (0 yandan, 1 üstten)."""
    c.it(x, y, o, a); e = 20 + 40 * egim
    g = np.vstack([[(100 * math.cos(t), e * math.sin(t) * 0) for t in np.linspace(0, .01, 2)], [(100 * math.cos(t) * (1 - .0 * t), 78 * math.sin(t) ** .8) for t in np.linspace(.01, math.pi - .01, 30)]])
    c.sekil(blob([(-46, 70), (46, 70), (42, 88), (-42, 88)]), "#4E8FD0", golge=(-4, -4, "#2F62A8", .9, .8))
    def nok():
        c.cizgi([(-100, 24), (0, 24 + e * .9), (100, 24)], 7, "#FFF4DC", .95); [c.dolgu(elips(k * 26, 46 + 8 * math.cos(k * .5) + e * .3, 5.5), "#FFF4DC") for k in range(-3, 4)]
        c.cizgi([(-82, 20), (-72, 44), (-52, 62)], 7, "#A9D3F5", .8, incel=.4)
    c.sekil(g, "#5FA5E3", golge=(-9, -9, "#2F62A8", .8, .8), ic=nok)
    c.sekil(elips(0, 0, 100, e), "#8CC4F0", golge=(0, 5, "#3E77BD", .8, .7), ic=(lambda: (c.dolgu(elips(0, 4 + 10 * (1 - corba), 86 * (.75 + .25 * corba), (e - 5) * (.75 + .25 * corba)), ("d", -80, -10, 80, 20, "#FFB347", "#F0802F")), c.cizgi([(-60, 0), (-30, -e * .35), (10, -e * .42)], 5, "#FFE0A0", .8, incel=.4), [c.dolgu(elips(u, v * e / 30, 8, 5), h) for u, v, h in ((30, 6, "#E8613C"), (-12, 10, "#7DBE55"), (48, -4, "#FFE08A"), (-44, 4, "#E8613C"))])) if dolu else None)
    c.cik()
def damla(c, x, y, r, a=0, uz=1.):
    p = [(math.cos(t) * r * (1 if math.cos(t) < 0 else uz), math.sin(t) * r * (1 if math.cos(t) < 0 else max(.0, 1 - math.cos(t) ** 1.5 * .8 * min(1, uz - 1)))) for t in np.linspace(0, 2 * math.pi, 26, endpoint=False)]
    q = np.array([don(k, a) for k in p]) + [x, y]; c.sekil(q, "#FF9A3D", golge=(-r * .18, -r * .2, "#D9641F", .8, .8), ink=c.ink * .75); c.dolgu(elips(x - r * .3, y - r * .35, r * .24, r * .17), "#FFF1CF")
def kasik(c, x, y, o=1, a=0):
    c.it(x, y, o, a); c.sekil(uzuv([(0, 0), (60, 4), (130, 0)], [5, 5, 8]), "#D9DCE8", golge=(0, -4, "#9AA0BC", .9, .8)); c.sekil(elips(-22, 0, 30, 20), "#E7EAF3", golge=(-5, -5, "#9AA0BC", .9, .8)); c.cik()
def saat(c, x, y, R, a=0, bas_=0., akrep=300, yelk=60, san=0., kapak=None, donuk=0.):
    """Altın cep saati, kurma kolu üstte. kapak None: kadran. 0-1: arka kapak kapalı→açık, içinde fotoğraf."""
    o = R / 100; c.it(x, y, o, a)
    c.sekil(elips(0, -139 + bas_ * 7, 21, 18), "#00000000"[:7], al=0, ink=0) if False else None
    p = elips(0, -141 + bas_ * 8, 22, 20); c.cizgi(np.vstack([p, p[:1]]), 15, MUR, egrisel=False); c.cizgi(np.vstack([p, p[:1]]), 8, ALTIN, egrisel=False)
    c.sekil(dort(0, -117 + bas_ * 8, 30, 24, 6), ALTIN, golge=(-5, -3, ALTIN2, .95, .8), ic=lambda: [c.cizgi([(k * 6, -132), (k * 6, -100)], 2, ALTIN2) for k in range(-2, 3)]); c.sekil(dort(0, -102, 20, 14, 3), ALTIN2)
    c.sekil(elips(0, 0, 104), ("d", -80, -80, 80, 90, "#FFE29A", "#F0AE3A", "#C97F22"), golge=(-6, -7, ALTIN2, .8, .8), ic=lambda: (c.cizgi([(-92, -20), (-76, -60), (-38, -88)], 7, "#FFF6D0", .9, incel=.4)))
    c.cik()
def kadran(c, x, y, R, a=0, akrep=300, yelk=60, san=0.):
    o = R / 100; c.it(x, y, o, a)
    c.sekil(elips(0, 0, 84), "#FFF8E6", golge=(9, 10, "#D9BE8E", .8, .9), ink=c.ink * .8)
    for k in range(60):
        b = math.radians(k * 6); u = 76; v = 70 if k % 5 else 63; c.cizgi([(u * math.cos(b), u * math.sin(b)), (v * math.cos(b), v * math.sin(b))], 1.4 if k % 5 else 4, MUR, .8 if k % 5 else 1)
    c.sekil(elips(0, 34, 15), "#FBEBCB", ink=c.ink * .35); b = math.radians(san * 3 - 90); c.cizgi([(0, 34), (11 * math.cos(b), 34 + 11 * math.sin(b))], 2, "#E0533A")
    for ac, L, en in ((akrep, 38, 7), (yelk, 58, 5)):
        b = math.radians(ac - 90); q = (math.cos(b), math.sin(b)); n = (-q[1], q[0]); c.dolgu(blob([(-q[0] * 10, -q[1] * 10), (q[0] * L * .5 + n[0] * en, q[1] * L * .5 + n[1] * en), (q[0] * L, q[1] * L), (q[0] * L * .5 - n[0] * en, q[1] * L * .5 - n[1] * en)]), MUR)
    b = math.radians(san - 90); c.cizgi([(-14 * math.cos(b), -14 * math.sin(b)), (68 * math.cos(b), 68 * math.sin(b))], 2.4, "#E0533A"); c.dolgu(elips(0, 0, 6), "#E0533A"); c.dolgu(elips(0, 0, 2.4), "#FFF8E6")
    c.kirp([elips(0, 0, 84)]); c.dolgu([(-90, -40), (-30, -100), (10, -100), (-90, 10)], "#FFFFFF", .38); c.dolgu([(-90, 26), (30, -100), (40, -100), (-90, 40)], "#FFFFFF", .3); c.birak(); c.cik()
def gazete(c, x, y, w, h, a=0, sal=0.):
    """Açık gazete, okuyana dönük yüzü dışarı bakar."""
    c.it(x, y, 1, a); W, H = w / 2, h / 2
    for s in (-1, 1):
        g = np.array([(0, -H + 10), (s * W * .5, -H - 6 + sal * 6), (s * W, -H + 4), (s * W, H - 6), (s * W * .5, H + 4 + sal * 5), (0, H + 10)]) if s > 0 else np.array([(0, -H + 10), (s * W * .5, -H - 6 - sal * 6), (s * W, -H + 4), (s * W, H - 6), (s * W * .5, H + 4 - sal * 5), (0, H + 10)])
        ust = egri(g[:3]); alt_ = egri(g[3:]); p = np.vstack([ust, alt_])
        def ici(s=s):
            x0 = s * W * .5; c.dolgu(dort(x0, -H + 46, W * .78, 26, 2), "#5B4B78", .85) if s > 0 else c.dolgu(dort(x0, -H * .35, W * .78, H * .85, 3), "#CFC3B4", 1)
            if s < 0:
                c.kirp([dort(x0, -H * .35, W * .78, H * .85, 3)]); c.dolgu(elips(x0 - W * .18, H * .25, W * .4, H * .42), "#9C8E93"); c.dolgu(elips(x0 + W * .22, H * .2, W * .4, H * .36), "#83767F"); c.dolgu(elips(x0 + W * .2, -H * .55, H * .1), "#FBF4E6"); c.birak()
            for k in range(14):
                yy = (-H + 84 + k * 17) if s > 0 else (H * .2 + k * 17)
                if yy < H - 24:
                    for u in (-.2, .2): c.cizgi([(x0 + W * (u - .16), yy), (x0 + W * (u + (.16 if k % 4 else .06)), yy)], 4, "#A79BB4", .75)
        c.sekil(p, "#FBF4E6", golge=(-10 * s if s > 0 else -4, -8, "#D9CBB8", .8, .9), ic=ici)
    c.cizgi([(0, -H + 10), (0, H + 10)], 4, "#B8A99A", .9); c.cik()
