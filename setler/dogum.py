"""Doğum odası: sepet beşik, anne yatağı, balonlar, çiçekler. Karakter yok."""
from set3d import *
duvar = mal("duvar", "#FBEBDD", "#F3C9B8", 6, "benek"); alt = mal("alt", "#A9D6CB", "#98C8BD", 3); beyaz = mal("beyaz", "#FFF8EC", "#F4E6D2", 5); par = mal("par", "#E8BF8D", "#D8A673", 1.6, "dalga", esnet=(1, 5, 5), puruz=.35); ahsap = mal("ahsap", "#C98A52", "#A96A40", 2.2, "dalga", esnet=(1, 6, 6)); acik = mal("acik", "#F0CE9E", "#E3B984", 1.6, "dalga", esnet=(1, 4, 4))
krem = mal("krem", "#FFF1D8", "#F6DDB6", 5); mint = mal("mint", "#8CC9BC", "#79B8AB", 4); pembe = mal("pembe", "#F7A8B4", "#EE93A3", 4); mavi = mal("mavi", "#7FB2DE", "#6A9ECC", 4); hardal = mal("hardal", "#F5C566", "#E9AE4C", 5); mercan = mal("mercan", "#F2937E", "#E57D68", 4); lila = mal("lila", "#B79BE0", "#A486D2", 4); yesil = mal("yesil", "#9BD27C", "#74B765", 6); koyu = mal("koyu", "#6FB377", "#54996A", 6); metal = mal("metal", "#D3D8E0", "#B7BECB", 6, puruz=.25); tul = mal("tul", "#FFF6E3", "#FCE7C2", 6); hasir = mal("hasir", "#E2AE6E", "#B97C43", 16, "dalga", esnet=(1, 1, 3)); cizgi = mal("cizgi", "#FFF6E8", "#F6B7A6", 5, "dalga", esnet=(1, .01, .01)); ekran = mal("ekran", "#2F4A63", "#3B5B78", 2, puruz=.2)
DY = 3.0
kutu(0, .6, -.05, 7, 6, .1, ahsap, 0)
for i in range(26):
    for j in range(5): kutu(-3.25 + i * .26, -1.9 + j * 1.3 + (i % 2) * .65, -.006, .252, 1.29, .02, par, .004)
# duvar: üstü benekli, altı nane lambri; pencere x -2.05..-.45 z .95..2.2
kutu(-2.7, DY, 1.4, 1.3, .1, 2.8, duvar, 0); kutu(1.45, DY, 1.4, 3.8, .1, 2.8, duvar, 0); kutu(-1.25, DY, .475, 1.6, .1, .95, duvar, 0); kutu(-1.25, DY, 2.5, 1.6, .1, .6, duvar, 0)
kutu(-3.3, .5, 1.4, .1, 5.2, 2.8, duvar, 0); kutu(3.3, .5, 1.4, .1, 5.2, 2.8, duvar, 0); kutu(0, .5, 2.85, 6.8, 5.4, .1, krem, 0)
for i in range(22): kutu(-3.15 + i * .3, DY - .06, .45, .285, .04, .88, alt, .015)
kutu(0, DY - .08, .92, 6.6, .07, .05, beyaz); kutu(0, DY - .07, .07, 6.6, .06, .14, beyaz)
for s in (-1, 1):
    kutu(s * 3.23, .5, .45, .04, 5, .88, alt); kutu(s * 3.21, .5, .92, .07, 5, .05, beyaz)
for x in (-2.05, -1.25, -.45): kutu(x, DY - .02, 1.57, .07, .14, 1.28, beyaz)
for z in (.95, 1.8, 2.2): kutu(-1.25, DY - .02, z, 1.67, .14, .06, beyaz)
kutu(-1.25, DY - .14, .93, 1.9, .32, .05, beyaz)
perde(-2.6, -2.0, DY - .2, .3, 2.45, tul); perde(-.5, .1, DY - .2, .3, 2.45, tul); silindir(-1.25, DY - .2, 2.47, .02, 2.9, ahsap).rotation_euler = (0, math.pi / 2, 0)
for x in (-2.7, .2): kure(x, DY - .2, 2.47, .045, ahsap)
# dışarı: sabah, şehir çatıları
kutu(-1.5, 14, 4, 26, .1, 14, mal("gok", "#BFE3F5", "#FDE9D2", .28, isi=1.0), 0)
ev = [mal('ev%d' % i, h, h2, 2, isi=.38) for i, (h, h2) in enumerate((('#FBE6C6', '#F3D6AC'), ('#F6B7A3', '#EFA28C'), ('#F8D691', '#F0C678'), ('#B5DCD0', '#A2CEC1'), ('#F5BFCB', '#ECAAB8')))]; cati = [mal('cati%d' % i, h, h2, 3, 'dalga', isi=.3) for i, (h, h2) in enumerate((('#E08A6E', '#CF7458'), ('#C98F68', '#B67A54')))]
for i in range(9): x = -6.6 + i * 1.25; h = 1.2 + (i * 7 % 5) * .35; kutu(x, 9, h / 2 - .4, 1.05, .8, h, ev[i % 5], .02); o = silindir(x, 9, h - .4 + .22, .86, .5, cati[i % 2], .02); o.scale = (1, .8, 1); [kutu(x + s * .25, 8.58, h * .5 - .1, .2, .05, .28, mavi, .01) for s in (-1, 1)]
for i in range(9): kure(-5 + i * .95, 6.5 + (i % 3) * .5, .1, .55, [yesil, koyu, yesil][i % 3], (1, 1, 1.2))
# pencere önü: çiçekler
for x, m in ((-1.75, pembe), (-.85, hardal)):
    silindir(x, DY - .2, 1.04, .06, .18, [mavi, krem][m is hardal], .085)
    for k in range(5): b = -1 + k * .5; tup([(x, DY - .2, 1.1), (x + .05 * b, DY - .2, 1.25), (x + .12 * b, DY - .22, 1.33 + .05 * (k % 2))], .006, koyu); cicek(x + .12 * b, DY - .24, 1.35 + .05 * (k % 2), .045, m, hardal if m is pembe else mercan)
for i in range(7): kutu(-1.75 + i * .16, DY - .13, .5, .12, .1, .6, beyaz, .04)   # radyatör
# saat, resimler
silindir(.62, DY - .07, 2.12, .19, .05, ahsap).rotation_euler = (math.pi / 2, 0, 0); silindir(.62, DY - .1, 2.12, .16, .03, beyaz).rotation_euler = (math.pi / 2, 0, 0); ib = mal("ibre", "#4A3B52"); kutu(.62, DY - .125, 2.165, .014, .01, .1, ib, 0); kutu(.66, DY - .125, 2.12, .09, .01, .014, ib, 0)
for i in range(12): b = i * math.pi / 6; kutu(.62 + .135 * math.sin(b), DY - .12, 2.12 + .135 * math.cos(b), .012, .01, .012, ib, 0)
cerceve(1.35, DY - .07, 1.95, .5, .4, ahsap, mal("r1", "#F9D9A8", "#F2A58E", 2.5)); cerceve(2.75, DY - .07, 2.05, .42, .52, hardal, mal("r2", "#B6DCCB", "#F7E3B5", 3))
# anne yatağı: baş ucu sağda
kutu(1.95, 2.25, .34, 2.1, .95, .1, metal, .03); kutu(1.95, 2.25, .49, 2.05, .92, .2, beyaz, .07); o = kutu(2.72, 2.25, .86, .13, .84, .66, beyaz, .06); o.rotation_euler = (0, .38, 0); kutu(3.02, 2.25, .78, .07, 1.0, .85, acik, .05)
for dy in (-.18, .2): o = kure(2.62, 2.25 + dy, 1.0, .25, krem, (.45, 1, 1)); o.rotation_euler = (0, .38, 0)
for x in (1.0, 2.85): [kure(x, 1.85 + s * .8, .08, .08, mavi) for s in (0, 1)]; silindir(x, 1.85, .2, .025, .25, metal)
ARKA = set(bpy.data.objects)
kutu(1.52, 2.25, .66, 1.18, .99, .2, cizgi, .08); kutu(1.55, 1.74, .52, 1.12, .05, .34, cizgi, .02); kutu(.9, 2.25, .62, .07, 1.0, .72, acik, .05); o = kure(1.45, 2.05, .74, .3, cizgi, (1.6, .8, .42)); kutu(2.3, 1.73, .66, .5, .03, .035, metal, .01); kutu(2.3, 1.73, .53, .5, .03, .035, metal, .01)
BX, BY = -.35, 1.15   # hasır sepet beşik
for r in range(7): o = halkaT(BX, BY, .64 + r * .042, .30 + r * .009, .027, hasir); o.scale = (1.35, .8, 1)
kutu(BX, BY, .63, .66, .38, .03, hasir, .01); o = halkaT(BX, BY, .935, .372, .035, krem); o.scale = (1.35, .8, 1)
for s in (-1, 1):
    tup([(BX + s * .34, BY - .2, .02), (BX + s * .28, BY - .16, .35), (BX - s * .30, BY - .2, .64)], .02, acik); tup([(BX + s * .34, BY + .2, .02), (BX + s * .28, BY + .16, .35), (BX - s * .30, BY + .2, .64)], .02, acik)
for k in range(9): b = -math.pi * k / 8; x, y = BX + .50 * math.cos(b), BY + .30 * math.sin(b); kure(x, y - .01, .86, .045, [krem, pembe, mint][k % 3], (1, .5, 1.1))
ONDE = set(bpy.data.objects) - ARKA
# başucu: çekmece, çiçek, sürahi, monitör, serum
kutu(.55, 2.62, .36, .5, .45, .72, acik, .03); [kutu(.55, 2.385, .22 + .3 * k, .42, .02, .24, beyaz, .02) for k in range(2)]; [kure(.55, 2.36, .22 + .3 * k, .022, ahsap) for k in range(2)]
silindir(.45, 2.6, .85, .07, .26, lila, .05)
for k in range(8): b = k * .8; tup([(.45, 2.6, .95), (.45 + .08 * math.cos(b), 2.6 + .05 * math.sin(b), 1.15), (.45 + .17 * math.cos(b), 2.6 + .08 * math.sin(b), 1.24 + .06 * (k % 3))], .007, koyu); cicek(.45 + .17 * math.cos(b), 2.56 + .08 * math.sin(b), 1.25 + .06 * (k % 3), .06, [mercan, krem, pembe][k % 3], hardal)
silindir(.7, 2.55, .79, .045, .13, mavi, .05); silindir(2.95, 2.8, 1.05, .015, 2.1, metal); tup([(2.95, 2.8, 2.08), (2.8, 2.78, 2.12), (2.74, 2.76, 2.02)], .012, metal); kure(2.74, 2.76, 1.86, .1, mavi, (.7, .4, 1.25)); tup([(2.74, 2.76, 1.75), (2.8, 2.6, 1.3), (2.6, 2.4, 1.05)], .006, beyaz)
kutu(2.1, DY - .2, 1.5, .5, .1, .36, beyaz, .04); kutu(2.1, DY - .255, 1.52, .42, .02, .26, ekran, .015); yp = mal("cizgi_y", "#8DF0B4", isi=1.2); tup([(1.92, DY - .27, 1.52), (2.02, DY - .27, 1.52), (2.05, DY - .27, 1.60), (2.08, DY - .27, 1.44), (2.11, DY - .27, 1.52), (2.28, DY - .27, 1.52)], .006, yp)
# balonlar (koltuğa bağlı)
for i, (x, y, z, m) in enumerate(((-2.62, 2.3, 2.0, mercan), (-2.35, 2.45, 2.2, hardal), (-2.85, 2.5, 2.28, mint), (-2.5, 2.55, 2.45, pembe))): kure(x, y, z, .17, m, (1, 1, 1.2)); tup([(x, y, z - .2), (x * .5 - 1.3, 2.35, 1.4), (-2.6, 2.3, .95)], .004, beyaz)
# koltuk, sehpa, saksı, dolap (sol)
kutu(-2.6, 2.1, .3, .75, .7, .28, mavi, .09); kutu(-2.6, 2.42, .68, .75, .2, .75, mavi, .1); [kutu(-2.6 + s * .4, 2.12, .47, .16, .7, .32, mavi, .08) for s in (-1, 1)]; o = kure(-2.6, 2.2, .62, .2, hardal, (1, .45, 1)); o.rotation_euler = (-.3, .3, 0)
bitki(-2.95, 1.2, 0, 16, .2, [yesil, koyu], hardal, .34); kutu(3.02, .85, .55, .4, 1.1, 1.1, acik, .03); [kutu(2.81, .58 + .54 * k, .55, .02, .5, .95, beyaz, .02) for k in range(2)]; [kutu(3.0, .6 + k * .02, 1.14 + k * .07, .3, .4, .07, [krem, mint, pembe][k], .03) for k in range(3)]; bitki(3.0, 1.15, 1.1, 10, .1, [koyu, yesil], mercan, .13)
silindir(-.4, 1.1, .008, 1.15, .014, krem); silindir(-.4, 1.1, .012, 1.05, .016, mint); silindir(-.4, 1.1, .016, .92, .018, krem)
silindir(-.2, 1.6, 2.72, .3, .12, krem, .34); kure(-.2, 1.6, 2.68, .2, mal("ampul", "#FFF3D0", isi=2.2), (1, 1, .4))
KISI = [vekil(-1.35, 1.75, .8, .22, .16, .6), vekil(-1.35, 1.75, 1.5, .2, .18, .22), vekil(2.35, 2.2, 1.3, .2, .18, .2), vekil(2.35, 2.2, .95, .18, .15, .25)]
isik("SUN", (-4.6, 9.0, 6.0), 6.5, "#FFE9C6", (-.3, .8, 0)); isik("AREA", (.3, -1.9, 2.5), 105, "#FFF6EE", (.2, 2.4, .9), 3.2); isik("AREA", (-1.25, 2.75, 1.7), 42, "#EAF3FF", (-.4, 0, .8), 1.4); pencere_isigi((-2.4, -1.9, 2.4), (1.75, 3, 1.75)); dunya("#F3ECF0", .45)
bitir(dict(oda=((.05, -2.35, 1.5), (.05, 2, 1.02), 28, 3.6, 1.1), giris=((-.3, .55, 1.22), (-1.35, 3, 1.55), 32, .5, .9), sirt=((-1.7, .5, 1.25), (1.0, 2.9, 1.25), 34, .45, .8), saf=((-.35, .55, 1.95), (-.15, 2.0, .3), 32, .5, .9), kucak=((-.9, .1, 1.25), (.9, 3, 1.55), 30, .6, .8), eller=((.3, .5, 1.45), (-2.3, 2.6, .85), 34, .4, .75), anne=((1.0, .75, 1.3), (2.75, 3, 1.5), 32, .6, 1.0), foto=((1.3, .4, 1.35), (-1.6, 3, 1.35), 34, .5, .8), gizli=((-.2, .3, 1.15), (-3.0, 2.5, 1.45), 32, .6, 1.0), sik=((.45, .35, 1.5), (-1.9, 2.8, .75), 32, .5, .85), krono=((-.6, .8, 1.5), (.7, 2.4, .5), 34, .35, .7), solel=((-1.0, .6, 1.2), (2.2, 3, 1.75), 34, .55, 1.0)), ONDE, ("oda",), KISI)
