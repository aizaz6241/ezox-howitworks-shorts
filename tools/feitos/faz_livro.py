"""draws the two pages of the murder mystery (engine/motor/tex/livro_pag.webp) and the last page (livro_fim.webp). Run once: $PY tools/feitos/faz_livro.py"""
import skia, random, os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../engine/motor/'); T=skia.Typeface.MakeFromFile(R+'fontes/ArchivoBlack-Regular.ttf'); W,H=2048,1536
P=lambda c,a=255:skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(a,*[int(c[i:i+2],16) for i in (1,3,5)]))
def linhas(c,x0,x1,y0,n,g,passo=62,ult=.6):
    """printed lines as rows of little words"""
    for i in range(n):
        x=x0+(60 if i==0 else 0); y=y0+i*passo; fim=x1 if i<n-1 else x0+(x1-x0)*ult
        while x<fim-30: w=min(g.uniform(40,150),fim-x); c.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,20),9,9,P('#6A5A62',215)); x+=w+24
def texto(c,s,x,y,t,cor='#2A1E2A'): f=skia.Font(T,t); c.drawString(s,x-f.measureText(s)/2,y,f,P(cor))
def base():
    s=skia.Surface(W,H); c=s.getCanvas(); c.clear(P('#FBF3DF').getColor())
    for x0,x1 in ((W/2-170,W/2),(W/2+170,W/2)): c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(x0,0),(x1,0)],[skia.ColorSetARGB(0,120,80,70),skia.ColorSetARGB(120,120,80,70)])))
    return s,c
s,c=base(); g=random.Random(4); linhas(c,130,W/2-150,150,20,g); texto(c,'311',W/2-W/4,1470,54,'#8A7078'); linhas(c,W/2+150,W-130,150,6,g); m=W*3/4
for i,(p,t) in enumerate((('THE',190),('KILLER',214),('WAS',190),('THE...',190))): texto(c,p,m,720+i*205,t)
s.makeImageSnapshot().save(R+'tex/livro_pag.webp',skia.kWEBP)
