"""Eski kodla çizilmiş (bayat) kare arar: her çekimden beş kareyi yeniden çizip klasördekiyle kıyaslar. Bayat çekimin karelerini siler (çıkış kodu 1); toi.py ciz yeniden çizer.
python3 toi.py bayat IS     Temizse cikti/kare/taze.json yazar, video çıkaran bölüm onu ister."""
import sys, os, json, multiprocessing, cv2, numpy as np
from isyukle import C, KARE, damga
def bak(i):
    e = cv2.imread(f"{KARE}/{i:04d}.png"); y = (C.kare(i)[..., ::-1] * 255 + .5).astype(np.uint8)
    return i, 255. if e is None else float(cv2.blur(cv2.absdiff(e, y), (31, 31)).max())
def main():
    I = [(q[0], int(b), q[2], int(b + (q[2] - 1) * u)) for q, b in zip(C.CEKIM, C.BAS) for u in (.05, .28, .5, .72, .95)]
    with multiprocessing.Pool(min(4, os.cpu_count() or 1), initializer=cv2.setNumThreads, initargs=(1,)) as p: R = dict(p.imap_unordered(bak, sorted({x[3] for x in I})))
    kotu = {}; [kotu.setdefault(ad, (b, b + n)) for ad, b, n, i in I if R[i] > 6]
    for ad, (a, b) in kotu.items():
        for i in range(a, b):
            if os.path.exists(f"{KARE}/{i:04d}.png"): os.remove(f"{KARE}/{i:04d}.png")
        print(f"BAYAT {ad}: {a}-{b - 1} arası kareler silindi, yeniden çizilecek")
    print("TAZE: kareler güncel kodla çizilmiş" if not kotu else f"{len(kotu)} çekim eskiydi. Sıradaki: python3 toi.py ciz IS")
    if not kotu: json.dump({"damga": damga()}, open(KARE + "/taze.json", "w"))
    return int(bool(kotu))
if __name__ == "__main__": sys.exit(main())
