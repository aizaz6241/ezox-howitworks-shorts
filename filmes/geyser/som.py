import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../../tools'); from fx import *
DUR,em,fim=tempos(H); M=Mesa(DUR); p=M.put
p(cama(DUR,55,[(em('B'),em('C','phati')),(em('E'),em('G','bhaap')),(em('H'),em('H','dab')),(em('K'),em('K','band'))]),0,1.,fundo=True)
# A: geyser, x-ray, bomb, the spring
p(whoosh(.40,250,2600,True),0,.30); p(gota(1100),.06,.35,.1); p(varre(.65),em('A','aur')-.10,.07,-.2); p(whoosh(.6,700,6000),em('A','aur')-.10,.14)
p(ronco(1.1),em('A','bomb')-.05,.55); p(sobe(.5,140,520),em('A','bomb')-.5,.12); p(thud(54,.5),em('A','bomb')+.02,.85); p(chiado(.9,.05),em('A','bomb'),.18)
p(whoosh(.55,300,4200),em('A','sirf')-.05,.34); s=em('A','ek',1); p(metal(620,.5),s,.30,.1); p(sino(988,.6),s+.02,.16); p(sub(52,.7),s,.35)
# B: water warms, rises, the tank is closed
p(whoosh(.5,300,2800),em('B')-.02,.24); p(ferve(1.6,9),em('B','garam'),.30); p(sobe(em('B','har')-em('B','phailta')+.3,130,420),em('B','phailta')-.1,.15); p(whoosh(.5,250,2200),em('B','har')-.1,.22); p(metal(190,.7),em('B','band'),.55); p(thud(60,.4),em('B','band'),.70)
# C: the test. riser, blast, roof, flight
p(whoosh(.35,300,3200),em('C')-.28,.24); b=em('C','phati'); p(ronco(b-em('C','test')),em('C','test'),.40); p(sobe(b-em('C','test')-.03,120,1000),em('C','test'),.22); p(explode(1.5),b,1.15); p(sub(38,1.3),b,.85)
r=em('C','chhat'); p(explode(.9),r,.85,.1); [p(metal(150+40*k,.3),r+.03+k*.05,.30,(-1)**k*.5) for k in range(5)]; p(thud(85,.25),r+.02,.7)
v=em('C','upar')-r; p(jorro(v+.5),r+.05,.42); p(whoosh(v,220,4200),r+.1,.55); p(sino(659,.9),em('C','upar')-.05,.14); p(whoosh(.9,900,250,True),em('C','upar')+.05,.26)
# D: the guard
p(whoosh(.35,300,3000),em('D')-.30,.24); p(whoosh(.45,300,3600),em('D','pehredaar')-.25,.26); p(corte(),em('D','pehredaar')+.12,.30); p(zumbido(em('D','band')-em('D','pehredaar')),em('D','pehredaar'),.07); p(whoosh(.4,300,3200),em('D','75')-.25,.24); p(sobe(.7,200,600),em('D','75')-.6,.12)
o=em('D','band'); p(corte(),o,1.1); p(metal(820,.25),o,.35); p(faisca(.25),o+.01,.35); p(desce(.7,420,90),o+.02,.14)
# E: it welds shut, past 100, no boiling
p(whoosh(.4,300,3200),em('E')+.15,.24); k=em('E','kharab'); p(faisca(.5),k,.60); p(corte(),k,.9); p(chiado(.9,.09),k,.42); p(zumbido(1.2),k,.14)
c=em('E','100'); p(whoosh(.5,250,2800),c-.45,.26); p(sobe(em('E','ubalta')-c,170,760),c,.16); p(ferve(em('E','nahi')-c,20),c+.1,.65); n=em('E','nahi'); p(thud(70,.3),n,.55); p(whoosh(.35,300,2600),n-.45,.22)
# F: crushed bubbles, then 8 kg
p(whoosh(.35,300,2400),em('F')+.15,.20); [p(gota(420-25*k),em('F','bhaap')+k*.27,.30,(-1)**k*.3) for k in range(6)]; p(ronco(1.7),em('F'),.22)
p(whoosh(.4,300,3000),em('F','aur')-.12,.24); p(sino(784,.4),em('F','nakhun'),.13); a=em('F','8')-.34; [p(metal(250+22*q,.32),a+q*.085,.55,(-1)**q*.2) for q in range(8)]; [p(thud(70,.2),a+q*.085,.40) for q in range(8)]; z=em('F','zor')-.12; p(whoosh(.5,250,3000),z-.1,.30); [p(metal(170+13*q,.3),z+.03+q*.045,.34,(-1)**q*.6) for q in range(9)]; p(sub(44,1.),z+.1,.75)
# G: crack, flash into steam
p(whoosh(.3,300,2600),em('G')-.20,.20); p(ronco(1.2),em('G')-.05,.45); d=em('G','daraar'); p(vidro(),d-.03,.55,-.1); p(metal(210,.5),d,.45); [p(corte(),d+.08+q*.09,.45,(-1)**q*.4) for q in range(5)]
p(whoosh(.3,300,2400),em('G','to')-.15,.18); g=em('G','bhaap'); p(ferve(g-em('G','paani'),16),em('G','paani'),.30); p(sobe(g-em('G','paani'),150,1100),em('G','paani'),.22); p(explode(1.2),g+.02,1.0); p(jorro(2.2),g+.1,.34); p(sub(40,1.2),g+.02,.7); f=em('G','phail'); p(whoosh(.7,200,2600),f-.35,.45); p(thud(50,.6),f+.10,.85)
# H: one second from the blast, the spring gives way
t=em('H','dab'); p(whoosh(.35,300,2600),em('H')-.38,.2); p(ronco(t-em('H')+.3),em('H')-.3,.42); p(sobe(t-em('H')-.05,110,820),em('H'),.20); p(whoosh(.5,300,3200),em('H','neeche')-.05,.30); p(metal(700,.4),em('H','chhoti'),.20); p(metal(420,.6),t,.60); p(thud(64,.4),t,.80); p(sub(50,.8),t,.45)
# I: out through the pipe
p(jorro(em('I','bahar')-t),t+.05,.28); p(whoosh(.5,300,2800),em('I','nali')-.25,.24); j=em('I','bahar'); p(jorro(fim('I')-j+.35),j-.05,.62); p(explode(.5),j,.28); p(desce(1.,520,120),j+.1,.13); p(whoosh(.6,250,2400),fim('I')-.35,.24)
# J: the drop
p(whoosh(.7,250,2000,True),em('J','boond')-.85,.18); [p(gota(q),x,g_,s_) for q,x,g_,s_ in ((1150,em('J','tapakti')+.0,.75,0),(1000,em('J','tapakti')+1.24,.50,.2),(1250,em('J','jaan')+.27,.35,-.2))]; p(whoosh(.6,250,3000),em('J','jaan')-.4,.24); [p(sino(q,.9),em('J','jaan')+k*.07,.15,(-.3,0,.3)[k]) for k,q in enumerate((523.3,659.3,987.8))]
# K: and they plug it
p(whoosh(.5,300,2400),em('K','leak')-.55,.22); p(gota(1050),em('K','leak')-.13,.55); q=em('K','band'); [p(corte(),q-.55+i*.11,.28+.05*i,.1) for i in range(5)]; p(metal(260,.5),q-.02,.75); p(thud(58,.4),q-.02,.95)
p(ronco(DUR-q-.15),q+.1,.60); p(whoosh(.5,250,2600),q+.15,.26); p(sobe(DUR-q-.20,110,1150),q+.18,.34); [p(vidro(),DUR-.42+i*.14,.30,(-1)**i*.3) for i in range(2)]; p(batida(),q+.45,.8)
M.fecha(H)
