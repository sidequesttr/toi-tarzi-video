"""Mutfak seti (Blender/bpy). Karakter yok; karakterlerin gölgesi görünmez vekil gövdelerden düşer.
python3 mutfak.py CIKTI_KLASOR kamera[,kamera] [ornek] [olcek%] [net] [on]   on: yalnız öndeki eşya, saydam fon
python3 mutfak.py CIKTI_KLASOR donus:ilk:son [ornek] [olcek%]                    donmuş an, kamera döner
Her kamera için .json: 2D karakterleri yere oturtmak için izdüşüm."""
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
    else: d.size = boy
    o = bpy.data.objects.new(tur, d); sc.collection.objects.link(o); o.location = yer_
    o.rotation_euler = (Vector(hedef) - Vector(yer_)).to_track_quat("-Z", "Y").to_euler()

duvar = mal("duvar", "#FBF0DE", "#F4D3AC", 7, "benek"); fay = mal("fayans", "#A8D3C6", "#93C2B6", 5, puruz=.25); derz = mal("derz", "#F5EDDD", "#EADDC6", 4)
dolap = mal("dolap", "#9CC9BD", "#8AB9AE", 3); tezgah = mal("tezgah", "#D9A066", "#B97D47", 2.4, "dalga", esnet=(1, 7, 7)); ahsap = mal("ahsap", "#C98A52", "#A4643A", 2.2, "dalga", esnet=(1, 6, 6)); ahsapd = mal("ahsapd", "#D9A26C", "#CC915A", 1.2, "dalga", esnet=(3, 3, .6)); acik = mal("acik", "#F3D3A4", "#EBC48E", 1.2, "dalga", esnet=(1, 4, 4))
beyaz = mal("beyaz", "#FFF6E6", "#F1E0C6", 5); tereyag = mal("perde", "#FFEBB5", "#FBDD96", 6); mercan = mal("mercan", "#F29A85", "#E8836C", 4, puruz=.35); krem = mal("krem", "#FFF1D6", "#F6DDB2", 5)
yesil = mal("yaprak", "#A9DB7C", "#7DBE66", 7); koyu = mal("koyuyesil", "#79BB72", "#58A065", 7); mavi = mal("mavi", "#5E93C9", "#4678B0", 6); hardal = mal("hardal", "#F2BE62", "#E6A648", 6); metal = mal("metal", "#C9CDD6", "#AEB4C2", 6, puruz=.25); zem1 = mal("z1", "#F3DDB6", "#E9CC9C", 2.2, puruz=.35); zem2 = mal("z2", "#E3A47C", "#D9946A", 2.2, puruz=.35)
DY = 3.0
# zemin: damalı karo
kutu(0, .6, -.06, 7, 6, .1, derz, 0)
for i in range(-7, 7):
    for j in range(-5, 7): kutu(i * .5 + .25, j * .5 + .25, -.008, .488, .488, .02, zem1 if (i + j) % 2 else zem2, .006)
# duvarlar; pencere x -2.3..-.7, z 1.12..2.2
kutu(-2.9, DY, 1.4, 1.2, .1, 2.8, duvar, 0); kutu(1.4, DY, 1.4, 4.2, .1, 2.8, duvar, 0); kutu(-1.5, DY, .56, 1.6, .1, 1.12, duvar, 0); kutu(-1.5, DY, 2.5, 1.6, .1, .6, duvar, 0)
kutu(-3.3, .5, 1.4, .1, 5.2, 2.8, duvar, 0); kutu(3.3, .5, 1.4, .1, 5.2, 2.8, duvar, 0); kutu(0, .5, 2.85, 6.8, 5.4, .1, krem, 0)
for x in (-3.24, 3.24): kutu(x, .5, .08, .04, 5, .16, beyaz)
# fayans
for r in range(3):
    for i in range(33):
        x = -3.2 + i * .15 + (r % 2) * .075
        if x < 1.7 and not (-2.36 < x < -.62 and r > 0): kutu(x, DY - .06, 1.0 + r * .15, .142, .03, .142, fay, .012)
# pencere
for x in (-2.3, -1.5, -.7): kutu(x, DY - .02, 1.66, .07, .14, 1.12, beyaz)
for z in (1.12, 1.72, 2.2): kutu(-1.5, DY - .02, z, 1.67, .14, .06, beyaz)
kutu(-1.5, DY - .12, 1.1, 1.85, .28, .05, tezgah)
perde(-2.72, -2.2, DY - .2, 1.0, 2.42, tereyag); perde(-.82, -.3, DY - .2, 1.0, 2.42, tereyag); silindir(-1.5, DY - .2, 2.44, .02, 2.6, ahsap).rotation_euler = (0, math.pi / 2, 0)
# dışarı: bahçe, tepeler
kutu(-1.5, 14, 4, 26, .1, 12, mal("gok", "#A9DAF2", "#E4F3F8", .35, isi=1.0), 0); kutu(-1.5, 9, -.5, 26, 9, .1, yesil, 0)
for x, r in ((-6, 3.2), (-1.5, 2.7), (3, 3.4)): kure(x, 12, -.9, r, mal("tepe%d" % x, "#C4E6A6", "#A3D191", 1.5, isi=.35), (1.5, .5, 1))
for i in range(12):
    x = -5.5 + i * .72 + random.uniform(-.2, .2); y = random.uniform(5.6, 8); r = random.uniform(.32, .5); silindir(x, y, .2, .06, .9, ahsap); kure(x, y, .85, r, random.choice([yesil, koyu, koyu, mercan if i % 5 == 0 else yesil]), (1, 1, 1.15))
# alt dolaplar + tezgâh
for i, x in enumerate((-2.85, -2.25, -1.65, -1.05, -.45, 1.35)):
    kutu(x, DY - .36, .47, .58, .6, .82, dolap); kutu(x, DY - .67, .4, .48, .03, .56, dolap, .02); kutu(x, DY - .67, .78, .48, .03, .13, dolap, .015); kure(x, DY - .7, .78, .022, tezgah); kure(x + (.18 if i % 2 else -.18), DY - .7, .6, .022, tezgah)
kutu(-1.55, DY - .37, .91, 3.25, .68, .06, tezgah); kutu(1.35, DY - .37, .91, .62, .68, .06, tezgah)
# lavabo, musluk
kutu(-1.5, DY - .38, .945, .62, .42, .02, metal, .01); kutu(-1.5, DY - .38, .952, .52, .32, .02, mal("cukur", "#8F98A8"), .01); silindir(-1.5, DY - .14, 1.06, .018, .24, metal); silindir(-1.5, DY - .22, 1.18, .016, .17, metal).rotation_euler = (math.pi / 2, 0, 0)
# ocak
kutu(.55, DY - .36, .45, 1.0, .62, .9, krem, .03); kutu(.55, DY - .68, .42, .78, .03, .46, mal("cam", "#4A3B52", "#5E4A5E", 3, puruz=.15), .03); silindir(.55, DY - .72, .72, .015, .74, metal).rotation_euler = (0, math.pi / 2, 0)
for i in range(4): silindir(.22 + i * .22, DY - .69, .82, .03, .04, mercan).rotation_euler = (math.pi / 2, 0, 0)
kutu(.55, DY - .36, .92, .96, .58, .03, mal("ust", "#5B5566", "#4C4658", 3, puruz=.3), .01)
silindir(.33, DY - .36, 1.03, .16, .2, mercan); silindir(.33, DY - .36, 1.14, .165, .025, mercan); kure(.33, DY - .36, 1.17, .025, krem)
for s in (-1, 1): kure(.33 + s * .18, DY - .36, 1.07, .028, krem, (1.2, .6, .6))
kure(.8, DY - .36, 1.02, .13, mavi, (1, 1, .85)); silindir(.8, DY - .36, 1.13, .05, .03, mavi); kure(.8, DY - .36, 1.16, .02, krem)
# raf: tabak, kavanoz
for z in (1.62, 1.98): kutu(.55, DY - .17, z, 1.7, .24, .04, tezgah)
for i in range(4): o = silindir(-.12 + i * .23, DY - .1, 1.78, .11, .02, [krem, mavi, krem, hardal][i]); o.rotation_euler = (math.pi / 2 - .15, 0, 0)
for i in range(4): silindir(.85 + i * .14, DY - .17, 1.72, .05, .15, [hardal, mercan, yesil, krem][i]); silindir(.85 + i * .14, DY - .17, 1.81, .052, .03, ahsap)
for i in range(5): silindir(-.1 + i * .17, DY - .17, 2.06, .055, .11, [mercan, krem, mavi, hardal, krem][i], .065)
silindir(1.05, DY - .17, 2.07, .08, .13, mercan, .1)
for i in range(12): t = i * .9; kure(1.05 + .11 * math.cos(t), DY - .17 + .06 * math.sin(t), 2.17 - .012 * i + .05 * math.sin(i), .055, random.choice([yesil, koyu]), (1, .7, 1.1))
# buzdolabı
kutu(2.35, DY - .42, .95, .85, .74, 1.8, mercan, .1); kutu(2.35, DY - .8, 1.42, .8, .04, .72, mercan, .05); kutu(2.35, DY - .8, .57, .8, .04, .92, mercan, .05)
for z in (1.25, .85): kutu(2.05, DY - .85, z, .035, .05, .24, metal, .015)
for i, (x, z) in enumerate(((2.45, 1.55), (2.25, 1.62), (2.55, 1.32))): kutu(x, DY - .83, z, .13, .01, .15, [krem, hardal, mavi][i], .002)
# saat, resim
silindir(1.72, DY - .06, 2.18, .17, .05, tezgah).rotation_euler = (math.pi / 2, 0, 0); silindir(1.72, DY - .09, 2.18, .145, .03, beyaz).rotation_euler = (math.pi / 2, 0, 0); kutu(1.72, DY - .11, 2.23, .014, .01, .1, mal("ibre", "#4A3B52"), 0); kutu(1.76, DY - .11, 2.18, .08, .01, .014, mal("ibre2", "#4A3B52"), 0)
for y, z, m1 in ((1.9, 1.7, ("#8CCBD0", "#F5D58A")), (1.2, 1.55, ("#F2B78C", "#EE8A74")), (.5, 1.72, ("#B9D58C", "#F5E3A0"))): kutu(-3.23, y, z, .03, .46, .56, ahsap); kutu(-3.21, y, z, .03, .37, .47, mal("r%f" % y, *m1, 3), 0)
# sol duvar: alçak dolap, saksı, oyuncak sepeti
kutu(-2.98, 1.1, .42, .5, 1.5, .84, acik); [kutu(-2.72, .62 + i * .48, .45, .03, .42, .64, beyaz, .02) for i in range(3)]
silindir(-2.98, 1.6, .97, .12, .24, mavi, .16)
for i in range(18): t = i * .7; kure(-2.98 + .17 * math.cos(t), 1.6 + .17 * math.sin(t), 1.2 + .16 * math.sin(i * 1.7), .11, random.choice([yesil, koyu]), (.8, .5, 1.3))
silindir(-2.98, 1.05, .93, .09, .18, hardal, .11); kure(-2.95, .7, .93, .1, mercan)
# sağ duvar: konsol
kutu(3.0, .9, .45, .45, 1.2, .9, acik); silindir(3.0, 1.2, 1.05, .1, .3, hardal, .07); kutu(3.24, .6, 1.7, .03, .7, .5, ahsap); kutu(3.22, .6, 1.7, .03, .6, .4, mal("rs", "#9CC9D8", "#F0C48A", 3), 0)
# sarkıt lamba
silindir(1.0, 1.4, 2.55, .008, .5, ahsap); silindir(1.0, 1.4, 2.2, .3, .24, hardal, .07); kure(1.0, 1.4, 2.12, .08, mal("ampul", "#FFF0C0", isi=6))
silindir(.6, 1.2, .004, 1.55, .012, mal("hali", "#F5E2BE", "#EACB98", 3)); silindir(.6, 1.2, .006, 1.35, .014, mercan); silindir(.6, 1.2, .008, 1.24, .016, mal("hali2", "#F5E2BE", "#EACB98", 3))
ARKA = set(bpy.data.objects)
# --- öndekiler: masa, mama sandalyesi
MX, MY = 1.05, 1.1
kutu(MX, MY, .72, 1.6, .85, .05, ahsap, .02)
for x in (-.7, .7):
    for y in (-.34, .34): silindir(MX + x, MY + y, .35, .035, .7, ahsapd, .045)
kutu(MX, MY, .749, .62, .87, .012, tereyag, .004); kutu(MX, MY - .438, .66, .62, .008, .19, tereyag, .003)
silindir(MX + .52, MY - .08, .80, .045, .1, mavi, .05); silindir(MX + .52, MY - .08, .851, .043, .004, mal("cay", "#8A4A26")); silindir(MX + .52, MY - .08, .755, .075, .01, krem, .085)
silindir(MX + .1, MY + .12, .80, .09, .08, krem, .13)
for i in range(5): kure(MX + .1 + .05 * math.cos(i * 1.4), MY + .12 + .05 * math.sin(i * 1.4), .87, .045, [mercan, hardal, mercan, yesil, hardal][i])
BX, BY = -.62, 1.05   # mama sandalyesi
kutu(BX, BY - .2, .74, .56, .34, .035, acik, .03)
for x in (-.22, .22): silindir(BX + x * 1.15, BY - .3, .36, .022, .74, ahsapd, .025)
kutu(BX, BY - .3, .25, .46, .04, .05, ahsapd)
ONDE = set(bpy.data.objects) - ARKA
for x in (-.22, .22): silindir(BX + x * 1.15, BY + .22, .55, .022, 1.1, ahsapd, .025)
kutu(BX, BY, .5, .44, .42, .05, acik); kutu(BX, BY + .23, .84, .44, .05, .5, acik, .04)
kutu(MX, MY + .7, .45, .5, .44, .05, ahsapd); kutu(MX, MY + .92, .76, .5, .05, .6, ahsapd, .04)
# gölge vekilleri
vek = mal("vekil", "#B07A70"); V = []
def vekil(*p): o = kure(*p[:3], 1, vek, p[3:]); V.append(o); return o
KISI = [vekil(BX, BY, .75, .17, .15, .28), vekil(BX, BY, 1.18, .22, .2, .22), vekil(-1.75, 2.0, .75, .2, .14, .72), vekil(-1.75, 2.0, 1.5, .2, .18, .2)]
DEDE = [vekil(MX, MY + .6, .85, .26, .18, .45), vekil(MX, MY + .6, 1.38, .22, .2, .22)]

isik("SUN", (-5.2, 9.0, 6.0), 7, "#FFE9C6", (-.4, .8, 0)); isik("AREA", (.3, -1.9, 2.5), 112, "#FFF6EA", (.2, 2.4, .9), 3.2); isik("AREA", (-1.5, 2.75, 1.7), 40, "#E2F1FF", (-.6, 0, .8), 1.4); isik("AREA", (1, 1.4, 2.0), 14, "#FFD48A", (1, 1.4, 0), .3)
# duvara düşen pencere ışığı: spot + çıta gölgesi
d = bpy.data.lights.new("spot", "SPOT"); d.energy = 900; d.color = lin("#FFE3B4")[:3]; d.spot_size = math.radians(24); d.shadow_soft_size = .015; d.spot_blend = .3; o = bpy.data.objects.new("spot", d); sc.collection.objects.link(o); o.location = (-2.6, -1.9, 2.5); o.rotation_euler = (Vector((1.6, 3, 1.55)) - o.location).to_track_quat("-Z", "Y").to_euler(); G = o.matrix_basis
kara = mal("kara", "#101010"); G = o.rotation_euler.to_matrix().to_4x4(); G.translation = o.location
for x, y, sx, sy in ((0, 0, .012, .4), (0, 0, .4, .012), (-.23, 0, .26, .6), (.23, 0, .26, .6), (0, .2, .6, .2), (0, -.2, .6, .2)):
    q = kutu(0, 0, 0, sx, sy, .002, kara, 0); q.matrix_world = G @ __import__("mathutils").Matrix.Translation((x, y, -1.0)); V.append(q)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = lin("#F1ECF2"); w.node_tree.nodes["Background"].inputs[1].default_value = .42
for v in V: v.visible_camera = False
k = bpy.data.cameras.new("k"); ko = bpy.data.objects.new("k", k); sc.collection.objects.link(ko); sc.camera = ko
# kamera: konum, bakış, lens, odak mesafesi, f
KAMS = dict(genis=((.12, -2.2, 1.42), (.08, 2, 1.06), 29, 3.5, 1.1), genis2=((.12, -2.2, 1.42), (.08, 2, 1.06), 29, 3.5, 1.1), dede=((-.55, .55, 1.02), (1.25, 2.6, 1.42), 30, .45, .85), bebek=((1.0, .7, 1.2), (-2.6, 1.55, 1.12), 32, .45, .8), masa=((.55, .45, 1.35), (1.25, 1.75, .72), 32, .3, .7),
    anne=((-.75, .7, 1.45), (-1.75, 3, 1.5), 30, .5, .55), ucus=((-.3, -.3, 1.25), (.25, 3, 1.75), 28, .6, .6), serce=((-.75, .35, 1.3), (.9, 2.6, 1.02), 32, .35, .7), tepsi=((-.62, .25, 1.35), (-.35, 1.9, .78), 30, .55, .6), yuz2=((-.5, .2, 1.15), (1.1, 2.8, 1.28), 34, .8, .6))
sc.render.engine = "CYCLES"; sc.cycles.samples = ORNEK; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.render.use_persistent_data = True
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1920, 1080, OLCEK
sc.view_settings.view_transform = "Standard"; sc.render.image_settings.file_format = "PNG"
def kur(yer, bakis, lens, odak, f):
    ko.location = yer; ko.rotation_euler = (Vector(bakis) - ko.location).to_track_quat("-Z", "Y").to_euler(); k.lens = lens; k.dof.use_dof = not NET; k.dof.focus_distance = odak; k.dof.aperture_fstop = f
def onlu(ac):
    for o in bpy.data.objects:
        if o.type == "MESH" and o not in V: o.visible_camera = (o in ONDE) if ac else True
    sc.render.film_transparent = ac; sc.render.image_settings.color_mode = "RGBA" if ac else "RGB"
def cek(ad, bilgi):
    for o in KISI: o.hide_render = not ad.startswith(("genis", "donus"))
    for o in DEDE: o.hide_render = not ad.startswith(("genis", "donus")) or ad.startswith("genis2")
    bpy.context.view_layer.update(); json.dump(dict(m=[list(r) for r in ko.matrix_world.inverted()], lens=k.lens), open(f"{KL}/{ad}.json", "w")); sc.render.filepath = f"{KL}/{ad}.png"; bpy.ops.render.render(write_still=True)
if KAM.startswith("donus"):
    _, i0, i1 = KAM.split(":"); N = 52
    for i in range(int(i0), int(i1)):
        t = i / (N - 1); t = t * t * (3 - 2 * t) * .55 + t * .45; b = math.radians(-20 + 40 * t); r = 3.55 - .5 * t; h = Vector((-.1, 1.25, 1.05))
        kur((h.x + r * math.sin(b), h.y - r * math.cos(b), 1.35 - .25 * math.sin(t * math.pi)), tuple(h), 27, r, .9)
        for on in (False, True):
            onlu(on); cek(f"donus_{i:03d}" + ("_on" if on else ""), None)
else:
    for ad in KAM.split(","): kur(*KAMS[ad]); onlu(ON); cek(ad + ("_on" if ON else ""), None)
