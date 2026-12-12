# Fit a licensed music track under the edit: trim from OFFSET to the edit length, fade in/out, gentle compression,
# duck 5 dB under the voice (edit-timeline voice rebuilt from the EDL), fixed gain to TARGET LUFS (ducking kept).
# usage: python3 music_track.py track.mp3 offset_s voice_clean.wav out.wav [target_lufs=-22] [voice_edit_out.wav]
import sys, subprocess, wave, re, numpy as np
from edl import SEGS, TOTAL

TRACK, OFF, VOICE, OUT = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]
TARGET = float(sys.argv[5]) if len(sys.argv) > 5 else -22.0
VOUT = sys.argv[6] if len(sys.argv) > 6 else None
SR = 48000; N = int(TOTAL * SR)

def ff(args): subprocess.run(["ffmpeg", "-v", "error", "-y", *args], check=True)
def read(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    return a.reshape(-1, w.getnchannels()).T, w.getframerate()
def write(p, x):
    o = wave.open(p, "wb"); o.setnchannels(x.shape[0]); o.setsampwidth(2); o.setframerate(SR)
    o.writeframes((np.clip(x, -1, 1).T * 32767).astype(np.int16).tobytes()); o.close()
def lufs(p):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])

tmp = OUT + ".tmp.wav"
ff(["-ss", f"{OFF}", "-t", f"{TOTAL}", "-i", TRACK, "-vn", "-ac", "2", "-ar", str(SR),
    "-af", f"afade=t=in:d=1.5,afade=t=out:st={TOTAL-3.5:.2f}:d=3.5,highpass=f=60,acompressor=threshold=-24dB:ratio=2.5:attack=40:release=400",
    "-c:a", "pcm_s16le", tmp])
m, _ = read(tmp); m = np.pad(m, ((0, 0), (0, max(0, N - m.shape[1]))))[:, :N]

v, vs = read(VOICE); v = v[0]
assert vs == SR, "voice must be 48 kHz"
ve = np.zeros(N)
for es, ss, d in SEGS:
    a = v[int(ss * SR): int((ss + d) * SR)]; i0 = int(es * SR); ve[i0: i0 + len(a)] = a[: N - i0]
hop = int(0.02 * SR); nh = N // hop
db = 20 * np.log10(np.sqrt((ve[: nh * hop].reshape(nh, hop) ** 2).mean(1)) + 1e-9)
gain = np.ones(nh); cur = 1.0
for i, act in enumerate(db > -32):                 # attack 80 ms, release 700 ms, duck 5 dB
    tgt = 0.56 if act else 1.0; cur += (tgt - cur) * min(1, 0.02 / (0.08 if tgt < cur else 0.7)); gain[i] = cur
m *= np.interp(np.arange(N) / SR, np.arange(nh) * 0.02, gain)
write(tmp, m)
g = 10 ** ((TARGET - lufs(tmp)) / 20); write(OUT, m * g)
print(f"{TRACK} from {OFF}s -> {OUT}: {lufs(OUT):.1f} LUFS, peak {20*np.log10(np.abs(m*g).max()):.1f} dBFS")
if VOUT: write(VOUT, ve[None])
