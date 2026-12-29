"""Vektör karakter çizeri (cairo). Her parça: düz renk + yumuşak yarım ay gölge + ince lacivert-mor çizgi.
Her karede yeniden çizilir, bu yüzden yakınlaşınca bozulmaz. Renkler #RRGGBB, açı derece, y aşağı."""
import math, os, numpy as np
try:
    if os.environ.get("CIZICI") == "skia": raise ImportError
    import cairocffi as cairo
except (ImportError, OSError): import cairo_skia as cairo  # cairo kitaplığı yoksa (Mac, Windows) skia ile aynı çizim
CIZICI = "skia" if "skia" in cairo.__name__ else "cairo"
MUR = "#2C1166"; TEN = "#FFFFFF"; TEN_G = "#D9CDF4"; PEMBE = "#FBC9DA"

def rgb(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
def kar(a, b, t): return tuple(x + (y - x) * t for x, y in zip(a, b))
def yum(t):  # yumuşak giriş-çıkış
    t = min(max(t, 0), 1); return t * t * (3 - 2 * t)
DEFTER = {"acik": None, "katman": ""}  # denetim.py bir liste koyar; o zaman her kişi, el ve kol çizimi ekrandaki yeriyle yazılır
def not_(tur, c, x, y, **k):
    if DEFTER["acik"] is not None: X, Y = c.c.user_to_device(x, y); DEFTER["acik"].append(dict(tur=tur, x=X, y=Y, olcek=c._px(), katman=DEFTER["katman"], **k))
def ara(t, a, b): return min(max((t - a) / max(b - a, 1e-6), 0), 1)
def yay(t, s=1.7):  # hafif taşan hareket
    t = min(max(t, 0), 1) - 1; return t * t * ((s + 1) * t + s) + 1
def don(p, a, o=(0, 0)):
    a = math.radians(a); c, s = math.cos(a), math.sin(a); return (o[0] + (p[0] - o[0]) * c - (p[1] - o[1]) * s, o[1] + (p[0] - o[0]) * s + (p[1] - o[1]) * c)

def egri(p, kapali=False, n=14):
    p = np.asarray(p, float)
    q = np.vstack([p[-1], p, p[:2]]) if kapali else np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    t = np.linspace(0, 1, n, endpoint=False)[:, None]; o = []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]): o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    o = np.vstack(o); return o if kapali else np.vstack([o, p[-1]])

def elips(x, y, rx, ry=None, a=0, n=48):
    ry = rx if ry is None else ry; t = np.linspace(0, 2 * math.pi, n, endpoint=False); X, Y = rx * np.cos(t), ry * np.sin(t); a = math.radians(a)
    return np.c_[x + X * math.cos(a) - Y * math.sin(a), y + X * math.sin(a) + Y * math.cos(a)]
def blob(p): return egri(p, True)
def dort(x, y, w, h, r=6, a=0):
    """Köşesi yuvarlak dikdörtgen, merkezli."""
    r = min(r, w / 2, h / 2); o = []
    for cx, cy, s in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        for k in range(7): b = math.radians(s + k * 15); o.append((cx + r * math.cos(b), cy + r * math.sin(b)))
    return np.array([don((x + u, y + v), a, (x, y)) for u, v in o])
def uzuv(p, r, n=16, uc=(True, True)):
    """Parmak, kol, bacak: orta çizgi + yarıçaplar. Tek kapalı çokgen."""
    c = egri(np.c_[np.asarray(p, float), r], False, n); d = np.gradient(c[:, :2], axis=0); L = np.hypot(d[:, 0], d[:, 1])[:, None]; d = d / np.maximum(L, 1e-6); nn = np.c_[-d[:, 1], d[:, 0]]
    s = c[:, :2] + nn * c[:, 2:]; g = c[:, :2] - nn * c[:, 2:]; o = [s]
    if uc[1]:
        b = math.atan2(nn[-1, 1], nn[-1, 0]); o.append(np.array([[c[-1, 0] + c[-1, 2] * math.cos(b - k), c[-1, 1] + c[-1, 2] * math.sin(b - k)] for k in np.linspace(0, math.pi, 32)[1:-1]]))
    o.append(g[::-1])
    if uc[0]:
        b = math.atan2(-nn[0, 1], -nn[0, 0]); o.append(np.array([[c[0, 0] + c[0, 2] * math.cos(b - k), c[0, 1] + c[0, 2] * math.sin(b - k)] for k in np.linspace(0, math.pi, 32)[1:-1]]))
    return np.vstack(o)

_HARF = {}
def harf(c, metin, x, y, boy, renk, al=1, a=0):
    """Resmin içine yazı: (x, y) yazının tam ortası, boy piksel. Harfler yazi/harfler.json'dan gelir, bilgisayarda yazı tipi aramaz."""
    if not _HARF: import json; _HARF.update(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "yazi", "harfler.json"), encoding="utf-8")))
    em, H_ = _HARF["em"], _HARF["harf"]; o = boy / em; n = [H_.get(k, [em * .28, []]) for k in metin]; P = np.array([q for _, g in n for h in g for q in h] or [(0, 0)]); g_ = sum(e for e, _ in n); u0 = P[:, 0].min() if len(n) == 1 else 0; g_ = P[:, 0].max() - u0 if len(n) == 1 else g_
    c.it(x, y, 1, a); u = -g_ * o / 2 - u0 * o; v = (P[:, 1].min() + P[:, 1].max()) * o / 2
    for e, g in n:
        if g: c.c.new_path(); [c._yol([(u + px * o, v - py * o) for px, py in h]) for h in g]; c._renk(renk, al); c.c.fill()
        u += e * o
    c.cik()
class Tuval:
    def __init__(s, w=1920, h=1080, ink=6.):
        s.w, s.h = w, h; s.sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); s.c = cairo.Context(s.sf); s.ink = ink; s.c.set_line_join(cairo.LINE_JOIN_ROUND); s.c.set_line_cap(cairo.LINE_CAP_ROUND)
    # dönüşüm
    def it(s, x=0, y=0, o=1, a=0, sx=1, ox=0, oy=0):
        s.c.save(); s.c.translate(x, y); s.c.rotate(math.radians(a)); s.c.scale(o * sx, o); s.c.translate(-ox, -oy)
    def cik(s): s.c.restore()
    def _px(s): m = s.c.get_matrix(); return math.sqrt(abs(m[0] * m[3] - m[1] * m[2]))
    def _yol(s, p):
        s.c.new_sub_path(); s.c.move_to(*p[0]); [s.c.line_to(*q) for q in p[1:]]; s.c.close_path()
    def _renk(s, r, al=1):
        if isinstance(r, str): s.c.set_source_rgba(*rgb(r), al)
        else:  # ("d", x0,y0,x1,y1, renk0, renk1) doğrusal  |  ("r", x,y,r, renk0, renk1) ışınsal
            g = cairo.LinearGradient(*r[1:5]) if r[0] == "d" else cairo.RadialGradient(r[1], r[2], 0, r[1], r[2], r[3]); k = r[5:] if r[0] == "d" else r[4:]
            for i, h in enumerate(k):
                a = al
                if len(h) == 9: a = al * int(h[7:], 16) / 255
                g.add_color_stop_rgba(i / (len(k) - 1), *rgb(h[:7]), a)
            s.c.set_source(g)
    def kirp(s, ps):
        s.c.save(); s.c.new_path(); [s._yol(p) for p in ps]; s.c.set_fill_rule(cairo.FILL_RULE_WINDING); s.c.clip()
    def birak(s): s.c.restore()
    def dolgu(s, p, renk, al=1): s.c.new_path(); s._yol(p); s._renk(renk, al); s.c.fill()
    def yarimay(s, ps, dx, dy, renk, al=.9, yumus=0, n=7):
        """Şeklin (dx,dy) kaydırılmışının dışında kalan kenar: gölge ya da ışık. yumus: geçiş genişliği."""
        for k in range(n if yumus else 1):
            f = 1 + (k / (n - 1) - .5) * yumus if yumus else 1
            if len(ps) > 1:
                s.c.push_group(); s._renk(renk); s.c.paint(); s.c.set_operator(cairo.OPERATOR_CLEAR)
                for p in ps: s.c.new_path(); s._yol(np.asarray(p) + [dx * f, dy * f]); s.c.fill()
                s.c.pop_group_to_source(); s.c.paint_with_alpha(1 - (1 - al) ** (1 / n) if yumus else al); continue
            s.c.new_path(); s.c.rectangle(-9999, -9999, 19998, 19998); q = np.asarray(ps[0]) + [dx * f, dy * f]
            s._yol(q if _yon(q) < 0 else q[::-1]); s.c.set_fill_rule(cairo.FILL_RULE_WINDING); s._renk(renk, 1 - (1 - al) ** (1 / n) if yumus else al); s.c.fill()
    def sekil(s, ps, renk, ink=None, cr=MUR, golge=None, isik=None, ic=None, al=1, hacim=1.):
        """ps: tek yol ya da yol listesi (birleşik gövde). golge/isik: (dx,dy,renk,alfa,yumus). ic: kırpılmış iç çizim."""
        if not isinstance(ps, list): ps = [ps]
        w = s.ink if ink is None else ink
        if w:
            s._renk(cr); s.c.set_line_width((1.3 if len(ps) == 1 else 2) * w / s._px())
            for p in ps: s.c.new_path(); s._yol(p); s.c.stroke()
        for p in ps: s.dolgu(p, renk, al)
        if golge or isik or ic:
            s.kirp(ps)
            if ic: ic()
            if golge and w and hacim:  # hacim: geniş ve yumuşak ikinci gölge + kumaşta ışık (Toi'de el ve kumaş düz değil, dönüyor)
                dx, dy, gr = (golge[0] if isinstance(golge, list) else golge)[:3]; ten = renk == TEN; s.yarimay(ps, dx * 2.7, dy * 2.7, gr, (.50 if ten else .46) * hacim, 1.8, 12)
                if not ten: s.yarimay(ps, -dx * 2.0, -dy * 2.0, "#FFF3EA", .24 * hacim, 1.8, 10)
            for q in (golge, isik):
                for z in ([q] if q and not isinstance(q, list) else q or []): s.yarimay(ps, *z)
            s.birak()
        if w:  # çizginin iç yarısı: gövdenin üstüne biner, kalınlık sabit
            if len(ps) == 1: s._renk(cr); s.c.set_line_width(w * .7 / s._px()); s.c.new_path(); s._yol(ps[0]); s.c.stroke()
    def cizgi(s, p, en, cr=MUR, al=1, egrisel=True, incel=0):
        """en: ekran pikseli değil yerel birim. incel>0: uçlar incelir."""
        q = egri(p) if egrisel and len(p) > 2 else np.asarray(p, float)
        if incel:
            if len(q) == 2: q = q[0] + (q[1] - q[0]) * np.linspace(0, 1, 12)[:, None]
            t = np.linspace(0, 1, len(q)); r = en / 2 * np.clip(np.minimum(t, 1 - t) / incel, .12, 1); d = np.gradient(q, axis=0); d /= np.maximum(np.hypot(d[:, 0], d[:, 1])[:, None], 1e-6); n = np.c_[-d[:, 1], d[:, 0]] * r[:, None]
            s.dolgu(np.vstack([q + n, (q - n)[::-1]]), cr, al)
        else:
            s.c.new_path(); s.c.move_to(*q[0]); [s.c.line_to(*k) for k in q[1:]]; s._renk(cr, al); s.c.set_line_width(en); s.c.stroke()
    def dizi(s):
        """float32 RGBA, ön çarpılmış."""
        s.sf.flush(); a = np.frombuffer(s.sf.get_data(), np.uint8).reshape(s.h, s.w, 4); return a[..., [2, 1, 0, 3]].astype(np.float32) / 255

def _yon(p): p = np.asarray(p); return float(np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]))
def bas(alt, ust, al=1.): return alt * (1 - ust[..., 3:] * al) + ust[..., :3] * al
