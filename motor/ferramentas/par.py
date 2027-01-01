"""Momentos de dois vídeos, um em cima do outro. uso: python3 par.py saida.jpg largura A.mp4 B.mp4 t1 t2 ..."""
import sys
import subprocess, io
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
def letra(n):
    for f in ('/System/Library/Fonts/Helvetica.ttc', 'C:/Windows/Fonts/arial.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'):
        try: return ImageFont.truetype(f, n)
        except OSError: pass
    return ImageFont.load_default()
o, W, A, B, T = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5:]; H = int(W*16/9); f = letra(16)
def q(a): v, t = a; return Image.open(io.BytesIO(subprocess.run(['ffmpeg', '-v', 'error', '-ss', t, '-i', v, '-frames:v', '1', '-vf', f'scale={W}:{H}', '-f', 'image2pipe', '-c:v', 'png', '-'], capture_output=True).stdout)).convert('RGB')
with ThreadPoolExecutor(8) as ex: I = list(ex.map(q, [(v, t) for v in (A, B) for t in T]))
im = Image.new('RGB', (W*len(T), H*2+4))
for i, x in enumerate(I): r, c = divmod(i, len(T)); ImageDraw.Draw(x).text((5, H-20), ('A ' if not r else 'B ')+T[c], fill=(255, 255, 0), font=f); im.paste(x, (c*W, r*(H+4)))
im.save(o, quality=91)
