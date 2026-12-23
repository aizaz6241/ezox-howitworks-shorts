# folha.py PROJECT OUT.jpg SCENE,SCENE [COLUMNS=6] [WIDTH=378] : captioned contact sheet of the test frames
import sys,os; sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'../engine/motor')]
import cv2,glob,numpy as np,legendas,re
H,out,cs=sys.argv[1:4]; n=int(sys.argv[4]) if len(sys.argv)>4 else 6; W=int(sys.argv[5]) if len(sys.argv)>5 else 378
LEG=[l.rstrip('\n').split('\t') for l in open(H+'/som/legendas.tsv')]; F=[]
for c in cs.split(','):
    for f in sorted(glob.glob(f'{H}/_p/k/{c}/q*.jpg')):
        a=cv2.resize(cv2.imread(f),(540,960)).astype(np.float32); q=int(re.search(r'q(\d+)',f)[1]); t=next((x[2] for x in LEG if int(x[0])<=q<int(x[1])),'-'); X,Y,rgb,al=legendas.desenha(t,.5); h,w=al.shape[:2]; X=max(X,0); r=a[Y:Y+h,X:X+w]; al=al[:,:r.shape[1]]; rgb=rgb[:,:r.shape[1]]; r[:]=r*(1-al)+rgb[...,::-1]*255*al; a=a.astype(np.uint8); cv2.putText(a,f'{c} {q}',(8,26),0,.8,(0,0,255),2); F.append(cv2.resize(a,(W,W*16//9),interpolation=cv2.INTER_AREA))
F+=[np.zeros_like(F[0])]*(-len(F)%n); cv2.imwrite(out,np.vstack([np.hstack(F[i:i+n]) for i in range(0,len(F),n)]))
