# a happy beach tune and sound effects, all made from code (no licensed music)
import numpy as np,json,sys,subprocess
SR=48000;rng=np.random.default_rng(7)
def env(n,a,d):t=np.arange(n)/SR;return np.minimum(t/a,1)*np.exp(-t/d)
def tone(f,d,dec,h=((1,1),),a=.003):
    n=int(d*SR);t=np.arange(n)/SR;return sum(v*np.sin(2*np.pi*f*k*t)*np.exp(-t*(k-1)*3) for k,v in h)*env(n,a,dec)
marimba=lambda f:tone(f,.5,.16,((1,1),(3.93,.28),(9.2,.06)))
def uke(f):
    n=int(.5*SR);p=int(SR/f);b=rng.uniform(-1,1,p);o=np.zeros(n);b=np.convolve(np.r_[b,b],np.ones(4)/4,'same')[:p]
    for i in range(0,n,p):
        m=min(p,n-i);o[i:i+m]=b[:m];b=.5*(b+np.roll(b,1))*.995
    return o
def whistle(f,d):
    n=int(d*SR);t=np.arange(n)/SR;v=np.sin(2*np.pi*5.5*t)*np.minimum(t/.15,1)*.006;e=np.minimum(t/.03,1)*np.minimum((d-t)/.06,1);return (np.sin(2*np.pi*f*t+v*f*.18)+.12*np.sin(4*np.pi*f*t))*e
def noise(d,dec,hp=.9):
    n=int(d*SR);x=rng.normal(0,1,n);y=x-np.convolve(x,np.ones(12)/12,'same')*hp;return y*env(n,.001,dec)
def kick():
    n=int(.28*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(48*t+16*(1-np.exp(-t*32))))*env(n,.001,.11)
mf=lambda m:440*2**((m-69)/12)
class Mix:
    def __init__(s,D):s.L=np.zeros(int((D+1)*SR));s.R=s.L.copy()
    def add(s,t,x,g=1,p=0):
        i=int(t*SR)
        if i<0 or i>=len(s.L):return
        x=x[:len(s.L)-i];s.L[i:i+len(x)]+=x*g*np.sqrt((1-p)/2)*1.4;s.R[i:i+len(x)]+=x*g*np.sqrt((1+p)/2)*1.4
def song(D,key=60,bpm=120,seed=0,gain=1):
    m=Mix(D);b=60/bpm;pr=[[0,4,7],[7,11,14],[9,12,16],[5,9,12]] if seed%2==0 else [[0,4,7],[5,9,12],[9,12,16],[7,11,14]]
    mel=[[(0,76,1),(1,79,.5),(1.5,76,.5),(2,74,1),(3,72,1)],[(0,74,1),(1,79,1),(2,83,1),(3,79,1)],[(0,76,.5),(.5,79,.5),(1,81,1),(2,79,1),(3,76,1)],[(0,77,1),(1,76,.5),(1.5,74,.5),(2,72,2)]];sh=key-60
    for bar in range(int(D/b/4)+1):
        c=pr[bar%4];T=bar*4*b
        for q in range(4):
            m.add(T+q*b,kick(),.85*gain)
            if q%2:m.add(T+q*b,noise(.16,.05),.17*gain);m.add(T+q*b+.012,noise(.1,.03),.12*gain)
            m.add(T+q*b,tone(mf(36+sh+c[0]%12+(7 if q==3 else 0)),.42,.2,((1,1),(2,.35))),.5*gain)
            for k,n in enumerate(c):m.add(T+(q+.5)*b+k*.012,uke(mf(60+sh+n%12+(12 if n%12<3 else 0))),.17*gain,-.35)
        for s in range(16):m.add(T+s*b/4,noise(.05,.014,.97),(.06 if s%2 else .1)*gain,.4)
        ar=[0,1,2,1,0,2,1,2]
        for e in range(8):m.add(T+e*b/2,marimba(mf(72+sh+c[ar[(e+seed)%8]]%12)),.2*gain,.3)
        if bar%8>=2 or seed%3==1:
            for t,n,d in mel[(bar+seed)%4]:m.add(T+t*b,whistle(mf(n+sh),d*b*.92),.13*gain,-.1)
    return m
def fx(k,i=0):
    n=lambda d:int(d*SR);t=lambda d:np.arange(n(d))/SR
    if k=='pop':x=t(.09);f=520+(i*137)%380;return np.sin(2*np.pi*(f*x+f*4*x*x))*env(len(x),.002,.035)*.5
    if k=='thud':x=t(.3);return np.sin(2*np.pi*(60*x+9*(1-np.exp(-x*26))))*env(len(x),.001,.12)*1.1+noise(.3,.02)*.2
    if k=='stamp':x=t(.25);return np.sin(2*np.pi*(80*x+7*(1-np.exp(-x*40))))*env(len(x),.001,.07)*1.2+noise(.25,.03,.6)*.35
    if k=='whoosh' or k=='pour':
        d=.6;x=rng.normal(0,1,n(d));w=np.sin(np.pi*np.arange(n(d))/n(d))**2;y=np.zeros_like(x);a=0;c=.03+.22*w
        for j in range(len(x)):a+=c[j]*(x[j]-a);y[j]=a
        return y*w*(.8 if k=='pour' else .65)
    if k=='ding':return sum(np.pad(tone(mf(q),.7,.25,((1,1),(2,.3),(3,.12))),(int(j*.07*SR),0))[:int(.9*SR)].copy() if 0 else np.r_[np.zeros(int(j*.07*SR)),tone(mf(q),.7,.25,((1,1),(2,.3))),np.zeros(int((2-j)*.07*SR))] for j,q in enumerate((84,88,91)))*.28
    if k=='yay':return sum(np.r_[np.zeros(int(j*.08*SR)),tone(mf(q),.8,.35,((1,1),(2,.35),(3,.15))),np.zeros(int((3-j)*.08*SR))] for j,q in enumerate((72,76,79,84)))*.26
    if k.startswith('blend'):
        d=.5 if k=='blend1' else 1.4;x=t(d);f=95+25*np.minimum(x/.3,1);p=2*np.pi*np.cumsum(f)/SR;y=np.sign(np.sin(p))*.4+np.sin(p*2)*.3;y=np.convolve(y,np.ones(24)/24,'same')+rng.normal(0,.09,len(x));return y*np.minimum(x/.04,1)*np.minimum((d-x)/.08,1)*.33
def out(m,D,f):
    n=int(D*SR);x=np.stack([m.L[:n],m.R[:n]],1);x=np.tanh(x/np.percentile(np.abs(x),99.7)*.95);fd=int(.5*SR);x[-fd:]*=np.linspace(1,0,fd)[:,None];x=(x*.86*32767).astype('<i2')
    subprocess.run(f'ffmpeg -y -loglevel error -f s16le -ar {SR} -ac 2 -i - -af loudnorm=I=-14:TP=-1.2 -ar {SR} {f}'.split(),input=x.tobytes(),check=True)
if __name__=='__main__':
    for k,(id,key) in enumerate([a.split(':') for a in sys.argv[1:]]):
        j=json.load(open(f'out/{id}.json'));D=j['D'];m=song(D,int(key),[120,124,118,126,122,120][k%6],k,.62)
        for i,(t,n) in enumerate(j['evs']):m.add(t,fx(n,i),.85,((i*37)%7-3)/7)
        out(m,D,f'out/{id}.wav');print(id,D)
