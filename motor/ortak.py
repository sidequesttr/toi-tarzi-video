"""Kamera, fon, flu ve ayakta/oturan kişi yardımcıları: iki videonun ortak parçası."""
import sys, os, json, cv2
from yakin import *
cv2.setNumThreads(1)
W, H, FPS = 1920, 1080, 25
_M = os.path.dirname(os.path.abspath(__file__)); FON = os.environ["FON"].split(os.pathsep) if os.environ.get("FON") else [os.path.join(os.path.abspath(os.environ.get("TOI_IS", ".")), "fon"), os.path.join(_M, "fon")]  # önce işin kendi fonu, sonra hazır fonlar
_on = {}; YUZF = ("giris", "saf", "kucak", "anne", "foto", "gizli", "solel", "dede", "bebek", "yakala", "cay", "ucus"); ELF = ("eller", "krono", "sirt")
def fon(ad, tur=None):
    """Fon resmi (0-1 arası, RGB). tur: 'yuz' koyultur, 'el' pastelleştirir, None olduğu gibi."""
    k_ = (ad, tur)
    if k_ in _on: return _on[k_]
    for k in FON:
        for p in (f"{k}/{ad}.png", f"{k}/{ad}.jpg"):
            if not os.path.exists(p): continue
            g = cv2.imread(p, cv2.IMREAD_UNCHANGED)
            if g is None: continue
            g = cv2.resize(g, (W, H), interpolation=cv2.INTER_CUBIC) if g.shape[1] != W else g; g = g.astype(np.float32) / 255
            if g.shape[2] == 4: a = np.clip(g[..., 3:], 0, 1); g = np.dstack([g[..., 2::-1] * a, a])
            else: g = g[..., ::-1]
            if tur == "yuz" or tur is None and ad in YUZF: g = np.clip((pastel(g ** 1.08, .92, .10) - .58) * 1.25 + .56, .03, 1)  # yüz planında fon koyulsun, beyaz yüz öne çıksın
            elif tur == "el" or tur is None and ad in ELF: g = pastel(g ** .95, .92, .10)
            if ad[:5] in ("donus", "kuyu_") and len(_on) > 16: _on.pop([q for q in _on if q[0][:5] in ("donus", "kuyu_")][0])
            _on[k_] = g.copy(); return _on[k_]
    raise SystemExit(f"HATA: '{ad}' adlı fon yok. Hazır fonların listesi: python3 toi.py fonlar")
def pastel(g, doy=.78, ac=.06):
    """Doygunluğu kıs, hafif krem ışık kat: fon karakterle yarışmasın."""
    l = (g @ np.array([.3, .59, .11], np.float32))[..., None]; g = l + (g - l) * doy; return g * (1 - ac) + ac * np.array([1.0, .95, .90], np.float32)
def kj(ad):
    for k in FON:
        if os.path.exists(f"{k}/{ad}.json"): return json.load(open(f"{k}/{ad}.json"))
class Kam3:
    def __init__(s, ad): j = kj(ad); s.m = np.array(j["m"]); s.f = j["lens"] / 36 * W
    def __call__(s, x, y, z): p = s.m @ [x, y, z, 1]; return W / 2 + s.f * p[0] / -p[2], H / 2 - s.f * p[1] / -p[2], s.f / -p[2]  # x, y, px/m

def cek_fon(g, z=1., x=0., y=0., a=0.):
    """Kamera: z yakınlaşma, x,y kameranın baktığı kayma (piksel)."""
    M = cv2.getRotationMatrix2D((W / 2, H / 2), a, z); M[0, 2] -= x * z; M[1, 2] -= y * z
    return cv2.warpAffine(g, M, (W, H), flags=cv2.INTER_LINEAR if z < 1.6 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def topla(g, c): return bas(g, c.dizi())
def tuval(ink, z=1., x=0., y=0., a=0.):
    c = Tuval(W, H, ink); c.it(W / 2, H / 2, z, -a, 1, W / 2 + x, H / 2 + y); return c
def flu(a, s):
    if s <= 0: return a
    k = max(1, int(s / 5)); b = cv2.resize(a, (W // (2 * k), H // (2 * k)), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(b, (0, 0), s / (2 * k)); return cv2.resize(b, (W, H), interpolation=cv2.INTER_LINEAR)
def on_flu(g, f, s=17): return bas(g, flu(f.dizi(), s))  # önde, kadrajın köşesinde flu duran nesne: f = tuval(8), içine çiz, sonra g = on_flu(g, f)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32); VIN = (1 - .16 * np.clip((((XX - W / 2) / (W * .62)) ** 2 + ((YY - H / 2) / (H * .72)) ** 2) - .35, 0, 1))[..., None]
def soguk(g, k=1.):
    """Zaman donunca: rengi kıs, maviye çek, kenarları karart."""
    if k <= 0: return g
    l = g @ np.array([.3, .59, .11], np.float32); q = g * .5 + l[..., None] * .5; q = q * np.array([.70, .88, 1.13], np.float32) + np.array([.0, .015, .06], np.float32); return g * (1 - k) + np.clip(q, 0, 1.05) * k
def halka(g, x, y, r, en=90, guc=.35):
    d = np.hypot(XX - x, YY - y); m = np.exp(-((d - r) / en) ** 2) * guc; return g + m[..., None] * np.array([.75, .92, 1.0], np.float32)
def isil(c, t, n=26, tohum=3, al=1.):
    """Donuk havada asılı ışıltılı toz."""
    R = np.random.RandomState(tohum)
    for k in range(n):
        x, y, r, f = R.rand() * W, R.rand() * H, 2 + 5 * R.rand() ** 2, R.rand() * 6; b = .5 + .5 * math.sin(t * 3 + f); c.dolgu(elips(x + math.sin(t * .4 + f) * 10, y - t * 6 * R.rand(), r * 2.4, n=16), ("r", x + math.sin(t * .4 + f) * 10, y, r * 2.4, "#EAF8FF", "#EAF8FF00"), .75 * b * al)
def goz_kirp(t, *an, sure=.16):
    """Verilen anlarda göz kırpma eğrisi 0..1."""
    return max([max(0, 1 - abs(t - a - sure / 2) / (sure / 2)) ** .6 if a <= t <= a + sure else 0 for a in an] + [0])
def nef(t, h=.45): return .5 + .5 * math.sin(2 * math.pi * h * t)
def adimli(t, hiz=1): k = math.floor(t * hiz); u = t * hiz - k; return (k + yay(min(u / .18, 1), 3)) / hiz  # saniye ibresi sıçrar
def titre(t, t0, g=16, s=.3):
    u = (t - t0) / s; return (0, 0) if not 0 <= u <= 1 else (g * (1 - u) ** 2 * math.sin(u * 22), g * .7 * (1 - u) ** 2 * math.sin(u * 17))

# ---------------- kurulu kişiler ----------------
def bacaklar_dede(c, faz=None):
    s = 0 if faz is None else math.sin(faz)
    for yon, k in ((1, -1), (-1, 1)):
        ad = s * k; kal = max(0, math.cos(faz) * k) * 26 if faz is not None else 0; c.it(0, -kal); bacak(c, k * 40, 262, 258, 42, "#54466E", "#382C50", yon=-1 if faz is not None else k, adim=ad * .75); c.cik()
def dede_ayak(c, x, y, o, faz=None, yaw=-.7, kollar="yuru", **kf):
    """Ayakta dede; x,y kafa merkezi."""
    c.it(x, y, o); c.it(0, 0, 1, -3 if faz is not None else 0, 1, 0, 0); s = math.sin(faz) if faz is not None else 0
    c.it(0, 112); bacaklar_dede(c, faz)
    if kollar == "yuru": kol(c, [(-84, 42), (-112 + s * 46, 132), (-104 + s * 92, 206)], (30, 27, 23), BORDO, BORDO2, (KREM, KREM2), "yumruk")
    dede_govde(c, 270)
    if kollar == "yuru": kol(c, [(84, 42), (108 - s * 46, 132), (100 - s * 92, 206)], (30, 27, 23), BORDO, BORDO2, (KREM, KREM2), "yumruk")
    c.cik(); dede_kafa(c, 0, 0, yaw=yaw, **kf); c.cik(); c.cik()
def dede_otur(c, x, y, o, **kf): c.it(x, y, o); c.it(0, 112); dede_govde(c, 250); [bacak(c, k * 46, 268, 246, 40, "#54466E", "#382C50", yon=k) for k in (-1, 1)]; c.sekil(blob([(-88, 214), (0, 206), (88, 214), (92, 262), (60, 292), (0, 284), (-60, 292), (-92, 262)]), "#54466E", golge=(-5, -8, "#382C50", .85, .8)); c.cik(); dede_kafa(c, 0, 0, **kf); c.cik()
def gazeteli(c, x, y, o, in_=0., sal=0., en=300, boy=210):
    """Gazete + iki el; in_ 0: yüzün altı, 1: masaya inik. x,y kafa merkezi."""
    c.it(x, y, o); gy = 140 + in_ * 60
    for s in (-1, 1): kol(c, [(s * 88, 150), (s * 150, gy + 80), (s * (en / 2 + 6), gy + 18)], (30, 27, 22), BORDO, BORDO2, (KREM, KREM2), None)
    gazete(c, 0, gy, en, boy, 0, sal)
    for s in (-1, 1): el(c, s * (en / 2 + 20), gy + 22, 180 if s > 0 else 0, .78, "tut", -s)
    c.cik()
def bebek_otur(c, x, y, o, **kf):
    c.it(x, y, o); c.it(0, 92)
    for s in (-1, 1): c.sekil(uzuv([(s * 32, 185), (s * 44, 240), (s * 46, 300)], [36, 32, 25]), KOT, golge=(-6, -4, KOT2, .85, .8)); c.sekil(blob([(s * 46 - 24, 298), (s * 46 + 24, 298), (s * 46 + 28 + s * 4, 326), (s * 46, 338), (s * 46 - 28 + s * 4, 326)]), "#FBEBCB", golge=(-4, -5, KREM2, .9, .8))
    bebek_govde(c, 175); c.cik(); bebek_kafa(c, 0, 0, **kf); c.cik()
def bebek_kollar(c, x, y, o, L=((-96, 80), (-78, 108)), R=((96, 80), (78, 108)), pl="yumruk", pr="yumruk"):
    c.it(x, y, o); c.it(0, 92)
    for s, (d, b), p in ((-1, L, pl), (1, R, pr)): kol(c, [(s * 64, 38), d, b], (25, 23, 20), TURUNCU, TURUNCU2, None, p, elo=.78, ayna=s)
    c.cik(); c.cik()
def anne_ayak(c, x, y, o, arka=0, kollar="cig", **kf):
    c.it(x, y, o); c.it(0, 104)
    for s in (-1, 1): bacak(c, s * 32, 330, 218, 19, TEN, TEN_G, "#7A5BC0", s)
    c.sekil(blob([(-76, 228), (0, 220), (76, 228), (112, 400), (60, 424), (0, 416), (-60, 424), (-112, 400)]), "#5B8FA8", golge=(-10, -10, "#3E6A86", .85, .8), ic=lambda: [c.cizgi([(k * 26, 250), (k * 36, 420)], 3.5, "#3E6A86", .7, incel=.3) for k in (-2, -1, 0, 1, 2)])
    c.cik()
    if arka:
        c.it(0, 104); 
        for s in (-1, 1): kol(c, [(s * 72, 42), (s * 108, 118), (s * 58, 150)], (22, 20, 17), PEMBEK, PEMBEK2)
        anne_govde(c, 250); c.cizgi([(-60, 140), (0, 150), (60, 140)], 9, "#FFF3DC"); c.sekil(blob([(-30, 128), (-4, 144), (-30, 160)]), "#FFF3DC"); c.sekil(blob([(30, 128), (4, 144), (30, 160)]), "#FFF3DC"); c.cik(); anne_kafa(c, 0, 0, arka=1); 
        c.cizgi([(0, -100), (-6, -20), (0, 84)], 3, KAHVE2, .8, incel=.3)
    else:
        anne_kafa(c, 0, 0, arka=1); c.it(0, 104); anne_govde(c, 250); c.cik(); anne_kafa(c, 0, 0, **kf); c.it(0, 104)
        for s in (-1, 1):
            if kollar == "cig": kol(c, [(s * 72, 42), (s * 138, 70), (s * 122, -36)], (22, 20, 17), PEMBEK, PEMBEK2, None, "acik", elo=.9, ayna=-s)
            else: kol(c, [(s * 72, 42), (s * 112, 118), (s * 84, 190)], (22, 20, 17), PEMBEK, PEMBEK2, None, "acik", elo=.8, ayna=s)
        c.cik()
    c.cik()
from cizer import not_
def dede_koltukta(c, K, X, Y, oz=.54, t=0., cap=1, nefes=0., en=.43, kisi=None, **kf):
    """GERÇEKTEN oturan dede: kalça oturağın üstünde, diz oturağın ön kenarında, taban yerde. Bütün eklemler 3D kameradan izdüşer, elle ayar yok.
    X,Y: kalçanın yeri, oz: oturak yüksekliği (m), en: kalçadan oturak ön kenarına, cap: bacak bacak üstünde. Kafa merkezini ve ölçeği döndürür."""
    D = getattr(kisi, "yapi", "") == "daire"; x, y, s = K(X, Y, oz + (.74 if D else .67)); q = (.285 if D else .235) * s / 100; y += nefes; I = .72 if D else 1.
    def e(dx, dy, z): u = K(X + dx, Y + dy, z); return ((u[0] - x) / q, (u[1] - y) / q - 112, u[2] / s)
    c.it(x, y, q); c.it(0, 112); kx, ky, _ = e(0, .02, oz + .05)
    c.dolgu(elips(16, ky - 90, 190, 210), ("r", 16, ky - 90, 200, "#5A2A1888", "#5A2A1800"), .8); c.dolgu(elips(6, ky + 14, 170, 46), ("r", 6, ky + 14, 170, "#4A2018CC", "#4A201800"), .9)
    P, P2 = ("#54466E", "#382C50") if kisi is None else (kisi.alt, kisi.rg if kisi.alt == kisi.renk else __import__("kisi").koyu(kisi.alt)); PA = "#5A3425" if kisi is None else kisi.ayakkabi
    def alt(d, f, r, yon):  # dizden aşağı + ayakkabı
        r *= I
        o_ = np.array([(d[0] + f[0]) / 2 + 3 * yon, (d[1] + f[1]) / 2]); v = np.array(f[:2]) - d[:2]; b = math.degrees(math.atan2(v[1], v[0])) - 90
        c.it(f[0], f[1], 1, b * .9); c.sekil(blob([(-26, -14), (22, -16), (40 + 14 * yon, 2), (44 + 22 * yon, 18), (36 + 14 * yon, 28), (-32 + 10 * yon, 28), (-38 + 18 * yon, 12)]), PA, golge=(0, -7, "#2F1A2A", .55, .8)); c.cik()
        c.sekil(uzuv([d[:2], tuple(o_), tuple(np.array(f[:2]) - v / np.linalg.norm(v) * 14)], [r, r * .84, r * .72], uc=(True, False)), P, golge=(-6, -4, P2, .8, .8), ic=lambda: c.cizgi([(o_[0] - r * .7, o_[1] + 6), (o_[0], o_[1] + 12), (o_[0] + r * .5, o_[1] + 4)], 3, P2, .7, incel=.4))
    def ust(h, d, r0, r1): r0, r1 = r0 * I, r1 * I; c.sekil(uzuv([h[:2], ((h[0] + d[0]) / 2, min(h[1], d[1]) * .5 + (h[1] + d[1]) / 4 - 4), d[:2]], [r0, (r0 + r1) / 2 + 2, r1]), P, golge=(-7, -9, P2, .85, .8), ic=lambda: [c.cizgi([(d[0] - 26, d[1] - 20 + i * 13), (d[0], d[1] - 27 + i * 13), (d[0] + 24, d[1] - 19 + i * 13)], 3, "#7A6A98", .6 - .2 * i, incel=.4) for i in (0, 1)])
    dede_govde(c, ky - 6) if kisi is None else kisi.govde(c, ky - 6)
    if cap:
        sal = .035 * math.sin(t * 5.2); alt(e(.19, -en, oz + .06), e(.20, -en - .02, .08), 39, 1); ust(e(.11, 0, oz + .07), e(.19, -en, oz + .06), 44, 43)
        d = e(.05, -en - .03, oz + .17); alt(d, e(.36, -en - .13, oz - .19 + sal), 38, 1); ust(e(-.12, 0, oz + .08), d, 45, 43)
    else:
        for k in (-1, 1): alt(e(k * .17, -en, oz + .06), e(k * .20, -en - .04, .08), 40, k)
        for k in (-1, 1): ust(e(k * .10, 0, oz + .07), e(k * .17, -en, oz + .06), 44, 44)
    not_("oturus", c, *e(0, 0, oz)[:2], diz=e(.05, -en - .03, oz + .17)[1] - ky if cap else 0, taban=e(.20, -en - .02, .0)[1] - ky, govde=ky)
    c.cik(); (dede_kafa if kisi is None else kisi.kafa)(c, 0, 0, **kf); c.cik(); return x, y, q
