"""voz.py PROJECT [LINE_ID ...] : speaks falas.json line by line (cached; name an id to redo it). Needs ELEVEN_API_KEY in the environment.
falas.json = [{"id","say", "tts" (optional spelling for the voice, SAME number of words), "who" (a key of CAST), "vel" (speed), "pausa" (gap after, s), "max" (longest inner pause, s)}]
New films (rules of 2026-12-25, tools/regras.py): the text is checked first; calmer voice at a natural speed; a line whose last word does not come down is spoken again (up to 3 takes, only while the month's ElevenLabs credits allow it) and the best take is kept.
HINDI: `say` = the caption in Roman Urdu, `tts` = the same sentence in Devanagari, word for word (same number of words). Same narrator voice as Curiboo. No --kokoro here."""
import json,os,sys,re,urllib.request,urllib.error,base64,subprocess,soundfile as sf
CAST=dict(narr='PGnJCOJM679NpBwi71JI',boss='pqHfZKP75CvOlQylNhV4',miner='TX3LPaxmHKxFdv7VOQHJ',kid='FGY2WhTYpPnrIDTdsKH5')   # narr = Aarush, chosen by Aizaz
A=[a for a in sys.argv[1:] if not a.startswith('--')]; H=os.path.abspath(A[0]); so=A[1:]; livre='--kokoro' in sys.argv; L=json.load(open(H+'/falas.json')); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import regras as RG; NV=RG.novo(H)
if livre: sys.exit('Doodlix is Hindi: there is no free Hindi voice that is good enough. Stop and tell Aizaz that ElevenLabs refused.')
D=H+'/_voz'; os.makedirs(D,exist_ok=True)
for l in L: assert len(l.get('tts',l['say']).split())==len(l['say'].split()),('tts and say need the same number of words',l['id'])
if NV:
    P=RG.texto(H)
    if P: sys.exit('The script breaks the rules, no voice was made:\n- '+'\n- '.join(P))
# Aizaz, 2027-01-01: the narrator must sound exactly like Aarush on ElevenLabs, as on Bimble. Engine eleven_v4 is clearly closer to his official sample than multilingual_v2
# (Hindi .87 against .79, English .71 against .60) and NEVER eleven_v3 (.53, another person). v4 ignores `speed` and talks at about 186 words a minute, so the take is quickened
# afterwards without changing the pitch: RITMO 1.16 = the same 205-245 words a minute as before. Counts from 2 Jan 2027. If v4 is ever refused (not 401/402), the old engine speaks.
import datetime; V4=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5))).date()>=datetime.date(2027,1,2) or os.environ.get('V4')=='1'; RITMO=1.16
def acelera(d,k):
    open(D+'/r.mp3','wb').write(base64.b64decode(d['audio_base64'])); subprocess.run(['ffmpeg','-v','error','-y','-i',D+'/r.mp3','-af',f'atempo={k:.4f}','-b:a','192k',D+'/r2.mp3'],check=True); a=d['alignment']
    for q in ('character_start_times_seconds','character_end_times_seconds'): a[q]=[t/k for t in a[q]]
    return dict(audio_base64=base64.b64encode(open(D+'/r2.mp3','rb').read()).decode(),alignment=a)
def eleven(i,l,seed=None):
    global V4
    w=l.get('who') or 'narr'; c=NV and w=='narr'; b=dict(text=l.get('tts',l['say']),model_id='eleven_multilingual_v2',voice_settings=dict(stability=.55 if c else .42,similarity_boost=.8,style=.15 if c else .3,speed=l.get('vel',(RG.VEL if NV else 1.12) if w=='narr' else (1. if NV else 1.05)),use_speaker_boost=True))
    if seed: b['seed']=seed
    if w=='narr':
        P=[x for x in L[:i] if not x.get('who')][-1:]; N=[x for x in L[i+1:] if not x.get('who')][:1]
        if P: b['previous_text']=P[0].get('tts',P[0]['say'])
        if N and not NV: b['next_text']=N[0].get('tts',N[0]['say'])
    pede=lambda c:json.load(urllib.request.urlopen(urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{CAST.get(w,w)}/with-timestamps?output_format=mp3_44100_128",data=json.dumps(c).encode(),headers={'xi-api-key':os.environ['ELEVEN_API_KEY'],'Content-Type':'application/json'}),timeout=120))
    if w=='narr' and V4:
        try: return acelera(pede({**b,'model_id':'eleven_v4','voice_settings':dict(stability=.5,similarity_boost=.8,use_speaker_boost=True)}),RITMO*b['voice_settings']['speed']/RG.VEL)
        except urllib.error.HTTPError as e:
            if e.code in (401,402): raise
            print('eleven_v4 refused:',e.code,e.read()[:160],'-> the old engine speaks'); V4=False
    return pede(b)
def queda(d):
    """how far the last word ends below the rest of the sentence, in semitones (negative = it comes down)"""
    import numpy as np,parselmouth
    open(D+'/q.mp3','wb').write(base64.b64decode(d['audio_base64'])); subprocess.run(['ffmpeg','-v','error','-y','-i',D+'/q.mp3','-ar','44100','-ac','1',D+'/q.wav'],check=True); x,sr=sf.read(D+'/q.wav'); a=d['alignment']; t=''.join(a['characters']).rstrip(); k=t.rstrip('.?!…').rfind(' ')+1; s=a['character_start_times_seconds'][k]
    p=parselmouth.Sound(x,sr).to_pitch_cc(time_step=.01,pitch_floor=65,pitch_ceiling=330,voicing_threshold=.5,octave_jump_cost=.9,octave_cost=.03); T=p.xs(); F=p.selected_array['frequency']; n=sr//100; e=20*np.log10(np.sqrt(np.mean(x[:len(x)//n*n].reshape(-1,n)**2,1))+1e-9); ok=(F>0)&(np.interp(T,np.arange(len(e))/100,e)>np.percentile(e,90)-22); b=F[ok&(T<s)]; q=F[ok&(T>=s)]; q=q[len(q)//2:]
    return float(12*np.log2(np.median(q)/np.median(b))) if len(q)>3 and len(b)>10 else None
def folga():
    """credits that may go into second and third takes, so that the daily videos of this month never run dry"""
    c=sum(len(l.get('tts',l['say'])) for l in L)
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request('https://api.elevenlabs.io/v1/user/subscription',headers={'xi-api-key':os.environ['ELEVEN_API_KEY']}),timeout=30)); import time; dias=max(0,(r['next_character_count_reset_unix']-time.time())/86400); livre=r['character_limit']-r['character_count']-c-dias*2800; print('ElevenLabs credits left: %d, %.0f days to the reset'%(r['character_limit']-r['character_count'],dias)); return max(0,min(1.4*c,livre))
    except Exception as e: print('credits not readable:',str(e)[:80]); return .7*c
def primeira(i,l):
    d=eleven(i,l,11); d['_f']=None if l.get('who') or l['say'].rstrip().endswith('?') else queda(d); d['_n']=1; return d
def repete():
    """second and third takes, the worst sentence ends first, until all come down or the spare credits are used"""
    F=folga(); J={l['id']:json.load(open(f"{D}/{l['id']}.json")) for l in L}
    while True:
        Q=[(J[l['id']]['_f'],i,l) for i,l in enumerate(L) if J[l['id']].get('_f') is not None and J[l['id']]['_f']>-1 and J[l['id']].get('_n',1)<3 and len(l.get('tts',l['say']))<=F]
        if not Q: break
        _,i,l=max(Q,key=lambda z:z[0]); d=J[l['id']]; k=d.get('_n',1); F-=len(l.get('tts',l['say'])); o=eleven(i,l,11*(k+1)); o['_f']=queda(o)
        if o['_f'] is not None and o['_f']<d['_f']: o['_t']=d['_t']; d=J[l['id']]=o
        d['_n']=k+1; json.dump(d,open(f"{D}/{l['id']}.json",'w'))
def kokoro(l):
    from kokoro_onnx import Kokoro; from scipy.signal import resample_poly; from faster_whisper import WhisperModel; C=os.path.expanduser('~/rt/kokoro'); os.makedirs(C,exist_ok=True)
    for f in ('kokoro-v1.0.onnx','voices-v1.0.bin'):
        if not os.path.exists(f'{C}/{f}'): subprocess.run(['curl','-sSL','-o',f'{C}/{f}',f'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/{f}'],check=True)
    t=l.get('tts',l['say']); a,sr=Kokoro(f'{C}/kokoro-v1.0.onnx',f'{C}/voices-v1.0.bin').create(t,voice={'boss':'am_fenrir','miner':'am_puck'}.get(l.get('who'),'am_michael'),speed=1.0 if NV else 1.18,lang='en-us'); sf.write(D+'/t.wav',a,sr); subprocess.run(['ffmpeg','-v','error','-y','-i',D+'/t.wav','-b:a','128k',D+'/t.mp3'],check=True)
    sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'../engine/motor')]; import legendas as LG; s,_=WhisperModel('small.en',compute_type='int8').transcribe(resample_poly(a,2,3).astype('float32'),word_timestamps=True); W=[[w.start,w.end,w.word.strip()] for z in s for w in z.words]; P=LG.alinha(t,W,0.,len(a)/sr); ch=[];st=[];en=[]
    for k,(w,x) in enumerate(P):
        f=P[k+1][1] if k+1<len(P) else len(a)/sr
        for c in w+(' ' if k+1<len(P) else ''): ch.append(c); st.append(x); en.append(f)
    return dict(audio_base64=base64.b64encode(open(D+'/t.mp3','rb').read()).decode(),alignment=dict(characters=ch,character_start_times_seconds=st,character_end_times_seconds=en))
tot=0
for i,l in enumerate(L):
    f=f"{D}/{l['id']}.json"
    if not os.path.exists(f) or l['id'] in so or json.load(open(f)).get('_t')!=l.get('tts',l['say']):
        try: d=kokoro(l) if livre else primeira(i,l) if NV else eleven(i,l)
        except urllib.error.HTTPError as e: sys.exit(f"ElevenLabs refused: {e.code} {e.read()[:300]!r}")
        d['_t']=l.get('tts',l['say']); json.dump(d,open(f,'w'))
if NV and not livre: repete()
for l in L:
    f=f"{D}/{l['id']}.json"; d=json.load(open(f)); open(D+'/t.mp3','wb').write(base64.b64decode(d['audio_base64'])); subprocess.run(['ffmpeg','-v','error','-y','-i',D+'/t.mp3','-ar','48000','-ac','1',f"{D}/{l['id']}.wav"],check=True); x,sr=sf.read(f"{D}/{l['id']}.wav"); tot+=len(x)/sr; print(l['id'],'%.2fs'%(len(x)/sr))
print('raw %.1fs, %d characters'%(tot,sum(len(l.get('tts',l['say'])) for l in L)))
