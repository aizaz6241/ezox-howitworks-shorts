import sys,os,cv2,math,numpy as np
D='/home/claude/dx/engine/motor'; H='/home/claude/dx/projetos/dx_phirki'; os.chdir(D); sys.path[:0]=[D,H,'/home/claude/dx/biblioteca']
from fx import *; import camera as CM, ator, plano, cena2d
from multiprocessing import Pool
def mk(c,q,val):
    P=plano.CLIPES[c]; e=.5; W,Hh=540,960; z=np.full((Hh,W),9e3,np.float32); ca={}; cam=lambda x:(ca.setdefault(x,CM.posec(P,x)[:3]) if x not in ca else ca[x]); ator.CTX.clear(); T=dict(plano.TONS,**P.get('tons',{})); ator.CTX.update(cam=cam,z=z,sol=P['sol'],tons=T,boca=plano.BOCA,q=q,luz2d=(-.5,-.8))
    Q=Quadro(np.full((Hh,W,3),val,np.float32),e); Q.z=z; Q.top=np.zeros((Hh,W,4),np.float32); Q.zf=z.copy(); getattr(cena2d,c)(Q,q); return cv2.resize(np.clip(Q.a,0,1),(1080,1920))
def proj_(P,q,w): C,R,f,_=CM.posec(P,q); c=R.T@(np.array(w,float)-C); return f*c[0]/c[2]+540,f*c[1]/c[2]+960,c[2]
def quad(P,q,s,x0,x1,y): return [proj_(P,q,(s*x,5.2+b,.061)) for x,b in ((x0,-y),(x1,-y),(x1,y),(x0,y))]
def poly(K,d=0):
    m=np.zeros((1920,1080),np.uint8); cv2.fillConvexPoly(m,np.round(np.array([k[:2] for k in K])).astype(np.int64).clip(-4000,6000).astype(np.int32),255); return cv2.dilate(m,np.ones((d,d),np.uint8))>0 if d else m>0
def um(t):
    c,q=t; P=plano.CLIPES[c]; f=f'{H}/_k/{c}/q{q:04d}.jpg'; a=cv2.imread(f).astype(np.float32); g=a.max(2); al=None; tot=0
    for s in (-1,1):
        K=quad(P,q,s,.965,1.11,.285)
        if min(k[2] for k in K)<.5: continue
        m=poly(K,5); d=m&(g<118)
        if d.sum()<10: continue
        if al is None: w=mk(c,q,1.); b=mk(c,q,0.); al=1-(w-b).mean(2); w=w[:,:,::-1]
        ch=cv2.dilate((al>.88).astype(np.uint8),np.ones((3,3),np.uint8))>0; d&=~ch
        if d.sum()<6: continue
        v=poly(quad(P,q,s,.55,.90,.2))&~ch&(g>120)
        v=v if v.sum()>30 else poly(quad(P,q,s,1.15,1.5,1.2))&~ch&(g>120)
        if v.sum()<30: tot-=10**6; continue
        cor=np.median(a[v]/np.maximum(w[v],.2),0); dd=cv2.dilate(d.astype(np.uint8),np.ones((5,5),np.uint8)).astype(np.float32); dd=cv2.GaussianBlur(dd*(~ch),(0,0),1.)[...,None]; a=a*(1-dd)+np.clip(cor*w,0,255)*dd; tot+=int(d.sum())
    if tot>0: cv2.imwrite(f,a.round().astype(np.uint8),[1,97])
    return c,q,tot
if __name__=='__main__':
    J=[(c,q) for c in ('E1','F1','G1','H1','T1') for q in range(plano.CLIPES[c]['q'][0],plano.CLIPES[c]['q'][1]+1)]
    import shutil; os.path.exists(H+'/_k0') or [shutil.copytree(f'{H}/_k/{c}',f'{H}/_k0/{c}') for c in ('E1','F1','G1','H1','T1')]
    with Pool(2) as p: R=p.map(um,J,chunksize=8)
    for c in ('E1','F1','G1','H1','T1'): r=[x for x in R if x[0]==c]; print(c,len(r),'fixed',sum(x[2]>0 for x in r),'nofill',[x[1] for x in r if x[2]<0][:20])
