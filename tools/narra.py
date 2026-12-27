# narra.py PROJECT : joins the lines, tightens pauses, writes voz.wav + word times + captions (all in frames of 30 fps)
import json,sys,re,numpy as np,soundfile as sf,os
sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'../engine/motor')]; import trata as TR; from sint import *; import legendas as LG; import hindi as HI
H=os.path.abspath(sys.argv[1]); L=json.load(open(H+'/falas.json')); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import regras as RG; NV=RG.novo(H); SRr=48000; os.makedirs(H+'/som',exist_ok=True)
PAUSA={l['id']:l.get('pausa',RG.PAUSA if NV else .12) for l in L}; PAUSA[L[-1]['id']]=0.; MAX={l['id']:l.get('max',RG.MAX if NV else .15) for l in L}; T=0.; X=[]; J=[]; SIL=[]; PAL=[]; OUT=[]
for l in L:
    d=json.load(open(f"{H}/_voz/{l['id']}.json")); x,_=sf.read(f"{H}/_voz/{l['id']}.wav"); al=d['alignment']; C=al['characters']; S=al['character_start_times_seconds']; E=al['character_end_times_seconds']; W=[]; i=0
    while i<len(C):
        if C[i].isspace(): i+=1; continue
        j=i
        while j<len(C) and not C[j].isspace(): j+=1
        W.append([''.join(C[i:j]),S[i],E[j-1]]); i=j
    tx=l['say'].split(); assert len(tx)==len(W),(l['id'],tx,W); x=x/np.abs(x).max()*.8
    n=480; e=np.array([np.abs(x[k:k+n]).max() for k in range(0,len(x),n)]); q=e<.022; mx=MAX[l['id']]; keep=np.ones(len(e),bool); k=0; on=np.flatnonzero(~q); keep[:max(0,on[0]-2)]=False; keep[on[-1]+8:]=False; k=on[0]
    while k<on[-1]:
        if q[k]:
            j=k
            while q[j]: j+=1
            g=int(mx*100)
            if j-k>g: keep[k+g//2:j-(g-g//2)]=False
            k=j
        else: k+=1
    m=np.repeat(keep,n)[:len(x)]; m=np.r_[m,np.zeros(max(0,len(x)-len(m)),bool)]; cum=np.r_[0,np.cumsum(m)]/SRr; f=lambda t: float(cum[min(len(cum)-1,int(t*SRr))]); y=x[m]
    P=[(w,T+f(a),T+f(b)) for w,(_,a,b) in zip(tx,W)]; PAL.append(P); OUT.append(dict(id=l['id'],who=l.get('who'),q0=round(T*30),q1=round((T+len(y)/SRr)*30),w=[(w,round(a*30)) for w,a,b in P])); J.append([round(P[0][1],3),round(P[-1][2],3),'n',l['say']]); X+=[y,np.zeros(int(PAUSA[l['id']]*SRr))]; z=np.flatnonzero(np.abs(y)>.022); SIL.append((T+z[0]/SRr,T+z[-1]/SRr,len(tx),d.get('_f'),bool(l.get('who')),tx[-1][-1]=='?')); T+=len(y)/SRr+int(PAUSA[l['id']]*SRr)/SRr
x=np.concatenate(X); NQ=int(np.ceil(len(x)/SRr*30))+int(os.environ.get('CAUDA','14' if NV and RG.fim(L)=='clean' else '2')); B=[]; R=[]
for p in PAL: B+=HI.blocos([(w,a) for w,a,b in p])
q=[max(0,int(round(b[0]*30))-1) for b in B]; q[0]=0
for k in range(len(B)):
    j=[q[k],q[k+1] if k+1<len(B) else NQ,B[k][1]]
    if R and j[1]-j[0]<5 and len(R[-1][2]+j[2])<=15 and R[-1][2][-1] not in '.,!?;:': R[-1][1]=j[1]; R[-1][2]+=' '+j[2]
    else: R.append(j)
open(H+'/som/legendas.tsv','w').write('\n'.join(f'{a}\t{b}\t{t}' for a,b,t in R)+'\n')
v=TR.nivela(pa(x,78,3)); v=TR.essa(v,lim=-31); v=TR.comp(v,-25,2.4); v=np.tanh(v*1.3)/1.3; sf.write(H+'/som/voz.wav',(v/np.abs(v).max()*.9).astype(np.float32),SR,subtype='FLOAT')
e=np.sqrt(np.convolve(v**2,np.ones(1600)/1600,'same'))[::1600]; e=np.r_[e,np.zeros(max(0,NQ-len(e)))]; ref=np.quantile(e[e>.01],.9); json.dump(dict(falas=J,palavras=[[(w,a) for w,a,b in p] for p in PAL],boca=[round(float(min(1,z/ref)),3) for z in e[:NQ]]),open(H+'/som/tempo.json','w')); json.dump(OUT,open(H+'/tempos.json','w'))
print('NQ',NQ,'%.1fs'%(NQ/30))
for o in OUT: print(o['id'],o['q0'],o['q1'],' '.join(f'{w}@{a}' for w,a in o['w']))
if NV:
    q=[c/(b-a)*60 for a,b,c,_,w,_ in SIL if c>=5 and not w]; g=[y[0]-x_[1] for x_,y in zip(SIL,SIL[1:])]; f=[z for *_,z,w,p in SIL if z is not None and not w and not p]
    json.dump(dict(speed=float(np.mean(q)),gap=float(np.mean(g)),first10=int(sum(a<10 for a,*_ in SIL)),dur=NQ/30,fall=100*float(np.mean([z<-1 for z in f])) if f else 100.),open(H+'/som/voz_medida.json','w')); P=RG.voz(H); print('RULES OK' if not P else 'PROBLEMS:\n- '+'\n- '.join(P)); sys.exit(1 if P else 0)
