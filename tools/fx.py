"""fx.py : sound workshop. Everything is synthesised (no licences). A film's som.py does:  from fx import *; M=Mesa(DUR); M.put(thud(),.30,.6); ...; M.fecha(H)
Times come from the narration: em('C','jal'). Voice always sits on top: effects are ducked under it."""
import numpy as np,soundfile as sf,json,os,subprocess,re
from scipy.signal import butter,sosfilt
SR=48000; rng=np.random.default_rng(4); T=lambda d:np.arange(int(d*SR))/SR; ruido=lambda d:rng.standard_normal(int(d*SR))
def banda(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def env(n,a,r): e=np.ones(n); a=int(a*SR); r=int(r*SR); e[:a]=np.linspace(0,1,a); e[-r:]*=np.linspace(1,0,r)**2; return e
def whoosh(d=.45,lo=250,hi=3200,volta=False): x=ruido(d); k=np.linspace(0,1,len(x)); k=k[::-1] if volta else k; return (banda(x,lo,lo*3)*(1-k)+banda(x,hi/2,hi)*k*1.4)*np.sin(np.pi*np.linspace(0,1,len(x)))**1.6       # camera move
def thud(f=62,d=.38): t=T(d); return np.sin(2*np.pi*(f*t+f*.35*(1-np.exp(-t*30))/30*4))*np.exp(-t*13)+.8*banda(ruido(d),900,5200)*np.exp(-t*60)      # something lands
def sub(f=48,d=1.1): t=T(d); return np.sin(2*np.pi*(f*t+f*1.2*(1-np.exp(-t*9))/9))*np.exp(-t*3.6)                                                     # deep hit under a shock
def faisca(d=.35): t=T(d); return banda(ruido(d),3000,12000)*np.exp(-t*9)*(rng.random(len(t))>.72)                                                       # sparks
def chiado(d=1.,dens=.06): t=T(d); return banda(ruido(d),2500,9000)*(rng.random(len(t))<dens)*env(len(t),.06,.25)*3                                      # electric crackle, fire
def zumbido(d=1.2,f=50): t=T(d); return sum(np.sin(2*np.pi*f*m*t)/m for m in (1,2,3,5,7,9))*env(len(t),.1,.25)*(1+.3*np.sin(2*np.pi*9*t))                # mains hum
def corte(): t=T(.07); return banda(ruido(.07),1500,7500)*np.exp(-t*95)*1.1+np.sin(2*np.pi*190*t)*np.exp(-t*55)*.6                                      # chop / tick
def sobe(d=.9,f0=180,f1=900): t=T(d); k=t/d; return (np.sin(2*np.pi*(f0*t+(f1-f0)*t*t/(2*d)))+.35*banda(ruido(d),800,6000))*k**1.6*env(len(t),.02,.05)     # riser, stops dead
def desce(d=.9,f0=620,f1=110): t=T(d); return (np.sin(2*np.pi*(f0*t-(f0-f1)*t*t/(2*d)))+.4*np.sin(3*np.pi*(f0*t-(f0-f1)*t*t/(2*d))))*env(len(t),.02,.3)    # falling number
def varre(d=.8): t=T(d); return (np.sin(2*np.pi*(900*t+900*t*t))+.6*np.sin(2*np.pi*(1360*t+1300*t*t)))*np.sin(np.pi*t/d)**1.5                              # x-ray sweep
def ima(d=.9): t=T(d); return (np.sin(2*np.pi*92*t)+.6*np.sin(2*np.pi*138.6*t)+.3*np.sin(2*np.pi*277*t))*(.55+.45*np.sin(2*np.pi*7*t))*env(len(t),.12,.4)    # magnet, force field
def sino(f=659.3,d=.5): t=T(d); return (np.sin(2*np.pi*f*t)+.25*np.sin(4*np.pi*f*t))*np.exp(-t*7)*env(len(t),.004,.05)                                      # glassy ping
def vidro(): d=.55; t=T(d); return sum(np.sin(2*np.pi*q*t+q)*np.exp(-t*(9+i*3)) for i,q in enumerate((2310,3170,4620,5480,7050)))*.3+banda(ruido(d),4000,14000)*np.exp(-t*16)   # glass cracks
def explode(d=1.3): t=T(d); return banda(ruido(d),60,900)*np.exp(-t*4.2)*1.6+banda(ruido(d),900,6000)*np.exp(-t*9)+np.sin(2*np.pi*(44*t+30*(1-np.exp(-t*12))/12))*np.exp(-t*3.4)*1.3
def gota(f=1250): t=T(.22); return np.sin(2*np.pi*(f*t+f*3.2*t*t))*np.exp(-t*26)*env(len(t),.003,.05)+.25*banda(ruido(.22),2500,7000)*np.exp(-t*90)                                  # a drop of water
def jorro(d=1.2): t=T(d); return (banda(ruido(d),500,2600)+.7*banda(ruido(d),3000,9000))*(.8+.2*np.sin(2*np.pi*11*t))*env(len(t),.06,.35)                        # water or steam under pressure
def ferve(d=1.5,dens=14):                                                                                                                                       # bubbles, boiling
    x=.10*banda(ruido(d),200,900)*env(int(d*SR),.2,.3)
    for o in np.sort(rng.random(int(d*dens)))*max(.01,d-.1): f=260+620*rng.random(); u=T(.06); b=np.sin(2*np.pi*(f*u+f*5*u*u))*np.exp(-u*50)*(.3+.7*rng.random()); i=int(o*SR); x[i:i+len(b)]+=b[:len(x)-i]
    return x
def metal(f=310,d=.5): t=T(d); return sum(np.sin(2*np.pi*f*q*t+q)*np.exp(-t*(9+5*i))/(1+i*.6) for i,q in enumerate((1,2.32,4.25,6.63)))*.5+banda(ruido(d),1500,8000)*np.exp(-t*70)   # iron on iron
def ronco(d=1.5): t=T(d); return (banda(ruido(d),35,160)*2.2+.6*banda(ruido(d),160,500))*(.7+.3*np.sin(2*np.pi*13*t))*env(len(t),.15,.2)                       # the whole thing shakes
def batida(): t=T(.5); g=lambda o:np.where(t>o,np.sin(2*np.pi*46*(t-o))*np.exp(-np.clip(t-o,0,9)*16),0); return g(0)+.7*g(.17)                            # heartbeat
def cama(d,tom=55.,tens=()):   # quiet bed for the whole film. tens = [(from, to)] : stretches with more pressure
    t=T(d); x=sum(a*np.sin(2*np.pi*tom*m*t+.6*np.sin(2*np.pi*.07*k*t)) for k,(m,a) in enumerate(((1,1.),(1.5,.45),(2,.35),(3,.10)),1)); pulso=.55+.45*np.exp(-((t*1.9)%1)*5); k=np.full(len(t),.55)
    for a,b in tens: k+=.6*np.clip((t-a)/max(.1,b-a),0,1)*(t<b)
    return x*pulso*k*env(len(t),.15,.5)+.05*banda(ruido(d),300,1800)*k
def tempos(H):
    J=json.load(open(H+'/som/tempo.json')); F={f['id']:f for f in J['frases']}; L=lambda s:re.sub('[^a-z0-9]','',s.lower())
    def em(i,w=None,n=0): return F[i]['de'] if w is None else [x for x in F[i]['w'] if L(x[0])==L(w)][n][1]
    return J['dur'],em,lambda i:F[i]['ate']
class Mesa:
    def __init__(s,dur): s.N=int(round(dur*SR)); s.E=np.zeros((s.N,2)); s.B=np.zeros((s.N,2))
    def put(s,x,t,g,pan=0.,fundo=False):
        i=int(t*SR); 
        if i<0: x=x[-i:]; i=0
        x=x[:max(0,s.N-i)]*g; A=s.B if fundo else s.E; A[i:i+len(x),0]+=x*np.sqrt((1-pan)/2)*1.414; A[i:i+len(x),1]+=x*np.sqrt((1+pan)/2)*1.414
    def fecha(s,H,fx=.55,bed=.10):
        os.makedirs(H+'/_final',exist_ok=True)
        v,_=sf.read(H+'/som/voz.wav'); V=np.zeros(s.N); m=min(len(v),s.N-int(.10*SR)); V[int(.10*SR):int(.10*SR)+m]=v[:m]; V/=np.abs(V).max(); e=np.sqrt(sosfilt(butter(1,7,'low',fs=SR,output='sos'),V**2).clip(0)); d=1-.55*np.clip(e/.10,0,1)
        x=np.tanh(1.05*((s.E*fx+s.B*bed)*d[:,None]+(V*.82)[:,None])); x[-1200:]*=np.linspace(1,0,1200)[:,None]; sf.write(H+'/_final/bruto.wav',x,SR)
        P=['-hide_banner','-nostats']; F='loudnorm=I=-14:TP=-1.3:LRA=9'; j=subprocess.run(['ffmpeg',*P,'-i',H+'/_final/bruto.wav','-af',F+':print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(j[j.rindex('{'):j.rindex('}')+1]); subprocess.run(['ffmpeg','-v','error','-y','-i',H+'/_final/bruto.wav','-af',f"{F}:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000",H+'/_final/mix.wav'],check=True); print('mix.wav',round(s.N/SR,2),'s')
