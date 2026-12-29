# Çizim tarifi

Hazır eşya yetmeyince kendi eşyanı yazarsın. İşlevi `sahne.py` içine koy.

```python
def tabela(c, x, y, o=1, a=0, renk="#C98A52"):
    not_("nesne", c, x, y, ad="tabela", o=o, ust=80, alt=80)          # denetim eşyanın yerini buradan bilir
    c.it(x, y, o, a)                                                  # taşı, büyüt, döndür
    c.sekil(dort(0, 0, 260, 150, 14), renk, golge=(-14, -12, koyu(renk), .85, .8))   # gövde
    harf(c, "AÇIK", 0, 0, 70, "#FFF3DC")                              # yazı, ortalı
    parlak(c, [(-110, -50), (-60, -56)])                              # parlak leke
    c.cik()                                                           # her c.it için bir c.cik
```

- Şekiller: `dort(x, y, en, boy, köşe)`, `elips(x, y, rx, ry, açı)`, `blob([(x, y), ...])` noktalardan geçen yumuşak kapalı biçim, `uzuv([(x, y), ...], [kalınlık, ...])` kol, dal, ip.
- `c.sekil(biçim, renk, golge=...)` mor dış çizgili parça. `c.dolgu(biçim, renk, saydamlık)` çizgisiz. `c.cizgi([(x, y), ...], kalınlık, renk)` çizgi.
- `golge=(dx, dy, renk, .85, .8)`: dx, dy eksi ise gölge sağ altta kalır.
- Sıra: arkadaki parça önce. Büyükten küçüğe git, en son bir iki parlak leke.
- Yaklaşık 200 birimlik çiz, büyütmeyi `o` ile yap.
- Ten için `TEN`, dış çizgi için `MUR` hazır. `koyu(renk)`, `acik(renk)` tonunu verir.

## Kareyi güzel yapan beş şey

1. Her parçada tek yumuşak gölge, her eşyada bir parlak leke.
2. El: birleşik kütle, kısa dolgun parmaklar, yarıda biten ara çizgileri. `el` işlevini kullan, elle parmak çizme.
3. Kol kumaşı elden sonra çizilir ve bileği örter. `Kisi.kol` bunu yapar.
4. Yere basan her şeyin altında gölge: `c.dolgu(elips(x, y, rx, ry), "#3A1A28", .3)`.
5. Donuk kişi yok: nefes (`nef(t)`), göz kırpma (`goz_kirp(t, .8)`), küçük kafa eğimi.

## Denenip bırakılanlar

Yıldız gibi saçılan vuruş çizgileri; gözü örten eşya; bütün kareyi maviye boyayarak gece yapmak (yalnız odayı soğut, kişiyi sıcak bırak); parmakları tek tek ayrı dış çizgiyle dizmek; fonu yüz kadar parlak bırakmak.
