"""Cairo kurulu olmayan bilgisayar (Mac, Windows) için aynı çizim dili, skia-python ile. cizer.py cairo bulamazsa bunu kullanır.
Yalnız cizer.py'nin kullandığı işlevler var."""
import skia, numpy as np
FORMAT_ARGB32 = 0; LINE_JOIN_ROUND = LINE_CAP_ROUND = 1; FILL_RULE_WINDING = 0; OPERATOR_CLEAR, OPERATOR_OVER = 0, 2
class ImageSurface:
    def __init__(s, bicim, w, h):
        s.a = np.zeros((h, w, 4), np.uint8); s.yuzey = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(w, h, skia.ColorType.kBGRA_8888_ColorType, skia.AlphaType.kPremul_AlphaType), s.a)
    def flush(s): s.yuzey.flushAndSubmit()
    def get_data(s): return s.a.tobytes()
def _renk(r, g, b, a): return skia.Color4f(r, g, b, a)
class _Gecis:
    def __init__(s): s.yer, s.renk = [], []
    def add_color_stop_rgba(s, k, r, g, b, a): s.yer.append(float(k)); s.renk.append(_renk(r, g, b, a).toColor())
class LinearGradient(_Gecis):
    def __init__(s, x0, y0, x1, y1): super().__init__(); s.p = (x0, y0, x1, y1)
    def golgeci(s): x0, y0, x1, y1 = s.p; return skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], s.renk, s.yer)
class RadialGradient(_Gecis):
    def __init__(s, x0, y0, r0, x1, y1, r1): super().__init__(); s.p = (x1, y1, r1)
    def golgeci(s): x, y, r = s.p; return skia.GradientShader.MakeRadial(skia.Point(x, y), max(r, 1e-3), s.renk, s.yer)
class Context:
    def __init__(s, sf): s.t = sf.yuzey.getCanvas(); s.sf = sf; s.yol = skia.Path(); s.kaynak = (0, 0, 0, 1); s.en = 2.; s.islem = OPERATOR_OVER; s.yigin = []; s.grup = []
    def set_line_join(s, _): pass
    def set_line_cap(s, _): pass
    def set_fill_rule(s, _): pass
    def set_line_width(s, w): s.en = w
    def set_operator(s, o): s.islem = o
    def save(s): s.t.save(); s.yigin.append((s.kaynak, s.en, s.islem))
    def restore(s): s.t.restore(); s.kaynak, s.en, s.islem = s.yigin.pop()
    def translate(s, x, y): s.t.translate(float(x), float(y))
    def rotate(s, r): s.t.rotate(float(np.degrees(r)))
    def scale(s, x, y): s.t.scale(float(x), float(y))
    def get_matrix(s): m = s.t.getTotalMatrix(); return m.getScaleX(), m.getSkewY(), m.getSkewX(), m.getScaleY(), m.getTranslateX(), m.getTranslateY()
    def user_to_device(s, x, y): a, b, c, d, e, f = s.get_matrix(); return a * x + c * y + e, b * x + d * y + f
    def new_path(s): s.yol = skia.Path()
    def new_sub_path(s): pass
    def move_to(s, x, y): s.yol.moveTo(float(x), float(y))
    def line_to(s, x, y): s.yol.lineTo(float(x), float(y))
    def close_path(s): s.yol.close()
    def rectangle(s, x, y, w, h): s.yol.addRect(skia.Rect.MakeXYWH(x, y, w, h))
    def set_source_rgba(s, r, g, b, a=1): s.kaynak = (r, g, b, a)
    def set_source(s, k): s.kaynak = k
    def _boya(s, cizgi=False):
        p = skia.Paint(AntiAlias=True)
        if cizgi: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(float(s.en)); p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap)
        if s.islem == OPERATOR_CLEAR: p.setBlendMode(skia.BlendMode.kClear)
        if isinstance(s.kaynak, tuple): p.setColor4f(_renk(*s.kaynak))
        elif isinstance(s.kaynak, _Gecis): p.setShader(s.kaynak.golgeci())
        return p
    def fill(s): s.t.drawPath(s.yol, s._boya()); s.new_path()
    def stroke(s): s.t.drawPath(s.yol, s._boya(True)); s.new_path()
    def clip(s): s.t.clipPath(s.yol, skia.ClipOp.kIntersect, True); s.new_path()
    # grup: saveLayer yerine ayrı yüzey; paint_with_alpha ile geri basılır
    def push_group(s):
        g = ImageSurface(0, s.sf.a.shape[1], s.sf.a.shape[0]); m = s.t.getTotalMatrix(); s.grup.append((s.t, s.kaynak, s.en, s.islem)); s._g = getattr(s, "_g", []); s._g.append(g); s.t = g.yuzey.getCanvas(); s.t.setMatrix(m)
    def pop_group_to_source(s):
        g = s._g.pop(); g.flush(); s.t, _, s.en, s.islem = s.grup.pop(); s.kaynak = g.yuzey.makeImageSnapshot()
    def paint(s): s.paint_with_alpha(1.)
    def paint_with_alpha(s, al):
        if isinstance(s.kaynak, skia.Image): s.t.save(); s.t.resetMatrix(); s.t.drawImage(s.kaynak, 0, 0, skia.SamplingOptions(), skia.Paint(Alphaf=al)); s.t.restore()
        else:
            p = s._boya()
            if isinstance(s.kaynak, tuple): p.setAlphaf(s.kaynak[3] * al)
            s.t.drawPaint(p)
