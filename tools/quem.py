"""quem.py : is this really Aarush? Compares a voice with the fingerprint of the official ElevenLabs sample of PGnJCOJM679NpBwi71JI (tools/aarush.json).
Measured 2027-01-01: eleven_v4 .88-.89, multilingual_v2 .80, eleven_v3 .53 = ANOTHER PERSON (v3 is not in the voice's high_quality_base_model_ids). Below LIM the film must not be made."""
import os,json,subprocess,sys,numpy as np
LIM=.80; A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'aarush.json'); M=os.path.expanduser('~/rt/wespeaker_en_voxceleb_resnet34_LM.onnx'); U='https://github.com/k2-fsa/sherpa-onnx/releases/download/speaker-recongition-models/wespeaker_en_voxceleb_resnet34_LM.onnx'; _X=None
def marca(x,sr):
    global _X
    import sherpa_onnx as S
    if not os.path.exists(M): os.makedirs(os.path.dirname(M),exist_ok=True); subprocess.run(['curl','-fsSL','--retry','3','-o',M+'.t',U],check=True); os.replace(M+'.t',M)
    _X=_X or S.SpeakerEmbeddingExtractor(S.SpeakerEmbeddingExtractorConfig(model=M,num_threads=2)); from scipy.signal import resample_poly; from math import gcd; g=gcd(sr,16000); y=resample_poly(x if x.ndim==1 else x.mean(1),16000//g,sr//g).astype('float32') if sr!=16000 else x.astype('float32')
    s=_X.create_stream(); s.accept_waveform(16000,y); s.input_finished(); v=np.array(_X.compute(s)); return v/np.linalg.norm(v)
def aarush(x,sr): return float(marca(x,sr)@np.array(json.load(open(A))['v']))
if __name__=='__main__':
    import soundfile as sf; x,sr=sf.read(sys.argv[1])
    if '--grava' in sys.argv: json.dump(dict(voice='PGnJCOJM679NpBwi71JI',v=[round(float(k),6) for k in marca(x,sr)]),open(A,'w'))
    s=aarush(x,sr); print(f'likeness to Aarush {s:.2f}','SAME VOICE' if s>=LIM else 'ANOTHER PERSON'); sys.exit(s<LIM)
