"""Oturma odası, sonbahar akşamüstü: berjer, yuvarlak halı, kitaplık, gramofon, oyuncaklar. Karakter yok."""
from set3d import *
duvar = mal("duvar", "#CFE0C8", "#B4CFB0", 5, "benek"); beyaz = mal("beyaz", "#FFF6E6", "#F4E4CC", 5); par = mal("par", "#D79C66", "#BE7F4B", 1.6, "dalga", esnet=(1, 5, 5), puruz=.35); koyuah = mal("koyuah", "#A4683E", "#86502F", 2.2, "dalga", esnet=(1, 6, 6)); ahsap = mal("ahsap", "#C98A52", "#A96A40", 2.2, "dalga", esnet=(1, 6, 6)); acik = mal("acik", "#F0CE9E", "#E3B984", 1.6, "dalga", esnet=(1, 4, 4))
krem = mal("krem", "#FFF1D8", "#F6DDB6", 5); hardal = mal("hardal", "#F3BE57", "#E5A63E", 5); mercan = mal("mercan", "#EE8069", "#DE6953", 4); turkuaz = mal("turkuaz", "#5FB3AE", "#4C9C98", 4); mavi = mal("mavi", "#6C9FD0", "#5789BB", 4); lila = mal("lila", "#A98AD6", "#9576C6", 4); yesil = mal("yesil", "#8CC46E", "#67A858", 6); koyu = mal("koyu", "#5E9E68", "#478658", 6); metal = mal("metal", "#F0C468", "#D29B3C", 6, puruz=.25); perdem = mal("perdem", "#F0A85A", "#E2924A", 6); kadife = mal("kadife", "#4F9A94", "#3F8580", 7); hali1 = mal("h1", "#F6D9A6", "#EBC587", 40); hali2 = mal("h2", "#E5765E", "#D5634D", 40); hali3 = mal("h3", "#4FA39E", "#418F8B", 40); hali4 = mal("h4", "#F2B94F", "#E2A33A", 40)
DY = 3.2
kutu(0, .6, -.05, 8, 6.4, .1, koyuah, 0)
for i in range(30):
    for j in range(5): kutu(-3.8 + i * .26, -1.9 + j * 1.3 + (i % 2) * .65, -.006, .252, 1.29, .02, par, .004)
kutu(-2.95, DY, 1.4, 1.9, .1, 2.8, duvar, 0); kutu(1.95, DY, 1.4, 3.9, .1, 2.8, duvar, 0); kutu(-1.0, DY, .4, 2.0, .1, .8, duvar, 0); kutu(-1.0, DY, 2.6, 2.0, .1, .5, duvar, 0)
kutu(-3.8, .5, 1.4, .1, 5.6, 2.8, duvar, 0); kutu(3.8, .5, 1.4, .1, 5.6, 2.8, duvar, 0); kutu(0, .5, 2.85, 7.8, 5.6, .1, krem, 0)
kutu(0, DY - .07, .09, 7.6, .06, .18, beyaz); kutu(0, DY - .07, 2.62, 7.6, .06, .06, beyaz)
for s in (-1, 1): kutu(s * 3.72, .5, .09, .06, 5.4, .18, beyaz)
# büyük pencere: sonbahar
for x in (-2.0, -1.33, -.67, 0): kutu(x, DY - .02, 1.57, .06, .14, 1.6, beyaz)
for z in (.8, 1.9, 2.36): kutu(-1.0, DY - .02, z, 2.06, .14, .06, beyaz)
kutu(-1.0, DY - .2, .78, 2.3, .42, .06, ahsap)
perde(-2.6, -1.95, DY - .24, .04, 2.6, perdem); perde(-.05, .6, DY - .24, .04, 2.6, perdem); silindir(-1.0, DY - .24, 2.62, .022, 3.5, koyuah).rotation_euler = (0, math.pi / 2, 0)
kutu(-1.5, 16, 4, 30, .1, 14, mal("gok", "#FBE3B8", "#CFE8EE", .22, isi=1.0), 0); kutu(-1.5, 9.5, -.6, 30, 12, .1, mal("cim", "#D7D68A", "#C3C574", 2, isi=.2), 0)
agac = [mal("a%d" % i, h, h2, 5, isi=.35) for i, (h, h2) in enumerate((("#F5A24A", "#E88935"), ("#F6C552", "#ECB03C"), ("#E8714F", "#D85F40"), ("#C9CF73", "#B4BC5C")))]
for x, r in ((-7, 3.0), (-1.5, 2.6), (4, 3.2)): kure(x, 13.5, -1.1, r, mal("tepe%d" % x, "#C9D79A", "#DDBE7A", 1.5, isi=.35), (1.7, .5, 1))
for i in range(13):
    x = -6.6 + i * .85 + random.uniform(-.2, .2); y = random.uniform(6.4, 9); r = random.uniform(.45, .7); silindir(x, y, .3, .07, 1.3, koyuah); m = agac[i % 4]; kure(x, y, 1.25, r, m, (1, 1, 1.1)); kure(x + r * .5, y - .1, 1.0, r * .6, m); kure(x - r * .5, y - .1, 1.05, r * .6, m)
for i in range(14): kure(-1.9 + i * .14, 4.6 + (i % 3) * .2, random.uniform(.9, 2.2), .035, agac[i % 3], (1, .3, 1.4)).rotation_euler = (i, i * 2, 0)   # uçan yapraklar
# pencere önü: kaktüs, radyo
bitki(-1.75, DY - .25, .8, 12, .1, [yesil, koyu], mercan, .14); kutu(-.95, DY - .22, .95, .42, .18, .26, ahsap, .05); silindir(-1.05, DY - .32, .95, .08, .02, krem).rotation_euler = (math.pi / 2, 0, 0); [silindir(-.84, DY - .32, .9 + .1 * k, .025, .02, metal).rotation_euler.__setitem__(0, math.pi / 2) for k in range(2)]; tup([(-.8, DY - .22, 1.08), (-.6, DY - .22, 1.36)], .006, metal)
for k in range(3): silindir(-.35 + .1 * k, DY - .24, .88, .035, .14 + .05 * (k % 2), [turkuaz, hardal, lila][k])
# kitaplık (sağ arka)
def raf(x0, w, h, y=DY - .22):
    kutu(x0, y + .14, h / 2, w, .04, h, koyuah, 0); [kutu(x0 + s * w / 2, y, h / 2, .05, .34, h, ahsap) for s in (-1, 1)]; n = int(h / .42); random.seed(int(x0 * 10))
    for k in range(n + 1): kutu(x0, y, .04 + k * (h - .06) / n, w, .34, .04, ahsap)
    for k in range(n):
        x = x0 - w / 2 + .06; z = .06 + k * (h - .06) / n
        while x < x0 + w / 2 - .12:
            if random.random() < .16: kure(x + .08, y - .06, z + .085, .08, random.choice([mercan, hardal, turkuaz])); x += .19; continue
            g = random.uniform(.035, .065); b = random.uniform(.2, .3); o = kutu(x + g / 2, y - .04, z + b / 2, g, .2, b, random.choice([mercan, hardal, turkuaz, krem, mavi, lila, yesil, kadife]), .006); o.rotation_euler = (0, .14 if random.random() < .15 else 0, 0); x += g + .006
raf(2.05, 1.7, 2.3); random.seed(5)
bitki(1.5, DY - .22, 2.32, 14, .11, [yesil, koyu], krem, .15); kutu(2.35, DY - .22, 2.42, .34, .22, .2, mercan, .03); kutu(2.3, DY - .22, 2.57, .28, .2, .1, hardal, .03)
# resimler, duvar saati (guguk)
for x, z, w, h, m, c1 in ((-3.0, 1.95, .5, .62, hardal, ("#F7D9A0", "#E99A72")), (-3.38, 1.45, .3, .36, koyuah, ("#B8D9D0", "#F2E2B4")), (.9, 2.0, .34, .44, koyuah, ("#F4C7B0", "#E48E78"))): cerceve(x, DY - .07, z, w, h, m, mal("r%f" % x, *c1, 3))
kutu(.9, DY - .12, 1.42, .3, .14, .34, koyuah, .02); o = kutu(.9, DY - .13, 1.64, .36, .18, .05, mercan, .01); silindir(.9, DY - .2, 1.42, .1, .02, krem).rotation_euler = (math.pi / 2, 0, 0); silindir(.9, DY - .14, 1.1, .006, .34, metal); silindir(.9, DY - .16, .94, .05, .015, metal).rotation_euler = (math.pi / 2, 0, 0)
# şömine/soba yerine alçak dolap + gramofon (sol arka)
kutu(-3.05, DY - .35, .36, 1.1, .5, .72, acik, .03); [kutu(-3.31 + k * .52, DY - .61, .38, .48, .02, .56, beyaz, .02) for k in range(2)]; [kure(-3.13 + k * .16, DY - .63, .4, .022, metal) for k in range(2)]
kutu(-3.15, DY - .36, .8, .4, .36, .14, koyuah, .02); silindir(-3.15, DY - .36, .885, .16, .02, mal("plak", "#3A2F4C", puruz=.3)); silindir(-3.15, DY - .36, .897, .05, .01, mercan); tup([(-3.32, DY - .3, .86), (-3.36, DY - .3, 1.05), (-3.2, DY - .34, 1.12), (-3.08, DY - .42, 1.14)], .018, metal); o = silindir(-3.0, DY - .5, 1.2, .03, .34, metal, .23); o.rotation_euler = (1.0, .5, 0)
# berjer + ayaklık + lambader + sehpa
AX, AY = .95, 1.55
kutu(AX, AY, .33, .86, .78, .24, hardal, .09); kutu(AX, AY + .02, .47, .66, .7, .14, hali4, .06); o = kutu(AX, AY + .36, .86, .88, .2, 1.0, hardal, .1); o.rotation_euler = (-.12, 0, 0); [kutu(AX + s * .46, AY - .02, .5, .18, .78, .42, hardal, .085) for s in (-1, 1)]; [kutu(AX + s * .43, AY + .28, .92, .14, .32, .55, hardal, .07) for s in (-1, 1)]
[silindir(AX + sx * .36, AY + sy * .32, .1, .03, .22, koyuah, .04) for sx in (-1, 1) for sy in (-1, 1)]
[kure(AX + x, AY + .25, z, .016, koyuah) for x, z in ((-.2, 1.1), (0, 1.1), (.2, 1.1), (-.1, .95), (.1, .95))]
SX, SY, SZ = 1.85, 1.35, .62
silindir(SX, SY, SZ - .02, .31, .04, ahsap); silindir(SX, SY, .3, .035, .56, koyuah, .05); silindir(SX, SY, .03, .19, .05, koyuah, .15); silindir(SX, SY, SZ + .003, .25, .006, krem); halkaT(SX, SY, SZ + .004, .25, .008, beyaz); [kure(SX + .262 * math.cos(b * .349), SY + .262 * math.sin(b * .349), SZ + .003, .02, beyaz, (1, 1, .3)) for b in range(18)]
silindir(2.55, 2.45, .02, .17, .04, metal); silindir(2.55, 2.45, .85, .016, 1.7, metal); silindir(2.55, 2.45, 1.75, .26, .3, krem, .15); kure(2.55, 2.45, 1.68, .07, mal("ampul", "#FFE2A0", isi=9))
# halı
for r, z, m in ((1.55, .004, hali3), (1.42, .009, hali1), (1.2, .014, hali2), (1.08, .019, hali1), (.8, .024, hali4), (.66, .029, hali1), (.36, .034, hali3), (.25, .039, hali1)): silindir(-.45, .7, z, r, .012, m)
for r in range(16): halkaT(-.45, .7, .02 + max(0, (15 - r)) * .0016, .1 + r * .094, .009, [hali1, krem][r % 2])
for i in range(60): b = i * math.pi / 30; kutu(-.45 + 1.6 * math.cos(b), .7 + 1.6 * math.sin(b), .006, .09, .022, .008, krem, 0).rotation_euler = (0, 0, b)
# oyuncaklar
for x, y, z, m, a_ in ((-1.62, 1.35, .08, mercan, .3), (-1.42, 1.42, .08, turkuaz, -.2), (-1.53, 1.38, .235, hardal, .5), (.45, .25, .08, mavi, .4)): o = kutu(x, y, z, .15, .15, .15, m, .02); o.rotation_euler = (0, 0, a_); kutu(x, y, z, .152, .10, .10, krem, .01).rotation_euler = (0, 0, a_)
for k in range(5): halkaT(-1.95, .75, .05 + k * .062, .14 - k * .02, .035, [mercan, hardal, yesil, mavi, lila][k])
kure(-1.95, .75, .37, .045, mercan)
for k in range(3): kutu(-2.75 + k * .34, 1.75 - k * .05, .14, .28, .16, .13, [mercan, turkuaz, hardal][k], .02); [silindir(-2.75 + k * .34 + s * .08, 1.66 - k * .05, .06, .05, .03, koyuah).rotation_euler.__setitem__(0, math.pi / 2) for s in (-1, 1)]
silindir(-2.83, 1.75, .26, .035, .12, koyuah); kure(-2.55, .55, .16, .16, mercan); halkaT(-2.55, .55, .16, .158, .012, krem, (.5, .3, 0))
for k in range(9): halkaT(3.05, 1.7, .05 + k * .04, .24, .025, acik)
for i, m in enumerate((mercan, krem, turkuaz, lila)): kure(3.05 + .11 * math.cos(i * 1.6), 1.7 + .11 * math.sin(i * 1.6), .46, .12, m)
bitki(3.35, 2.55, 0, 22, .24, [koyu, yesil], turkuaz, .4, (.5, .3, 1.7))
silindir(-.6, 1.6, 2.66, .02, .3, metal); silindir(-.6, 1.6, 2.45, .38, .24, krem, .2); kure(-.6, 1.6, 2.38, .1, mal("ampul2", "#FFE9B8", isi=3.0))
KISI = [vekil(AX, AY - .1, .85, .25, .2, .4), vekil(AX, AY - .1, 1.35, .22, .2, .22), vekil(-.75, .45, .33, .22, .19, .22), vekil(-.75, .45, .64, .22, .2, .22)]
isik("SUN", (-4.4, 9.0, 4.6), 6.5, "#FFD9A0", (-.3, .8, 0)); isik("AREA", (.3, -2.1, 2.5), 125, "#FFF1E0", (.2, 2.4, .8), 3.4); isik("AREA", (-1.0, 2.9, 1.7), 45, "#FFE9CC", (-.4, 0, .6), 1.6); isik("AREA", (2.5, 2.2, 1.5), 14, "#FFD48A", (2.2, 1.6, .4), .3); pencere_isigi((-2.8, -1.9, 2.3), (1.6, 3.2, 1.55), 700); dunya("#F3EBDD", .42)
def don(t):
    e = t * t * (3 - 2 * t) * .7 + t * .3; b = math.radians(-24 + 46 * e); r = 3.1 - .35 * e; hx, hy, hz = .28, 1.0, .82; return ((hx + r * math.sin(b), hy - r * math.cos(b), 1.0 - .28 * math.sin(e * math.pi)), (hx, hy, hz), 27, r, 1.1)
bitir(dict(genis=((-.3, -2.5, .72), (.12, 2, .95), 27, 3.2, 1.2), dede=((.25, .15, 1.05), (1.75, 3.2, 1.45), 32, .6, 1.0), bebek=((.1, -.4, .6), (-1.9, 3, .75), 32, .5, .9), ucus=((-.95, -.85, .62), (-.62, 3.2, 1.32), 27, 3.9, 1.3), yakala=((-.35, -1.25, 2.15), (-.62, .62, .22), 34, 2.55, 1.6), cay=((2.2, .55, .82), (1.17, 1.80, 1.04), 27, 1.55, 1.3), masa=((SX, SY, 1.62), (SX, SY + .0005, 0), 38, .985, 2.0)), (), ("genis",), KISI, dict(donus=(69, don)))
