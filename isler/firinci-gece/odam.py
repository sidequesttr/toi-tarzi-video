"""Yeni 3D oda şablonu. Kopyala: cp sablon/oda.py isler/AD/odam.py   Dene: python3 toi.py oda AD odam genis --hizli   Çiz: python3 toi.py oda AD odam genis,yuz,el
Ölçüler metre. X sağa, Y uzağa (kamera -Y'de durur), Z yukarı. Arka duvar Y=3. Zemin Z=0. Kişi X -1,5..1,5 ve Y 0,8..2 arasında durur; ORASI BOŞ KALSIN.
kutu(x, y, z, en, derinlik, boy, malzeme, köşe)  x,y,z KUTUNUN ORTASI. silindir(x, y, z, yarıçap, boy, malzeme)  kure(x, y, z, yarıçap, malzeme, (sx, sy, sz))"""
from set3d import *
# 1) RENKLER: iki yakın ton doku verir. tur: "benek" duvar kâğıdı, "dalga" ahşap damarı, boş: hafif gürültü
duvar = mal("duvar", "#F3D9C4", "#EBCBB2", 5, "benek"); duvar2 = mal("duvar2", "#7FB3A2", "#6FA392", 5); beyaz = mal("beyaz", "#FFF6E6", "#F4E4CC", 5)
par = mal("par", "#D79C66", "#BE7F4B", 1.6, "dalga", esnet=(1, 5, 5), puruz=.35); koyuah = mal("koyuah", "#A4683E", "#86502F", 2.2, "dalga", esnet=(1, 6, 6)); ahsap = mal("ahsap", "#C98A52", "#A96A40", 2.2, "dalga", esnet=(1, 6, 6))
krem = mal("krem", "#FFF1D8", "#F6DDB6", 5); hardal = mal("hardal", "#F3BE57", "#E5A63E", 5); mercan = mal("mercan", "#EE8069", "#DE6953", 4); turkuaz = mal("turkuaz", "#5FB3AE", "#4C9C98", 4); mavi = mal("mavi", "#6C9FD0", "#5789BB", 4); lila = mal("lila", "#A98AD6", "#9576C6", 4); yesil = mal("yesil", "#8CC46E", "#67A858", 6); koyu = mal("koyu", "#5E9E68", "#478658", 6); metal = mal("metal", "#F0C468", "#D29B3C", 6, puruz=.3)
RENKLER = [mercan, hardal, turkuaz, krem, mavi, lila, yesil]
# 2) KABUK: zemin tahtaları, duvarlar, pencere boşluğu (X -2,2..-0,6 / Z 0,85..2,2), süpürgelik
DY = 3.0
for i in range(32): kutu(-4 + i * .26, .4, -.01, .252, 6.4, .02, par, .004)
kutu(-3.1, DY, 1.4, 1.8, .1, 2.8, duvar, 0); kutu(1.7, DY, 1.4, 4.6, .1, 2.8, duvar, 0); kutu(-1.4, DY, .42, 1.6, .1, .85, duvar, 0); kutu(-1.4, DY, 2.5, 1.6, .1, .6, duvar, 0)
for s in (-1, 1): kutu(s * 3.9, .4, 1.4, .1, 5.4, 2.8, duvar, 0); kutu(s * 3.82, .4, .09, .06, 5.2, .18, beyaz)
kutu(0, .4, 2.85, 8, 5.4, .1, krem, 0); kutu(0, DY - .06, .45, 7.8, .03, .9, duvar2, 0); kutu(0, DY - .08, .92, 7.8, .05, .05, beyaz); kutu(0, DY - .08, .09, 7.8, .06, .18, beyaz)
# 3) PENCERE: çerçeve, perde, dışarısı (gökyüzü ışık saçar)
for x in (-2.2, -1.4, -.6): kutu(x, DY - .02, 1.52, .06, .14, 1.36, beyaz)
for z in (.87, 1.65, 2.18): kutu(-1.4, DY - .02, z, 1.66, .11, .06, beyaz)  # iki parça kesişirken yüzleri aynı hizada olmasın: siyah nokta çıkar
kutu(-1.4, DY - .18, .86, 1.9, .36, .05, ahsap); perde(-2.6, -2.1, DY - .2, .5, 2.4, hardal); perde(-.7, -.2, DY - .2, .5, 2.4, hardal); silindir(-1.4, DY - .2, 2.42, .02, 2.7, koyuah).rotation_euler = (0, math.pi / 2, 0)
kutu(-1.4, 14, 4, 30, .1, 14, mal("gok", "#27407A", "#4A5FA0", .22, isi=.8), 0); [kure(-7 + i * 2.6, 11, -.4, 1.7, mal("tepe%d" % i, "#DCE6F6", "#B9C8E6", 2, isi=.35), (1.5, .5, 1)) for i in range(6)]
# 4) EŞYA: fırın (sağda), tezgâh, raf, kapı (solda), un çuvalları
def raf(x, z, en, n, tohum=1):
    kutu(x, DY - .2, z, en, .28, .04, ahsap); random.seed(tohum); adim = (en - .1) / n
    for k in range(n):  # rafın üstüne sırayla kavanoz, kutu, kitap
        X = x - en / 2 + .05 + adim * (k + .5); m = random.choice(RENKLER); r = min(.075, adim * .42)
        if k % 3 == 0: silindir(X, DY - .2, z + .02 + .09, r, .18, m); silindir(X, DY - .2, z + .22, r * .85, .04, koyuah)
        elif k % 3 == 1: kutu(X, DY - .2, z + .02 + .11, r * 1.7, .16, .22, m, .015)
        else: kure(X, DY - .2, z + .02 + r, r, m)
tugla = mal("tugla", "#D9805E", "#C26A4B", 7, "benek"); kor = mal("kor", "#FFB04A", "#FF7A2E", 5, isi=5); siyah = mal("siyah", "#4A2E3A", "#3A2230", 4); ekmekm = mal("ekmekm", "#E0A05C", "#C98343", 5); cuval = mal("cuval", "#EAD9B8", "#D9C39A", 9)
kutu(1.75, DY - .5, .95, 1.7, .9, 1.9, tugla, .06); kutu(1.75, DY - .55, 1.95, 1.9, 1.0, .12, koyuah, .03); kutu(1.75, DY - .5, 2.45, .7, .6, .9, tugla, .04)   # fırın gövdesi, raf, baca
kutu(1.75, DY - .93, .98, .92, .1, .56, siyah, .05); kutu(1.75, DY - .97, .8, .74, .08, .12, kor, .03); [kure(1.75 + k * .2, DY - 1.0, .88, .075, kor) for k in (-1, 0, 1)]; kutu(1.75, DY - .98, .66, 1.05, .16, .06, metal, .02)   # ağız ve kor
kutu(1.75, DY - .97, .3, .8, .06, .3, siyah, .02); kure(1.75, DY - 1.02, .3, .03, metal)
raf(.0, 1.45, 1.0, 5, 3); kutu(.05, DY - .4, .43, 1.3, .6, .86, ahsap, .03); kutu(.05, DY - .4, .89, 1.4, .68, .05, koyuah, .015); [kure(-.35 + k * .4, DY - .45, .99, .13, ekmekm, (1.35, .8, .75)) for k in range(3)]   # tezgâh ve ekmekler
kutu(-3.1, DY - .08, 1.05, .95, .1, 2.1, koyuah, .03); kutu(-3.1, DY - .13, 1.55, .6, .04, .6, mal("cam", "#33457A", "#46609A", 3), .02); [kutu(-3.1, DY - .14, z, .7, .04, .34, ahsap, .02) for z in (.4, .9)]; kure(-2.75, DY - .2, 1.05, .05, metal)   # kapı
[kure(3.15 + dx, 2.3 + dy, .3, .32, cuval, (1, .85, 1.1)) for dx, dy in ((0, 0), (-.1, -.62))]; [silindir(3.15 + dx, 2.3 + dy, .68, .1, .14, cuval, .16) for dx, dy in ((0, 0), (-.1, -.62))]
bitki(-1.75, DY - .2, .89, 12, .09, [yesil, koyu], turkuaz, .13)
for r, z, m in ((1.45, .012, mercan), (1.3, .017, krem), (1.05, .022, turkuaz), (.8, .027, krem), (.45, .032, hardal)): silindir(0, 1.1, z, r, .012, m)  # halı
silindir(.3, 1.2, 2.66, .02, .3, metal); silindir(.3, 1.2, 2.45, .34, .22, turkuaz, .16); kure(.3, 1.2, 2.36, .09, mal("ampul", "#FFE9B8", isi=5))
# 5) KİŞİ GÖLGESİ: kişinin duracağı yere görünmez kütle (x, y, z, en, derinlik, boy)
KISI = [vekil(.3, 1.5, .86, .24, .2, .8), vekil(-.6, 1.2, .56, .2, .18, .5)]  # z = boy + .06: halıya değmesin, yoksa siyah leke çıkar
# 6) IŞIK: pencereden sıcak güneş, önden yumuşak dolgu, duvarda pencere ışığı. Karanlıksa 125'i artır
isik("SUN", (-5, 8.5, 4.8), 1.0, "#9DB4F0", (-.2, .8, 0)); isik("AREA", (.3, -2.1, 2.5), 85, "#FFF0DC", (.2, 2.4, .8), 3.4); isik("POINT", (1.75, 1.75, .95), 34, "#FF9A4A", (0, 0, 0)); isik("POINT", (.3, 1.2, 2.1), 42, "#FFE2B4", (0, 0, 0)); dunya("#D9D3EE", .34)
# 7) KAMERALAR: ad=((konum), (baktığı nokta), mercek mm, net uzaklık, diyafram). Küçük diyafram = çok flu
bitir(dict(
    genis=((-.2, -2.6, .95), (.1, 2, .95), 27, 3.6, 1.6),      # neredeyiz
    genis2=((.6, -2.2, 1.1), (-1.0, 2, .95), 26, 3.4, 1.6),   # kapıya bakan geniş
    tezgah=((.05, 1.0, 1.5), (.05, 2.5, .85), 30, .35, .8),    # tezgâh üstü, çok flu
    alttan=((-.5, -1.3, .35), (.5, 2.6, 1.35), 26, 2.6, 1.4),  # çocuk boyu bakış
    ustten=((.1, -.6, 2.6), (.1, 1.4, 0), 27, 2.6, 2.0),       # tepeden
    yuz=((-.1, .2, 1.3), (.9, 3, 1.45), 34, .7, 1.0),          # yüz planının flu fonu: raflar
    yuz2=((.1, .2, 1.3), (-1.4, 3, 1.5), 34, .7, 1.0),         # yüz planının flu fonu: pencere
    kapi=((-1.2, .1, 1.25), (-3.0, 3, 1.35), 32, .8, 1.0),      # kapı tarafı, flu
    firin=((.7, .3, 1.15), (1.9, 3, 1.05), 34, .7, 1.0),       # fırın ağzı, flu
    el=((.2, .9, 1.1), (1.5, 3, .95), 40, .35, .7),            # el planının çok flu fonu
), (), ("genis", "genis2", "alttan", "ustten"), KISI)
