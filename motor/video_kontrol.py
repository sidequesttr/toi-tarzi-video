#!/usr/bin/env python3
"""Videonun kurgu ve kamera ritmini ölçer, hedeflerle karşılaştırır.
Kullanım: python3 video_kontrol.py video.mp4 [--sure 120] [--json cikti.json]"""
import argparse, json, os
import cv2
import numpy as np

VW, VH = 96, 54

def oku(yol, sure):
    v = cv2.VideoCapture(yol)
    if not v.isOpened():
        raise SystemExit(f"Video açılamadı: {yol}")
    fps = v.get(cv2.CAP_PROP_FPS) or 25.0
    atla = max(1, int(round(fps / 25)))
    F, T, i = [], [], 0
    while True:
        if not v.grab() or (sure and i / fps > sure):
            break
        if i % atla == 0:
            ok, f = v.retrieve()
            if not ok:
                break
            F.append(cv2.resize(f, (VW, VH), interpolation=cv2.INTER_AREA)); T.append(i / fps)
        i += 1
    if len(F) < 10:
        raise SystemExit("Ölçmek için yeterli kare yok.")
    return F, np.array(T)

def kesmeler(F):
    d = np.array([0.0] + [float(np.abs(a.astype(np.int16) - b).mean()) for a, b in zip(F, F[1:])])
    c = []
    for k in range(1, len(F)):
        n = np.r_[d[max(1, k - 6):k], d[k + 1:k + 7]]
        if d[k] > 25 and d[k] > 3 * np.median(n) + 4:
            c.append(k)
    return d, c

def hareket(F):
    """Ardışık kareler arası genel kayma ve yakınlaşma (ağırlıklı en küçük kareler)."""
    B = [cv2.GaussianBlur(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 1) for f in F]
    yy, xx = np.mgrid[0:VH, 0:VW].astype(np.float32)
    X, Y = xx - VW / 2, yy - VH / 2
    ic = np.zeros((VH, VW), bool); ic[2:-2, 2:-2] = True
    out = [(0, 0, 0, 0)]
    for a, b in zip(B, B[1:]):
        gx, gy = cv2.Sobel(a, cv2.CV_32F, 1, 0, ksize=1) / 2, cv2.Sobel(a, cv2.CV_32F, 0, 1, ksize=1) / 2
        J = np.stack([gx, gy, gx * X + gy * Y], -1)
        p = np.zeros(3); res = 0
        for _ in range(5):
            mx, my = xx + p[0] + p[2] * X, yy + p[1] + p[2] * Y
            w = cv2.remap(b, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR)
            m = ic & (mx >= 0) & (my >= 0) & (mx < VW - 1) & (my < VH - 1)
            if m.sum() < 500:
                break
            r = (a - w)[m]; j = J[m]; q = 1 / (np.abs(r) + 1.5)
            A = (j * q[:, None]).T @ j + np.eye(3) * 1e-6
            p = p + np.linalg.solve(A, (j * q[:, None]).T @ r); res = float(np.abs(r).mean())
        out.append((*p, res))
    return np.array(out)

def cekimler(F, T):
    d, c = kesmeler(F); m = hareket(F)
    s = [0, *c, len(F)]; R = []
    dt = float(np.median(np.diff(T)))
    for i, j in zip(s, s[1:]):
        if j - i < 5:
            continue
        x = m[i + 1:j]; z = x[:, 2]
        R.append(dict(bas=round(float(T[i]), 2), sure=round(float(T[j - 1] - T[i] + dt), 2),
                      yakinlasma=round(float((np.exp(z.sum()) - 1) * 100), 1),
                      pan=round(float(np.hypot(x[:, 0].sum(), x[:, 1].sum()) / VW * 100), 1),
                      ic_hareket=round(float(x[:, 3].mean()), 2)))
    return R

def ozet(R):
    s = np.array([r["sure"] for r in R]); z = np.abs([r["yakinlasma"] for r in R]); p = np.array([r["pan"] for r in R])
    return dict(cekim=len(R), sure_medyan=round(float(np.median(s)), 2), sure_p10=round(float(np.percentile(s, 10)), 2),
                sure_p90=round(float(np.percentile(s, 90)), 2), dakikada_cekim=round(60 * len(R) / s.sum(), 1),
                uzun_cekim_oran=round(float((s > 4.5).mean() * 100)),
                kamera_hareketli_oran=round(float(((z > 1) | (p > 2)).mean() * 100)),
                ic_hareket_medyan=round(float(np.median([r["ic_hareket"] for r in R])), 2))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("--sure", type=float, default=120); ap.add_argument("--json")
    a = ap.parse_args()
    F, T = oku(a.video, a.sure); R = cekimler(F, T); o = ozet(R)
    H = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "hedefler.json"), encoding="utf-8"))["kurgu"]
    kotu = 0
    for k, (alt, ust, ad) in H.items():
        v = o[k]; iyi = alt <= v <= ust; kotu += not iyi
        print(f"{'GEÇTİ' if iyi else 'KALDI':6} {ad:42} {v:>7}  hedef {alt}–{ust}")
    print(f"\n{o['cekim']} çekim ölçüldü. {'Ritim hedefte.' if not kotu else f'{kotu} ölçü hedef dışında.'}")
    for r in R:
        print("  {bas:7.2f} sn  süre {sure:5.2f}  yakınlaşma %{yakinlasma:<7} pan %{pan:<6} iç hareket {ic_hareket}".format(**r))
    if a.json:
        json.dump(dict(ozet=o, cekimler=R), open(a.json, "w"), ensure_ascii=False, indent=1)
    raise SystemExit(1 if kotu else 0)
