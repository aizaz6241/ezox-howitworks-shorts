import glob,re,os,shutil,numpy as np,cv2
K='/home/claude/dx/projetos/dx_phirki/_k'; K0=K+'0'
for c in ('A1','U1'): os.path.exists(f'{K0}/{c}') or shutil.copytree(f'{K}/{c}',f'{K0}/{c}')
R=[]
for f in sorted(glob.glob('/tmp/rv/*.npy')):
    c,q=re.search(r'(\w\d)_(\d+)\.npy',f).groups(); q=int(q); a=np.load(f).astype(np.float32); b=np.load(f.replace('/rv/','/rn/')).astype(np.float32); d=(b-a)[:,:,::-1]*255; m=np.abs(d).max(2)>3
    R.append((c,q,int(m.sum())))
    if m.sum()<30: continue
    ys,xs=np.where(m); g=f'{K0}/{c}/q{q:04d}.jpg'; x=cv2.imread(g).astype(np.float32); m3=cv2.GaussianBlur(cv2.dilate(m.astype(np.uint8),np.ones((5,5),np.uint8)).astype(np.float32),(0,0),1.)[...,None]
    n=(b[:,:,::-1]*255); k=n; cv2.imwrite(f'{K}/{c}/q{q:04d}.jpg',(x*(1-m3)+k*m3).round().astype(np.uint8),[1,97])
    if q in (0,20,45,84,1985): print(c,q,'area',xs.min(),xs.max(),ys.min(),ys.max())
print([r for r in R if r[2]>=30][0],[r for r in R if r[2]>=30][-1],[r for r in R if r[0]=='U1'][:10])
L=[cv2.imread(f'{K}/{c}/q{q:04d}.jpg')[700:1400,480:1080] for c,q in (('U1',1975),('U1',1985),('A1',0),('A1',10),('A1',30),('A1',55),('A1',78),('A1',88))]
L=[cv2.resize(x,None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA) for x in L]; cv2.imwrite('/tmp/h.jpg',np.vstack([np.hstack(L[:4]),np.hstack(L[4:])]))
