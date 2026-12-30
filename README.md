# Toi tarzı animasyon videosu nasıl yapılır?

![Üç saniye filminden kareler](referans/gorsel/uc-saniye.jpg)

Bu kareler [bu videodan](https://www.youtube.com/watch?v=6HUjjCMWsew). Aynı araçla kendi hikâyeni filme çevirebilirsin. Çizim bilmen gerekmez, kod yazmayı yapay zekâ üstlenir.

**Kısaca iş bölümü:**

| Sen | Yapay zekâ ve bu klasör |
|---|---|
| Fikri bulursun | Senaryoyu birlikte yazar |
| Sesi hazırlarsın | Sese göre sahneleri böler |
| Bakıp "olmuş" ya da "olmamış" dersin | Karakterleri ve sahneleri çizer, videoyu çıkarır |

**Yol:** Kurulum → Fikir → Senaryo → Ses → Sahne listesi → Karakterler → İlk 3 sahne → Kalan sahneler → Video → Son kontrol

---

## Başlamadan önce

Üç şey lazım:

1. **Bilgisayar.** Mac, Windows ya da Linux. (Mac'te denendi. Windows'ta takılırsan aşağıdaki [Takılırsan](#takılırsan) bölümüne bak.)
2. **Python 3.9 ya da yenisi.** [python.org/downloads](https://www.python.org/downloads/) adresinden indir, kur. Windows'ta kurarken **"Add Python to PATH"** kutusunu işaretle.
3. **Bilgisayarında komut çalıştırıp resim açabilen bir yapay zekâ.** Biz [Claude Code](https://claude.com/claude-code) kullandık. Normal sohbet penceresi yetmez, çünkü dosyalarına erişemez. Ücreti ve kullanım sınırı seçtiğin araca göre değişir.

Resim ya da video üreten ayrı bir servise para vermen gerekmez. Bütün çizim kendi bilgisayarında yapılır.

---

## 1. İndir ve kur

**İndir:** Bu sayfanın üstündeki yeşil **Code** düğmesine bas, **Download ZIP** de, zip'i aç. Git biliyorsan:

```bash
git clone https://github.com/sidequesttr/toi-tarzi-video.git
```

**Kur:** Terminali aç, klasörün içine gir ve şunu çalıştır:

```bash
python3 kur.py
```

Windows'ta `python3` yerine `py` yaz: `py kur.py`. Aşağıdaki bütün komutlarda da böyle.

✅ **Görmen gereken:** `KURULUM TAMAM` yazısı. `isler/firinci-gece/cikti/bak.jpg` resmini aç, fırının önünde bir usta görünmeli.

**Sonra** yapay zekânı bu klasörün içinde aç. Bundan sonraki adımlarda hazır mesajları ona yapıştıracaksın.

---

## 2. Fikrini bul

Bu tarzın bütün hikâyeleri tek bir soruyla başlar: **"Ya ... olsaydı?"**

Dört satırı doldur:

| Soru | Bizim filmde |
|---|---|
| Ya ne olsaydı? | Ya söylediğin her yalan üç saniye sonra gerçek olsaydı? |
| Kuralı ne? | Yalan gerçek olur, geri alınmaz |
| Kahraman aslında ne istiyor? | Dedesinin gönlünü almak |
| Sonda ne ters dönüyor? | Bu güç ona dedesinden geçmiş |

Son satırı dolduramıyorsan fikir daha hazır değil. Biraz daha düşün.

**Yapay zekâya yapıştır:**

```
referans/hikaye.md dosyasını oku. Bana "Ya ... olsaydı?" ile başlayan 5 özgün fikir ver.
Her biri için kuralı, kahramanın asıl isteğini ve sondaki ters köşeyi yaz.
Toi'nin var olan videolarına benzemesin.
```

---

## 3. Senaryoyu yaz

İlk filmin **30-45 saniye** olsun. Kısa film hem çabuk biter hem de nasıl yapıldığını öğretir.

- Her cümle ayrı satırda dursun.
- Cümleler kısa olsun, 7-8 kelimeyi pek geçmesin.
- "Sen" diye anlat: "Defterini açıyorsun."
- Olay ilk 8 saniyede belli olsun.
- En çok 3 kişi, en çok 2 yer kullan.

Bizim senaryonun başı:

```
Ya söylediğin her yalan üç saniye sonra gerçek olsaydı?
Deden sana hep "en akıllı torunum" der.
Annen soruyor: "Ödevini bitirdin mi?"
"Bitirdim" diyorsun.
Bir, iki, üç.
Defter kendi kendine doluyor.
```

Tamamı burada: [isler/uc-saniye/senaryo.txt](isler/uc-saniye/senaryo.txt)

**Yapay zekâya yapıştır:**

```
Şu fikri seçtim: [FİKRİN]. referans/hikaye.md kurallarına göre 40 saniyelik bir senaryo yaz.
Her cümle ayrı satırda olsun. Ben onaylayınca senaryo.txt olarak bu klasöre kaydet.
```

Senaryoyu yüksek sesle oku. Dilin takılıyorsa cümleyi değiştir. **Ses hazırlandıktan sonra metni değiştirmek zahmetlidir, şimdi bitir.**

---

## 4. Sesi hazırla

İki yoldan birini seç.

**A) Kendi sesin:** Sessiz bir odada telefonunla kaydet. wav, mp3 ya da m4a olur.

**B) Yapay ses (biz bunu yaptık):**

1. [Google AI Studio konuşma sayfasını](https://aistudio.google.com/generate-speech) aç, Google hesabınla gir.
2. Ses olarak **Puck** seç. Neşeli ve hızlı bir ses. Başkasını da deneyebilirsin.
3. Senaryonu yapıştır.
4. Stil için şuna benzer bir şey yaz: "Hızlı, samimi ve esprili anlat."
5. Üret, **baştan sona dinle**, beğenmezsen yeniden üret.
6. Beğendiğini indir.

Google sayfayı ya da kullanım sınırlarını değiştirebilir, düğmelerin yeri farklı olabilir.

Ses dosyanı `ses.wav` adıyla (mp3 ise `ses.mp3`) bu klasöre koy. **Seste söylenenle `senaryo.txt` aynı olmalı.**

---

## 5. Sahne listesini çıkar

Film kısa kısa sahnelere bölünür. Biri ortalama 1,5 saniye sürer. Bizim 41 saniyelik filmde 31 sahne var.

**Yapay zekâya yapıştır** (`benim-filmim` yerine kendi adını yaz: küçük harf, Türkçe harf ve boşluk yok):

```
BASLA.md dosyasını oku. Yeni işin adı benim-filmim, sesim ses.wav, senaryom senaryo.txt.
Yalnız 2. ve 3. adımı yap: işi aç, sahne listesini doldur, bana göster ve dur.
```

Sana şuna benzer bir tablo gelir:

| Sahne | Süre | Cümle | Ne görünür |
|---|---|---|---|
| c01 | 1,1 sn | Ya söylediğin her yalan üç | Çocuk mutfakta, boş elini öne uzatmış |
| c02 | 1,6 sn | saniye sonra gerçek olsaydı? | Avucunda bir anda kocaman bir pasta beliriyor |

✅ **Görmen gereken:** `LİSTE TAMAM` yazısı.

Tabloyu oku, filmi kafanda oynat. Beğenmediğin sahneyi şimdi söyle. Burada düzeltmek bir cümle, çizimden sonra düzeltmek saatler ister.

---

## 6. Karakterleri kur

![Karakter sayfası örneği](referans/gorsel/karakter.jpg)

Her karakter için dört şeye karar ver:

- **Yaş:** çocuk, yetişkin, yaşlı
- **Saç:** kel, kısa, kıvırcık, uzun, topuz...
- **Kıyafet ve tek bir ana renk**
- **Akılda kalan tek işaret:** gözlük, bıyık, şapka...

Herkesin rengi farklı olsun. Kıyafet, arkadaki odayla aynı renk olmasın.

**Yapay zekâya yapıştır:**

```
BASLA.md 4. adımı yap. Karakterlerim:
- Deniz: çocuk, kıvırcık koyu saç, mor kapüşonlu
- Dede: yaşlı, kel, beyaz bıyık, gözlük, bordo hırka
Karakter sayfalarını çiz, bana göster ve dur.
```

> Toi'nin mavi kapüşonlu kel çocuğunu kullanma. Kendi karakterini yarat.

---

## 7. Önce yalnız 3 sahne çizdir

En önemli adım bu. Bütün filmi birden çizdirme.

**Yapay zekâya yapıştır:**

```
BASLA.md 6. adımı yap: bir geniş, bir yüz, bir el ya da eşya sahnesi çiz.
Resimleri önce kendin aç ve bak, sonra bana göster ve dur.
```

Resimlere bakarken kendine sor:

- Bir saniyede ne olduğu anlaşılıyor mu?
- Yüzdeki duygu cümleye uyuyor mu?
- Eller düzgün mü?
- Kişi arkadaki odadan kolayca ayrılıyor mu?

Beğenmediğini açık söyle. "Güzel olmamış" yerine **"Dede çok küçük, yüzü de kızgın duruyor, gülsün"** de.

---

## 8. Kalan sahneleri çizdir

**Yapay zekâya yapıştır:**

```
Üç sahneyi beğendim. BASLA.md 7. adımı yap, kalan bütün sahneleri aynı tarzda çiz.
Her sahneyi resim olarak açıp bak, hatalıysa düzelt.
```

En uzun süren adım budur. Yarıda kalırsa sorun değil, şunu yaz:

```
BASLA.md dosyasını oku, "Yarım kalan iş" bölümünden başla. İş adı: benim-filmim.
```

✅ **Görmen gereken:** `TEMİZ` yazısı.

---

## 9. Videoyu çıkar

```bash
python3 toi.py video benim-filmim
```

Her saniye için yaklaşık 1 dakika bekle. 40 saniyelik film aşağı yukarı 40 dakika sürer, hızlı bilgisayarda daha kısa.

`DEVAM GEREKİYOR` yazarsa hata değildir. Aynı komutu yeniden çalıştır, kaldığı yerden sürer.

✅ **Görmen gereken:** `BİTTİ` yazısı ve `isler/benim-filmim/cikti/` içinde iki dosya:

- `benim-filmim.mp4`: altyazılı
- `benim-filmim-temiz.mp4`: altyazısız

---

## 10. Son kontrol ve yükleme

Videoyu baştan sona iki kez izle: bir kez sesli, bir kez sessiz.

Olmayan bir yer varsa saniyesiyle söyle:

```
İş adı benim-filmim. 12. saniyedeki sahnede fil çok küçük kalmış.
Yalnız o sahneyi düzelt, önceki ve sonraki hâlini göster, sonra videoyu yeniden çıkar.
```

Araç müzik ve ses efekti **eklemez**. İstersen CapCut gibi bir programda `-temiz.mp4` dosyasının üstüne ekle. Müziğin kullanım hakkına dikkat et.

Başlık ve kapak için: [referans/kanal.md](referans/kanal.md)

---

## Takılırsan

| Ne oldu? | Ne yap? |
|---|---|
| `python3` bulunamadı | Python'u kur, terminali kapatıp aç. Windows'ta `py` yaz |
| `kurulum yapılmamış` | `python3 kur.py` |
| `DEVAM GEREKİYOR` | Aynı komutu yeniden çalıştır |
| Nerede kaldığımı unuttum | `python3 toi.py durum benim-filmim` sıradaki adımı yazar |
| Yapay zekâ bakmadan "oldu" diyor | "Resmi aç, ne gördüğünü tek tek yaz" de |
| Hikâyemin yeri hazır odalarda yok | "BASLA.md 5. adımı yap, yeni oda çiz" de. Bunun için ücretsiz [Blender](https://www.blender.org/download/) gerekir |
| Başka bir hata çıktı | Hatanın tamamını yapay zekâya yapıştır. [BASLA.md](BASLA.md) sonunda daha uzun bir tablo var |

---

## Sık sorulanlar

**Hiç kod bilmiyorum, yapabilir miyim?**
Evet. Kodu yapay zekâ yazar. Sen fikri verir, sonuca bakar ve düzelttirirsin.

**Yapay zekâ olmadan olur mu?**
Olur ama sahneleri Python ile kendin yazarsın. [BASLA.md](BASLA.md) dosyasını sırayla izle, örnek için [sahne.py](isler/uc-saniye/sahne.py) dosyasına bak.

**Toi'nin videosunun aynısını yapabilir miyim?**
Hayır. Tarz ve ritim serbest; karakteri, hikâyesi, replikleri ve kapağı onun. Kendi hikâyeni yap.

**Claude Code'da her yerden çağırabilir miyim?**
Evet, bu klasör aynı zamanda bir skill. Mac ve Linux'ta klasörün içindeyken bir kez çalıştır:

```bash
mkdir -p ~/.claude/skills && ln -s "$PWD" ~/.claude/skills/toi-tarzi-video
```

Sonra "Toi tarzı video yapalım" demen yeter.

---

## Merak edenler için

- [isler/uc-saniye](isler/uc-saniye): bu filmin senaryosu, sesi, sahne listesi ve kodu
- [referans/olculer.md](referans/olculer.md): en çok izlenen 5 Toi videosundan çıkan ölçüler (3.462 çekim)
- [referans/hikaye.md](referans/hikaye.md): hikâye kurma rehberi
- [GOZ-LISTESI.md](GOZ-LISTESI.md): sahnelere bakarken sorulacak sorular

Hazırlayan: **Sidequest** ([@sidequesttr](https://www.youtube.com/@sidequesttr))
