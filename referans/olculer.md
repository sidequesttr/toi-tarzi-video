# Ölçüler

Kaynak: TOI kanalının en çok izlenen beş videosu, baştan sona, 95 dakika, 3.462 çekim (30 Aralık 2026). Her çekimin satırı `analiz/cekimler.csv` içinde, sahne sahne döküm `analiz/v1.md` ile `v5.md` arasında. Skill'de Toi'ye ait görüntü ve metin yok, yalnız sayılar ve kendi cümlelerimiz var.

| | V1 | V2 | V3 | V4 | V5 |
|---|---|---|---|---|---|
| Konu | gizli eğitim | hız seçimi | gizli patron | gizli güç | bütün diller |
| İzlenme | 44 Mn | 27 Mn | 15 Mn | 14 Mn | 14 Mn |
| Süre | 19:59 | 15:45 | 21:52 | 22:19 | 15:17 |

## Kurgu

| Ölçü | V1 | V2 | V3 | V4 | V5 | Hepsi |
|---|---|---|---|---|---|---|
| Çekim | 622 | 619 | 920 | 786 | 515 | 3.462 |
| Dakikada çekim | 31,1 | 39,3 | 42,1 | 35,2 | 33,7 | 36,4 |
| Süre %10 (sn) | 0,88 | 0,72 | 0,56 | 0,80 | 0,88 | 0,72 |
| **Süre ortanca** | 1,68 | 1,36 | 1,20 | 1,44 | 1,68 | **1,44** |
| Süre %90 | 3,35 | 2,40 | 2,40 | 2,64 | 2,72 | 2,72 |
| 0,8 sn'den kısa | %7 | 12 | 19 | 9 | 5 | 11 |
| 4,5 sn'den uzun | %3,1 | 0,6 | 1,1 | 2,8 | 0,8 | 1,7 |

- Tempo film boyunca düz gider. V2'nin tam dakikalarında çekim sayısı 36-44 arasında kalır. Zirve sahneleri dakikada 34, kanca sahneleri 36 çekim: **heyecan kesme hızından değil olaydan gelir.**
- 6 saniyeyi geçen çekim film başına en çok 9. En uzunları izleyiciye çağrı (17-19 sn, geniş, yürüyüş) ve kavga ya da şema.

## Ölçek

| | Geniş | Bel üstü | Yakın yüz | El, ayak | Nesne, ekran | Şema, özel |
|---|---|---|---|---|---|---|
| Çekimlerin payı | %28,6 | 50,8 | 2,9 | 8,1 | 7,4 | 2,3 |
| Ekran süresi | %31,9 | 49,1 | 2,4 | 7,2 | 6,8 | 2,6 |
| Ortanca süre (sn) | 1,60 | 1,44 | 1,20 | 1,20 | 1,28 | 1,46 |

Bir çekimden sonra ne gelir (%):

| Önce \ sonra | Geniş | Bel üstü | Yüz | El | Nesne | Özel |
|---|---|---|---|---|---|---|
| Geniş | 38 | 48 | 2 | 6 | 4 | 1 |
| Bel üstü | 26 | 53 | 3 | 9 | 7 | 2 |
| Yüz | 30 | 47 | 5 | 12 | 1 | 5 |
| El | 22 | 55 | 4 | 12 | 5 | 1 |
| Nesne | 18 | 48 | 3 | 4 | 24 | 2 |
| Özel | 23 | 46 | 3 | 6 | 8 | 14 |

- Geçişlerin %41'i aynı ölçekte kalır. "Yan yana iki aynı plan olmaz" kuralı yanlıştı, kaldırıldı. Değişmesi gereken **kişi, eylem ya da yön**: bel üstünden bel üstüne geçişte öteki kişiye kesilir.
- Bel üstü diziler ortalama 2,1 çekim sürer, dörtte biri 3 ve üstüdür. El ve yüz çoğunlukla tek gelir.
- Yakın yüz nadirdir (%3). Duygu bel üstünde oynanır.

## Kamera

| Pay | V1 | V2 | V3 | V4 | V5 | Hepsi |
|---|---|---|---|---|---|---|
| Sabit | %53 | 80 | 57 | 61 | 30 | 57 |
| Yakınlaşma | 31 | 10 | 26 | 25 | 59 | 29 |
| Kayma | 12 | 5 | 12 | 11 | 8 | 10 |
| Uzaklaşma | 4 | 4 | 5 | 4 | 2 | 4 |

- İki ayrı tutum var. **A, sabit** (V2): kamera durur, kişi hareket eder; şaka ve hız için. **B, yavaş yakınlaşma** (V5): çoğu çekim çok az yaklaşır; konuşma ve duygu için. Bir filmde birini ana tutum seç.
- Yakınlaşma çekim boyunca ortanca %7 (çeyrekler %4-13): `z=(1.0, 1.07)`. Uzaklaşma ortanca %11, ortaya çıkarma için. Kayma kare eninin %9'u, yürüyen kişiyle.
- Canlandırma 25 kare/sn'de çoğunlukla her karede değişir ("iki karede bir" değil).

## Ses

Fransızca özgün ses, video başına 5,5-9 dakika, toplam 35 dakika. Düzeyler tarayıcıdan çalınan sesin 20 ms'lik dilimlerinden; mutlak değil göreli oku.

| | V1 | V2 | V3 | V4 | V5 |
|---|---|---|---|---|---|
| Dakikada kelime (otomatik döküm) | 218 | 221 | 211 | 221 | 206 |
| Cümlede ortanca kelime | 8 | 8 | 7 | 8 | 7 |
| 3 kelimeden kısa cümle | %11 | 10 | 16 | 12 | 10 |
| Duraklama, ortanca (sn) | 0,24 | 0,30 | 0,28 | 0,34 | 0,32 |
| Duraklama, %90 | 0,44 | 0,50 | 0,44 | 0,54 | 0,56 |
| En uzun duraklama | 0,88 | 0,80 | 0,64 | 0,98 | 0,78 |
| Duraklamanın payı | %28 | 28 | 28 | 30 | 30 |

- Kesintisiz konuşma öbeği ortanca 0,6, en çok 1,5 saniye.
- Sesin tepesi −11 ile −13 dB, duraklamalar yaklaşık −38 dB: aradaki 25 dB fark, konuşmanın altında sürekli yüksek müzik olmadığını gösterir (çıkarım).
- Ani ses vuruşu kesmelerin %71-91'inde, rastgele anların %61-68'inde var. Yani efekt kesmelere yalnız biraz yığılır; **her kesmeye ses koyma.** Kulakla doğrulanmadı.
- Kesmelerin %72-84'ü bir duraklamaya denk gelir, rastgele anlarda bu %72. Kesmeyi cümle arasına koymak iyi bir eğilim, zorunlu kural değil.

## Kişi ve çizgi (1920 genişlikte)

| | Değer |
|---|---|
| Boy | 2,6 kafa; kafa tam daire |
| Geniş planda kişinin boyu | kare yüksekliğinin yaklaşık %65'i |
| Bel üstünde kafanın eni | karenin yaklaşık üçte biri (`o=3.2`) |
| Dış çizgi | geniş 5-6, bel üstü 13-14, el yakın planı 5-6, şema 8-12 px |
| İç çizgi | bel üstü 8-10, şema 5-6 px |
| Çizgi rengi | #260C70 - #280B62; aydınlık, yumuşak sahnede #462770 |
| Ten | beyaz, uzak kenarda ince lavanta hilal |
| El | üç parmak ve başparmak, yuvarlak uçlu (motorun eli dört parmak ve başparmak çizer; bilinen fark) |

## Işık ve renk

| | Geniş | Bel üstü | Yüz | El | Nesne | Özel |
|---|---|---|---|---|---|---|
| Parlaklık L (0-100) | 51 | 49 | 56 | 52 | 54 | 57 |
| Kontrast (L sapması) | 22 | 25 | 27 | 23 | 23 | 25 |
| Doygunluk (kroma) | 62 | 61 | 59 | 64 | 54 | 53 |
| Sıcak renk payı | .79 | .68 | .62 | .61 | .78 | .73 |

Kroma sütunu bu tablonun kendi ölçeğindedir, `olc` komutunun yazdığı sayıyla karşılaştırma. Palet konuya göre değişir: V1 ve V2 daha doygun (77, 71), V3 daha koyu (L 40), V4 ve V3 daha sönük (51-53).

Aracın karede denetlediği hedefler (`motor/hedefler.json`, 31 karelik önceki ölçüm):

| | El, eşya | Yüz, bel üstü | Geniş |
|---|---|---|---|
| Fon keskinliği (net karakter yaklaşık 0,42) | en çok 0,18 | en çok 0,32 | en çok 0,40 |
| Fonda dümdüz alan | en çok %35 | en çok %15 | en çok %13 |

`olc` puanı yalnız fonu, çizgiyi ve rengi ölçer; kötü bir el 100 alabilir. Puanı güzellik diye sunma. İzin verilen bilinçli istisna: el planında uydurma flu fon (`bokeh`).

## Nasıl ölçüldü, nerede yanılabilir

- Videolar tarayıcıda oynatılarak ölçüldü. Kesme yeri 1-2 kare kayabilir.
- Ölçek harfi her çekimin tek bir karesine bakılarak elle verildi. Bel üstü ile yakın yüz, geniş ile bel üstü arasındaki sınır yoruma açık.
- Kamera sınıfı görüntü eşleştirmeyle otomatik: %1'in altındaki yakınlaşma ve %2'nin altındaki kayma "sabit" sayıldı. Kalabalık ve hızlı hareketli çekimde yanılabilir.
- Çizgi ve oran ölçüleri V1'in 7 karesinden, 1080p'de. Öteki filmlerde küçük boyutta tutarlı görüldü.
- Kelime sayısı otomatik dökümden; özel adlarda hata var, toplamı pek değiştirmez.
