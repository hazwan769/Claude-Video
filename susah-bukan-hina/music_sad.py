# Original sad, calm ambient pad (synthesized here, no samples). A minor: Am9-Fmaj9-Dm9-Esus4, sparse soft piano-like bells, long reverb.
import numpy as np, wave, sys
SR=48000; DUR=float(sys.argv[2]); OUT=sys.argv[1]
N=int(SR*DUR); t=np.arange(N)/SR
rng=np.random.default_rng(7)
def hz(m): return 440*2**((m-69)/12)
# A minor: Am9, Fmaj9, Dm9, Esus4 (voicings in MIDI)
CH=[[45,52,55,59,60],[41,48,52,55,57],[50,53,57,60,64],[40,47,52,57,59]]
L=DUR/8  # 8 chord slots
pad=np.zeros((2,N))
for k in range(8):
    notes=CH[k%4]; s=k*L-0.8; e=(k+1)*L+1.6
    i0=max(0,int(s*SR)); i1=min(N,int(e*SR)); tt=t[i0:i1]-s
    env=np.minimum(1,tt/2.2)*np.minimum(1,np.maximum(0,(e-s-tt))/2.4)
    for j,m in enumerate(notes):
        f=hz(m); amp=0.11 if j==0 else 0.07
        for ch,det in enumerate((-0.0015,0.0015)):
            ph=2*np.pi*f*(1+det)*tt + rng.uniform(0,6.28)
            w=np.sin(ph)+0.22*np.sin(2*ph)+0.06*np.sin(3*ph)
            trem=1+0.08*np.sin(2*np.pi*0.18*tt+j)
            pad[ch,i0:i1]+=amp*env*trem*w
# sparse bell notes (A natural minor, high register, slow descending line)
bell=np.zeros((2,N)); mel=[76,72,74,71,72,69,71,67,69,72,71,69,67,69,64,69]
step=DUR/16
for k,m in enumerate(mel):
    s=k*step+0.4
    if s>DUR-3: break
    i0=int(s*SR); i1=min(N,i0+int(4*SR)); tt=t[i0:i1]-s
    env=np.minimum(1,tt/0.03)*np.exp(-tt/1.6)
    w=np.sin(2*np.pi*hz(m)*tt)+0.25*np.sin(2*np.pi*hz(m)*2.01*tt)*np.exp(-tt/0.4)
    pan=0.35+0.3*((k*7)%5)/4
    bell[0,i0:i1]+=0.05*env*w*(1-pan); bell[1,i0:i1]+=0.05*env*w*pan
dry=pad+bell
# reverb: decaying noise IR, FFT convolve
def conv(x,h):
    n=len(x)+len(h)-1; nf=1<<int(np.ceil(np.log2(n)))
    return np.fft.irfft(np.fft.rfft(x,nf)*np.fft.rfft(h,nf),nf)[:len(x)]
ir_t=np.arange(int(3.2*SR))/SR
wet=np.zeros_like(dry)
for ch in range(2):
    ir=rng.standard_normal(len(ir_t))*np.exp(-ir_t/1.1); ir[:int(0.03*SR)]=0
    # soften the IR (one-pole lowpass)
    a=0.75; y=np.zeros_like(ir); acc=0
    for i in range(len(ir)): acc=a*acc+(1-a)*ir[i]; y[i]=acc
    wet[ch]=conv(dry[ch],y/np.sqrt((y**2).sum()))
mix=0.5*dry+0.75*wet
# gentle overall lowpass to stay soft (one-pole via FFT gain)
nf=1<<int(np.ceil(np.log2(N))); fr=np.fft.rfftfreq(nf,1/SR)
g=1/np.sqrt(1+(fr/2500)**4)
mix=np.array([np.fft.irfft(np.fft.rfft(c,nf)*g,nf)[:N] for c in mix])
fade=np.minimum(1,t/2.0)*np.minimum(1,(DUR-t)/2.5)
mix*=fade; mix/=np.abs(mix).max()/0.5
w=wave.open(OUT,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix.T*32767).astype(np.int16).tobytes()); w.close()
