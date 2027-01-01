"""Referência em cima (r_<tempo>.png), nosso embaixo (m_<tempo>.png). uso: python3 lado.py saida.jpg pasta_ref pasta_nossa t1 t2 ..."""
import sys
from PIL import Image, ImageDraw, ImageFont
def letra(n):
    for f in ('/System/Library/Fonts/Helvetica.ttc', 'C:/Windows/Fonts/arial.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'):
        try: return ImageFont.truetype(f, n)
        except OSError: pass
    return ImageFont.load_default()
o,a,b,ts=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4:]; W=min(400,2560//len(ts)); H=int(W*16/9); im=Image.new('RGB',(W*len(ts),H*2+4)); f=letra(18)
for i,t in enumerate(ts):
    for j,p in enumerate((f'{a}/r_{t}.png',f'{b}/m_{float(t):g}.png')):
        x=Image.open(p).convert('RGB').resize((W,H),Image.LANCZOS); ImageDraw.Draw(x).text((5,H-22),('ref ' if not j else 'nosso ')+t,fill=(255,255,0),font=f); im.paste(x,(i*W,j*(H+4)))
im.save(o,quality=92)
