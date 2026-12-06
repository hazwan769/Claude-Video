"""Original calm ambient bed for "Rindu Nabi", synthesised in code (no samples, no existing song).

Soft additive pad (D major / B minor colours), chord changes on the scene boundaries,
sparse harp-like notes only in the gaps of the voice, synthetic hall reverb.
No percussion, no bass drum, no melody that competes with the voice.
Deterministic (seed 1447). Output: 48 kHz stereo WAV (then encoded to MP3 by the build step).

Run: python3 tools/gen_music.py out.wav
"""
import sys, wave
import numpy as np

SR = 48000
DUR = 30.0
N = int(SR * DUR)
t = np.arange(N) / SR
rng = np.random.default_rng(1447)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


# (start, end, MIDI notes) - boundaries follow the scenes.
CHORDS = [
    (0.00, 4.75, [47, 54, 59, 61, 62, 66]),   # Bm(add9)     S1 hook
    (4.75, 8.40, [43, 50, 59, 62, 66]),       # Gmaj7        S2 dijemput
    (8.40, 10.85, [40, 47, 55, 62, 66]),      # Em9          S3 ubat rindu
    (10.85, 13.50, [43, 50, 57, 59, 66]),     # Gmaj9        S4
    (13.50, 16.15, [42, 50, 57, 62, 64]),     # D/F#         S4 paling dalam
    (16.15, 19.60, [47, 54, 57, 62]),         # Bm7          S5 kelak
    (19.60, 23.20, [45, 52, 57, 61, 64]),     # A(add9)      S5 dijemput
    (23.20, 26.00, [43, 50, 59, 62, 66]),     # Gmaj7        S6 dunia
    (26.00, 30.00, [38, 45, 54, 57, 64, 66]), # Dmaj9        S6 akhirat / end card
]


def env_chord(s, e, att=1.4, rel=1.8):
    """Raised-cosine in/out so neighbouring chords cross-fade."""
    g = np.zeros(N)
    a0, a1 = max(0, s - att * 0.5), s + att * 0.5
    r0, r1 = e - rel * 0.3, e + rel * 0.7
    up = (t >= a0) & (t < a1)
    g[up] = 0.5 - 0.5 * np.cos(np.pi * (t[up] - a0) / (a1 - a0))
    g[(t >= a1) & (t < r0)] = 1
    dn = (t >= r0) & (t < r1)
    g[dn] = 0.5 + 0.5 * np.cos(np.pi * (t[dn] - r0) / (r1 - r0))
    if s == 0:
        g[t < a1] = np.clip(t[t < a1] / 0.6, 0, 1)  # first chord starts softly but at once (no silent frame 0)
    return g


L = np.zeros(N)
R = np.zeros(N)
for s, e, notes in CHORDS:
    g = env_chord(s, e)
    for m in notes:
        f = hz(m)
        w = 0.12 if m < 48 else (0.38 if m < 60 else 0.42)  # light bass: phones play the mids
        for side, det in ((0, -4), (1, +4)):
            ff = f * 2 ** (det / 1200)
            ph = rng.uniform(0, 2 * np.pi)
            sig = np.zeros(N)
            for k in range(1, 6):
                if ff * k > 2400:
                    break
                sig += np.sin(2 * np.pi * ff * k * t + ph * k) / k ** 1.8
            # very slow shimmer (amplitude only, 0.07-0.11 Hz) so the pad breathes without wobbling pitch
            sh = 1 + 0.12 * np.sin(2 * np.pi * (0.07 + 0.04 * rng.random()) * t + rng.uniform(0, 6.28))
            if side == 0:
                L += w * g * sig * sh
            else:
                R += w * g * sig * sh

# Harp-like notes (D major pentatonic) only where the voice pauses.
PLUCKS = [(1.55, 78), (6.75, 81), (7.35, 78), (9.95, 76), (10.4, 74), (17.55, 81), (18.25, 78),
          (19.95, 76), (22.6, 74), (24.35, 78), (24.85, 81), (26.2, 83), (26.9, 81), (27.6, 78), (28.4, 74)]
for at, m in PLUCKS:
    f = hz(m)
    i0 = int(at * SR)
    n = min(N - i0, int(3.0 * SR))
    tt = np.arange(n) / SR
    tone = (np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 3)) * np.exp(-tt * 1.6)
    tone *= np.clip(tt / 0.008, 0, 1)
    pan = 0.35 + 0.3 * rng.random()
    L[i0:i0 + n] += 0.42 * tone * (1 - pan)
    R[i0:i0 + n] += 0.42 * tone * pan


def lp_fast(x, fc):
    """One-pole low-pass, vectorised in short blocks (numpy only; blocks short enough not to underflow)."""
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.empty_like(x)
    acc = 0.0
    blk = 256
    powers = a ** np.arange(1, blk + 1)
    for s in range(0, len(x), blk):
        xb = x[s:s + blk] * (1 - a)
        nb = len(xb)
        # y[n] = a^(n+1) acc + sum_{k<=n} a^(n-k) xb[k]
        c = np.cumsum(xb / powers[:nb]) * powers[:nb]
        y[s:s + nb] = c + powers[:nb] * acc
        acc = y[s + nb - 1]
    return y


L = lp_fast(lp_fast(L, 2600), 2600)
R = lp_fast(lp_fast(R, 2600), 2600)

# Synthetic hall reverb: decorrelated noise IR, RT60 3.2 s, darkened.
irn = int(3.6 * SR)
it = np.arange(irn) / SR
decay = np.exp(-6.9 * it / 3.2)
irL = rng.standard_normal(irn) * decay
irR = rng.standard_normal(irn) * decay
irL = lp_fast(irL, 3200)
irR = lp_fast(irR, 3200)
irL /= np.sqrt(np.sum(irL ** 2))
irR /= np.sqrt(np.sum(irR ** 2))


def conv(x, h):
    m = len(x) + len(h) - 1
    nfft = 1 << (m - 1).bit_length()
    return np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(h, nfft), nfft)[:len(x)]


wetL, wetR = conv(L, irL), conv(R, irR)
L = 0.72 * L + 0.55 * wetL
R = 0.72 * R + 0.55 * wetR

# Gentle overall arc: a little lift for the end card, fade to silence over the last 2.2 s.
arc = np.interp(t, [0, 3, 23, 26.5, 27.8, 30], [0.85, 0.9, 0.9, 1.05, 1.0, 0.0])
L *= arc
R *= arc

peak = max(np.max(np.abs(L)), np.max(np.abs(R)))
L, R = L / peak * 0.5, R / peak * 0.5  # -6 dBFS; loudness set by the build step
pcm = (np.stack([L, R], 1) * 32767).astype(np.int16)
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("wrote", sys.argv[1])
