#!/usr/bin/env python3
"""Bir kareyi stil hedefleriyle karşılaştırır.
Kullanım:
  python3 kare_kontrol.py kare.png --maske karakter.png --tip el
  python3 kare_kontrol.py klasor/            (sahne1_yuz.png + sahne1_yuz_maske.png çiftleri, varsa sahne1_yuz_haric.png; dosya adında 'el', 'yuz' ya da 'genis' geçmeli)
Planlar: el = el ya da nesne yakın planı, yuz = bel üstü/yüz, genis = boydan ya da mekân
Maske: karakter katmanının beyaz, gerisinin siyah olduğu PNG (karakter katmanının alfa kanalı da olur).
Hariç: ölçülmeyecek yer (yazı etiketi, öndeki flu nesne) beyaz.
Çıkış kodu: 0 geçti, 1 kaldı."""
import argparse, glob, json, os, sys
import cv2
import numpy as np
from kare_metrik import olc

BURASI = os.path.dirname(os.path.abspath(__file__))

def hedefler():
    return json.load(open(os.path.join(BURASI, "hedefler.json"), encoding="utf-8"))

def puanla(m, tip, H=None):
    """Her ölçü 0-1 puan alır: hedef aralığında 1, dışına çıktıkça 'tolerans' boyunca 0'a iner. Ağırlıklı ortalama 0-100."""
    H = H or hedefler()["kare"][tip]
    top = ag = 0; satir = []
    for k, h in H.items():
        v = m.get(k, float("nan"))
        if v is None or np.isnan(v):
            continue
        if tip == "genis" and k.startswith("cizgi_") and m.get("ozne_alani", 0) < 15:
            continue  # karakter küçükken çizgi bu ölçekte güvenilir ölçülmüyor
        if k == "fon_olu" and (m.get("fon_kesk") is None or np.isnan(m["fon_kesk"])):
            continue  # fonda hiç kenar yok: düz ama flu duvar, kusur değil
        sap = max(h["alt"] - v, v - h["ust"], 0) / h["tolerans"]
        p = max(0.0, 1 - sap); top += p * h["agirlik"]; ag += h["agirlik"]
        satir.append((p, k, v, h))
    return (100 * top / ag if ag else float("nan")), satir

def maske_oku(yol):
    if not os.path.exists(yol):
        sys.exit(f"Maske bulunamadı: {yol}")
    a = cv2.imread(yol, cv2.IMREAD_UNCHANGED)
    if a is None:
        sys.exit(f"Maske okunamadı: {yol}")
    if a.ndim == 3 and a.shape[2] == 4 and a[..., 3].min() < 255:
        return (a[..., 3] > 127).astype(np.uint8)
    if a.ndim == 3:
        a = cv2.cvtColor(a[..., :3], cv2.COLOR_BGR2GRAY)
    return (a > 127).astype(np.uint8)

def kontrol(yol, maske, tip, haric=None):
    im = cv2.imread(yol) if os.path.exists(yol) else None
    if im is None:
        sys.exit(f"Kare okunamadı: {yol}")
    m = maske_oku(maske); hz = maske_oku(haric) if haric else None
    for ad, x in (("maske", m), ("hariç", hz)):
        if x is not None and x.shape[:2] != im.shape[:2]:
            sys.exit(f"{ad} boyutu kareyle aynı değil: {x.shape[:2]} / {im.shape[:2]}")
    puan, satir = puanla(olc(im, m, hz), tip)
    esik = hedefler()["gecme_puani"]
    kirmizi = [k for p, k, v, h in satir if p < .5 and h["agirlik"] >= 2]
    gecti = puan >= esik and not kirmizi
    print(f"\n{os.path.basename(yol)}  [{tip}]  puan {puan:.0f}/100  {'GEÇTİ' if gecti else 'KALDI'}")
    for p, k, v, h in sorted(satir, key=lambda s: (s[0] - 1) * s[3]["agirlik"]):
        im_ = "tamam" if p >= 1 else ("sınırda" if p >= .5 else "KÖTÜ")
        hd = f"en çok {h['ust']:g}" if h["alt"] <= -999 else (f"en az {h['alt']:g}" if h["ust"] >= 999 else f"{h['alt']:g} – {h['ust']:g}")
        print(f"  {im_:8}{h['ad']:34}{v:8.2f}   hedef {hd}")
        if p < 1:
            print(f"          → {h['duzeltme_az'] if v < h['alt'] else h['duzeltme_cok']}")
    return gecti

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("kare"); ap.add_argument("--maske"); ap.add_argument("--haric")
    ap.add_argument("--tip", choices=["el", "yuz", "genis"]); a = ap.parse_args()
    if os.path.isdir(a.kare):
        ks = [k for k in sorted(glob.glob(os.path.join(a.kare, "*.png"))) if not k.endswith(("_maske.png", "_haric.png"))]
        ok = []
        for k in ks:
            ad = os.path.basename(k).lower().replace(".", "_").replace("-", "_").split("_")
            t = next((x for x in ("genis", "yuz", "el") if x in ad), None)
            if not t:
                sys.exit(f"Plan türü anlaşılmadı: {k}. Adı sahne2_el.png gibi olsun.")
            hz = k[:-4] + "_haric.png"
            ok.append(kontrol(k, k[:-4] + "_maske.png", t, hz if os.path.exists(hz) else None))
        print(f"\n{sum(ok)}/{len(ok)} kare geçti."); sys.exit(0 if ok and all(ok) else 1)
    if not a.tip:
        sys.exit("--tip gerekli: el, yuz ya da genis")
    if not a.maske:
        sys.exit("--maske gerekli: karakter ile fon ayrılmadan asıl farklar ölçülemiyor.")
    sys.exit(0 if kontrol(a.kare, a.maske, a.tip, a.haric) else 1)
