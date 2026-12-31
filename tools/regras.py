"""regras.py : the rules of 2026-12-25 (Aizaz: "our narrator is too fast, the story does not settle"), measured on 8 viral Shorts against 12 of ours.
regras.py texto PROJECT : checks falas.json BEFORE the voice is paid for.   regras.py voz PROJECT : checks speed, breaths, first 10 s, length AFTER narra.py.
regras.py fim          : which ending the next video gets (clean or loop), so that both get the same number of videos.
HINDI (branch doodlix): measured 2026-12-27 with the same narrator at the same speed: 217 words a minute inside a sentence, 3 words a second with the breaths. Hindi needs about 20 % more words than English for the same thought, so the story must be told more simply: 16-22 sentences, 155-205 words.
Since 2026-12-29 `texto` also checks historia.json, the story engine of RUNBOOK section 2.
regras.py campo        : which field (jail, space, plane, war, everyday) the next video plays in.
All of them print RULES OK or the problems (exit code 1). Films started before the rules (ANTIGOS) keep their old settings and are not checked."""
import json,os,re,sys
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
ANTIGOS=set('lago nessie carro aviao nariz pato moeda elevador tunel galinha coelho lixeira bode hotel dedo'.split())
VEL=.93; PAUSA=.22; GRANDE=.38; MAX=.22; PISO=15.            # narrator speed; pause after a sentence; after a big moment; longest pause inside a sentence; voice above music and effects (dB)
def novo(H): return os.path.basename(os.path.abspath(H).rstrip('/')) not in ANTIGOS
def falas(H): return json.load(open(H+'/falas.json'))
def fim(L): return 'loop' if L[-1]['say'].rstrip().endswith(('...','…')) else 'clean'
PROIBIDO=r"\b(aap ne|tum ne|kya) kabhi\b|kabhi socha|zara socho|kya aap jaante|kya aap ko pata"
SEM_HISTORIA=set('aviao bode caneta carro cinzeiro coelho dedo elevador escada galinha hotel lago livro lixeira moeda nariz nessie pato rampa tampa torre tunel vaca dx_chai dx_cylinder dx_kheer'.split())   # films made before the story engine of 2026-12-29: no historia.json needed
FORMAS='on_purpose clever_plan trick_falls chain you_are_there lucky_fear mystery guilty_secret'.split(); PERDA='life job money freedom home family'.split()
CAMPOS={'doodlix':['plane','jail','space','war']}; SEM_CAMPO=SEM_HISTORIA|set('areia acucar dx_khirki dx_chhalla'.split())
def campo():
    """whose turn: two of three films in Aizaz's fields, the third everyday (2027-01-01); inside his fields the one that waited longest, war at most one in twelve here (weak in Hindi)."""
    L=json.load(open(R+'/log.json')); L=L if isinstance(L,list) else L['videos']; F=[x.get('field') for x in L if x.get('field')]
    if len(F)>=2 and 'everyday' not in F[-2:]: return 'everyday',F
    O=list(CAMPOS.values())[0]; esp=lambda c: F[::-1].index(c) if c in F else 999
    C=[c for c in O if not (c=='war' and (len(F)<8 or 'war' in F[-11:]))]
    return max(C,key=lambda c:(esp(c),-O.index(c))),F
def historia(H,L):
    """The story engine (RUNBOOK section 2, 2026-12-29): checks projetos/<slug>/historia.json against falas.json. It only counts; a good story still needs the ten hooks and the bored-stranger reading."""
    if os.path.basename(os.path.abspath(H).rstrip('/')) in SEM_HISTORIA: return []
    if not os.path.exists(H+'/historia.json'): return ['historia.json is missing: write the story plan first (model: exemplo_historia.json)']
    try: S=json.load(open(H+'/historia.json',encoding='utf-8'))
    except ValueError as e: return [f'historia.json cannot be read: {e}']
    P=[]; I=[l['id'] for l in L]; n=len(I); W=[len(l['say'].split()) for l in L]; G=S.get('lines',{}); f=S.get('shape'); cad=f=='chain'
    if f not in FORMAS: P.append(f'shape {f!r}: one of '+', '.join(FORMAS))
    for k in ['strange_act','big_question','new_thing_learned']+([] if cad else ['doubter','stake','object']):
        if len(str(S.get(k,'')).split())<3: P.append(f'historia.json: `{k}` is empty or too short')
    if not cad and S.get('stake_kind') not in PERDA: P.append('stake_kind: one of '+', '.join(PERDA)+' (a blanket or a TV is not enough)')
    if os.path.basename(os.path.abspath(H).rstrip('/')) not in SEM_CAMPO and S.get('field') not in ('jail','space','plane','war','everyday'): P.append('historia.json: `field` must be jail, space, plane, war or everyday (tools/regras.py campo says which one)')
    h=[x for x in S.get('hooks',[]) if str(x).strip()]
    if len(set(h))<10: P.append(f'{len(set(h))} different first lines in `hooks`: write 10')
    if L[0]['say'] not in h: P.append('line 1 is not one of the `hooks`')
    Q=S.get('questions',{}); m=[i for i in I[:-2] if len(str(Q.get(i,'')).split())<2]
    if m: P.append(f'no viewer question under line(s) {m}: a line that leaves no question is cut or rewritten')
    ok=lambda k: G.get(k) in I
    for k in (['steps'] if cad else ['doubt','stake','plant','proof','reason','payoff']):
        if k in('steps','reason'):
            if not G.get(k) or [x for x in G[k] if x not in I]: P.append(f'lines.{k}: list of line ids from falas.json')
        elif not ok(k): P.append(f'lines.{k}: id of the line in falas.json')
    if P: return P
    z=lambda k: I.index(G[k])/(n-1)
    if cad:
        if not 5<=len(G['steps'])<=8: P.append(f"{len(G['steps'])} problems in lines.steps: 5 to 8")
    else:
        if z('doubt')>.40: P.append('the doubter comes too late: first 40% of the lines')
        if z('stake')>.55: P.append('what he can lose comes too late: first half')
        if z('plant')>.50: P.append('the object is planted too late: first half')
        if z('payoff')<.70: P.append('the payoff comes too early: last 30% of the lines')
        R=sorted(I.index(x) for x in G['reason']); w=100*sum(W[i] for i in R)/sum(W); q=100*sum(W[:R[0]])/sum(W)
        if I.index(G['proof'])>=R[0]: P.append('the reason comes before the proof: first show who is right, then say why')
        if len(R)>3 or w>20: P.append(f'the reason has {len(R)} sentences and {w:.0f}% of the words: 3 sentences and 20% at most')
        if q<60: P.append(f'the reason starts at {q:.0f}% of the words: not before 60%')
        if R[-1]==n-1: P.append('the last line is an explanation: the story must move once more after the reason')
        print(f'story: {f}, reason {w:.0f}% of the words, starts at {q:.0f}%')
    for l in L:
        if re.search(PROIBIDO,l['say'],re.I): P.append(f"line {l['id']}: question or lecture that stops the story ({l['say'][:40]})")
    return P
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
    print(f'{n} sentences, {sum(W)} words, {m:.1f} words a sentence, {c:.0f}% very short, ending: {fim(L)}'); return P+historia(H,L)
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
    if a=='campo': c,F=campo(); print(f'FIELD FOR THIS VIDEO: {c}   (last ones: {F[-5:]})'); sys.exit(0)
    if a=='fim': f,c,l=proximo(); print(f'ENDING FOR THIS VIDEO: {f}   (so far {c} clean, {l} loop)'); sys.exit(0)
    H=os.path.abspath(sys.argv[2])
    if not novo(H): print('film from before the rules: not checked'); sys.exit(0)
    P=dict(texto=texto,voz=voz)[a](H); print('RULES OK' if not P else 'PROBLEMS:\n- '+'\n- '.join(P)); sys.exit(1 if P else 0)
