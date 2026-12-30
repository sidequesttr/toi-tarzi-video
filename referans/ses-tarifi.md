# Ses tarifi: efekt ve müzik

Bütün efektler ve müzik `motor/ses.py` içinde matematikle üretilir. İndirilen ya da başkasından alınan ses yoktur. Elindeki kendi dosyanı da koyabilirsin.

## Üç adım

1. Plan aç: `python3 toi.py ses AD --yeni`. `isler/AD/ses-plani.json` oluşur, içinde neşeli müzik hazır.
2. Planı doldur, `python3 toi.py ses AD` ile karıştır. Bir iki saniye sürer. `BAK` satırı çıkarsa düzelt.
3. `isler/AD/cikti/ses-karisik.wav` dosyasını **dinle**. Sonra `python3 toi.py video AD` sesi videoya kendisi koyar.

Video zaten çıktıysa ve yalnız ses değiştiyse kareler yeniden çizilmez: `python3 toi.py kurgu AD`, altyazısızı için sonuna `--temiz`.

## Plan nasıl yazılır

```json
{
 "muzik": {"duzey": -20, "bolumler": [
  {"cekim": "c01", "tarz": "neseli"},
  {"cekim": "c16", "tarz": "merakli"},
  {"cekim": "c25", "tarz": "sus"},
  {"cekim": "c26", "tarz": "neseli"}
 ]},
 "efektler": [
  {"cekim": "c02", "sn": 0.5, "ad": "sihir"},
  {"cekim": "c05", "sn": 0.05, "ad": "kitap", "duzey": -3},
  {"cekim": "c07", "sn": 0.4, "dosya": "kapi-gicirtisi.wav"}
 ]
}
```

| Alan | Ne demek |
|---|---|
| `muzik.duzey` | Konuşma sürerken müzik kaç dB altta kalsın. -20 iyi başlangıç, -23 daha kısık |
| `bolumler` | Müzik hangi çekimde değişsin. `sus` müziği keser |
| `cekim`, `sn` | Efekt hangi çekimin kaçıncı saniyesinde. `sahne.py` içindeki hareketin anıyla aynı olsun |
| `duzey` | Efekti kıs ya da aç: -4 kısar, 3 açar |
| `sure` | Kalem, saat gibi süren sesin uzunluğu, saniye |
| `yan` | Ses soldan mı sağdan mı: -1 sol, 1 sağ |
| `dosya` | Hazır efekt yerine kendi dosyan; iş klasörüne koy. Müzik bölümünde de `tarz` yerine yazılır |

## Hazır sesler

`python3 toi.py efektler` listeyi yazar, her birinin örneğini `cikti-ses/` içine koyar.

| Ne oluyor | Efekt |
|---|---|
| Belirir, dönüşür, güç çalışır | `pop`, `sihir`, `zil` |
| Hareket | `vuhu`, `adimlar`, `yay`, `yukari`, `asagi` |
| Çarpar, düşer, konur | `pat`, `dusme`, `gum`, `kitap`, `kitaplar` |
| Eşya | `kalem`, `telefon`, `kapi`, `saat`, `tik`, `kopuk` |
| Yer, içer, hayvan | `isir`, `yudum`, `fil` |
| Duygu ve şaka | `merak`, `dadam`, `hata`, `kalp`, `karanlik` |

Müzik: `neseli` olağan durum ve şaka, `merakli` kural ve sır, `gergin` işler büyürken, `duygulu` özür ve sakin son.

## Kurallar

- Efekt yalnız **görünen** bir şeye ya da şaka vuruşuna konur. Her kesmeye ses koyma.
- Dakikada 20-40 efekt yeter, 45'i geçince betik uyarır.
- Filmin gücü hep **aynı sesle** çalışsın: seyirci açıklama olmadan anlar.
- Son şakadan hemen önce müziği `sus` yap, sonra geri getir.
- Uzun müzik bölümü yaz: 40 saniyelik filmde 3-5 değişiklik yeter.
- Cümlenin ilk hecesine efekt koyma, 0,1-0,2 saniye sonraya al: ilk harf yutulur.
- Düzeyi betik ölçer ama sesin **güzel** olup olmadığını ölçemez. Dinleyemiyorsan bunu kullanıcıya söyle ve ondan dinlemesini iste.

Örnek: `isler/uc-saniye/ses-plani.json`.
