# Ölçüler

Motor bu sayılara göre kuruldu. Ölçmek için: `sahne.py` içindeki `OLC` satırını doldur, `python3 toi.py olc AD` çalıştır. Puan yalnız fonu, çizgiyi ve rengi ölçer; kötü bir el 100 alabilir. Puanı güzellik diye sunma.

**Kaynak:** TOI kanalının 20 Aralık 2026 tarihli videosu. Kare ölçüleri 31 kareden, kurgu ilk 135 saniyeden (64 çekim) ve videonun kalanından seçilen yaklaşık 8 dakikadan (230 kesme). Skill'de Toi'ye ait görüntü yok, yalnız sayılar var.

## Kurgu

| Ölçü | Değer |
|---|---|
| Çekim süresi %10 / ortanca / %90 | 0,88 / 1,60 / 3,76 sn |
| Dakikada çekim | ilk iki dakika 28,5; kalan bölümler 22-36,5 |
| Kamerası hareketli çekim | %64 (41/64) |
| %1-10 / %10-30 / %30 üstü yakınlaşma | 23 / 10 / 5 çekim |
| 4,5 sn'den uzun | 5 çekim |

## Ses

Otomatik Fransızca altyazıdan: dakikada 222 kelime, 485 cümle, ortanca 8 kelime. İlk 58 saniyenin sesinden: 28 duraklama, ortanca 0,42 sn, en uzunu 0,66 sn. Duraklamalarda ses −53 dB'ye kadar iniyor, yani sürekli yüksek bir müzik yok (çıkarım). Efektlerin kesmelere denk gelmesi de sinyalden çıkarım, kulakla doğrulanmadı.

## Kare

| | El, eşya | Yüz, bel üstü | Geniş |
|---|---|---|---|
| Fon keskinliği (net karakter yaklaşık 0,42) | en çok 0,18 | en çok 0,32 | en çok 0,40 |
| Fonda dümdüz alan | en çok %35 | en çok %15 | en çok %13 |
| Dış çizgi, 1920 genişlikte | 6 px | 10 px | 6-10 px |

Çizgi rengi #2A0F63 (elde #4B2F66), ten parlaklığı 97 ve üstü (100 üzerinden).

## Sınırlar

- Bütün Toi kareleri tek videodan. Başka bölümde ışık ve palet değişebilir.
- Kareler yaklaşık 480 piksel genişlikte ölçüldü. Çizgi kalınlığı kare eninin yüzdesi olarak yaklaşık.
- El planı hedefi 3 karelik ayara dayanıyor, 3 ayrı karede sınandı.
- Betik çizim kalitesini, ifadeyi, sahnelemeyi ve animasyonu görmez.
- Mutlak keskinlik değerleri yalnız bu betiğin 458 piksellik ölçeğinde anlamlı.

