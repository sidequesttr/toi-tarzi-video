"""firinci-gece: her çekim bir işlev."""
from planlar import *
from taslak import listeden

USTA = Kisi("usta", yas="yasli", sac="kel", sac_renk="#D8D3E6", sapka="bere", sapka_renk="#FFF3DC", biyik="#8A5A3C", kiyafet="gomlek", renk="#4F7FB8", onluk="#FFF3DC", alt="#3E4A78")
CAN = Kisi("can", yas="cocuk", sac="kivircik", sac_renk="#5A2F3E", kiyafet="kazak", renk="#5FA86B", desen="cizgili", desen_renk="#F4E3B0", alt="#54466E")
OTURAN = set()
COKLU = {"ekmek"}   # son çekimde bilerek iki ekmek var

def s_c01(t, T):  # usta fırının önünde, ekmek elinde
    def ciz(c, K, t, T): USTA.ayakta(c, K, .55, 1.5, yaw=-.35, bak=(-.5, .5), nefes=nef(t), kirp=goz_kirp(t, .8), sol=(-96, 168), sag=(96, 168), sol_poz="kavra", sag_poz="kavra", onde=lambda: ekmek(c, 0, 150, .86, buhar=t))
    return genis(t, T, "genis", ciz, on=lambda f, t: on_bitki(f, -1))
def s_c02(t, T):  # bakış ekmekten bize kayar, kaş kalkar
    return yuz(t, T, USTA, "firin", x=.46, y=.32, o=1.76, a=-4, yaw=git(t, .1, -.15, .4, .8), bak=(git(t, -.1, -.3, .4, .7), git(t, .7, 0, .4, .7)), kasR=git(t, 0, 1, .8, 1.1), agiz="gul", kirp=goz_kirp(t, .45), sol=(-94, 146), sag=(94, 146), sol_poz="tut", sag_poz="tut", onde=lambda c: ekmek(c, 0, 130, .72, buhar=t))
def s_c03(t, T):
    x = git(t, 480, 620, 0, .5) + git(t, 0, -90, 1.0, 1.7)
    return el_plani(t, T, USTA, "el", poz="kavra", x=x, y=560, o=4.6, a=8, esya=lambda c, u: ekmek(c, x + 420, 640, 2.3, buhar=t))
def s_c04(t, T):
    y = git(t, .78, .52, .1, .6)
    return yuz(t, T, CAN, "yuz", x=.52, y=y, o=3.1, a=5, yaw=git(t, -.4, .45, 1.1, 1.6), bak=(git(t, -.7, .8, .9, 1.3), -.05), kas=.5, agiz="kucuk", kirp=goz_kirp(t, 1.0, 2.2), on=lambda f, t: on_kenar(f, "#C98A52", 800, 0))
def s_c05(t, T):
    cal = max(titrek(t, k) for k in (1.0, 1.4, 1.8))
    return esya(t, T, "el", lambda c, t, T: saat(c, 960, 530, 3.0, cal=cal, sa=4), on=lambda f, t: on_kenar(f, '#A96A40', 890, 0))
def titrek(t, t0): return max(0, 1 - abs(t - t0 - .1) / .15)
def s_c06(t, T):  # usta kapıya yürür
    X = git(t, .3, -1.3, 0, T)
    def ciz(c, K, t, T): USTA.ayakta(c, K, X, 1.7, faz=t * 9, yon=-1, yaw=-.6, bak=(-.7, .1), sol=(-112, 166), sag=(74, 168), sol_poz="kavra", sag_poz="kavra", onde=lambda: ekmek(c, -20, 150, .82, buhar=t))
    return genis(t, T, "genis2", ciz, z=(1.05, 1.05))
def s_c07(t, T):
    s = 1 - ara(t, 1.1, 1.25); x = git(t, 300, 640, .1, .8)
    return el_plani(t, T, USTA, "kapi", poz="cimdik", x=x, y=600, o=4.2, a=-6, esya=lambda c, u: fener(c, 1090, 640, 2.6, yanik=s), on=lambda f, t: on_kenar(f, '#A96A40', 905, 0)) * (1 - .45 * (1 - s))
def s_c08(t, T):
    a = git(t, 0, 1, .25, .5)
    return yuz(t, T, CAN, "kapi", x=.5, y=.5, o=3.3, a=-5, yaw=-.2, bak=(-.2, git(t, 0, .7, .1, .4)), ayik=a, kapak=.32 - .3 * a, kas=a, agiz="o", ac=.5 * a, kirp=goz_kirp(t, .18))
def s_c09(t, T):
    def ciz(c, K, t, T): CAN.ayakta(c, K, .02, 2.2, yer=.1, yaw=.25, pitch=.45, bak=(.45, .8), kas=1, kapak=.1, ayik=.8, agiz="o", ac=.35, sag=(132, 148), sag_poz="acik", nefes=nef(t), kirp=goz_kirp(t, 1.2))
    return genis(t, T, "esik", ciz, z=(1.0, 1.1), y=-20)
def tepsi(c, x, y, o=1, a=0, renk="#8FA3B8"):
    not_("nesne", c, x, y, ad="tepsi", o=o, ust=70, alt=60); c.it(x, y, o, a)
    c.dolgu(elips(0, 74, 330, 26), "#3A1A28", .3); [c.cizgi([(k * 300, -14), (k * 356, -6), (k * 352, 26), (k * 292, 30)], w, r) for k in (-1, 1) for w, r in ((24, MUR), (12, acik(renk)))]
    c.sekil(blob([(-310, -34), (0, -44), (310, -34), (286, 56), (0, 66), (-286, 56)]), renk, golge=(-14, -12, koyu(renk), .85, .8)); c.sekil(blob([(-270, -22), (0, -30), (270, -22), (252, 28), (0, 38), (-252, 28)]), koyu(renk, .3), ink=5); parlak(c, [(-262, 48), (-120, 57)]); c.cik()
def s_c10(t, T):
    def ciz(c, t, T): tepsi(c, 960, 700, 2.1); ekmek(c, 690, 600, 1.65, -3, buhar=t); ekmek(c, 1230, git(t, -200, 600, .5, .85), 1.65, 3, buhar=t + 1)
    return esya(t, T, "tezgah", ciz, on=lambda f, t: on_bitki(f, -1))

OLC = {"yuz": ["c04@2", "c08@1"], "el": ["c03@1"], "genis": ["c01@1", "c09@1"]}
CEKIM = listeden(globals())   # SON SATIR OLARAK KALSIN
