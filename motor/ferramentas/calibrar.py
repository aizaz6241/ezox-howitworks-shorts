"""Descobre a câmera de um quadro da referência a partir de pontos conhecidos do objeto.
Entrada (JSON): {"fov":28,"quadros":{"nome":{"pts":[[x3d,y3d,z3d,px,py],...],"az":0,"livre_fov":false}}}. Pixels em 1080x1920. Anéis: ["anel",raio,y,"esq|dir|frente|tras",px,py].
uso: python3 calibrar.py pontos.json"""
import json,sys
import numpy as np
W,H=1080,1920
def proj(P,q,fov):
    az,el,d,ax,ay,ro=q; c=np.array([ax+d*np.cos(el)*np.sin(az),ay+d*np.sin(el),d*np.cos(el)*np.cos(az)]); a=np.array([ax,ay,0.])
    z=(c-a)/np.linalg.norm(c-a); x=np.cross([0,1,0],z); x/=np.linalg.norm(x); y=np.cross(z,x); r=np.array([x*np.cos(ro)+y*np.sin(ro),y*np.cos(ro)-x*np.sin(ro),z])
    v=(P-c)@r.T; f=H/2/np.tan(np.radians(fov)/2); return np.c_[W/2+f*v[:,0]/-v[:,2],H/2-f*v[:,1]/-v[:,2]],c
def pts(q,fov,L):
    out=[]
    for p in L:
        if p[0]=='anel':
            t=np.linspace(0,2*np.pi,181); R=np.c_[p[1]*np.sin(t),np.full(181,p[2]),p[1]*np.cos(t)]; s,_=proj(R,q,fov)
            i={'esq':s[:,0].argmin(),'dir':s[:,0].argmax(),'frente':s[:,1].argmax(),'tras':s[:,1].argmin()}[p[3]]; out.append(s[i])
        else: out.append(proj(np.array([p[:3]],float),q,fov)[0][0])
    return np.array(out)
D=json.load(open(sys.argv[1]))
for n,k in D['quadros'].items():
    alvo=np.array([p[-2:] for p in k['pts']],float); best=None
    for el0 in k.get('el0',[-.6,-.2,.15,.5,1.0]):
        q=np.array([np.radians(k.get('az',0)),el0,k.get('d0',14),0,1.2,0.]+([k.get('fov',D['fov'])] if k.get('livre_fov') else [])); lam=1e-2
        F=lambda q:(pts(q[:6],q[6] if len(q)>6 else k.get('fov',D['fov']),k['pts'])-alvo).ravel()
        r=F(q); free=[1,2,3,4,5]+([6] if len(q)>6 else [])
        for _ in range(80):
            J=np.zeros((len(r),len(free)))
            for j,i in enumerate(free): e=np.zeros(len(q)); h=1e-4*max(1,abs(q[i])); e[i]=h; J[:,j]=(F(q+e)-r)/h
            A=J.T@J; s=np.linalg.solve(A+lam*np.diag(np.diag(A)+1e-6),-J.T@r); q2=q.copy(); q2[free]+=s; r2=F(q2)
            if (r2@r2)<(r@r): q,r,lam=q2,r2,lam*.4
            else: lam*=4
            if lam>1e8: break
        if best is None or r@r<best[1]@best[1]: best=(q,r)
    q,r=best; fov=q[6] if len(q)>6 else k.get('fov',D['fov']); _,c=proj(np.zeros((1,3)),q[:6],fov)
    print(f"{n:8s} erro {np.sqrt((r**2).mean()):5.1f}px  az {np.degrees(q[0]):6.1f} el {np.degrees(q[1]):6.1f} d {q[2]:6.2f} ax {q[3]:5.2f} ay {q[4]:5.2f} roll {np.degrees(q[5]):5.1f} fov {fov:4.1f}")
