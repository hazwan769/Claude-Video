# Original calm Arabic-style instrumental, synthesized here (no samples):
# maqam Hijaz on D (D Eb F# G A Bb C), a soft drone (D3/A3, so phone speakers play it), a breathy ney-like lead with slow vibrato,
# sparse oud-like plucks (Karplus-Strong) and a long reverb.  usage: python3 music_hijaz.py out.wav DURATION
import numpy as np, wave, sys
SR = 48000; OUT = sys.argv[1]; DUR = float(sys.argv[2])
N = int(SR * DUR); t = np.arange(N) / SR
rng = np.random.default_rng(3)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def lp(x, fc):
    nf = 1 << int(np.ceil(np.log2(len(x)))); fr = np.fft.rfftfreq(nf, 1 / SR)
    return np.fft.irfft(np.fft.rfft(x, nf) / np.sqrt(1 + (fr / fc) ** 4), nf)[:len(x)]

out = np.zeros((2, N))
# --- drone: D2 + A2 + D3, slowly breathing
dr = np.zeros(N)
for m, a in ((50, 0.16), (57, 0.09), (62, 0.05)):  # D3/A3/D4: audible on phone speakers
    f = hz(m)
    for det in (-0.0012, 0.0012):
        ph = 2 * np.pi * f * (1 + det) * t
        dr += a * (np.sin(ph) + 0.30 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph) + 0.05 * np.sin(4 * ph))
dr *= 0.75 + 0.25 * np.sin(2 * np.pi * t / 9.0 - 1.2)
dr = lp(dr, 1400)
out += 0.42 * dr

# --- ney-like lead: phrases in Hijaz (midi, seconds); 0 = rest
D4, Eb4, Fs4, G4, A4, Bb4, C5, D5, C4 = 62, 63, 66, 67, 69, 70, 72, 74, 60
PH = [
    [(A4, 2.2), (Bb4, .6), (A4, .6), (G4, 1.0), (Fs4, 1.8), (0, 1.6)],
    [(G4, .8), (Fs4, .6), (Eb4, 1.1), (D4, 2.6), (0, 2.0)],
    [(D4, .6), (Eb4, .6), (Fs4, .8), (G4, .8), (A4, 2.6), (0, 1.4)],
    [(C5, 1.1), (Bb4, .6), (A4, .8), (G4, .8), (A4, 2.2), (0, 1.8)],
    [(Bb4, .8), (A4, .6), (G4, .6), (Fs4, 1.0), (Eb4, .8), (D4, 3.0), (0, 2.2)],
    [(A4, 1.4), (D5, 1.6), (C5, .6), (Bb4, .6), (A4, 2.4), (0, 1.6)],
    [(G4, .7), (A4, .7), (Bb4, 1.0), (A4, .6), (G4, .6), (Fs4, 2.4), (0, 1.8)],
    [(Eb4, .8), (Fs4, .8), (Eb4, .6), (D4, 1.0), (C4, .8), (D4, 3.2), (0, 3.0)],
]
lead = np.zeros(N); breath = np.zeros(N)
pos = 3.5; k = 0; starts = []
while pos < DUR - 6:
    starts.append(pos)
    for m, d in PH[k % len(PH)]:
        if m:
            s, n = int(pos * SR), int((d + 0.35) * SR)
            if s + n > N: break
            tt = np.arange(n) / SR
            vib = 1 + 0.0035 * np.sin(2 * np.pi * 5.0 * tt) * np.clip((tt - 0.35) / 0.4, 0, 1)
            ph = 2 * np.pi * np.cumsum(hz(m) * vib) / SR
            env = np.clip(tt / 0.16, 0, 1) * np.clip((d + 0.35 - tt) / 0.35, 0, 1) * (0.85 + 0.15 * np.sin(np.pi * np.clip(tt / d, 0, 1)))
            lead[s:s + n] += env * (np.sin(ph) + 0.18 * np.sin(2 * ph) + 0.06 * np.sin(3 * ph))
            breath[s:s + n] += env
        pos += d
    k += 1
noise = lp(rng.standard_normal(N), 2600) - lp(rng.standard_normal(N), 500) * 0.0
lead = lp(lead, 3600) * 0.20 + 0.012 * noise * breath
fade_in = np.clip((t - 3.0) / 4.0, 0, 1)
out[0] += lead * fade_in * 0.9; out[1] += lead * fade_in * 1.0

# --- oud-like plucks (Karplus-Strong) at phrase starts and halfway
def ks(f, dur, bright=0.5):
    n = int(dur * SR); p = int(SR / f)
    buf = lp(rng.standard_normal(p * 4), 2500 + 3000 * bright)[:p]
    y = np.zeros(n); y[:p] = buf
    for i in range(p, n):
        y[i] = 0.996 * 0.5 * (y[i - p] + y[i - p + 1]) if i - p + 1 < n else 0
    return y * np.exp(-np.arange(n) / SR / 1.6)
plk = np.zeros(N)
pat = [(62, 0.0), (57, 0.45), (62, 0.9), (69, 2.6), (67, 3.4)]
for j, s0 in enumerate(starts):
    for m, off in (pat if j % 2 == 0 else pat[:3]):
        s = int((s0 + off) * SR)
        y = ks(hz(m), 2.6)
        e = min(N, s + len(y))
        if s < N: plk[s:e] += y[:e - s] * (0.9 if off == 0 else 0.6)
plk = lp(plk, 2800) / (np.abs(plk).max() + 1e-9) * 0.35
out[0] += plk * 1.0; out[1] += plk * 0.8

# --- reverb (decaying noise IR, smoothed)
def conv(x, h):
    n = len(x) + len(h) - 1; nf = 1 << int(np.ceil(np.log2(n)))
    return np.fft.irfft(np.fft.rfft(x, nf) * np.fft.rfft(h, nf), nf)[:len(x)]
ir_t = np.arange(int(3.8 * SR)) / SR
wet = np.zeros_like(out)
for ch in range(2):
    ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t / 1.1); ir[:int(0.035 * SR)] = 0
    ir = lp(ir, 3500)
    wet[ch] = conv(out[ch], ir / np.sqrt((ir ** 2).sum()))
mix = 0.6 * out + 0.55 * wet
mix *= np.clip(t / 2.5, 0, 1) * np.clip((DUR - t) / 3.0, 0, 1)
mix /= np.abs(mix).max() / 0.5
w = wave.open(OUT, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix.T * 32767).astype(np.int16).tobytes()); w.close()
print("phrases", len(starts))
