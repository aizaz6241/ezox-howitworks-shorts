"""regras.py FILM : checks the script (and the voice, when it exists) against what Zack D. Films does (ZACK.md). Fix the film, never this file."""
import json,sys,os,re
LIG='kyunki isliye lekin phir ab yani to jab aur par jaise magar tab warna agar lekin jabke yahan wahan itni itna usi isi'.split()
MORTO=['kya aap ne','kya tum ne kabhi','kya aapko pata','doston','dosto','aaj hum','is video','namaste','salam','subscribe','like karo','follow','comment karo','chaliye jaante','aaiye']
DURO='rectifier transformer voltage frequency electromagnetic induction circuit capacitor semiconductor thermodynamic combustion compression electrons isolation prakriya urja tapmaan vidyut upkaran'.split()
def texto(L):
    E=[]; S=[re.sub(r'[*]','',l['say']) for l in L]; n=[len(s.split()) for s in S]; tot=sum(n); low=[s.lower() for s in S]
    for l in L:
        if len(l['say'].split())!=len(l['tts'].split()): E.append(f"{l['id']}: say has {len(l['say'].split())} words, tts {len(l['tts'].split())} (join numbers with _)")
        if re.search('[A-Za-z0-9]',l['tts']): E.append(f"{l['id']}: Latin letters or digits in tts")
        if re.search('[\u0900-\u097f]',l['say']): E.append(f"{l['id']}: Devanagari in the caption")
    if not 8<=len(L)<=13: E.append(f'{len(L)} sentences, want 8-13')
    if not 100<=tot<=160: E.append(f'{tot} words, want 100-160 (32-52 s)')
    if not 8.5<=tot/len(L)<=16: E.append(f'{tot/len(L):.1f} words a sentence, want 8.5-16 (full sentences, not fragments)')
    if n[0]>17: E.append(f'hook has {n[0]} words, at most 17: it must be over in 5.5 s')
    if n[-1]>13: E.append('last sentence is longer than 13 words: it must hit and stop')
    if max(n)>24: E.append('a sentence has more than 24 words')
    if max(n)-min(n)<7: E.append('all sentences have the same length: mix long ones (16-22) with a short hit (4-8)')
    if not re.search(r'\b(tum|tumhar\w*|tumhe|aap|aapk\w*|apn\w*)\b',' '.join(low[:2])): E.append('nobody is talked to (tum / tumhare) in the first two sentences')
    k=sum(s.split()[0].strip(',.') in LIG for s in low[1:]); 
    if k<.5*(len(L)-1): E.append(f'only {k} of {len(L)-1} sentences are tied to the one before (Kyunki, Isliye, Lekin, Phir, Ab, Yani ...)')
    if not any(re.search(r'\b(lekin|magar|par)\b',s) for s in low[len(L)//2:]): E.append('no turn (Lekin / Magar) in the second half')
    if len(set(re.findall(r'\b\d[\d,.]*\b',' '.join(S))))+sum(w in ' '.join(low) for w in ('hazaar','crore','laakh','guna','millimeter'))<3: E.append('fewer than 3 exact numbers')
    for w in MORTO:
        if any(w in s for s in low): E.append(f'dead phrase: "{w}"')
    for w in DURO:
        if any(re.search(r'\b'+w,s) for s in low): E.append(f'hard word: "{w}" - say it as you would to a child')
    if sum(bool(l.get('tag')) for l in L)>5: E.append('more than 5 voice directions')
    if not 4<=sum(l['say'].count('*')//2 for l in L)<=14: E.append('mark 4-14 key words with *stars*')
    return E
def voz(T,L):
    m=T['medida']; E=[]
    if m.get('aarush',0)<.80: E.append(f"this is not Aarush (likeness {m.get('aarush',0):.2f}, want .80): wrong ElevenLabs model or voice")
    if not 32<=T['dur']<=56: E.append(f"{T['dur']:.1f} s long, want 32-56")
    if m['desce']<.55: E.append(f"only {m['desce']*100:.0f}% of the sentences come down at the end (Zack 85%)")
    if m['sobe']<.5: E.append(f"only {m['sobe']*100:.0f}% of the sentences start high (Zack 75%)")
    if m['faixa']<14: E.append(f"flat melody: range {m['faixa']:.0f} semitones (Zack 20)")
    if T['frases'][0]['ate']>6.3: E.append('the hook is over only after 6.3 s')
    return E
if __name__=='__main__':
    H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../filmes',sys.argv[1]); L=json.load(open(H+'/falas.json')); E=texto(L); t=H+'/som/tempo.json'
    if os.path.exists(t): E+=voz(json.load(open(t)),L)
    print('RULES OK' if not E else 'PROBLEMS:\n- '+'\n- '.join(E)); sys.exit(bool(E))
