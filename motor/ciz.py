"""Bütün kareleri çizer. Var olanı atlar: yarıda kesilirse aynı komut kaldığı yerden sürer.
python3 toi.py ciz IS [--dakika 8] [--is 4]     dakika dolunca düzgünce durur (uzun komutu kesen araçlar için), çıkış kodu 3"""
import sys, os, time, argparse, multiprocessing, cv2
from isyukle import C, KARE
def bir(i):
    y = f"{KARE}/{i:04d}.png"; g = f"{KARE}/{i:04d}.gecici.{os.getpid()}.png"; C.yaz(g, C.kare(i)); os.replace(g, y); return i
def eksik(): return [i for i in range(int(C.BAS[-1])) if not os.path.exists(f"{KARE}/{i:04d}.png")]
def main(arg=None):
    P = argparse.ArgumentParser(); P.add_argument("--dakika", type=float, default=8); P.add_argument("--is", type=int, default=0, dest="is_"); A = P.parse_args(arg)
    for q in os.listdir(KARE):
        if ".gecici." in q and time.time() - os.path.getmtime(f"{KARE}/{q}") > 180: os.remove(f"{KARE}/{q}")
        if q[:-4].isdigit() and int(q[:-4]) >= C.BAS[-1]: os.remove(f"{KARE}/{q}")  # film kısaldıysa sondaki eski kareler
    N = int(C.BAS[-1]); I = eksik(); t0 = time.time(); son = t0
    if not I: print(f"Kareler tamam: {N}/{N}"); return 0
    cpu = os.cpu_count() or 2; n = A.is_ or max(1, min(6, cpu if cpu <= 4 else cpu - 2)); print(f"Çizilecek {len(I)} kare, {n} iş birden", flush=True)
    with multiprocessing.Pool(n, initializer=cv2.setNumThreads, initargs=(1,)) as p:
        for k, _ in enumerate(p.imap_unordered(bir, I), 1):
            if time.time() - son > 20 or k == len(I): son = time.time(); h = k / (son - t0); print(f"  {N - len(I) + k}/{N} kare, kalan yaklaşık {(len(I) - k) / h / 60:.1f} dakika", flush=True)
            if (time.time() - t0) / 60 > A.dakika and k < len(I): p.terminate(); break
    k = eksik()
    if k: print(f"Süre doldu: {N - len(k)}/{N} kare hazır. Aynı komutu yine çalıştır, kaldığı yerden sürer."); return 3
    print(f"Kareler tamam: {N}/{N}"); return 0
if __name__ == "__main__": sys.exit(main())
