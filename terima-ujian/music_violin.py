# Original calm instrumental with a solo violin, synthesized here (no samples, not based on any existing song).
# Maqam Kurd on D (D Eb F G A Bb C). Solo violin (additive bowed tone, legato glides, delayed vibrato,
# violin-body resonances, bow noise) over a soft string pad in the phone-audible range, with a long reverb.
# usage: python3 music_violin.py out.wav DURATION
import numpy as np, wave, sys
from scipy.signal import lfilter
SR = 48000; OUT = sys.argv[1]; DUR = float(sys.argv[2])
N = int(SR * DUR); t = np.arange(N) / SR
rng = np.random.default_rng(21)
def hz(m): return 440 * 2 ** ((np.asarray(m) - 69) / 12)
def fft_eq(x, curve):
    nf = 1 << int(np.ceil(np.log2(len(x)))); fr = np.fft.rfftfreq(nf, 1 / SR)
    return np.fft.irfft(np.fft.rfft(x, nf) * curve(fr), nf)[:len(x)]
def onepole(x, tau):
    a = np.exp(-1 / (tau * SR)); return lfilter([1 - a], [1, -a], x)

# ---------------- melody (midi, seconds); 0 = rest ----------------
D4, Eb4, F4, G4, A4, Bb4, C5, D5, Eb5, F5 = 62, 63, 65, 67, 69, 70, 72, 74, 75, 77
PH = [
    [(A4, 1.8), (Bb4, .5), (A4, .5), (G4, .6), (A4, 2.4), (0, 1.4)],
    [(F4, .6), (G4, .6), (A4, .8), (Bb4, .6), (A4, .6), (G4, .8), (F4, 1.0), (Eb4, .6), (D4, 2.6), (0, 1.8)],
    [(D5, 2.0), (C5, .5), (Bb4, .5), (C5, .6), (D5, 1.0), (Eb5, .6), (D5, 2.4), (0, 1.2)],
    [(C5, .6), (Bb4, .6), (A4, .8), (G4, .6), (F4, .6), (G4, .8), (A4, 2.8), (0, 1.6)],
    [(A4, .6), (Bb4, .6), (C5, .6), (D5, 1.2), (F5, 1.6), (Eb5, .6), (D5, .6), (C5, .6), (D5, 2.6), (0, 1.6)],
    [(Bb4, .8), (A4, .6), (G4, .6), (F4, .8), (Eb4, .8), (D4, 3.2), (0, 2.0)],
    [(A4, 1.8), (Bb4, .5), (A4, .5), (G4, .6), (A4, 2.0), (0, 1.0)],
]
END = [(F4, .8), (Eb4, .8), (D4, 99)]  # last note held into the fade
notes = []  # (start, dur, midi, phrase_start, phrase_end)
pos = 3.6
for k in range(100):
    ph = PH[k % len(PH)]
    need = sum(d for _, d in ph)
    if pos + need > DUR - 9:
        ph = END
    ps = pos
    body = [(m, d) for m, d in ph if m]
    pe = ps + sum(d for _, d in body)
    for m, d in ph:
        if m: notes.append((pos, d, m, ps, min(pe, DUR)))
        pos += d
    if ph is END: break

# ---------------- violin control curves ----------------
midi = np.full(N, float(D4)); amp = np.zeros(N); vib_gate = np.zeros(N)
for s, d, m, ps, pe in notes:
    i0 = int(s * SR); i1 = min(N, int((s + d) * SR))
    if i0 >= N: break
    midi[i0:i1] = m
    tt = (np.arange(i1 - i0)) / SR
    vib_gate[i0:i1] = np.clip((tt - 0.28) / 0.35, 0, 1)
    sw = 1.0 + (0.12 * np.sin(np.pi * np.clip(tt / max(d, 0.3), 0, 1)) if d > 1.1 else 0)  # swell on long notes
    dip = 1 - 0.14 * np.exp(-tt / 0.05) if s > ps + 1e-6 else 1  # small bow-change dip
    amp[i0:i1] = sw * dip
# phrase attack / release envelopes
env = np.zeros(N)
for ps, pe in sorted({(n[3], n[4]) for n in notes}):
    i0 = int(ps * SR); i1 = min(N, int((pe + 0.45) * SR)); tt = np.arange(i1 - i0) / SR
    e = np.clip(tt / 0.22, 0, 1) * np.clip((pe + 0.45 - ps - tt) / 0.45, 0, 1)
    env[i0:i1] = np.maximum(env[i0:i1], e)
# fill rests in midi with previous pitch so glides start from the last note
last = D4
for i in range(0, N, 480):
    seg = midi[i:i + 480]
    if amp[i:i + 480].max() == 0: midi[i:i + 480] = last
    else: last = seg[-1]
midi_s = onepole(onepole(midi, 0.022), 0.022)  # legato glide
vib = 0.24 * np.sin(2 * np.pi * 5.7 * t + 0.6 * np.sin(2 * np.pi * 0.31 * t)) * onepole(vib_gate, 0.05)
jit = onepole(rng.standard_normal(N), 0.08) * 0.35
f0 = hz(midi_s + vib + jit * 0.06)
a = onepole(amp, 0.03) * env * (1 + 0.04 * onepole(rng.standard_normal(N), 0.05) * 8)
phase = 2 * np.pi * np.cumsum(f0) / SR
vl = np.zeros(N)
for k in range(1, 40):
    mask = (k * f0 < 9000).astype(np.float32)
    vl += mask * np.sin(k * phase + k * 0.7) / k ** 1.2
vl *= a
def body(fr):  # violin body + bridge hill (log-frequency gaussian bumps, dB)
    lf = np.log2(np.maximum(fr, 20))
    db = (7 * np.exp(-((lf - np.log2(285)) / 0.25) ** 2) + 4 * np.exp(-((lf - np.log2(470)) / 0.3) ** 2)
          + 2 * np.exp(-((lf - np.log2(1050)) / 0.35) ** 2) - 4 * np.exp(-((lf - np.log2(1600)) / 0.3) ** 2)
          + 6 * np.exp(-((lf - np.log2(2900)) / 0.45) ** 2) - 24 * np.clip(lf - np.log2(6500), 0, None)
          - 30 * np.clip(np.log2(190) - lf, 0, None))
    return 10 ** (db / 20)
vl = fft_eq(vl, body)
bow = fft_eq(rng.standard_normal(N), lambda fr: ((fr > 2000) & (fr < 8000)).astype(float)) * a * 0.012
vl = vl / np.abs(vl).max() * 0.55 + bow

# ---------------- string pad (Kurd harmony), phone-audible voicings ----------------
CH = [[50, 57, 62, 65], [51, 58, 63, 67], [50, 57, 62, 65], [48, 55, 60, 63],
      [46, 53, 58, 62], [43, 50, 55, 58], [51, 58, 63, 67], [50, 57, 62, 69]]
L = 4.6
pad = np.zeros((2, N))
for k in range(int(DUR / L) + 1):
    notes_ = CH[k % len(CH)]
    s = k * L - 1.0; e = (k + 1) * L + 1.4
    i0 = max(0, int(s * SR)); i1 = min(N, int(e * SR)); tt = t[i0:i1] - s
    ev = np.clip(tt / 1.8, 0, 1) * np.clip((e - s - tt) / 2.0, 0, 1)
    for j, m in enumerate(notes_):
        for ch, det in enumerate((-0.003, 0.003)):
            f = hz(m) * (1 + det + 0.0015 * j)
            ph = 2 * np.pi * f * tt + rng.uniform(0, 6.28)
            saw = sum(np.sin(n * ph) / n for n in range(1, 9))
            pad[ch, i0:i1] += (0.05 if j else 0.07) * ev * saw * (1 + 0.06 * np.sin(2 * np.pi * 0.2 * tt + j))
pad = np.array([fft_eq(c, lambda fr: 1 / np.sqrt(1 + (fr / 1500) ** 4) * np.clip(fr / 120, 0, 1)) for c in pad])
pad = pad / np.abs(pad).max() * 0.32

# ---------------- mix + reverb ----------------
dry = pad.copy(); dry[0] += vl * 0.85; dry[1] += vl * 1.0
def conv(x, h):
    n = len(x) + len(h) - 1; nf = 1 << int(np.ceil(np.log2(n)))
    return np.fft.irfft(np.fft.rfft(x, nf) * np.fft.rfft(h, nf), nf)[:len(x)]
ir_t = np.arange(int(3.4 * SR)) / SR
wet = np.zeros_like(dry)
for ch in range(2):
    ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t / 0.95); ir[:int(0.03 * SR)] = 0
    ir = fft_eq(ir, lambda fr: 1 / np.sqrt(1 + (fr / 4000) ** 2))
    wet[ch] = conv(dry[ch], ir / np.sqrt((ir ** 2).sum()))
mix = 0.62 * dry + 0.5 * wet
mix *= np.clip(t / 2.5, 0, 1) * np.clip((DUR - t) / 3.5, 0, 1)
mix /= np.abs(mix).max() / 0.5
w = wave.open(OUT, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix.T * 32767).astype(np.int16).tobytes()); w.close()
print("notes", len(notes), "last phrase ends", round(notes[-1][0], 2))
