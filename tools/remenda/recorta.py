"""recorta.py H SCENE PLATES OUT : full-size 2D of one scene over cheap plates, keeps only the area of the floor display (change VISOR for another place).
Run it with the old and with the new cena2d.py (two copies of plano.py, cena2d.py, som/), then aplica.py DIR _k SCENE adds the difference to the finished frames (DIR has rv = old, rn = new)."""
import sys,os; H,cl,pl,out=sys.argv[1:5]; sys.argv=['x',H]; sys.path[:0]=['/home/claude/hist/engine/motor']; os.chdir('/home/claude/hist/engine/motor')
import compoe as K, plano, camera as CM, numpy as np
from elevador_medidas import VISOR
from multiprocessing import Pool
def um(q):
    P=plano.CLIPES[cl]; C,R,f=CM.posec(P,q)[:3]; p=[]
    for dx in (-.36,.36):
        for dz in (-.16,.16): c=R.T@(np.array([VISOR[0]+dx,VISOR[1],VISOR[2]+dz])-C); p.append((f*c[0]/c[2]+540,f*c[1]/c[2]+960))
    p=np.array(p); x0,y0=np.clip(p.min(0)-6,0,[1079,1919]).astype(int); x1,y1=np.clip(p.max(0)+6,1,[1080,1920]).astype(int)
    if x1-x0<3 or y1-y0<3: return
    a=K.quadro(cl,q,pl,1.); np.savez(f'{out}/{cl}_{q}.npz',b=(x0,y0,x1,y1),a=a[y0:y1,x0:x1].astype(np.float32))
if __name__=='__main__':
    os.makedirs(out,exist_ok=True); a,b=plano.CLIPES[cl]['q']
    with Pool(2) as p: p.map(um,range(a,b+1),chunksize=4)
