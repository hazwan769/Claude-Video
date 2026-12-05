import wave, numpy as np, sys
for f in sys.argv[1:]:
    w=wave.open(f); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
    n=int(0.1*16000); r=np.array([np.sqrt((a[i:i+n]**2).mean()) for i in range(0,len(a)-n,n)])
    db=20*np.log10(r+1e-9); db=db[16:-8]
    print(f, 'p5 floor', round(np.percentile(db,5),1), 'p50', round(np.percentile(db,50),1), 'p95', round(np.percentile(db,95),1), 'contrast p95-p5', round(np.percentile(db,95)-np.percentile(db,5),1))
