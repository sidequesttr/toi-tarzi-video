#!/usr/bin/env python3
"""TOI TARZI VİDEO: bütün komutlar buradan.  python3 toi.py KOMUT ...

  isler                         işleri listeler
  fonlar                        hazır fonların listesi (resimli tablo: referans/fonlar.jpg)
  durum AD                      iş hangi adımda, sıradaki komut ne
  izgara AD FON                 fonun üstüne X, Y sayılarını yazar: kişi nereye konacak
  yeni AD --ses X.wav [--senaryo X.txt]   yeni iş açar: çekim listesi, altyazı, çalışan taslak sahne.py
  plan AD [--ses X.wav] [--senaryo X.txt] sesi ya da senaryoyu değiştirir, listeyi yeniden kurar
  liste AD                      çekim listesini yazar, eksik alanları söyler
  kisi AD [KİŞİ]                karakter sayfası çizer
  bak AD cekim@sn[,cekim@sn]    seçilen anları çizer
  serit AD cekim                bir çekimin altı anını yan yana çizer (hareket kontrolü)
  denetim AD [cekim,cekim]      çizim hatalarını arar
  video AD [--taslak]           denetler, çizer, kurar: tek komutla mp4
  ciz AD | bayat AD | kurgu AD  video komutunun üç parçası, tek tek
  efektler                      hazır efekt ve müziklerin adı, örnekleri cikti-ses/ içine
  ses AD [--yeni]               ses-plani.json'daki efekt ve müziği karıştırır, düzeyleri ölçer (video da yapar)
  goz AD                        göz listesi: çekim tabloları ve evet/hayır formu
  goz AD --kontrol              formda boş ya da HAYIR kalan var mı
  olc AD                        kare ölçümü (sahne.py'deki OLC)
  oda AD SET kamera [--hizli]   3D oda çizer, fonu işin fon klasörüne koyar
  sina                          denetimin kendisini sınar"""
import os, sys, subprocess, json, shutil, glob
B = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(B, ".venv", "Scripts", "python.exe") if os.name == "nt" else os.path.join(B, ".venv", "bin", "python3"); M = os.path.join(B, "motor"); KOMUT = "python3 toi.py"
for s in (sys.stdout, sys.stderr): hasattr(s, "reconfigure") and s.reconfigure(encoding="utf-8")
def dur(s): print(s if s.startswith("HATA") else "HATA: " + s); sys.exit(1)
def isler(): return sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(B + "/isler/*/sahne.py"))
def is_yolu(ad):
    ad = os.path.basename(ad.rstrip("/")); y = os.path.join(B, "isler", ad)
    if not os.path.exists(y + "/sahne.py"): dur(f"'{ad}' adlı iş yok. Olanlar: {', '.join(isler()) or 'hiç yok'}")
    return y
def kos(betik, IS=None, *arg, **k):
    e = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1", "PYTHONDONTWRITEBYTECODE": "1"}
    if IS: e["TOI_IS"] = IS
    return subprocess.run([sys.executable, os.path.join(M, betik), *map(str, arg)], env=e, **k).returncode
def yeni(a):
    if not a or a[0].startswith("-"): dur(f"kullanım: {KOMUT} yeni AD --ses SES.wav [--senaryo SENARYO.txt]")
    ad = a[0]; IS = os.path.join(B, "isler", ad)
    if not all(c.isascii() and (c.isalnum() or c in "-_") for c in ad): dur("iş adı yalnız küçük İngilizce harf, rakam ve tire olsun, örnek: kedi-gece")
    if os.path.exists(IS + "/sahne.py"): dur(f"'{ad}' zaten var. Listeyi yenilemek için: {KOMUT} plan {ad}")
    r = a[1:]
    if r and not r[0].startswith("--"): r = ["--ses", r[0]] + (["--senaryo", r[1]] if len(r) > 1 else [])
    os.makedirs(IS + "/fon", exist_ok=True)
    if kos("plan.py", None, IS, *r):
        if not os.path.exists(IS + "/cekim-listesi.json"): shutil.rmtree(IS)
        sys.exit(1)
    s = open(B + "/sablon/sahne.py", encoding="utf-8").read().replace("{AD}", ad); open(IS + "/sahne.py", "w", encoding="utf-8").write(s)
    print(f"\nAÇILDI: isler/{ad}\nSıradaki: isler/{ad}/cekim-listesi.json içinde her çekimin 'gorunen' ve 'fon' alanını doldur (BASLA.md, 3. adım), sonra {KOMUT} liste {ad}")
def liste(IS):
    y = IS + "/cekim-listesi.json"
    if not os.path.exists(y): dur("bu işin cekim-listesi.json dosyası yok (örnek iş için isler/firinci-gece klasörüne bak)")
    try: L = json.load(open(y, encoding="utf-8"))["cekimler"]
    except json.JSONDecodeError as e: dur(f"cekim-listesi.json bozuk: satır {e.lineno}, sütun {e.colno}: {e.msg}. Virgül ve tırnaklara bak")
    kos("plan_tablo.py", IS); F = {os.path.basename(p).rsplit(".", 1)[0] for k in (IS + "/fon", M + "/fon") for p in glob.glob(k + "/*.jpg") + glob.glob(k + "/*.png")}; E = []
    for i, q in enumerate(L):
        if not q["gorunen"]: E.append(f"{q['ad']}: 'gorunen' boş, karede ne olduğunu tek cümleyle yaz")
        if not q["fon"]: E.append(f"{q['ad']}: 'fon' boş ({KOMUT} fonlar)")
        elif q["fon"] not in F: E.append(f"{q['ad']}: '{q['fon']}' adlı fon yok; hazır olanı seç ya da odayı çiz ({KOMUT} oda ...)")
        if q["plan"] not in ("genis", "yuz", "el", "esya", "ozel"): E.append(f"{q['ad']}: plan '{q['plan']}' olamaz; genis, yuz, el, esya ya da ozel (şema, ekran, bölünmüş kare)")
        if not 12 <= q["kare"] <= 112: E.append(f"{q['ad']}: {q['kare']} kare; 12 ile 112 arası olmalı")
        if i > 2 and q["plan"] != "yuz" and all(q["plan"] == L[i - j]["plan"] for j in (1, 2, 3)): E.append(f"{q['ad']}: dört çekimdir aynı plan ({q['plan']}); ölçek değişsin")
        if i and q["gorunen"] and q["gorunen"] == L[i - 1]["gorunen"]: E.append(f"{q['ad']}: bir öncekiyle aynı görüntü; kişi, eylem ya da açı değişsin")
    print("\n" + ("\n".join("EKSİK  " + e for e in E) + f"\n{len(E)} eksik" if E else "LİSTE TAMAM")); return int(bool(E))
def video(IS, a):
    ad = os.path.basename(IS); t = "--taslak" in a; z = [q for q in a if q != "--taslak"]
    if t: print("== taslak: denetim atlanıyor")
    else:
        print("== 1/4 denetim", flush=True)
        if kos("denetim.py", IS): dur("denetim temiz değil. Yukarıdaki her satırı düzelt, sonra aynı komutu yeniden çalıştır. (Yalnız kendin bakacaksan: --taslak)")
    for tur in range(4):
        print("== 2/4 çizim", flush=True); r = kos("ciz.py", IS, *z)
        if r == 3: print(f"\nDEVAM GEREKİYOR: {KOMUT} video {ad}{' --taslak' if t else ''}"); return 3
        if r: return r
        print("== 3/4 kareler güncel mi", flush=True)
        if not kos("bayat.py", IS): break
    else: dur("aynı kare her çizimde farklı çıkıyor. sahne.py içinde rastgele sayı varsa tohum ver: np.random.RandomState(3)")
    print("== 4/4 kurgu", flush=True); T = ["--taslak"] if t else []
    if kos("kurgu.py", IS, *T): return 1
    if not t: kos("kurgu.py", IS, "--temiz"); kos("video_kontrol.py", None, f"{IS}/cikti/{ad}-temiz.mp4"); print(f"\nBİTTİ. Sıradaki: {KOMUT} goz {ad}")
    return 0
def oda(IS, a):
    hizli = "--hizli" in a; a = [q for q in a if q != "--hizli"]
    if len(a) < 2: dur(f"kullanım: {KOMUT} oda AD SET kamera[,kamera] [--hizli]")
    s = next((y for y in (os.path.join(IS, a[0] + ".py"), os.path.join(B, "setler", a[0] + ".py")) if os.path.exists(y)), None)
    if not s: dur(f"'{a[0]}.py' seti ne işin klasöründe ne setler/ içinde var")
    sys.path.insert(0, B); import kur; bpy = os.path.join(B, ".venv-oda", "bin", "python3"); bl = kur.blender(); on = "on" in a[2:]; C = IS + ("/cikti/oda-deneme" if hizli else "/cikti/oda"); shutil.rmtree(C, ignore_errors=True); os.makedirs(C); arg = [C, a[1]] + (["12", "40"] if hizli else [q for q in a[2:] if q.isdigit()] or ["48"]) + (["on"] if on else [])
    if os.path.exists(bpy): k = [bpy, s, *arg]
    elif bl: k = [bl, "-b", "--python-exit-code", "1", "--python", s, "--", *arg]
    else: dur("3D oda için Blender yok. Önce: python3 kur.py --oda   (ya da hazır fon kullan)")
    print("Oda çiziliyor (kamera başına", "birkaç saniye)" if hizli else "bir iki dakika ya da daha uzun)", flush=True); L = C + "/kayit.txt"
    with open(L, "w") as f: r = subprocess.run(k, env={**os.environ, "PYTHONPATH": M, "PYTHONDONTWRITEBYTECODE": "1"}, stdout=f, stderr=subprocess.STDOUT).returncode
    if os.path.exists(C + "/gurultulu"): print("GURULTU SILICI YOK: bu Blender yavaş yolu kullandı. Hızlısı: python3 kur.py --oda --bpy")
    if r: print("".join(open(L, errors="replace").readlines()[-15:])); dur("oda çizilemedi, yukarıdaki son satırlara bak")
    return kos("oda_al.py", IS, C, a[1], *(["hizli"] if hizli else []), *(["on"] if on else []))
def durum(IS):
    ad = os.path.basename(IS); y = IS + "/cekim-listesi.json"; F = glob.glob(IS + "/cikti/kare/*.png"); mp4 = f"{IS}/cikti/{ad}.mp4"; form = IS + "/cikti/goz/goz-formu.md"
    if os.path.exists(IS + "/notlar.md"): print(f"Önce oku: isler/{ad}/notlar.md\n")
    if os.path.exists(y):
        L = json.load(open(y, encoding="utf-8"))["cekimler"]; s = open(IS + "/sahne.py", encoding="utf-8").read(); bos = [q["ad"] for q in L if not q["gorunen"] or not q["fon"]]; ciz = [q["ad"] for q in L if f"\ndef s_{q['ad']}(" not in s]; n = sum(q["kare"] for q in L)
        print(f"{len(L)} çekim, {n} kare. Listesi eksik: {', '.join(bos) or 'yok'}. Çizimi yazılmamış: {', '.join(ciz) or 'yok'}. Hazır kare: {len(F)}")
        if bos: print(f"SIRADAKİ: BASLA.md 3. adım, {KOMUT} liste {ad}"); return 0
        if ciz: print(f"SIRADAKİ: BASLA.md {'4. ya da 6' if len(ciz) == len(L) else '7' if len(L) - len(ciz) >= 3 else '6'}. adım, ilk çizilmemiş çekim {ciz[0]}"); return 0
    if not os.path.exists(mp4) or os.path.getmtime(mp4) < os.path.getmtime(IS + "/sahne.py"): print(f"SIRADAKİ: {KOMUT} video {ad}"); return 0
    if not os.path.exists(form): print(f"SIRADAKİ: {KOMUT} goz {ad}"); return 0
    r = kos("goz.py", IS, "--kontrol"); print("SIRADAKİ:", "BASLA.md 10. adım, formdaki satırlar" if r else "BASLA.md 11. adım, teslim"); return 0
def main():
    a = sys.argv[1:]; k = a[0] if a else "yardim"; r = a[1:]
    if k in ("yardim", "-h", "--help", "help"): print(__doc__); return 0
    if k == "isler": print("\n".join(isler())); return 0
    if not os.path.exists(V) and not os.environ.get("TOI_ORTAMSIZ"): dur("kurulum yapılmamış. Önce: python3 kur.py")
    if os.path.exists(V) and os.path.abspath(sys.prefix) != os.path.join(B, ".venv"): return subprocess.run([V, os.path.abspath(__file__), *a]).returncode
    if k == "yeni": return yeni(r)
    if k == "fonlar": return kos("fonlar.py")
    if k == "efektler": return kos("ses.py", None, "--ornekler")
    if k == "sina": return kos("denetim_sinama.py")
    TEK = dict(denetim="denetim.py", ciz="ciz.py", bayat="bayat.py", kurgu="kurgu.py", olc="olc_kare.py", bak="bak.py", serit="bak.py", kisi="bak.py", goz="goz.py", izgara="fonlar.py", ses="ses.py")
    if k not in TEK and k not in ("plan", "liste", "video", "oda", "durum"): dur(f"'{k}' diye komut yok. Hepsi: {KOMUT} yardim")
    if not r: dur(f"iş adı gerekli: {KOMUT} {k} AD. İşler: {', '.join(isler())}")
    IS = is_yolu(r[0]); r = r[1:]
    if k == "durum": return durum(IS)
    if k == "plan": return kos("plan.py", None, IS, *r)
    if k == "liste": return liste(IS)
    if k == "video": return video(IS, r)
    if k == "oda": return oda(IS, r)
    return kos(TEK[k], IS, *([k] if TEK[k] == "bak.py" else []), *r)
if __name__ == "__main__": sys.exit(main())
