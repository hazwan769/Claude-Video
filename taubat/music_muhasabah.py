# Original slow, reflective (muhasabah) bed, synthesized here (no samples).
# A minor: Am9 - Fmaj7 - Cadd9 - Gsus2, one chord every ~7.4 s, soft felt-piano notes, long reverb.
# Usage: python3 music_muhasabah.py out.wav DURATION
import numpy as np, wave, sys
SR = 48000; OUT = sys.argv[1]; DUR = float(sys.argv[2])
N = int(SR * DUR); t = np.arange(N) / SR
rng = np.random.default_rng(11)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
CH = [[45, 52, 59, 60, 64], [41, 48, 57, 60, 64], [36, 48, 55, 62, 64], [43, 50, 55, 57, 62]]
SLOTS = 16; L = DUR / SLOTS
pad = np.zeros((2, N))
for k in range(SLOTS):
    notes = CH[k % 4]; s = k * L - 1.2; e = (k + 1) * L + 2.4
    i0 = max(0, int(s * SR)); i1 = min(N, int(e * SR)); tt = t[i0:i1] - s
    env = np.minimum(1, tt / 3.2) * np.minimum(1, np.maximum(0, (e - s - tt)) / 3.4)
    for j, m in enumerate(notes):
        f = hz(m); amp = 0.10 if j == 0 else 0.055
        for ch, det in enumerate((-0.0012, 0.0012)):
            ph = 2 * np.pi * f * (1 + det) * tt + rng.uniform(0, 6.28)
            w = np.sin(ph) + 0.18 * np.sin(2 * ph) + 0.04 * np.sin(3 * ph)
            swell = 1 + 0.10 * np.sin(2 * np.pi * 0.07 * tt + j)
            pad[ch, i0:i1] += amp * env * swell * w
# soft felt-piano phrase: A minor pentatonic, mid register, one note every ~3.7 s, rests included
mel = [69, 72, 76, None, 74, 72, 69, None, 67, 69, 72, None, 76, 74, 72, None,
       69, 72, 74, None, 72, 69, 67, None, 64, 67, 69, None, 72, 69, None, None]
step = DUR / len(mel)
pno = np.zeros((2, N))
for k, m in enumerate(mel):
    s = k * step + 0.6
    if m is None or s > DUR - 4: continue
    i0 = int(s * SR); i1 = min(N, i0 + int(6 * SR)); tt = t[i0:i1] - s
    env = np.minimum(1, tt / 0.012) * np.exp(-tt / 1.6)
    f = hz(m)
    w = (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * 2.003 * f * tt) * np.exp(-tt / 0.6)
         + 0.12 * np.sin(2 * np.pi * 3.01 * f * tt) * np.exp(-tt / 0.3))
    pan = 0.4 + 0.2 * ((k * 5) % 3) / 2
    pno[0, i0:i1] += 0.06 * env * w * (1 - pan); pno[1, i0:i1] += 0.06 * env * w * pan
dry = pad + pno
def conv(x, h):
    n = len(x) + len(h) - 1; nf = 1 << int(np.ceil(np.log2(n)))
    return np.fft.irfft(np.fft.rfft(x, nf) * np.fft.rfft(h, nf), nf)[:len(x)]
ir_t = np.arange(int(4.5 * SR)) / SR
wet = np.zeros_like(dry)
for ch in range(2):
    ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t / 1.4); ir[:int(0.04 * SR)] = 0
    nf = 1 << int(np.ceil(np.log2(len(ir)))); fr = np.fft.rfftfreq(nf, 1 / SR)
    ir = np.fft.irfft(np.fft.rfft(ir, nf) / np.sqrt(1 + (fr / 1800) ** 2), nf)[:len(ir)]
    wet[ch] = conv(dry[ch], ir / np.sqrt((ir ** 2).sum()))
mix = 0.5 * dry + 0.7 * wet
nf = 1 << int(np.ceil(np.log2(N))); fr = np.fft.rfftfreq(nf, 1 / SR)
g = 1 / np.sqrt(1 + (fr / 2000) ** 4)
mix = np.array([np.fft.irfft(np.fft.rfft(c, nf) * g, nf)[:N] for c in mix])
mix *= np.minimum(1, t / 3.0) * np.minimum(1, (DUR - t) / 3.5)
mix /= np.abs(mix).max() / 0.5
w = wave.open(OUT, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix.T * 32767).astype(np.int16).tobytes()); w.close()
