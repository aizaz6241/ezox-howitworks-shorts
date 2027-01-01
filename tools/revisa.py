"""revisa.py FILM : automatic final review. REVIEW OK or the problems; writes _final/folha.jpg (a picture every half second) to LOOK at"""
import sys,os,json,subprocess,re,numpy as np,cv2,soundfile as sf
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); f=sys.argv[1]; H=f'{R}/filmes/{f}'; V=H+'/_final/short.mp4'; E=[]; sys.path.insert(0,R+'/tools'); import regras
J=json.load(open(H+'/som/tempo.json')); L=json.load(open(H+'/falas.json')); E+=regras.texto(L)+regras.voz(J,L); c=cv2.VideoCapture(V); w,h=int(c.get(3)),int(c.get(4)); F=[]; esc=par=claro=0; mov=[]; ant=None
while True:
    ok,a=c.read()
    if not ok: break
    m=cv2.resize(a,(216,384),interpolation=cv2.INTER_AREA); esc+=m.mean()<9; claro+=m.mean()>235; d=99 if ant is None else float(np.abs(m.astype(int)-ant).mean()); par=par+1 if d<.08 else 0; mov.append(d); ant=m; F.append(m)
    if par==20: E.append(f'picture frozen near {len(F)/30:.1f} s')
n=round(J['dur']*30)
if (w,h)!=(1080,1920): E.append(f'size {w}x{h}')
if abs(len(F)-n)>1: E.append(f'{len(F)} frames, want {n}')
if esc>3: E.append(f'{esc} nearly black frames')
if claro>6: E.append(f'{claro} nearly white frames')
if os.path.getsize(V)>95e6: E.append('file over 95 MB')
subprocess.run(['ffmpeg','-v','error','-y','-i',V,'-ar','48000',H+'/_final/a.wav'],check=True); x,sr=sf.read(H+'/_final/a.wav'); r=subprocess.run(['ffmpeg','-hide_banner','-i',V,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; lu=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]); pk=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
if abs(lu+14)>1.5: E.append(f'loudness {lu} LUFS')
if pk>-.5: E.append(f'peak {pk} dB')
try:
    from faster_whisper import WhisperModel; from scipy.signal import resample_poly
    M=WhisperModel('small',compute_type='int8'); ouve=lambda z:' '.join(k.text for k in M.transcribe(resample_poly(z,1,3).astype('float32'),language='hi',beam_size=5,condition_on_previous_text=False)[0]); v,_=sf.read(H+'/som/voz.wav'); limpa,mix=ouve(v),ouve(x.mean(1)); N=lambda t:re.sub(r'[^\u0900-\u097f ]','',t).split(); B=set(N(mix)); A=N(limpa); from difflib import get_close_matches as G; falta=[k for k in A if len(k)>2 and not G(k,B,1,.6)]
    print('heard, voice alone:',limpa); print('heard, film:',mix); print('lost under the sound:',falta)
    if len(falta)>max(8,len(A)*.2): E.append('voice hard to understand over the sound')
except Exception as e: print('listening test skipped:',str(e)[:160])
q=[F[i] for i in range(0,len(F),15)]; q+=[np.zeros_like(F[0])]*(-len(q)%14)
for i,im in enumerate(q):
    if i*15<len(F): cv2.putText(im,f'{i/2:.1f}',(4,378),0,.45,(0,255,255),1)
cv2.imwrite(H+'/_final/folha.jpg',np.vstack([np.hstack([cv2.resize(z,(140,249)) for z in q[i:i+14]]) for i in range(0,len(q),14)]),[1,90]); print(f"{len(F)/30:.1f} s, {lu} LUFS, peak {pk} dB, {os.path.getsize(V)/1e6:.0f} MB"); print('REVIEW OK' if not E else 'PROBLEMS: '+' | '.join(E)); sys.exit(bool(E))
