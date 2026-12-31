import numpy as np,wave
SR=44100;T=11;x=np.zeros(SR*T);r=np.random.default_rng(3)
def put(t,s):
    i=int(t*SR);n=min(len(s),len(x)-i);x[i:i+n]+=s[:n]
def tom(f,d,k,a):
    t=np.arange(int(d*SR))/SR;return a*np.sin(2*np.pi*f*t)*np.exp(-t*k)*np.minimum(1,t*300)
bt=.18;n=0;esc=[196,246.9,293.7,392]
for k in np.arange(0,4.2,bt):
    t=np.arange(int(.05*SR))/SR;put(k,.16*r.standard_normal(len(t))*np.exp(-t*130)+tom(150,.05,60,.25))
    if n%2==0:put(k,tom(esc[(n//2)%4],.5,9,.22))
    if n%8==0:put(k,tom(98,.9,4,.4))
    n+=1
for f,a in[(1318.5,.3),(2637,.12),(659.3,.22)]:put(5,tom(f,2.5,2.6,a))
for f in(98,196,246.9,293.7,392):put(6,tom(f,4.8,.55,.15))
x*=np.minimum(1,(T-np.arange(len(x))/SR)/1.0);x/=abs(x).max()*1.25
w=wave.open('som.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
