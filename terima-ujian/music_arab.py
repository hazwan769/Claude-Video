# Original calm Arabic-style instrumental, synthesized here (no samples, no existing melody).
# Maqam Hijaz on D (D Eb F# G A Bb C D). Free slow pulse ~56 bpm.
# Voices: soft drone (D + A), plucked oud (Karplus-Strong), breathy ney (glides + vibrato), reverb.
# Usage: python3 music_arab.py out.wav DURATION_SECONDS
import numpy as np, wave, sys

SR = 48000
OUT, DUR = sys.argv[1], float(sys.argv[2])
N = int(SR * DUR); t = np.arange(N) / SR
rng = np.random.default_rng(11)
BEAT = 60 / 56

def hz(m): return 440 * 2 ** ((m - 69) / 12)

def onepole(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); acc = 0.0
    # vectorised enough for short arrays; used on noise bursts only
    for i in range(len(x)): acc = a * acc + (1 - a) * x[i]; y[i] = acc
    return y

def fft_filter(x, gain_fn):
    nf = 1 << int(np.ceil(np.log2(len(x)))); fr = np.fft.rfftfreq(nf, 1 / SR)
    return np.fft.irfft(np.fft.rfft(x, nf) * gain_fn(fr), nf)[:len(x)]

# MIDI names (Hijaz on D)
D3, Eb3, Fs3, G3, A3, Bb3, C4 = 50, 51, 54, 55, 57, 58, 60
D4, Eb4, Fs4, G4, A4, Bb4, C5, D5 = 62, 63, 66, 67, 69, 70, 72, 74
R = None

# ---------- drone ----------
drone = np.zeros(N)
for m, amp in ((38, 0.16), (45, 0.09), (50, 0.05)):
    f = hz(m)
    for det in (-0.6, 0.6):  # cents-ish detune pair for warmth
        ph = 2 * np.pi * f * (1 + det / 1200) * t + rng.uniform(0, 6.28)
        w = np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph) + 0.05 * np.sin(4 * ph)
        drone += amp * 0.5 * w
drone *= 1 + 0.12 * np.sin(2 * np.pi * 0.07 * t)
drone = fft_filter(drone, lambda fr: 1 / np.sqrt(1 + (fr / 320) ** 4))
drone *= np.minimum(1, t / 4.0)

# ---------- oud (Karplus-Strong, block vectorised) ----------
def ks(f, dur, bright=0.5, decay=0.9965):
    n = int(dur * SR); P = max(2, int(round(SR / f)))
    buf = rng.uniform(-1, 1, P)
    buf = onepole(buf, 1800 + 3500 * bright)  # softer pick
    out = np.zeros(n + P); out[:P] = buf
    for s in range(P, n + P, P):
        prev = out[s - P:s]
        nxt = decay * 0.5 * (prev + np.concatenate(([out[s - P - 1] if s - P - 1 >= 0 else 0.0], prev[:-1])))
        out[s:s + P] = nxt[:len(out[s:s + P])]
    y = out[P:P + n]
    y *= np.minimum(1, np.arange(n) / (0.002 * SR))
    return y

oud = np.zeros(N)
def pluck(time_s, m, vel=1.0, dur=3.2, trem=False):
    if time_s >= DUR: return
    i0 = int(time_s * SR)
    if trem:  # risha tremolo on a held note
        k = 0
        while k * 0.11 < dur * 0.6:
            y = ks(hz(m), 1.2, 0.35, 0.995) * vel * (0.55 + 0.1 * (k % 2))
            j0 = i0 + int(k * 0.11 * SR); j1 = min(N, j0 + len(y))
            if j0 < N: oud[j0:j1] += y[:j1 - j0]
            k += 1
        return
    y = ks(hz(m), dur, 0.45) * vel
    i1 = min(N, i0 + len(y)); oud[i0:i1] += y[:i1 - i0]

# ---------- ney (continuous pitch with glides) ----------
ney_f = np.zeros(N); ney_a = np.zeros(N)
def phrase(start, notes):
    """notes: list of (midi or None, beats). Legato inside a phrase."""
    tt = start
    for m, b in notes:
        d = b * BEAT; i0 = int(tt * SR); i1 = min(N, int((tt + d) * SR))
        if i0 >= N: break
        if m is not None:
            ney_f[i0:i1] = hz(m); ney_a[i0:i1] = 1.0
        tt += d
    return tt

# ---------- arrangement ----------
# Oud ostinato: gentle D-A-D pulse every 2 beats, sparse, leaves room for speech.
b = 0.0
pattern = [(D3, 0.9), (A3, 0.55), (D4, 0.5), (A3, 0.45)]
k = 0
while b * BEAT < DUR - 4:
    m, v = pattern[k % 4]
    if k % 16 in (6, 14):  # occasional Hijaz colour note
        m = Eb4 if k % 32 == 6 else Fs3
    pluck(b * BEAT + 0.6, m, 0.28 * v / 0.9 + 0.05)
    b += 2; k += 1

# Ney phrases (original), with rests between to sit under the voice.
P = [
    [(A4, 2), (Bb4, 0.5), (A4, 0.5), (G4, 1), (Fs4, 1), (Eb4, 0.5), (D4, 2.5)],
    [(D4, 1), (Eb4, 0.5), (Fs4, 1.5), (G4, 1), (A4, 3)],
    [(Bb4, 1), (A4, 0.5), (G4, 0.5), (A4, 1), (Bb4, 0.5), (C5, 0.5), (Bb4, 1), (A4, 3)],
    [(G4, 1), (Fs4, 1), (G4, 0.5), (Fs4, 0.5), (Eb4, 1), (D4, 4)],
    [(Fs4, 1.5), (G4, 0.5), (A4, 2), (G4, 0.5), (Fs4, 0.5), (Eb4, 1), (Fs4, 2)],
    [(A4, 1), (Bb4, 1), (C5, 1), (D5, 2), (C5, 0.5), (Bb4, 0.5), (A4, 2)],
    [(G4, 1), (A4, 0.5), (G4, 0.5), (Fs4, 1), (Eb4, 1), (D4, 4)],
]
starts = [3.0, 13.5, 23.5, 33.0, 43.0, 52.5, 62.0]
for s, p in zip(starts, P):
    if s < DUR - 6: phrase(s, p)
# oud answers (tremolo) after a few phrases, and a final cadence
for s in (11.0, 31.0, 50.5):
    if s < DUR - 4: pluck(s, A3, 0.35, 2.2, trem=True)
end = DUR - 5.5
pluck(end, D3, 0.5, 5); pluck(end + 0.35, A3, 0.35, 5); pluck(end + 0.7, D4, 0.3, 5)

# render ney
glide = 0.09  # seconds
a = np.exp(-1 / (glide * SR))
f_s = ney_f.copy()
last = hz(A4)
for i in range(N):  # smooth pitch (portamento) and hold through rests
    target = ney_f[i] if ney_f[i] > 0 else last
    last = a * last + (1 - a) * target; f_s[i] = last
# amplitude: smooth attack/release
amp = fft_filter(ney_a, lambda fr: 1 / np.sqrt(1 + (fr / 3.0) ** 2))
amp = np.clip(amp, 0, 1)
# vibrato grows on held notes
vib_depth = 0.006 * np.clip(fft_filter(ney_a, lambda fr: 1 / np.sqrt(1 + (fr / 0.6) ** 2)), 0, 1)
f_v = f_s * (1 + vib_depth * np.sin(2 * np.pi * 5.1 * t))
ph = 2 * np.pi * np.cumsum(f_v) / SR
tone = np.sin(ph) + 0.30 * np.sin(2 * ph) + 0.10 * np.sin(3 * ph) + 0.04 * np.sin(4 * ph)
breath = fft_filter(rng.standard_normal(N), lambda fr: np.exp(-((fr - 1800) / 1400) ** 2))
ney = (0.20 * tone + 0.012 * breath / np.abs(breath).max() * 6) * amp

# ---------- mix + reverb ----------
oud = fft_filter(oud, lambda fr: (1 / np.sqrt(1 + (fr / 3500) ** 4)) * (1 + 0.6 * np.exp(-((fr - 220) / 120) ** 2)))
dry_l = 0.55 * drone + 0.85 * oud * 0.9 + 0.75 * ney * 1.1
dry_r = 0.55 * drone + 0.85 * oud * 1.1 + 0.75 * ney * 0.9

def conv(x, h):
    n = len(x) + len(h) - 1; nf = 1 << int(np.ceil(np.log2(n)))
    return np.fft.irfft(np.fft.rfft(x, nf) * np.fft.rfft(h, nf), nf)[:len(x)]

ir_t = np.arange(int(3.5 * SR)) / SR
wet = []
for ch, dry in enumerate((dry_l, dry_r)):
    ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t / 1.0); ir[:int(0.025 * SR)] = 0
    ir = fft_filter(ir, lambda fr: 1 / np.sqrt(1 + (fr / 3000) ** 2))
    wet.append(conv(dry, ir / np.sqrt((ir ** 2).sum())))
mix = np.array([0.6 * dry_l + 0.55 * wet[0], 0.6 * dry_r + 0.55 * wet[1]])
mix = np.array([fft_filter(c, lambda fr: 1 / np.sqrt(1 + (fr / 5000) ** 4)) for c in mix])
fade = np.minimum(1, t / 2.5) * np.minimum(1, np.maximum(0, DUR - t) / 3.0)
mix *= fade; mix /= np.abs(mix).max() / 0.6
w = wave.open(OUT, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix.T * 32767).astype(np.int16).tobytes()); w.close()
print("ok", OUT, DUR)
