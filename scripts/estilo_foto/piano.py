# Trilha original: piano calmo, 10 s
import numpy as np,wave
SR=44100;T=10;x=np.zeros(SR*(T+3))
def nota(t0,m,a,k=1.3):
    f=440*2**((m-69)/12);t=np.arange(int(3.2*SR))/SR
    s=sum(np.sin(2*np.pi*f*h*(1+.0004*h*h)*t)*np.exp(-t*k*(1+.55*h))/h**1.5 for h in range(1,7))*np.minimum(1,t*220)*a
    i=int(t0*SR);n=min(len(s),len(x)-i);x[i:i+n]+=s[:n]
for t,b,ac in[(0,45,(57,60,64)),(2.4,41,(57,60,65)),(4.8,48,(55,60,64)),(7.2,43,(55,59,62))]:
    nota(t,b,.5,.8)
    for i,m in enumerate(ac):nota(t+.3+.3*i,m,.26)
    nota(t+1.5,ac[2]+12-5,.16)
x=x[:SR*T];d=np.concatenate([np.zeros(6615),x[:-6615]])*.22+np.concatenate([np.zeros(13230),x[:-13230]])*.12;x+=d
x*=np.minimum(1,(T-np.arange(len(x))/SR)/1.6);x/=abs(x).max()*1.3
w=wave.open('piano.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
