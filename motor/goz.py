"""Göz listesi: her çekimin üç anını tek resme koyar, evet/hayır formunu yazar. --kontrol: formda boş ya da HAYIR kalan var mı."""
import sys, os, re, json
from isyukle import S, C, IS, CIKTI, KARE, damga
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = CIKTI + "/goz"; FORM = K + "/goz-formu.md"; ad = os.path.basename(IS)
def sorular():
    q = [re.split(r"\s*\|\s*", l.strip().strip("|").strip()) for l in open(B + "/GOZ-LISTESI.md", encoding="utf-8") if re.match(r"\| [A-Z]\d", l)]
    return [x for x in q if len(x) == 4]
Q = sorular(); COZ = {x[0]: x[3] for x in Q}
if "--kontrol" in sys.argv:
    if not os.path.exists(FORM): sys.exit(f"HATA: form yok. Önce: python3 toi.py goz {ad}")
    bos = []; hay = []; cek = ""; n = 0
    for l in open(FORM, encoding="utf-8"):
        m = re.match(r"## (\S+)", l); cek = m.group(1) if m else cek; m = re.match(r"- ([A-Z]\d) .*\? *:?(.*)$", l)
        if not m: continue
        n += 1; c = m.group(2).strip(" :*.`").upper().replace("İ", "I")
        if c.startswith("EVET"): continue
        (hay if c.startswith("HAYIR") else bos).append(f"{cek} {m.group(1)}" + (f"  yap: {COZ.get(m.group(1), '')}" if c.startswith("HAYIR") else ""))
    print(*(["CEVAPSIZ: " + ", ".join(bos)] if bos else []), *("HAYIR  " + h for h in hay), sep="\n"); eski = open(K + "/damga.txt").read() != damga()
    if eski: print("BAYAT  sahne.py bu formdan sonra değişti; videoyu çiz, formu yeniden çıkar")
    print(f"{n} soru, {len(bos)} cevapsız, {len(hay)} hayır" if bos or hay or eski else "GÖZ LİSTESİ TAMAM"); sys.exit(int(bool(bos or hay or eski)))
os.makedirs(K, exist_ok=True); f = ImageFont.truetype(B + "/motor/yazi/Lato-Bold.ttf", 26); Y = []; FILM = []
PL = {}
y = IS + "/cekim-listesi.json"
if os.path.exists(y): PL = {q["ad"]: q for q in json.load(open(y, encoding="utf-8"))["cekimler"]}
PL2 = getattr(S, "PLAN", {}); eksik = 0
ALT = json.load(open(IS + "/altyazi.json", encoding="utf-8")) if os.path.exists(IS + "/altyazi.json") else []; FA = ImageFont.truetype(B + "/motor/yazi/Lato-Black.ttf", 68)
def altyazili(g, i):  # videodaki yerinde ve boyunda altyazı: elin, yüzün üstüne geliyor mu burada görülür
    m = next((m for b, s, m in ALT if b <= i / 25 < s), ""); im = Image.fromarray(g[..., ::-1].copy()); d = ImageDraw.Draw(im); d.text(((1920 - d.textlength(m, font=FA)) / 2, 908), m, font=FA, fill=(255, 255, 255), stroke_width=8, stroke_fill=(44, 17, 102)) if m else None
    return np.array(im)[..., ::-1]
for (an, n), b in zip(((q[0], q[2]) for q in C.CEKIM), C.BAS):
    G = []
    for u in (.12, .5, .88):
        i = min(n - 1, int(n * u)); p = f"{KARE}/{int(b) + i:04d}.png"; g = cv2.imread(p) if os.path.exists(p) else None
        if g is None: eksik += 1; g = (np.clip(C.kare(int(b) + i)[..., ::-1], 0, 1) * 255 + .5).astype(np.uint8)
        G.append(altyazili(g, int(b) + i))
    kucuk = G[1]
    ust = cv2.resize(G[1], (1280, 720), interpolation=3); alt = np.hstack([cv2.resize(q, (640, 360), interpolation=3) for q in (G[0], G[2])]); im = Image.fromarray(np.vstack([ust, alt])[..., ::-1].copy()); d = ImageDraw.Draw(im)
    for s, xy in ((f"{an}  orta", (12, 8)), ("baş", (12, 728)), ("son", (652, 728))): d.text(xy, s, font=f, fill=(255, 255, 255), stroke_width=4, stroke_fill=(44, 17, 102))
    im.save(f"{K}/{an}.jpg", quality=90); FILM.append((an, cv2.resize(kucuk, (384, 216), interpolation=3))); p = PL.get(an, {}); plan = PL2.get(an) or p.get("plan") or ""
    Y += [f"\n## {an} ({plan or 'plan belirsiz: aşağıdakilerden uymayan soruya EVET yaz'})", f"Resim: `{an}.jpg`" + (f"  Görünmesi gereken: {p['gorunen']}" if p.get("gorunen") else "") + (f"  Söylenen: {p['metin']}" if p.get("metin") else ""), ""]
    Y += [f"- {q[0]} {q[2]} : " for q in Q if q[1] == "hepsi" or q[1] == plan or (not plan and q[1] != "film")]
while len(FILM) % 5: FILM.append(("", FILM[0][1] * 0 + 255))
R = []
for an, g in FILM: im = Image.fromarray(g[..., ::-1].copy()); ImageDraw.Draw(im).text((8, 6), an, font=f, fill=(255, 255, 255), stroke_width=4, stroke_fill=(44, 17, 102)); R.append(np.array(im)[..., ::-1])
cv2.imwrite(K + "/film.jpg", np.vstack([np.hstack(R[i:i + 5]) for i in range(0, len(R), 5)]), [1, 90])
Y += ["\n## film", "Resim: `film.jpg` ve videonun kendisi", ""] + [f"- {q[0]} {q[2]} : " for q in Q if q[1] == "film"]
if os.path.exists(FORM): os.replace(FORM, K + "/goz-formu-onceki.md")
open(FORM, "w", encoding="utf-8").write(f"# {ad}: göz formu\nHer satırın sonuna EVET ya da HAYIR yaz. Resmi açmadan cevap verme. Emin değilsen HAYIR.\n" + "\n".join(Y) + "\n")
open(K + "/damga.txt", "w").write(damga()); print(f"{len(C.CEKIM)} çekim resmi ve form: {K}" + (f"\nNot: {eksik} kare henüz çizilmemiş, burada çizildi" if eksik else ""))
