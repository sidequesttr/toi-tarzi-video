"""Hazır çekim planları. sahne.py'deki her çekim bunlardan birini çağırır, ayrıntıyı değiştirir. Hepsi (t, T) alır, bitmiş kareyi döndürür.
genis: odada ayakta duran, yürüyen, oturan kişiler   yuz: yüz ve bel üstü   el_plani: el ve tuttuğu eşya   esya: yalnız nesne   ustten/alttan bakış: fon seçimiyle
Şema, balon, zaman kartı, bölünmüş ekran, telefon ekranı, anı rengi: ekplan.py"""
from ortak import *
from el3 import *
from yeni import *
from kisi import *
from esyalar import *
from cizer import not_
import ortak; ortak.el = el; import kisi as _k
_net = {}
def netmi(ad):
    """Fon zaten flu çizilmiş mi? (hazır yüz ve el fonları öyle)"""
    if ad not in _net: g = cv2.resize(fon(ad), (480, 270), interpolation=cv2.INTER_AREA) @ np.array([.3, .59, .11], np.float32); _net[ad] = float(np.percentile(np.abs(cv2.Laplacian(g.astype(np.float32), 5)), 97)) > .045
    return _net[ad]
def arka(ad, plan, z=1.04, x=0, y=0, kes=None):
    """Plana göre fon: genis net; yuz hafif flu ve koyu; el çok flu ve pastel. Net bir geniş fon yüz/el planında kullanılırsa önce kırpılır (kes = (büyütme, x, y)), sonra flulaşır."""
    if plan == "genis": return cek_fon(fon(ad), z, x, y)
    n = (ad, plan, kes)
    if n not in _net:
        g = fon(ad, plan)
        if netmi(ad): b, kx, ky = kes or ((1.7, 0, 60) if plan == "yuz" else (2.4, 0, 120)); g = flu(cek_fon(g, b, kx, ky), 13 if plan == "yuz" else 30)
        elif kes: g = cek_fon(g, *kes)
        _net[n] = g
    return cek_fon(_net[n], z, x, y)
class DuzKam:
    """Kamera dosyası olmayan düz resim fon için: zemin = kişinin bastığı satır (piksel), metre = o satırda bir metrenin pikseli. Y arttıkça kişi uzaklaşır."""
    def __init__(s, zemin=930, metre=430, ufuk=480): s.z, s.p, s.u = zemin, metre, ufuk
    def __call__(s, x, y, z): q = s.p / (1 + .22 * y); return W / 2 + x * q, s.u + (s.z - s.u) * q / s.p - z * q, q
def kamera(ad, **k): return Kam3(ad) if ortak.kj(ad) else DuzKam(**k)
def genis(t, T, ad, ciz, z=(1.02, 1.08), x=0, y=0, on=None, K=None):
    """ciz(c, K, t, T): kişileri K kamerasıyla çizer, arkadakinden öndekine doğru. on(f, t): öndeki flu nesneyi çizer. Fonun AD_on.png katmanı varsa kişinin önüne konur."""
    u = yum(t / T); q = z[0] + (z[1] - z[0]) * u; g = arka(ad, "genis", q, x * u, y * u); c = tuval(6, q, x * u, y * u); ciz(c, K or kamera(ad), t, T); g = topla(g, c)
    if any(os.path.exists(f"{k}/{ad}_on.png") for k in FON): o = cek_fon(fon(ad + "_on"), q, x * u, y * u); o[..., :3] = np.minimum(o[..., :3], o[..., 3:]); g = bas(g, o)
    return onde(g, on, t)
def onde(g, on, t, guc=16):
    if on is None: return g
    f = tuval(8); on(f, t); return on_flu(g, f, guc)
def yuz(t, T, k, ad, x=.5, y=.50, o=3.3, z=(1.0, 1.06), kay=(0, 0), kes=None, a=0, on=None, boy=300, ek=None, **kf):
    """Yüz planı. x, y kafanın ekrandaki yeri (0-1), o büyüklük (3,3: kafa kadrajın %60'ı; 2,2: bel üstü). bak=(x, y) MUTLAKA ver. sol, sag: bilek noktaları. onde(c): kişinin elinde duran eşya, eller üstüne çizilir (0, 150 göğüs önü). ek(c): en üste ek çizim, ekran pikseliyle."""
    u = yum(t / T); q = z[0] + (z[1] - z[0]) * u; g = arka(ad, "yuz", 1.04 + (q - 1) * .5, kay[0] * u * .5, kay[1] * u * .5, kes); c = tuval(9.5 if o > 2.6 else 8, q, kay[0] * u, kay[1] * u); n = nef(t)
    if kf.get('onde'): e = kf['onde']; kf['onde'] = (lambda: e(c)) if e.__code__.co_argcount else e
    k.bel_ustu(c, W * x, H * y, o, a + .6 * math.sin(t * 1.7), boy, nefes=n, **kf); ek(c) if ek else None; return onde(topla(g, c), on, t, 18)
def el_plani(t, T, k, ad, poz="tut", x=900, y=640, o=4.6, a=-25, ayna=1, z=(1.0, 1.04), esya=None, ustte=None, on=None, kes=None):
    """El yakın planı. Bilek (x, y), parmaklar a yönünde. esya(c, u): elin ARKASINDA kalan nesne; ustte(c, u): elin önüne gelen parça. u: 0-1 çekimin ilerleyişi."""
    u = yum(t / T); q = z[0] + (z[1] - z[0]) * u; g = arka(ad, "el", 1.03 + .02 * u, kes=kes); c = tuval(7.2, q); n = 4 * math.sin(t * 1.9)
    if esya: esya(c, t / T)
    k.yakin_el(c, x, y + n, o, a + .8 * math.sin(t * 1.3), poz, ayna)
    if ustte: ustte(c, t / T)
    return onde(topla(g, c), on, t, 20)
def esya(t, T, ad, ciz, plan="el", z=(1.0, 1.08), kay=(0, 0), on=None, kes=None):
    """Yalnız nesne: ciz(c, t, T)."""
    u = yum(t / T); q = z[0] + (z[1] - z[0]) * u; g = arka(ad, plan, 1.03 + (q - 1) * .4, kes=kes); c = tuval(7.2, q, kay[0] * u, kay[1] * u); ciz(c, t, T); return onde(topla(g, c), on, t, 18)
# ---------------- önde flu duran hazır nesneler: on=lambda f, t: on_omuz(f, KISI, -1) ----------------
def on_omuz(f, k, taraf=-1, o=5.2, y=700):
    """Arkadan görünen kişi: kafa ve omuz kadrajın sol (-1) ya da sağ (1) köşesinde."""
    x = 170 if taraf < 0 else W - 170; f.it(x, y, o); f.it(0, 112); k.govde(f, 260); f.cik(); k.kafa(f, 0, 0, arka=1); f.cik()
def on_kenar(f, renk="#C98A52", y=930, a=-3): f.sekil(don_(dort(W / 2, y + 260, W * 1.3, 520, 40), a), renk, golge=(0, 30, _k.koyu(renk), .7, .8), ink=0)  # masa, tezgâh ya da beşik kenarı
def don_(p, a): return np.array([don(q, a, (W / 2, H)) for q in p])
def on_bitki(f, taraf=1, renk="#4E9A62"):
    x = W - 60 if taraf > 0 else 60
    for i, (dx, dy, a) in enumerate(((0, -420, 0), (-150, -330, -28), (-250, -190, -52), (110, -340, 26), (-60, -240, -14))): f.sekil(don_yap(x + taraf * 0, H + 40, dx * taraf, dy), renk if i % 2 else _k.koyu(renk, .2), golge=(-10, -10, _k.koyu(renk, .5), .7, .8), ink=0)
def don_yap(x, y, dx, dy): n = np.array([-dy, dx]) / math.hypot(dx, dy) * 62; return blob([(x, y), (x + dx * .45 + n[0], y + dy * .45 + n[1]), (x + dx, y + dy), (x + dx * .45 - n[0], y + dy * .45 - n[1])])
def git(t, a, b, t0, t1): u = yum(ara(t, t0, t1)); return a + (b - a) * u  # a'dan b'ye, t0-t1 arasında yumuşak geçiş
from ekplan import *
