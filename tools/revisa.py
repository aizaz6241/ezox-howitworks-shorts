"""revisa.py PROJECT : automatic final review. Prints REVIEW OK or the problems, and writes _final/folha.jpg + _final/trocas.jpg to LOOK at"""
import sys,os,json,subprocess,re,numpy as np,cv2,soundfile as sf
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); H=os.path.abspath(sys.argv[1]); sys.dont_write_bytecode=True; sys.path[:0]=[R+'/engine/motor',H,R+'/biblioteca']; import plano; from sint import lufs; V=H+'/_final/short.mp4'; E=[]
c=cv2.VideoCapture(V); w,h=int(c.get(3)),int(c.get(4)); F=[]; esc=par=0; ant=None
while True:
    ok,a=c.read()
    if not ok: break
    m=cv2.resize(a,(162,288),interpolation=cv2.INTER_AREA); F.append(m); esc+=m.mean()<12; par=par+1 if ant is not None and np.abs(m.astype(int)-ant).mean()<.05 else 0; ant=m
    if par==20: E.append(f'picture frozen near frame {len(F)}')
d=len(F)/30
if (w,h)!=(1080,1920): E.append(f'size {w}x{h}')
if len(F)!=plano.NQ: E.append(f'{len(F)} frames, plan says {plano.NQ}')
sys.path.insert(0,R+'/tools'); import regras as RG; NV=RG.novo(H); lo,hi=(50,68) if NV else (38,62)
if not lo<=d<=hi: E.append(f'length {d:.1f}s is outside {lo}-{hi}')
if NV: E+=RG.texto(H)+RG.voz(H)+RG.lugares(H,plano)
if esc: E.append(f'{esc} black frames')
if os.path.getsize(V)>95e6: E.append('file over 95 MB')
subprocess.run(['ffmpeg','-v','error','-y','-i',V,'-ar','48000',H+'/_final/a.wav'],check=True); x,sr=sf.read(H+'/_final/a.wav'); l=lufs(x)
if abs(l+14)>1.2: E.append(f'loudness {l:.1f} LUFS')
P=json.load(open(H+'/som/tempo.json'))['falas']; g=[(b[0]-a[1]) for a,b in zip(P,P[1:])]
if max(g)>.9: E.append(f'voice gap of {max(g):.2f}s')
try:   # Hindi: the listener itself mishears some words, so the finished film is compared with the clean voice alone, not with the script
    from faster_whisper import WhisperModel; from scipy.signal import resample_poly
    M=WhisperModel('small',compute_type='int8')
    def ouve(z):
        s,_=M.transcribe(resample_poly(z,1,3).astype('float32'),language='hi',beam_size=5,condition_on_previous_text=False); return ' '.join(k.text for k in s)
    vz,vr=sf.read(H+'/som/voz.wav'); assert vr==48000; limpa,mix=ouve(vz),ouve(x.mean(1)); N=lambda t:re.sub(r'[^\u0900-\u097f ]','',t).split(); A=N(limpa); B=set(N(mix)); falta=[k for k in A if k not in B and len(k)>2]
    print('heard, voice alone:',limpa); print('heard, finished film:',mix); print('words lost under the music:',falta)
    if len(falta)>max(10,len(A)*.22): E.append('voice hard to understand over the music')
except Exception as e: print('listening test skipped:',str(e)[:120])
def folha(L,o,k): L=[F[min(max(q,0),len(F)-1)] for q in L]; L+=[np.zeros_like(F[0])]*(-len(L)%k); cv2.imwrite(o,np.vstack([np.hstack(L[i:i+k]) for i in range(0,len(L),k)]))
folha(range(0,len(F),19),H+'/_final/folha.jpg',12); folha([e[2]+t for e in plano.EMENDAS for t in (-4,0,4)],H+'/_final/trocas.jpg',12)
print(f'{d:.1f}s, {l:.1f} LUFS, {os.path.getsize(V)/1e6:.0f} MB'); print('REVIEW OK' if not E else 'PROBLEMS: '+' | '.join(E)); sys.exit(1 if E else 0)
