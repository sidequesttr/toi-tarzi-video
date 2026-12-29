# Göz listesi

Bilgisayarın denetimi çizim hatasını bulur, güzelliği bulamaz. Bu yüzden her çekime gözle bakılır.

1. `python3 toi.py goz AD` çalıştır. `isler/AD/cikti/goz/` içine her çekimin resmi ve `goz-formu.md` çıkar.
2. Her çekimin resmini AÇ ve bak. Görmediğin çekime cevap yazma.
3. Formdaki her satırın sonuna yalnız `EVET` ya da `HAYIR` yaz. Emin değilsen `HAYIR` yaz.
4. Her `HAYIR` için aşağıdaki "Hayır ise" sütunundakini yap, videoyu yeniden çiz, formu yeniden çıkar.
5. `python3 toi.py goz AD --kontrol` "GÖZ LİSTESİ TAMAM" diyene kadar bitmedi.

`EVET` her zaman iyi demektir. "Plan" sütunu sorunun hangi çekimlerde sorulacağını söyler: hepsi, genis, yuz, el, esya, film (videonun bütünü için bir kez).

| No | Plan | Soru | Hayır ise |
|---|---|---|---|
| G1 | hepsi | Resme bir saniye bakınca kimin ne yaptığı belli mi? | Kadrajı sadeleştir, asıl şeyi büyüt, gerisini çıkar |
| G2 | hepsi | Kafa, el ve asıl eşya kadrajın içinde mi, yanlışlıkla kesilen yer yok mu? | x, y ya da o (büyüklük) değerini değiştir |
| G3 | hepsi | Kişi ya da eşya arka plandan kolayca ayrılıyor mu (aynı renkte erimiyor mu)? | Kıyafet rengini ya da fonu değiştir |
| G4 | hepsi | Üç an birbirinden farklı mı, yani çekimde bir şey hareket ediyor mu? | Bakışı, kaşı, kafa eğimini ya da eli `git()` ile oynat |
| G5 | hepsi | Üç anın üçünde de çizgiler temiz mi: açık kalan yer, üst üste binen çift çizgi, havada duran parça yok mu? | Parçanın çizilme sırasını ve ucunu düzelt |
| Y1 | yuz | Kafa kadraj yüksekliğinin yarısından büyük mü (bel üstü planda üçte birinden büyük mü)? | `o` değerini artır: yüz 3,0-3,6, bel üstü 2,0-2,4 |
| Y2 | yuz | Göz bebekleri baktığı kişiye ya da eşyaya dönük mü? | `bak=(x, y)` ver: sağ +x, aşağı +y |
| Y3 | yuz | Yüzdeki duygu o an söylenen cümleye uyuyor mu? | `agiz`, `kas`, `kapak` değiştir |
| Y4 | yuz | Kafa hafif eğik ya da dönük mü (dimdik ve tam karşıdan değil mi)? | `a` ±4-9, `yaw` ±.2-.6 |
| Y5 | yuz | Kaş, gözlük, bıyık ve saç yüzün içinde ve doğru yerde mi? | yaw en çok .6 olsun, pitch'i küçült |
| Y6 | yuz | Arka plan flu, yüz net mi? | Yüz fonu seç ya da `kes=(1.7, 0, 60)` kullan |
| E1 | el | Elde bir başparmak ve en çok dört parmak mı görünüyor? | Hazır pozlardan birini kullan |
| E2 | el | Başparmak doğru yanda mı (el sana kendi elin gibi geliyor mu)? | `ayna=-1` dene |
| E3 | el | El eşyayı gerçekten tutuyor ya da eşyaya değiyor mu, arada boşluk ya da iç içe geçme yok mu? | Eşyayı avuca kaydır; parmak önde kalacaksa eşyayı `esya`, önde duracaksa `ustte` ile çiz |
| E4 | el | Bilek ve kol kadrajın dışına kadar devam ediyor mu (el kesik durmuyor mu)? | Bileği kenara yaklaştır ya da `o` değerini artır |
| E5 | el | Elin rengi ve kolun kıyafeti o kişinin geniş çekimdeki hâliyle aynı mı? | Aynı `Kisi` ile çiz |
| N1 | genis | Ayaklar yere basıyor ve ayağın altında gölge var mı? | `python3 toi.py izgara AD fon` ile X, Y'yi kontrol et |
| N2 | genis | Kişilerin boyu odadaki eşyaya göre doğru mu (yetişkin kapı ve dolapla, çocuk masayla orantılı mı)? | Y değerini ya da `boy`u düzelt |
| N3 | genis | Hiçbir kişi mobilyanın içinden geçmiyor mu? | X, Y'yi boş yere al; mobilya önde kalacaksa `_on` katmanı kullan |
| N4 | genis | Kollar gövdeye bağlı, dirsekler doğal yöne bükük mü? | Bilek noktasını gövdeye yaklaştır ya da dirsek noktasını kendin ver |
| N5 | genis | İki kişi varsa birbirlerine ya da aynı şeye bakıyorlar mı? | İkisine de `bak` ve `yaw` ver |
| N6 | genis | Oda yaşanan yer gibi mi: en az üç eşya, bir ışık lekesi, gölgeler? | Başka fon seç ya da odaya eşya ekle |
| S1 | esya | Eşyanın ne olduğu yazı okumadan anlaşılıyor mu? | Biçimi büyüt, ayırt eden parçasını öne al |
| S2 | esya | Eşyanın koyu dış çizgisi, bir gölge tonu ve bir parlak lekesi var mı? | `c.sekil(..., golge=...)` ve küçük beyaz leke ekle |
| F1 | film | Yan yana gelen hiçbir iki çekim aynı büyüklükte değil mi? | Birini yakınlaştır ya da el/eşya planı yap |
| F2 | film | Aynı kişi bütün çekimlerde aynı saç, kıyafet ve renkte mi? | Kişiyi bir kez tanımla, her yerde onu kullan |
| F3 | film | Altyazı hiçbir yüzün ya da elin üstüne gelmiyor mu? | Altyazı 900-985 arasındaki şeritte durur. Kişiyi küçült (`o`) ya da elleri ve eşyayı yukarı al |
| F4 | film | Ekrandaki olay, o an altyazıda yazanla aynı mı? | Çekimi doğru cümleye taşı |
| F5 | film | Resimler, videonun ilk 5 saniyesinde merak uyandıran bir şey gösteriyor mu? | İlk iki çekime olayı koy, tanıtım koyma |
| F6 | film | Bütün karakterler ve sahneler senin uydurduğun şeyler mi (bilinen bir çizgi film kişisine benzemiyor mu)? | Saç, şapka, renk ve kıyafeti değiştir |
