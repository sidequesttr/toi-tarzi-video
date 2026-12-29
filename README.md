# toi-tarzi-video

Ses ya da senaryodan **2D karakterli, 3D fonlu** animasyon videoları üreten açık kaynak Python/Blender skill paketi. Resim ya da video üreten ücretli bir yapay zekâ servisi gerekmez; tüm çizim, denetim ve montaj kendi bilgisayarında çalışır.

## Hızlı Kurulum

1. Depoyu indir ve klasörün içine gir:
   ```bash
   git clone https://github.com/unalkoseoglu/toi-tarzi-video.git
   cd toi-tarzi-video
   ```
2. Kurulumu çalıştır (Python 3.9+, yönetici şifresi istemez, `.venv` kurar ve `firinci-gece` örneğinden deneme karesi çizer):
   ```bash
   python3 kur.py
   ```
3. Kendi projeni yapmak için **`BASLA.md`** dosyasını sırayla takip et (ya da kod çalıştırıp görsel açabilen yapay zekâna okut).

> **Yeni 3D oda çizdirmek için:** `python3 kur.py --oda` (hazır odalarla çalışacaksan gerekmez; Blender 4/5 veya Python 3.13 + `bpy` kullanır).

## Klasör Yapısı

- `BASLA.md` — Adım adım kullanım kılavuzu
- `SKILL.md` / `AGENTS.md` — Yapay zekâ araçları için skill tanımı
- `GOZ-LISTESI.md` — Her çekim için görsel kalite kontrol listesi
- `MESAJLAR.md` — Hazır yönlendirme mesajları
- `kur.py` / `toi.py` — Kurulum ve ana komut aracı
- `motor/` — 2D karakter çizimi, el pozları, kamera, denetim ve kurgu motoru (+ hazır fonlar)
- `referans/` — Ölçü, oda, karakter ve çekim rehberleri
- `setler/` / `sablon/` — Hazır şablonlar
- `isler/firinci-gece/` — Özgün örnek proje (iki oda, iki karakter)

## Kullanım Notları

- **Kurmadan önce kontrol et:** İndirdiğin her kod gibi, çalıştırmadan önce içeriğini inceleyebilirsin.
- **Kopya yok:** Tarzı kullanırken kendi hikâyeni, adını ve karakter tasarımını oluştur.
- Hazırlayan: **Sidequest** (`@sidequesttr`)
