import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../../tools'); from fx import *
DUR,em,fim=tempos(H); M=Mesa(DUR); p=M.put
p(cama(DUR,55,[(em('B'),em('C','jal')),(em('E'),em('E','ruk')),(em('J'),em('J','teen'))]),0,1.,fundo=True)
# hook
p(whoosh(.34,250,2600,True),0,.30); p(thud(),.28,.95); p(faisca(.3),.31,.35,.3); p(varre(.95),em('A','hi')-.05,.06,-.2); p(whoosh(.9,900,7000),em('A','hi')-.05,.12)
p(zumbido(1.5),em('A','230')-.1,.13); p(chiado(1.4),em('A','230')-.1,.25,.25); p(whoosh(.6,300,3600),em('A','beech')-.05,.30); p(sub(),em('A','chaar'),.60); p(sino(440,.6),em('A','chaar')+.02,.10)
# 230 against 5
p(whoosh(.35,300,3000),em('B')-.3,.22); p(sobe(.75,120,520),em('B','230')-.35,.16); p(explode(.9),em('B','230')+.12,.26); p(chiado(2.2,.05),em('B','230')+.2,.22,-.4); p(whoosh(.5,400,3800),em('B','5')-.45,.24); p(sino(880,.6),em('B','5'),.22,.2)
p(whoosh(.5,250,2800),em('C')+.1,.26); p(chiado(1.9,.07),em('C')+.35,.30); p(sobe(1.05,160,1200),em('C','jal')-1.07,.24); j=em('C','jal')-.02; p(explode(),j,1.05); p(vidro(),j+.02,.55,.15); p(sub(40,1.2),j,.75); p(chiado(1.1,.10),j+.1,.5); p(faisca(.5),j+.2,.4,.4)
# chip
p(whoosh(.4,300,3000),em('D')-.28,.24); p(zumbido(5.,50),em('D'),.05); p(whoosh(.45,400,3500),em('D','chip')-.35,.26)
t=em('D','kaatne'); i=0
while t+i/7<em('E','coil'): p(corte(),t+i/7,.34 if i<8 else .20,(-1)**i*.35); i+=1
# coil 1, stop, gap
p(whoosh(.5,300,3200),em('E','tukde')-.1,.24); p(sobe(em('E','ruk')-em('E','coil')+.2,140,620),em('E','coil')-.2,.17); p(thud(74,.3),em('E','ruk'),.75); p(whoosh(.55,200,1800),em('F','agli')+.2,.30); p(thud(90,.25),em('F','hai'),.55); p(sino(330,.8),em('F','hai')+.02,.10); p(whoosh(.35,300,2600,True),em('G')+.12,.24); p(thud(80,.22),em('G')+.42,.45)
# magnet, coil 2
p(ima(em('G','nayi')-em('G','chumbak')+.5),em('G','chumbak')-.05,.17); p(whoosh(.6,250,3000),em('G','khaali')-.15,.24); p(sino(587.3,.7),em('G','nayi'),.20); p(sino(880,.7),em('G','nayi')+.10,.16,.3); p(whoosh(.7,500,5000),em('G','nayi')+.2,.20)
p(whoosh(.4,300,3000),em('H')-.1,.20); [p(corte(),em('H','chakkar')+k*.16,.20,(-1)**k*.3) for k in range(5)]; p(thud(84,.25),em('H','15'),.45); p(whoosh(.4,300,3000),em('H','gir')-.3,.20); p(desce(em('H','5')-em('H','gir')),em('H','gir'),.13); p(sub(55,.8),em('H','5'),.45); p(sino(880,.6),em('H','5'),.16)
# to the phone
p(whoosh(.9,250,4200),em('I')+.25,.34); [p(sino(q,.5),em('I','phone')+.05+k*.055,.16,(-.2,0,.2)[k]) for k,q in enumerate((659.3,987.8,1318.5))]; p(whoosh(.8,200,2400),em('I','ne')-.05,.28); p(sub(50,1.),em('I','chhua'),.40)
# 400
p(whoosh(.5,250,3000),em('J')-.15,.30); p(thud(58,.5),em('J','400'),.75); a=em('J','test')-.15; b=em('J','gaye')+.45; p(explode(b-a),a,.50); [p(faisca(.3),a+(b-a)*k/9,.34,-.7+1.4*k/9) for k in range(10)]; p(chiado(2.2,.08),a+.1,.34); [p(sino(q,.8),em('J','teen')+k*.07,.18,(-.4,.3,0)[k]) for k,q in enumerate((523.3,784,1046.5))]; p(sub(46,1.),em('J','teen'),.55)
# your charger
p(whoosh(.35,200,1600,True),em('K')-.3,.22); p(batida(),em('K','apna')-.05,.75); p(batida(),em('K','apna')+.80,.95); p(chiado(.5,.05),em('K','apna')+.75,.35)
M.fecha(H)
