# Oda tarifi

Yeni oda Blender'la çizilir; ekran açılmaz, kod yazılır. Bir oda bir kez kurulur, birçok kameradan çekilir.

1. **Kur (bir kez):** `python3 kur.py --oda`. `ODA HAZIR` yazmalı. Blender uygulaması bilgisayarda varsa onu bulur, yoksa ayrı bir paket indirir (yaklaşık 350 MB, Python 3.13 ister).
2. **Kopyala:** `cp sablon/oda.py isler/AD/odam.py`. Dosya 7 bölümdür ve her bölümün başında ne işe yaradığı yazar.
3. **Hiç değiştirmeden dene:** `python3 toi.py oda AD odam genis --hizli`. `isler/AD/cikti/oda-deneme.jpg` dosyasını aç. Çalıştığını gör, sonra değiştir.
4. **4. bölümü değiştir (eşya).** Önce odanın ne olduğunu anlatan iki büyük şey: fırın odasında fırın ve tezgâh, sınıfta tahta ve sıra. Sonra küçükler: raf, kavanoz, tablo. Ölçüler metre; kutunun verdiğin yeri ORTASIDIR. Yere oturan kutuda z = boy / 2.
5. **1. bölümü değiştir (renk).** Duvar açık ve soluk, bir büyük eşya doygun. Gece ise 6. bölümde güneşi azalt, `gok` rengini laciverte çevir.
6. **Her değişiklikten sonra `--hizli` ile bak.** Bir seferde bir eşya ekle; hata olursa son eklediğindir.
7. **Kişinin yeri boş mu:** X -1,5 ile 1,5, Y 0,8 ile 2 arasına eşya koyma. Öne eşya gerekiyorsa (tezgâh) kişiyi arkasına değil yanına koy.
8. **Gerçek kareleri çiz:** `python3 toi.py oda AD odam genis,yuz,yuz2,el,alttan`. Kareler `isler/AD/fon/` içine gelir. Çekim listesinde `fon` alanına kameranın adını yaz. Kamera başına iki üç dakika sürer. Komutun süre sınırı varsa kameraları tek tek çiz. Flu kameralarda 16 örnek yeter: `... yuz,el 16`.

## Kameralar

Şablonda altı kamera var: `genis`, `alttan`, `ustten`, `yuz`, `yuz2`, `el`. Yenisi için 7. bölüme bir satır ekle:

`kapi=((konum x, y, z), (baktığı x, y, z), mercek, net uzaklık, diyafram)`

- Mercek 24-28 geniş, 34-40 yakın. Diyafram 1,6 ve üstü net, 0,7-1,0 flu.
- Yüz ve el fonları flu çekilir; kişi kodla üstüne net çizilir.
- Kamera adı hazır fonlardan biriyle aynıysa (`genis` gibi) senin odandaki kullanılır.

## Sık görülen

| Belirti | Neden, çözüm |
|---|---|
| Çerçevede, birleşme yerinde siyah nokta | İki kutunun yüzü aynı hizada: birinin derinliğini 1-3 cm değiştir |
| Halıda siyah leke | Kişi gölgesi kütlesi yere değiyor: 5. bölümde z = boy + .06 |
| Oda karanlık | 6. bölümde `isik("AREA", ...)` satırındaki 125'i 200 yap |
| Eşya havada ya da yerin altında | z ortadır: z = boy / 2 |
| İki yüzey titreşik, lekeli | Üst üste aynı yerdeler: birini 0,005 kaydır |
| Kumlu görüntü | Komutun sonuna örnek sayısı ekle: `... genis 128` |

**Bitmiş örnek:** `isler/firinci-gece/odam.py` şablondan türemiş bir fırın, `isler/firinci-gece/disari.py` karlı bir kapı önü. Aynı işin `sahne.py` dosyasında bu odalarda geçen on çekim var.

Hazır odaların kodu `setler/` içinde: `salon.py`, `mutfak.py`, `dogum.py` (hastane odası), `kuyu.py` (dışarısı). Yeni açı gerekiyorsa `cp setler/salon.py isler/AD/salonum.py`, sonuna kamera satırı ekle.
