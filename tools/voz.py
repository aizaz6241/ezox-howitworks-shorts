"""voz.py FILM [--takes N] [--so SEED] : the narration, in ONE continuous ElevenLabs v4 request (that is what makes the melody natural), N seeds, the best take wins.
filmes/FILM/falas.json = [{"id","say","tts","tag","pausa"}]
  say = Roman Urdu caption words. *word* or *two words* = key word (gets the orange box). tts = the same words in Devanagari, same count; numbers joined with _ (230 <-> दो_सौ_तीस)
  tag = optional direction before the sentence: curious, surprised, impressed, serious, whispers, excited (at most 5 in a film). pausa = silence after the sentence in s (default .40; .55-.75 before the big reveal)
Writes filmes/FILM/som/{voz.wav,tempo.json} and motor/legenda.json. Needs ELEVEN_API_KEY. Prints the measured melody next to Zack D. Films' numbers (ZACK.md)."""
import json,os,sys,re,base64,subprocess,urllib.request,urllib.error,numpy as np,soundfile as sf,parselmouth
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); F=sys.argv[1]; H=f'{R}/filmes/{F}'; os.makedirs(H+'/som',exist_ok=True); os.makedirs(H+'/_voz',exist_ok=True); opt=lambda k,d:type(d)(sys.argv[sys.argv.index(k)+1]) if k in sys.argv else d
V='PGnJCOJM679NpBwi71JI'; L=json.load(open(H+'/falas.json')); sys.path.insert(0,R+'/tools'); import regras,quem; SR=48000; TEMPO=1.07; MODELO='eleven_v4'   # never eleven_v3: this voice is not trained for it and another person comes out (tools/quem.py)
FPS=30
E=regras.texto(L)
if E: sys.exit('The script breaks the rules, no voice made:\n- '+'\n- '.join(E))
def api(u,b=None):
    r=urllib.request.Request('https://api.elevenlabs.io'+u,data=json.dumps(b).encode() if b else None,headers={'xi-api-key':os.environ['ELEVEN_API_KEY'],'Content-Type':'application/json'}); return json.load(urllib.request.urlopen(r,timeout=240))
def credito():
    s=api('/v1/user/subscription'); import time; return s['character_limit']-s['character_count'],max(0,(s['next_character_count_reset_unix']-time.time())/86400)
T=' '.join((f"[{l['tag']}] " if l.get('tag') else '')+l['tts'].replace('_',' ') for l in L)
def take(sd):
    f=f'{H}/_voz/{sd}'; 
    if not(os.path.exists(f+'.json') and json.load(open(f+'.json')).get('m')==MODELO and json.load(open(f+'.json'))['t']==T):
        try: d=api(f'/v1/text-to-speech/{V}/with-timestamps?output_format=mp3_44100_128',dict(text=T,model_id=MODELO,voice_settings=dict(stability=.5,similarity_boost=.8,use_speaker_boost=True),seed=sd))
        except urllib.error.HTTPError as e: sys.exit(f'ElevenLabs refused: {e.code} {e.read()[:300]!r}')
        open(f+'.mp3','wb').write(base64.b64decode(d['audio_base64'])); json.dump(dict(t=T,m=MODELO,a=d['alignment']),open(f+'.json','w'))
    subprocess.run(['ffmpeg','-v','error','-y','-i',f+'.mp3','-ar',str(SR),'-ac','1',f+'.wav'],check=True); x,_=sf.read(f+'.wav'); a=json.load(open(f+'.json'))['a']; W=[]; on=True; w=''
    for c,s,e in zip(a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']):
        if c=='[': on=False
        if on and not c.isspace():
            if not w: s0=s
            w+=c; e0=e
        elif w: W.append([w,s0,e0]); w=''
        if c==']': on=True
    if w: W.append([w,s0,e0])
    S=[];k=0
    for l in L:
        q=[]
        for t in l['tts'].split(): n=len(t.split('_')); q.append([t,W[k][1],W[k+n-1][2]]); k+=n
        S.append(q)
    assert k==len(W),(k,len(W)); return x,S
def ativo(x):
    n=SR//100; e=np.sqrt(np.mean(x[:len(x)//n*n].reshape(-1,n)**2,1)); return e>np.percentile(e,95)*10**(-32/20)
def mede(x,S):
    p=parselmouth.Sound(x[::3],SR/3).to_pitch_ac(time_step=.01,pitch_floor=65,pitch_ceiling=340); t=p.xs(); h=p.selected_array['frequency']; ok=h>0; m=np.median(h[ok]); st=lambda v:12*np.log2(v/m); r=[]
    for q in S:
        u=h[ok&(t>=q[0][1])&(t<=q[-1][2])]; n=len(u); r.append((st(np.median(u[:max(3,n//4)])),st(np.median(u[-max(3,n//5):])),st(np.percentile(u,95))-st(np.percentile(u,5))) if n>12 else (0,0,0))
    r=np.array(r); return dict(pitch=[int(np.percentile(h[ok],k)) for k in (10,50,90)],sobe=float(np.mean(r[:,0]>1)),desce=float(np.mean(r[:,1]<-1.5)),faixa=float(np.mean(r[:,2])),frases=r.round(1).tolist())
nota=lambda m:m['sobe']*1.2+m['desce']*1.5+min(1,m['faixa']/18)-abs(m['pitch'][1]-147)/150
NT=3
if 'ELEVEN_API_KEY' in os.environ:
    c,d=credito(); NT=3 if c/max(d,1)>2200 else 2 if c/max(d,1)>1250 else 1   # a take costs about 330 credits; the other two channels need about 800 a day
    print(f'ElevenLabs credits left: {c}, {d:.0f} days to the reset')
SD=[opt('--so',0)] if '--so' in sys.argv else [11,23,37,51,68][:opt('--takes',NT)]; B=None
for sd in SD:
    x,S=take(sd); m=mede(x,S); m['aarush']=quem.aarush(x,SR); n=nota(m)+4*(m['aarush']-.85)-(9 if m['aarush']<quem.LIM else 0); print(f"take {sd}: score {n:.2f} Aarush {m['aarush']:.2f} pitch {m['pitch']} starts high {m['sobe']*100:.0f}% comes down {m['desce']*100:.0f}% range {m['faixa']:.0f} st")
    if B is None or n>B[0]: B=(n,sd,x,S,m)
n,sd,x,S,m=B; A=ativo(x)
# tighten: silence inside a sentence at most .30 (.50 after ...), between sentences = pausa
on=lambda a,b:(lambda z:(a+z[0]/100,a+(z[-1]+1)/100) if len(z) else (a,b))(np.flatnonzero(A[int(a*100):max(int(a*100)+1,int(b*100))]))
# where one sentence really ends and the next begins: the middle of the longest silence near the time that ElevenLabs reports (its times can be off by .2 s)
def corte(e,b):
    i,j=int(max(0,e-.45)*100),int((b+.45)*100); m=(0,int((e+b)*50)); k=i
    while k<min(j,len(A)):
        if not A[k]:
            z=k
            while z<min(j,len(A)) and not A[z]: z+=1
            m=max(m,(z-k,(z+k)//2)); k=z
        else: k+=1
    if m[0]<8: print(f'careful: almost no silence near {e:.2f} s')
    return m[1]/100
CT=[0.]+[corte(S[i][-1][2],S[i+1][0][1]) for i in range(len(S)-1)]+[len(x)/SR]
Y=[];T0=0.;P=[];I=[]
def poe(a,b): global T0; y=x[int(a*SR):int(b*SR)].copy(); k=min(240,len(y)//2); y[:k]*=np.linspace(0,1,k); y[-k:]*=np.linspace(1,0,k); Y.append(y); T0+=len(y)/SR
def cala(s): global T0; k=int(s*SR); Y.append(np.zeros(k)); T0+=k/SR
for i,(l,q) in enumerate(zip(L,S)):
    a,b=on(CT[i],CT[i+1]); a=max(CT[i],a-.03); b=min(CT[i+1],b+.07); sg=[];k=int(a*100); z=int(b*100); c0=a
    while k<z:
        if not A[min(k,len(A)-1)]:
            j=k
            while j<z and not A[min(j,len(A)-1)]: j+=1
            mx=.50 if any('...' in w[0] and abs(w[2]-k/100)<.35 for w in q) else .30
            if (j-k)/100>mx and j<z-8: sg.append((c0,k/100+mx/2)); c0=j/100-mx/2
            k=j
        else: k+=1
    sg.append((c0,b)); base=[];
    for u,v in sg: base.append((u,v,T0)); poe(u,v)
    g=lambda t:next((w0+min(max(t,u),v)-u for u,v,w0 in base if t<=v),T0)
    say=l['say'].split(); I.append([g(a),0]); P.append([[w,g(t[1]),g(t[2])] for w,t in zip(say,q)]); I[-1][1]=T0
    if i+1<len(L): cala(l.get('pausa',.40)*TEMPO)
y=np.concatenate(Y); sf.write(H+'/_voz/j.wav',y,SR); subprocess.run(['ffmpeg','-v','error','-y','-i',H+'/_voz/j.wav','-af',f'atempo={TEMPO},highpass=f=75,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120,alimiter=limit=.9',H+'/som/voz.wav'],check=True)
ENT=.10; k=1/TEMPO; fr=[dict(id=l['id'],de=round(ENT+a*k,3),ate=round(ENT+b*k,3),w=[[w.replace('*',''),round(ENT+s*k,3)] for w,s,e in p]) for l,(a,b),p in zip(L,I,P)]; dur=float(np.ceil((ENT+T0*k+opt('--cauda',.55))*FPS)/FPS)
v_,sv=sf.read(H+'/som/voz.wav'); m['aarush']=quem.aarush(v_,sv); print(f"finished voice: likeness to Aarush {m['aarush']:.2f}"); json.dump(dict(dur=dur,entrada=ENT,take=sd,medida=m,frases=fr),open(H+'/som/tempo.json','w'),ensure_ascii=False,indent=0)
# captions: cards of at most 2 lines, a line at most 17 letters
C=[]
for l,p,f in zip(L,P,fr):
    U=[];j=0; say=l['say'].split()
    while j<len(say):
        w=say[j]; t=f['w'][j][1]; c=w.startswith('*')
        if c and not w.rstrip('.,!?…').endswith('*'):
            while not say[j].rstrip('.,!?…').endswith('*'): j+=1; w+=' '+say[j]
        U.append(dict(p=w.replace('*','').replace('...',''),t=t,**({'c':1} if c else {}))); j+=1
    # best split into cards (1-2 lines, at most 18 letters a line): no orphans, breaks after commas
    from functools import lru_cache; tx=[z['p'] for z in U]; n_u=len(U); pont=lambda k:tx[k-1][-1] in ',;:' or '...' in say[min(k,len(say))-1]
    def lin(a,b): q=len(' '.join(tx[a:b])); return 1e6 if q>18 and b-a>1 else (q-14)**2*.25+(30 if q<6 else 0)+sum(40 for k in range(a+1,b) if tx[k-1][-1] in ',;')
    @lru_cache(None)
    def mel(a):
        if a==n_u: return 0,()
        o=[]
        for b in range(a+1,min(n_u,a+6)+1):
            c=lin(a,b); 
            if c<1e6: r=mel(b); o.append((c+55-(25 if b==n_u or pont(b) else 0)+r[0],((a,b),)+r[1]))
            for d in range(b+1,min(n_u,b+6)+1):
                c2=c+lin(b,d)
                if c2<1e6: r=mel(d); o.append((c2+30-(25 if d==n_u or pont(d) else 0)+r[0],((a,b,d),)+r[1]))
        return min(o)
    cards=[[U[q[i]:q[i+1]] for i in range(len(q)-1)] for q in mel(0)[1]]
    for n_,g in enumerate(cards): C.append(dict(linhas=g,_f=f['ate']))
for i,c in enumerate(C): nx=C[i+1]['linhas'][0][0]['t'] if i+1<len(C) else dur+1; c['fim']=round(min(nx-.06,c.pop('_f')+.30) if c is not C[-1] and C[i+1].get('_f')!=c['_f'] else nx-.06,3); c.pop('_f',None)
json.dump(C,open(H+'/legenda.json','w'),ensure_ascii=False,indent=0)
nw=sum(len(l['say'].split()) for l in L); print(f"\nCHOSEN take {sd}: {dur:.1f} s, {nw} words, {nw/(dur-.6)*60:.0f} words a minute (Zack 161-190)"); print('sentence melody (start, end, range in semitones; Zack +4, -4, 20):')
for f,z in zip(fr,m['frases']): print(f"{f['id']:>3} {f['de']:6.2f}-{f['ate']:6.2f} {z}  "+' '.join(f'{w}@{t}' for w,t in f['w']))
E=regras.voz(json.load(open(H+'/som/tempo.json')),L); print('VOICE OK' if not E else 'PROBLEMS:\n- '+'\n- '.join(E)); sys.exit(bool(E))
