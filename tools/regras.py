"""regras.py : the rules of 2026-12-25 (Aizaz: "our narrator is too fast, the story does not settle"), measured on 8 viral Shorts against 12 of ours.
regras.py texto PROJECT : checks falas.json BEFORE the voice is paid for.   regras.py voz PROJECT : checks speed, breaths, first 10 s, length AFTER narra.py.
regras.py fim          : which ending the next video gets (clean or loop), so that both get the same number of videos.
HINDI (branch doodlix): measured 2026-12-27 with the same narrator at the same speed: 217 words a minute inside a sentence, 3 words a second with the breaths. Hindi needs about 20 % more words than English for the same thought, so the story must be told more simply: 16-22 sentences, 155-205 words.
All of them print RULES OK or the problems (exit code 1). Films started before the rules (ANTIGOS) keep their old settings and are not checked."""
import json,os,re,sys
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
ANTIGOS=set('lago nessie carro aviao nariz pato moeda elevador tunel galinha coelho lixeira bode hotel dedo'.split())
VEL=.93; PAUSA=.22; GRANDE=.38; MAX=.22; PISO=15.            # narrator speed; pause after a sentence; after a big moment; longest pause inside a sentence; voice above music and effects (dB)
def novo(H): return os.path.basename(os.path.abspath(H).rstrip('/')) not in ANTIGOS
def falas(H): return json.load(open(H+'/falas.json'))
def fim(L): return 'loop' if L[-1]['say'].rstrip().endswith(('...','…')) else 'clean'
def texto(H):
    L=falas(H); P=[]; W=[len(l['say'].split()) for l in L]; n=len(L); m=sum(W)/n; c=100*sum(w<=4 for w in W)/n
    for l,w in zip(L,W):
        if re.search(r'[.!?…।]["”]?\s+\S',l['say'].strip()): P.append(f"line {l['id']} holds more than one sentence: one sentence = one line")
        if w>22: P.append(f"line {l['id']} has {w} words: 22 at most")
        if not re.search(r'[.!?…]["”]?$',l['say'].strip()): P.append(f"line {l['id']} does not end with . ! ? or ...")
    if not 16<=n<=22: P.append(f'{n} sentences: 16 to 22 (join the fragments with because, so, but, until, and)')
    if not 155<=sum(W)<=205: P.append(f'{sum(W)} words: 155 to 205')
    if not 8.5<=m<=12.5: P.append(f'{m:.1f} words a sentence on average: 8.5 to 12.5')
    if c>25: P.append(f'{c:.0f}% of the sentences have 4 words or fewer: 25% at most')
    if not 8<=W[0]<=18: P.append(f'line 1 has {W[0]} words: 8 to 18, with WHO, WHAT and the PROBLEM inside it')
    for l in L:
        if re.search(r'[^\x00-\x7f…“”’]',l['say']): P.append(f"line {l['id']}: `say` is the caption, Roman Urdu in plain Latin letters only")
        if not re.search(r'[\u0900-\u097f]',l.get('tts','')) or re.search(r'[A-Za-z0-9]',l.get('tts','')): P.append(f"line {l['id']}: `tts` must be the same sentence in Devanagari (no Latin letters, numbers written as words)")
    print(f'{n} sentences, {sum(W)} words, {m:.1f} words a sentence, {c:.0f}% very short, ending: {fim(L)}'); return P
def voz(H):
    P=[]; v=json.load(open(H+'/som/voz_medida.json')); print('speed inside sentences {speed:.0f} words/min | breath {gap:.2f}s | sentences in the first 10 s: {first10} | length {dur:.1f}s | sentence ends that fall {fall:.0f}%'.format(**v))
    if not 205<=v['speed']<=245: P.append(f"speed {v['speed']:.0f}: 205 to 245 words a minute (change `vel`, .90 to 1.0)")
    if not .28<=v['gap']<=.50: P.append(f"breath after a sentence {v['gap']:.2f}s on average: .28 to .50 (change `pausa`)")
    if v['first10']>4: P.append(f"{v['first10']} sentences start in the first 10 s: 4 at most (longer opening sentences)")
    if not 50<=v['dur']<=68: P.append(f"length {v['dur']:.1f}s: 50 to 68")
    if v['fall']<45: print(f"note: only {v['fall']:.0f}% of the sentences end low. Put a full stop feeling into the words: end a sentence on a plain noun, not on a shouted word. Not a reason to stop.")
    return P
def lugares(H,plano):
    D=getattr(plano,'LUGARES',None)
    if not D: return ['plano.py has no LUGARES = {scene: place name}']
    n=len(set(D.values())); print('places:',n,sorted(set(D.values()))); f=[c for c in plano.CLIPES if c not in D]
    return ([f'scenes without a place in LUGARES: {f}'] if f else [])+([f'{n} different places: 6 at most (stay in one world)'] if n>6 else [])
def proximo():
    L=json.load(open(R+'/log.json')); L=L if isinstance(L,list) else L['videos']; c=sum(x.get('ending')=='clean' for x in L); l=sum(x.get('ending')=='loop' for x in L); return ('clean' if c<=l else 'loop'),c,l
if __name__=='__main__':
    a=sys.argv[1]
    if a=='fim': f,c,l=proximo(); print(f'ENDING FOR THIS VIDEO: {f}   (so far {c} clean, {l} loop)'); sys.exit(0)
    H=os.path.abspath(sys.argv[2])
    if not novo(H): print('film from before the rules: not checked'); sys.exit(0)
    P=dict(texto=texto,voz=voz)[a](H); print('RULES OK' if not P else 'PROBLEMS:\n- '+'\n- '.join(P)); sys.exit(1 if P else 0)
