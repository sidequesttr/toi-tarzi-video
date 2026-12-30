"""{AD}: her çekim bir işlev. c01 çekimini `def s_c01(t, T):` çizer; yazılmayan çekim taslak kare olarak görünür.
t: çekimin başından geçen saniye, T: çekimin süresi. Süreler cekim-listesi.json'dan gelir, burada kare sayısı yazılmaz.
Her çekim için hazır örnekler: referans/cekim-tarifi.md   Önizleme: python3 toi.py bak {AD} c01@0.5"""
from planlar import *
from taslak import listeden

# 1) KARAKTERLER: her kişi bir satır (referans/karakter-tarifi.md). Bak: python3 toi.py kisi {AD}
DEDE = Kisi("dede", yas="yasli", sac="kisa", sac_renk="#D8D3E6", biyik="#E6E1F0", kiyafet="gomlek", renk="#4F7FB8", yapi="daire")
COCUK = Kisi("cocuk", yas="cocuk", sac="daginik", sac_renk="#3E2A4E", kiyafet="kapusonlu", renk="#F2B63C", yapi="daire")

OTURAN = set()   # oturan kişi olan çekimlerin adları, örnek: {"c04"}
COKLU = set()    # aynı karede bilerek iki tane olan eşya, örnek: {"ekmek"}

# 2) ÇEKİMLER: aşağıdaki satırların başındaki # işaretini kaldır, c01'i kendi çekimine uydur
# def s_c01(t, T):  # genis: iki kişi odada
#     def ciz(c, K, t, T):
#         DEDE.ayakta(c, K, .3, 1.6, bak=(-.6, .3), nefes=nef(t), kirp=goz_kirp(t, .8))
#         COCUK.ayakta(c, K, -.6, 1.2, bak=(.6, -.3), nefes=nef(t + 1), kirp=goz_kirp(t, 1.4))
#     return genis(t, T, "genis", ciz, on=lambda f, t: on_bitki(f, -1))
# def s_c02(t, T):  # yuz: bakış kayar, sonra kaş kalkar
#     return yuz(t, T, DEDE, "dede", x=.55, bak=(git(t, 0, -.7, .1, .5), .1), kasR=git(t, 0, 1, .5, .8), agiz="gul", kirp=goz_kirp(t, .35))
# def s_c03(t, T):  # el: parmak bir şeyi gösterir
#     return el_plani(t, T, DEDE, "eller", poz="isaret", x=700, y=640, a=-18)

# 3) Ölçülecek kareler (python3 toi.py olc {AD}); çekimleri yazınca doldur
OLC = {}   # örnek: {"yuz": ["c02@1"], "el": ["c03@.5"], "genis": ["c01@1"]}

CEKIM = listeden(globals())   # SON SATIR OLARAK KALSIN
