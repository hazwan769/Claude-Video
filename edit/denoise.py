import sys, wave, numpy as np, noisereduce as nr
inp,out,prop=sys.argv[1],sys.argv[2],float(sys.argv[3])
w=wave.open(inp); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
noise=np.concatenate([x[int(2.85*sr):int(3.5*sr)], x[int(12.22*sr):int(12.38*sr)], x[int(55.5*sr):int(56.05*sr)]])
y=nr.reduce_noise(y=x, sr=sr, y_noise=noise, stationary=True, prop_decrease=prop, n_std_thresh_stationary=1.5, freq_mask_smooth_hz=300, time_mask_smooth_ms=60)
o=wave.open(out,'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes()); o.close()
