"""Hangi işin çizildiğini bilen tek yer. İş klasörü TOI_IS ortam değişkeninden okunur (toi.py koyar); alt süreçler de aynı işi yükler."""
import os, sys, glob, hashlib
IS = os.path.abspath(os.environ.get("TOI_IS", ".")); MOTOR = os.path.dirname(os.path.abspath(__file__))
for p in (MOTOR, IS): sys.path.insert(0, p)
if not os.path.exists(IS + "/sahne.py"): sys.exit(f"HATA: {IS} klasöründe sahne.py yok. İş adını kontrol et: python3 toi.py isler")
import sahne as S, cekirdek as C
C.kur(S.CEKIM)
CIKTI = os.path.join(IS, "cikti"); KARE = os.path.join(CIKTI, "kare"); os.makedirs(KARE, exist_ok=True)
def damga(): return hashlib.md5(b"".join(open(p, "rb").read() for p in sorted(glob.glob(MOTOR + "/*.py")) + sorted(glob.glob(IS + "/*.py")))).hexdigest()
