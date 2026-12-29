"""Bahçede taş kuyu. Kamera tam tepeden başlar, geriye ve aşağı süzülür. Karakter ve su halkası 2D."""
from set3d import *
cim = mal("cim", "#A8CF6E", "#8DBB58", 9); cim2 = mal("cim2", "#BBD97F", "#9CC665", 5); koyu = mal("koyu", "#6DA957", "#578F49", 6); tas = [mal("t%d" % i, h, h2, 5) for i, (h, h2) in enumerate((("#EBD9BC", "#D8C09B"), ("#DCC6A6", "#C7AC86"), ("#F3E4C9", "#E1CCA8"), ("#D3C3B4", "#BFAC9C")))]; derz = mal("derz", "#A98F74", "#927A62", 6); ahsap = mal("ahsap", "#C98A52", "#A4643A", 2.2, "dalga", esnet=(1, 6, 6)); koyuah = mal("koyuah", "#96603A", "#7A4A2C", 2.2, "dalga", esnet=(1, 6, 6)); beyaz = mal("beyaz", "#FFF6E6", "#F1E0C6", 5); mercan = mal("mercan", "#F0836A", "#E06C54", 4); hardal = mal("hardal", "#F5C257", "#E8AC40", 5); pembe = mal("pembe", "#F7A3B8", "#EE8BA4", 4); lila = mal("lila", "#B79BE0", "#A486D2", 4); metal = mal("metal", "#C6CDD8", "#A8B1C0", 6, puruz=.3); su = mal("su", "#3FA5AE", "#338F9B", 2, puruz=.15); ic = mal("ic", "#6E6A70", "#565560", 6); krem = mal("krem", "#FBE9CC", "#F0D6AE", 4); yol = mal("yol", "#E9D3AC", "#D9BE92", 8); toprak = mal("toprak", "#C9A170", "#B78C5C", 8)
kutu(0, 4, -.05, 30, 20, .1, cim, 0)
R0, R1, HK = .50, .74, .72
silindir(0, 0, HK - .5, R0 + .02, .02, su)
# iç duvar + taş sıraları
bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=R0 + .03, depth=HK, location=(0, 0, HK / 2), end_fill_type="NOTHING"); bpy.context.object.data.materials.append(ic); bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=R1 - .025, depth=HK - .06, location=(0, 0, HK / 2 - .02), end_fill_type="NOTHING"); bpy.context.object.data.materials.append(derz); bpy.ops.object.shade_smooth()
def yay_tas(b0, b1, r0, r1, z0, z1, m):
    n = 8; v = []; f = []
    for i in range(n + 1):
        b = b0 + (b1 - b0) * i / n
        for r in (r0, r1):
            for z in (z0, z1): v.append((r * math.cos(b), r * math.sin(b), z))
    for i in range(n):
        a = i * 4; f += [(a, a + 4, a + 5, a + 1), (a + 2, a + 3, a + 7, a + 6), (a + 1, a + 5, a + 7, a + 3), (a, a + 2, a + 6, a + 4)]
    f += [(0, 1, 3, 2), (n * 4, n * 4 + 2, n * 4 + 3, n * 4 + 1)]; me = bpy.data.meshes.new("tas"); me.from_pydata(v, [], f); me.validate(); me.update(); o = bpy.data.objects.new("tas", me); sc.collection.objects.link(o); me.materials.append(m)
    q = o.modifiers.new("b", "BEVEL"); q.width = .022; q.segments = 3; q.limit_method = "ANGLE"
    bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode="OBJECT"); o.select_set(False); return o
for k in range(3):
    n = 13; d = .5 * (k % 2)
    for i in range(n): b = 2 * math.pi / n; g = random.uniform(.012, .02); yay_tas((i + d) * b + g, (i + 1 + d) * b - g, R1 - .13, R1 + random.uniform(-.012, .012), .0 + k * .205 + .01, (k + 1) * .205, random.choice(tas))
n = 12
for i in range(n): b = 2 * math.pi / n; yay_tas(i * b + .016, (i + 1) * b - .016, R0 - .005, R1 + .035, HK - .10 + random.uniform(-.004, .004), HK + random.uniform(-.004, .006), tas[(i * 5) % 4])
# çevre: taş yol, çiçek, çit, ağaç, ev
for i in range(22): b = i * 2 * math.pi / 22; r = 1.0 + .05 * (i % 2); kure(r * math.cos(b), r * math.sin(b), .0, .13, tas[i % 4], (1, .85, .25)).rotation_euler = (0, 0, b)
for i in range(9): kure(-.1 + .18 * math.sin(i * 1.7), -1.35 - i * .36, .0, .2, tas[i % 4], (1.1, .8, .16))
R = random.Random(3); _m = {}
def hiz(tur, m, x, y, z, s, a=(0, 0, 0)):
    """Çok sayıda küçük eşya: tek ağ, bağlı kopya (bpy.ops yüzlerce eşyada sürünür)."""
    k = (tur, m.name)
    if k not in _m: o = kure(0, 0, -9, 1, m) if tur == "kure" else silindir(0, 0, -9, 1, 1, m, .12); _m[k] = o.data
    o = bpy.data.objects.new("h", _m[k]); o.location = (x, y, z); o.scale = s; o.rotation_euler = a; sc.collection.objects.link(o)
for i in range(520):
    b = R.uniform(0, 2 * math.pi); r = 1.18 + 3.6 * R.random() ** .8; x, y = r * math.cos(b), r * math.sin(b) + .5
    if math.hypot(x, y) < 1.15 or abs(x + .1) < .34 and y < 0: continue
    for q in range(3): hiz('dal', [cim2, koyu, cim][q], x + R.uniform(-.03, .03), y + R.uniform(-.03, .03), .05, (.012, .012, R.uniform(.08, .16)), (R.uniform(-.4, .4), R.uniform(-.4, .4), 0))
for i in range(70):
    b = R.uniform(0, 2 * math.pi); r = 1.15 + 2.6 * R.random(); x, y = r * math.cos(b), r * math.sin(b) + .4
    if math.hypot(x, y) < 1.12 or abs(x + .1) < .34 and y < 0: continue
    m = [pembe, hardal, beyaz, lila, mercan][i % 5]; hiz('dal', koyu, x, y, .08, (.009, .009, .16)); [hiz('kure', m, x + .03 * math.cos(k * 1.257), y + .03 * math.sin(k * 1.257), .165, (.024, .024, .015)) for k in range(5)]; hiz('kure', hardal if m is not hardal else mercan, x, y, .175, (.018,) * 3)
silindir(1.12, -.15, .14, .12, .28, ahsap, .15); halkaT(1.12, -.15, .22, .147, .012, metal); halkaT(1.12, -.15, .08, .135, .012, metal); silindir(1.12, -.15, .27, .135, .01, mal("su2", "#6CC3CB", puruz=.1)); halkaT(1.12, -.15, .30, .14, .008, metal, (1.2, 0, .4))
for i in range(5): halkaT(-1.2, -.1, .02 + i * .03, .13 - .01 * i, .018, krem)   # ip
for i in range(40): x = -5.8 + i * .3; kutu(x, 3.6, .38, .19, .04, .72, beyaz, .03); o = kutu(x, 3.6, .74, .135, .04, .135, beyaz, .02); o.rotation_euler = (0, .785, 0)
for z in (.22, .55): kutu(0, 3.64, z, 12, .04, .07, beyaz)
ap = [mal("ap%d" % i, h, h2, 5, isi=.12) for i, (h, h2) in enumerate((("#9CCB67", "#86B954"), ("#B5D777", "#9CC665")))]
def agac(x, y, s): silindir(x, y, .7 * s, .13 * s, 1.5 * s, koyuah, .09 * s); [kure(x + a * s, y + b * s, z * s, r * s, ap[k % 2]) for k, (a, b, z, r) in enumerate(((0, 0, 2.0, .75), (.55, .1, 1.7, .5), (-.55, -.1, 1.75, .52), (.2, -.35, 1.6, .45), (-.1, .1, 2.5, .5)))]; [kure(x + .7 * s * math.cos(k * 2.1), y - .55 * s, (1.6 + .5 * math.sin(k * 1.3)) * s, .07 * s, mercan) for k in range(6)]
agac(-2.6, 4.6, 1.15); agac(3.6, 5.4, 1.3); agac(-5.2, 6, 1.3)
kutu(1.0, 7.2, .95, 3.0, 2.2, 1.9, mal("ev", "#FBE9CC", "#F3DAB2", 3, isi=.15), .03)
me = bpy.data.meshes.new('kalkan'); me.from_pydata([(-.46, 5.72, 1.88), (2.46, 5.72, 1.88), (1.0, 5.72, 2.86)], [], [(0, 1, 2)]); o = bpy.data.objects.new('kalkan', me); sc.collection.objects.link(o); me.materials.append(bpy.data.materials['ev'])
for s in (-1, 1): o = kutu(1.0 + s * .85, 7.2, 2.35, 2.05, 2.5, .1, mal("cati%d" % s, "#E5785C", "#D3654A", 3, "dalga", isi=.1), .02); o.rotation_euler = (0, s * .55, 0)
kutu(1.0, 6.08, .62, .5, .06, 1.2, mal("kapi", "#5FA7A0", "#4F958E", 3), .03); [kutu(1.0 + s * .95, 6.08, 1.1, .55, .06, .55, mal("pcam%d" % s, "#BFE6EE", isi=.3), .02) for s in (-1, 1)]; [kutu(1.0 + s * .95, 6.03, .78, .66, .16, .1, ahsap, .02) for s in (-1, 1)]; [kure(1.0 + s * .95 + d, 6.0, .88, .09, m) for s in (-1, 1) for d, m in ((-.2, mercan), (0, pembe), (.2, hardal))]
kutu(0, 26, 6, 70, .1, 26, mal("gok", "#CDEBF5", "#FFF3D8", .16, isi=1.0), 0)
for x, r in ((-9, 5), (0, 4.2), (10, 5.5)): kure(x, 19, -1.6, r, mal("tepe%d" % x, "#B9DC92", "#A2CD7E", 1.2, isi=.3), (1.6, .5, 1))
KISI = [vekil(-.36, 1.02, .55, .2, .15, .34), vekil(-.36, .92, 1.12, .2, .18, .2), vekil(.62, 1.35, .8, .24, .16, .66), vekil(.62, 1.35, 1.52, .22, .2, .22)]
isik("SUN", (-5, -2.2, 7), 3.5, "#FFEBC8", (0, 0, 0)); isik("AREA", (1, -4, 4), 105, "#FFF6EC", (0, 1, .5), 4); dunya("#EAF1F8", .5)
yum = lambda q: q * q * (3 - 2 * q)
def git(t):
    e = yum(min(1, max(0, (t - .12) / .88))); e2 = yum(min(1, max(0, (t - .05) / .8))); yer = (0, -.0 - 2.75 * e, 2.55 - 1.0 * e2 + .0); bak = (0 + .08 * e, .001 + .72 * e, .22 + .78 * e); return (yer, bak, 34 - 4 * e, max(.6, (Vector(yer) - Vector((0, .3, .8))).length), 2.4)
bitir(dict(tepe=((0, 0, 3.55), (0, .0005, .22), 30, 2.9, 3.0), dip=((0, 0, .27), (0, .0005, 3), 9.5, .55, 8), ust=git(0), orta=git(.45), son=git(1)), (), ("ust", "orta", "son"), KISI, dict(kuyu=(55, git)))
