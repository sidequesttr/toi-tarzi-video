# Yapay zekâya yapıştıracağın mesajlar

Klasörü zip'ten çıkar, yapay zekâyı bu klasörün içinde aç, aşağıdakilerden birini yapıştır. KÖŞELİ yerleri doldur.

agy örneği (terminalde, Mac):

```bash
cd ~/Desktop/toi-tarzi-video
agy
```

## 1. Yeni video, ses hazır

```
Bu klasördeki BASLA.md dosyasını baştan sona oku ve adımları sırayla, hiçbirini atlamadan uygula. Yeni işin adı [AD], ses dosyam [SES YOLU], senaryom [SENARYO YOLU ya da metni].
Sohbette başka bir şey bilmen gerekmiyor, her şey dosyalarda yazıyor. Her adımın "Görmen gereken" satırı çıkmadan sonrakine geçme. Çizdiğin kareleri resim olarak aç ve gözünle bak; GOZ-LISTESI.md sorularını her çekim için gerçekten bakarak cevapla. HAYIR varsa düzelt, yeniden bak.
En sonda bana mp4 dosyasının yerini, düzelttiğin şeyleri ve emin olmadığın yerleri yaz.
```

## 2. Yarım kalan işe başka yapay zekâda devam

```
Bu klasördeki BASLA.md dosyasını oku, "Yarım kalan iş" bölümünden başla. İş adı [AD]. Önce `python3 toi.py durum [AD]` çalıştır, orada yazan adımdan devam et. Bitmiş çekimlere dokunma. Bırakırken nerede kaldığını isler/[AD]/notlar.md dosyasına yaz.
```

## 3. Önce sınamak istersen

```
Bu klasördeki BASLA.md dosyasını oku. Yalnız 1. adımı yap: kur.py ile kurulumu yap, sonra `python3 toi.py bak firinci-gece c01@1,c02@1,c09@1` çalıştır ve çıkan resmi bana göster. Hata çıkarsa BASLA.md sonundaki tabloya bak, düzelt, ne yaptığını yaz.
```

## 4. Bir çekimi düzelttirmek

```
Bu klasördeki BASLA.md dosyasını oku. İş adı [AD]. [SANİYE]. saniyedeki çekimde şu olmamış: [NE OLMAMIŞ]. Yalnız o çekimi düzelt, önceki ve sonraki hâlini yan yana göster, sonra videoyu yeniden çıkar.
```
