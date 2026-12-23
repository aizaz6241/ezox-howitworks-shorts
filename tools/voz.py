"""voz.py PROJECT [LINE_ID ...] : speaks falas.json line by line (cached; name an id to redo it). Needs ELEVEN_API_KEY in the environment.
falas.json = [{"id","say", "tts" (optional spelling for the voice, SAME number of words), "who" (a key of CAST), "vel" (speed), "pausa" (gap after, s), "max" (longest inner pause, s)}]
--kokoro : free voice when ElevenLabs refuses (401/402)."""
import json,os,sys,re,urllib.request,urllib.error,base64,subprocess,soundfile as sf
CAST=dict(narr='PGnJCOJM679NpBwi71JI',boss='pqHfZKP75CvOlQylNhV4',miner='TX3LPaxmHKxFdv7VOQHJ',kid='FGY2WhTYpPnrIDTdsKH5')   # narr = Aarush, chosen by Aizaz
A=[a for a in sys.argv[1:] if not a.startswith('--')]; H=os.path.abspath(A[0]); so=A[1:]; livre='--kokoro' in sys.argv; L=json.load(open(H+'/falas.json')); D=H+'/_voz'; os.makedirs(D,exist_ok=True)
for l in L: assert len(l.get('tts',l['say']).split())==len(l['say'].split()),('tts and say need the same number of words',l['id'])
def eleven(i,l):
    w=l.get('who') or 'narr'; b=dict(text=l.get('tts',l['say']),model_id='eleven_multilingual_v2',voice_settings=dict(stability=.42,similarity_boost=.8,style=.3,speed=l.get('vel',1.12 if w=='narr' else 1.05),use_speaker_boost=True))
    if w=='narr':
        P=[x for x in L[:i] if not x.get('who')][-1:]; N=[x for x in L[i+1:] if not x.get('who')][:1]
        if P: b['previous_text']=P[0].get('tts',P[0]['say'])
        if N: b['next_text']=N[0].get('tts',N[0]['say'])
    r=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{CAST.get(w,w)}/with-timestamps?output_format=mp3_44100_128",data=json.dumps(b).encode(),headers={'xi-api-key':os.environ['ELEVEN_API_KEY'],'Content-Type':'application/json'}); return json.load(urllib.request.urlopen(r,timeout=120))
def kokoro(l):
    from kokoro_onnx import Kokoro; from scipy.signal import resample_poly; from faster_whisper import WhisperModel; C=os.path.expanduser('~/rt/kokoro'); os.makedirs(C,exist_ok=True)
    for f in ('kokoro-v1.0.onnx','voices-v1.0.bin'):
        if not os.path.exists(f'{C}/{f}'): subprocess.run(['curl','-sSL','-o',f'{C}/{f}',f'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/{f}'],check=True)
    t=l.get('tts',l['say']); a,sr=Kokoro(f'{C}/kokoro-v1.0.onnx',f'{C}/voices-v1.0.bin').create(t,voice={'boss':'am_fenrir','miner':'am_puck'}.get(l.get('who'),'am_michael'),speed=1.18,lang='en-us'); sf.write(D+'/t.wav',a,sr); subprocess.run(['ffmpeg','-v','error','-y','-i',D+'/t.wav','-b:a','128k',D+'/t.mp3'],check=True)
    sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'../engine/motor')]; import legendas as LG; s,_=WhisperModel('small.en',compute_type='int8').transcribe(resample_poly(a,2,3).astype('float32'),word_timestamps=True); W=[[w.start,w.end,w.word.strip()] for z in s for w in z.words]; P=LG.alinha(t,W,0.,len(a)/sr); ch=[];st=[];en=[]
    for k,(w,x) in enumerate(P):
        f=P[k+1][1] if k+1<len(P) else len(a)/sr
        for c in w+(' ' if k+1<len(P) else ''): ch.append(c); st.append(x); en.append(f)
    return dict(audio_base64=base64.b64encode(open(D+'/t.mp3','rb').read()).decode(),alignment=dict(characters=ch,character_start_times_seconds=st,character_end_times_seconds=en))
tot=0
for i,l in enumerate(L):
    f=f"{D}/{l['id']}.json"
    if not os.path.exists(f) or l['id'] in so or json.load(open(f)).get('_t')!=l.get('tts',l['say']):
        try: d=kokoro(l) if livre else eleven(i,l)
        except urllib.error.HTTPError as e: sys.exit(f"ElevenLabs refused: {e.code} {e.read()[:300]!r}")
        d['_t']=l.get('tts',l['say']); json.dump(d,open(f,'w'))
    d=json.load(open(f)); open(D+'/t.mp3','wb').write(base64.b64decode(d['audio_base64'])); subprocess.run(['ffmpeg','-v','error','-y','-i',D+'/t.mp3','-ar','48000','-ac','1',f"{D}/{l['id']}.wav"],check=True); x,sr=sf.read(f"{D}/{l['id']}.wav"); tot+=len(x)/sr; print(l['id'],'%.2fs'%(len(x)/sr))
print('raw %.1fs, %d characters'%(tot,sum(len(l.get('tts',l['say'])) for l in L)))
