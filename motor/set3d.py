"""Blender setlerinin ortak parçaları: malzeme, kutu, küre, perde, ışık, kamera. Set dosyaları `from set3d import *` der, eşyayı kurar, `bitir(KAMS, ...)` ile çizdirir.
Çalıştırma: python3 toi.py oda IS SET kamera[,kamera] [--hizli]. Elle: blender -b --python SET.py -- CIKTI kamera[,kamera] [örnek] [ölçek%] [net] [on]"""
import bpy, math, random, sys, json, os
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]; KL = a[0]; KAM = a[1]; S = [x for x in a[2:] if x.isdigit()]; ORNEK = int(S[0]) if S else 32; OLCEK = int(S[1]) if len(S) > 1 else 100; NET = "net" in a; ON = "on" in a
random.seed(7); os.makedirs(KL, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene

def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return (*[x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c], 1)

def mal(ad, renk, renk2=None, olcek=6, tur="noise", isi=0, puruz=.7, esnet=(1, 1, 1)):
    """Dokulu malzeme: iki yakın renk arasında gürültü, ahşap damarı ya da duvar kâğıdı beneği."""
    m = bpy.data.materials.new(ad); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links
    b = n["Principled BSDF"]; b.inputs["Roughness"].default_value = puruz; b.inputs["Base Color"].default_value = lin(renk)
    if isi:
        b.inputs["Emission Color"].default_value = lin(renk); b.inputs["Emission Strength"].default_value = isi
    if renk2:
        k = n.new("ShaderNodeTexCoord"); mp = n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = esnet
        t = n.new({"noise": "ShaderNodeTexNoise", "dalga": "ShaderNodeTexWave", "benek": "ShaderNodeTexVoronoi"}[tur])
        t.inputs["Scale"].default_value = olcek
        if tur == "dalga": t.inputs["Distortion"].default_value = 5; t.inputs["Detail"].default_value = 3
        r = n.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].color = lin(renk); r.color_ramp.elements[1].color = lin(renk2)
        if tur == "benek": r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .16, .2; r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = lin(renk2), lin(renk)
        l.new(k.outputs["Object"], mp.inputs[0]); l.new(mp.outputs[0], t.inputs["Vector"])
        l.new(t.outputs["Distance" if tur == "benek" else 0], r.inputs[0]); l.new(r.outputs[0], b.inputs["Base Color"])
        if isi: l.new(r.outputs[0], b.inputs["Emission Color"])
    return m

def kutu(x, y, z, sx, sy, sz, m, r=.015):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z)); o = bpy.context.object; o.scale = (sx, sy, sz)
    bpy.ops.object.transform_apply(location=False, scale=True)
    if r:
        q = o.modifiers.new("b", "BEVEL"); q.width = min(r, sx / 3, sy / 3, sz / 3); q.segments = 3
    o.data.materials.append(m); return o

def kure(x, y, z, r, m, s=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=r, location=(x, y, z)); o = bpy.context.object
    o.scale = s; bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o

def silindir(x, y, z, r, h, m, r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=r, radius2=r if r2 is None else r2, depth=h, location=(x, y, z)); o = bpy.context.object
    bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o

def perde(x0, x1, y, z0, z1, m):
    n = 90; v = []; f = []
    for i in range(n + 1):
        t = i / n; x = x0 + (x1 - x0) * t; d = .055 * math.sin(t * 34) + .02 * math.sin(t * 11)
        v += [(x, y + d, z0), (x + .02 * math.sin(t * 9), y + d * .7, z1)]
        if i: f.append((2 * i - 2, 2 * i, 2 * i + 1, 2 * i - 1))
    me = bpy.data.meshes.new("perde"); me.from_pydata(v, [], f); o = bpy.data.objects.new("perde", me); sc.collection.objects.link(o); me.materials.append(m)
    for p in me.polygons: p.use_smooth = True

def isik(tur, yer_, guc, renk, hedef, boy=1):
    d = bpy.data.lights.new(tur, tur); d.energy = guc; d.color = lin(renk)[:3]
    if tur == "SUN": d.angle = math.radians(1.2)
    elif tur == "AREA": d.size = boy
    else: d.shadow_soft_size = min(boy, .3)
    o = bpy.data.objects.new(tur, d); sc.collection.objects.link(o); o.location = yer_
    o.rotation_euler = (Vector(hedef) - Vector(yer_)).to_track_quat("-Z", "Y").to_euler()


V = []   # kamerada görünmeyen gölge vekilleri
def vekil(*p):
    m = bpy.data.materials.get("vekil") or mal("vekil", "#B07A70"); o = kure(*p[:3], 1, m, p[3:]); V.append(o); return o
def halkaT(x, y, z, R, r, m, don_=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=64, minor_segments=14, location=(x, y, z), rotation=don_); o = bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o
def tup(p, r, m):
    """Noktalardan geçen boru (sap, dal, kablo)."""
    k = bpy.data.curves.new("tup", "CURVE"); k.dimensions = "3D"; k.bevel_depth = r; k.bevel_resolution = 4; s = k.splines.new("NURBS"); s.points.add(len(p) - 1); s.use_endpoint_u = True; s.order_u = 3
    for q, u in zip(s.points, p): q.co = (*u, 1)
    o = bpy.data.objects.new("tup", k); sc.collection.objects.link(o); k.materials.append(m); return o
def bitki(x, y, z, n, R, ms, saksi, h=.24, s=(.55, .4, 1.4)):
    silindir(x, y, z + h / 2, R * .7, h, saksi, R * .95); halkaT(x, y, z + h, R * .95, .018, saksi)
    for i in range(n):
        t = i * 2.4; q = .35 + .65 * (i / n); o = kure(x + R * 1.25 * q * math.cos(t), y + R * 1.0 * q * math.sin(t), z + h + R * (1.9 - 1.3 * q) + .02 * math.sin(i * 3), R * .62, ms[i % len(ms)], s); o.rotation_euler = (math.sin(t) * -.9 * q, math.cos(t) * .9 * q, t)
def cicek(x, y, z, r, m, orta):
    for i in range(6): b = i * math.pi / 3; kure(x + r * .75 * math.cos(b), y - .004, z + r * .75 * math.sin(b), r * .5, m, (1, .5, 1))
    kure(x, y - r * .35, z, r * .42, orta)
def cerceve(x, y, z, w, h, m, ic, yon="y"):
    if yon == "y": kutu(x, y, z, w, .035, h, m, .012); kutu(x, y - .02, z, w - .07, .02, h - .07, ic, 0)
    else: s = yon; kutu(x, y, z, .035, w, h, m, .012); kutu(x + s * .02, y, z, .02, w - .07, h - .07, ic, 0)
def pencere_isigi(yer_, hedef, guc=900, aci=24, bol=(.23, .2)):
    """Duvara düşen kare kare pencere ışığı: spot + çıta."""
    d = bpy.data.lights.new("spot", "SPOT"); d.energy = guc; d.color = lin("#FFE3B4")[:3]; d.spot_size = math.radians(aci); d.shadow_soft_size = .015; d.spot_blend = .3; o = bpy.data.objects.new("spot", d); sc.collection.objects.link(o); o.location = yer_
    o.rotation_euler = (Vector(hedef) - o.location).to_track_quat("-Z", "Y").to_euler(); G = o.rotation_euler.to_matrix().to_4x4(); G.translation = o.location; kara = mal("kara", "#101010"); a, b = bol
    for x, y, sx, sy in ((0, 0, .012, .4), (0, 0, .4, .012), (-a, 0, .26, .6), (a, 0, .26, .6), (0, b, .6, .2), (0, -b, .6, .2)):
        q = kutu(0, 0, 0, sx, sy, .002, kara, 0); q.matrix_world = G @ __import__("mathutils").Matrix.Translation((x, y, -1.0)); V.append(q)
def dunya(renk="#F1ECF2", guc=.42):
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = lin(renk); w.node_tree.nodes["Background"].inputs[1].default_value = guc
def bitir(KAMS, ONDE=(), GENIS=(), KISI=(), yol=None, onluyol=True):
    """KAMS: ad -> (konum, bakış, lens, odak, f). KISI vekilleri yalnız GENIS kameralarda gölge atar. yol: {ad: (N, fn(t)->kamera)} hareketli çekim."""
    for v in V: v.visible_camera = False
    k = bpy.data.cameras.new("k"); ko = bpy.data.objects.new("k", k); sc.collection.objects.link(ko); sc.camera = ko
    sc.render.engine = "CYCLES"; sil = True
    try: import _cycles; sil = getattr(_cycles, "with_openimagedenoise", True)
    except ImportError: pass
    if not sil: print("GURULTU SILICI YOK: ornek sayisi 5 kat artirildi, kalani oda_al.py temizler"); open(f"{KL}/gurultulu", "w").close()
    sc.cycles.samples = ORNEK if sil else ORNEK * 5; sc.cycles.use_denoising = sil; sc.cycles.max_bounces = 5; sc.render.use_persistent_data = True
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1920, 1080, OLCEK; sc.view_settings.view_transform = "Standard"; sc.render.image_settings.file_format = "PNG"
    def kur(yer, bakis, lens, odak, f, yukari="Y"):
        ko.location = yer; ko.rotation_euler = (Vector(bakis) - ko.location).to_track_quat("-Z", yukari).to_euler(); k.lens = lens; k.dof.use_dof = not NET; k.dof.focus_distance = odak; k.dof.aperture_fstop = f
    def cek(ad, genis, on):
        for o in KISI: o.hide_render = not genis
        for o in bpy.data.objects:
            if o.type in ("MESH", "CURVE") and o not in V: o.visible_camera = (o in ONDE) if on else True
        sc.render.film_transparent = on; sc.render.image_settings.color_mode = "RGBA" if on else "RGB"; ad += "_on" if on else ""
        bpy.context.view_layer.update(); json.dump(dict(m=[list(r) for r in ko.matrix_world.inverted()], lens=k.lens), open(f"{KL}/{ad}.json", "w")); sc.render.filepath = f"{KL}/{ad}.png"
        bpy.ops.render.render(write_still=True)
    if ":" in KAM:
        ad, i0, i1 = KAM.split(":"); N, fn = yol[ad]
        for i in range(int(i0), int(i1)):
            kur(*fn(i / (N - 1))); cek(f"{ad}_{i:03d}", True, False)
            if ONDE and onluyol: cek(f"{ad}_{i:03d}", True, True)
    else:
        for ad in KAM.split(","): kur(*KAMS[ad]); cek(ad, ad in GENIS, ON)
