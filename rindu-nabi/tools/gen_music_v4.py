"""v4 music for "Rindu Nabi": v3 made quieter under the voice (owner: v3 "bunyi macam ganggu voice").

Changes from v3: the flute plays only in the two long pauses and on the end card, and stops 0.5 s before the
voice comes back; no flute at all under speech. The pad is softer (sine-like, no 5 Hz tremolo, no swell) and
darker (low-pass 900 Hz). The reverb is shorter (RT 2.4 s) so tails do not run under the voice. Voice band
(1-4 kHz) is further cut. Harmony is unchanged (G harmonic minor, ends on G major).

--- v3 notes below ---
v3 music for "Rindu Nabi": calm and plaintive ("mendayu"), original, synthesised in code.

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
    g = g * 1.0
    for m in notes:
        f = hz(m)
        w = 0.14 if m < 48 else (0.34 if m < 60 else 0.30)
        for side, det in ((0, -6), (1, 6)):
            ff = f * 2 ** (det / 1200)
            ph = rng.uniform(0, 6.28)
            sig = np.zeros(N)
            for k in range(1, 5):  # soft, sine-like (v4)
                if ff * k > 1500:
                    break
                sig += np.sin(2 * np.pi * ff * k * t + ph * k) / k ** 2
            # gentle ensemble vibrato through amplitude (no pitch wobble in the pad)
            sig *= 1 + 0.06 * np.sin(2 * np.pi * (0.08 + rng.random() * 0.04) * t + ph)  # slow breathing only
            if side == 0:
                L += w * g * sig
            else:
                R += w * g * sig
L = lp(lp(L, 900), 900)
R = lp(lp(R, 900), 900)

# ---------- ney-like flute line ----------
# (start, duration, MIDI). Phrases sit in the voice's pauses; under the voice only long, soft tones.
MEL = [  # v4: only in the long pauses (6.55-8.5, 17.4-18.95) and on the end card; ends >= 0.5 s before speech
    (6.75, 0.4, 58), (7.15, 0.35, 60), (7.5, 0.5, 62),          # phrase 1: Bb C D  (stops 8.0, voice 8.5)
    (17.55, 0.35, 62), (17.9, 0.3, 63), (18.2, 0.25, 62),       # phrase 2: D Eb D  (stops 18.45, voice 18.95)
    (26.3, 0.5, 62), (26.8, 0.45, 59), (27.25, 0.5, 57), (27.75, 2.0, 55),   # end card: D B A G (hope)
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
    lvl = 0.8
    a_track[i0:i1] = np.maximum(a_track[i0:i1], att * rel * swell * lvl)
# smooth the amplitude so notes join like one breath
a_track = lp(lp(a_track, 18), 18)
phase = 2 * np.pi * np.cumsum(f_track) / SR
tone = np.sin(phase) + 0.18 * np.sin(2 * phase) + 0.06 * np.sin(3 * phase)
breath = lp(rng.standard_normal(N), 2200) - lp(rng.standard_normal(N), 500)
flute = (tone * 0.9 + breath * 0.35 * (0.4 + 0.6 * a_track)) * a_track
flute = lp(lp(flute, 1800), 1800)
L += 0.42 * flute * 0.9
R += 0.42 * flute * 1.0

# ---------- hall reverb (long, soft) ----------
irn = int(2.8 * SR)
it = np.arange(irn) / SR
dec = np.exp(-6.9 * it / 2.4)
irL = lp(rng.standard_normal(irn) * dec, 3000)
irR = lp(rng.standard_normal(irn) * dec, 3000)
irL /= np.sqrt(np.sum(irL ** 2))
irR /= np.sqrt(np.sum(irR ** 2))


def conv(x, h):
    m = len(x) + len(h) - 1
    nfft = 1 << (m - 1).bit_length()
    return np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(h, nfft), nfft)[:len(x)]


wL, wR = conv(L, irL), conv(R, irR)
L = 0.75 * L + 0.4 * wL
R = 0.75 * R + 0.4 * wR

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
