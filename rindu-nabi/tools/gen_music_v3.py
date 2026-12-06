"""v3 music for "Rindu Nabi": calm and plaintive ("mendayu"), original, synthesised in code.

G harmonic minor / D Hijaz colour (G A Bb C D Eb F#), a breathy ney-like flute that sings short
yearning phrases in the pauses of the voice (scoops into notes, slow vibrato, legato glides),
over a slow-swelling string pad. Ends on G major (Picardy third): the longing resolves into hope.
No percussion, no samples, no existing melody. Deterministic (seed 1447).

Run: python3 tools/gen_music_v3.py out.wav
"""
import sys, wave
import numpy as np

SR = 48000
DUR = 30.0
N = int(SR * DUR)
t = np.arange(N) / SR
rng = np.random.default_rng(1447)

# Voice phrases (film time): the flute stays very soft under these and sings in between.
SPEECH = [(0.45, 1.4), (2.15, 4.4), (4.9, 6.55), (8.5, 9.88), (11.0, 15.95), (16.3, 17.4),
          (18.95, 19.9), (20.7, 22.5), (23.35, 24.1), (25.2, 25.88)]


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def lp(x, fc):
    """One-pole low-pass, vectorised in short blocks (numpy only)."""
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.empty_like(x)
    acc = 0.0
    blk = 256
    pw = a ** np.arange(1, blk + 1)
    for s in range(0, len(x), blk):
        xb = x[s:s + blk] * (1 - a)
        nb = len(xb)
        c = np.cumsum(xb / pw[:nb]) * pw[:nb]
        y[s:s + nb] = c + pw[:nb] * acc
        acc = y[s + nb - 1]
    return y


def seg_env(s, e, att, rel):
    g = np.zeros(N)
    a0, a1 = max(0.0, s - att * 0.5), s + att * 0.5
    r0, r1 = e - rel * 0.3, e + rel * 0.7
    up = (t >= a0) & (t < a1)
    g[up] = 0.5 - 0.5 * np.cos(np.pi * (t[up] - a0) / (a1 - a0))
    g[(t >= a1) & (t < r0)] = 1
    dn = (t >= r0) & (t < r1)
    g[dn] = 0.5 + 0.5 * np.cos(np.pi * (t[dn] - r0) / (r1 - r0))
    if s == 0:
        g[t < a1] = np.clip(t[t < a1] / 0.5, 0, 1)
    return g


# ---------- string pad: chords on the scene boundaries ----------
CHORDS = [
    (0.00, 4.75, [43, 55, 58, 62, 69]),    # Gm(add9)   S1 hook: the longing
    (4.75, 8.40, [51, 55, 58, 62, 67]),    # Ebmaj7     S2 dijemput
    (8.40, 10.85, [50, 57, 62, 66, 69]),   # D          S3 ubat rindu itu adalah jumpa
    (10.85, 13.50, [43, 55, 58, 62, 67]),  # Gm         S4 wujudkanlah
    (13.50, 16.15, [48, 55, 60, 63, 69]),  # Cm6        S4 paling dalam
    (16.15, 19.60, [46, 53, 58, 62, 65]),  # Bb         S5 kelak
    (19.60, 21.40, [51, 55, 58, 63, 67]),  # Eb         S5 dijemput
    (21.40, 23.20, [50, 57, 62, 66, 69]),  # D          S5 di sisinya
    (23.20, 25.00, [48, 55, 60, 63, 67]),  # Cm         S6 di dunia
    (25.00, 26.40, [50, 57, 62, 66, 72]),  # D7         S6 di akhirat
    (26.40, 30.00, [43, 55, 59, 62, 67]),  # G major    end card: resolves into hope
]
L = np.zeros(N)
R = np.zeros(N)
for s, e, notes in CHORDS:
    g = seg_env(s, e, 1.8, 2.2)
    # slow swell inside each chord: strings lean in, then relax
    sw = np.clip((t - s) / max(e - s, 0.1), 0, 1)
    g = g * (0.75 + 0.25 * np.sin(np.pi * sw))
    for m in notes:
        f = hz(m)
        w = 0.14 if m < 48 else (0.34 if m < 60 else 0.30)
        for side, det in ((0, -6), (1, 6)):
            ff = f * 2 ** (det / 1200)
            ph = rng.uniform(0, 6.28)
            sig = np.zeros(N)
            for k in range(1, 9):  # saw-like strings, darkened below
                if ff * k > 3000:
                    break
                sig += np.sin(2 * np.pi * ff * k * t + ph * k) / k
            # gentle ensemble vibrato through amplitude (no pitch wobble in the pad)
            sig *= 1 + 0.08 * np.sin(2 * np.pi * (4.6 + rng.random() * 0.8) * t + ph)
            if side == 0:
                L += w * g * sig
            else:
                R += w * g * sig
L = lp(lp(L, 1700), 1700)
R = lp(lp(R, 1700), 1700)

# ---------- ney-like flute line ----------
# (start, duration, MIDI). Phrases sit in the voice's pauses; under the voice only long, soft tones.
MEL = [
    (0.05, 1.3, 62),                                            # D5, held soft as the hook starts
    (1.45, 0.35, 63), (1.8, 0.45, 62),                          # Eb-D sigh
    (4.42, 0.5, 58),                                            # Bb4
    (6.6, 0.4, 58), (7.0, 0.35, 60), (7.35, 0.75, 62), (8.1, 0.45, 60),     # phrase 1: Bb C D... C
    (9.95, 0.35, 57), (10.3, 0.3, 58), (10.6, 0.55, 57),       # A Bb A (over D)
    (11.2, 4.6, 55),                                            # G4 long and quiet under "wujudkanlah..."
    (16.0, 0.35, 60),                                           # C5 pick-up
    (17.45, 0.35, 62), (17.8, 0.3, 63), (18.1, 0.35, 62), (18.45, 0.55, 60),  # phrase 2: D Eb D C (the lament)
    (19.95, 0.75, 58),                                          # Bb4
    (22.55, 0.4, 57), (22.95, 0.45, 54),                        # A, F# (leading tone, into "Di dunia")
    (24.15, 0.35, 63), (24.5, 0.3, 62), (24.8, 0.45, 60),       # phrase 3: Eb D C
    (25.95, 0.5, 62), (26.45, 0.45, 59), (26.9, 0.5, 57), (27.4, 2.3, 55),   # final: D B A G (hope)
]


def in_speech(x):
    return any(s - 0.1 <= x <= e + 0.1 for s, e in SPEECH)


# Build a continuous pitch track with legato glides and per-note amplitude.
f_track = np.full(N, hz(62))
a_track = np.zeros(N)
for i, (st, du, m) in enumerate(MEL):
    i0, i1 = int(st * SR), min(N, int((st + du) * SR))
    n = i1 - i0
    tt = np.arange(n) / SR
    f = hz(m)
    # scoop: start ~70 cents low and rise in 120 ms (the "mendayu" bend)
    scoop = -0.7 * np.exp(-tt / 0.06)
    # vibrato grows after 0.25 s
    vib = 0.12 * np.clip((tt - 0.25) / 0.4, 0, 1) * np.sin(2 * np.pi * 5.2 * tt)
    f_track[i0:i1] = f * 2 ** ((scoop + vib) / 12)
    # amplitude: soft attack, slight swell, release into the next note
    att = np.clip(tt / 0.12, 0, 1)
    rel = np.clip((du - tt) / 0.18, 0, 1) ** 0.6
    swell = 0.85 + 0.15 * np.sin(np.pi * np.clip(tt / du, 0, 1))
    lvl = 0.45 if in_speech(st + du * 0.5) or du > 3 else 1.0
    a_track[i0:i1] = np.maximum(a_track[i0:i1], att * rel * swell * lvl)
# smooth the amplitude so notes join like one breath
a_track = lp(lp(a_track, 18), 18)
phase = 2 * np.pi * np.cumsum(f_track) / SR
tone = np.sin(phase) + 0.18 * np.sin(2 * phase) + 0.06 * np.sin(3 * phase)
breath = lp(rng.standard_normal(N), 2200) - lp(rng.standard_normal(N), 500)
flute = (tone * 0.9 + breath * 0.35 * (0.4 + 0.6 * a_track)) * a_track
flute = lp(flute, 2600)
L += 0.55 * flute * 0.85
R += 0.55 * flute * 1.0

# ---------- hall reverb (long, soft) ----------
irn = int(4.6 * SR)
it = np.arange(irn) / SR
dec = np.exp(-6.9 * it / 4.2)
irL = lp(rng.standard_normal(irn) * dec, 3000)
irR = lp(rng.standard_normal(irn) * dec, 3000)
irL /= np.sqrt(np.sum(irL ** 2))
irR /= np.sqrt(np.sum(irR ** 2))


def conv(x, h):
    m = len(x) + len(h) - 1
    nfft = 1 << (m - 1).bit_length()
    return np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(h, nfft), nfft)[:len(x)]


wL, wR = conv(L, irL), conv(R, irR)
L = 0.66 * L + 0.62 * wL
R = 0.66 * R + 0.62 * wR

# overall arc: rise a little for the end card, fade to silence over the last 1.8 s
arc = np.interp(t, [0, 2, 23, 26.5, 28.2, 30], [0.85, 0.9, 0.92, 1.05, 1.0, 0.0])
L *= arc
R *= arc
pk = max(np.abs(L).max(), np.abs(R).max())
L, R = L / pk * 0.5, R / pk * 0.5
pcm = (np.stack([L, R], 1) * 32767).astype(np.int16)
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("wrote", sys.argv[1])
