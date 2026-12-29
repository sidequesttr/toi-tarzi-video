# Hata defteri

Görülen her hata bir satır. Yeni bir hata görünce: (1) aynı hata öteki çekimlerde var mı bak, hepsini düzelt; (2) buraya bir satır yaz; (3) kullanıcı bir çizimin eski hâlini istediyse eskiyi geri koy ve bir daha sormadan değiştirme.

## Denetimin yakaladıkları

| Denetim ne yazar | Neden | Çözüm |
|---|---|---|
| `taslak` | Çekim daha çizilmemiş | `sahne.py` içine `def s_cNN(t, T):` yaz |
| `kol uzun` | Bilek omuzdan çok uzak | Eşyayı kişiye yaklaştır; bilek omuza en çok 208 birim |
| `dirsek katlanmış` | Bilek omzun dibinde | Bileği 80 birimden uzağa al; aşağı sarkan kolda y 140-200 olsun |
| `el kopuk` | El, kolun bittiği yerde değil | Eli `Kisi.kol` ya da `sol=`, `sag=` çizsin, ayrıca `el` çağırma |
| `kafa kesik` | Kafa kadraj kenarında | `x`, `y` ya da `o` değiştir: ya tam görünsün ya bilerek yarım |
| `oturmuyor` | Oturan kişi `otur` ile çizilmemiş | `KISI.otur(c, K, X, Y, oturak, ...)`, çekim adı `OTURAN` içinde |
| `telefon yatay` | Telefon yan yatmış | Telefon dik; içindeki sahne dik kareye göre dizilir |
| `boş bakış` | `bak` verilmemiş | `bak=(x, y)`, en az biri ±.3 |
| `gözler fal taşı` | Kapak hep açık | `kapak=.32`; şaşırdığı an `ayik=1` |
| `yüz örtülü` | Eşya yüzün önünde | Eşyayı küçült ya da indir: üstü çenenin altında |
| `çift nesne`, `sıçrama` | Aynı nesne iki kez ya da yer atlıyor | Tek işlev çizsin; uçuş, elin bıraktığı yerden başlasın. Hikâyede gerçekten iki tane varsa `sahne.py` içine `COKLU = {"ekmek"}` yaz |
| `tek tip el` | Hep aynı poz | `referans/pozlar.jpg`; en az 5 poz |
| `ön plan boş` | Önde flu şey yok | Çekimlerin üçte birinde `on=` ver |
| `onaylı parça` | Kullanıcının seçtiği çizim değişmiş | Geri al. Yalnız kullanıcı isterse değişir |
| `çalışmıyor` | Kod hatası | Yazan satır numarasına git |

## Yalnız gözle görülenler

| Belirti | Çözüm |
|---|---|
| Fırlatan kol hemen göğse katlanıyor | Kol hedefe uzanmış kalsın, el açık, sonra insin |
| Hızlı harekette soluk kopyalar | Nesne bir yerden ötekine atlıyor: `git()` ile sürekli götür |
| Kafa dönerken yüz bozuluyor | `yaw` ±.6'yı geçmesin, dönerken göz kırptır |
| Oturan kişi masanın arkasında belden kesik | Bacağı da çiz ya da kadrajı daralt |
| Puan 100 ama kullanıcı beğenmiyor | Puan yalnız fon, çizgi ve rengi ölçer; göz listesi ve kullanıcı esastır |
| Ses yok ya da başka ses var | `python3 toi.py video AD` sonundaki ses satırına bak |
