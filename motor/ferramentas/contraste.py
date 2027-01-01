"""Mede luz e cor por trecho. Com dois vídeos, compara o seu com uma referência.
uso: python3 contraste.py video.mp4 [referencia.mp4] [segundos por trecho, padrão 1.5]
p2/p50/p98 = preto, meio e branco (0 a 255); sat = saturação média; q-f = claros mais quentes que escuros (positivo) ou o contrário."""
import sys, subprocess, numpy as np
A = sys.argv[1:]; V = [a for a in A if not a.replace('.', '', 1).isdigit()]; P = float(next((a for a in A if a.replace('.', '', 1).isdigit()), 1.5)); W, H = 72, 128
if not V: sys.exit(__doc__)
np.seterr(all='ignore')
def q(v): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vf', f'fps=10,scale={W}:{H}:flags=area', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], capture_output=True).stdout, np.uint8).reshape(-1, H, W, 3).astype(float)
m = np.ones((H, W), bool); m[17:36, 8:64] = False          # a legenda fica fora da conta
def s(V, a, b):
    p = V[int(a*10):max(int(a*10)+1, int(b*10))][:, m].reshape(-1, 3); L = p@[.2126, .7152, .0722]; mx, mn = p.max(1), p.min(1); t = p[:, 0]-p[:, 2]; hi, lo = L >= np.percentile(L, 75), L <= np.percentile(L, 25)
    return [*np.percentile(L, [2, 50, 98]), ((mx-mn)/np.maximum(mx, 1)).mean()*100, t[hi].mean()-t[lo].mean()]
X = [q(v) for v in V[:2]]; fim = min(len(x) for x in X)/10; c = '   p2  p50  p98  sat  q-f'; print(f"{'trecho':12s}" + '   |'.join(c for _ in X)); a = 0.
while a < fim - .3:
    R = [s(x, a, min(a + P, fim)) for x in X]; k = R[0][2]-R[0][0]; av = '   <-- pouco contraste' if k < 110 or (len(R) > 1 and R[1][2]-R[1][0]-k > 25) else ''; print(f'{a:5.1f}-{min(a+P, fim):5.1f} ' + '   |'.join(''.join(f'{v:5.0f}' for v in r) for r in R) + av); a += P
