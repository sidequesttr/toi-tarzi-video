#!/usr/bin/env python3
"""Tek komutla kurulum: python3 kur.py
Bu klasöre .venv kurar, gereken paketleri indirir, bir deneme karesi çizer. Bilgisayarın geri kalanına dokunmaz, yönetici şifresi istemez.
Yeni 3D oda çizilecekse ayrıca: python3 kur.py --oda     (hazır fonlarla çalışacaksan gerekmez)"""
import os, sys, subprocess, platform, shutil
B = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(B, ".venv"); WIN = os.name == "nt"
def py(v): return os.path.join(v, "Scripts", "python.exe") if WIN else os.path.join(v, "bin", "python3")
def kos(*k, sus=False): return subprocess.run(list(k), stdout=subprocess.DEVNULL if sus else None, stderr=subprocess.DEVNULL if sus else None).returncode == 0
def dur(s): print("\nKURULUM OLMADI: " + s); sys.exit(1)
def ortam(v, python):
    if not os.path.exists(py(v)) or not kos(py(v), "-m", "pip", "--version", sus=True):
        print("Ortam kuruluyor:", v, flush=True)
        if not kos(python, "-m", "venv", v):
            if shutil.which("uv") and kos("uv", "venv", "--seed", "--clear", "--python", python, v): return
            dur("sanal ortam açılamadı. Ubuntu/Debian'da: sudo apt install python3-venv. Mac'te: python.org'daki Python'u kur. Sonra bu komutu yeniden çalıştır.")
def paket(v, *p): return kos(py(v), "-m", "pip", "install", "-q", "--disable-pip-version-check", *p)
def blender():
    for y in (os.environ.get("BLENDER"), shutil.which("blender"), "/Applications/Blender.app/Contents/MacOS/Blender", os.path.expanduser("~/Applications/Blender.app/Contents/MacOS/Blender")):
        if y and os.path.exists(y): return y
def oda():
    if blender() and "--bpy" not in sys.argv: print("Blender bulundu:", blender(), "\nODA HAZIR"); return
    a = next((q for q in [sys.executable] * (sys.version_info[:2] == (3, 13)) + [shutil.which("python3.13")] if q), None)
    if not a: dur("yeni oda için iki yoldan biri gerekli: (1) blender.org'dan Blender 4 ya da 5 uygulamasını kur, (2) Python 3.13 kur. Biri olunca bu komutu yeniden çalıştır. Hazır fonlarla çalışmak için bu gerekmez.")
    v = os.path.join(B, ".venv-oda"); ortam(v, a); print("bpy indiriliyor (yaklaşık 350 MB)...", flush=True)
    if not paket(v, "bpy"): dur("bpy paketi inmedi. blender.org'dan Blender uygulamasını kurup yeniden dene.")
    if not kos(py(v), "-c", "import bpy", sus=True): dur("bpy kuruldu ama açılmadı. Linux'ta: sudo apt install libxi6 libxkbcommon0 libgl1 libegl1 libsm6 libxfixes3 libxxf86vm1. Olmazsa Blender uygulamasını kur.")
    print("ODA HAZIR")
def main():
    if sys.version_info < (3, 9): dur(f"Python 3.9 ya da yenisi gerekli, bu {platform.python_version()}.")
    if "--oda" in sys.argv: return oda()
    print(f"Python {platform.python_version()}, {platform.system()} {platform.machine()}"); ortam(V, sys.executable); print("Paketler iniyor...", flush=True)
    if not paket(V, "numpy", "opencv-python-headless", "pillow", "imageio-ffmpeg"): dur("paketler inmedi. İnternet bağlantısına bak; Python çok yeniyse 3.12 ya da 3.13 ile dene: python3.12 kur.py")
    T = "import os,sys; sys.path.insert(0, os.path.join(%r, 'motor')); import cizer; print(cizer.CIZICI)" % B
    dene = lambda: subprocess.run([py(V), "-c", T], capture_output=True, text=True); ok = lambda r: r.returncode == 0 and r.stdout.strip() in ("cairo", "skia")
    if platform.system() == "Linux": paket(V, "cairocffi")  # sistemde libcairo varsa en kısa yol
    r = dene()
    if not ok(r): paket(V, "skia-python"); r = dene()
    if not ok(r): print(r.stderr[-600:]); dur("çizim kitaplığı açılmadı, yukarıdaki son satıra bak. Linux'ta: sudo apt install libcairo2 (ya da libegl1 libgl1). Mac'te: macOS 11 ya da yenisi gerekir.")
    print("Çizim kitaplığı:", r.stdout.strip()); print("Deneme karesi çiziliyor...", flush=True)
    if not kos(py(V), os.path.join(B, "toi.py"), "bak", "firinci-gece", "c01@1.0"): dur("deneme karesi çizilemedi, yukarıdaki hataya bak.")
    print("\nKURULUM TAMAM. Sıradaki: python3 toi.py yardim")
if __name__ == "__main__": main()
