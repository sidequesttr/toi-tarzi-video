"""Çizim denetimi: kareleri çizmeden, her çekimde kişilerin, kolların, ellerin ve eşyaların YERİNİ okur; bilinen hataları arar.
python3 toi.py denetim IS [cekim,cekim]     hata varsa çıkış kodu 1. Çizimden önce çalışır; denetim geçmeden video çıkmaz.
Her kural referans/hata-defteri.md'deki bir hatadan doğdu. Yeni bir hata görülürse: deftere yaz, buraya kural ekle, bozuk hâlinde yakaladığını göster."""
import sys, os, re, math, inspect, json, hashlib, collections, multiprocessing, cv2, numpy as np
A = [a for a in sys.argv[1:] if not a.startswith("-")]
import cizer, ortak
from isyukle import S, C, CIKTI, damga
for ad in ("sekil", "dolgu", "cizgi"): setattr(cizer.Tuval, ad, lambda s, *a, **k: None)  # boya yok, yalnız yer: 100 kat hızlı
S.flu = ortak.flu = lambda a, s: a
BOS = {4: np.zeros((ortak.H, ortak.W, 4), np.float32), 3: np.zeros((ortak.H, ortak.W, 3), np.float32)}
S.fon = ortak.fon = lambda ad, tur=None: BOS[4 if ad.endswith("_on") else 3]  # fon resmi gerekmez, yalnız kameranın .json dosyası gerekir
ONAYLI = {"kron_el": "4abcbe749b"}  # kullanıcının seçtiği parçalar: yalnız onun isteğiyle değişir, sonra buradaki özet yenilenir
UST_KOL, ON_KOL, TOPLAM, DIRSEK = 150, 145, 262, 38   # kafa yarıçapı 100 iken; kısalma serbest (kameraya dönük kol), uzama yasak
W, H, FPS = ortak.W, ortak.H, ortak.FPS; TX, TW, TH = getattr(S, "TEL_X", 940), getattr(S, "TEL_W", 451), getattr(S, "TEL_H", 780); ESYA = ("ayi", "nesne"); HATA, NOT = [], []
def oku(f, t, T): L = cizer.DEFTER["acik"] = []; cizer.DEFTER["katman"] = ""; f(t, T); cizer.DEFTER["acik"] = None; return L
def hata(ad, kural, soz): HATA.append((ad, kural, soz))
def denetle(ad, f, n):
    T = n / FPS; tt = np.linspace(.12, .94, 7) * T; R = [oku(f, t, T) for t in tt]; hepsi = [k for r in R for k in r]; bul = lambda tur, r=None: [k for k in (hepsi if r is None else r) if k["tur"] == tur]
    # 1 kol boyu ve dirsek
    for k in bul("kol"):
        if k["ust"] > UST_KOL or k["on"] > ON_KOL or k["ust"] + k["on"] > TOPLAM: hata(ad, "kol uzun", f"üst {k['ust']:.0f}, ön {k['on']:.0f}: kişiyi ya da nesneyi yaklaştır, kol_ik kullan"); break
    for k in bul("kol"):
        if k["aci"] < DIRSEK and min(k["ust"], k["on"]) > 60: hata(ad, "dirsek katlanmış", f"{k['aci']:.0f} derece"); break
    # 2 el bileğe bağlı mı (yakın plan elleri kendi kolunu çizer, onlar 'el' yazmaz)
    for r in R:
        kopuk = [e for e in bul("el", r) if e["poz"] != "basparmak" and min([math.hypot(e["x"] - k["bilx"], e["y"] - k["bily"]) for k in bul("kol", r) + bul("onkol", r)] or [0]) > 62 * e["olcek"]]
        if kopuk: hata(ad, "el kopuk", f"{kopuk[0]['poz']} eli en yakın bilekten uzak"); break
    # 3 kafa: göz hattı kenara yapışmaz, kafa yandan yarım kalmaz (tam ya da belirgin kesik)
    kot = collections.Counter()
    for r in R[2:]:
        for k in bul("kafa", r):
            q = 97 * k["olcek"] * k["o"]; x0, x1, y0, y1 = (0, W, 0, H) if k["katman"] != "ekran" else (TX - TW / TH * H / 2, TX + TW / TH * H / 2, 0, H); g = k["y"] + .1 * q
            if y0 - q < g < y0 + .38 * q or y1 - .15 * q < g < y1 + .5 * q: kot[k["kim"] + " göz hattı kadraj kenarında"] += 1
            gor = (min(k["x"] + q, x1) - max(k["x"] - q, x0)) / (2 * q)
            if .1 < gor < .72: kot[k["kim"] + f" yandan kesik (yüzde {gor * 100:.0f} görünüyor)"] += 1
    [hata(ad, "kafa kesik", a) for a, s in kot.items() if s >= 3]
    # 4 oturan kişi 3D eklemlerle oturur
    if ad in getattr(S, "OTURAN", ()):
        o = bul("oturus")
        if not o: hata(ad, "oturmuyor", "oturan kişi dede_koltukta(c, K, X, Y, oturak) ile çizilmemiş; ayakta gibi durur")
        elif any(k["taban"] < 90 or abs(k["diz"]) > 95 for k in o): hata(ad, "oturmuyor", "diz oturak hizasında ya da taban yerde değil")
    # 5 telefon dik
    if any(k["w"] >= k["h"] for k in bul("telefon")): hata(ad, "telefon yatay", "h > w olmalı")
    # 6 bakış: kapak yarı inik, göz olaya kayık
    for kim in dict.fromkeys(k["kim"] for k in bul("kafa") if not k.get("arka")):
        q = [k for k in bul("kafa") if k["kim"] == kim]
        if q and np.mean([max(abs(k["bak"][0]), abs(k["bak"][1])) < .12 for k in q]) > .75: hata(ad, "boş bakış", f"{kim} çekim boyunca dümdüz kameraya bakıyor; bak=(x, y) ile olaya kaydır")
        if q and np.mean([k["kapak"] < .3 and not k["ayik"] for k in q]) > .5 and kim != "anne": hata(ad, "gözler fal taşı", f"{kim}: kapak {np.mean([k['kapak'] for k in q]):.2f}")
    # 6b tutulan eşya yüzü örtmesin (hareket bittikten sonra bakılır)
    for r in R[-3:]:
        for i, k in enumerate(r):
            if k["tur"] != "kafa" or k.get("arka"): continue
            q = 97 * k["olcek"] * k["o"]
            for e in r[i + 1:]:
                if e["tur"] not in ESYA: continue
                ust, alt = e["y"] - e.get("ust", 169) * e.get("o", 1) * e["olcek"], e["y"] + e.get("alt", 110) * e.get("o", 1) * e["olcek"]
                if abs(e["x"] - k["x"]) < q and ust < k["y"] + .58 * q and alt > k["y"] - .3 * q and (ad, "yüz örtülü") not in [h[:2] for h in HATA]: hata(ad, "yüz örtülü", f"{e.get('ad', 'ayı')} {k['kim']} yüzünün önünde; eşyayı küçült ya da çenenin altına indir")
    # 7 uçan nesne: tek tane, sıçramasız (nesneyi not_("nesne", c, x, y, ad="top", o=boy, ust=yarıçap, alt=yarıçap) ile deftere yaz)
    if any(bul(q) for q in ESYA):
        ts = np.arange(0, T, 1 / 100); tum = [[k for k in oku(f, t, T) if k["tur"] in ESYA] for t in ts]
        for isim in dict.fromkeys(k.get("ad", "ayı") for y in tum for k in y):
            Y = [[k for k in y if k.get("ad", "ayı") == isim] for y in tum]
            if max(map(len, Y)) > 1 and isim not in getattr(S, "COKLU", ()): hata(ad, "çift nesne", f"{ts[int(np.argmax([len(y) for y in Y]))]:.2f}. sn'de iki {isim}")
            P = [(t, y[0]) for t, y in zip(ts, Y) if y]; d = [(math.hypot(b["x"] - a["x"], b["y"] - a["y"]), t) for (_, a), (t, b) in zip(P, P[1:]) if t - _ < .015]
            for i in range(1, len(d) - 1):
                if d[i][0] > 60 + 2.5 * max(d[i - 1][0], d[i + 1][0]): hata(ad, "sıçrama", f"{isim} {d[i][1]:.2f}. sn'de {d[i][0]:.0f} piksel atladı"); break
            for (_, a), (t, b) in zip(P, P[1:]):
                oa, ob = a.get("o", 1) * a["olcek"], b.get("o", 1) * b["olcek"]
                if t - _ < .015 and not .8 < ob / oa < 1.25: hata(ad, "sıçrama", f"{isim} boyu {t:.2f}. sn'de {ob / oa:.2f} katına atladı"); break
    return [e["poz"] for e in bul("el")], HATA
def is_(i):
    HATA.clear(); ad, f, n, _ = C.CEKIM[i]
    if getattr(f, "taslak", False): return [], [(ad, "taslak", "bu çekim henüz çizilmedi; sahne.py'de taslak(...) yerine kendi işlevini koy")]
    try: return denetle(ad, f, n)
    except SystemExit as e: return [], [(ad, "çalışmıyor", str(e))]
    except Exception as e:
        import traceback; s = [q for q in traceback.extract_tb(e.__traceback__) if q.filename.endswith("sahne.py")]; return [], [(ad, "çalışmıyor", f"{type(e).__name__}: {e}" + (f"  (sahne.py satır {s[-1].lineno})" if s else ""))]
def main():
    sec = A[0].split(",") if A else None; eller = collections.Counter(); onde = 0; ADLAR = [q[0] for q in C.CEKIM]; HATA.clear()
    for q in sec or []:
        if q not in ADLAR: sys.exit(f"HATA: '{q}' adlı çekim yok. Olanlar: {', '.join(ADLAR)}")
    I = [i for i, q in enumerate(C.CEKIM) if not sec or q[0] in sec]
    with multiprocessing.Pool(min(4, os.cpu_count() or 1), initializer=cv2.setNumThreads, initargs=(1,)) as p: sonuc = p.map(is_, sorted(I, key=lambda i: -C.CEKIM[i][2]), chunksize=1)
    for e, h in sonuc: eller.update(e); HATA.extend(q for q in map(tuple, h) if q not in HATA)
    for ad, f, n, _ in [C.CEKIM[i] for i in I]:
        try: src = inspect.getsource(f)
        except (OSError, TypeError): src = ""
        onde += "f.dizi()" in src or "on_flu(" in src or bool(re.search(r"\bon=(?!None)", src))
        if not .48 <= n / FPS <= 4.5: hata(ad, "süre", f"{n / FPS:.2f} sn; 0,48 ile 4,5 arası olmalı")
    if len(set(ADLAR)) < len(ADLAR): hata("bütün film", "çift ad", "iki çekimin adı aynı; her çekime ayrı ad ver")
    if not sec:
        top = sum(eller.values()); N = len(C.CEKIM); print("El pozları:", dict(eller.most_common())); print(f"Önde flu nesne: {onde}/{N} çekim"); gerek = 5 if N >= 12 else 3 if N >= 5 else 1  # kısa filmde beklenti de küçülür
        if top and len(eller) < gerek: hata("bütün film", "tek tip el", f"yalnız {len(eller)} poz var; el3.POZLAR'dan en az {gerek} kullan")
        elif N >= 5 and top and eller.most_common(1)[0][1] > .5 * top: hata("bütün film", "tek tip el", f"ellerin yarıdan çoğu '{eller.most_common(1)[0][0]}'")
        if N >= 3 and onde < N / 3: hata("bütün film", "ön plan boş", f"en az {math.ceil(N / 3)} çekimde önde flu nesne olmalı: on=lambda f, t: on_bitki(f, -1)")
    for ad, oz in ONAYLI.items():
        if hasattr(S, ad) and hashlib.md5(inspect.getsource(getattr(S, ad)).encode()).hexdigest()[:10] != oz: hata("bütün film", "onaylı parça", f"{ad} değişmiş; kullanıcı bu hâlini seçmişti")
    for h in HATA: print("HATA  %-8s %-18s %s" % h)
    print("TEMİZ" if not HATA else f"{len(HATA)} hata. Her birinin anlamı ve düzeltmesi: referans/hata-defteri.md")
    if not sec: json.dump({"damga": damga(), "hata": [list(h) for h in HATA]}, open(CIKTI + "/denetim.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sys.exit(bool(HATA))
if __name__ == "__main__": main()
