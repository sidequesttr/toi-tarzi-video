---
name: toi-tarzi-video
description: Toi (YouTube @TOI-Histoire, "Ya şöyle olsaydın?" hikâyeleri) tarzında 2D karakterli, 3D fonlu animasyon videosu yapar. Fikirden mp4'e bütün yol içindedir - konu, senaryo, çekim listesi, karakter, oda, çizim, denetim, kurgu ölçümü, başlık ve kapak. Kurallar en çok izlenen 5 videonun 3.462 çekiminden ölçüldü. Kullanıcı "Toi tarzı", "what if hikâyesi", "ya şöyle olsaydı videosu", "Toi gibi senaryo", "sahne Toi gibi olsun" ya da "neden Toi gibi durmuyor" dediğinde, yalnız senaryo, tek kare, başlık ya da kapak istese bile kullan.
---

# Toi tarzı video

Bütün komutlar bu dosyanın durduğu klasörde çalışır. Resim üreten yapay zekâ ya da ücretli servis gerekmez.

## Değişmeyen kurallar

1. **Fon 3D, karakter 2D.** Işıklı, dokulu bir yer resmi; üstünde kodla çizilen beyaz tenli, kalın mor çizgili kişi.
2. **Tarz serbest, kopya yok.** Ölçü, ritim ve yapı kullanılır. Toi'nin karakteri (mavi kapüşonlu kel çocuk), hikâyesi, repliği, şakası, kapağı ve adı kullanılmaz. Kullanıcı bir bölümün aynısını isterse aynı iskeletle yeni olay öner.
3. **Önce üç çekim.** Bir geniş, bir yüz, bir el ya da özel çekim kullanıcıya gösterilip onay alınmadan gerisi çizilmez.
4. **Yapılmayan yapıldı denmez.** Bakılmayan kareye "iyi", dinlenmeyen sese "uyuyor" yazılmaz.

## İş akışı

Ne istendiğine bak, ilgili adımdan gir. Tam video isteniyorsa `BASLA.md` dosyasını aç ve sırayla uygula; komutlar ve her adımda görülmesi gereken şey orada.

| Adım | Ne yapılır | Oku |
|---|---|---|
| 1 Fikir | "Ya ... olsaydın?" cümlesi, gücün kuralı, gerçekte istenen şey | `referans/kanal.md`, `referans/hikaye.md` |
| 2 Senaryo | Sahne tablosu, ekilen ve toplanan eşyalar, sonra metin | `referans/hikaye.md` |
| 3 Çekim listesi | `python3 toi.py yeni AD --ses X.wav --senaryo X.txt`, alanları doldur | `BASLA.md` 2-3, `referans/olculer.md` |
| 4 Karakter | `Kisi(..., yapi="daire")`, her kişiye tek güçlü renk | `referans/karakter-tarifi.md` |
| 5 Yer | Hazır fon ya da yeni oda | `python3 toi.py fonlar`, `referans/oda-tarifi.md` |
| 6 Çizim | Her çekim bir işlev | `referans/cekim-tarifi.md`, `referans/cizim-tarifi.md` |
| 7 Efekt ve müzik | `ses AD --yeni`, planı doldur, `ses AD` | `referans/ses-tarifi.md` |
| 8 Denetim | `denetim`, `video`, `goz` | `referans/hata-defteri.md`, `GOZ-LISTESI.md` |
| 9 Paket | Başlık, kapak, diller | `referans/kanal.md` |

Yarım kalan iş: `python3 toi.py durum AD`.

## Akılda tutulacak ölçüler

Beş videonun toplamı. Aralıklar videodan videoya değişen en düşük ve en yüksek değerdir.

| | Hedef | Aralık |
|---|---|---|
| Çekim süresi, ortanca | 1,44 sn | 1,20-1,68 |
| En kısa %10 / en uzun %10 | 0,72 / 2,72 sn | 0,56-0,88 / 2,40-3,35 |
| Dakikada çekim | 36 | 31-42 |
| Bel üstü / geniş / el / nesne / yakın yüz / özel | %51 / 29 / 8 / 7 / 3 / 2 | |
| Kamerası sabit çekim | %57 | 30-80 |
| Yavaş yakınlaşma | çekim boyunca %4-13 | |
| Konuşma | dakikada 206-221 kelime (Fransızca) | |
| Cümle | ortanca 7-8 kelime | |
| Duraklama | ortanca 0,3 sn, en uzunu 1 sn'nin altında | |
| Kişinin boyu | 2,6 kafa | |

Kısa film için bir dakikanın bütçesi: 18 bel üstü, 10 geniş, 3 el, 3 nesne, 1 yakın yüz, 1 özel plan.

## Toi'yi Toi yapan, en çok unutulan sekiz şey

1. Sır ya da güç **ilk 8 saniyede** söylenir, ilk şaka 11-20. saniyede gelir.
2. Şaka üç vuruştur: olağan durum, abartı, **düz yüzle** tek cümle. Karakter şaşırmaz, seyirci şaşırır.
3. Finalde işe yarayan her beceri ve eşya önceden sıradan bir şakanın içinde gösterilmiştir.
4. Ritim baştan sona aynıdır. Zirvede kesme hızlanmaz (34/dk), film boyu ortalaması 36'dır.
5. Kahraman kazanmak ile bir insan arasında seçim yapar ve insanı seçer.
6. Son 40 saniyede ilk dakikadaki bir ayrıntı ters döner.
7. Ekranda altyazı yoktur. Yazı yalnız dünyanın içindedir: afiş, telefon, balon, zaman kartı.
8. Kesmeler düzdür. Renk değişimi (sepya, gri-mavi) yalnız anıdadır.

## Dosyalar

- `referans/olculer.md`: bütün ölçüler ve sınırları
- `referans/hikaye.md`: senaryo iskeleti, şaka kalıbı, ses
- `referans/ses-tarifi.md`: efekt ve müzik
- `referans/kanal.md`: kanal analizi, konu, başlık, kapak
- `referans/analiz/v1.md` ... `v5.md`: beş videonun sahne sahne dökümü, her sahnenin ölçüsüyle
- `referans/analiz/cekimler.csv`: 3.462 çekimin tek tek ölçüsü
- `isler/golge-once/`: daire yapılı karakter ve bütün özel planlarla kurulmuş 21 saniyelik örnek
- `isler/firinci-gece/`: klasik yapıyla, yeni oda çizilerek yapılmış örnek
- `motor/`: çizim, denetim ve ses kodu; iş yaparken değiştirilmez

## Teslim

Videoyu ver; neye baktığını, neye bakamadığını ve ölçünün hangi satırlarının hedef dışında kaldığını söyle. Ses yoksa videonun sessiz olduğunu ve sürelerin heceden tahmin edildiğini açıkça yaz.
