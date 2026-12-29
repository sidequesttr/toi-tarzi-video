"""Fırının önü, gece, kar. Yukarıdan bakış: açık kapıdan vuran ışık, karda minik ayak izleri."""
from set3d import *
# 1) RENKLER: iki yakın ton doku verir. tur: "benek" duvar kâğıdı, "dalga" ahşap damarı, boş: hafif gürültü
duvar = mal("duvar", "#F3D9C4", "#EBCBB2", 5, "benek"); duvar2 = mal("duvar2", "#7FB3A2", "#6FA392", 5); beyaz = mal("beyaz", "#FFF6E6", "#F4E4CC", 5)
par = mal("par", "#D79C66", "#BE7F4B", 1.6, "dalga", esnet=(1, 5, 5), puruz=.35); koyuah = mal("koyuah", "#A4683E", "#86502F", 2.2, "dalga", esnet=(1, 6, 6)); ahsap = mal("ahsap", "#C98A52", "#A96A40", 2.2, "dalga", esnet=(1, 6, 6))
krem = mal("krem", "#FFF1D8", "#F6DDB6", 5); hardal = mal("hardal", "#F3BE57", "#E5A63E", 5); mercan = mal("mercan", "#EE8069", "#DE6953", 4); turkuaz = mal("turkuaz", "#5FB3AE", "#4C9C98", 4); mavi = mal("mavi", "#6C9FD0", "#5789BB", 4); lila = mal("lila", "#A98AD6", "#9576C6", 4); yesil = mal("yesil", "#8CC46E", "#67A858", 6); koyu = mal("koyu", "#5E9E68", "#478658", 6); metal = mal("metal", "#F0C468", "#D29B3C", 6, puruz=.3)
RENKLER = [mercan, hardal, turkuaz, krem, mavi, lila, yesil]
kar = mal("kar", "#E9F0FF", "#D3DEF7", 3); iz = mal("iz", "#7F93CC", "#6C80BC", 3); tas = mal("tas", "#C98672", "#B57260", 6, "benek"); isikli = mal("isikli", "#FFD08A", "#FFC06A", 3, isi=.35)
kutu(0, .5, -.05, 12, 9, .1, kar, 0); [kure(x, y, -.12, r, kar, (1.6, 1, .5)) for x, y, r in ((-2.5, 1.4, .6), (2.6, 1.6, .7), (-3.2, -.2, .7), (3.3, .0, .6))]
kutu(-2.6, 2.6, 1.4, 4.0, .3, 2.8, tas, .02); kutu(2.6, 2.6, 1.4, 4.0, .3, 2.8, tas, .02); kutu(0, 2.6, 2.6, 1.3, .3, .5, tas, .02)   # duvar, ortada kapı boşluğu
for s in (-1, 1): kutu(s * .64, 2.42, 1.15, .1, .12, 2.3, koyuah, .02)
kutu(0, 3.3, 1.2, 1.3, .05, 2.4, isikli, 0); kutu(0, 2.95, .0, 1.3, .9, .06, par, .01); kutu(0, 2.2, .04, 1.5, .55, .1, tas, .03); kutu(0, 2.2, .1, .85, .4, .03, mercan, .01)   # içerisi, eşik taşı, paspas
kutu(-1.0, 2.36, 1.1, .7, .06, 2.1, koyuah, .02); kutu(-1.0, 2.31, 1.5, .42, .04, .5, mal("cam", "#FFD893", "#FFC871", 3, isi=.8), .02)   # açık kapı kanadı
for i in range(9):   # ayak izleri: sağ önden kapıya, sol sağ sol
    u = i / 8; v = .09 if i % 2 else -.09; x = 1.7 - 1.5 * u + v * .84; y = -.4 + 2.15 * u + v * .55; o = kure(x, y, .001, .075, iz, (.75, 1.25, .12)); o.rotation_euler = (0, 0, .5)
    [kure(x - .045 + k * .032, y + .115 + .012 * (1 - abs(k - 1.5)), .002, .017, iz, (1, 1, .4)) for k in range(4)]
bitki(1.35, 2.15, .0, 13, .13, [yesil, koyu], turkuaz, .2); [silindir(1.5 + k * .03, 1.9 - k * .16, .06 + k * .1, .06, .8, ahsap) for k in range(0)]
isik("AREA", (0, 2.75, 1.5), 34, "#FFB35E", (0, .6, 0), 1.1); isik("SUN", (-4, -3, 7), 1.1, "#8FA8EE", (0, 1, 0)); dunya("#5C74C4", .55)
KISI = [vekil(0, 2.1, .7, .2, .18, .5)]
bitir(dict(esik=((.3, -2.3, 2.7), (.2, 1.6, .5), 28, 4.2, 2.4), kar=((.6, .1, 1.3), (.5, 1.6, .0), 30, .6, .9)), (), ("esik",), KISI)
