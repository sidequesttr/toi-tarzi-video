"""Efekt ve müzik. Bütün sesler burada matematikle üretilir: indirilen, telifli ya da ücretli hiçbir şey yok.
python3 toi.py ses AD            isler/AD/ses-plani.json dosyasını okur, cikti/ses-karisik.wav yazar, düzeyleri ölçer (video komutu bunu kendi yapar)
python3 toi.py ses AD --yeni     plan yoksa boş bir plan açar (müzik hazır, efektler senin)
python3 toi.py efektler          efekt ve müzik adları, her birinin örneği cikti-ses/ içine
Anlatımın hızı ve genel düzeyi değişmez, yalnız -1 dB'i aşan tepeleri yumuşar; efekt ve müzik onun altına yerleşir."""
import os, sys, json, wave, math, numpy as np
from plan import oku, konusma, ses_al
SR, FPS = 48000, 25
rs = np.random.RandomState
def zam(s): return np.arange(int(s * SR)) / SR
def db(x): return 20 * math.log10(max(float(np.sqrt(np.mean(np.square(x)))) if len(x) else 0, 1e-6))
def suz(x, alt=0, ust=SR / 2):
    """Frekans süzgeci, kenarları yumuşak."""
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); g = np.ones_like(f)
    if alt: g *= 1 / (1 + (alt / np.maximum(f, 1)) ** 4)
    if ust < SR / 2: g *= 1 / (1 + (f / ust) ** 4)
    return np.fft.irfft(F * g, len(x))
def gur(s, tohum=1, alt=0, ust=SR / 2): return suz(rs(tohum).randn(int(s * SR)), alt, ust)
def kay(f, faz=0): return np.sin(2 * np.pi * np.cumsum(f) / SR + faz)            # frekansı zamanla değişen ton
def zarf(t, ac, sur): return np.minimum(t / ac, 1) * np.exp(-np.maximum(t - ac, 0) / sur)
def bir(x, son=.012):
    n = min(int(son * SR), len(x)); x = x.copy(); x[len(x) - n:] *= np.linspace(1, 0, n); return x / max(np.abs(x).max(), 1e-9)
def ust_uste(s, P):
    y = np.zeros(int(s * SR))
    for a, x, g in P: i = int(a * SR); n = min(len(x), len(y) - i); y[i:i + n] += x[:n] * g if n > 0 else 0
    return y

# ---------------- EFEKTLER: ad -> (işlev, ne işe yarar). Hepsi en yüksek noktası 1 olan tek kanal ----------------
def _pop():
    t = zam(.16); return kay(300 + 700 * (1 - np.exp(-t / .03))) * zarf(t, .002, .035)
def _vuhu():
    t = zam(.42); x = gur(.42, 2); u = t / .42; a, b = suz(x, 250, 900), suz(x, 900, 4200); w = np.sin(np.pi * u ** .8) ** 2; return (a * (1 - w) + 1.3 * b * w) * w
def _tik(): t = zam(.05); return (gur(.05, 3, 1800, 7000) * .5 + np.sin(2 * np.pi * 2300 * t)) * zarf(t, .0008, .007)
def _zil():
    t = zam(1.3); return sum(g * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, g, d in ((1318.5, 1, .42), (2637, .45, .26), (3951, .22, .14), (5274, .1, .09))) * np.minimum(t / .002, 1)
def _sihir(): return ust_uste(1.35, [(i * .055, _nota(m, .7, "can"), .8 - .05 * i) for i, m in enumerate((79, 83, 86, 91, 95, 98))])
def _gum(): t = zam(.9); return np.tanh(2.6 * kay(52 + 95 * np.exp(-t / .045)) * zarf(t, .003, .2)) + .3 * gur(.9, 4, 40, 420) * zarf(t, .002, .07)
def _dusme(): t = zam(.35); return kay(70 + 90 * np.exp(-t / .02)) * zarf(t, .002, .07) + .45 * gur(.35, 5, 120, 1300) * zarf(t, .001, .03)
def _pat(): t = zam(.16); return gur(.16, 6, 350, 3200) * zarf(t, .001, .022) + .6 * np.sin(2 * np.pi * 190 * t) * zarf(t, .001, .03)
def _adimlar(): return ust_uste(1.0, [(i * .16, suz(_pat(), 90, 1500), .75 + .25 * (i % 2)) for i in range(6)])
def _kapi():
    t = zam(.14); k = (np.sin(2 * np.pi * 175 * t) + .5 * np.sin(2 * np.pi * 420 * t)) * zarf(t, .001, .025) + .3 * gur(.14, 7, 300, 2500) * zarf(t, .001, .008); return ust_uste(.65, [(0, k, 1), (.17, k, .85), (.34, k, 1)])
def _telefon():
    t = zam(1.0); a = ((t % .5) < .34) * 1.; a = np.convolve(a, np.ones(480) / 480, "same"); z = np.sin(2 * np.pi * 988 * t) + .7 * np.sin(2 * np.pi * 1245 * t); return a * (z * (.55 + .45 * np.sign(np.sin(2 * np.pi * 21 * t))) * .5 + .5 * np.tanh(3 * np.sin(2 * np.pi * 150 * t)))
def _kalem():
    r = rs(8); return ust_uste(1.2, [(i * .092 + r.uniform(0, .02), gur(.075, 20 + i, 1700, 6500) * np.sin(np.pi * np.linspace(0, 1, int(.075 * SR))) ** .7, r.uniform(.5, 1)) for i in range(12)])
def _kopuk():
    r = rs(9); P = []
    for i in range(16): s = r.uniform(.03, .08); t = zam(s); f = r.uniform(380, 1100); P.append((r.uniform(0, .85), kay(f * (1 + 1.1 * t / s)) * np.sin(np.pi * t / s) ** 2, r.uniform(.35, 1)))
    return ust_uste(1.0, P)
def _yudum():
    t = zam(.11); k = kay(230 + 330 * t / .11) * np.sin(np.pi * t / .11) ** 2; return ust_uste(.75, [(0, gur(.28, 10, 700, 3200) * np.sin(np.pi * np.linspace(0, 1, int(.28 * SR))), .22), (.33, k, 1), (.5, k, .7)])
def _fil():
    t = zam(1.0); u = t / 1.0; f = 330 + 300 * np.sin(np.pi * np.minimum(u * 1.25, 1)) ** .7 + 16 * np.sin(2 * np.pi * 27 * t); x = sum(np.sin(k * 2 * np.pi * np.cumsum(f) / SR) / k ** .75 for k in range(1, 12)); return suz(np.tanh(.8 * x) * (1 + .25 * gur(1.0, 11, 0, 300)), 280, 4200) * np.sin(np.pi * u) ** .45
def _isir():
    r = rs(12); return ust_uste(.4, [(r.uniform(0, .16) if i else 0, gur(.05, 40 + i, 900, 7000) * zarf(zam(.05), .001, .01), r.uniform(.4, 1)) for i in range(9)])
def _kitap(): return ust_uste(.3, [(0, _dusme(), .8), (0, gur(.12, 13, 900, 5200) * zarf(zam(.12), .002, .025), .5)])
def _kitaplar(): r = rs(14); return ust_uste(1.5, [(i * .1 + r.uniform(0, .03), _kitap(), r.uniform(.5, 1)) for i in range(12)])
def _saat(): return ust_uste(1.6, [(i * .2, _tik() if i % 2 else suz(_tik(), 0, 2600), 1) for i in range(8)])
def _yay(): t = zam(.65); return kay(190 + 150 * t / .65 + 70 * np.sin(2 * np.pi * 13 * t) * np.exp(-t / .3)) * zarf(t, .004, .2) + .35 * kay(2 * (190 + 150 * t / .65 + 70 * np.sin(2 * np.pi * 13 * t) * np.exp(-t / .3))) * zarf(t, .004, .1)
def _yukari(s=.6, a=420, b=1250): t = zam(s); u = t / s; f = a * (b / a) ** u + 9 * np.sin(2 * np.pi * 7 * t); return (kay(f) + .18 * kay(2 * f) + .04 * gur(s, 15, 900, 5000)) * np.minimum(t / .03, 1) * np.minimum((s - t) / .06, 1)
def _asagi(): return _yukari(.7, 1250, 330)
def _hata(): t = zam(.2); k = np.tanh(2.5 * np.sin(2 * np.pi * 155 * t)) * np.minimum(t / .004, 1) * np.minimum((.2 - t) / .01, 1); return suz(ust_uste(.48, [(0, k, 1), (.25, k, 1)]), 90, 2600)
def _kalp(): t = zam(.22); k = np.tanh(3 * kay(62 + 40 * np.exp(-t / .03)) * zarf(t, .005, .055)); return ust_uste(1.6, [(q + d, k, g) for q in (0, .8) for d, g in ((0, 1), (.22, .7))])
def _merak(): return ust_uste(1.1, [(0, _nota(57, .5, "pizz"), .9), (.14, _nota(60, .5, "pizz"), .9), (.28, _nota(63, .8, "pizz"), 1)])
def _dadam(): return ust_uste(1.2, [(0, _nota(67, .4, "pizz"), .8), (0, _nota(55, .4, "pizz"), .6), (.16, _nota(72, .9, "pizz"), 1), (.16, _nota(48, .9, "pizz"), .8)])
def _karanlik(): t = zam(1.3); u = t / 1.3; return (np.tanh(2.5 * kay(60 + 40 * u)) + .6 * np.tanh(2 * kay(90 + 60 * u)) + .5 * gur(1.3, 16, 60, 500)) * u ** 1.6 * np.minimum((1.3 - t) / .06, 1)
def _nota(m, s, c):
    """Tek nota. c: pizz (parmakla çekilen tel), can, marimba, piyano, bas, yayli."""
    f = 440 * 2 ** ((m - 69) / 12); t = zam(s)
    if c == "can": y = sum(g * np.sin(2 * np.pi * f * k * t) * np.exp(-t / d) for k, g, d in ((1, 1, .3), (2.76, .35, .12), (5.4, .12, .05)))
    elif c == "marimba": y = sum(g * np.sin(2 * np.pi * f * k * t) * np.exp(-t / d) for k, g, d in ((1, 1, .2), (3.93, .28, .05), (9.2, .08, .02)))
    elif c == "piyano": y = sum(np.sin(2 * np.pi * f * k * math.sqrt(1 + 4e-4 * k * k) * t) / k ** 1.5 * np.exp(-t * (1.6 + .7 * k)) for k in range(1, 9))
    elif c == "bas": y = (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t) + .12 * np.sin(6 * np.pi * f * t)) * np.exp(-t / .35)
    elif c == "yayli": y = sum(np.sin(2 * np.pi * f * k * (1 + d) * t + k + 50 * d) / k ** 1.7 for k in range(1, 7) for d in (-.0021, 0, .0024)) * np.minimum(t / .28, 1)
    else:
        n = np.arange(1, 14); n = n[n * f < 9000]; y = sum(np.sin(2 * np.pi * f * k * t) * abs(math.sin(math.pi * k * .23)) / k * np.exp(-t * (4.5 + 1.9 * k)) for k in n)
    y = y * np.minimum(t / .002, 1) * np.minimum((s - t) / min(.03, s / 3), 1); return y / max(np.abs(y).max(), 1e-9)
EFEKT = {"pop": (_pop, "bir şey belirir, küçük şaka"), "vuhu": (_vuhu, "hızlı hareket, el uzanır, kamera kayar"), "tik": (_tik, "sayma, tıklama, düğme"), "zil": (_zil, "doğru cevap, fikir, bildirim"),
    "sihir": (_sihir, "güç çalışır, dilek gerçek olur"), "gum": (_gum, "ağır, kocaman bir şey gelir"), "dusme": (_dusme, "yere düşer, iner"), "pat": (_pat, "çarpar, tokat, masaya koyar"), "adimlar": (_adimlar, "koşar"),
    "kapi": (_kapi, "kapı çalar"), "telefon": (_telefon, "telefon çalar ve titrer"), "kalem": (_kalem, "yazı yazar"), "kopuk": (_kopuk, "su, köpük, bulaşık"), "yudum": (_yudum, "içer"), "isir": (_isir, "ısırır, yer"), "fil": (_fil, "fil bağırır"),
    "kitap": (_kitap, "kitap ya da kutu konur"), "kitaplar": (_kitaplar, "üst üste yığılır"), "saat": (_saat, "saat işler, zaman geçer"), "yay": (_yay, "zıplar, komik esneme"), "yukari": (_yukari, "yükselir, havalanır"), "asagi": (_asagi, "iner, düşer, moral bozulur"),
    "hata": (_hata, "yanlış, olmaz"), "kalp": (_kalp, "heyecan, korku"), "merak": (_merak, "şüphe, kaş kalkar"), "dadam": (_dadam, "şaka vuruşu, ters köşe"), "karanlik": (_karanlik, "arkada bir şey büyür, tehlike yaklaşır")}

# ---------------- MÜZİK: kısa, tekrar eden kendi yazdığımız kalıplar ----------------
# her tarz: tempo, akorlar (kök, üçlü ses sayıları), ezgi (vuruş, akorun kaçıncı sesi, oktav), çalgılar
TARZ = {
    "neseli": dict(bpm=112, akor=[(48, "M"), (45, "m"), (53, "M"), (55, "M")], ezgi=[(0, 0, 1), (.75, 1, 1), (1.5, 2, 1), (2.5, 1, 1), (3, 2, 1)], calgi="pizz", esl="marimba", bas=1, vur=1, ne="olağan durum, şaka"),
    "merakli": dict(bpm=96, akor=[(45, "m"), (45, "m"), (41, "M"), (40, "M")], ezgi=[(0, 0, 1), (1.5, 1, 1), (2, 2, 1), (3.5, 1, 1)], calgi="pizz", esl="pizz", bas=1, vur=0, ne="kural anlatılır, sır, şüphe"),
    "gergin": dict(bpm=124, akor=[(38, "m"), (38, "m"), (46, "M"), (45, "M")], ezgi=[(0, 0, 0), (.5, 0, 0), (1, 1, 0), (1.5, 0, 0), (2, 0, 0), (2.5, 2, 0), (3, 1, 0), (3.5, 0, 0)], calgi="pizz", esl="yayli", bas=1, vur=1, ne="işler büyür, kaçış"),
    "duygulu": dict(bpm=72, akor=[(53, "M"), (55, "M"), (52, "m"), (57, "m")], ezgi=[(0, 2, 1), (1.5, 1, 1), (2, 0, 1), (3, 1, 1)], calgi="piyano", esl="yayli", bas=0, vur=0, ne="özür, sarılma, sakin son"),
}
def muzik(tarz, sure, tohum=0):
    """İstenen uzunlukta müzik, iki kanal."""
    q = TARZ[tarz]; v = 60 / q["bpm"]; y = np.zeros((int((sure + 3) * SR), 2)); r = rs(tohum + 5); ON = {}
    def koy(t, m, s, c, g, pan=0.):
        n = (m, round(s, 3), c); x = ON.setdefault(n, None)
        if x is None: x = ON[n] = _nota(m, s, c)
        i = int((t + r.uniform(0, .006)) * SR); k = min(len(x), len(y) - i)
        if k > 0: y[i:i + k, 0] += x[:k] * g * math.sqrt((1 - pan) / 2); y[i:i + k, 1] += x[:k] * g * math.sqrt((1 + pan) / 2)
    for o in range(int(sure / (4 * v)) + 1):
        t0 = o * 4 * v; kok, tur = q["akor"][o % len(q["akor"])]; S = [0, 4 if tur == "M" else 3, 7]; g = r.uniform(.85, 1)
        for b, k, okt in q["ezgi"]:
            if o % 4 == 3 and b == q["ezgi"][-1][0]: k = (k + 1) % 3   # dördüncü ölçüde küçük değişiklik
            koy(t0 + b * v, kok + 12 + S[k] + 12 * okt, 1.4 if q["calgi"] == "piyano" else .7, q["calgi"], .55 * g, -.25)
        if q["esl"] == "yayli": [koy(t0, kok + 12 + s, 4 * v * 1.05, "yayli", .2, p) for s, p in zip(S, (-.4, .1, .45))]
        else: [koy(t0 + b * v, kok + 12 + s, .4, q["esl"], .2, .3) for b in (1, 3) for s in S]
        if q["bas"]: koy(t0, kok - 12, .9, "bas", .6); koy(t0 + 2 * v, kok - 12 + (7 if o % 2 else 0), .7, "bas", .45)
        if q["vur"]:
            for b in (.5, 1.5, 2.5, 3.5): h = gur(.05, 90, 5000, 12000) * zarf(zam(.05), .001, .012) * .05; i = int((t0 + b * v) * SR); k = max(0, min(len(h), len(y) - i)); y[i:i + k] += h[:k, None]
    y = y[:int(sure * SR)]; return y / max(np.abs(y).max(), 1e-9)

# ---------------- KARIŞTIRMA ----------------
def dosyadan(IS, ad):
    y = os.path.join(IS, ad)
    if not os.path.exists(y): sys.exit(f"HATA: ses-plani.json içindeki '{ad}' dosyası isler/{os.path.basename(IS)}/ içinde yok")
    g = IS + "/cikti/ses-gecici.wav"; ses_al(y, g); x, sr = oku(g); os.remove(g); return orn(x, sr)
def orn(x, sr):
    """Örnek hızını SR yapar (süre ve düzey aynı)."""
    if sr == SR: return x
    n = int(round(len(x) * SR / sr)); F = np.fft.rfft(x); G = np.zeros(n // 2 + 1, complex); k = min(len(F), len(G)); G[:k] = F[:k]; return np.fft.irfft(G, n) * n / len(x)
def yumusat(x, ac, kapa):
    """Zarf izleyici: hızlı yükselir, yavaş iner. x 10 ms adımlı."""
    y = np.empty_like(x); a = x[0]
    for i, v in enumerate(x): a += (v - a) * (ac if v > a else kapa); y[i] = a
    return y
def karistir(IS):
    ad = os.path.basename(IS); P = IS + "/ses-plani.json"
    try: p = json.load(open(P, encoding="utf-8"))
    except json.JSONDecodeError as e: sys.exit(f"HATA: ses-plani.json bozuk: satır {e.lineno}: {e.msg}. Virgül ve tırnaklara bak")
    L = json.load(open(IS + "/cekim-listesi.json", encoding="utf-8"))["cekimler"]; BAS, n = {}, 0
    for q in L: BAS[q["ad"]] = (n / FPS, q["kare"] / FPS); n += q["kare"]
    ham, sr = oku(IS + "/ses.wav"); s = orn(ham, sr); N = len(s); k = konusma(ham, sr)
    k = np.asarray(k, float); T = np.arange(N) / SR; var = np.interp(T, (np.arange(len(k)) + .5) / 100, k) > .5; ref = db(s[var]) if var.any() else -120.; HATA = []
    if ref < -60: ref = -20.; k = k * 0; print("NOT: anlatım sessiz (ses gelmemiş). Düzeyler gerçek ses gelince yeniden ölçülmeli")
    # müzik: konuşma varken kısılır, susunca biraz açılır
    M = np.zeros((N, 2)); mz = p.get("muzik") or {}; B = mz.get("bolumler") or ([{"cekim": L[0]["ad"], "tarz": mz["tarz"]}] if mz.get("tarz") else [{"cekim": L[0]["ad"], "dosya": mz["dosya"]}] if mz.get("dosya") else [])
    for i, b in enumerate(B):
        if b.get("cekim") not in BAS: HATA.append(f"müzik: '{b.get('cekim')}' adlı çekim yok"); continue
        a = BAS[b["cekim"]][0]; z = BAS[B[i + 1]["cekim"]][0] if i + 1 < len(B) and B[i + 1].get("cekim") in BAS else N / SR
        if b.get("tarz") == "sus": continue
        if b.get("dosya"): x = dosyadan(IS, b["dosya"]); g = int((z - a + .5) * SR); x = np.tile(x, g // len(x) + 1)[:g]; x = np.stack([x, x], 1)
        elif b.get("tarz") in TARZ: x = muzik(b["tarz"], z - a + .5, i)
        else: HATA.append(f"müzik: '{b.get('tarz')}' tarzı yok. Olanlar: {', '.join(TARZ)}, sus"); continue
        x = x * 10 ** ((ref - db(x) + b.get("duzey", 0)) / 20); f = int(.25 * SR); f2 = min(int((1.5 if i + 1 == len(B) else .5) * SR), len(x)); x[:f] *= np.linspace(0, 1, f)[:, None]; x[-f2:] *= np.linspace(1, 0, f2)[:, None]
        i0 = int(a * SR); m = min(len(x), N - i0)
        if i + 1 == len(B): x = x[:m].copy(); f2 = min(int(1.2 * SR), m); x[-f2:] *= np.linspace(1, 0, f2)[:, None]
        M[i0:i0 + m] += x[:m]
    alt = float(mz.get("duzey", -20)); e = np.pad(k, (0, max(0, int(N / SR * 100) + 2 - len(k)))); e = yumusat(e, .35, .045); M *= 10 ** ((np.interp(T, np.arange(len(e)) / 100, e * alt + (1 - e) * (alt + 5))) / 20)[:, None]
    # efektler
    E = np.zeros((N, 2)); son = None; Z = []
    for q in p.get("efektler", []):
        c, a = q.get("cekim"), q.get("ad")
        if c not in BAS: HATA.append(f"efekt: '{c}' adlı çekim yok"); continue
        if not q.get("dosya") and a not in EFEKT: HATA.append(f"{c}: '{a}' adlı efekt yok (python3 toi.py efektler)"); continue
        t = float(q.get("sn", 0))
        if not 0 <= t < BAS[c][1]: HATA.append(f"{c}: {t}. saniye çekimin dışında, çekim {BAS[c][1]:.2f} sn"); continue
        x = bir(dosyadan(IS, q["dosya"])) if q.get("dosya") else bir(EFEKT[a][0]())
        if q.get("sure"): m = int(q["sure"] * SR); x = bir(np.tile(x, m // len(x) + 1)[:m], .05)
        h = np.abs(x) > .1; x = x * 10 ** ((ref - db(x[h]) - 12 + q.get("duzey", 0)) / 20); i = int((BAS[c][0] + t) * SR); m = min(len(x), N - i); w = np.clip(q.get("yan", 0), -1, 1); E[i:i + m, 0] += x[:m] * math.sqrt((1 - w) / 2) * 1.414; E[i:i + m, 1] += x[:m] * math.sqrt((1 + w) / 2) * 1.414
        Z.append((BAS[c][0] + t, m / SR, a or q["dosya"], c))
    if HATA: print("\n".join("HATA: " + h for h in HATA)); sys.exit(1)
    def kis(f, b=480):
        """Taşan yerde kazancı 10 ms'lik dilimlerle, tık sesi çıkarmadan düşürür. f: her örnekte kaç kat taşıyor."""
        g = np.array([1 / max(1, f[i:i + b].max()) for i in range(0, N, b)]); g = np.minimum.reduce([np.pad(g, 2, "edge")[j:j + len(g)] for j in range(5)]); g = np.convolve(np.pad(g, 1, "edge"), np.ones(3) / 3, "valid"); return np.interp(np.arange(N), np.arange(len(g)) * b + b / 2, g)
    TAVAN = .89; gs = kis(np.abs(s) / TAVAN); s = s * gs   # anlatımın yalnız taşan tepeleri (-1 dB üstü) iner
    A = M + E; A *= kis(np.max(np.abs(A), 1) / np.maximum(TAVAN + .04 - np.abs(s), .04))[:, None]   # yer yoksa altlık kısılır, anlatım değil
    y = np.clip(s[:, None] + A, -.99, .99); C = IS + "/cikti/ses-karisik.wav"; os.makedirs(IS + "/cikti", exist_ok=True); yaz(C + ".yeni", y); os.replace(C + ".yeni", C)
    mus = db(M[var].mean(1) if var.any() else M.mean(1)) - ref if B else None; U = []
    if mus is not None and mus > -15: U.append(f"müzik konuşmanın yalnız {-mus:.0f} dB altında, sözü örtebilir: muzik.duzey değerini düşür")
    for t, d, a, c in Z:
        i, j = int(t * SR), int((t + d) * SR); v = var[i:j]
        if v.sum() > SR * .1 and db(E[i:j][v].mean(1)) - db(s[i:j][v]) > -4: U.append(f"{c} {a}: konuşmanın üstünde yüksek, sözü örtebilir: \"duzey\": -4 dene ya da duraklamaya al")
    dk = len(Z) / (N / SR) * 60
    if dk > 45: U.append(f"dakikada {dk:.0f} efekt çok: yalnız şaka vuruşu ve gerçek temas kalsın")
    print(f"SES HAZIR: {len(Z)} efekt (dakikada {dk:.0f}), müzik {'yok' if mus is None else f'konuşmanın {-mus:.0f} dB altında'}, tepe {20 * math.log10(np.abs(y).max()):.1f} dB"); print("\n".join("BAK  " + u for u in U)) if U else None
    return C
def yaz(yol, y):
    y = y if y.ndim == 2 else np.stack([y, y], 1); w = wave.open(yol, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).round().astype("<i2").tobytes()); w.close()
def yeni(IS):
    P = IS + "/ses-plani.json"
    if os.path.exists(P): sys.exit(f"HATA: ses-plani.json zaten var, onu düzenle: isler/{os.path.basename(IS)}/ses-plani.json")
    c = json.load(open(IS + "/cekim-listesi.json", encoding="utf-8"))["cekimler"][0]["ad"]
    json.dump({"muzik": {"duzey": -20, "bolumler": [{"cekim": c, "tarz": "neseli"}]}, "efektler": []}, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(f"AÇILDI: isler/{os.path.basename(IS)}/ses-plani.json   Nasıl doldurulur: referans/ses-tarifi.md")
def ornekler():
    K = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "cikti-ses"); os.makedirs(K, exist_ok=True)
    print("EFEKTLER"); [(yaz(f"{K}/{a}.wav", bir(f()) * .6), print(f"  {a:10} {n}")) for a, (f, n) in EFEKT.items()]
    print("MÜZİK"); [(yaz(f"{K}/muzik-{a}.wav", muzik(a, 12) * .6), print(f"  {a:10} {q['ne']}")) for a, q in TARZ.items()]; print(f"  {'sus':10} müzik susar\n\nDinle: {K}")
if __name__ == "__main__":
    if sys.argv[1:] == ["--ornekler"]: ornekler()
    else:
        IS = os.path.abspath(os.environ["TOI_IS"])
        if "--yeni" in sys.argv: yeni(IS)
        elif not os.path.exists(IS + "/ses-plani.json"): sys.exit(f"HATA: ses planı yok. Önce: python3 toi.py ses {os.path.basename(IS)} --yeni")
        else: karistir(IS)
