"""draws the tileable loud flower wallpaper (engine/motor/tex/floral.webp, floral2.webp). Run once: $PY tools/feitos/faz_floral.py"""
import skia, math, random, sys, os
N=1024; R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../engine/motor/tex/')
F=lambda c:skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(*[int(c[i:i+2],16) for i in (1,3,5)]))
def S(w,c): p=F(c); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join); return p
def curva(P):
    q=skia.Path(); n=len(P); q.moveTo(*P[0])
    for i in range(n):
        a,b,c,d=P[i-1],P[i],P[(i+1)%n],P[(i+2)%n]; q.cubicTo(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(d[0]-b[0])/6,c[1]-(d[1]-b[1])/6,*c)
    q.close(); return q
def rosa(c,x,y,r,cs,seed,tr):
    g=random.Random(seed); c.save(); c.translate(x,y); c.rotate(g.uniform(0,360))
    for k,(rr,n) in enumerate(((1.,7),(.78,6),(.56,5),(.36,4))):
        for i in range(n):
            a=2*math.pi*(i+.5*(k%2))/n+g.uniform(-.1,.1); w=2.5*rr*r/n; d=rr*r*.62; px,py=math.cos(a),math.sin(a); L=lambda u,v:(px*u-py*v,py*u+px*v)
            q=curva([L(d-w*.55,-w*.62),L(d+w*.35,-w*.80),L(d+w*.72,-w*.15),L(d+w*.62,w*.35),L(d+w*.25,w*.82),L(d-w*.55,w*.62)]); c.drawPath(q,F(cs[min(k,3)] if i%2 else cs[min(k+1,4)])); c.drawPath(q,S(r*.030,tr)); c.drawPath(curva([L(d+w*.40,-w*.35),L(d+w*.52,0),L(d+w*.40,w*.30),L(d+w*.34,0)]),F(cs[0]))
    q=skia.Path(); [q.lineTo(math.cos(t)*r*.012*t,math.sin(t)*r*.012*t) if t else q.moveTo(0,0) for t in [i*.35 for i in range(48)]]; c.drawCircle(0,0,r*.24,F(cs[4])); c.drawCircle(0,0,r*.24,S(r*.03,tr)); c.drawPath(q,S(r*.030,tr)); c.restore()
def folha(c,x,y,L,a,cs,tr):
    c.save(); c.translate(x,y); c.rotate(a); q=curva([(0,0),(L*.25,-L*.20),(L*.62,-L*.20),(L,0),(L*.62,L*.20),(L*.25,L*.20)]); c.drawPath(q,F(cs[0])); c.save(); c.clipPath(q,skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeLTRB(0,0,L,L),F(cs[1])); c.restore(); c.drawPath(q,S(L*.035,tr)); c.drawLine(0,0,L*.86,0,S(L*.028,tr)); [c.drawLine(L*u,0,L*(u+.14),s*L*.12,S(L*.020,tr)) for u in (.22,.42,.62) for s in (-1,1)]; c.restore()
def miuda(c,x,y,r,cor,mi,tr): [(c.drawCircle(x+math.cos(a)*r*.6,y+math.sin(a)*r*.6,r*.46,F(cor)),c.drawCircle(x+math.cos(a)*r*.6,y+math.sin(a)*r*.6,r*.46,S(r*.12,tr))) for a in [i*1.2566 for i in range(5)]]; c.drawCircle(x,y,r*.36,F(mi)); c.drawCircle(x,y,r*.36,S(r*.12,tr))
def faz(nome,fundo,listra,tr,G,V,mi,seed=3):
    s=skia.Surface(N,N); c=s.getCanvas(); c.clear(F(fundo).getColor()); [c.drawRect(skia.Rect.MakeXYWH(i*N/8,0,N/16,N),F(listra)) for i in range(8)]
    R_=[(250,270,205,0),(760,190,150,1),(720,700,215,2),(215,790,160,1)]; m=[(500,470),(480,60),(985,470),(470,960),(25,540),(985,960)]
    for dx in (-N,0,N):
        for dy in (-N,0,N):
            g=random.Random(seed)
            for x,y,r,k in R_:
                a0=g.uniform(0,360)
                for i in range(7): a=a0+i*51+g.uniform(-9,9); folha(c,x+dx+math.cos(math.radians(a))*r*.72,y+dy+math.sin(math.radians(a))*r*.72,r*.86,a,V[i%2],tr)
    for dx in (-N,0,N):
        for dy in (-N,0,N): [rosa(c,x+dx,y+dy,r,G[k],int(x),tr) for x,y,r,k in R_]; [miuda(c,x+dx,y+dy,38,*mi,tr) for x,y in m]
    s.makeImageSnapshot().save(R+nome+'.webp',skia.kWEBP)
RS=['#FFD0DE','#FF9DBC','#F26A98','#D8467A','#B22E62']; LR=['#FFE3B0','#FFBE6A','#F99638','#E0701E','#B84E12']; AM=['#FFF6C0','#FFE778','#F9CC34','#E0A81C','#B8800E']
faz('floral','#1F6B52','#247A5C','#16303A',(RS,AM,LR),(('#7CC25A','#58A244'),('#A8D86A','#7CBC4C')),('#FFFFFF','#F9CC34'))
faz('floral2','#F6E3EA','#FBEFF2','#6A3A56',(['#FFFFFF','#FFE4EC','#FFC2D4','#F79CB8','#E87A9E'],['#FFFFFF','#E8F4FF','#C4E0F8','#98C4EC','#6CA4D8'],['#FFFFFF','#FFE4EC','#FFC2D4','#F79CB8','#E87A9E']),(('#8CCB8E','#6CB070'),('#B2DCA0','#8CC480')),('#FFFFFF','#F9CC34'),5)
