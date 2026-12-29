"""Hazır eşyalar. Hepsi aynı çağrı: kupa(c, x, y, o=1, a=0, renk="#..."). (x, y) eşyanın ortası, o büyüklük (1: yaklaşık 200 piksel), a derece. Resimleri: referans/esyalar.jpg
Yeni eşya yazarken bu dosyadaki bir örneği kopyala: önce not_ satırı (denetim eşyanın yerini buradan bilir), sonra büyükten küçüğe parçalar, en son bir iki beyaz parlak leke."""
from ortak import *
from kisi import koyu, acik
def _bas(c, ad, x, y, o, a, ust=100, alt=100): not_("nesne", c, x, y, ad=ad, o=o, ust=ust, alt=alt); c.it(x, y, o, a)
def _g(renk, dx=-16, dy=-14): return (dx, dy, koyu(renk, .32), .85, .8)
def parlak(c, p, en=9, al=.7): c.cizgi(p, en, "#FFFFFF", al, incel=.4)
def kupa(c, x, y, o=1, a=0, renk="#E8694F", buhar=None):
    """buhar: t verilirse duman çıkar."""
    _bas(c, "kupa", x, y, o, a, 90, 90); q = egri([(66, -40), (128, -44), (136, 22), (62, 44)], n=12); c.cizgi(q, 40, MUR, egrisel=False); c.cizgi(q, 25, renk, egrisel=False)
    c.sekil(egri([(-80, -70), (-76, 20), (-62, 74), (0, 84), (62, 74), (76, 20), (80, -70)], False), renk, golge=_g(renk)); c.sekil(elips(0, -70, 80, 20), acik(renk), ink=5); c.dolgu(elips(0, -66, 64, 13), "#6B3A2A"); parlak(c, [(-56, -34), (-54, 10), (-44, 46)])
    if buhar is not None: [c.cizgi([(k * 30, -100), (k * 30 + 14 * math.sin(buhar * 3 + k), -140), (k * 30 - 12 * math.sin(buhar * 3 + k), -186)], 12, "#FFFFFF", .5, incel=.45) for k in (-1, 0, 1)]
    c.cik()
def mektup(c, x, y, o=1, a=0, renk="#FFF3DC", muhur="#D9484E", acik_=0.):
    _bas(c, "mektup", x, y, o, a, 80, 80); c.sekil(dort(0, 0, 240, 156, 10), renk, golge=_g(renk, -10, -10)); [c.cizgi([(k * 116, 72), (k * 20, -4)], 5, koyu(renk, .35), .8) for k in (-1, 1)]
    u = -74 + 90 * (1 - 2 * acik_); c.sekil(np.array([(-116, -74), (0, u + 6), (116, -74)]), acik(renk, .5), ink=6, golge=(0, -8, koyu(renk, .2), .8, .8)); c.sekil(elips(0, u - 6, 26, 25), muhur, ink=5, golge=_g(muhur, -5, -5)); parlak(c, [(-12, u - 16), (0, u - 21)], 5); c.cik()
def kitap(c, x, y, o=1, a=0, renk="#4F8FB8", susu="#F4C95D"):
    _bas(c, "kitap", x, y, o, a, 112, 112); c.sekil(dort(10, 4, 168, 216, 8), "#FFF6E3", golge=(-10, -8, "#E3CFA8", .9, .6)); [c.cizgi([(-60, 104 + k), (92, 104 + k)], 3, "#CDB68C", .7) for k in (-8, 0)]
    c.sekil(dort(0, -6, 168, 212, 10), renk, golge=_g(renk)); c.dolgu(dort(-66, -6, 14, 206, 2), koyu(renk, .25), .8); c.sekil(elips(14, -24, 40, 40), susu, ink=5, golge=_g(susu, -7, -7)); c.dolgu(dort(14, 58, 92, 12, 6), susu); parlak(c, [(-44, -92), (-20, -98)]); c.cik()
def paket(c, x, y, o=1, a=0, renk="#E8694F", serit="#FFE3A0"):
    _bas(c, "paket", x, y, o, a, 120, 90); c.sekil(dort(0, 20, 190, 146, 10), renk, golge=_g(renk)); c.dolgu(dort(0, 20, 34, 142, 0), serit); c.sekil(dort(0, -58, 212, 44, 10), acik(renk, .15), golge=_g(renk, -8, -8)); c.dolgu(dort(0, -58, 34, 40, 0), serit)
    for k in (-1, 1): c.sekil(blob([(0, -82), (k * 34, -132), (k * 76, -118), (k * 62, -84)]), serit, ink=6, golge=_g(serit, -5, -6))
    c.sekil(elips(0, -86, 17, 15), serit, ink=5); parlak(c, [(-80, -20), (-82, 30)]); c.cik()
def anahtar(c, x, y, o=1, a=0, renk="#F2B63C"):
    _bas(c, "anahtar", x, y, o, a, 50, 50); c.sekil([uzuv([(-30, 0), (112, 0)], [11, 11]), dort(74, 22, 18, 36, 4), dort(104, 20, 18, 30, 4)], renk, golge=_g(renk, -3, -5)); c.sekil(elips(-66, 0, 48, 46), renk, golge=_g(renk, -9, -9)); c.sekil(elips(-70, 0, 20, 19), koyu(renk, .55), ink=5); parlak(c, [(-96, -22), (-74, -36)], 8); c.cik()
def fener(c, x, y, o=1, a=0, renk="#3F8F8A", yanik=1.):
    _bas(c, "fener", x, y, o, a, 130, 110); c.dolgu(elips(0, 10, 260, 260), ("r", 0, 10, 260, "#FFD98099", "#FFD98000"), yanik); c.cizgi([(-46, -84), (-40, -140), (40, -140), (46, -84)], 14, MUR); c.cizgi([(-46, -84), (-40, -140), (40, -140), (46, -84)], 6, acik(renk))
    c.sekil(blob([(-52, -62), (52, -62), (66, 10), (50, 78), (-50, 78), (-66, 10)]), ("r", 0, 14, 90, "#FFF6C9", "#FFC65A") if yanik > .3 else "#CFE0E4", ink=6); c.sekil(blob([(0, 54), (-20, 24), (0, -26), (20, 24)]), "#FF8A3C", ink=4) if yanik > .3 else None
    c.sekil(dort(0, -72, 124, 30, 8), renk, golge=_g(renk, -4, -7)); c.sekil(dort(0, 92, 136, 34, 8), renk, golge=_g(renk, -4, -7)); [c.cizgi([(k * 40, -56), (k * 48, 10), (k * 40, 76)], 7, koyu(renk)) for k in (-1, 1)]; parlak(c, [(-30, -38), (-36, 6)]); c.cik()
def saat(c, x, y, o=1, a=0, renk="#E8694F", sa=4, dk=0, cal=0.):
    """Çalar saat. sa, dk: gösterdiği saat. cal: 0-1 titreme (çalarken 1)."""
    a += 7 * cal * math.sin(x * .1 + cal * 40 + dk); _bas(c, "saat", x, y, o, a, 130, 110); [c.sekil(uzuv([(k * 50, 70), (k * 72, 108)], [13, 11]), koyu(renk), ink=6) for k in (-1, 1)]
    for k in (-1, 1): c.sekil(np.array([don(q, k * 32) for q in blob([(-40, 0), (-30, -34), (0, -46), (30, -34), (40, 0)])]) + [k * 56, -88], "#F2C14E", golge=(-6, -7, "#C98F2A", .85, .8))
    c.sekil(elips(0, 0, 104, 102), renk, golge=_g(renk)); c.sekil(elips(0, 0, 78, 76), "#FFF9EA", ink=6, golge=(9, 9, "#E8D9BE", .9, .8)); [c.dolgu(elips(62 * math.sin(k * math.pi / 6), -62 * math.cos(k * math.pi / 6), 5 if k % 3 else 8), MUR) for k in range(12)]
    for b, u, w in (((sa % 12 + dk / 60) * 30, 36, 13), (dk * 6, 54, 9)): c.cizgi([(0, 0), (u * math.sin(math.radians(b)), -u * math.cos(math.radians(b)))], w, MUR)
    c.dolgu(elips(0, 0, 9), renk); parlak(c, [(-88, -24), (-70, -58)]); c.cik()
def top(c, x, y, o=1, a=0, renk="#4FB0C6", renk2="#FFE3A0"):
    _bas(c, "top", x, y, o, a); c.sekil(elips(0, 0, 96, 96), renk, golge=_g(renk, -18, -18), ic=lambda: [c.dolgu(blob([(0, -110), (k * 74, -40), (k * 82, 50), (0, 110), (k * 34, 40), (k * 32, -40)]), renk2) for k in (-1, 1)]); c.dolgu(elips(-34, -46, 20, 12, -35), "#FFFFFF", .8); c.cik()
def ekmek(c, x, y, o=1, a=0, renk="#D9924E", buhar=None):
    _bas(c, "ekmek", x, y, o, a, 74, 66); c.sekil(blob([(-150, 20), (-122, -40), (-40, -66), (50, -66), (126, -38), (150, 20), (110, 58), (0, 64), (-110, 58)]), renk, golge=(-10, -20, koyu(renk, .3), .9, .9))
    for k in (-1, 0, 1): c.sekil(blob([(k * 70 - 26, 10), (k * 70 - 8, -44), (k * 70 + 22, -48), (k * 70 + 4, 8)]), "#F6D49A", ink=4, golge=(5, 5, "#E2AE68", .8, .7))
    parlak(c, [(-120, -14), (-96, -36)]); [c.cizgi([(k * 50, -84), (k * 50 + 14 * math.sin(buhar * 3 + k), -124), (k * 50 - 12 * math.sin(buhar * 3 + k), -168)], 12, "#FFFFFF", .5, incel=.45) for k in (-1, 0, 1)] if buhar is not None else None; c.cik()
def canta(c, x, y, o=1, a=0, renk="#8A5A3C"):
    _bas(c, "canta", x, y, o, a, 120, 96); [c.cizgi([(-46, -58), (-40, -116), (40, -116), (46, -58)], w, r) for w, r in ((26, MUR), (14, koyu(renk)))]; c.sekil(blob([(-112, -50), (112, -50), (128, 70), (100, 90), (-100, 90), (-128, 70)]), renk, golge=_g(renk)); c.sekil(blob([(-112, -56), (112, -56), (96, 16), (0, 34), (-96, 16)]), acik(renk, .14), golge=_g(renk, -6, -10)); c.sekil(dort(0, 26, 36, 32, 6), "#F2C14E", ink=5); parlak(c, [(-88, -32), (-50, -36)]); c.cik()
def kalp(c, x, y, o=1, a=0, renk="#E9546B"): _bas(c, "kalp", x, y, o, a); c.sekil(blob([(0, 92), (-92, 0), (-86, -66), (-36, -84), (0, -42), (36, -84), (86, -66), (92, 0)]), renk, golge=_g(renk)); parlak(c, [(-66, -22), (-60, -50), (-38, -62)]); c.cik()
ESYALAR = dict(kupa=kupa, mektup=mektup, kitap=kitap, paket=paket, anahtar=anahtar, fener=fener, saat=saat, top=top, ekmek=ekmek, canta=canta, kalp=kalp)
