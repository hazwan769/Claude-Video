import sys, types, wave, numpy as np
# shim: newer torchaudio removed torchaudio.backend.common, which df.io imports
m=types.ModuleType("torchaudio.backend"); c=types.ModuleType("torchaudio.backend.common")
class AudioMetaData: pass
c.AudioMetaData=AudioMetaData; sys.modules["torchaudio.backend"]=m; sys.modules["torchaudio.backend.common"]=c
import torch
from df.enhance import enhance, init_df
inp,out,lim=sys.argv[1],sys.argv[2],float(sys.argv[3])
model, st, _ = init_df(model_base_dir=sys.argv[4], log_level="ERROR")
w=wave.open(inp); sr=w.getframerate(); assert sr==st.sr(), (sr, st.sr())
x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
y=enhance(model, st, torch.from_numpy(x)[None], atten_lim_db=lim)[0].numpy()
o=wave.open(out,'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes()); o.close()
print("done")
