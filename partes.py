# partes.py PROJECT ESC SAMPLES [SCENES] : splits the scenes into equal jobs and writes trabalho.json
import sys,json,os; sys.path[:0]=['engine/motor',f'projetos/{sys.argv[1]}']; import plano
so=sys.argv[4].split(',') if len(sys.argv)>4 else list(plano.CLIPES); P=[]; n=int(os.environ.get('TAM','80'))
for c in so:
    a,b=plano.CLIPES[c]['q']; k=max(1,round((b-a+1)/n)); s=[a+round((b-a+1)*i/k) for i in range(k+1)]; P+=[f'{c}_{s[i]}-{s[i+1]-1}' for i in range(k)]
json.dump(dict(projeto=sys.argv[1],esc=int(sys.argv[2]),amostras=int(sys.argv[3]),partes=P,vez=os.popen('date +%s').read().strip()),open('trabalho.json','w'),indent=1); print(len(P),P)
