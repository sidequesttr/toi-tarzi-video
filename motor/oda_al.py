"""Blender'dan çıkan kareleri işin fon klasörüne alır: kara noktaları temizler, JPG yapar (saydam ön katman PNG kalır)."""
import sys, os, shutil, cv2, numpy as np
C, KAM = sys.argv[1:3]; IS = os.environ["TOI_IS"]; hizli = "hizli" in sys.argv; on = "on" in sys.argv[3:]; R = []; gur = os.path.exists(f"{C}/gurultulu")
for ad in KAM.split(","):
    ad += "_on" if on else ""; p = f"{C}/{ad}.png"; g = cv2.imread(p, cv2.IMREAD_UNCHANGED)
    if g is None: sys.exit(f"HATA: {p} çıkmadı")
    if g.shape[2] == 3 and g.mean() < 6: sys.exit(f"HATA: {ad} karesi simsiyah çıktı. Kameranın önünde duvar ya da ışıkların hepsi kapalı olabilir; kayıt: {C}/kayit.txt")
    if gur: g[..., :3] = cv2.fastNlMeansDenoisingColored(g[..., :3], None, 4, 6, 5, 15)
    if hizli: R.append(cv2.resize(g[..., :3], (960, 540))); continue
    os.makedirs(IS + "/fon", exist_ok=True)
    if not on:
        m = cv2.medianBlur(g, 5); k = (m.astype(int).max(2) - g.max(2) > 40)[..., None]; g = np.where(k, m, g)  # tek tük kara nokta
        cv2.imwrite(f"{IS}/fon/{ad}.jpg", g, [cv2.IMWRITE_JPEG_QUALITY, 95])
    else: shutil.copy(p, f"{IS}/fon/{ad}.png")
    shutil.copy(p[:-4] + ".json", f"{IS}/fon/{ad}.json"); print(f"FON HAZIR: fon/{ad}")
if hizli: y = f"{IS}/cikti/oda-deneme.jpg"; cv2.imwrite(y, np.vstack(R)); print("Deneme görüntüsü:", y)
