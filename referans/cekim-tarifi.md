# Çekim tarifi

Her örnek çalışır durumda. `sahne.py` içine kopyala, kişi adını, fonu, pozu değiştir. `t` çekimin başından geçen saniye, `T` çekimin süresi. `git(t, a, b, t0, t1)`: değeri t0 ile t1 arasında a'dan b'ye yumuşak götürür; hareketin hepsi bununla yapılır.

## Geniş: odada kişiler

```python
def s_c01(t, T):
    def ciz(c, K, t, T):                       # arkadaki kişi önce, öndeki sonra
        USTA.ayakta(c, K, .5, 1.6, yaw=-.4, bak=(-.6, .3), nefes=nef(t), kirp=goz_kirp(t, .8))
        CAN.ayakta(c, K, -.5, 1.2, yaw=.4, bak=(.6, -.3), nefes=nef(t + 1), kirp=goz_kirp(t, 1.4))
    return genis(t, T, "genis", ciz, on=lambda f, t: on_bitki(f, -1))
```

- `.5, 1.6` kişinin yerdeki yeri, metre: X sağa, Y uzağa. Bilmiyorsan `python3 toi.py izgara AD genis`. Basamakta duruyorsa `yer=.1` (metre).
- Yürüyen kişi: `X` yerine `git(t, -1.2, .2, 0, T)`, ayrıca `faz=t * 9`. `yon=1` sağa, `yon=-1` sola.
- Oturan kişi: `USTA.otur(c, K, X, Y, .46, t=t, bak=(-.6, .3))`. `.46` oturağın yerden yüksekliği (metre). Çekimin adını `OTURAN = {"c04"}` kümesine yaz.
- El bir şey yapıyorsa: `sag=(70, 120), sag_poz="kavra"`. Bilek noktası gövdeye göredir: x sağa artı, y aşağı artı, omuz yaklaşık (±75, 42).
- Kişinin taşıdığı eşya: `onde=lambda: ekmek(c, 0, 150, .6)`. Koordinat gövdeye göre, eller eşyanın üstüne çizilir.

## Yüz

```python
def s_c02(t, T):
    return yuz(t, T, USTA, "dede", x=.56, y=.50, o=3.3, a=-5, yaw=-.35,
               bak=(git(t, 0, -.7, .1, .5), .15), kasR=git(t, 0, 1, .5, .8), agiz="gul", kirp=goz_kirp(t, .35))
```

- `o`: 3,0-3,6 yüz; 2,0-2,4 bel üstü. Bel üstünde `y=.40`.
- `bak=(x, y)`: gözün baktığı yer, -1 ile 1 arası. Sağ +x, aşağı +y. Her yüz çekiminde ver.
- `agiz`: gul, duz, uzgun, kucuk, ac, genis, o, sik. `ac=0-1` ne kadar açık. `kas` ve `kasR`: iki kaş ve yalnız sağ kaş; + kalkar, - çatılır. `kapak`: .32 sakin, .5 uykulu, .02 ile `ayik=1` şaşkın. `yaw` -.6 ile .6 kafanın yönü, `pitch` .3 aşağı bakar.
- Elinde bir şey varsa (bel üstü): `y=.32, o=1.76, sol=(-94, 146), sag=(94, 146), sol_poz="tut", sag_poz="tut", onde=lambda c: ekmek(c, 0, 130, .72, buhar=t)`. Koordinat gövdeye göredir, eller eşyanın üstünde kalır. Altyazı ekranın 900-985 arasındaki şeridine gelir: eller o şeridin üstünde kalsın. En öne bir şey gerekiyorsa `ek=lambda c: kitap(c, 1075, 860, 1.6)`, ekran pikseliyle.
- Duygu sırası: önce bakış kayar, sonra göz kırpar, sonra kaş kalkar. Hepsi aynı anda olursa kukla gibi durur.
- Omuz üstünden: `on=lambda f, t: on_omuz(f, CAN, -1)`. Yalnız ikisi karşı karşıyaysa.

## El

```python
def s_c03(t, T):
    return el_plani(t, T, USTA, "eller", poz="kavra", x=git(t, 500, 760, 0, .5), y=600, o=4.4, a=-8,
                    esya=lambda c, u: anahtar(c, 1010, 600, 2.4, -8))
```

- Pozların resmi `referans/pozlar.jpg`. Eşyaların resmi `referans/esyalar.jpg`. Pozu işe göre seç: `tut` kenardan, `kavra` saptan, `cimdik` ince şey, `isaret` gösterir, `avuc` sunar, `acik` şaşırır, `sarkik` dinlenir. Aynı poz filmin yarısını geçmesin.
- `x, y` bilektir, el onun sağında kalır (`a=180` ile solunda). `ayna=-1` öteki el.
- `esya=` elin arkasında kalan nesne, `ustte=` elin önünde kalan nesne. Parmak nesnenin üstünden geçiyorsa `esya`.
- El önce uzanır, sonra değer: `x=git(t, ...)` ile getir, son yarım saniyede dursun.

## Eşya

```python
def s_c04(t, T):
    return esya(t, T, "mutfak_masa", lambda c, t, T: saat(c, 960, 520, 2.6, cal=ara(t, .4, .5), sa=4), on=lambda f, t: on_bitki(f, 1))
```

Hazır eşyalar: kupa, mektup, kitap, paket, anahtar, fener, saat, top, ekmek, canta, kalp. Yenisi için `referans/cizim-tarifi.md`.

## Önde flu duran şey

Çekimlerin en az üçte birinde ver, derinliği bu yapar: `on_bitki(f, taraf)`, `on_kenar(f, renk)` (masa ya da tezgâh kenarı), `on_omuz(f, KISI, taraf)`. `taraf` -1 sol, 1 sağ. Yüzü ve eli örtmesin.

## Fon ayarı

Net bir geniş fonu yüz ya da el çekiminde kullanabilirsin; kod onu flulaştırır. Hangi parçası görünsün: `kes=(büyütme, x, y)`, örnek `kes=(2.0, -300, 80)`. Kamera hareketi: `z=(1.0, 1.08)` yavaş yakınlaşma, `z=(1.0, 1.0)` sabit, `x=-30` kayma. Üç çekimden biri sabit dursun.

## Bir olayı çekimlere bölmek

| Sıra | Plan | Süre | İş |
|---|---|---|---|
| 1 | genis | 1,5-2,5 sn | neredeyiz, kim var |
| 2 | yuz | 1,2-2 sn | ne istiyor |
| 3 | el ya da esya | 1-1,6 sn | ne oluyor |
| 4 | yuz (öteki kişi) | 1-1,6 sn | tepki |
| 5 | genis ya da esya | 0,8-1,5 sn | sonuç ya da şaka |

- Atma ya da düşme üç çekimdir: elden çıkış, havada, varış. Uçan nesne, elin bıraktığı yer, boy ve açıyla başlar.
- Kişi bir şeyi görüyorsa önce bakan yüz, sonra baktığı şey.
- Kesmeler düz. Erime, kayma, yıldız geçişi yok.
