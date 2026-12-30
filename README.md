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

## Claude Code skill'i olarak kullanmak

Klasörün kendisi bir skill'dir. Her projeden çağrılabilmesi için skill klasörüne bağla (depo klasörünün içinde çalıştır):

```bash
mkdir -p ~/.claude/skills && ln -s "$PWD" ~/.claude/skills/toi-tarzi-video
```

## Klasör Yapısı

- `BASLA.md` — Adım adım kullanım kılavuzu
- `SKILL.md` / `AGENTS.md` — Yapay zekâ araçları için skill tanımı
- `GOZ-LISTESI.md` — Her çekim için görsel kalite kontrol listesi
- `MESAJLAR.md` — Hazır yönlendirme mesajları
- `kur.py` / `toi.py` — Kurulum ve ana komut aracı
- `motor/` — 2D karakter çizimi, el pozları, kamera, denetim ve kurgu motoru (+ hazır fonlar)
- `referans/` — Ölçü, hikâye, kanal, oda, karakter ve çekim rehberleri
- `referans/analiz/` — En çok izlenen beş videonun sahne sahne dökümü ve 3.462 çekimin ölçüsü
- `setler/` / `sablon/` — Hazır şablonlar
- `isler/uc-saniye/` — Baştan sona seslendirilmiş 41 saniyelik özgün film (31 çekim, üç karakter)
- `isler/golge-once/` — Toi oranlı karakter ve özel planlarla 21 saniyelik örnek
- `isler/firinci-gece/` — Özgün örnek proje (iki oda, iki karakter)

## Kullanım Notları

- **Kurmadan önce kontrol et:** İndirdiğin her kod gibi, çalıştırmadan önce içeriğini inceleyebilirsin.
- **Kopya yok:** Tarzı kullanırken kendi hikâyeni, adını ve karakter tasarımını oluştur.
- Hazırlayan: **Sidequest** (`@sidequesttr`)
