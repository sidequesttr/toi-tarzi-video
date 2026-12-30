"""Sesten (ve varsa senaryodan) çekim listesi ve altyazı çıkarır.
python3 toi.py yeni ADI SES.wav [SENARYO.txt]     yeni iş açar
python3 toi.py plan ADI [--ses YENI.wav] [--senaryo YENI.txt]     listeyi yeniden kurar; sahne.py'ye dokunmaz
Sesi kelime kelime dinlemez: duraklamaları bulur, senaryonun cümlelerini hece sayısına göre sırayla yerleştirir. Altyazıyı dinleyen biri doğrulamalı."""
import sys, os, re, json, wave, shutil, subprocess, argparse, math, numpy as np
FPS = 25; UNLU = "aeıioöuüâîûAEIİOÖUÜ"
def hece(s): return max(1, sum(h in UNLU for h in s) + sum(3 if h.isdigit() else 0 for h in s))
def ffmpeg():
    if shutil.which("ffmpeg"): return "ffmpeg"
    import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()
def ses_al(kaynak, hedef):
    """WAV ise bayt bayt aynen kopyalanır, değilse (mp3, m4a) yalnız biçimi çevrilir. Düzey ve tempo değişmez."""
    try:
        with wave.open(kaynak): pass
        if os.path.abspath(kaynak) != os.path.abspath(hedef): shutil.copyfile(kaynak, hedef)
    except (wave.Error, EOFError):
        r = subprocess.run([ffmpeg(), "-v", "error", "-y", "-i", kaynak, "-c:a", "pcm_s16le", hedef], capture_output=True, text=True)
        if r.returncode: sys.exit(f"HATA: ses okunamadı: {r.stderr.strip()[-200:]}")
def oku(yol):
    w = wave.open(yol); n, sr, b, k = w.getnframes(), w.getframerate(), w.getsampwidth(), w.getnchannels(); h = w.readframes(n)
    if b == 3: x = np.frombuffer(h, np.uint8).reshape(-1, 3); x = (x[:, 0].astype(np.int32) << 8 | x[:, 1].astype(np.int32) << 16 | x[:, 2].astype(np.int32) << 24) / 2 ** 31
    else: x = np.frombuffer(h, {1: np.uint8, 2: np.int16, 4: np.int32}[b]).astype(np.float64); x = (x - 128) / 128 if b == 1 else x / 2 ** (8 * b - 1)
    return x.reshape(-1, k).mean(1), sr
def konusma(x, sr):
    """10 ms'lik dilimlerde konuşma var mı. Duraklama: sesin o çevredeki tepesinden belirgin düşük, en az 0,1 sn süren yer."""
    a = max(1, sr // 100); n = len(x) // a; e = 20 * np.log10(np.sqrt((x[:n * a].reshape(n, a) ** 2).mean(1)) + 1e-6); e = np.convolve(np.pad(e, 2, "edge"), np.ones(5) / 5, "valid")
    alt, ust = np.percentile(e, 5), np.percentile(e, 92); k = e > max(min(alt + .38 * (ust - alt), ust - 14), ust - 34, -60)
    for bos, en_az in ((False, 10), (True, 6)):  # kısacık sessizlik konuşmadır, kısacık ses gürültüdür
        i = 0
        while i < n:
            j = i
            while j < n and k[j] == k[i]: j += 1
            if k[i] == bos and j - i < en_az and i > 0 and j < n: k[i:j] = not bos
            i = j
    return k
def parcala(metin):
    """Senaryoyu tek çekimlik parçalara böler: cümle ve yan cümle sınırı, yaklaşık 5-15 hece."""
    P = []
    for satir in metin.replace("\r", "").split("\n"):
        for c in re.findall(r"[^.!?…]+[.!?…]*[\"”’']*", satir.strip()):
            q = [s.strip() for s in re.split(r"(?<=[,;:])\s+|\s+[—–-]\s+", c.strip()) if s.strip()]; r = []
            for s in q:
                if r and r[-1][-1] != ":" and (hece(r[-1]) < 5 or hece(s) < 4) and hece(r[-1]) + hece(s) <= 16: r[-1] += " " + s
                else: r.append(s)
            for s in r:
                k = s.split(); parca = max(1, math.ceil(hece(s) / 16)); hedef = hece(s) / parca; y = []
                while len(y) < parca - 1 and len(k) > 1:
                    i = min(range(1, len(k)), key=lambda i: abs(hece(" ".join(k[:i])) - hedef)); y.append(" ".join(k[:i])); k = k[i:]
                P += [(m, m == (y + [" ".join(k)])[-1] and s == r[-1]) for m in y + [" ".join(k)]]
    return [(m, son) for m, son in P if re.search(r"\w", m)]
def yerlestir(P, k):
    """Parçaların ses içindeki başı ve sonu (sn). Sınır duraklamaya düşsün, süre hece sayısına uysun."""
    n = len(k); V = np.cumsum(k); top = max(V[-1], 1); h = np.array([hece(m) for m, _ in P], float); bek = h / h.sum() * top; bos = np.zeros(n + 1)
    i = 0; D = []
    while i < n:
        j = i
        while j < n and k[j] == k[i]: j += 1
        if not k[i]: D.append((i, j)); bos[i:j] = (j - i) / 100
        i = j
    A = sorted({0, n} | {(a + b) // 2 for a, b in D if a > 0 and b < n} | set(range(0, n, 8))); Vv = np.concatenate([[0], V]); N = len(P); INF = 1e18; M = np.full((N + 1, len(A)), INF); G = np.zeros((N + 1, len(A)), int); M[0, 0] = 0; VA = Vv[A]
    for i in range(1, N + 1):
        son = P[i - 1][1]; ceza = np.array([0 if q >= .22 else .5 if q >= .12 else (5. if son else 1.6) if q == 0 else 1. for q in bos[np.minimum(A, n)]]); ceza += np.where((bos[np.minimum(A, n)] >= .3) & (not son), .4, 0)
        for j in range(1, len(A)):
            m = M[i - 1, :j] + ((VA[j] - VA[:j] - bek[i - 1]) / (.28 * bek[i - 1] + 8)) ** 2; q = int(np.argmin(m)); M[i, j] = m[q] + (ceza[j] if i < N else 0); G[i, j] = q
    j = len(A) - 1; S = [n]
    for i in range(N, 0, -1): j = G[i, j]; S.append(A[j])
    S = S[::-1]; R = []
    for a, b in zip(S, S[1:]):
        q = np.flatnonzero(k[a:b]); R.append(((a + (q[0] if len(q) else 0)) / 100, (a + (q[-1] + 1 if len(q) else b - a)) / 100))
    return R
def sessiz_plan(k):
    """Senaryo yoksa: konuşma öbekleri, uzunsa ikiye üçe bölünür."""
    R = []; i = 0; n = len(k)
    while i < n:
        j = i
        while j < n and k[j] == k[i]: j += 1
        if k[i]: R.append([i / 100, j / 100])
        i = j
    B = []
    for a, b in R:
        if B and (a - B[-1][1] < .18 and b - B[-1][0] < 2.6 or B[-1][1] - B[-1][0] < .5): B[-1][1] = b
        else: B.append([a, b])
    C = []
    for a, b in B: m = max(1, round((b - a) / 2.2)); C += [(a + (b - a) * q / m, a + (b - a) * (q + 1) / m) for q in range(m)]
    return C
PLAN = ["genis", "yuz", "el", "yuz", "esya", "genis", "yuz", "el"]
IPUCU = [("el", r"\b(el|elin\w*|eller\w*|parma\w*|avu[cç]\w*|tut(uy|ar|tu|muş|unca)\w*|sık(ıy|ar)\w*|bırak\w*|bas(ıy|ar|tı)\w*|uzat\w*|kavr\w*|çevir\w*|sar(ıy|ar)\w*)\b"), ("yuz", r"\b(bak(ıy|ar|tı|ış)\w*|gör\w*|göz\w*|gül\w*|şaş\w*|ağl\w*|düşün\w*|anl(ıy|ar)\w*|sus\w*|korku\w*)\b"), ("esya", r"\b(saat\w*|telefon\w*|çay\w*|kutu\w*|anahtar\w*|mektup\w*|defter\w*|kap[ıi]\w*|fotoğraf\w*)\b")]
def cekimler(R, P, toplam):
    """Çekim: cümle başından 2-3 kare önce keser, 0,8-2,7 sn arasında kalır (Toi: ortanca 1,44, %90 2,72), toplamı sesin karesine eşittir."""
    N = round(toplam * FPS); B = [0] + [max(1, round(a * FPS) - 2) for a, _ in R[1:]] + [N]; L = [dict(bas=b, kare=s - b, metin=m) for b, s, m in zip(B, B[1:], P)]; i = 0
    while i < len(L):
        if L[i]["kare"] < 20 and len(L) > 1:
            j = i + 1 if i == 0 or (i + 1 < len(L) and L[i + 1]["kare"] < L[i - 1]["kare"]) else i - 1; a, b = min(i, j), max(i, j); L[a] = dict(bas=L[a]["bas"], kare=L[a]["kare"] + L[b]["kare"], metin=(L[a]["metin"] + " " + L[b]["metin"]).strip()); del L[b]; i = max(0, a - 1)
        else: i += 1
    C = []
    for q in L:
        m = 1 if q["kare"] <= 68 else math.ceil(q["kare"] / 50); s = q["kare"] // m
        for u in range(m): C.append(dict(bas=q["bas"] + u * s, kare=s if u < m - 1 else q["kare"] - s * (m - 1), metin=q["metin"] if not u else "(aynı cümle sürüyor)"))
    for i, q in enumerate(C):
        plan = next((p for p, r in IPUCU if re.search(r, q["metin"].lower())), None) if q["metin"][:1] != "(" else None; once = C[i - 1]["plan"] if i else ""
        q["plan"] = "genis" if i == 0 else plan if plan and plan != once else next(p for p in PLAN[i % 8:] + PLAN if p != once); q["ad"] = f"c{i + 1:02d}"
    return C
def yaz(IS, C, kaynak):
    y = IS + "/cekim-listesi.json"; eski = {q["ad"]: q for q in json.load(open(y, encoding="utf-8"))["cekimler"]} if os.path.exists(y) else {}
    L = []
    for q in C:
        e = eski.get(q["ad"], {}); ayni = e.get("metin") == q["metin"]; L.append(dict(ad=q["ad"], baslangic=round(q["bas"] / FPS, 2), kare=q["kare"], metin=q["metin"], plan=e["plan"] if ayni else q["plan"], gorunen=e.get("gorunen", "") if ayni else "", fon=e.get("fon", "") if ayni else ""))
    ic = ",\n  ".join(json.dumps(q, ensure_ascii=False) for q in L); open(y, "w", encoding="utf-8").write(f'{{"not": {json.dumps(kaynak, ensure_ascii=False)},\n "cekimler": [\n  {ic}\n ]}}\n'); return L
def tablo(IS):
    J = json.load(open(IS + "/cekim-listesi.json", encoding="utf-8")); r = [f"# {os.path.basename(IS)}: çekim listesi", "", J["not"], "", "Değiştirmek için `cekim-listesi.json` dosyasını düzenle, bu tablo ondan üretilir.", "", "| çekim | başlar | süre | kare | plan | cümle | ne görünür | fon |", "|---|---|---|---|---|---|---|---|"]
    r += [f"| {q['ad']} | {q['baslangic']:.2f} | {q['kare'] / FPS:.2f} | {q['kare']} | {q['plan']} | {q['metin']} | {q['gorunen'] or '**YAZ**'} | {q['fon'] or '**SEÇ**'} |" for q in J["cekimler"]]; n = sum(q["kare"] for q in J["cekimler"]); r += ["", f"Toplam {n} kare, {n / FPS:.2f} sn, {len(J['cekimler'])} çekim."]
    open(IS + "/cekim-listesi.md", "w", encoding="utf-8").write("\n".join(r) + "\n"); return "\n".join(r)
def main():
    A = argparse.ArgumentParser(); A.add_argument("is_"); A.add_argument("--ses"); A.add_argument("--senaryo"); A = A.parse_args(); IS = A.is_; ses, sen = IS + "/ses.wav", IS + "/senaryo.txt"
    if A.ses:
        if not os.path.exists(A.ses): sys.exit(f"HATA: ses dosyası bulunamadı: {A.ses}")
        ses_al(A.ses, ses); os.path.exists(IS + "/ses-gecici.txt") and os.remove(IS + "/ses-gecici.txt")
    if A.senaryo:
        if not os.path.exists(A.senaryo): sys.exit(f"HATA: senaryo dosyası bulunamadı: {A.senaryo}")
        if os.path.abspath(A.senaryo) != os.path.abspath(sen): open(sen, "w", encoding="utf-8").write(open(A.senaryo, encoding="utf-8-sig").read())
    P = parcala(open(sen, encoding="utf-8").read()) if os.path.exists(sen) else []; gecici = not os.path.exists(ses) or os.path.exists(IS + "/ses-gecici.txt")
    if gecici and not P: sys.exit("HATA: en az biri gerekli: ses dosyası ya da senaryo metni")
    if gecici:  # ses yok: saniyede 5,5 hece ve cümle arası 0,35 sn ile sessiz taslak
        t = .1; R = []
        for m, son in P: d = max(hece(m) / 5.5, .7); R.append((t, t + d)); t += d + (.35 if son else .08)
        top = math.ceil((t + .5) * FPS) / FPS; w = wave.open(ses, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes(b"\0\0" * int(top * 48000)); w.close(); open(IS + "/ses-gecici.txt", "w", encoding="utf-8").write("ses.wav sessiz bir taslak. Gerçek ses gelince: python3 toi.py plan ADI --ses SES.wav\n"); kaynak = "Ses yok: süreler hece sayısından tahmin. Gerçek ses gelince `python3 toi.py plan ADI --ses SES.wav` ile yeniden kur."
    else:
        x, sr = oku(ses); top = len(x) / sr; k = konusma(x, sr)
        if P: R = yerlestir(P, k); kaynak = "Süreler sesteki duraklamalardan, cümle yerleri hece sayısından. Kelime kelime dinlenmedi; altyazıyı sesi dinleyen biri doğrulamalı."
        else: R = sessiz_plan(k) or [(0, top)]; kaynak = "Senaryo verilmedi: kesmeler yalnız duraklamalardan. Cümleleri `metin` alanlarına ve `altyazi.json` dosyasına elle yaz."
    M = [m for m, _ in P] or [f"(cümle {i + 1}: dinleyip yaz)" for i in range(len(R))]
    json_ = ",\n".join(json.dumps([round(a, 2), round(min(max(b, a + .5), R[i + 1][0] if i + 1 < len(R) else top), 2), m], ensure_ascii=False) for i, ((a, b), m) in enumerate(zip(R, M))); open(IS + "/altyazi.json", "w", encoding="utf-8").write("[" + (json_ if P else "") + "]\n")
    yaz(IS, cekimler(R, M, top), kaynak); print(tablo(IS))
if __name__ == "__main__": main()
