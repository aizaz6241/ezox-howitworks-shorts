"""Folha com régua: quadros da referência lado a lado, com linhas a cada 100 px (rótulo a cada 200) para medir pontos.
uso: python3 regua.py saida.jpg quadro_1.png quadro_2.png ..."""
import sys
from PIL import Image, ImageDraw, ImageFont
def letra(n):
    for f in ('/System/Library/Fonts/Helvetica.ttc', 'C:/Windows/Fonts/arial.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'):
        try: return ImageFont.truetype(f, n)
        except OSError: pass
    return ImageFont.load_default()
fs=sys.argv[2:]; W=520; H=int(W*16/9); f=letra(15); k=W/1080
im=Image.new('RGB',(W*len(fs),H))
for i,p in enumerate(fs):
    a=Image.open(p).convert('RGB').resize((W,H)); d=ImageDraw.Draw(a)
    for v in range(100,1920,100):
        big=v%200==0
        d.line([(0,v*k),(W if big else 10,v*k)],fill=(0,255,120) if big else (0,140,70))
        if big: d.text((3,v*k+1),str(v),fill=(255,255,0),font=f)
        if v<1080:
            d.line([(v*k,0),(v*k,H if big else 10)],fill=(0,200,255) if big else (0,110,140))
            if big: d.text((v*k+2,H-18),str(v),fill=(255,255,0),font=f)
    d.text((W-60,4),p.split('_')[-1][:-4],fill=(255,80,80),font=f); im.paste(a,(i*W,0))
im.save(sys.argv[1],quality=92)
