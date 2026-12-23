"""partes.py PROJECT SIZE% SAMPLES [SCENES] : splits scenes into small jobs and writes trabalho.json (TAM = frames per job, default 40)"""
import sys,json,os,time; R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); p=os.path.basename(sys.argv[1].rstrip('/')); sys.dont_write_bytecode=True; sys.path[:0]=[R+'/engine/motor',f'{R}/projetos/{p}',R+'/biblioteca']; import plano
so=sys.argv[4].split(',') if len(sys.argv)>4 else list(plano.CLIPES); P=[]; n=int(os.environ.get('TAM','40'))
for c in so:
    a,b=plano.CLIPES[c]['q']; k=max(1,round((b-a+1)/n)); s=[a+round((b-a+1)*i/k) for i in range(k+1)]; P+=[f'{c}_{s[i]}-{s[i+1]-1}' for i in range(k)]
json.dump(dict(projeto=p,esc=int(sys.argv[2]),amostras=int(sys.argv[3]),partes=P,vez=int(time.time())),open(R+'/trabalho.json','w'),indent=1); print(len(P),'jobs')
