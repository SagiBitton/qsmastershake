import sys,numpy as np,subprocess,music as M
ID,KEY,BPM,SEED=sys.argv[1],*map(int,sys.argv[2:5])
SR=M.SR;D=10;m=M.song(D+1,KEY,BPM,SEED,.62);n=D*SR
def lp(x,c):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(f/c)**4),len(x))
g=np.zeros(n);t=np.arange(n)/SR
for i in range(D):
    d=t-(i+.5);g=np.maximum(g,np.where((d>-.09)&(d<.12),1,np.where(d>=.12,np.exp(-np.maximum(d-.12,0)/.05),0)))
k=np.ones(int(.01*SR));g=np.convolve(g,k/len(k),'same');o=[]
for ch in (m.L[:n],m.R[:n]):o.append(lp(ch,320)*.8*(1-g)+ch*1.25*g)
for i in range(D):
    for nm,v,off in (('yay',1.0,.0),('pop',.5,.0)):
        f=M.fx(nm,i)[:int(.42*SR)].copy();f*=np.linspace(1,0,len(f))**1.5;a=int((i+.41+off)*SR);e=min(n,a+len(f))
        for ch in o:ch[a:e]+=f[:e-a]*v
    w=int((i%10)*SR);r=M.fx('whoosh',i);e=min(n,w+len(r))
    for ch in o:ch[w:e]+=r[:e-w]*.22
x=np.stack(o,1);x=np.tanh(x/np.percentile(np.abs(x),99.7)*.95);x=(x*.86*32767).astype('<i2')
subprocess.run(f'ffmpeg -y -loglevel error -f s16le -ar {SR} -ac 2 -i - -af loudnorm=I=-14:TP=-1.2 -ar {SR} out/{ID}.wav'.split(),input=x.tobytes(),check=True)
