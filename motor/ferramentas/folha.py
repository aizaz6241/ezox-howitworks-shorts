"""Junta quadros soltos numa folha só, para conferir muitos de uma vez.
uso (na pasta motor): python3 ferramentas/folha.py folha.jpg colunas largura pasta t1 t2 ...      ex.: ... folha.jpg 6 300 saida/q 0.5 1.2 3"""
import sys
from PIL import Image, ImageDraw
o, n, W, D, T = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5:]; H = int(W*16/9); im = Image.new('RGB', (W*n, H*((len(T)+n-1)//n)))
for i, t in enumerate(T): x = Image.open(f'{D}/m_{float(t):g}.png').convert('RGB').resize((W, H)); ImageDraw.Draw(x).text((5, H-14), t, fill=(255, 255, 0)); im.paste(x, ((i%n)*W, (i//n)*H))
im.save(o, quality=90)
