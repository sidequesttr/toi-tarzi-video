# Başla

Bu klasör ses ya da senaryodan Toi tarzı video çıkarır: çizilmiş 3D odalar, kodla çizilen 2D karakterler, altyazı, mp4. Resim üreten yapay zekâ, ücretli servis ya da internet (kurulum dışında) gerekmez. Python çalıştırabilen ve resim dosyası açıp görebilen her yapay zekâ bu yolu izleyebilir.

Çalışma biçimi:

- Komutları bu dosyanın durduğu klasörde çalıştır. `AD` yerine işinin adını yaz (küçük İngilizce harf, rakam, tire).
- Adımları sırayla yap. Her adımın sonunda **Görmen gereken** var. Onu görmeden sonraki adıma geçme.
- Bir komut `HATA:` yazarsa cümlenin sonunda ne yapılacağı yazar. Onu yap, aynı komutu yeniden çalıştır. Yetmezse bu dosyanın sonundaki tabloya bak.
- Hikâye, ritim ve plan kararında önce `referans/olculer.md` ile `referans/hikaye.md` dosyasına bak.
- `motor/` klasörünü değiştirme. Kendi işin `isler/AD/` içinde durur.
- Bir oturumda bitmeyebilir. Yeni oturumda **Yarım kalan iş** bölümünden başla.

## Yarım kalan iş

Kullanıcı "devam et" dediyse: `python3 toi.py durum AD` çalıştır. Hangi adımda kalındığını ve sıradaki komutu yazar. `isler/AD/notlar.md` varsa oku: kullanıcının beğendiği ve istemediği şeyler orada.

## 1. Kurulum (bir kez)

```bash
python3 kur.py
```

**Görmen gereken:** `KURULUM TAMAM`. `isler/firinci-gece/cikti/bak.jpg` dosyasını aç: fırının önünde elinde ekmek tutan usta görünmeli.

İçinde bitmiş bir örnek iş var: `isler/firinci-gece` (23 saniye; iki oda, iki karakter, sesi zaman ölçmek için bilgisayar sesi). Bir şeyin nasıl yazıldığını merak edersen `isler/firinci-gece/sahne.py` dosyasına bak: bu dosyadaki adımlarla sıfırdan yapıldı.

**Sınamak istersen** hazır videoyu çiz: `python3 toi.py video firinci-gece`. Dört çekirdekli bilgisayarda yaklaşık yarım saat sürer; `DEVAM GEREKİYOR` yazarsa aynı komutu yine çalıştır.

## 2. İşi aç

Ses dosyası varsa (wav, mp3, m4a) ve metni biliyorsan ikisini de ver. Metin, seste söylenen cümlelerin aynısı olmalı, her cümle ayrı satırda.

```bash
python3 toi.py yeni AD --ses SES.wav --senaryo SENARYO.txt
```

- Ses var, metin yok: önce metni kullanıcıdan iste. Vermezse `--senaryo` olmadan aç; altyazılar boş kalır, çekimler duraklamalara göre bölünür.
- Yalnız metin var: `python3 toi.py yeni AD --senaryo SENARYO.txt`. Süreler hece sayısından tahmin edilir, video sessiz olur. Ses gelince `python3 toi.py plan AD --ses SES.wav`.
- Hikâye de yok: `referans/hikaye.md` ile yaz, kullanıcıya onaylat, sonra bu adıma dön.

**Görmen gereken:** `AÇILDI: isler/AD` ve çekim tablosu. Sesin süresiyle tablonun altındaki toplam aynı olmalı.

## 3. Çekim listesini doldur

`isler/AD/cekim-listesi.json` dosyasını aç. Her çekimde üç alanı sen doldurursun:

- `gorunen`: karede ne var, tek cümle. Kim, ne yapıyor, ne tutuyor. Örnek: "Usta ekmeği iki eliyle kapının önüne koyuyor."
- `plan`: `genis` (oda ve ayakta/oturan kişiler), `yuz` (yüz, bel üstü), `el` (el ve tuttuğu eşya), `esya` (yalnız nesne), `ozel` (şema, telefon ekranı, bölünmüş kare). Betik öneri koyar, cümleye uymuyorsa değiştir. Dakikada yaklaşık 18 yüz/bel üstü, 10 geniş, 6 el ve nesne, 1 özel hedefle. Aynı plan arka arkaya gelebilir ama kişi, eylem ya da yön değişsin.
- `fon`: arka plan resminin adı. `referans/fonlar.jpg` dosyasını aç, seç. `python3 toi.py fonlar` her birinin hangi plana uyduğunu yazar. Hikâyenin yeri hazır fonlarda yoksa yeni oda gerekir: 5. adım.

`kare` alanını değiştirebilirsin (25 kare = 1 saniye), ama bir çekime eklediğini komşusundan çıkar: toplam değişmesin.

```bash
python3 toi.py liste AD
```

**Görmen gereken:** `LİSTE TAMAM`. Yeni oda çizilecekse o çekimlerin fonu için "yok" uyarısı kalır, 5. adımda biter. Listeyi kullanıcıya göster; hikâye burada değişirse bir satır değişir, çizimden sonra değişirse saatler gider.

## 4. Karakterleri kur

`isler/AD/sahne.py` dosyasının başındaki `Kisi(...)` satırlarını kendi karakterlerine çevir. Her kişi bir satır; Toi oranı için `yapi="daire"`. Seçenekler ve hazır örnekler: `referans/karakter-tarifi.md`.

```bash
python3 toi.py kisi AD
```

**Görmen gereken:** `isler/AD/cikti/kisi-....jpg`. Her birini aç. Kişiler birbirinden silüet, saç ve kıyafet rengiyle ayrılıyor mu? Kıyafet rengi, duracağı odanın rengiyle aynı olmasın.

## 5. Yeni oda (yalnız hazır fon yetmiyorsa)

```bash
python3 kur.py --oda
cp sablon/oda.py isler/AD/odam.py
python3 toi.py oda AD odam genis --hizli
```

**Görmen gereken:** `isler/AD/cikti/oda-deneme.jpg`: pencereli, raflı bir oda. Sonra `odam.py` içinde eşyayı ve renkleri değiştir, `--hizli` ile bak, beğenince gerçek kareyi çiz. Adım adım: `referans/oda-tarifi.md`.

Blender kurulamıyorsa elindeki herhangi bir 1920x1080 oda resmini `isler/AD/fon/ADI.jpg` olarak koy; kod onu düz fon gibi kullanır.

## 6. Üç çekim çiz, göster

Listeden bir `genis`, bir `yuz`, bir `el` (yoksa `esya`) çekim seç. Her çekim `sahne.py` içinde bir işlevdir: `c03` çekimini `def s_c03(t, T):` çizer. `referans/cekim-tarifi.md` içinde her plan için çalışan örnek var: kopyala, kişiyi, fonu ve pozu değiştir.

```bash
python3 toi.py bak AD c03@0.5        # c03 çekiminin 0,5. saniyesi
python3 toi.py serit AD c03          # çekimin altı anı yan yana: hareket var mı
python3 toi.py denetim AD c01,c02,c03
```

**Görmen gereken:** `TEMİZ` ve üç çekimin resminde istediğin sahne. Resmi açmadan "oldu" deme. Bu üç resmi kullanıcıya göster, onayını al, söylediklerini `isler/AD/notlar.md` dosyasına yaz.

## 7. Kalan çekimler

Aynı şekilde yaz. Her çekimden sonra `bak`, her beş çekimde bir `denetim`. Bir çekimde hata bulursan aynı hata öteki çekimlerde var mı diye hepsine bak.

**Görmen gereken:** `python3 toi.py denetim AD` sonucunda `TEMİZ`. Çizilmemiş çekim kalırsa `taslak` hatası verir.

## 8. Efekt ve müzik

```bash
python3 toi.py ses AD --yeni
```

`isler/AD/ses-plani.json` dosyasını `referans/ses-tarifi.md` ile doldur, sonra karıştır:

```bash
python3 toi.py ses AD
```

**Görmen gereken:** `SES HAZIR`, altında `BAK` satırı yok. `isler/AD/cikti/ses-karisik.wav` dosyasını kullanıcıya dinlet. Kullanıcı efekt ve müzik istemiyorsa ya da verdiği seste zaten müzik varsa bu adımı atla: plan dosyası yoksa ses olduğu gibi kalır.

## 9. Videoyu çıkar

```bash
python3 toi.py video AD
```

Denetler, kareleri çizer, eski kare kalmış mı bakar, sesi ve altyazıyı ekler. Yaklaşık 8 dakikada bir durup `DEVAM GEREKİYOR` yazar: aynı komutu yeniden çalıştır, kaldığı yerden sürer. Bir saniyelik video dört çekirdekte yaklaşık bir dakika ister.

**Görmen gereken:** `BİTTİ` ve iki dosya: `isler/AD/cikti/AD.mp4` (altyazılı), `AD-temiz.mp4` (altyazısız). Toi videolarında ekran altyazısı yoktur: ona en yakın olan temiz dosyadır.

## 10. Göz listesi

```bash
python3 toi.py goz AD
```

`isler/AD/cikti/goz/` içindeki her çekim resmini aç, `goz-formu.md` dosyasında her sorunun sonuna `EVET` ya da `HAYIR` yaz. Her `HAYIR` için ne yapılacağı `GOZ-LISTESI.md` içinde. Düzelt, 9. adımı yeniden çalıştır, formu yeniden çıkar.

```bash
python3 toi.py goz AD --kontrol
```

**Görmen gereken:** `GÖZ LİSTESİ TAMAM`.

## 11. Teslim

Kullanıcıya videoyu ver ve şunları açıkça söyle: neye baktın, neye bakamadın (sesi dinleyemediysen altyazı zamanının tahmin olduğunu), göz listesinde neyi düzelttin. Kullanıcının beğenmediği bir şey olursa `notlar.md` dosyasına ve `referans/hata-defteri.md` içindeki tabloya bir satır ekle.

## Takılınca

| Ne oldu | Ne yap |
|---|---|
| `kurulum yapılmamış` | `python3 kur.py` |
| `sanal ortam açılamadı` | Linux: `sudo apt install python3-venv`. Mac: python.org'daki Python'u kur |
| `python3` yok ya da 3.9'dan eski | python.org'dan 3.12 ya da 3.13 kur, `python3.12 kur.py` ile başlat |
| Paket inmiyor | İnternete bak. Kurum ağıysa ağ yöneticisinin paket adresi gerekir |
| Komut yarıda kesiliyor (süre sınırı) | `python3 toi.py video AD --dakika 3`, sonra aynı komutu tekrar tekrar çalıştır |
| Oda çizimi uzun sürüyor ya da yarıda kesiliyor | Kameraları tek tek çiz: `python3 toi.py oda AD odam genis`, sonra `... yuz`. `GURULTU SILICI YOK` yazıyorsa Blender'ın o sürümü yavaş yolu kullanıyor: blender.org'daki Blender'ı kur ya da `python3 kur.py --oda --bpy` |
| `sahne.py` hata verip duruyor | Hatanın son satırında satır numarası yazar. O satırı düzelt; olmazsa çekimi `sablon/sahne.py` örneğine geri çevir |
| Kişi havada ya da mobilyanın içinde | `python3 toi.py izgara AD FON`: yerin X, Y sayılarını resmin üstüne yazar |
| Kol lastik gibi, `kol uzun` hatası | Bilek noktası omuzdan en çok 208 birim uzakta olsun |
| Denetim temiz ama kare çirkin | Normal: denetim güzelliği görmez. `GOZ-LISTESI.md` |
| Müzik sözü bastırıyor | `ses-plani.json` içinde `muzik.duzey` -23 yap, `python3 toi.py kurgu AD` |
| Kullanıcı eski hâlini istedi | Eski hâline döndür, bir daha sormadan değiştirme, `notlar.md` dosyasına yaz |
