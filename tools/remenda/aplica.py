import sys,glob,re,numpy as np,cv2
S,K,cl=sys.argv[1:4]; n=0
for f in sorted(glob.glob(f'{S}/rv/{cl}_*.npz')):
    q=int(re.search(r'_(\d+)\.npz',f)[1]); a=np.load(f); b=np.load(f.replace('/rv/','/rn/')); x0,y0,x1,y1=a['b']; d=(b['a']-a['a'])[:,:,::-1]*255
    if np.abs(d).max()<2: continue
    g=f'{K}/{cl}/q{q:04d}.jpg'; m=cv2.imread(g).astype(np.float32); m[y0:y1,x0:x1]=np.clip(m[y0:y1,x0:x1]+d,0,255); cv2.imwrite(g,(m+.5).clip(0,255).astype(np.uint8),[1,97]); n+=1
print(cl,n,'frames patched')
