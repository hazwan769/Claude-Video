# DeepFilterNet3 noise reduction on a mono 48 kHz wav.
# usage: python3 dfn.py in.wav out.wav ATTEN_DB MODEL_DIR
# MODEL_DIR holds config.ini + model.safetensors (Hugging Face fal/DeepFilterNet3, Apache-2.0);
# the safetensors file is converted once to checkpoints/model_120.ckpt.best.
import sys, os, types, wave, numpy as np, torch
# shim: deepfilternet imports torchaudio.backend.common, which newer torchaudio no longer has
m = types.ModuleType("torchaudio.backend.common"); m.AudioMetaData = object
sys.modules.setdefault("torchaudio.backend", types.ModuleType("torchaudio.backend"))
sys.modules["torchaudio.backend.common"] = m
from df.enhance import enhance, init_df
inp, out, lim, mdir = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
ck = os.path.join(mdir, "checkpoints", "model_120.ckpt.best")
if not os.path.exists(ck):
    from safetensors.torch import load_file
    os.makedirs(os.path.dirname(ck), exist_ok=True)
    torch.save(load_file(os.path.join(mdir, "model.safetensors")), ck)
model, st, _ = init_df(model_base_dir=mdir, log_level="ERROR")
w = wave.open(inp); sr = w.getframerate(); assert sr == st.sr(), (sr, st.sr())
x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
y = enhance(model, st, torch.from_numpy(x)[None], atten_lim_db=lim)[0].numpy()
o = wave.open(out, 'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr)
o.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes()); o.close()
