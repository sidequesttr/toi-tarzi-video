"""Denetimin kendisini sınar: bilinen her hatayı bilerek geri koyar, denetim yakalamalı. python3 toi.py sina"""
import os, sys, shutil, subprocess, tempfile, concurrent.futures as F
B = os.path.dirname(os.path.abspath(__file__))
BOZ = [  # (ad, dosya, doğru satır parçası, bozuk hâli, çekim, beklenen kural)
 ("koltukta ayakta duran dede", "sahne.py", "dx, dy, q = dede_koltukta(c, K, .95, 1.50, t=t, nefes=n * 1.5, ", "dx, dy, q = *K(.95, 1.30, 1.21)[:2], .235 * K(.95, 1.30, 1.21)[2] / 100; dede_kafa(c, dx, dy, q, ", "genis", "oturmuyor"),
 ("esneyen çay kolu", "sahne.py", "for _ in range(4): v_ = sap - kp[1]", "kp = [(86, 42), (bil[0] * .5 + 190, bil[1] + 170), (bil[0] + 180, bil[1])]\n    for _ in range(0): v_ = sap - kp[1]", "cay", "kol uzun"),
 ("kolsuz el", "sahne.py", 'dkol(c, [(86, 52), (146, 146), (52, 134 - 3 * ba)], "kavra", 1, elo=1.05)', 'dkol(c, [(86, 52), (146, 146), (52, 134)], None); el(c, -70, 96, 188, 1, "kavra", -1)', "dip", "el kopuk"),
 ("yatay telefon", "yeni.py", 'not_("telefon", c, x, y, w=96, h=176)', 'not_("telefon", c, x, y, w=176, h=96)', "anne", "telefon yatay"),
 ("çift ayı", "sahne.py", "    if t < v: ayi(c, ex + 30", "    if t < v + .06: ayi(c, ex + 30", "dede", "çift nesne"),
 ("ayı yer değiştirerek uçuyor", "sahne.py", "+ 420 * w, 500 + n + X", "+ 200 + 420 * w, 500 + n + X", "dede", "sıçrama"),
 ("yarım kalan kafa", "sahne.py", "f.it(1330, 150 + 4 * nef(t), 3.5, -4)", "f.it(1330, 20 + 4 * nef(t), 3.5, -4)", "sik", "kafa kesik"),
 ("yüzü örten oyuncak", "sahne.py", "172 - 500 * (1 - q) ** 1.4 + 8 * ez; ayi(c, ax, ay, .56", "142 - 500 * (1 - q) ** 1.4 + 8 * ez; ayi(c, ax, ay, .74", "yakala", "yüz örtülü"),
 ("beğenilen saat eli değişmiş", "yeni.py", "def kron_el(c, x, y, R, a=0, san=0., bas_=0., renk", "def kron_el(c, x, y, R, a=0, san=0., bas_=1., renk", "krono", "onaylı parça"),
 ("boş bakış", "sahne.py", "bak=(-.6 + 1.15 * u, .1 - .25 * f_)", "bak=(0, .1)", "dede", "boş bakış")]
def dene(q):
    ad, dosya, a, b, cekim, kural = q; T = tempfile.mkdtemp(); K = os.path.dirname(B)
    try:
        shutil.copytree(B, T + "/motor", ignore=shutil.ignore_patterns("__pycache__", "*.jpg", "*.png")); shutil.copytree(K + "/isler/gizli-egitim", T + "/is", ignore=shutil.ignore_patterns("cikti", "__pycache__")); y = f"{T}/is/{dosya}" if dosya == "sahne.py" else f"{T}/motor/{dosya}"
        s = open(y, encoding="utf-8").read(); assert s.count(a) == 1, f"{ad}: satır bulunamadı"; open(y, "w", encoding="utf-8").write(s.replace(a, b))
        r = subprocess.run([sys.executable, f"{T}/motor/denetim.py", cekim], capture_output=True, text=True, encoding="utf-8", env={**os.environ, "TOI_IS": T + "/is", "PYTHONIOENCODING": "utf-8"}); return ad, kural, any(kural in l for l in r.stdout.splitlines() if l.startswith("HATA")), (r.stdout + r.stderr)[-400:]
    finally: shutil.rmtree(T)
if __name__ == "__main__":
    with F.ThreadPoolExecutor(3) as p: S = list(p.map(dene, BOZ))
    for ad, kural, ok, son in S: print("yakaladı" if ok else "KAÇIRDI ", ad, "->", kural, "" if ok else "\n" + son)
    print(f"{sum(q[2] for q in S)}/{len(S)} hata yakalandı"); sys.exit(not all(q[2] for q in S))
