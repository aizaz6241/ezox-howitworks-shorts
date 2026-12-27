"""hindi.py : captions in Roman Urdu. Same look and rhythm as the English ones (engine/motor/legendas.py); only the little words differ:
ka / ki / ke / ko / se / mein / hai ... belong to the word BEFORE them, aur / ye / wo / is / ek ... to the word AFTER them."""
import re
DEPOIS=set('ka ki ke ko se ne mein par hai hain tha thi the hun ho gaya gayi gaye hi bhi to tak na'.split())
ANTES=set('aur ek ye wo is us ise use in un jo har na to phir lekin agar jab ab bas sab koi do ke'.split())
n_=lambda w:re.sub(r'[^a-z]','',w.lower()); fecha=lambda w:bool(re.search(r'[.,!?;:]$',w))
def blocos(PT):
    R=[]; i=0; tam=lambda b,x:len(' '.join([z[0] for z in b]+[x]))
    while i<len(PT):
        b=[PT[i]]; i+=1
        while i<len(PT) and not fecha(b[-1][0]) and len(b)<3 and tam(b,PT[i][0])<=14 and (n_(PT[i][0]) in DEPOIS or (len(b)==1 and n_(b[0][0]) in ANTES)): b.append(PT[i]); i+=1
        if len(b)==1 and i<len(PT) and not fecha(b[0][0]) and PT[i][1]-b[0][1]<.17 and len(b[0][0]+PT[i][0])<=12: b.append(PT[i]); i+=1
        R.append([b[0][1],' '.join(x[0] for x in b)])
    return R
