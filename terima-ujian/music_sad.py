# Original sad instrumental (synthesized here, no samples): slow D minor, string pad + soft piano melody + reverb.
# Usage: python3 music_sad.py out.wav DURATION
import numpy as np, wave, sys
SR = 48000; OUT = sys.argv[1]; DUR = float(sys.argv[2])
N = int(SR * DUR); t = np.arange(N) / SR
rng = np.random.default_rng(11)
def hz(m): return 440 * 2 ** ((m - 69) / 12)

BAR = 4.0  # 60 bpm, 4/4
# Dm(add9) - Bbmaj7 - Gm7 - A7sus4 | Dm - Fmaj7/C - Gm(add9) - A
CH = [[38, 50, 53, 57, 64], [34, 50, 53, 57, 62], [31, 50, 53, 58, 62], [33, 52, 55, 57, 62],
      [38, 50, 53, 57, 62], [36, 48, 53, 57, 60], [31, 50, 55, 58, 57], [33, 49, 52, 57, 61]]
nbars = int(np.ceil(DUR / BAR))

pad = np.zeros((2, N))
for k in range(nbars):
    notes = CH[k % len(CH)]; s = k * BAR - 0.6; e = (k + 1) * BAR + 1.4
    i0 = max(0, int(s * SR)); i1 = min(N, int(e * SR)); tt = t[i0:i1] - s
    env = np.minimum(1, tt / 1.8) * np.minimum(1, np.maximum(0, (e - s - tt)) / 2.0)
    for j, m in enumerate(notes):
        f = hz(m); amp = 0.10 if j == 0 else 0.06
        for ch, det in enumerate((-0.002, 0.002)):
            ph = 2 * np.pi * f * (1 + det) * tt + rng.uniform(0, 6.28)
            vib = 0.0025 * np.sin(2 * np.pi * 4.8 * tt + j)          # gentle string vibrato
            w = np.sin(ph + vib * f) + 0.35 * np.sin(2 * ph) + 0.15 * np.sin(3 * ph) + 0.06 * np.sin(4 * ph)
            pad[ch, i0:i1] += amp * env * w

# piano melody (D natural minor), sparse and descending; (bar, beat, midi, length-in-beats)
MEL = [(1,0,69,2),(1,2,67,1),(1,3,65,1),(2,0,64,3),(3,0,65,2),(3,2,64,1),(3,3,62,1),(4,0,61,4),
       (5,0,69,2),(5,2,70,2),(6,0,69,3),(7,0,67,2),(7,2,65,2),(8,0,64,4),
       (9,0,62,2),(9,2,65,2),(10,0,69,4),(11,0,70,2),(11,2,69,1),(11,3,67,1),(12,0,64,4),
       (13,0,65,2),(13,2,64,2),(14,0,62,4),(15,0,58,2),(15,2,57,2),(16,0,61,4)]
piano = np.zeros((2, N))
def strike(s, m, vel, pan):
    i0 = int(s * SR)
    if i0 >= N: return
    i1 = min(N, i0 + int(5 * SR)); tt = t[i0:i1] - s; f = hz(m)
    w = np.zeros_like(tt)
    for h, a in enumerate((1, 0.45, 0.22, 0.12, 0.06), 1):
        w += a * np.sin(2 * np.pi * f * h * (1 + 0.0004 * h * h) * tt) * np.exp(-tt * (0.9 + 0.7 * h))
    w *= np.minimum(1, tt / 0.004) * vel
    piano[0, i0:i1] += w * (1 - pan); piano[1, i0:i1] += w * pan
loops = int(np.ceil(nbars / 16))
for L in range(loops):
    for (b, beat, m, ln) in MEL:
        s = (L * 16 + b - 1) * BAR + beat + 0.05
        if s > DUR - 4: continue
        strike(s, m, 0.11, 0.45)
        if beat == 0 and b % 2 == 1: strike(s, m - 12, 0.06, 0.55)   # soft octave doubling on odd bars
dry = pad + piano

def conv(x, h):
    n = len(x) + len(h) - 1; nf = 1 << int(np.ceil(np.log2(n)))
    return np.fft.irfft(np.fft.rfft(x, nf) * np.fft.rfft(h, nf), nf)[:len(x)]
ir_t = np.arange(int(3.5 * SR)) / SR
wet = np.zeros_like(dry)
for ch in range(2):
    ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t / 1.0); ir[:int(0.025 * SR)] = 0
    a = 0.78; y = np.zeros_like(ir); acc = 0.0
    for i in range(len(ir)): acc = a * acc + (1 - a) * ir[i]; y[i] = acc
    wet[ch] = conv(dry[ch], y / np.sqrt((y ** 2).sum()))
mix = 0.6 * dry + 0.55 * wet
nf = 1 << int(np.ceil(np.log2(N))); fr = np.fft.rfftfreq(nf, 1 / SR)
g = 1 / np.sqrt(1 + (fr / 3000) ** 4)
mix = np.array([np.fft.irfft(np.fft.rfft(c, nf) * g, nf)[:N] for c in mix])
fade = np.minimum(1, t / 2.5) * np.minimum(1, (DUR - t) / 3.0)
mix *= fade; mix /= np.abs(mix).max() / 0.5
w = wave.open(OUT, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix.T * 32767).astype(np.int16).tobytes()); w.close()
