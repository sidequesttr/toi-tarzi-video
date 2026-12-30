"""Kareleri, sesi ve altyazıyı birleştirir. python3 toi.py kurgu IS [--temiz] [--taslak]
--temiz: altyazısız çıkar. --taslak: denetim geçmeden, yalnız kendin bakmak için (adı -taslak ile biter, kullanıcıya verilmez)."""
import sys, os, json, subprocess, glob, argparse, shutil, wave, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from isyukle import IS, KARE, CIKTI, MOTOR, damga
P = argparse.ArgumentParser(); P.add_argument("--crf", default="16"); P.add_argument("--temiz", action="store_true"); P.add_argument("--taslak", action="store_true"); A = P.parse_args(); FPS = 25; SES = IS + "/ses.wav"; ALT = IS + "/altyazi.json"
CIKIS = f"{CIKTI}/{os.path.basename(IS)}{'-temiz' if A.temiz else ''}{'-taslak' if A.taslak else ''}.mp4"
def ffmpeg():
    if shutil.which("ffmpeg"): return "ffmpeg"
    import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()
if not A.taslak:  # denetimden geçmeyen ya da denetimden sonra değişen çizim koduyla video çıkmaz
    d = damga(); r = json.load(open(CIKTI + "/denetim.json", encoding="utf-8")) if os.path.exists(CIKTI + "/denetim.json") else {}
    if r.get("damga") != d or r.get("hata"): sys.exit("HATA: önce python3 toi.py denetim " + os.path.basename(IS) + "  (" + ("kod değişmiş ya da denetim hiç koşmamış" if r.get("damga") != d else f"{len(r['hata'])} hata var") + ")")
if not os.path.exists(SES): sys.exit(f"HATA: {SES} yok. Sesi WAV olarak buraya koy")
F = MOTOR + "/yazi/Lato-Black.ttf"
def yazi(m):  # beyaz kalın yazı, koyu mor kontur, yumuşak gölge
    f = ImageFont.truetype(F, 68); im = Image.new("RGBA", (1920, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im); w = d.textlength(m, font=f); x = (1920 - w) / 2
    g = Image.new("L", im.size, 0); ImageDraw.Draw(g).text((x, 66), m, font=f, fill=150, stroke_width=10, stroke_fill=150); g = cv2.GaussianBlur(np.array(g), (0, 0), 9)
    d.text((x, 58), m, font=f, fill=(255, 255, 255, 255), stroke_width=8, stroke_fill=(44, 17, 102, 255)); a = np.array(im).astype(np.float32) / 255; ga = g[..., None] / 255. * .8; o = a[..., 3:]
    return a[..., :3] * o + np.array([.12, .05, .25]) * ga * (1 - o), o + ga * (1 - o)
Y = [(b, s, yazi(m)) for b, s, m in json.load(open(ALT, encoding="utf-8"))] if os.path.exists(ALT) and not A.temiz else []
K = sorted(k for k in glob.glob(KARE + "/*.png") if "gecici" not in k); eksik = sorted(set(range(len(K))) - {int(os.path.basename(k)[:4]) for k in K})
if not K or eksik: sys.exit(f"HATA: kare eksik {eksik[:5]}. Önce python3 toi.py ciz {os.path.basename(IS)}; eksik kareyle ses kayar")
if not A.taslak:  # çizim kodu değiştikten sonra yenilenmemiş kare videoya girmesin
    z = KARE + "/taze.json"; r = json.load(open(z)) if os.path.exists(z) else {}
    if r.get("damga") != d or max(os.path.getmtime(k) for k in K) > os.path.getmtime(z): sys.exit("HATA: önce python3 toi.py bayat " + os.path.basename(IS) + ": kareler güncel kodla çizilmiş mi, bakılmamış")
w_ = wave.open(SES)
if abs(w_.getnframes() / w_.getframerate() - len(K) / FPS) > .2: sys.exit(f"HATA: kareler {len(K) / FPS:.2f} sn, ses {w_.getnframes() / w_.getframerate():.2f} sn: sahne.py'deki CEKIM kare sayılarının toplamı {round(w_.getnframes() / w_.getframerate() * FPS)} olmalı")
if os.path.exists(IS + "/ses-plani.json"): import ses; SES = ses.karistir(IS)  # efekt ve müzik
p = subprocess.Popen([ffmpeg(), "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1920x1080", "-r", str(FPS), "-i", "-", "-i", SES, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", A.crf, "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", "-c:a", "aac", "-b:a", "320k", "-shortest", "-movflags", "+faststart", CIKIS], stdin=subprocess.PIPE)
for i, k in enumerate(K):
    g = cv2.imread(k); t = i / FPS
    for b, s, (r, a) in Y:
        if b <= t < s:
            u = min((t - b) / .12, 1); z = .86 + .14 * (1 - (1 - u) ** 3) ; M = cv2.getRotationMatrix2D((960, 100), 0, z)
            if u < 1: r = cv2.warpAffine(r, M, (1920, 200)); a = cv2.warpAffine(a, M, (1920, 200))[..., None]
            q = g[850:1050].astype(np.float32) / 255; g[850:1050] = np.clip((q * (1 - a * min(1, u * 1.6 + .2)) + r[..., ::-1] * min(1, u * 1.6 + .2)) * 255 + .5, 0, 255).astype(np.uint8)
    p.stdin.write(g.tobytes())
p.stdin.close(); k = p.wait(); print(("VİDEO HAZIR: " + CIKIS + f"  ({len(K) / FPS:.1f} sn)") if not k else "HATA: ffmpeg durdu, yukarıdaki satıra bak"); sys.exit(k)
