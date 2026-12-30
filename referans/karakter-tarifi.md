# Karakter tarifi

Karakter bir satırdır, her çekimde aynı satır kullanılır. Böylece saçı, rengi ve kıyafeti bütün filmde aynı kalır.

```python
USTA = Kisi("usta", yas="yasli", sac="kel", sac_renk="#D8D3E6", sapka="kasket", sapka_renk="#C9506A",
            biyik="#E6E1F0", gozluk="#6B3F2A", kiyafet="gomlek", renk="#5C8FBF", onluk="#FFF3DC")
```

## Adım adım

1. **Silüet:** yaş, saç ve şapka. İki kişi yalnız siyah gölge olsa ayırt edilebilmeli.
2. **Renk:** her kişiye bir ana renk. Oda turuncuysa kıyafet mavi ya da yeşil olsun.
3. **Tek işaret:** kişiyi akılda tutan bir şey: gözlük, bıyık, yazma, önlük, küpe. Bir tane yeter.
4. `python3 toi.py kisi AD` ile sayfasına bak. Beğenmediğin alanı değiştir, yeniden bak.

## Seçenekler

| Alan | Değerler |
|---|---|
| `yas` | `yetiskin`, `cocuk`, `yasli` (kafa ve gövde oranı değişir) |
| `yapi` | `daire`: ölçülen Toi oranı (tam daire kafa, kulak ve burun yok, 2,6 kafa boy). `klasik`: kulaklı, burunlu, 3,5 kafa boy. Yeni işte `daire` kullan, bir filmde ikisini karıştırma |
| `sac` | `kel` (yanlarda saç kalır), `kisa`, `yandan`, `daginik`, `kivircik`, `kut`, `uzun`, `topuz`, `at` |
| `sapka` | `kasket`, `bere`, `yazma`, `hasir` ya da yok |
| `biyik`, `sakal`, `gozluk` | renk kodu ver ya da hiç yazma |
| `kirpik`, `kupe` | `True` ya da hiç yazma |
| `goz_renk` | renk kodu, koyu olsun |
| `kiyafet` | `kazak`, `gomlek`, `hirka`, `elbise`, `kapusonlu` |
| `renk`, `desen`, `desen_renk` | ana renk; `duz`, `cizgili`, `puanli`, `ekose`; desen rengi |
| `ic_renk`, `onluk`, `alt`, `ayakkabi` | hırkanın içi, önlük, pantolon ya da etek, ayakkabı renkleri |

`sac_renk` ve `sapka_renk` renk kodudur. Kodda yalnız bu tablodaki değerler geçer; `"kızıl saçlı"` gibi söz yazılmaz.

## Hazır örnekler

```python
AYSE = Kisi("ayse", yas="yasli", sac="topuz", sac_renk="#E6E1F0", sapka="yazma", sapka_renk="#E8694F", kiyafet="hirka", renk="#7A5AA6", ic_renk="#FFE3A0", alt="#54466E")
CAN = Kisi("can", yas="cocuk", sac="daginik", sac_renk="#3E2A4E", kiyafet="kazak", renk="#F2B63C", desen="cizgili", desen_renk="#E8694F")
ELIF = Kisi("elif", yas="yetiskin", sac="uzun", sac_renk="#A8482F", kirpik=True, kupe=True, kiyafet="elbise", renk="#3F8F8A", desen="puanli", desen_renk="#FFE3A0")
```

## Bunlar bilerek böyle

- Ten beyazdır, gölgesi hafif lavanta. Tene renk verme; tarzın kendisi bu.
- Dış çizgi mordur, siyah değil.
- Her yan kişinin tek güçlü kıyafet rengi vardır ve film boyunca değişmez.
- Kahraman çoğu zaman yarı inik kapakla, sakin bakar. Kapağı açık (`ayik=1`) yalnız gerçek şaşkınlıkta.
- `kel` + mavi `kapusonlu` + `daire` Toi'nin kendi kahramanıdır. Bu üçünü birlikte kullanma.
- `daire` yapıda kol kısadır: bilek omuzdan en çok 141 birim uzakta olsun.
- Bilinen bir çizgi film kişisine benziyorsa saçını, şapkasını ve rengini değiştir.
- Hayvan, robot gibi insan olmayan karakter için kurucu yoktur: `referans/cizim-tarifi.md` ile kendi işlevini yaz. Örnek: `motor/yeni.py` içindeki `ayi`.
