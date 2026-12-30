"""Beş videonun çekim çekim analizinde görülen, dört temel planın dışında kalan anlatım araçları. Hepsi sahne.py'de hazır gelir.
Tam kare döndürenler: sema, bolunmus, ekran_plani, ani, gece, iris.   Bitmiş kareyi alıp döndüren: zaman.   Tuvale çizenler (ciz ya da ek içinde): balon, dusunce, ok.   Fon üretenler: bokeh, duz.
Ne sıklıkta kullanılacağı: referans/olculer.md. Örnekler: referans/cekim-tarifi.md, 'Özel planlar'."""
from ortak import *
from cizer import harf, MUR
__all__ = ["sema", "bolunmus", "ekran_plani", "ani", "gece", "iris", "kenar", "zaman", "balon", "dusunce", "ok", "sayac", "bokeh", "duz", "KAGIT"]  # ortak'ın adlarını yeniden dışarı verme: esyalar'daki saat gibi eşyaları ezer
KREM, KAGIT = "#FFF7E6", "#FBF1DC"
def _bgr(h): return np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32)
def _boya(cizim, s, ad):
    """cizim(c) ile bir fon boyar, flulaştırır, arka() bulsun diye adıyla saklar."""
    import planlar as P
    if (ad, "el", None) not in P._net:
        c = Tuval(W, H, 0); cizim(c); g = c.dizi(); g = np.ascontiguousarray(g[..., :3]); g = flu(g, s) if s else g; r = np.random.RandomState(len(ad)); g = np.clip(g + flu(r.randn(H, W, 1).astype(np.float32) * np.ones((1, 1, 3), np.float32), 1.2) * .012, 0, 1)
        for plan in ("el", "yuz"): P._net[(ad, plan, None)] = g
    return ad
def bokeh(ad, ust="#A9CBEA", alt="#D9C7A6", lekeler=(), ufuk=.5, s=34):
    """El ve eşya çekimi için uydurulmuş çok flu yer: gök/duvar, zemin ve birkaç renk lekesi [(x, y, en, boy, renk)]. Ad döndürür: el_plani(t, T, K, bokeh("bahce", ...), ...)."""
    def ciz(c):
        c.dolgu(dort(W / 2, H / 2, W + 90, H + 90, 0), ust); [c.dolgu(dort(x, y, a, b, min(a, b) * .3), r) for x, y, a, b, r in lekeler]
        c.dolgu(dort(W / 2, H * ufuk + H / 2, W + 90, H, 0), ("d", 0, H * ufuk, 0, H, alt, _k_koyu(alt)))
        [c.dolgu(dort(x, y, a, b, min(a, b) * .3), r, .9) for x, y, a, b, r in lekeler if y > H * ufuk]
    return _boya(ciz, s, "bokeh-" + ad)
def _k_koyu(h):
    import kisi; return kisi.koyu(h, .22)
def duz(ad, renk="#F4C95D", kenar=None):
    """Tek renk, ortası açık kenarı koyu fon: şaka vuruşu, gösterilen eşya, abartılı tepki."""
    import kisi; k = kenar or kisi.koyu(renk, .28)
    return _boya(lambda c: (c.dolgu(dort(W / 2, H / 2, W + 90, H + 90, 0), k), c.dolgu(dort(W / 2, H / 2, W + 90, H + 90, 0), ("r", W / 2, H * .46, W * .62, kisi.acik(renk, .3), renk + "00"))), 0, "duz-" + ad)
def _cerceve(c, x0, y0, x1, y1, r=46, tohum=2):
    """Elle çizilmiş çift çerçeve: kalın dış, ince iç; köşeler yuvarlak, çizgi hafif dalgalı."""
    q = np.random.RandomState(tohum); p = dort((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0, r)
    for en, ic, al in ((11, 0, 1), (4, 17, .8)):
        m = np.array([(x0 + x1) / 2, (y0 + y1) / 2]); v = np.sign(p - m) * ic; n = len(p); d = np.interp(np.arange(n), np.linspace(0, n, 14), q.randn(14) * 3)[:, None]; k = p - v + d; c.cizgi(np.vstack([k, k[:1]]), en, MUR, al, egrisel=False)
def sema(t, T, ciz, z=(1.0, 1.05), kagit=KAGIT, cerceve=True, x=0, y=0):
    """Açıklama kartı: krem kâğıt, soluk noktalar, mor çift çerçeve. ciz(c, t, T): düz 2D kesit, ok, yer planı, kural. Yazıyı en çok üç kelimede tut."""
    u = yum(t / T); q = z[0] + (z[1] - z[0]) * u; g = np.ones((H, W, 3), np.float32) * _bgr(kagit); c = tuval(9, q, x * u, y * u)
    [c.dolgu(elips(i * 48 + 24, j * 48 + 18, 2.4, n=8), "#CDB98F", .5) for i in range(W // 48 + 1) for j in range(H // 48 + 1)]
    ciz(c, t, T); g = topla(g, c)
    if cerceve: f = tuval(9); _cerceve(f, 34, 30, W - 34, H - 30); g = topla(g, f)
    return g
def ok(c, a, b, u=1., renk="#E8505B", en=16):
    """a'dan b'ye u (0-1) kadar uzayan ok."""
    a, b = np.array(a, float), np.array(b, float); e = a + (b - a) * u; v = (b - a) / max(np.hypot(*(b - a)), 1e-6); n = np.array([-v[1], v[0]]); k = en * 2.1; dip = e - v * k * 1.3
    if u > .05: [c.cizgi([tuple(a), tuple(dip)], w, r, egrisel=False) for w, r in ((en + 12, MUR), (en, renk))]; c.sekil([np.array([dip + n * k, e, dip - n * k])], renk, ink=6)
def _yazi_en(m, boy): return sum(.34 if h in "iıl.,:;!'| " else .82 if h in "mwMWÖOQG" else .6 for h in m) * boy
def zaman(g, metin, t=9., x=70, y=62, boy=46, zemin="#FFFFFF", renk=MUR):
    """Bitmiş karenin sol üstüne zaman ya da yer kartı ('Üç gün sonra'); kareyi döndürür, kamera hareketinden etkilenmez. İlk 0,2 sn'de yandan girer. Yeni zaman ya da yer başladığında bir kez."""
    c = tuval(6); u = yay(min(t / .2, 1)); e = _yazi_en(metin, boy) + 56; X = x - (1 - u) * (e + 90); c.sekil(dort(X + e / 2, y + boy * .75, e, boy * 1.7, 20), zemin, ink=6); harf(c, metin, X + e / 2, y + boy * .75, boy, renk); return topla(g, c)
def balon(c, x, y, satirlar, uc, t=9., boy=54, zemin="#FFFFFF", renk=MUR, sus=None):
    """Konuşma balonu: satirlar yazı listesi (ilk satır ince, sonuncusu iri), uc konuşanın ağzına giden nokta. 0,18 sn'de büyüyerek açılır. sus(c): köşeye küçük simge."""
    if t <= 0: return
    u = yay(min(t / .18, 1)); n = len(satirlar); B = [boy * (.62 if n > 1 and i < n - 1 else 1.) for i in range(n)]; e = max(_yazi_en(m, b) for m, b in zip(satirlar, B)) + 110; h = sum(B) * 1.35 + 60; c.it(x, y, max(u, .02)); ux, uy = uc[0] - x, uc[1] - y
    v = 1 if uy > 0 else -1; kx = max(-e * .32, min(e * .32, ux * .5)); c.sekil([np.array([(kx - 34, v * h * .4), (ux, uy), (kx + 34, v * h * .4)])], zemin, ink=7); c.sekil(dort(0, 0, e, h, min(h * .42, 60)), zemin, ink=7); c.dolgu(np.array([(kx - 28, v * h * .36), (kx + 28, v * h * .36), (kx + 24, v * h * .515), (kx - 24, v * h * .515)]), zemin)
    Y = -h / 2 + 30
    for m, b in zip(satirlar, B): harf(c, m, 0, Y + b * .67, b, renk, 1 if b == B[-1] else .75); Y += b * 1.35
    if sus: c.it(-e / 2 + 6, -h / 2 + 6); sus(c); c.cik()
    c.cik()
def dusunce(c, x, y, en, boy, uc, ic=None, t=9., zemin="#FFFFFF"):
    """Düşünce bulutu: içine ic(c) çizilir (orijin bulutun ortası). uc: düşünen kafanın yanı. Bir hayal, plan ya da korku göstermek için."""
    if t <= 0: return
    u = yay(min(t / .22, 1)); [c.sekil(elips(x + (uc[0] - x) * k, y + (uc[1] - y) * k, r), zemin, ink=6) for k, r in ((.98, 13), (.84, 22)) if t > .06]; c.it(x, y, max(u, .02)); L = [elips(en * .43 * math.cos(b), boy * .40 * math.sin(b), boy * .20) for b in np.linspace(0, 2 * math.pi, 13)[:-1]]
    c.sekil(L, zemin, ink=7); G = elips(0, 0, en * .47, boy * .45); c.dolgu(G, zemin)
    if ic: c.kirp([G]); ic(c); c.birak()
    c.cik()
def bolunmus(kareler, a=12, en=16):
    """2-4 bitmiş kareyi yan yana dik dilimlere böler: aynı anda olan işler, önce/sonra, telefon konuşması. kareler: [(kare, kayma)], kayma: o karenin yatayda ne kadar kaydırılacağı (piksel)."""
    n = len(kareler); g = np.zeros((H, W, 3), np.float32); e = math.tan(math.radians(a)) * H / 2; X = lambda i: W * i / n
    for i, (k, kay) in enumerate(kareler):
        m = np.zeros((H, W), np.uint8); sl = -400 if i == 0 else 0; sg = 400 if i == n - 1 else 0; cv2.fillPoly(m, [np.int32([(X(i) + e + sl, 0), (X(i + 1) + e + sg, 0), (X(i + 1) - e + sg, H), (X(i) - e + sl, H)])], 255, cv2.LINE_AA); m = m[..., None].astype(np.float32) / 255
        q = cv2.warpAffine(k[..., :3].astype(np.float32), np.float32([[1, 0, kay], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REPLICATE); g = g * (1 - m) + q * m
    c = tuval(8); [c.cizgi([(X(i) + e, -20), (X(i) - e, H + 20)], w, r, egrisel=False) for i in range(1, n) for w, r in ((en + 12, MUR), (en, "#FFFFFF"))]; return topla(g, c)
def ekran_plani(t, T, ad, ic, dikey=True, x=960, y=540, boy=930, a=-4, z=(1.0, 1.05), ust=None):
    """Kareyi dolduran telefon ya da yatay ekran: ic(c, en, boy, t) ekranın içini çizer (orijin sol üst köşe). ust(c): öne gelen parmak, rozet, sayı."""
    import planlar as P; u = yum(t / T); q = z[0] + (z[1] - z[0]) * u; g = P.arka(ad, "el", 1.03); c = tuval(8, q); h = boy if dikey else boy * .62; e = h * .52 if dikey else h * 1.62; c.it(x, y, 1, a)
    c.sekil(dort(0, 0, e + 44, h + 44, 62), "#2B2350", ink=10, golge=(-8, -8, "#150E33", .8, .9)); p = dort(0, 0, e, h, 40); c.dolgu(p, "#FFFFFF"); c.kirp([p]); c.it(-e / 2, -h / 2); ic(c, e, h, t); c.cik(); c.birak(); c.dolgu(dort(0, -h / 2 + 20, 120, 24, 12), "#150E33") if dikey else None; c.cik()
    if ust: ust(c)
    return topla(g, c)
def sayac(t, a, b, t0, t1):
    """Artan sayı yazısı: 1 240 → 1,3 Mn. Hızlı başlar, yavaşlar."""
    u = 1 - (1 - ara(t, t0, t1)) ** 3; n = a + (b - a) * u; return f"{n / 1e6:.1f} Mn".replace(".", ",") if n >= 1e6 else f"{int(n):,}".replace(",", " ")
def ani(g, tur="sepya"):
    """Geçmişi rengiyle ayırır. sepya: sıcak, eski güzel anı; soluk: gri-mavi, acı anı. Kenarlar kararır. Anı biter bitmez renk düz kesmeyle geri gelir."""
    L = g[..., :3] @ np.array([.299, .587, .114], np.float32); k, r0, r1 = ((.80, "#3A1E2A", "#FFE9BF"), (.72, "#1D2447", "#DDE6F2"))[tur != "sepya"]; r = _bgr(r0) + (_bgr(r1) - _bgr(r0)) * L[..., None]; g = g[..., :3] * (1 - k) + r * k; return kenar(g, .30)
def gece(g, k=.55):
    """Gündüz fonunu geceye çevirir: koyu mor-mavi, ten hâlâ okunur."""
    return np.clip(g[..., :3] * (1 - k) + g[..., :3] * _bgr("#4A4FA8") * k * 1.05, 0, 1)
def kenar(g, guc=.25):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); d = np.hypot((x - W / 2) / (W * .62), (y - H / 2) / (H * .62)); return g * (1 - guc * np.clip(d - .55, 0, 1)[..., None] * 1.6).astype(np.float32)
def iris(g, t, t0, sure=.45, x=.5, y=.5, ac=False):
    """Daire kapanışı (ac=True açılışı): bölüm sonunda bir kez. Kesmelerin yerine geçmez."""
    u = yum(ara(t, t0, t0 + sure)); u = 1 - u if ac else u; R = (1 - u) * 1300; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); m = np.clip(R - np.hypot(xx - W * x, yy - H * y), 0, 2)[..., None] / 2; return g[..., :3] * m + _bgr("#1B0838") * (1 - m)
